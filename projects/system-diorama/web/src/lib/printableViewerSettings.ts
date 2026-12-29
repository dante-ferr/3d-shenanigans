export const PRINTABLE_VIEWER_SETTINGS_KEY = "system-diorama.printable-viewer.v1";

export interface PrintableViewerCamera {
  pos: [number, number, number];
  yaw: number;
  pitch: number;
}

export interface PrintableViewerSettings {
  hidden: Record<string, boolean>;
  exploded: boolean;
  boxOnly: boolean;
  showElectronics: boolean;
  painted: boolean;
  shaderMode: boolean;
  ambientIntensity: number;
  ledIntensity: number;
  activeLedStop: number;
  ledPalette: string;
  hoverHighlight: boolean;
  live: boolean;
  selectedPart: string | null;
  camera: PrintableViewerCamera | null;
}

export const DEFAULT_PRINTABLE_VIEWER_SETTINGS: PrintableViewerSettings = {
  hidden: {},
  exploded: false,
  boxOnly: false,
  showElectronics: false,
  painted: true,
  shaderMode: false,
  ambientIntensity: 0.24,
  ledIntensity: 1.0,
  activeLedStop: 1,
  ledPalette: "default",
  hoverHighlight: true,
  live: true,
  selectedPart: null,
  camera: null,
};

function isFiniteNumber(value: unknown): value is number {
  return typeof value === "number" && Number.isFinite(value);
}

function parseHidden(value: unknown): Record<string, boolean> {
  if (!value || typeof value !== "object" || Array.isArray(value)) return {};
  const hidden: Record<string, boolean> = {};
  for (const [name, flag] of Object.entries(value as Record<string, unknown>)) {
    if (typeof flag === "boolean") hidden[name] = flag;
  }
  return hidden;
}

function parseCamera(value: unknown): PrintableViewerCamera | null {
  if (!value || typeof value !== "object" || Array.isArray(value)) return null;
  const camera = value as Record<string, unknown>;
  const pos = camera.pos;
  if (!Array.isArray(pos) || pos.length !== 3) return null;
  if (!isFiniteNumber(pos[0]) || !isFiniteNumber(pos[1]) || !isFiniteNumber(pos[2])) return null;
  if (!isFiniteNumber(camera.yaw) || !isFiniteNumber(camera.pitch)) return null;
  return {
    pos: [pos[0], pos[1], pos[2]],
    yaw: camera.yaw,
    pitch: camera.pitch,
  };
}

export function parsePrintableViewerSettings(value: unknown): PrintableViewerSettings | null {
  if (!value || typeof value !== "object" || Array.isArray(value)) return null;
  const raw = value as Record<string, unknown>;
  return {
    hidden: parseHidden(raw.hidden),
    exploded: typeof raw.exploded === "boolean" ? raw.exploded : DEFAULT_PRINTABLE_VIEWER_SETTINGS.exploded,
    boxOnly: typeof raw.boxOnly === "boolean" ? raw.boxOnly : DEFAULT_PRINTABLE_VIEWER_SETTINGS.boxOnly,
    showElectronics:
      typeof raw.showElectronics === "boolean"
        ? raw.showElectronics
        : DEFAULT_PRINTABLE_VIEWER_SETTINGS.showElectronics,
    painted: typeof raw.painted === "boolean" ? raw.painted : DEFAULT_PRINTABLE_VIEWER_SETTINGS.painted,
    shaderMode:
      typeof raw.shaderMode === "boolean"
        ? raw.shaderMode
        : DEFAULT_PRINTABLE_VIEWER_SETTINGS.shaderMode,
    ambientIntensity:
      isFiniteNumber(raw.ambientIntensity)
        ? Math.min(1, Math.max(0, raw.ambientIntensity))
        : DEFAULT_PRINTABLE_VIEWER_SETTINGS.ambientIntensity,
    ledIntensity:
      isFiniteNumber(raw.ledIntensity)
        ? Math.min(2, Math.max(0, raw.ledIntensity))
        : DEFAULT_PRINTABLE_VIEWER_SETTINGS.ledIntensity,
    activeLedStop:
      isFiniteNumber(raw.activeLedStop)
        ? Math.min(10, Math.max(0, Math.round(raw.activeLedStop)))
        : DEFAULT_PRINTABLE_VIEWER_SETTINGS.activeLedStop,
    ledPalette:
      typeof raw.ledPalette === "string" && raw.ledPalette.trim().length > 0
        ? raw.ledPalette.trim()
        : DEFAULT_PRINTABLE_VIEWER_SETTINGS.ledPalette,
    hoverHighlight:
      typeof raw.hoverHighlight === "boolean"
        ? raw.hoverHighlight
        : DEFAULT_PRINTABLE_VIEWER_SETTINGS.hoverHighlight,
    live: typeof raw.live === "boolean" ? raw.live : DEFAULT_PRINTABLE_VIEWER_SETTINGS.live,
    selectedPart: typeof raw.selectedPart === "string" ? raw.selectedPart : null,
    camera: parseCamera(raw.camera),
  };
}

export function loadPrintableViewerSettings(): PrintableViewerSettings | null {
  if (typeof window === "undefined") return null;
  try {
    const raw = window.localStorage.getItem(PRINTABLE_VIEWER_SETTINGS_KEY);
    if (!raw) return null;
    return parsePrintableViewerSettings(JSON.parse(raw) as unknown);
  } catch {
    return null;
  }
}

export function savePrintableViewerSettings(settings: PrintableViewerSettings): void {
  if (typeof window === "undefined") return;
  try {
    window.localStorage.setItem(PRINTABLE_VIEWER_SETTINGS_KEY, JSON.stringify(settings));
  } catch {
    // Ignore quota or private-mode write failures.
  }
}
