import crypto from "node:crypto";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { NextResponse } from "next/server";
import {
  buildWallustLedPalette,
  BUILTIN_LED_PALETTES,
  DEFAULT_LED_PALETTE,
  type LedPaletteDefinition,
  type LedPalettesApiResponse,
} from "@/lib/ledPalettes";

export const dynamic = "force-dynamic";

interface WallustReadResult {
  available: boolean;
  rev: string;
  source: string | null;
  colors: string[];
}

function expandHome(p: string): string {
  if (p.startsWith("~/")) return path.join(os.homedir(), p.slice(2));
  return p;
}

function toDisplayPath(fullPath: string): string {
  const home = os.homedir();
  if (fullPath.startsWith(home + path.sep)) {
    return `~/${fullPath.slice(home.length + 1)}`;
  }
  return fullPath;
}

function parseJsonPalette(raw: string): string[] | null {
  try {
    const parsed = JSON.parse(raw) as { colors?: unknown };
    if (!Array.isArray(parsed.colors) || parsed.colors.length < 8) return null;
    const hexes = parsed.colors
      .filter((v): v is string => typeof v === "string")
      .map((s) => s.trim())
      .filter((s) => /^#?[0-9a-fA-F]{6}$/.test(s))
      .map((s) => `#${s.replace(/^#/, "").toUpperCase()}`);
    return hexes.length >= 8 ? hexes : null;
  } catch {
    return null;
  }
}

function parseShellPalette(raw: string): string[] | null {
  const map = new Map<number, string>();
  const re = /^wc_(\d{1,2})=['"]?#?([0-9a-fA-F]{6})['"]?/gm;
  let m: RegExpExecArray | null;
  while ((m = re.exec(raw)) !== null) {
    const idx = Number(m[1]);
    if (idx >= 0 && idx <= 15) {
      map.set(idx, `#${m[2].toUpperCase()}`);
    }
  }
  if (map.size < 8) return null;
  const out: string[] = [];
  for (let i = 0; i < 16; i++) {
    out.push(map.get(i) ?? map.get(i % 8) ?? "#888888");
  }
  return out;
}

function readLiveWallustPalette(): WallustReadResult {
  const candidates: Array<{ filePath: string; format: "json" | "shell" }> = [];
  if (process.env.WALLUST_PALETTE_PATH) {
    const custom = expandHome(process.env.WALLUST_PALETTE_PATH);
    candidates.push({
      filePath: custom,
      format: custom.endsWith(".sh") ? "shell" : "json",
    });
  }
  candidates.push(
    { filePath: expandHome("~/.config/prismwing/palette.json"), format: "json" },
    { filePath: expandHome("~/.config/hypr/wallust/colors-shell.sh"), format: "shell" },
  );

  for (const candidate of candidates) {
    try {
      if (!fs.existsSync(candidate.filePath)) continue;
      const stat = fs.statSync(candidate.filePath);
      const raw = fs.readFileSync(candidate.filePath, "utf-8");
      const colors =
        candidate.format === "json" ? parseJsonPalette(raw) : parseShellPalette(raw);
      if (!colors) continue;
      const digest = crypto
        .createHash("sha1")
        .update(colors.join(","))
        .digest("hex")
        .slice(0, 10);
      return {
        available: true,
        rev: `${Math.round(stat.mtimeMs)}-${digest}`,
        source: toDisplayPath(candidate.filePath),
        colors,
      };
    } catch {
      // Try next candidate
    }
  }

  return {
    available: false,
    rev: "unavailable",
    source: null,
    colors: [],
  };
}

export async function GET() {
  const live = readLiveWallustPalette();

  const wallustPalette: LedPaletteDefinition = live.available
    ? buildWallustLedPalette(live.colors, live.source)
    : {
        id: "wallust",
        label: "Wallust (Live)",
        description: "Live wallust palette unavailable on this host; falling back to Warm Architectural.",
        live: true,
        available: false,
        source: null,
        swatches: DEFAULT_LED_PALETTE.swatches,
        roles: DEFAULT_LED_PALETTE.roles,
      };

  const payload: LedPalettesApiResponse = {
    defaultPalette: DEFAULT_LED_PALETTE.id,
    palettes: [...BUILTIN_LED_PALETTES, wallustPalette],
    wallust: {
      available: live.available,
      rev: live.rev,
      source: live.source,
      rawColors: live.available ? live.colors : undefined,
    },
  };

  return NextResponse.json(payload, {
    headers: { "Cache-Control": "no-store" },
  });
}
