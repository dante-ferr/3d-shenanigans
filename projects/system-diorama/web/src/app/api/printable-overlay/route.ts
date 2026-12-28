import { NextResponse } from "next/server";
import { CAD_DIR, PROJECT_ROOT, runPythonJson } from "@/lib/python";

export const dynamic = "force-dynamic";

export async function GET() {
  const py = `
import json, sys
sys.path.insert(0, ${JSON.stringify(PROJECT_ROOT)})
sys.path.insert(0, ${JSON.stringify(CAD_DIR)})
from cad.printable.overlay import printable_electronics_overlay
print(json.dumps(printable_electronics_overlay()))
`;
  try {
    const data = await runPythonJson(py);
    return NextResponse.json(data, { headers: { "Cache-Control": "no-store" } });
  } catch (err) {
    return NextResponse.json(
      { error: err instanceof Error ? err.message : String(err) },
      { status: 500 },
    );
  }
}
