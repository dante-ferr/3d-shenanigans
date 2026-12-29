export type RgbTuple = [number, number, number];

export interface LedPaletteRoles {
  /** Focused workspace stop LED (brightest accent) */
  activeStop: RgbTuple;
  /** Workspace stops when Focus Stop = All (0) */
  stopAll: RgbTuple;
  /** Non-focused workspace stops */
  stopInactive: RgbTuple;
  /** Central four-column courtyard monument (MON) */
  monument: RgbTuple;
  /** Back-left civic load pair (LE) */
  loadPair: RgbTuple;
  /** Courtyard tower (T) */
  tower: RgbTuple;
  /** Lower front apron LEDs (P1, P4, P8) */
  apron: RgbTuple;
  /** Remaining filler buildings (BR, S5, W8, B, N9) */
  filler: RgbTuple;
  /** Multiplier applied to 1-bounce window-cavity VPLs */
  bounceTint: RgbTuple;
}

export interface LedPaletteDefinition {
  id: string;
  label: string;
  description: string;
  live?: boolean;
  available?: boolean;
  source?: string | null;
  /** Representative sRGB hex swatches for UI preview */
  swatches: string[];
  roles: LedPaletteRoles;
}

export interface WallustPaletteStatus {
  available: boolean;
  rev: string;
  source: string | null;
  rawColors?: string[];
}

export interface LedPalettesApiResponse {
  defaultPalette: string;
  palettes: LedPaletteDefinition[];
  wallust: WallustPaletteStatus;
}

export const DEFAULT_LED_PALETTE: LedPaletteDefinition = {
  id: "default",
  label: "Warm Architectural",
  description: "Balanced warm tungsten stops with ivory monument and cool-blue load pair.",
  swatches: ["#ffb347", "#ffd89b", "#55b5ff", "#d9823b"],
  roles: {
    activeStop: [3.2, 1.75, 0.36],
    stopAll: [1.75, 1.05, 0.38],
    stopInactive: [1.05, 0.62, 0.22],
    monument: [1.65, 1.28, 0.74],
    loadPair: [0.52, 1.15, 1.65],
    tower: [1.22, 0.78, 0.34],
    apron: [1.15, 0.70, 0.28],
    filler: [1.02, 0.62, 0.25],
    bounceTint: [0.92, 0.84, 0.74],
  },
};

export const BUILTIN_LED_PALETTES: readonly LedPaletteDefinition[] = [
  DEFAULT_LED_PALETTE,
  {
    id: "warm-amber",
    label: "Warm Amber",
    description: "Deep candlelit amber and honey gold across every street and facade.",
    swatches: ["#ff9a2e", "#ffb84d", "#ffcf75", "#cc661d"],
    roles: {
      activeStop: [3.4, 1.45, 0.18],
      stopAll: [1.9, 0.92, 0.20],
      stopInactive: [1.15, 0.52, 0.12],
      monument: [2.1, 1.28, 0.42],
      loadPair: [1.65, 0.82, 0.22],
      tower: [1.85, 0.96, 0.24],
      apron: [1.3, 0.58, 0.14],
      filler: [1.05, 0.48, 0.12],
      bounceTint: [0.94, 0.80, 0.64],
    },
  },
  {
    id: "cyber-cyan",
    label: "Cyber Cyan",
    description: "Electric cyan stops, crisp ice-white monument, and violet-blue accents.",
    swatches: ["#22eeff", "#38bdf8", "#a855f7", "#e0f7ff"],
    roles: {
      activeStop: [0.35, 2.55, 3.3],
      stopAll: [0.24, 1.45, 1.95],
      stopInactive: [0.14, 0.85, 1.22],
      monument: [1.25, 1.65, 1.95],
      loadPair: [1.35, 0.45, 2.25],
      tower: [0.38, 1.75, 1.65],
      apron: [0.22, 1.05, 1.55],
      filler: [0.18, 0.78, 1.18],
      bounceTint: [0.88, 0.92, 0.95],
    },
  },
  {
    id: "neon-synth",
    label: "Neon Synth",
    description: "Synthwave magenta focus, ultraviolet streets, and electric cyan civic towers.",
    swatches: ["#ff2e97", "#a855f7", "#00e5ff", "#ffb86c"],
    roles: {
      activeStop: [3.2, 0.32, 1.95],
      stopAll: [1.75, 0.34, 1.55],
      stopInactive: [0.95, 0.24, 1.25],
      monument: [2.05, 1.12, 0.62],
      loadPair: [0.22, 1.75, 2.25],
      tower: [0.35, 1.45, 2.15],
      apron: [1.55, 0.30, 1.05],
      filler: [0.85, 0.26, 1.15],
      bounceTint: [0.90, 0.88, 0.92],
    },
  },
  {
    id: "emerald-matrix",
    label: "Emerald Matrix",
    description: "Phosphor emerald focus with deep jade streets and mint-teal highlights.",
    swatches: ["#10ff88", "#22c55e", "#2dd4bf", "#a7f3d0"],
    roles: {
      activeStop: [0.35, 3.15, 1.35],
      stopAll: [0.22, 1.75, 0.82],
      stopInactive: [0.14, 1.02, 0.48],
      monument: [0.95, 1.85, 1.35],
      loadPair: [0.22, 1.45, 1.55],
      tower: [0.42, 1.85, 0.92],
      apron: [0.18, 1.18, 0.68],
      filler: [0.14, 0.92, 0.46],
      bounceTint: [0.88, 0.94, 0.90],
    },
  },
  {
    id: "sunset-glow",
    label: "Sunset Glow",
    description: "Coral-orange focus, rose-gold monument, and twilight plum load pair.",
    swatches: ["#ff5e3a", "#ff9e64", "#f472b6", "#8b5cf6"],
    roles: {
      activeStop: [3.3, 0.95, 0.35],
      stopAll: [1.95, 0.72, 0.42],
      stopInactive: [1.18, 0.44, 0.32],
      monument: [2.1, 1.15, 0.95],
      loadPair: [1.05, 0.48, 1.85],
      tower: [1.85, 0.62, 0.88],
      apron: [1.45, 0.56, 0.38],
      filler: [1.08, 0.42, 0.48],
      bounceTint: [0.92, 0.86, 0.84],
    },
  },
  {
    id: "monochrome-white",
    label: "Monochrome White",
    description: "Crisp architectural gallery white with clean luminance hierarchy.",
    swatches: ["#ffffff", "#e2e8f0", "#cbd5e1", "#94a3b8"],
    roles: {
      activeStop: [2.85, 2.85, 2.85],
      stopAll: [1.55, 1.55, 1.58],
      stopInactive: [0.92, 0.92, 0.96],
      monument: [1.95, 1.92, 1.86],
      loadPair: [1.35, 1.42, 1.52],
      tower: [1.55, 1.52, 1.48],
      apron: [1.12, 1.12, 1.15],
      filler: [0.88, 0.88, 0.92],
      bounceTint: [0.90, 0.90, 0.90],
    },
  },
];

/**
 * Convert a #RRGGBB hex string into a linear HDR RGB triplet scaled to a target visual peak.
 */
export function hexToHdrLed(hex: string, targetPeak: number): RgbTuple {
  const clean = hex.trim().replace(/^#/, "");
  if (!/^[0-9a-fA-F]{6}$/.test(clean)) {
    return [targetPeak, targetPeak * 0.75, targetPeak * 0.45];
  }
  const sr = parseInt(clean.slice(0, 2), 16) / 255;
  const sg = parseInt(clean.slice(2, 4), 16) / 255;
  const sb = parseInt(clean.slice(4, 6), 16) / 255;

  // sRGB -> linear
  const lr = Math.pow(sr, 2.2);
  const lg = Math.pow(sg, 2.2);
  const lb = Math.pow(sb, 2.2);

  const maxC = Math.max(lr, lg, lb);
  if (maxC < 0.002) {
    return [targetPeak * 0.85, targetPeak * 0.85, targetPeak * 0.9];
  }
  const luma = 0.2126 * lr + 0.7152 * lg + 0.0722 * lb;
  const energy = 0.65 * maxC + 0.35 * luma;
  const scale = targetPeak / Math.max(energy, 0.05);

  return [
    Number((lr * scale).toFixed(3)),
    Number((lg * scale).toFixed(3)),
    Number((lb * scale).toFixed(3)),
  ];
}

/**
 * Build a live Wallust LED palette from a 16-color ANSI palette array (#RRGGBB).
 * Maps distinct wallust accent slots across the diorama's LED roles.
 */
export function buildWallustLedPalette(
  colors: string[],
  source: string | null,
): LedPaletteDefinition {
  const pick = (idx: number, fallback: string): string => {
    const c = colors[idx];
    return typeof c === "string" && /^#?[0-9a-fA-F]{6}$/.test(c.trim())
      ? `#${c.trim().replace(/^#/, "").toUpperCase()}`
      : fallback;
  };

  const cActive = pick(11, pick(3, "#FFB347"));
  const cStopAll = pick(12, pick(4, "#75A7B4"));
  const cStopInactive = pick(4, pick(12, "#5398AC"));
  const cMonument = pick(15, pick(7, "#E8EEF2"));
  const cLoadPair = pick(13, pick(5, "#4D9772"));
  const cTower = pick(10, pick(2, "#969B65"));
  const cApron = pick(14, pick(6, "#5398AC"));
  const cFiller = pick(9, pick(1, "#357C97"));

  return {
    id: "wallust",
    label: "Wallust (Live)",
    description: "Live colors synced from the active wallust wallpaper theme on this machine.",
    live: true,
    available: true,
    source,
    swatches: [cActive, cStopAll, cLoadPair, cMonument, cTower],
    roles: {
      activeStop: hexToHdrLed(cActive, 2.95),
      stopAll: hexToHdrLed(cStopAll, 1.65),
      stopInactive: hexToHdrLed(cStopInactive, 1.05),
      monument: hexToHdrLed(cMonument, 1.65),
      loadPair: hexToHdrLed(cLoadPair, 1.55),
      tower: hexToHdrLed(cTower, 1.45),
      apron: hexToHdrLed(cApron, 1.20),
      filler: hexToHdrLed(cFiller, 1.02),
      bounceTint: [0.90, 0.90, 0.90],
    },
  };
}
