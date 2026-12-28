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
  group: OverlayGroup;
  points: [number, number, number][];
}

export interface PrintableOverlayPayload {
  electronics: OverlayElectronicPart[];
  leds: OverlayLedStrip[];
  wires: OverlayWireEdge[];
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
  pushQuad(out, [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1], shade(color, 1.08));
  pushQuad(out, [x0, y0, z0], [x0, y1, z0], [x1, y1, z0], [x1, y0, z0], shade(color, 0.45));
  pushQuad(out, [x0, y0, z0], [x1, y0, z0], [x1, y0, z1], [x0, y0, z1], shade(color, 0.78));
  pushQuad(out, [x1, y0, z0], [x1, y1, z0], [x1, y1, z1], [x1, y0, z1], shade(color, 0.90));
  pushQuad(out, [x1, y1, z0], [x0, y1, z0], [x0, y1, z1], [x1, y1, z1], shade(color, 0.70));
  pushQuad(out, [x0, y1, z0], [x0, y0, z0], [x0, y0, z1], [x0, y1, z1], shade(color, 0.84));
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
  const pcbH = 1.0;
  const chipSz = 5.0;
  const chipH = 1.6;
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
  addBoxRaw(out, led.x - 1.6, led.y - 1.6, z0 + pcbH + chipH, 3.2, 3.2, 0.25, emitterGlow);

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
    const k = 0.72 + 0.30 * Math.abs(Math.sin((i / sides) * Math.PI));
    pushQuad(out, ringA[i], ringA[j], ringB[j], ringB[i], shade(color, k));
  }
}

const WIRE_LANES: Array<{ offset: number; color: ColorRGB }> = [
  { offset: -1.15, color: [0.92, 0.22, 0.22] }, // 5V Red
  { offset: 0.0, color: [0.96, 0.80, 0.18] },   // DIN/DOUT Yellow
  { offset: 1.15, color: [0.20, 0.22, 0.26] },  // GND Dark Gray/Black
];

function addParallel3Wires(out: number[], points: Vec3[], dz: number): void {
  if (points.length < 2) return;
  const r = 0.52; // ~1.04 mm diameter realistic visual gauge
  for (const lane of WIRE_LANES) {
    const shifted: Vec3[] = [];
    for (let i = 0; i < points.length; i++) {
      const p = points[i];
      // Compute horizontal lateral normal in XY from adjacent segments
      const prev = points[Math.max(0, i - 1)];
      const next = points[Math.min(points.length - 1, i + 1)];
      let tx = next[0] - prev[0];
      let ty = next[1] - prev[1];
      const tLen = Math.hypot(tx, ty);
      let nx = 0, ny = 0;
      if (tLen > 1e-4) {
        tx /= tLen;
        ty /= tLen;
        nx = -ty;
        ny = tx;
      } else {
        nx = 1;
        ny = 0;
      }
      shifted.push([p[0] + nx * lane.offset, p[1] + ny * lane.offset, p[2] + dz]);
    }
    for (let i = 0; i < shifted.length - 1; i++) {
      addTubeSegment(out, shifted[i], shifted[i + 1], r, lane.color);
    }
  }
}

/**
 * Build an interleaved Float32Array ([x, y, z, r, g, b] per vertex) for all non-printable
 * visual reference overlays (electronics, 24x WS2812B strips, 3D routed wires).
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
  const elecMesh = buildSceneMesh(activeParts);

  // 2) 24x exact WS2812B 5050 LED strip segments + 3D routed 3-wire bundles
  const extra: number[] = [];
  for (const led of payload.leds) {
    addWs2812Strip(extra, led, groupZOffset(led.group, exploded));
  }
  for (const wire of payload.wires) {
    addParallel3Wires(extra, wire.points, groupZOffset(wire.group, exploded));
  }

  const out = new Float32Array(elecMesh.length + extra.length);
  out.set(elecMesh, 0);
  out.set(extra, elecMesh.length);
  return out;
}
