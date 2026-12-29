"use client";

import { useCallback, useEffect, useLayoutEffect, useMemo, useRef, useState } from "react";
import { Cpu, Crosshair, Eye, EyeOff, Layers, Paintbrush, Palette, Radio, RefreshCw, RotateCcw, Sparkles, Sun } from "lucide-react";
import { getCameraMVP, poseFromTarget, useFreeCamera, type FreeCameraState } from "@/lib/camera";
import { buildOverlayMesh, type PrintableOverlayPayload } from "@/lib/electronicsOverlay";
import {
  BUILTIN_LED_PALETTES,
  DEFAULT_LED_PALETTE,
  type LedPaletteDefinition,
  type LedPalettesApiResponse,
  type WallustPaletteStatus,
} from "@/lib/ledPalettes";
import {
  buildLedLightUniforms,
  createPrintableRenderPipeline,
  MAX_SHADER_LIGHTS,
  type LedLightUniformData,
  type PrintableRenderPipeline,
} from "@/lib/printableShaders";
import {
  DEFAULT_PRINTABLE_VIEWER_SETTINGS,
  loadPrintableViewerSettings,
  savePrintableViewerSettings,
  type PrintableViewerCamera,
  type PrintableViewerSettings,
} from "@/lib/printableViewerSettings";
import { createGpuWebGLContext, invertMat4, type GpuContextInfo } from "@/lib/webgl";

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
  /** Interleaved [x, y, z, nx, ny, nz, r, g, b] per vertex */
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

  let minX = Infinity, minY = Infinity, minZ = Infinity;
  let maxX = -Infinity, maxY = -Infinity, maxZ = -Infinity;

  if (isBinary) {
    const view = new DataView(buf);
    const triCount = view.getUint32(80, true);
    const out = new Float32Array(triCount * 27);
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
      const rawNx = uy * vz - uz * vy, rawNy = uz * vx - ux * vz, rawNz = ux * vy - uy * vx;
      const nlen = Math.hypot(rawNx, rawNy, rawNz) || 1;
      const nx = rawNx / nlen, ny = rawNy / nlen, nz = rawNz / nlen;
      const [r, g, b] = colorRules.length
        ? pickTriColor(
            (ax + bx + cx) / 3 - 0.15 * nx,
            (ay + by + cy) / 3 - 0.15 * ny,
            (rawAz + rawBz + rawCz) / 3 - 0.15 * nz,
            baseColor,
            colorRules,
          )
        : baseColor;
      out[o++] = ax; out[o++] = ay; out[o++] = az; out[o++] = nx; out[o++] = ny; out[o++] = nz; out[o++] = r; out[o++] = g; out[o++] = b;
      out[o++] = bx; out[o++] = by; out[o++] = bz; out[o++] = nx; out[o++] = ny; out[o++] = nz; out[o++] = r; out[o++] = g; out[o++] = b;
      out[o++] = cx; out[o++] = cy; out[o++] = cz; out[o++] = nx; out[o++] = ny; out[o++] = nz; out[o++] = r; out[o++] = g; out[o++] = b;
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
  const out = new Float32Array(triCount * 27);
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
    const rawNx = uy * vz - uz * vy, rawNy = uz * vx - ux * vz, rawNz = ux * vy - uy * vx;
    const nlen = Math.hypot(rawNx, rawNy, rawNz) || 1;
    const nx = rawNx / nlen, ny = rawNy / nlen, nz = rawNz / nlen;
    const [r, g, b] = colorRules.length
      ? pickTriColor(
          (ax + bx + cx) / 3 - 0.15 * nx,
          (ay + by + cy) / 3 - 0.15 * ny,
          (rawAz + rawBz + rawCz) / 3 - 0.15 * nz,
          baseColor,
          colorRules,
        )
      : baseColor;
    out[o++] = ax; out[o++] = ay; out[o++] = az; out[o++] = nx; out[o++] = ny; out[o++] = nz; out[o++] = r; out[o++] = g; out[o++] = b;
    out[o++] = bx; out[o++] = by; out[o++] = bz; out[o++] = nx; out[o++] = ny; out[o++] = nz; out[o++] = r; out[o++] = g; out[o++] = b;
    out[o++] = cx; out[o++] = cy; out[o++] = cz; out[o++] = nx; out[o++] = ny; out[o++] = nz; out[o++] = r; out[o++] = g; out[o++] = b;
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
    for (let i = 0; i < v.length; i += 27) {
      const ax = v[i], ay = v[i + 1], az = v[i + 2];
      const e1x = v[i + 9] - ax, e1y = v[i + 10] - ay, e1z = v[i + 11] - az;
      const e2x = v[i + 18] - ax, e2y = v[i + 19] - ay, e2z = v[i + 20] - az;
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

function snapshotCamera(cam: FreeCameraState): PrintableViewerCamera {
  return {
    pos: [cam.pos[0], cam.pos[1], cam.pos[2]],
    yaw: cam.yaw,
    pitch: cam.pitch,
  };
}

function applyCamera(cam: FreeCameraState, pose: PrintableViewerCamera): void {
  cam.pos[0] = pose.pos[0];
  cam.pos[1] = pose.pos[1];
  cam.pos[2] = pose.pos[2];
  cam.yaw = pose.yaw;
  cam.pitch = pose.pitch;
}

export function PrintablePanel() {
  const [files, setFiles] = useState<PrintableFile[]>([]);
  const [hidden, setHidden] = useState<Record<string, boolean>>({});
  const [exploded, setExploded] = useState(false);
  const [boxOnly, setBoxOnly] = useState(false);
  const [showElectronics, setShowElectronics] = useState(false);
  const [overlayData, setOverlayData] = useState<PrintableOverlayPayload | null>(null);
  const [painted, setPainted] = useState(true);
  const [shaderMode, setShaderMode] = useState(DEFAULT_PRINTABLE_VIEWER_SETTINGS.shaderMode);
  const [ambientIntensity, setAmbientIntensity] = useState(DEFAULT_PRINTABLE_VIEWER_SETTINGS.ambientIntensity);
  const [ledIntensity, setLedIntensity] = useState(DEFAULT_PRINTABLE_VIEWER_SETTINGS.ledIntensity);
  const [activeLedStop, setActiveLedStop] = useState(DEFAULT_PRINTABLE_VIEWER_SETTINGS.activeLedStop);
  const [ledPalette, setLedPalette] = useState(DEFAULT_PRINTABLE_VIEWER_SETTINGS.ledPalette);
  const [ledPalettes, setLedPalettes] = useState<LedPaletteDefinition[]>(() => [...BUILTIN_LED_PALETTES]);
  const [wallustStatus, setWallustStatus] = useState<WallustPaletteStatus>({
    available: false,
    rev: "",
    source: null,
  });
  const wallustRevRef = useRef<string>("");
  const [gpuInfo, setGpuInfo] = useState<Pick<GpuContextInfo, "version" | "renderer" | "shortLabel" | "isSoftware"> | null>(null);
  const [palettes, setPalettes] = useState<string[]>([]);
  const [activePalette, setActivePalette] = useState<string>("");
  const [switchingPalette, setSwitchingPalette] = useState(false);
  const [hoverHighlight, setHoverHighlight] = useState(true);
  const [hoveredPart, setHoveredPart] = useState<string | null>(null);
  const [selectedPart, setSelectedPart] = useState<string | null>(null);
  const [live, setLive] = useState(true);
  const [settingsReady, setSettingsReady] = useState(false);
  const [lastUpdated, setLastUpdated] = useState<string>("");
  const [parsed, setParsed] = useState<ParsedStl[]>([]);
  const [printPlan, setPrintPlan] = useState<PrintPlan | null>(null);
  const revRef = useRef<string>("");
  const rawCacheRef = useRef<Map<string, { mtimeMs: number; buf: ArrayBuffer }>>(new Map());
  const hoveredPartRef = useRef<string | null>(null);
  const itemRefs = useRef<Record<string, HTMLButtonElement | null>>({});

  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const fpsBadgeRef = useRef<HTMLSpanElement | null>(null);
  const hasInitCenterRef = useRef(false);
  const mvpRef = useRef<Float32Array | null>(null);
  const pipelineRef = useRef<PrintableRenderPipeline | null>(null);
  const shaderStateRef = useRef<{
    shaderMode: boolean;
    ambientIntensity: number;
    ledIntensity: number;
    leds: LedLightUniformData;
  }>({
    shaderMode: DEFAULT_PRINTABLE_VIEWER_SETTINGS.shaderMode,
    ambientIntensity: DEFAULT_PRINTABLE_VIEWER_SETTINGS.ambientIntensity,
    ledIntensity: DEFAULT_PRINTABLE_VIEWER_SETTINGS.ledIntensity,
    leds: {
      ledCount: 0,
      count: 0,
      positions: new Float32Array(MAX_SHADER_LIGHTS * 4),
      colors: new Float32Array(MAX_SHADER_LIGHTS * 3),
      posKey: "0:0:0",
    },
  });
  const settingsRef = useRef<PrintableViewerSettings>({
    hidden,
    exploded,
    boxOnly,
    showElectronics,
    painted,
    shaderMode,
    ambientIntensity,
    ledIntensity,
    activeLedStop,
    ledPalette,
    hoverHighlight,
    live,
    selectedPart,
    camera: null,
  });
  settingsRef.current = {
    hidden,
    exploded,
    boxOnly,
    showElectronics,
    painted,
    shaderMode,
    ambientIntensity,
    ledIntensity,
    activeLedStop,
    ledPalette,
    hoverHighlight,
    live,
    selectedPart,
    camera: settingsRef.current.camera,
  };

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
    let cancelled = false;
    fetch("/api/printable-palettes", { cache: "no-store" })
      .then((res) => (res.ok ? res.json() : null))
      .then((data: { palettes?: string[]; activePalette?: string } | null) => {
        if (cancelled || !data) return;
        setPalettes(data.palettes ?? []);
        setActivePalette(data.activePalette ?? "");
      })
      .catch(() => {});
    return () => {
      cancelled = true;
    };
  }, []);

  const handlePaletteChange = useCallback(
    async (nextPalette: string) => {
      if (!nextPalette || switchingPalette) return;
      setSwitchingPalette(true);
      try {
        const res = await fetch("/api/printable-palettes", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ palette: nextPalette }),
        });
        if (!res.ok) return;
        const data = (await res.json()) as { activePalette?: string };
        setActivePalette(data.activePalette ?? nextPalette);
        if (!painted) {
          setPainted(true);
        } else {
          await fetchPrintable(true);
        }
      } finally {
        setSwitchingPalette(false);
      }
    },
    [fetchPrintable, painted, switchingPalette],
  );

  useEffect(() => {
    if (!settingsReady) return;
    fetchPrintable(true);
  }, [fetchPrintable, settingsReady]);

  useEffect(() => {
    if ((!showElectronics && !shaderMode) || overlayData) return;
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
  }, [showElectronics, shaderMode, overlayData]);

  const fetchLedPalettes = useCallback(async (force = false) => {
    try {
      const res = await fetch("/api/printable-led-palettes", { cache: "no-store" });
      if (!res.ok) return;
      const data = (await res.json()) as LedPalettesApiResponse;
      if (!force && data.wallust?.rev && data.wallust.rev === wallustRevRef.current) return;
      wallustRevRef.current = data.wallust?.rev ?? "";
      if (Array.isArray(data.palettes) && data.palettes.length > 0) {
        setLedPalettes(data.palettes);
      }
      if (data.wallust) {
        setWallustStatus(data.wallust);
      }
    } catch {
      // Ignore transient fetch errors
    }
  }, []);

  useEffect(() => {
    fetchLedPalettes(true);
  }, [fetchLedPalettes]);

  useEffect(() => {
    if (!settingsReady || !live || ledPalette !== "wallust") return;
    fetchLedPalettes(false);
    const id = window.setInterval(() => fetchLedPalettes(false), 2500);
    return () => window.clearInterval(id);
  }, [settingsReady, live, ledPalette, fetchLedPalettes]);

  useEffect(() => {
    if (!settingsReady || !live) return;
    const id = setInterval(() => fetchPrintable(false), 2500);
    return () => clearInterval(id);
  }, [live, fetchPrintable, settingsReady]);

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

  // Non-printable visual reference overlay (electronics, 22x WS2812B strips, 3D wires).
  // Strictly excluded from filament grams, print time, bounding box, and STL part list.
  const overlayVerts = useMemo(() => {
    if (!showElectronics || !overlayData) return null;
    return buildOverlayMesh(overlayData, { exploded, boxOnly });
  }, [showElectronics, overlayData, exploded, boxOnly]);

  const activeLedPaletteDef = useMemo(
    () => ledPalettes.find((p) => p.id === ledPalette) ?? DEFAULT_LED_PALETTE,
    [ledPalettes, ledPalette],
  );

  const ledLightUniforms = useMemo(
    () =>
      buildLedLightUniforms(overlayData?.leds ?? [], {
        exploded,
        boxOnly,
        activeStop: activeLedStop,
        palette: activeLedPaletteDef.roles,
      }),
    [overlayData, exploded, boxOnly, activeLedStop, activeLedPaletteDef],
  );
  shaderStateRef.current = {
    shaderMode,
    ambientIntensity,
    ledIntensity,
    leds: ledLightUniforms,
  };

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

  const persistSettings = useCallback(() => {
    const next: PrintableViewerSettings = {
      ...settingsRef.current,
      camera: snapshotCamera(camRef.current),
    };
    settingsRef.current = next;
    savePrintableViewerSettings(next);
  }, [camRef]);

  useLayoutEffect(() => {
    const stored = loadPrintableViewerSettings();
    if (stored) {
      setHidden(stored.hidden);
      setExploded(stored.exploded);
      setBoxOnly(stored.boxOnly);
      setShowElectronics(stored.showElectronics);
      setPainted(stored.painted);
      setShaderMode(stored.shaderMode);
      setAmbientIntensity(stored.ambientIntensity);
      setLedIntensity(stored.ledIntensity);
      setActiveLedStop(stored.activeLedStop);
      setLedPalette(stored.ledPalette);
      setHoverHighlight(stored.hoverHighlight);
      setLive(stored.live);
      setSelectedPart(stored.selectedPart);
      settingsRef.current = stored;
      if (stored.camera) {
        applyCamera(camRef.current, stored.camera);
        hasInitCenterRef.current = true;
      }
    }
    setSettingsReady(true);
  }, [camRef]);

  useEffect(() => {
    if (!settingsReady) return;
    persistSettings();
  }, [
    settingsReady,
    persistSettings,
    hidden,
    exploded,
    boxOnly,
    showElectronics,
    painted,
    shaderMode,
    ambientIntensity,
    ledIntensity,
    activeLedStop,
    ledPalette,
    hoverHighlight,
    live,
    selectedPart,
  ]);

  useEffect(() => {
    if (!settingsReady) return;
    const id = window.setInterval(() => persistSettings(), 400);
    const onHide = () => persistSettings();
    window.addEventListener("pagehide", onHide);
    window.addEventListener("beforeunload", onHide);
    return () => {
      window.clearInterval(id);
      window.removeEventListener("pagehide", onHide);
      window.removeEventListener("beforeunload", onHide);
      persistSettings();
    };
  }, [settingsReady, persistSettings]);

  const resetView = useCallback(() => {
    reset();
    persistSettings();
  }, [reset, persistSettings]);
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
    const pipeline = pipelineRef.current;
    if (!pipeline) return;
    const stlFloats = visibleParts.reduce((s, p) => s + p.verts.length, 0);
    const stlMerged = new Float32Array(stlFloats);
    let offset = 0;
    for (const p of visibleParts) {
      stlMerged.set(p.verts, offset);
      offset += p.verts.length;
    }
    pipeline.uploadMesh(stlMerged, overlayVerts);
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
    const ctx = createGpuWebGLContext(canvas);
    if (!ctx) return;
    const { gl, version } = ctx;
    setGpuInfo({
      version,
      renderer: ctx.renderer,
      shortLabel: ctx.shortLabel,
      isSoftware: ctx.isSoftware,
    });

    const pipeline = createPrintableRenderPipeline(gl, version === "webgl2");
    pipelineRef.current = pipeline;

    const resize = () => {
      const rect = canvas.getBoundingClientRect();
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      canvas.width = Math.max(1, Math.floor(rect.width * dpr));
      canvas.height = Math.max(1, Math.floor(rect.height * dpr));
      pipeline.resize(canvas.width, canvas.height);
    };
    resize();
    const ro = new ResizeObserver(resize);
    ro.observe(canvas);

    let raf = 0;
    let last = performance.now();
    let fpsAccum = 0;
    let fpsFrames = 0;
    const draw = (now: number) => {
      const rawDt = (now - last) / 1000;
      const dt = Math.min(0.05, Math.max(0, rawDt));
      last = now;
      step(dt);

      const p = pipelineRef.current;
      if (p) {
        const s = shaderStateRef.current;
        const cam = camRef.current;
        const mvp = getCameraMVP(cam, canvas.width, canvas.height);
        mvpRef.current = mvp;
        p.render({
          width: canvas.width,
          height: canvas.height,
          mvp,
          cameraPos: [cam.pos[0], cam.pos[1], cam.pos[2]],
          shaderMode: s.shaderMode,
          ambientIntensity: s.ambientIntensity,
          ledIntensity: s.ledIntensity,
          leds: s.leds,
        });
        fpsAccum += rawDt;
        fpsFrames += 1;
        if (fpsAccum >= 0.35 && fpsBadgeRef.current) {
          const fps = Math.round(fpsFrames / fpsAccum);
          fpsBadgeRef.current.textContent = s.shaderMode ? `Live Shadows · ${fps} fps` : "";
          fpsAccum = 0;
          fpsFrames = 0;
        }
      }
      raf = requestAnimationFrame(draw);
    };
    raf = requestAnimationFrame(draw);
    return () => {
      cancelAnimationFrame(raf);
      ro.disconnect();
      pipeline.dispose();
      pipelineRef.current = null;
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
            {palettes.length > 0 && (
              <select
                aria-label="Color palette"
                value={activePalette}
                disabled={switchingPalette}
                onChange={(e) => handlePaletteChange(e.target.value)}
                className="rounded-lg border border-slate-700 bg-slate-900 px-2.5 py-1.5 text-xs font-medium text-slate-200 transition hover:border-sky-400/70 focus:border-sky-400 focus:outline-none disabled:opacity-50"
                title="Switch painted preview color palette"
              >
                {palettes.map((name) => (
                  <option key={name} value={name}>
                    {name}
                  </option>
                ))}
              </select>
            )}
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
              onClick={() => setShaderMode((s) => !s)}
              className={`flex items-center gap-1.5 rounded-lg border px-2.5 py-1.5 text-xs font-medium transition ${
                shaderMode ? "border-amber-400 bg-amber-400/20 text-amber-200" : "border-slate-700 bg-slate-900 text-slate-200 hover:border-slate-500"
              }`}
              title="Toggle live GPU deferred shader with ambient SSAO + 22 omnidirectional shadowed WS2812B LEDs"
            >
              <Sparkles className="h-3.5 w-3.5" />
              {shaderMode ? "LED Shader" : "Shader"}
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

        {shaderMode && (
          <div className="mb-2 flex flex-wrap items-center gap-x-4 gap-y-2 rounded-lg border border-amber-400/30 bg-slate-900/80 px-3 py-2 text-xs text-slate-200">
            <label className="flex items-center gap-2">
              <Sun className="h-3.5 w-3.5 text-sky-300" />
              <span className="text-slate-400">Ambient</span>
              <input
                type="range"
                min={0}
                max={100}
                value={Math.round(ambientIntensity * 100)}
                onChange={(e) => setAmbientIntensity(Number(e.target.value) / 100)}
                className="h-1.5 w-24 accent-sky-400"
              />
              <span className="w-8 font-mono text-[11px] text-slate-300">{Math.round(ambientIntensity * 100)}%</span>
            </label>
            <label className="flex items-center gap-2">
              <Sparkles className="h-3.5 w-3.5 text-amber-300" />
              <span className="text-slate-400">LEDs ({ledLightUniforms.ledCount})</span>
              <input
                type="range"
                min={0}
                max={200}
                value={Math.round(ledIntensity * 100)}
                onChange={(e) => setLedIntensity(Number(e.target.value) / 100)}
                className="h-1.5 w-24 accent-amber-400"
              />
              <span className="w-9 font-mono text-[11px] text-slate-300">{Math.round(ledIntensity * 100)}%</span>
            </label>
            <div className="flex items-center gap-2">
              <Palette className="h-3.5 w-3.5 text-amber-300" />
              <span className="text-slate-400">LED Palette</span>
              <select
                aria-label="LED palette"
                value={ledPalette}
                onChange={(e) => {
                  const next = e.target.value;
                  setLedPalette(next);
                  if (next === "wallust") {
                    fetchLedPalettes(true);
                  }
                }}
                className="rounded-md border border-slate-700 bg-slate-950 px-2 py-1 text-xs font-medium text-slate-200 transition hover:border-amber-400/70 focus:border-amber-400 focus:outline-none"
                title={activeLedPaletteDef.description}
              >
                {ledPalettes.map((p) => (
                  <option key={p.id} value={p.id}>
                    {p.label}
                  </option>
                ))}
              </select>
              <span className="flex items-center gap-1" title={activeLedPaletteDef.swatches.join(" · ")}>
                {activeLedPaletteDef.swatches.slice(0, 4).map((hex, i) => (
                  <span
                    key={`${activeLedPaletteDef.id}-${i}`}
                    className="h-2.5 w-2.5 rounded-full ring-1 ring-white/20"
                    style={{ backgroundColor: hex }}
                  />
                ))}
              </span>
              {ledPalette === "wallust" && (
                <span
                  className={`rounded-full px-1.5 py-0.5 text-[10px] font-medium ${
                    wallustStatus.available
                      ? live
                        ? "bg-emerald-500/15 text-emerald-300 ring-1 ring-emerald-500/30"
                        : "bg-slate-800 text-slate-400"
                      : "bg-amber-500/15 text-amber-300 ring-1 ring-amber-500/30"
                  }`}
                  title={
                    wallustStatus.available
                      ? `Reading live wallust colors from ${wallustStatus.source ?? "host"}`
                      : "Wallust palette file not found; using fallback colors"
                  }
                >
                  {wallustStatus.available ? (live ? "live" : "paused") : "fallback"}
                </span>
              )}
            </div>
            <div className="flex flex-wrap items-center gap-1">
              <span className="mr-1 text-slate-400">Focus Stop</span>
              {[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10].map((stop) => (
                <button
                  key={stop}
                  type="button"
                  onClick={() => setActiveLedStop(stop)}
                  className={`rounded px-1.5 py-0.5 font-mono text-[11px] transition ${
                    activeLedStop === stop
                      ? "bg-amber-400 font-semibold text-slate-950"
                      : "bg-slate-800 text-slate-300 hover:bg-slate-700"
                  }`}
                  title={stop === 0 ? "Even warm glow across all stops" : `Focus workspace stop ${stop} LED`}
                >
                  {stop === 0 ? "All" : stop}
                </button>
              ))}
            </div>
          </div>
        )}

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
            onClick={resetView}
            title="Reset camera (R)"
            className="absolute right-3 top-3 flex items-center gap-1.5 rounded-lg border border-slate-700/80 bg-slate-900/85 px-2.5 py-1.5 text-xs text-slate-200 backdrop-blur hover:border-amber-400/60 hover:text-amber-300"
          >
            <RotateCcw className="h-3.5 w-3.5" />
            Reset view
          </button>
          {gpuInfo && (
            <div className="pointer-events-none absolute bottom-3 right-3 flex items-center gap-2">
              {shaderMode && (
                <span
                  ref={fpsBadgeRef}
                  className="rounded-lg border border-amber-400/40 bg-slate-950/85 px-2.5 py-1 font-mono text-[11px] text-amber-200 backdrop-blur"
                >
                  Live Shadows
                </span>
              )}
              <div
                title={`${gpuInfo.version.toUpperCase()} · ${gpuInfo.renderer}`}
                className={`rounded-lg border px-2.5 py-1 font-mono text-[11px] backdrop-blur ${
                  gpuInfo.isSoftware
                    ? "border-amber-500/50 bg-amber-950/80 text-amber-200"
                    : "border-emerald-500/35 bg-slate-950/80 text-emerald-300"
                }`}
              >
                {gpuInfo.version.toUpperCase()} · {gpuInfo.shortLabel}
              </div>
            </div>
          )}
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
