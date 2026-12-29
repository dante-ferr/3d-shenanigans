import type { ColorRGB, MeshPart, PocketPart, RampPart, ScenePart } from "./types";

type Vec3 = [number, number, number];

function shade(color: ColorRGB, k: number): ColorRGB {
  return [color[0] * k, color[1] * k, color[2] * k];
}

function pushTri(out: number[], a: Vec3, b: Vec3, c: Vec3, color: ColorRGB): void {
  out.push(...a, ...color, ...b, ...color, ...c, ...color);
}

function pushQuad(out: number[], a: Vec3, b: Vec3, c: Vec3, d: Vec3, color: ColorRGB): void {
  pushTri(out, a, b, c, color);
  pushTri(out, a, c, d, color);
}

function addBox(
  out: number[],
  p: { x: number; y: number; z: number; w: number; d: number; h: number; color: ColorRGB },
): void {
  const x0 = p.x, x1 = p.x + p.w, y0 = p.y, y1 = p.y + p.d, z0 = p.z, z1 = p.z + p.h;
  pushQuad(out, [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1], shade(p.color, 1.08));
  pushQuad(out, [x0, y0, z0], [x0, y1, z0], [x1, y1, z0], [x1, y0, z0], shade(p.color, 0.45));
  pushQuad(out, [x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1], shade(p.color, 0.78));
  pushQuad(out, [x1, y0, z0], [x1, y1, z0], [x1, y1, z1], [x1, y0, z1], shade(p.color, 0.9));
  pushQuad(out, [x1, y1, z0], [x0, y1, z0], [x0, y1, z1], [x1, y1, z1], shade(p.color, 0.7));
  pushQuad(out, [x0, y1, z0], [x0, y0, z0], [x0, y0, z1], [x0, y1, z1], shade(p.color, 0.84));
}

function addCyl(out: number[], p: { x: number; y: number; z: number; r: number; h: number; color: ColorRGB }): void {
  const n = 20;
  const top: Vec3[] = [];
  const bot: Vec3[] = [];
  for (let i = 0; i < n; i++) {
    const a = (i / n) * Math.PI * 2;
    bot.push([p.x + Math.cos(a) * p.r, p.y + Math.sin(a) * p.r, p.z]);
    top.push([p.x + Math.cos(a) * p.r, p.y + Math.sin(a) * p.r, p.z + p.h]);
  }
  for (let i = 0; i < n; i++) {
    const j = (i + 1) % n;
    pushQuad(out, bot[i], bot[j], top[j], top[i], shade(p.color, 0.86));
    pushTri(out, [p.x, p.y, p.z + p.h], top[i], top[j], shade(p.color, 1.08));
    pushTri(out, [p.x, p.y, p.z], bot[j], bot[i], shade(p.color, 0.45));
  }
}

function addTube(
  out: number[],
  p: { x: number; y: number; z: number; r: number; r_inner: number; h: number; a0?: number; a1?: number; color: ColorRGB },
): void {
  const aStart = p.a0 ?? 0;
  const aEnd = p.a1 ?? Math.PI * 2;
  const span = aEnd - aStart;
  const full = Math.abs(span - Math.PI * 2) < 1e-6;
  const n = Math.max(8, Math.round((32 * Math.abs(span)) / (Math.PI * 2)));
  for (let i = 0; i < n; i++) {
    const a0 = aStart + (i / n) * span;
    const a1 = aStart + ((i + 1) / n) * span;
    const o0 = [p.x + Math.cos(a0) * p.r, p.y + Math.sin(a0) * p.r];
    const o1 = [p.x + Math.cos(a1) * p.r, p.y + Math.sin(a1) * p.r];
    const i0 = [p.x + Math.cos(a0) * p.r_inner, p.y + Math.sin(a0) * p.r_inner];
    const i1 = [p.x + Math.cos(a1) * p.r_inner, p.y + Math.sin(a1) * p.r_inner];
    pushQuad(out, [o0[0], o0[1], p.z], [o1[0], o1[1], p.z], [o1[0], o1[1], p.z + p.h], [o0[0], o0[1], p.z + p.h], shade(p.color, 0.86));
    pushQuad(out, [i1[0], i1[1], p.z], [i0[0], i0[1], p.z], [i0[0], i0[1], p.z + p.h], [i1[0], i1[1], p.z + p.h], shade(p.color, 0.7));
    pushQuad(out, [o0[0], o0[1], p.z + p.h], [o1[0], o1[1], p.z + p.h], [i1[0], i1[1], p.z + p.h], [i0[0], i0[1], p.z + p.h], shade(p.color, 1.08));
    pushQuad(out, [o0[0], o0[1], p.z], [i0[0], i0[1], p.z], [i1[0], i1[1], p.z], [o1[0], o1[1], p.z], shade(p.color, 0.45));
  }
  if (!full) {
    for (const a of [aStart, aEnd]) {
      const ox = p.x + Math.cos(a) * p.r, oy = p.y + Math.sin(a) * p.r;
      const ix = p.x + Math.cos(a) * p.r_inner, iy = p.y + Math.sin(a) * p.r_inner;
      pushQuad(out, [ox, oy, p.z], [ix, iy, p.z], [ix, iy, p.z + p.h], [ox, oy, p.z + p.h], shade(p.color, 0.8));
    }
  }
}

function addDisk(
  out: number[],
  p: { x: number; y: number; z: number; r: number; h: number; a0?: number; a1?: number; color: ColorRGB },
): void {
  const aStart = p.a0 ?? 0;
  const aEnd = p.a1 ?? Math.PI * 2;
  const span = aEnd - aStart;
  const n = Math.max(8, Math.round((32 * Math.abs(span)) / (Math.PI * 2)));
  for (let i = 0; i < n; i++) {
    const a0 = aStart + (i / n) * span;
    const a1 = aStart + ((i + 1) / n) * span;
    const o0 = [p.x + Math.cos(a0) * p.r, p.y + Math.sin(a0) * p.r];
    const o1 = [p.x + Math.cos(a1) * p.r, p.y + Math.sin(a1) * p.r];
    pushTri(out, [p.x, p.y, p.z + p.h], [o0[0], o0[1], p.z + p.h], [o1[0], o1[1], p.z + p.h], shade(p.color, 1.08));
    pushTri(out, [p.x, p.y, p.z], [o1[0], o1[1], p.z], [o0[0], o0[1], p.z], shade(p.color, 0.45));
    pushQuad(out, [o0[0], o0[1], p.z], [o1[0], o1[1], p.z], [o1[0], o1[1], p.z + p.h], [o0[0], o0[1], p.z + p.h], shade(p.color, 0.86));
  }
}

function addMesh(out: number[], p: MeshPart): void {
  const verts = p.vertices;
  for (const face of p.faces) {
    const a = verts[face[0]], b = verts[face[1]], c = verts[face[2]];
    const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2];
    const vx = c[0] - a[0], vy = c[1] - a[1], vz = c[2] - a[2];
    const nx = uy * vz - uz * vy, ny = uz * vx - ux * vz, nz = ux * vy - uy * vx;
    const k = 0.55 + 0.5 * Math.max(0, nz / (Math.hypot(nx, ny, nz) || 1));
    pushTri(out, a, b, c, shade(p.color, k));
    if (face.length === 4) {
      pushTri(out, a, c, verts[face[3]], shade(p.color, k));
    }
  }
}

function addPocket(out: number[], p: PocketPart): void {
  const sx = Math.cos(p.a0) + Math.cos(p.a1) < 0 ? -1 : 1;
  const sy = Math.sin(p.a0) + Math.sin(p.a1) < 0 ? -1 : 1;
  const x0 = sx > 0 ? p.x : p.x - p.r;
  const y0 = sy > 0 ? p.y : p.y - p.r;
  const n = 24;
  const step = p.r / n;
  const cutouts = p.cutouts ?? [];
  for (let i = 0; i < n; i++) {
    for (let j = 0; j < n; j++) {
      const xa = x0 + i * step, ya = y0 + j * step;
      const xb = xa + step, yb = ya + step;
      const corners = [[xa, ya], [xb, ya], [xa, yb], [xb, yb], [(xa + xb) / 2, (ya + yb) / 2]];
      if (corners.some(([x, y]) => Math.hypot(x - p.x, y - p.y) < p.r + 0.05)) continue;
      if (corners.some(([x, y]) => cutouts.some((c) => x >= c.x && x <= c.x + c.w && y >= c.y && y <= c.y + c.d))) continue;
      addBox(out, { x: xa, y: ya, z: p.z, w: step, d: step, h: p.h, color: p.color });
    }
  }
}

function addRamp(out: number[], p: RampPart): void {
  const x0 = p.x, x1 = p.x + p.run, y0 = p.y, y1 = p.y + p.d;
  const z = p.z, hi = p.z + p.rise + p.h, lo = p.z + p.h;
  const left = p.high === "right" ? lo : hi;
  const right = p.high === "right" ? hi : lo;
  pushQuad(out, [x0, y0, z], [x1, y0, z], [x1, y1, z], [x0, y1, z], shade(p.color, 0.45));
  pushQuad(out, [x0, y0, left], [x0, y1, left], [x1, y1, right], [x1, y0, right], shade(p.color, 1.05));
  pushQuad(out, [x0, y0, z], [x0, y0, left], [x1, y0, right], [x1, y0, z], shade(p.color, 0.8));
  pushQuad(out, [x1, y0, z], [x1, y0, right], [x1, y1, right], [x1, y1, z], shade(p.color, 0.9));
  pushQuad(out, [x1, y1, z], [x1, y1, right], [x0, y1, left], [x0, y1, z], shade(p.color, 0.72));
  pushQuad(out, [x0, y1, z], [x0, y1, left], [x0, y0, left], [x0, y0, z], shade(p.color, 0.86));
}

export function buildSceneMesh(parts: ScenePart[], highlightId?: string | null): Float32Array {
  const data: number[] = [];
  for (const part of parts) {
    const isHi = Boolean(highlightId && part.meta?.id === highlightId);
    const p = isHi
      ? ({ ...part, color: [Math.min(1, part.color[0] * 0.45 + 0.55), Math.min(1, part.color[1] * 0.45 + 0.42), Math.min(1, part.color[2] * 0.45 + 0.08)] as ColorRGB })
      : part;
    switch (p.kind) {
      case "box": addBox(data, p); break;
      case "cyl": addCyl(data, p); break;
      case "tube": addTube(data, p); break;
      case "disk": addDisk(data, p); break;
      case "pocket": addPocket(data, p); break;
      case "ramp": addRamp(data, p); break;
      case "mesh": addMesh(data, p); break;
    }
  }
  return new Float32Array(data);
}

export interface PartBounds {
  min: Vec3;
  max: Vec3;
  meta: NonNullable<ScenePart["meta"]>;
}

export function extractPartBounds(parts: ScenePart[]): PartBounds[] {
  const out: PartBounds[] = [];
  for (const p of parts) {
    if (!p.meta) continue;
    let min: Vec3;
    let max: Vec3;
    if (p.kind === "box") {
      min = [p.x, p.y, p.z];
      max = [p.x + p.w, p.y + p.d, p.z + p.h];
    } else if (p.kind === "cyl" || p.kind === "tube" || p.kind === "disk") {
      min = [p.x - p.r, p.y - p.r, p.z];
      max = [p.x + p.r, p.y + p.r, p.z + p.h];
    } else if (p.kind === "mesh") {
      const xs = p.vertices.map((v) => v[0]);
      const ys = p.vertices.map((v) => v[1]);
      const zs = p.vertices.map((v) => v[2]);
      min = [Math.min(...xs), Math.min(...ys), Math.min(...zs)];
      max = [Math.max(...xs), Math.max(...ys), Math.max(...zs)];
    } else {
      continue;
    }
    out.push({ min, max, meta: p.meta });
  }
  return out;
}

export function invertMat4(m: Float32Array): Float32Array | null {
  const inv = new Float32Array(16);
  inv[0] = m[5] * m[10] * m[15] - m[5] * m[11] * m[14] - m[9] * m[6] * m[15] + m[9] * m[7] * m[14] + m[13] * m[6] * m[11] - m[13] * m[7] * m[10];
  inv[4] = -m[4] * m[10] * m[15] + m[4] * m[11] * m[14] + m[8] * m[6] * m[15] - m[8] * m[7] * m[14] - m[12] * m[6] * m[11] + m[12] * m[7] * m[10];
  inv[8] = m[4] * m[9] * m[15] - m[4] * m[11] * m[13] - m[8] * m[5] * m[15] + m[8] * m[7] * m[13] + m[12] * m[5] * m[11] - m[12] * m[7] * m[9];
  inv[12] = -m[4] * m[9] * m[14] + m[4] * m[10] * m[13] + m[8] * m[5] * m[14] - m[8] * m[6] * m[13] - m[12] * m[5] * m[10] + m[12] * m[6] * m[9];
  inv[1] = -m[1] * m[10] * m[15] + m[1] * m[11] * m[14] + m[9] * m[2] * m[15] - m[9] * m[3] * m[14] - m[13] * m[2] * m[11] + m[13] * m[3] * m[10];
  inv[5] = m[0] * m[10] * m[15] - m[0] * m[11] * m[14] - m[8] * m[2] * m[15] + m[8] * m[3] * m[14] + m[12] * m[2] * m[11] - m[12] * m[3] * m[10];
  inv[9] = -m[0] * m[9] * m[15] + m[0] * m[11] * m[13] + m[8] * m[1] * m[15] - m[8] * m[3] * m[13] - m[12] * m[1] * m[11] + m[12] * m[3] * m[9];
  inv[13] = m[0] * m[9] * m[14] - m[0] * m[10] * m[13] - m[8] * m[1] * m[14] + m[8] * m[2] * m[13] + m[12] * m[1] * m[10] - m[12] * m[2] * m[9];
  inv[2] = m[1] * m[6] * m[15] - m[1] * m[7] * m[14] - m[5] * m[2] * m[15] + m[5] * m[3] * m[14] + m[13] * m[2] * m[7] - m[13] * m[3] * m[6];
  inv[6] = -m[0] * m[6] * m[15] + m[0] * m[7] * m[14] + m[4] * m[2] * m[15] - m[4] * m[3] * m[14] - m[12] * m[2] * m[7] + m[12] * m[3] * m[6];
  inv[10] = m[0] * m[5] * m[15] - m[0] * m[7] * m[13] - m[4] * m[1] * m[15] + m[4] * m[3] * m[13] + m[12] * m[1] * m[7] - m[12] * m[3] * m[5];
  inv[14] = -m[0] * m[5] * m[14] + m[0] * m[6] * m[13] + m[4] * m[1] * m[14] - m[4] * m[2] * m[13] - m[12] * m[1] * m[6] + m[12] * m[2] * m[5];
  inv[3] = -m[1] * m[6] * m[11] + m[1] * m[7] * m[10] + m[5] * m[2] * m[11] - m[5] * m[3] * m[10] - m[9] * m[2] * m[7] + m[9] * m[3] * m[6];
  inv[7] = m[0] * m[6] * m[11] - m[0] * m[7] * m[10] - m[4] * m[2] * m[11] + m[4] * m[3] * m[10] + m[8] * m[2] * m[7] - m[8] * m[3] * m[6];
  inv[11] = -m[0] * m[5] * m[11] + m[0] * m[7] * m[9] + m[4] * m[1] * m[11] - m[4] * m[3] * m[9] - m[8] * m[1] * m[7] + m[8] * m[3] * m[5];
  inv[15] = m[0] * m[5] * m[10] - m[0] * m[6] * m[9] - m[4] * m[1] * m[10] + m[4] * m[2] * m[9] + m[8] * m[1] * m[6] - m[8] * m[2] * m[5];
  const det = m[0] * inv[0] + m[1] * inv[4] + m[2] * inv[8] + m[3] * inv[12];
  if (Math.abs(det) < 1e-12) return null;
  for (let i = 0; i < 16; i++) inv[i] /= det;
  return inv;
}

export function pickPart(
  ndcX: number,
  ndcY: number,
  mvp: Float32Array,
  bounds: PartBounds[],
): PartBounds["meta"] | null {
  const inv = invertMat4(mvp);
  if (!inv) return null;
  const unproj = (z: number): Vec3 => {
    const x = inv[0] * ndcX + inv[4] * ndcY + inv[8] * z + inv[12];
    const y = inv[1] * ndcX + inv[5] * ndcY + inv[9] * z + inv[13];
    const zz = inv[2] * ndcX + inv[6] * ndcY + inv[10] * z + inv[14];
    const w = inv[3] * ndcX + inv[7] * ndcY + inv[11] * z + inv[15];
    return [x / w, y / w, zz / w];
  };
  const orig = unproj(-1);
  const far = unproj(1);
  const dir: Vec3 = [far[0] - orig[0], far[1] - orig[1], far[2] - orig[2]];

  let bestT = Infinity;
  let bestMeta: PartBounds["meta"] | null = null;
  for (const b of bounds) {
    // Prefer picking internal components over the outer plinth shell
    let tmin = -Infinity;
    let tmax = Infinity;
    for (let a = 0; a < 3; a++) {
      if (Math.abs(dir[a]) < 1e-9) {
        if (orig[a] < b.min[a] || orig[a] > b.max[a]) { tmin = 1; tmax = 0; break; }
      } else {
        let t1 = (b.min[a] - orig[a]) / dir[a];
        let t2 = (b.max[a] - orig[a]) / dir[a];
        if (t1 > t2) [t1, t2] = [t2, t1];
        tmin = Math.max(tmin, t1);
        tmax = Math.min(tmax, t2);
      }
    }
    if (tmax >= Math.max(tmin, 0)) {
      const bias = b.meta.id === "plinth" || b.meta.id === "tray" ? 0.15 : 0;
      const score = tmin + bias;
      if (score < bestT) {
        bestT = score;
        bestMeta = b.meta;
      }
    }
  }
  return bestMeta;
}

export type GLContext = WebGL2RenderingContext | WebGLRenderingContext;

export interface GpuContextInfo {
  gl: GLContext;
  version: "webgl2" | "webgl";
  vendor: string;
  renderer: string;
  shortLabel: string;
  isSoftware: boolean;
}

const SOFTWARE_RENDERER_RE = /swiftshader|llvmpipe|softpipe|software|microsoft basic render|mesa\/offscreen/i;

function summarizeRenderer(renderer: string): string {
  const cleaned = renderer
    .replace(/^ANGLE\s*\(([^,]+),\s*/i, "")
    .replace(/,\s*OpenGL.*$/i, "")
    .replace(/\)\s*$/i, "")
    .replace(/Direct3D\d+.*$/i, "")
    .replace(/vs_\d+_\d+.*$/i, "")
    .replace(/\(0x[0-9a-f]+\)/gi, "")
    .replace(/\s+/g, " ")
    .trim();
  const rtx = cleaned.match(/(?:NVIDIA\s+)?(GeForce\s+(?:RTX|GTX)\s+\d{3,4}(?:\s+(?:Ti|SUPER))?)/i);
  if (rtx) return rtx[1];
  const radeon = cleaned.match(/(Radeon\s+(?:RX\s+)?[A-Za-z0-9-]+)/i);
  if (radeon) return radeon[1];
  const intel = cleaned.match(/(Intel(?:\(R\))?\s+(?:Arc|Iris|UHD|HD)\s+[A-Za-z0-9\s]+?)(?:\s+Graphics)?$/i);
  if (intel) return intel[1].replace("(R)", "").trim();
  return cleaned.length > 28 ? `${cleaned.slice(0, 27)}…` : cleaned || "GPU";
}

/**
 * Create a hardware-accelerated WebGL context requesting the discrete/high-performance GPU
 * (WebGL2 first, with WebGL1 fallback) and report the active GPU renderer info.
 */
export function createGpuWebGLContext(canvas: HTMLCanvasElement): GpuContextInfo | null {
  const attrs: WebGLContextAttributes = {
    antialias: true,
    alpha: false,
    depth: true,
    powerPreference: "high-performance",
    failIfMajorPerformanceCaveat: false,
  };

  let version: "webgl2" | "webgl" = "webgl2";
  let gl: GLContext | null = canvas.getContext("webgl2", attrs);
  if (!gl) {
    version = "webgl";
    gl = canvas.getContext("webgl", attrs);
  }
  if (!gl) return null;

  let vendor = "";
  let renderer = "";
  const dbg = gl.getExtension("WEBGL_debug_renderer_info");
  if (dbg) {
    vendor = String(gl.getParameter(dbg.UNMASKED_VENDOR_WEBGL) ?? "");
    renderer = String(gl.getParameter(dbg.UNMASKED_RENDERER_WEBGL) ?? "");
  }
  if (!renderer) {
    renderer = String(gl.getParameter(gl.RENDERER) ?? "WebGL GPU");
  }
  if (!vendor) {
    vendor = String(gl.getParameter(gl.VENDOR) ?? "");
  }

  return {
    gl,
    version,
    vendor,
    renderer,
    shortLabel: summarizeRenderer(renderer),
    isSoftware: SOFTWARE_RENDERER_RE.test(renderer),
  };
}

export function mulMat4(a: Float32Array, b: Float32Array): Float32Array {
  const o = new Float32Array(16);
  for (let i = 0; i < 4; i++) {
    for (let j = 0; j < 4; j++) {
      o[i + j * 4] =
        a[i] * b[j * 4] + a[i + 4] * b[j * 4 + 1] + a[i + 8] * b[j * 4 + 2] + a[i + 12] * b[j * 4 + 3];
    }
  }
  return o;
}

export function perspective(fovy: number, aspect: number, near: number, far: number): Float32Array {
  const f = 1 / Math.tan(fovy / 2);
  const out = new Float32Array(16);
  out[0] = f / aspect;
  out[5] = f;
  out[10] = (far + near) / (near - far);
  out[11] = -1;
  out[14] = (2 * far * near) / (near - far);
  return out;
}

export function lookAt(eye: Vec3, target: Vec3, up: Vec3): Float32Array {
  let zx = eye[0] - target[0], zy = eye[1] - target[1], zz = eye[2] - target[2];
  const zl = Math.hypot(zx, zy, zz);
  zx /= zl; zy /= zl; zz /= zl;
  let xx = up[1] * zz - up[2] * zy, xy = up[2] * zx - up[0] * zz, xz = up[0] * zy - up[1] * zx;
  const xl = Math.hypot(xx, xy, xz);
  xx /= xl; xy /= xl; xz /= xl;
  const yx = zy * xz - zz * xy, yy = zz * xx - zx * xz, yz = zx * xy - zy * xx;
  const out = new Float32Array(16);
  out[0] = xx; out[1] = yx; out[2] = zx;
  out[4] = xy; out[5] = yy; out[6] = zy;
  out[8] = xz; out[9] = yz; out[10] = zz;
  out[12] = -(xx * eye[0] + xy * eye[1] + xz * eye[2]);
  out[13] = -(yx * eye[0] + yy * eye[1] + yz * eye[2]);
  out[14] = -(zx * eye[0] + zy * eye[1] + zz * eye[2]);
  out[15] = 1;
  return out;
}
