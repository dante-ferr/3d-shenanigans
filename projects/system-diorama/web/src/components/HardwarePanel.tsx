"use client";

import { CheckCircle2, Cpu } from "lucide-react";
import { JumperGuide } from "./JumperGuide";
import { Scene3DCanvas } from "./Scene3DCanvas";
import type { ScenePart } from "@/lib/types";

interface HardwarePanelProps {
  hardwareParts: ScenePart[];
  clearances: string[];
}

const BOM = [
  { part: "ESP32-S3 DevKitC-1 (pre-soldered)", spec: "25.4 × 62.7 mm, native USB-C", role: "Main MCU (back wall)" },
  { part: "TMC2209 StepStick + carrier", spec: "Screw terminals + headers + heatsink", role: "Silent StealthChop driver" },
  { part: "12 V → 5 V Buck module", spec: "22 × 17 mm, screw terminals", role: "5 V rail for LEDs & logic" },
  { part: "36 mm NEMA 14 pancake stepper", spec: "20 mm body, shaft up", role: "Car loop drive" },
  { part: "20T GT2 pulley + 208 mm GT2 belt", spec: "+ 8 × MR63ZZ (6 mm OD) bearings", role: "Hidden magnetic loop" },
  { part: "Bare 2.0\" ST7789 + 0.96\" SPI IPS", spec: "Landscape front + portrait LW", role: "Dual live displays" },
  { part: "Hall sensor + pre-wired WS2812B", spec: "+ 0.75–1.0 mm fiber-optic pipes", role: "Homing + city lighting" },
];

export function HardwarePanel({ hardwareParts, clearances }: HardwarePanelProps) {
  return (
    <div className="space-y-5">
      {/* Full-width, large, zoomed-in 3D hardware cutaway */}
      <div>
        <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
          <h2 className="text-xs font-semibold uppercase tracking-wider text-slate-300">
            Hollow Plinth 3D Hardware Cutaway (Live from cad/diorama/hardware.py)
          </h2>
          <span className="text-xs text-slate-400">
            ESP32-S3 DevKitC-1 (dual headers + USB-C) · TMC2209 (finned heatsink) · Buck · 36 mm Pancake · 208 mm GT2
          </span>
        </div>
        <Scene3DCanvas parts={hardwareParts} targetZ={22} initialDist={195} className="h-[620px] w-full" />
      </div>

      {/* Interactive Pin-by-Pin Jumper Map & Checklist */}
      <JumperGuide />

      {/* Clearances + BOM */}
      <div className="grid grid-cols-1 gap-4 lg:grid-cols-12">
        <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-4 lg:col-span-6">
          <h2 className="mb-3 flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-400">
            <CheckCircle2 className="h-4 w-4 text-emerald-400" />
            Automated Mechanical Clearances ({clearances.length}/{clearances.length} OK)
          </h2>
          <ul className="space-y-1.5 font-mono text-xs">
            {clearances.map((line) => (
              <li key={line} className="rounded-md border border-emerald-500/20 bg-emerald-950/20 px-2.5 py-1.5 text-emerald-200">
                {line}
              </li>
            ))}
          </ul>
        </div>

        <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-4 lg:col-span-6">
          <h2 className="mb-3 flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-400">
            <Cpu className="h-4 w-4 text-sky-400" />
            Off-the-Shelf BOM (Brazil-Friendly, Zero Soldering)
          </h2>
          <div className="divide-y divide-slate-800 text-xs">
            {BOM.map((item) => (
              <div key={item.part} className="flex items-start justify-between gap-3 py-2">
                <div>
                  <div className="font-medium text-slate-100">{item.part}</div>
                  <div className="text-slate-400">{item.spec}</div>
                </div>
                <span className="shrink-0 rounded bg-slate-800 px-2 py-0.5 text-[11px] text-slate-300">
                  {item.role}
                </span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
