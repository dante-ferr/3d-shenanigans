import { execFile } from "node:child_process";
import fs from "node:fs";
import path from "node:path";
import { promisify } from "node:util";
import { NextRequest, NextResponse } from "next/server";
import { DRAWINGS_DIR, PIPELINE_DIR, PROJECT_ROOT } from "@/lib/python";

const execFileAsync = promisify(execFile);
export const dynamic = "force-dynamic";

export async function GET(request: NextRequest) {
  const view = request.nextUrl.searchParams.get("view") === "front" ? "front.svg" : "plan.svg";
  try {
    await execFileAsync(
      "python3",
      ["-c", `import sys; sys.path.insert(0, ${JSON.stringify(PIPELINE_DIR)}); import make_plan; make_plan.ensure_drawings()`],
      { cwd: PROJECT_ROOT },
    );
    const svg = fs.readFileSync(path.join(DRAWINGS_DIR, view), "utf8");
    return new NextResponse(svg, {
      status: 200,
      headers: { "Content-Type": "image/svg+xml; charset=utf-8", "Cache-Control": "no-store" },
    });
  } catch (err) {
    return NextResponse.json(
      { error: err instanceof Error ? err.message : String(err) },
      { status: 500 },
    );
  }
}
