import fs from "node:fs";
import path from "node:path";
import { NextRequest, NextResponse } from "next/server";
import { CAD_DIR } from "@/lib/python";

export const dynamic = "force-dynamic";

const PRINT_DIR = path.resolve(CAD_DIR, "..", "print");

export async function GET(request: NextRequest) {
  const file = request.nextUrl.searchParams.get("file");

  if (!fs.existsSync(PRINT_DIR)) {
    return file
      ? NextResponse.json({ error: "print/ directory not found" }, { status: 404 })
      : NextResponse.json({ files: [], rev: "empty" }, { headers: { "Cache-Control": "no-store" } });
  }

  if (file) {
    const safeName = path.basename(file);
    if (safeName === "preview_colors.json" || safeName === "print_plan.json") {
      const jsonPath = path.join(PRINT_DIR, safeName);
      if (!fs.existsSync(jsonPath)) {
        return NextResponse.json(
          safeName === "preview_colors.json" ? { rules: [] } : { error: "print_plan.json not found" },
          { status: safeName === "preview_colors.json" ? 200 : 404, headers: { "Cache-Control": "no-store" } },
        );
      }
      const raw = fs.readFileSync(jsonPath, "utf-8");
      return new NextResponse(raw, {
        headers: { "Content-Type": "application/json", "Cache-Control": "no-store" },
      });
    }
    if (!safeName.toLowerCase().endsWith(".stl") || safeName !== file) {
      return NextResponse.json({ error: "Invalid STL filename" }, { status: 400 });
    }
    const fullPath = path.join(PRINT_DIR, safeName);
    if (!fs.existsSync(fullPath)) {
      return NextResponse.json({ error: "STL file not found" }, { status: 404 });
    }
    const buf = fs.readFileSync(fullPath);
    return new NextResponse(buf, {
      headers: {
        "Content-Type": "application/octet-stream",
        "Cache-Control": "no-store",
      },
    });
  }

  const entries = fs
    .readdirSync(PRINT_DIR)
    .filter((f) => f.toLowerCase().endsWith(".stl"))
    .sort()
    .map((name) => {
      const st = fs.statSync(path.join(PRINT_DIR, name));
      return { name, size: st.size, mtimeMs: Math.round(st.mtimeMs) };
    });

  const colorPath = path.join(PRINT_DIR, "preview_colors.json");
  const colorMtime = fs.existsSync(colorPath) ? Math.round(fs.statSync(colorPath).mtimeMs) : 0;
  const planPath = path.join(PRINT_DIR, "print_plan.json");
  const planMtime = fs.existsSync(planPath) ? Math.round(fs.statSync(planPath).mtimeMs) : 0;
  const rev = `${entries.map((e) => `${e.name}:${e.size}:${e.mtimeMs}`).join("|")}|c:${colorMtime}|p:${planMtime}`;
  return NextResponse.json(
    { files: entries, rev, hasColors: colorMtime > 0, hasPrintPlan: planMtime > 0 },
    { headers: { "Cache-Control": "no-store" } },
  );
}
