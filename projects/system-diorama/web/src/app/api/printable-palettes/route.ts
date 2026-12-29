import { execFile } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { promisify } from "node:util";
import { NextRequest, NextResponse } from "next/server";
import { CAD_DIR, PROJECT_ROOT, runPythonJson } from "@/lib/python";

export const dynamic = "force-dynamic";

const execFileAsync = promisify(execFile);
const PRINT_DIR = path.resolve(CAD_DIR, "..", "print");

interface PaletteListResponse {
  palettes: string[];
  defaultPalette: string;
}

export async function GET() {
  try {
    const info = await runPythonJson<PaletteListResponse>(
      "import json; from cad.printable.palette import PALETTES, ACTIVE_PALETTE; " +
        "print(json.dumps({'palettes': list(PALETTES.keys()), 'defaultPalette': ACTIVE_PALETTE}))",
    );

    let activePalette = info.defaultPalette;
    const colorPath = path.join(PRINT_DIR, "preview_colors.json");
    if (fs.existsSync(colorPath)) {
      try {
        const parsed = JSON.parse(fs.readFileSync(colorPath, "utf-8")) as { palette?: string };
        if (parsed.palette && info.palettes.includes(parsed.palette)) {
          activePalette = parsed.palette;
        }
      } catch {
        // ignore malformed json
      }
    }

    return NextResponse.json(
      { palettes: info.palettes, activePalette },
      { headers: { "Cache-Control": "no-store" } },
    );
  } catch (err) {
    return NextResponse.json(
      { error: err instanceof Error ? err.message : "Failed to load palettes" },
      { status: 500 },
    );
  }
}

export async function POST(request: NextRequest) {
  try {
    const body = (await request.json()) as { palette?: unknown };
    const palette = typeof body.palette === "string" ? body.palette.trim() : "";
    if (!palette || !/^[a-z0-9-]+$/i.test(palette)) {
      return NextResponse.json({ error: "Invalid palette name" }, { status: 400 });
    }

    const { stdout } = await execFileAsync(
      "python3",
      [
        "-c",
        "import json; from cad.printable.palette import _SELECTED_NAME, generate_preview_colors_json; " +
          "generate_preview_colors_json(); print(json.dumps({'palette': _SELECTED_NAME}))",
      ],
      {
        cwd: PROJECT_ROOT,
        env: { ...process.env, DIORAMA_PALETTE: palette },
        maxBuffer: 4 * 1024 * 1024,
      },
    );

    const result = JSON.parse(stdout) as { palette: string };
    return NextResponse.json(
      { ok: true, activePalette: result.palette },
      { headers: { "Cache-Control": "no-store" } },
    );
  } catch (err) {
    return NextResponse.json(
      { error: err instanceof Error ? err.message : "Failed to switch palette" },
      { status: 500 },
    );
  }
}
