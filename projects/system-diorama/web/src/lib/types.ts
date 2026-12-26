export type ColorRGB = [number, number, number];

export interface PartMeta {
  id: string;
  name: string;
  category: string;
  detail: string;
}

export interface BoxPart {
  kind: "box";
  x: number;
  y: number;
  z: number;
  w: number;
  d: number;
  h: number;
  color: ColorRGB;
  meta?: PartMeta;
}

export interface CylPart {
  kind: "cyl";
  x: number;
  y: number;
  z: number;
  r: number;
  h: number;
  color: ColorRGB;
}

export interface TubePart {
  kind: "tube";
  x: number;
  y: number;
  z: number;
  r: number;
  r_inner: number;
  h: number;
  a0?: number;
  a1?: number;
  color: ColorRGB;
}

export interface DiskPart {
  kind: "disk";
  x: number;
  y: number;
  z: number;
  r: number;
  h: number;
  a0?: number;
  a1?: number;
  color: ColorRGB;
}

export interface PocketPart {
  kind: "pocket";
  x: number;
  y: number;
  z: number;
  r: number;
  h: number;
  a0: number;
  a1: number;
  cutouts?: Array<{ x: number; y: number; w: number; d: number }>;
  color: ColorRGB;
}

export interface RampPart {
  kind: "ramp";
  x: number;
  y: number;
  z: number;
  run: number;
  d: number;
  rise: number;
  h: number;
  high?: "left" | "right";
  color: ColorRGB;
}

export interface MeshPart {
  kind: "mesh";
  vertices: [number, number, number][];
  faces: number[][];
  color: ColorRGB;
}

export type ScenePart = (BoxPart | CylPart | TubePart | DiskPart | PocketPart | RampPart | MeshPart) & {
  meta?: PartMeta;
};

export interface ScenePayload {
  units: string;
  parts: ScenePart[];
}

export interface StopSpec {
  id: number;
  x: number;
  y: number;
  w: number;
  d: number;
  h: number;
  cx: number;
  cy: number;
}

export interface LoadSpec {
  name: string;
  label: string;
  x: number;
  y: number;
  w: number;
  d: number;
  h: number;
  display_w?: number;
  display_h?: number;
  display_inset_x?: number;
  display_inset_z?: number;
  screen_w?: number;
  screen_h?: number;
}

export interface FillerSpec {
  name: string;
  label?: string;
  kind?: string;
  x: number;
  y: number;
  w: number;
  d: number;
  h: number;
}

export interface LayoutPayload {
  plinth: { x: number; y: number; w: number; d: number; h: number };
  road: { width: number; radius: number; left: number; right: number; front: number; back: number };
  centerline: { left: number; front: number; right: number; back: number; radius: number };
  stops: StopSpec[];
  loads: LoadSpec[];
  fillers: FillerSpec[];
  monument: { cx: number; cy: number; platform_w: number; platform_d: number };
  car: { w: number; d: number; h: number; cx: number; cy: number };
  clearances: string[];
  rev: string;
}
