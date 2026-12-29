import type { ColorRGB, ScenePart } from "./types";
import { buildSceneMesh } from "./webgl";

export type OverlayGroup = "plinth" | "harness" | "deck" | "buildings" | "car";

export type OverlayElectronicPart = ScenePart & {
  group: OverlayGroup;
  label?: string;
};

export interface OverlayLedStrip {
  idx: number;
  bid: string;
  fwName: string;
  code: string;
  x: number;
  y: number;
  z: number;
  along_x: boolean;
  rot_deg: number;
  mount: string;
  zone: string;
  group: OverlayGroup;
}

export interface OverlayWireEdge {
  from: number;
  to: number;
  kind: string;
  layer?: number;
  group: OverlayGroup;
  conductors?: [number, number, number][][];
  points?: [number, number, number][];
}

export interface OverlaySystemWire {
  id: string;
  label: string;
  color: ColorRGB;
  radius: number;
  group: OverlayGroup;
  points: [number, number, number][];
}

export interface PrintableOverlayPayload {
  electronics: OverlayElectronicPart[];
  leds: OverlayLedStrip[];
  wires: OverlayWireEdge[];
  system_wires?: OverlaySystemWire[];
}

type Vec3 = [number, number, number];

function groupZOffset(group: OverlayGroup, exploded: boolean): number {
  if (!exploded) return 0;
  switch (group) {
    case "plinth":
      return 0;
    case "harness":
      return 12;
    case "deck":
      return 28;
    case "buildings":
    case "car":
      return 56;
  }
}

function shiftPartZ(part: OverlayElectronicPart, dz: number): ScenePart {
  if (dz === 0) return part;
  if (part.kind === "mesh") {
    return {
      ...part,
      vertices: part.vertices.map(([x, y, z]) => [x, y, z + dz] as [number, number, number]),
    };
  }
  return { ...part, z: part.z + dz };
}

function pushTri(out: number[], a: Vec3, b: Vec3, c: Vec3, color: ColorRGB): void {
  const ux = b[0] - a[0], uy = b[1] - a[1], uz = b[2] - a[2];
  const vx = c[0] - a[0], vy = c[1] - a[1], vz = c[2] - a[2];
  let nx = uy * vz - uz * vy;
  let ny = uz * vx - ux * vz;
  let nz = ux * vy - uy * vx;
  const len = Math.hypot(nx, ny, nz) || 1;
  nx /= len;
  ny /= len;
  nz /= len;
  out.push(
    a[0], a[1], a[2], nx, ny, nz, color[0], color[1], color[2],
    b[0], b[1], b[2], nx, ny, nz, color[0], color[1], color[2],
    c[0], c[1], c[2], nx, ny, nz, color[0], color[1], color[2],
  );
}

function pushQuad(out: number[], a: Vec3, b: Vec3, c: Vec3, d: Vec3, color: ColorRGB): void {
  pushTri(out, a, b, c, color);
  pushTri(out, a, c, d, color);
}

function addBoxRaw(
  out: number[],
  x: number,
  y: number,
  z: number,
  w: number,
  d: number,
  h: number,
  color: ColorRGB,
): void {
  const x0 = x, x1 = x + w, y0 = y, y1 = y + d, z0 = z, z1 = z + h;
  pushQuad(out, [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1], color);
  pushQuad(out, [x0, y0, z0], [x0, y1, z0], [x1, y1, z0], [x1, y0, z0], color);
  pushQuad(out, [x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1], color);
  pushQuad(out, [x1, y0, z0], [x1, y1, z0], [x1, y1, z1], [x1, y0, z1], color);
  pushQuad(out, [x1, y1, z0], [x0, y1, z0], [x0, y1, z1], [x1, y1, z1], color);
  pushQuad(out, [x0, y1, z0], [x0, y0, z0], [x0, y0, z1], [x0, y1, z1], color);
}

/**
 * Render an exact 16.7 x 10.0 x 1.0 mm 60-LED/m WS2812B 5050 strip segment:
 *  - Dark PCB strip (16.7 x 10.0 x 1.0 mm)
 *  - Centered white 5050 LED package (5.0 x 5.0 x 1.6 mm)
 *  - Glowing warm-white emitter dot on top (3.2 x 3.2 x 0.25 mm)
 *  - 3 gold copper solder pads (3.0 mm pitch: -3.0, 0, +3.0) on BOTH ends
 */
function addWs2812Strip(out: number[], led: OverlayLedStrip, dz: number): void {
  const stripL = 16.7;
  const stripW = 10.0;
  const pcbH = 0.60;
  const chipSz = 5.0;
  const chipH = 1.60;
  const emitterH = 0.15;
  const z0 = led.z + dz;

  const w = led.along_x ? stripL : stripW;
  const d = led.along_x ? stripW : stripL;
  const x0 = led.x - w / 2;
  const y0 = led.y - d / 2;

  const pcbColor: ColorRGB = [0.16, 0.17, 0.20];
  const pkgWhite: ColorRGB = [0.95, 0.95, 0.94];
  const emitterGlow: ColorRGB = [1.0, 0.90, 0.42];
  const padGold: ColorRGB = [0.92, 0.74, 0.22];

  // PCB strip body
  addBoxRaw(out, x0, y0, z0, w, d, pcbH, pcbColor);
  // Centered 5050 white LED package (facing UP)
  addBoxRaw(out, led.x - chipSz / 2, led.y - chipSz / 2, z0 + pcbH, chipSz, chipSz, chipH, pkgWhite);
  // Glowing emitter die on top of 5050 package
  addBoxRaw(out, led.x - 1.6, led.y - 1.6, z0 + pcbH + chipH, 3.2, 3.2, emitterH, emitterGlow);

  // 3 copper solder pads at 3.0 mm pitch (-3.0, 0, +3.0) on both ends of the strip
  const padOffsets = [-3.0, 0.0, 3.0];
  const endDist = stripL / 2 - 1.1; // 7.25 mm from center
  for (const sgn of [-1, 1]) {
    for (const pOff of padOffsets) {
      if (led.along_x) {
        addBoxRaw(out, led.x + sgn * endDist - 0.8, led.y + pOff - 0.65, z0 + pcbH, 1.6, 1.3, 0.18, padGold);
      } else {
        addBoxRaw(out, led.x + pOff - 0.65, led.y + sgn * endDist - 0.8, z0 + pcbH, 1.3, 1.6, 0.18, padGold);
      }
    }
  }
}

/** Add a 6-sided cylindrical tube segment from a to b with radius r. */
function addTubeSegment(out: number[], a: Vec3, b: Vec3, r: number, color: ColorRGB): void {
  const dx = b[0] - a[0];
  const dy = b[1] - a[1];
  const dz = b[2] - a[2];
  const len = Math.hypot(dx, dy, dz);
  if (len < 1e-4) return;
  const tx = dx / len, ty = dy / len, tz = dz / len;

  // Choose stable perpendicular basis (u, v)
  const ref: Vec3 = Math.abs(tz) < 0.9 ? [0, 0, 1] : [1, 0, 0];
  let ux = ty * ref[2] - tz * ref[1];
  let uy = tz * ref[0] - tx * ref[2];
  let uz = tx * ref[1] - ty * ref[0];
  const uLen = Math.hypot(ux, uy, uz) || 1;
  ux /= uLen; uy /= uLen; uz /= uLen;
  const vx = ty * uz - tz * uy;
  const vy = tz * ux - tx * uz;
  const vz = tx * uy - ty * ux;

  const sides = 6;
  const ringA: Vec3[] = [];
  const ringB: Vec3[] = [];
  for (let i = 0; i < sides; i++) {
    const ang = (i / sides) * Math.PI * 2;
    const ca = Math.cos(ang) * r;
    const sa = Math.sin(ang) * r;
    const ox = ux * ca + vx * sa;
    const oy = uy * ca + vy * sa;
    const oz = uz * ca + vz * sa;
    ringA.push([a[0] + ox, a[1] + oy, a[2] + oz]);
    ringB.push([b[0] + ox, b[1] + oy, b[2] + oz]);
  }
  for (let i = 0; i < sides; i++) {
    const j = (i + 1) % sides;
    pushQuad(out, ringA[i], ringA[j], ringB[j], ringB[i], color);
  }
}

const CONDUCTOR_COLORS: ColorRGB[] = [
  [0.92, 0.22, 0.22], // 5V Red
  [0.96, 0.80, 0.18], // DIN/DOUT Yellow
  [0.20, 0.22, 0.26], // GND Dark Gray/Black
];

function addConductors(out: number[], wire: OverlayWireEdge, dz: number): void {
  const r = 0.44; // ~0.88 mm OD (28 AWG silicone wire) — crisp & zero visual overlap!
  if (wire.conductors && wire.conductors.length === 3) {
    for (let c = 0; c < 3; c++) {
      const pts = wire.conductors[c];
      const col = CONDUCTOR_COLORS[c];
      for (let i = 0; i < pts.length - 1; i++) {
        const a: Vec3 = [pts[i][0], pts[i][1], pts[i][2] + dz];
        const b: Vec3 = [pts[i + 1][0], pts[i + 1][1], pts[i + 1][2] + dz];
        addTubeSegment(out, a, b, r, col);
      }
    }
    return;
  }
  const points = wire.points ?? [];
  if (points.length < 2) return;
  for (let i = 0; i < points.length - 1; i++) {
    const a: Vec3 = [points[i][0], points[i][1], points[i][2] + dz];
    const b: Vec3 = [points[i + 1][0], points[i + 1][1], points[i + 1][2] + dz];
    addTubeSegment(out, a, b, r, CONDUCTOR_COLORS[1]);
  }
}

/**
 * Expand a 6-float [x, y, z, r, g, b] triangle buffer from buildSceneMesh into
 * a 9-float [x, y, z, nx, ny, nz, r, g, b] buffer with unit face normals.
 */
function withFaceNormals(src: Float32Array): Float32Array {
  const triCount = Math.floor(src.length / 18);
  const out = new Float32Array(triCount * 27);
  let o = 0;
  for (let t = 0; t < triCount; t++) {
    const i = t * 18;
    const ax = src[i], ay = src[i + 1], az = src[i + 2];
    const bx = src[i + 6], by = src[i + 7], bz = src[i + 8];
    const cx = src[i + 12], cy = src[i + 13], cz = src[i + 14];
    const ux = bx - ax, uy = by - ay, uz = bz - az;
    const vx = cx - ax, vy = cy - ay, vz = cz - az;
    let nx = uy * vz - uz * vy;
    let ny = uz * vx - ux * vz;
    let nz = ux * vy - uy * vx;
    const len = Math.hypot(nx, ny, nz) || 1;
    nx /= len;
    ny /= len;
    nz /= len;
    out[o++] = ax; out[o++] = ay; out[o++] = az; out[o++] = nx; out[o++] = ny; out[o++] = nz; out[o++] = src[i + 3]; out[o++] = src[i + 4]; out[o++] = src[i + 5];
    out[o++] = bx; out[o++] = by; out[o++] = bz; out[o++] = nx; out[o++] = ny; out[o++] = nz; out[o++] = src[i + 9]; out[o++] = src[i + 10]; out[o++] = src[i + 11];
    out[o++] = cx; out[o++] = cy; out[o++] = cz; out[o++] = nx; out[o++] = ny; out[o++] = nz; out[o++] = src[i + 15]; out[o++] = src[i + 16]; out[o++] = src[i + 17];
  }
  return out;
}

/**
 * Build an interleaved Float32Array ([x, y, z, nx, ny, nz, r, g, b] per vertex) for all non-printable
 * visual reference overlays (electronics, 21x WS2812B strips, 3D routed wires).
 */
export function buildOverlayMesh(
  payload: PrintableOverlayPayload,
  options: { exploded: boolean; boxOnly: boolean },
): Float32Array {
  const { exploded, boxOnly } = options;

  // 1) Purchased electronics via existing ScenePart mesh builder
  const activeParts: ScenePart[] = [];
  for (const part of payload.electronics) {
    if (boxOnly && (part.group === "buildings" || part.group === "car")) continue;
    activeParts.push(shiftPartZ(part, groupZOffset(part.group, exploded)));
  }
  const elecMesh = withFaceNormals(buildSceneMesh(activeParts));

  // 2) 24x exact WS2812B 5050 LED strip segments + 3D routed 3-wire bundles
  const extra: number[] = [];
  for (const led of payload.leds) {
    addWs2812Strip(extra, led, groupZOffset(led.group, exploded));
  }
  for (const wire of payload.wires) {
    addConductors(extra, wire, groupZOffset(wire.group, exploded));
  }
  for (const sw of payload.system_wires ?? []) {
    if (boxOnly && (sw.group === "buildings" || sw.group === "car")) continue;
    const dz = groupZOffset(sw.group, exploded);
    const pts = sw.points;
    for (let i = 0; i < pts.length - 1; i++) {
      const a: Vec3 = [pts[i][0], pts[i][1], pts[i][2] + dz];
      const b: Vec3 = [pts[i + 1][0], pts[i + 1][1], pts[i + 1][2] + dz];
      addTubeSegment(extra, a, b, sw.radius, sw.color);
    }
  }

  const out = new Float32Array(elecMesh.length + extra.length);
  out.set(elecMesh, 0);
  out.set(extra, elecMesh.length);
  return out;
}
