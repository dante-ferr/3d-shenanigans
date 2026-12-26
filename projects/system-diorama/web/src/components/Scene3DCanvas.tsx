"use client";

import { useEffect, useMemo, useRef } from "react";
import { RotateCcw } from "lucide-react";
import { buildSceneMesh, extractPartBounds, lookAt, mulMat4, perspective, pickPart } from "@/lib/webgl";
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
  className = "h-[540px] w-full",
  highlightId = null,
  onHoverPart,
}: Scene3DCanvasProps) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const camRef = useRef({ yaw: 0.65, pitch: 0.52, dist: initialDist, dragging: false, lastX: 0, lastY: 0 });
  const mvpRef = useRef<Float32Array | null>(null);
  const bounds = useMemo(() => extractPartBounds(parts), [parts]);
  const meshRef = useRef<Float32Array | null>(null);
  const glStateRef = useRef<{
    gl: WebGLRenderingContext;
    program: WebGLProgram;
    vbo: WebGLBuffer;
    count: number;
  } | null>(null);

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
    const draw = () => {
      const st = glStateRef.current;
      if (st && st.count > 0) {
        const cam = camRef.current;
        gl.viewport(0, 0, canvas.width, canvas.height);
        gl.clearColor(0.067, 0.082, 0.106, 1);
        gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);
        gl.enable(gl.DEPTH_TEST);
        gl.useProgram(st.program);
        const cx = 75, cy = 34, cz = targetZ;
        const eye: [number, number, number] = [
          cx + cam.dist * Math.cos(cam.pitch) * Math.sin(cam.yaw),
          cy - cam.dist * Math.cos(cam.pitch) * Math.cos(cam.yaw),
          cz + cam.dist * Math.sin(cam.pitch),
        ];
        const mvp = mulMat4(
          perspective(0.72, canvas.width / Math.max(1, canvas.height), 2, 900),
          lookAt(eye, [cx, cy, cz], [0, 0, 1]),
        );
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
  }, [targetZ]);

  return (
    <div className={`relative overflow-hidden rounded-xl border border-slate-800 bg-[#11151b] ${className}`}>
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
          if (cam.dragging) {
            cam.yaw -= (e.clientX - cam.lastX) * 0.008;
            cam.pitch = Math.min(1.38, Math.max(0.08, cam.pitch - (e.clientY - cam.lastY) * 0.008));
            cam.lastX = e.clientX;
            cam.lastY = e.clientY;
            return;
          }
          if (onHoverPart && mvpRef.current && bounds.length > 0) {
            const rect = e.currentTarget.getBoundingClientRect();
            const ndcX = ((e.clientX - rect.left) / rect.width) * 2 - 1;
            const ndcY = 1 - ((e.clientY - rect.top) / rect.height) * 2;
            onHoverPart(pickPart(ndcX, ndcY, mvpRef.current, bounds));
          }
        }}
        onPointerLeave={() => {
          if (onHoverPart) onHoverPart(null);
        }}
        onWheel={(e) => {
          camRef.current.dist = Math.min(520, Math.max(100, camRef.current.dist + e.deltaY * 0.22));
        }}
      />
      <div className="pointer-events-none absolute left-3 top-3 flex items-center gap-2 rounded-lg border border-slate-700/70 bg-slate-950/75 px-3 py-1.5 text-xs text-slate-300 backdrop-blur">
        <span>Drag to orbit · Scroll to zoom</span>
      </div>
      <button
        type="button"
        onClick={() => {
          camRef.current.yaw = 0.65;
          camRef.current.pitch = 0.52;
          camRef.current.dist = initialDist;
        }}
        className="absolute right-3 top-3 flex items-center gap-1.5 rounded-lg border border-slate-700/80 bg-slate-900/85 px-2.5 py-1.5 text-xs text-slate-200 backdrop-blur transition hover:border-amber-400/60 hover:text-amber-300"
      >
        <RotateCcw className="h-3.5 w-3.5" />
        Reset view
      </button>
    </div>
  );
}
