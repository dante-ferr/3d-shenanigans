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

export function buildSceneMesh(parts: ScenePart[]): Float32Array {
  const data: number[] = [];
  for (const part of parts) {
    switch (part.kind) {
      case "box": addBox(data, part); break;
      case "cyl": addCyl(data, part); break;
      case "tube": addTube(data, part); break;
      case "disk": addDisk(data, part); break;
      case "pocket": addPocket(data, part); break;
      case "ramp": addRamp(data, part); break;
      case "mesh": addMesh(data, part); break;
    }
  }
  return new Float32Array(data);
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
