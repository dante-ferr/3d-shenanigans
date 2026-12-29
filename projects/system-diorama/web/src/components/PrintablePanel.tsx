"use client";

import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { Cpu, Crosshair, Eye, EyeOff, Layers, Paintbrush, Radio, RefreshCw, RotateCcw } from "lucide-react";
import { getCameraMVP, poseFromTarget, useFreeCamera } from "@/lib/camera";
import { buildOverlayMesh, type PrintableOverlayPayload } from "@/lib/electronicsOverlay";
import { invertMat4 } from "@/lib/webgl";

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
  volCm3: number;
  grams: number;
  minutes: number;
  min: [number, number, number];
  max: [number, number, number];
}

interface PrintPlanStl {
  plate: number;
  nozzle: string;
  nozzle_mm: number;
  grams: number;
  minutes: number;
  vol_cm3: number;
}

interface PrintPlan {
  printer: { name: string; build_volume_mm: number[]; nozzles_mm: number[] };
  source_stl_count: number;
  total_grams: number;
  total_minutes: number;
  stls: Record<string, PrintPlanStl>;
}

function applyPrintPlan(part: ParsedStl, plan: PrintPlan | null): ParsedStl {
  const stats = plan?.stls[part.name];
  if (!stats) return { ...part, grams: 0, minutes: 0 };
  return { ...part, grams: stats.grams, minutes: stats.minutes };
}

function formatPlanGrams(grams: number): string {
  return (Math.floor(grams * 10 + 0.5) / 10).toFixed(1);
}

function formatDuration(totalMin: number): string {
  const rounded = Math.round(totalMin);
  if (rounded < 60) return `${rounded}m`;
  const h = Math.floor(rounded / 60);
  const m = rounded % 60;
  return m === 0 ? `${h}h` : `${h}h ${m}m`;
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
    let vol6 = 0;
    for (let i = 0; i < triCount; i++) {
      const off = 84 + i * 50;
      const ax = view.getFloat32(off + 12, true), ay = view.getFloat32(off + 16, true), rawAz = view.getFloat32(off + 20, true);
      const bx = view.getFloat32(off + 24, true), by = view.getFloat32(off + 28, true), rawBz = view.getFloat32(off + 32, true);
      const cx = view.getFloat32(off + 36, true), cy = view.getFloat32(off + 40, true), rawCz = view.getFloat32(off + 44, true);
      vol6 += ax * (by * rawCz - rawBz * cy) + ay * (rawBz * cx - bx * rawCz) + rawAz * (bx * cy - by * cx);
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
    const volCm3 = Math.abs(vol6) / 6000;
    return {
      name,
      verts: out,
      triCount,
      volCm3,
      grams: 0,
      minutes: 0,
      min: [minX, minY, minZ],
      max: [maxX, maxY, maxZ],
    };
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
  let vol6 = 0;
  for (let i = 0; i < triCount; i++) {
    const p = i * 9;
    const ax = nums[p], ay = nums[p + 1], rawAz = nums[p + 2];
    const bx = nums[p + 3], by = nums[p + 4], rawBz = nums[p + 5];
    const cx = nums[p + 6], cy = nums[p + 7], rawCz = nums[p + 8];
    vol6 += ax * (by * rawCz - rawBz * cy) + ay * (rawBz * cx - bx * rawCz) + rawAz * (bx * cy - by * cx);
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
  const volCm3 = Math.abs(vol6) / 6000;
  return {
    name,
    verts: out,
    triCount,
    volCm3,
    grams: 0,
    minutes: 0,
    min: triCount ? [minX, minY, minZ] : [0, 0, 0],
    max: triCount ? [maxX, maxY, maxZ] : [0, 0, 0],
  };
}

function rayIntersectsAabb(
  ox: number, oy: number, oz: number,
  dx: number, dy: number, dz: number,
  min: [number, number, number],
  max: [number, number, number],
): number | null {
  let tmin = -Infinity;
  let tmax = Infinity;
  const orig = [ox, oy, oz];
  const dir = [dx, dy, dz];
  for (let a = 0; a < 3; a++) {
    if (Math.abs(dir[a]) < 1e-9) {
      if (orig[a] < min[a] || orig[a] > max[a]) return null;
    } else {
      let t1 = (min[a] - orig[a]) / dir[a];
      let t2 = (max[a] - orig[a]) / dir[a];
      if (t1 > t2) {
        const tmp = t1;
        t1 = t2;
        t2 = tmp;
      }
      if (t1 > tmin) tmin = t1;
      if (t2 < tmax) tmax = t2;
      if (tmin > tmax) return null;
    }
  }
  if (tmax < 0) return null;
  return tmin > 0 ? tmin : 0;
}

function pickStlPart(
  ndcX: number,
  ndcY: number,
  mvp: Float32Array,
  parts: ParsedStl[],
): string | null {
  const inv = invertMat4(mvp);
  if (!inv) return null;
  const unproj = (z: number): [number, number, number] => {
    const x = inv[0] * ndcX + inv[4] * ndcY + inv[8] * z + inv[12];
    const y = inv[1] * ndcX + inv[5] * ndcY + inv[9] * z + inv[13];
    const zz = inv[2] * ndcX + inv[6] * ndcY + inv[10] * z + inv[14];
    const w = inv[3] * ndcX + inv[7] * ndcY + inv[11] * z + inv[15];
    return [x / w, y / w, zz / w];
  };
  const [ox, oy, oz] = unproj(-1);
  const [fx, fy, fz] = unproj(1);
  const dx = fx - ox;
  const dy = fy - oy;
  const dz = fz - oz;

  const candidates: Array<{ part: ParsedStl; tMin: number }> = [];
  for (let i = 0; i < parts.length; i++) {
    const p = parts[i];
    if (p.triCount === 0) continue;
    const t = rayIntersectsAabb(ox, oy, oz, dx, dy, dz, p.min, p.max);
    if (t !== null) candidates.push({ part: p, tMin: t });
  }
  if (candidates.length === 0) return null;
  candidates.sort((a, b) => a.tMin - b.tMin);

  let bestT = Infinity;
  let bestName: string | null = null;
  const EPS = 1e-7;

  for (let c = 0; c < candidates.length; c++) {
    const { part, tMin } = candidates[c];
    if (tMin >= bestT) break;
    const v = part.verts;
    for (let i = 0; i < v.length; i += 18) {
      const ax = v[i], ay = v[i + 1], az = v[i + 2];
      const e1x = v[i + 6] - ax, e1y = v[i + 7] - ay, e1z = v[i + 8] - az;
      const e2x = v[i + 12] - ax, e2y = v[i + 13] - ay, e2z = v[i + 14] - az;
      const px = dy * e2z - dz * e2y;
      const py = dz * e2x - dx * e2z;
      const pz = dx * e2y - dy * e2x;
      const det = e1x * px + e1y * py + e1z * pz;
      if (det > -EPS && det < EPS) continue;
      const invDet = 1 / det;
      const tx = ox - ax, ty = oy - ay, tz = oz - az;
      const u = (tx * px + ty * py + tz * pz) * invDet;
      if (u < 0 || u > 1) continue;
      const qx = ty * e1z - tz * e1y;
      const qy = tz * e1x - tx * e1z;
      const qz = tx * e1y - ty * e1x;
      const w = (dx * qx + dy * qy + dz * qz) * invDet;
      if (w < 0 || u + w > 1) continue;
      const t = (e2x * qx + e2y * qy + e2z * qz) * invDet;
      if (t > EPS && t < bestT) {
        bestT = t;
        bestName = part.name;
      }
    }
  }
  return bestName;
}

export function PrintablePanel() {
  const [files, setFiles] = useState<PrintableFile[]>([]);
  const [hidden, setHidden] = useState<Record<string, boolean>>({});
  const [exploded, setExploded] = useState(false);
  const [boxOnly, setBoxOnly] = useState(false);
  const [showElectronics, setShowElectronics] = useState(false);
  const [overlayData, setOverlayData] = useState<PrintableOverlayPayload | null>(null);
  const [painted, setPainted] = useState(true);
  const [hoverHighlight, setHoverHighlight] = useState(true);
  const [hoveredPart, setHoveredPart] = useState<string | null>(null);
  const [selectedPart, setSelectedPart] = useState<string | null>(null);
  const [live, setLive] = useState(true);
  const [lastUpdated, setLastUpdated] = useState<string>("");
  const [parsed, setParsed] = useState<ParsedStl[]>([]);
  const [printPlan, setPrintPlan] = useState<PrintPlan | null>(null);
  const revRef = useRef<string>("");
  const rawCacheRef = useRef<Map<string, { mtimeMs: number; buf: ArrayBuffer }>>(new Map());
  const hoveredPartRef = useRef<string | null>(null);
  const itemRefs = useRef<Record<string, HTMLButtonElement | null>>({});

  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const hasInitCenterRef = useRef(false);
  const mvpRef = useRef<Float32Array | null>(null);
  const glRef = useRef<{ gl: WebGLRenderingContext; program: WebGLProgram; vbo: WebGLBuffer; count: number } | null>(null);

  const fetchPrintable = useCallback(async (force = false) => {
    try {
      const res = await fetch("/api/printable", { cache: "no-store" });
      if (!res.ok) return;
      const data = (await res.json()) as {
        files: PrintableFile[];
        rev: string;
        hasColors?: boolean;
        hasPrintPlan?: boolean;
      };
      if (!force && data.rev === revRef.current) return;
      revRef.current = data.rev;
      setFiles(data.files);

      let plan: PrintPlan | null = null;
      if (data.hasPrintPlan) {
        try {
          const pres = await fetch(`/api/printable?file=print_plan.json&t=${Date.now()}`, { cache: "no-store" });
          if (pres.ok) plan = (await pres.json()) as PrintPlan;
        } catch {
          plan = null;
        }
      }
      setPrintPlan(plan);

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
            : lower.includes("harness")
              ? 12
              : lower.includes("deck") || lower.includes("lid")
                ? 28
                : 56;
        const fileRules = colorRules.filter((r) => !r.file || r.file === f.name);
        results.push(applyPrintPlan(parseStl(buf, f.name, colorForPart(f.name, i), zOff, fileRules), plan));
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
    if (!showElectronics || overlayData) return;
    let cancelled = false;
    fetch("/api/printable-overlay", { cache: "no-store" })
      .then((res) => (res.ok ? res.json() : null))
      .then((data: PrintableOverlayPayload | null) => {
        if (!cancelled && data) setOverlayData(data);
      })
      .catch(() => {
        // Ignore transient fetch errors
      });
    return () => {
      cancelled = true;
    };
  }, [showElectronics, overlayData]);

  useEffect(() => {
    if (!live) return;
    const id = setInterval(() => fetchPrintable(false), 2500);
    return () => clearInterval(id);
  }, [live, fetchPrintable]);

  useEffect(() => {
    if (!hoverHighlight) {
      hoveredPartRef.current = null;
      setHoveredPart(null);
    }
  }, [hoverHighlight]);

  useEffect(() => {
    if (!hoverHighlight || !hoveredPart) return;
    itemRefs.current[hoveredPart]?.scrollIntoView({ block: "nearest" });
  }, [hoverHighlight, hoveredPart]);

  useEffect(() => {
    if (!selectedPart) return;
    itemRefs.current[selectedPart]?.scrollIntoView({ block: "nearest" });
  }, [selectedPart]);

  const setHoveredIfChanged = useCallback((next: string | null) => {
    if (hoveredPartRef.current === next) return;
    hoveredPartRef.current = next;
    setHoveredPart(next);
  }, []);

  const isTopDecoration = (name: string) => {
    const n = name.toLowerCase();
    return n.startsWith("bldg_") || n.includes("arch") || n === "car.stl" || n.startsWith("city_deck");
  };

  const visibleParts = useMemo(
    () => parsed.filter((p) => !hidden[p.name] && (!boxOnly || !isTopDecoration(p.name))),
    [parsed, hidden, boxOnly],
  );

  // Non-printable visual reference overlay (electronics, 24x WS2812B strips, 3D wires).
  // Strictly excluded from filament grams, print time, bounding box, and STL part list.
  const overlayVerts = useMemo(() => {
    if (!showElectronics || !overlayData) return null;
    return buildOverlayMesh(overlayData, { exploded, boxOnly });
  }, [showElectronics, overlayData, exploded, boxOnly]);

  const initialPose = useMemo(() => poseFromTarget([75, 34, 38], 0.55, 0.48, 280), []);

  const { camRef, reset, step, setDefaults, canvasProps } = useFreeCamera(canvasRef, {
    defaults: initialPose,
    onLeftClick: (ndcX, ndcY) => {
      if (mvpRef.current && visibleParts.length > 0) {
        const hit = pickStlPart(ndcX, ndcY, mvpRef.current, visibleParts);
        setSelectedPart((prev) => (hit && prev === hit ? null : hit));
      }
    },
    onHoverMove: (ndcX, ndcY) => {
      if (hoverHighlight && mvpRef.current && visibleParts.length > 0) {
        setHoveredIfChanged(pickStlPart(ndcX, ndcY, mvpRef.current, visibleParts));
      }
    },
    onHoverLeave: () => {
      setHoveredIfChanged(null);
    },
  });
  const totalTris = useMemo(() => visibleParts.reduce((s, p) => s + p.triCount, 0), [visibleParts]);
  const allPartsVisible = visibleParts.length === files.length && files.length > 0;
  const totalGrams = useMemo(() => {
    if (printPlan && allPartsVisible) return printPlan.total_grams;
    return visibleParts.reduce((s, p) => s + p.grams, 0);
  }, [allPartsVisible, printPlan, visibleParts]);
  const totalVolCm3 = useMemo(() => visibleParts.reduce((s, p) => s + p.volCm3, 0), [visibleParts]);
  const totalMinutes = useMemo(() => {
    if (printPlan && allPartsVisible) return printPlan.total_minutes;
    return visibleParts.reduce((s, p) => s + p.minutes, 0);
  }, [allPartsVisible, printPlan, visibleParts]);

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
    const stlFloats = visibleParts.reduce((s, p) => s + p.verts.length, 0);
    const overlayFloats = overlayVerts ? overlayVerts.length : 0;
    const merged = new Float32Array(stlFloats + overlayFloats);
    let offset = 0;
    for (const p of visibleParts) {
      merged.set(p.verts, offset);
      offset += p.verts.length;
    }
    if (overlayVerts) {
      merged.set(overlayVerts, offset);
    }
    st.gl.bindBuffer(st.gl.ARRAY_BUFFER, st.vbo);
    st.gl.bufferData(st.gl.ARRAY_BUFFER, merged, st.gl.STATIC_DRAW);
    st.count = (stlFloats + overlayFloats) / 6;
    if (visibleParts.length > 0) {
      const center: [number, number, number] = [
        (bounds.min[0] + bounds.max[0]) / 2,
        (bounds.min[1] + bounds.max[1]) / 2,
        (bounds.min[2] + bounds.max[2]) / 2,
      ];
      setDefaults(poseFromTarget(center, 0.55, 0.48, 280), !hasInitCenterRef.current);
      hasInitCenterRef.current = true;
    }
  }, [visibleParts, overlayVerts, bounds, setDefaults]);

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
    glRef.current = { gl, program, vbo, count: 0 };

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
    let last = performance.now();
    const draw = (now: number) => {
      const dt = Math.min(0.05, Math.max(0, (now - last) / 1000));
      last = now;
      step(dt);

      const st = glRef.current;
      if (st) {
        gl.viewport(0, 0, canvas.width, canvas.height);
        gl.clearColor(0.067, 0.082, 0.106, 1);
        gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
        if (st.count > 0) {
          const mvp = getCameraMVP(camRef.current, canvas.width, canvas.height);
          mvpRef.current = mvp;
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
  }, [camRef, step]);

  const sizeX = (bounds.max[0] - bounds.min[0]).toFixed(1);
  const sizeY = (bounds.max[1] - bounds.min[1]).toFixed(1);
  const sizeZ = (bounds.max[2] - bounds.min[2]).toFixed(1);

  return (
    <div className="grid grid-cols-1 gap-4 lg:h-[calc(100vh-132px)] lg:min-h-[720px] lg:grid-cols-[minmax(0,1fr)_280px] xl:grid-cols-[minmax(0,1fr)_300px]">
      <div className="flex min-h-0 flex-col">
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
              onClick={() => setHoverHighlight((h) => !h)}
              className={`flex items-center gap-1.5 rounded-lg border px-2.5 py-1.5 text-xs font-medium transition ${
                hoverHighlight ? "border-amber-400/70 bg-amber-400/15 text-amber-200" : "border-slate-700 bg-slate-900 text-slate-300 hover:border-slate-500"
              }`}
              title="Highlight the hovered 3D part in the sidebar list"
            >
              <Crosshair className="h-3.5 w-3.5" />
              Hover Highlight
            </button>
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
              onClick={() => setBoxOnly((b) => !b)}
              className={`flex items-center gap-1.5 rounded-lg border px-2.5 py-1.5 text-xs font-medium transition ${
                boxOnly ? "border-teal-400 bg-teal-400/20 text-teal-200" : "border-slate-700 bg-slate-900 text-slate-200 hover:border-slate-500"
              }`}
              title="Show only the open diorama box, harness, and drive mechanism (hide lid, buildings, arches & car)"
            >
              {boxOnly ? "Box Only" : "Box + City"}
            </button>
            <button
              type="button"
              onClick={() => setShowElectronics((v) => !v)}
              className={`flex items-center gap-1.5 rounded-lg border px-2.5 py-1.5 text-xs font-medium transition ${
                showElectronics ? "border-emerald-400 bg-emerald-400/20 text-emerald-200" : "border-slate-700 bg-slate-900 text-slate-200 hover:border-slate-500"
              }`}
              title="Toggle non-printable 3D reference overlay: purchased electronics, 24× WS2812B LED strips, and 3D routed wires"
            >
              <Cpu className="h-3.5 w-3.5" />
              Electronics &amp; Wires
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

        <div className="relative h-[680px] w-full overflow-hidden rounded-xl border border-slate-800 bg-[#11151b] lg:h-auto lg:min-h-0 lg:flex-1">
          <canvas
            ref={canvasRef}
            className="block h-full w-full cursor-grab outline-none focus:ring-1 focus:ring-inset focus:ring-amber-400/40"
            {...canvasProps}
          />
          {files.length === 0 && (
            <div className="pointer-events-none absolute inset-0 flex flex-col items-center justify-center p-6 text-center">
              <p className="text-sm font-medium text-slate-200">Waiting for printable STL meshes in <code>projects/system-diorama/print/</code>…</p>
              <p className="mt-1.5 max-w-md text-xs text-slate-400">
                As the <strong>3d Modeler</strong> agent exports each STL part, it will automatically appear here in real time.
              </p>
            </div>
          )}
          <div className="pointer-events-none absolute left-3 top-3 max-w-[calc(100%-130px)] rounded-lg border border-slate-700/70 bg-slate-950/75 px-3 py-1.5 text-xs text-slate-300 backdrop-blur">
            Drag to look · WASD / Arrows move · Space up · Shift down · Scroll forward/back · Click select · {totalTris.toLocaleString()} tris
            {visibleParts.length > 0 && ` · ${sizeX} × ${sizeY} × ${sizeZ} mm`}
          </div>
          {(selectedPart || (hoverHighlight && hoveredPart)) && (
            <div className="absolute bottom-3 left-3 flex flex-wrap items-center gap-2">
              {selectedPart && (
                <div className="flex items-center gap-1.5 rounded-lg border border-sky-400/60 bg-slate-950/90 px-3 py-1.5 font-mono text-xs text-sky-200 backdrop-blur">
                  <span className="text-[10px] font-sans font-medium uppercase tracking-wide text-sky-400">Selected</span>
                  <span>{selectedPart}</span>
                  <button
                    type="button"
                    onClick={() => setSelectedPart(null)}
                    className="ml-1 rounded px-1 text-sky-400 transition hover:bg-sky-400/20 hover:text-sky-100"
                    aria-label="Clear selection"
                    title="Clear selection"
                  >
                    ×
                  </button>
                </div>
              )}
              {hoverHighlight && hoveredPart && hoveredPart !== selectedPart && (
                <div className="pointer-events-none rounded-lg border border-amber-400/50 bg-slate-950/85 px-3 py-1.5 font-mono text-xs text-amber-200 backdrop-blur">
                  {hoveredPart}
                </div>
              )}
            </div>
          )}
          <button
            type="button"
            onClick={reset}
            title="Reset camera (R)"
            className="absolute right-3 top-3 flex items-center gap-1.5 rounded-lg border border-slate-700/80 bg-slate-900/85 px-2.5 py-1.5 text-xs text-slate-200 backdrop-blur hover:border-amber-400/60 hover:text-amber-300"
          >
            <RotateCcw className="h-3.5 w-3.5" />
            Reset view
          </button>
        </div>
      </div>

      <aside className="flex h-[520px] min-h-0 flex-col rounded-xl border border-slate-800 bg-slate-900/70 p-4 lg:h-auto">
        <h2 className="mb-1 text-xs font-semibold uppercase tracking-wider text-slate-400">
          Printable STL Parts ({files.length})
        </h2>
        <p className="mb-2.5 text-[11px] text-slate-500">
          Bambu Lab A1 mini · 180 × 180 × 180 mm · hybrid 0.4 mm + 0.2 mm nozzles
        </p>

        <div className="mb-3 rounded-lg border border-amber-400/25 bg-slate-950/80 p-2.5">
          <div className="flex items-baseline justify-between">
            <span className="text-[11px] font-medium text-slate-400">Est. PLA / Time</span>
            <span className="font-mono text-sm font-bold text-amber-300">
              {printPlan ? `${formatPlanGrams(totalGrams)} g · ~${formatDuration(totalMinutes)}` : "loading plan…"}
            </span>
          </div>
          <div className="mt-1 flex items-center justify-between font-mono text-[10px] text-slate-500">
            <span>{totalVolCm3.toFixed(1)} cm³ mesh</span>
            <span>{printPlan ? `${(Number(formatPlanGrams(totalGrams)) / 10).toFixed(1)}% of 1 kg spool` : "—"}</span>
          </div>
        </div>

        <div className="min-h-0 flex-1 space-y-1.5 overflow-y-auto pr-1">
          {files.length === 0 ? (
            <div className="rounded-lg border border-dashed border-slate-800 p-3 text-xs text-slate-500">
              No <code>.stl</code> files in <code>print/</code> yet.
            </div>
          ) : (
            files.map((f, idx) => {
              const p = parsed.find((x) => x.name === f.name);
              const isHidden = !!hidden[f.name];
              const isSelected = selectedPart === f.name;
              const isHovered = hoverHighlight && hoveredPart === f.name;
              const col = colorForPart(f.name, idx);
              const swatch = `rgb(${Math.round(col[0] * 255)}, ${Math.round(col[1] * 255)}, ${Math.round(col[2] * 255)})`;
              return (
                <button
                  key={f.name}
                  ref={(el) => {
                    itemRefs.current[f.name] = el;
                  }}
                  type="button"
                  onClick={() => setHidden((prev) => ({ ...prev, [f.name]: !prev[f.name] }))}
                  className={`flex w-full items-center justify-between gap-2 rounded-lg border px-2.5 py-2 text-left text-xs transition ${
                    isSelected
                      ? "border-sky-400 bg-sky-400/15 text-sky-100 ring-1 ring-sky-400/40"
                      : isHovered
                        ? "border-amber-400 bg-amber-400/15 text-amber-100 ring-1 ring-amber-400/40"
                        : isHidden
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
                      {p && printPlan ? `${p.grams.toFixed(1)} g · ~${formatDuration(p.minutes)}` : "loading…"} · {(f.size / 1024).toFixed(0)} KB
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
