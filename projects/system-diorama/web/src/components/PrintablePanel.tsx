"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Eye, EyeOff, Layers, Paintbrush, Radio, RefreshCw, RotateCcw } from "lucide-react";
import { lookAt, mulMat4, perspective } from "@/lib/webgl";

interface PrintableFile {
  name: string;
  size: number;
  mtimeMs: number;
}

interface ColorRule {
  name: string;
  file?: string;
  min: [number, number, number];
  max: [number, number, number];
  color: [number, number, number];
}

interface ParsedStl {
  name: string;
  /** Interleaved [x, y, z, r, g, b] per vertex */
  verts: Float32Array;
  triCount: number;
  min: [number, number, number];
  max: [number, number, number];
}

const PART_PALETTE: Array<[number, number, number]> = [
  [0.82, 0.79, 0.74], // warm clay stone (city lid)
  [0.42, 0.46, 0.52], // slate charcoal (plinth base)
  [0.86, 0.68, 0.42], // warm amber/ochre
  [0.54, 0.72, 0.66], // sage
  [0.64, 0.70, 0.84], // muted steel blue
  [0.80, 0.58, 0.56], // dusty terracotta
  [0.74, 0.76, 0.60], // muted olive
  [0.76, 0.66, 0.78], // muted plum
];

function colorForPart(name: string, idx: number): [number, number, number] {
  const n = name.toLowerCase();
  if (n.includes("plinth") || n.includes("base")) return [0.36, 0.40, 0.46];
  if (n.includes("lid") || n.includes("city")) return [0.84, 0.80, 0.74];
  if (n.includes("car")) return [0.92, 0.86, 0.72];
  if (n.includes("pulley") || n.includes("roller")) return [0.88, 0.60, 0.28];
  if (n.includes("bogie")) return [0.76, 0.44, 0.42];
  if (n.includes("arch")) return [0.78, 0.68, 0.52];
  if (n.includes("lamp")) return [0.90, 0.78, 0.40];
  return PART_PALETTE[idx % PART_PALETTE.length];
}

function pickTriColor(
  cx: number,
  cy: number,
  cz: number,
  fallback: [number, number, number],
  rules: ColorRule[],
): [number, number, number] {
  let col = fallback;
  for (let i = 0; i < rules.length; i++) {
    const r = rules[i];
    if (
      cx >= r.min[0] && cx <= r.max[0] &&
      cy >= r.min[1] && cy <= r.max[1] &&
      cz >= r.min[2] && cz <= r.max[2]
    ) {
      col = r.color;
    }
  }
  return col;
}

function parseStl(
  buf: ArrayBuffer,
  name: string,
  baseColor: [number, number, number],
  zOffset = 0,
  colorRules: ColorRule[] = [],
): ParsedStl {
  const bytes = new Uint8Array(buf);
  let isBinary = false;
  if (bytes.byteLength >= 84) {
    const view = new DataView(buf);
    const triCount = view.getUint32(80, true);
    if (84 + triCount * 50 === bytes.byteLength) isBinary = true;
  }

  // Three-point directional lighting for crisp 3D clay/sculpture shading
  const light1 = [0.45, -0.55, 0.70];
  const light2 = [-0.60, 0.40, 0.45];
  const shadeNormal = (nx: number, ny: number, nz: number, col: [number, number, number]): [number, number, number] => {
    const len = Math.hypot(nx, ny, nz) || 1;
    const x = nx / len, y = ny / len, z = nz / len;
    const d1 = Math.max(0, x * light1[0] + y * light1[1] + z * light1[2]);
    const d2 = Math.max(0, x * light2[0] + y * light2[1] + z * light2[2]);
    const k = Math.min(1.18, 0.34 + 0.62 * d1 + 0.24 * d2);
    return [col[0] * k, col[1] * k, col[2] * k];
  };

  let minX = Infinity, minY = Infinity, minZ = Infinity;
  let maxX = -Infinity, maxY = -Infinity, maxZ = -Infinity;

  if (isBinary) {
    const view = new DataView(buf);
    const triCount = view.getUint32(80, true);
    const out = new Float32Array(triCount * 18);
    let o = 0;
    for (let i = 0; i < triCount; i++) {
      const off = 84 + i * 50;
      const ax = view.getFloat32(off + 12, true), ay = view.getFloat32(off + 16, true), rawAz = view.getFloat32(off + 20, true);
      const bx = view.getFloat32(off + 24, true), by = view.getFloat32(off + 28, true), rawBz = view.getFloat32(off + 32, true);
      const cx = view.getFloat32(off + 36, true), cy = view.getFloat32(off + 40, true), rawCz = view.getFloat32(off + 44, true);
      const az = rawAz + zOffset, bz = rawBz + zOffset, cz = rawCz + zOffset;
      const ux = bx - ax, uy = by - ay, uz = bz - az;
      const vx = cx - ax, vy = cy - ay, vz = cz - az;
      const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
      const nlen = Math.hypot(nx, ny, nz) || 1;
      const triBase = colorRules.length
        ? pickTriColor(
            (ax + bx + cx) / 3 - (0.15 * nx) / nlen,
            (ay + by + cy) / 3 - (0.15 * ny) / nlen,
            (rawAz + rawBz + rawCz) / 3 - (0.15 * nz) / nlen,
            baseColor,
            colorRules,
          )
        : baseColor;
      const [r, g, b] = shadeNormal(nx, ny, nz, triBase);
      out[o++] = ax; out[o++] = ay; out[o++] = az; out[o++] = r; out[o++] = g; out[o++] = b;
      out[o++] = bx; out[o++] = by; out[o++] = bz; out[o++] = r; out[o++] = g; out[o++] = b;
      out[o++] = cx; out[o++] = cy; out[o++] = cz; out[o++] = r; out[o++] = g; out[o++] = b;
      minX = Math.min(minX, ax, bx, cx); maxX = Math.max(maxX, ax, bx, cx);
      minY = Math.min(minY, ay, by, cy); maxY = Math.max(maxY, ay, by, cy);
      minZ = Math.min(minZ, az, bz, cz); maxZ = Math.max(maxZ, az, bz, cz);
    }
    return { name, verts: out, triCount, min: [minX, minY, minZ], max: [maxX, maxY, maxZ] };
  }

  // ASCII STL parser
  const text = new TextDecoder().decode(bytes);
  const nums: number[] = [];
  const re = /vertex\s+([+-]?\d*\.?\d+(?:[eE][+-]?\d+)?)\s+([+-]?\d*\.?\d+(?:[eE][+-]?\d+)?)\s+([+-]?\d*\.?\d+(?:[eE][+-]?\d+)?)/g;
  let m: RegExpExecArray | null;
  while ((m = re.exec(text)) !== null) {
    nums.push(parseFloat(m[1]), parseFloat(m[2]), parseFloat(m[3]));
  }
  const triCount = Math.floor(nums.length / 9);
  const out = new Float32Array(triCount * 18);
  let o = 0;
  for (let i = 0; i < triCount; i++) {
    const p = i * 9;
    const ax = nums[p], ay = nums[p + 1], rawAz = nums[p + 2];
    const bx = nums[p + 3], by = nums[p + 4], rawBz = nums[p + 5];
    const cx = nums[p + 6], cy = nums[p + 7], rawCz = nums[p + 8];
    const az = rawAz + zOffset, bz = rawBz + zOffset, cz = rawCz + zOffset;
    const ux = bx - ax, uy = by - ay, uz = bz - az;
    const vx = cx - ax, vy = cy - ay, vz = cz - az;
    const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
    const nlen = Math.hypot(nx, ny, nz) || 1;
    const triBase = colorRules.length
      ? pickTriColor(
          (ax + bx + cx) / 3 - (0.15 * nx) / nlen,
          (ay + by + cy) / 3 - (0.15 * ny) / nlen,
          (rawAz + rawBz + rawCz) / 3 - (0.15 * nz) / nlen,
          baseColor,
          colorRules,
        )
      : baseColor;
    const [r, g, b] = shadeNormal(nx, ny, nz, triBase);
    out[o++] = ax; out[o++] = ay; out[o++] = az; out[o++] = r; out[o++] = g; out[o++] = b;
    out[o++] = bx; out[o++] = by; out[o++] = bz; out[o++] = r; out[o++] = g; out[o++] = b;
    out[o++] = cx; out[o++] = cy; out[o++] = cz; out[o++] = r; out[o++] = g; out[o++] = b;
    minX = Math.min(minX, ax, bx, cx); maxX = Math.max(maxX, ax, bx, cx);
    minY = Math.min(minY, ay, by, cy); maxY = Math.max(maxY, ay, by, cy);
    minZ = Math.min(minZ, az, bz, cz); maxZ = Math.max(maxZ, az, bz, cz);
  }
  return {
    name,
    verts: out,
    triCount,
    min: triCount ? [minX, minY, minZ] : [0, 0, 0],
    max: triCount ? [maxX, maxY, maxZ] : [0, 0, 0],
  };
}

export function PrintablePanel() {
  const [files, setFiles] = useState<PrintableFile[]>([]);
  const [hidden, setHidden] = useState<Record<string, boolean>>({});
  const [exploded, setExploded] = useState(false);
  const [painted, setPainted] = useState(true);
  const [live, setLive] = useState(true);
  const [lastUpdated, setLastUpdated] = useState<string>("");
  const [parsed, setParsed] = useState<ParsedStl[]>([]);
  const revRef = useRef<string>("");
  const rawCacheRef = useRef<Map<string, { mtimeMs: number; buf: ArrayBuffer }>>(new Map());

  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const camRef = useRef({ yaw: 0.55, pitch: 0.48, dist: 280, dragging: false, lastX: 0, lastY: 0 });
  const glRef = useRef<{ gl: WebGLRenderingContext; program: WebGLProgram; vbo: WebGLBuffer; count: number; center: [number, number, number] } | null>(null);

  const fetchPrintable = useCallback(async (force = false) => {
    try {
      const res = await fetch("/api/printable", { cache: "no-store" });
      if (!res.ok) return;
      const data = (await res.json()) as { files: PrintableFile[]; rev: string; hasColors?: boolean };
      if (!force && data.rev === revRef.current) return;
      revRef.current = data.rev;
      setFiles(data.files);

      let colorRules: ColorRule[] = [];
      if (painted && data.hasColors) {
        try {
          const cres = await fetch(`/api/printable?file=preview_colors.json&t=${Date.now()}`, { cache: "no-store" });
          if (cres.ok) {
            const cjson = (await cres.json()) as { rules?: ColorRule[] };
            colorRules = cjson.rules ?? [];
          }
        } catch {
          colorRules = [];
        }
      }

      const results: ParsedStl[] = [];
      for (let i = 0; i < data.files.length; i++) {
        const f = data.files[i];
        const cached = rawCacheRef.current.get(f.name);
        let buf: ArrayBuffer;
        if (cached && cached.mtimeMs === f.mtimeMs) {
          buf = cached.buf;
        } else {
          const fres = await fetch(`/api/printable?file=${encodeURIComponent(f.name)}&t=${f.mtimeMs}`, { cache: "no-store" });
          if (!fres.ok) continue;
          buf = await fres.arrayBuffer();
          rawCacheRef.current.set(f.name, { mtimeMs: f.mtimeMs, buf });
        }
        const lower = f.name.toLowerCase();
        const zOff = !exploded
          ? 0
          : lower.includes("plinth") || lower.includes("base") || lower.includes("pulley") || lower.includes("roller") || lower.includes("bogie")
            ? 0
            : lower.includes("deck") || lower.includes("lid")
              ? 24
              : 52;
        const fileRules = colorRules.filter((r) => !r.file || r.file === f.name);
        results.push(parseStl(buf, f.name, colorForPart(f.name, i), zOff, fileRules));
      }
      setParsed(results);
      setLastUpdated(new Date().toLocaleTimeString());
    } catch {
      // Ignore transient write errors while OpenSCAD is mid-export
    }
  }, [exploded, painted]);

  useEffect(() => {
    fetchPrintable(true);
  }, [fetchPrintable]);

  useEffect(() => {
    if (!live) return;
    const id = setInterval(() => fetchPrintable(false), 2500);
    return () => clearInterval(id);
  }, [live, fetchPrintable]);

  const visibleParts = useMemo(() => parsed.filter((p) => !hidden[p.name]), [parsed, hidden]);
  const totalTris = useMemo(() => visibleParts.reduce((s, p) => s + p.triCount, 0), [visibleParts]);

  const bounds = useMemo(() => {
    if (visibleParts.length === 0) return { min: [0, 0, 0] as [number, number, number], max: [150, 80, 80] as [number, number, number] };
    const min: [number, number, number] = [Infinity, Infinity, Infinity];
    const max: [number, number, number] = [-Infinity, -Infinity, -Infinity];
    for (const p of visibleParts) {
      for (let a = 0; a < 3; a++) {
        min[a] = Math.min(min[a], p.min[a]);
        max[a] = Math.max(max[a], p.max[a]);
      }
    }
    return { min, max };
  }, [visibleParts]);

  useEffect(() => {
    const st = glRef.current;
    if (!st) return;
    const totalFloats = visibleParts.reduce((s, p) => s + p.verts.length, 0);
    const merged = new Float32Array(totalFloats);
    let offset = 0;
    for (const p of visibleParts) {
      merged.set(p.verts, offset);
      offset += p.verts.length;
    }
    st.gl.bindBuffer(st.gl.ARRAY_BUFFER, st.vbo);
    st.gl.bufferData(st.gl.ARRAY_BUFFER, merged, st.gl.STATIC_DRAW);
    st.count = totalFloats / 6;
    st.center = [
      (bounds.min[0] + bounds.max[0]) / 2,
      (bounds.min[1] + bounds.max[1]) / 2,
      (bounds.min[2] + bounds.max[2]) / 2,
    ];
  }, [visibleParts, bounds]);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const gl = canvas.getContext("webgl", { antialias: true, alpha: false });
    if (!gl) return;

    const compile = (type: number, source: string) => {
      const sh = gl.createShader(type)!;
      gl.shaderSource(sh, source);
      gl.compileShader(sh);
      return sh;
    };
    const program = gl.createProgram()!;
    gl.attachShader(
      program,
      compile(
        gl.VERTEX_SHADER,
        `attribute vec3 aPos; attribute vec3 aColor; uniform mat4 uMVP; varying vec3 vColor;
         void main() { gl_Position = uMVP * vec4(aPos, 1.0); vColor = aColor; }`,
      ),
    );
    gl.attachShader(
      program,
      compile(
        gl.FRAGMENT_SHADER,
        `precision mediump float; varying vec3 vColor; void main() { gl_FragColor = vec4(vColor, 1.0); }`,
      ),
    );
    gl.linkProgram(program);

    const vbo = gl.createBuffer()!;
    glRef.current = { gl, program, vbo, count: 0, center: [75, 34, 38] };

    const resize = () => {
      const rect = canvas.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.max(1, Math.floor(rect.width * dpr));
      canvas.height = Math.max(1, Math.floor(rect.height * dpr));
    };
    resize();
    const ro = new ResizeObserver(resize);
    ro.observe(canvas);

    let raf = 0;
    const draw = () => {
      const st = glRef.current;
      if (st) {
        gl.viewport(0, 0, canvas.width, canvas.height);
        gl.clearColor(0.067, 0.082, 0.106, 1);
        gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
        if (st.count > 0) {
          const cam = camRef.current;
          const [cx, cy, cz] = st.center;
          const eye: [number, number, number] = [
            cx + cam.dist * Math.cos(cam.pitch) * Math.sin(cam.yaw),
            cy - cam.dist * Math.cos(cam.pitch) * Math.cos(cam.yaw),
            cz + cam.dist * Math.sin(cam.pitch),
          ];
          const mvp = mulMat4(
            perspective(0.72, canvas.width / Math.max(1, canvas.height), 2, 1200),
            lookAt(eye, [cx, cy, cz], [0, 0, 1]),
          );
          gl.enable(gl.DEPTH_TEST);
          gl.useProgram(st.program);
          gl.uniformMatrix4fv(gl.getUniformLocation(st.program, "uMVP"), false, mvp);
          gl.bindBuffer(gl.ARRAY_BUFFER, st.vbo);
          const pos = gl.getAttribLocation(st.program, "aPos");
          const col = gl.getAttribLocation(st.program, "aColor");
          gl.enableVertexAttribArray(pos);
          gl.enableVertexAttribArray(col);
          gl.vertexAttribPointer(pos, 3, gl.FLOAT, false, 24, 0);
          gl.vertexAttribPointer(col, 3, gl.FLOAT, false, 24, 12);
          gl.drawArrays(gl.TRIANGLES, 0, st.count);
        }
      }
      raf = requestAnimationFrame(draw);
    };
    raf = requestAnimationFrame(draw);
    return () => {
      cancelAnimationFrame(raf);
      ro.disconnect();
    };
  }, []);

  const sizeX = (bounds.max[0] - bounds.min[0]).toFixed(1);
  const sizeY = (bounds.max[1] - bounds.min[1]).toFixed(1);
  const sizeZ = (bounds.max[2] - bounds.min[2]).toFixed(1);

  return (
    <div className="grid grid-cols-1 gap-4 lg:grid-cols-12">
      <div className="lg:col-span-9">
        <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
          <div className="flex items-center gap-2">
            <span className={`inline-flex items-center gap-1.5 rounded-full px-2.5 py-0.5 text-[11px] font-medium ${live ? "bg-emerald-500/15 text-emerald-300 ring-1 ring-emerald-500/30" : "bg-slate-800 text-slate-400"}`}>
              <Radio className={`h-3 w-3 ${live ? "animate-pulse" : ""}`} />
              {live ? "Live watching print/*.stl (2.5 s)" : "Auto-watch paused"}
            </span>
            {lastUpdated && <span className="text-xs text-slate-500">Updated {lastUpdated}</span>}
          </div>
          <div className="flex items-center gap-2">
            <button
              type="button"
              onClick={() => setPainted((p) => !p)}
              className={`flex items-center gap-1.5 rounded-lg border px-2.5 py-1.5 text-xs font-medium transition ${
                painted ? "border-sky-400 bg-sky-400/20 text-sky-200" : "border-slate-700 bg-slate-900 text-slate-300 hover:border-slate-500"
              }`}
            >
              <Paintbrush className="h-3.5 w-3.5" />
              {painted ? "Painted Preview" : "Raw Clay"}
            </button>
            <button
              type="button"
              onClick={() => setExploded((e) => !e)}
              className={`flex items-center gap-1.5 rounded-lg border px-2.5 py-1.5 text-xs font-medium transition ${
                exploded ? "border-amber-400 bg-amber-400 text-slate-950" : "border-slate-700 bg-slate-900 text-slate-200 hover:border-slate-500"
              }`}
            >
              <Layers className="h-3.5 w-3.5" />
              {exploded ? "Exploded View" : "Assembled View"}
            </button>
            <button
              type="button"
              onClick={() => setLive((v) => !v)}
              className="rounded-lg border border-slate-700 bg-slate-900 px-2.5 py-1.5 text-xs font-medium text-slate-200 hover:border-slate-500"
            >
              {live ? "Pause Live" : "Resume Live"}
            </button>
            <button
              type="button"
              onClick={() => fetchPrintable(true)}
              className="flex items-center gap-1 rounded-lg border border-slate-700 bg-slate-900 px-2.5 py-1.5 text-xs font-medium text-slate-200 hover:border-amber-400/60"
            >
              <RefreshCw className="h-3.5 w-3.5" />
              Reload STLs
            </button>
          </div>
        </div>

        <div className="relative h-[640px] w-full overflow-hidden rounded-xl border border-slate-800 bg-[#11151b]">
          <canvas
            ref={canvasRef}
            className="block h-full w-full cursor-grab active:cursor-grabbing"
            onPointerDown={(e) => {
              e.currentTarget.setPointerCapture(e.pointerId);
              camRef.current.dragging = true;
              camRef.current.lastX = e.clientX;
              camRef.current.lastY = e.clientY;
            }}
            onPointerUp={() => {
              camRef.current.dragging = false;
            }}
            onPointerMove={(e) => {
              const cam = camRef.current;
              if (!cam.dragging) return;
              cam.yaw -= (e.clientX - cam.lastX) * 0.008;
              cam.pitch = Math.min(1.42, Math.max(-0.4, cam.pitch - (e.clientY - cam.lastY) * 0.008));
              cam.lastX = e.clientX;
              cam.lastY = e.clientY;
            }}
            onWheel={(e) => {
              camRef.current.dist = Math.min(600, Math.max(60, camRef.current.dist + e.deltaY * 0.25));
            }}
          />
          {files.length === 0 && (
            <div className="pointer-events-none absolute inset-0 flex flex-col items-center justify-center p-6 text-center">
              <p className="text-sm font-medium text-slate-200">Waiting for printable STL meshes in <code>projects/system-diorama/print/</code>…</p>
              <p className="mt-1.5 max-w-md text-xs text-slate-400">
                As the <strong>3d Modeler</strong> agent exports each STL part, it will automatically appear here in real time.
              </p>
            </div>
          )}
          <div className="pointer-events-none absolute left-3 top-3 rounded-lg border border-slate-700/70 bg-slate-950/75 px-3 py-1.5 text-xs text-slate-300 backdrop-blur">
            Drag to orbit · Scroll to zoom · {totalTris.toLocaleString()} triangles
            {visibleParts.length > 0 && ` · ${sizeX} × ${sizeY} × ${sizeZ} mm`}
          </div>
          <button
            type="button"
            onClick={() => {
              camRef.current.yaw = 0.55;
              camRef.current.pitch = 0.48;
              camRef.current.dist = 280;
            }}
            className="absolute right-3 top-3 flex items-center gap-1.5 rounded-lg border border-slate-700/80 bg-slate-900/85 px-2.5 py-1.5 text-xs text-slate-200 backdrop-blur hover:border-amber-400/60 hover:text-amber-300"
          >
            <RotateCcw className="h-3.5 w-3.5" />
            Reset view
          </button>
        </div>
      </div>

      <aside className="flex h-[680px] flex-col rounded-xl border border-slate-800 bg-slate-900/70 p-4 lg:col-span-3">
        <h2 className="mb-1 text-xs font-semibold uppercase tracking-wider text-slate-400">
          Printable STL Parts ({files.length})
        </h2>
        <p className="mb-3 text-[11px] text-slate-500">
          Bambu Lab A1 mini · 180 × 180 × 180 mm · 0.4 mm nozzle
        </p>

        <div className="min-h-0 flex-1 space-y-1.5 overflow-y-auto pr-1">
          {files.length === 0 ? (
            <div className="rounded-lg border border-dashed border-slate-800 p-3 text-xs text-slate-500">
              No <code>.stl</code> files in <code>print/</code> yet.
            </div>
          ) : (
            files.map((f, idx) => {
              const p = parsed.find((x) => x.name === f.name);
              const isHidden = !!hidden[f.name];
              const col = colorForPart(f.name, idx);
              const swatch = `rgb(${Math.round(col[0] * 255)}, ${Math.round(col[1] * 255)}, ${Math.round(col[2] * 255)})`;
              return (
                <button
                  key={f.name}
                  type="button"
                  onClick={() => setHidden((prev) => ({ ...prev, [f.name]: !prev[f.name] }))}
                  className={`flex w-full items-center justify-between gap-2 rounded-lg border px-2.5 py-2 text-left text-xs transition ${
                    isHidden
                      ? "border-slate-800/60 bg-slate-950/30 text-slate-500 opacity-60"
                      : "border-slate-800 bg-slate-950/70 text-slate-200 hover:border-amber-400/50"
                  }`}
                >
                  <div className="min-w-0 flex-1">
                    <div className="flex items-center gap-2">
                      <span className="h-2.5 w-2.5 shrink-0 rounded-full" style={{ backgroundColor: swatch }} />
                      <span className="truncate font-mono text-[11px] font-medium">{f.name}</span>
                    </div>
                    <div className="mt-0.5 pl-4 text-[10px] text-slate-500">
                      {p ? `${p.triCount.toLocaleString()} tris` : "loading…"} · {(f.size / 1024).toFixed(0)} KB
                    </div>
                  </div>
                  {isHidden ? <EyeOff className="h-3.5 w-3.5 shrink-0" /> : <Eye className="h-3.5 w-3.5 shrink-0 text-amber-400" />}
                </button>
              );
            })
          )}
        </div>
      </aside>
    </div>
  );
}
