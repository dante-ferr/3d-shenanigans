"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import { RotateCcw } from "lucide-react";
import { getCameraMVP, poseFromTarget, useFreeCamera } from "@/lib/camera";
import { buildSceneMesh, createGpuWebGLContext, extractPartBounds, pickPart, type GLContext, type GpuContextInfo } from "@/lib/webgl";
import type { PartMeta, ScenePart } from "@/lib/types";

interface Scene3DCanvasProps {
  parts: ScenePart[];
  targetZ?: number;
  initialDist?: number;
  className?: string;
  highlightId?: string | null;
  onHoverPart?: (meta: PartMeta | null) => void;
}

export function Scene3DCanvas({
  parts,
  targetZ = 38,
  initialDist = 290,
  className = "h-[680px] w-full",
  highlightId = null,
  onHoverPart,
}: Scene3DCanvasProps) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const mvpRef = useRef<Float32Array | null>(null);
  const [gpuInfo, setGpuInfo] = useState<Pick<GpuContextInfo, "version" | "renderer" | "shortLabel" | "isSoftware"> | null>(null);
  const bounds = useMemo(() => extractPartBounds(parts), [parts]);
  const meshRef = useRef<Float32Array | null>(null);
  const glStateRef = useRef<{
    gl: GLContext;
    program: WebGLProgram;
    vbo: WebGLBuffer;
    count: number;
  } | null>(null);

  const initialPose = useMemo(
    () => poseFromTarget([75, 34, targetZ], 0.65, 0.52, initialDist),
    [targetZ, initialDist],
  );

  const { camRef, reset, step, canvasProps } = useFreeCamera(canvasRef, {
    defaults: initialPose,
    onHoverMove: (ndcX, ndcY) => {
      if (onHoverPart && mvpRef.current && bounds.length > 0) {
        onHoverPart(pickPart(ndcX, ndcY, mvpRef.current, bounds));
      }
    },
    onHoverLeave: () => {
      if (onHoverPart) onHoverPart(null);
    },
  });

  useEffect(() => {
    const mesh = buildSceneMesh(parts, highlightId);
    meshRef.current = mesh;
    const state = glStateRef.current;
    if (state) {
      state.gl.bindBuffer(state.gl.ARRAY_BUFFER, state.vbo);
      state.gl.bufferData(state.gl.ARRAY_BUFFER, mesh, state.gl.STATIC_DRAW);
      state.count = mesh.length / 6;
    }
  }, [parts, highlightId]);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;
    const ctx = createGpuWebGLContext(canvas);
    if (!ctx) return;
    const { gl } = ctx;
    setGpuInfo({
      version: ctx.version,
      renderer: ctx.renderer,
      shortLabel: ctx.shortLabel,
      isSoftware: ctx.isSoftware,
    });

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
    glStateRef.current = { gl, program, vbo, count: 0 };
    if (meshRef.current) {
      gl.bindBuffer(gl.ARRAY_BUFFER, vbo);
      gl.bufferData(gl.ARRAY_BUFFER, meshRef.current, gl.STATIC_DRAW);
      glStateRef.current.count = meshRef.current.length / 6;
    }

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

      const st = glStateRef.current;
      if (st && st.count > 0) {
        gl.viewport(0, 0, canvas.width, canvas.height);
        gl.clearColor(0.067, 0.082, 0.106, 1);
        gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
        gl.enable(gl.DEPTH_TEST);
        gl.useProgram(st.program);
        const mvp = getCameraMVP(camRef.current, canvas.width, canvas.height);
        mvpRef.current = mvp;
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
      raf = requestAnimationFrame(draw);
    };
    raf = requestAnimationFrame(draw);

    return () => {
      cancelAnimationFrame(raf);
      ro.disconnect();
    };
  }, [camRef, step]);

  return (
    <div className={`relative overflow-hidden rounded-xl border border-slate-800 bg-[#11151b] ${className}`}>
      <canvas
        ref={canvasRef}
        className="block h-full w-full cursor-grab outline-none focus:ring-1 focus:ring-inset focus:ring-amber-400/40"
        {...canvasProps}
      />
      <div className="pointer-events-none absolute left-3 top-3 max-w-[calc(100%-130px)] rounded-lg border border-slate-700/70 bg-slate-950/75 px-3 py-1.5 text-xs text-slate-300 backdrop-blur">
        Drag to look · WASD / Arrows move · Space up · Shift down · Scroll forward/back
      </div>
      {gpuInfo && (
        <div
          title={`${gpuInfo.version.toUpperCase()} · ${gpuInfo.renderer}`}
          className={`pointer-events-none absolute bottom-3 right-3 rounded-lg border px-2.5 py-1 font-mono text-[11px] backdrop-blur ${
            gpuInfo.isSoftware
              ? "border-amber-500/50 bg-amber-950/80 text-amber-200"
              : "border-emerald-500/35 bg-slate-950/80 text-emerald-300"
          }`}
        >
          {gpuInfo.version.toUpperCase()} · {gpuInfo.shortLabel}
        </div>
      )}
      <button
        type="button"
        onClick={reset}
        title="Reset camera (R)"
        className="absolute right-3 top-3 flex items-center gap-1.5 rounded-lg border border-slate-700/80 bg-slate-900/85 px-2.5 py-1.5 text-xs text-slate-200 backdrop-blur transition hover:border-amber-400/60 hover:text-amber-300"
      >
        <RotateCcw className="h-3.5 w-3.5" />
        Reset view
      </button>
    </div>
  );
}
