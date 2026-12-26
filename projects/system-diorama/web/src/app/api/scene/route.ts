import { NextRequest, NextResponse } from "next/server";
import { CAD_DIR, runPythonJson } from "@/lib/python";
import type { ScenePayload } from "@/lib/types";

export const dynamic = "force-dynamic";

export async function GET(request: NextRequest) {
  const mode = request.nextUrl.searchParams.get("mode") ?? "city";
  const cutaway = request.nextUrl.searchParams.get("cutaway") !== "false";

  const py =
    mode === "hardware"
      ? `
import json, sys
sys.path.insert(0, ${JSON.stringify(CAD_DIR)})
from diorama import DioramaLayout, HardwareBuilder
inst = DioramaLayout.from_file()
print(json.dumps({"units": "mm", "parts": HardwareBuilder(inst).build(cutaway=${cutaway ? "True" : "False"})}))
`
      : `
import json, sys
sys.path.insert(0, ${JSON.stringify(CAD_DIR)})
import model
print(json.dumps(model.scene()))
`;

  try {
    const data = await runPythonJson<ScenePayload>(py);
    return NextResponse.json(data, { headers: { "Cache-Control": "no-store" } });
  } catch (err) {
    return NextResponse.json(
      { error: err instanceof Error ? err.message : String(err) },
      { status: 500 },
    );
  }
}
