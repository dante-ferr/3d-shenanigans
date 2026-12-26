import { NextResponse } from "next/server";
import { CAD_DIR, computeLayoutRev, runPythonJson } from "@/lib/python";
import type { LayoutPayload } from "@/lib/types";

export const dynamic = "force-dynamic";

export async function GET() {
  const py = `
import json, sys
sys.path.insert(0, ${JSON.stringify(CAD_DIR)})
from diorama import DioramaLayout, HardwareBuilder
inst = DioramaLayout.from_file()
cl_l, cl_f, cl_r, cl_b, cl_rad = inst.cycle_centerline
clearances = HardwareBuilder(inst).check_clearances()
print(json.dumps({
    "plinth": inst.plinth,
    "road": inst.road,
    "centerline": {"left": cl_l, "front": cl_f, "right": cl_r, "back": cl_b, "radius": cl_rad},
    "stops": inst.data["stop"],
    "loads": inst.data["load"],
    "fillers": inst.data["filler"],
    "monument": inst.monument,
    "car": inst.car,
    "clearances": clearances,
}))
`;

  try {
    const payload = await runPythonJson<Omit<LayoutPayload, "rev">>(py);
    return NextResponse.json(
      { ...payload, rev: computeLayoutRev() },
      { headers: { "Cache-Control": "no-store" } },
    );
  } catch (err) {
    return NextResponse.json(
      { error: err instanceof Error ? err.message : String(err) },
      { status: 500 },
    );
  }
}
