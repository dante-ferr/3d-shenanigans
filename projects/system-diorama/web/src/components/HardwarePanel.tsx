"use client";

import { useMemo, useState } from "react";
import { CheckCircle2, Cpu, Crosshair } from "lucide-react";
import { JumperGuide } from "./JumperGuide";
import { Scene3DCanvas } from "./Scene3DCanvas";
import type { PartMeta, ScenePart } from "@/lib/types";

interface HardwarePanelProps {
  hardwareParts: ScenePart[];
  clearances: string[];
}

const BOM = [
  { part: "ESP32-S3 DevKitC-1 (pre-soldered)", spec: "25.4 × 62.7 mm, native USB-C", role: "Main MCU (back wall)" },
  { part: "TMC2209 StepStick + carrier", spec: "Screw terminals + headers + heatsink", role: "Silent StealthChop driver" },
  { part: "12 V → 5 V Buck module", spec: "22 × 17 mm, screw terminals", role: "5 V rail for LEDs & logic" },
  { part: "Mini solderless power bus", spec: "Wago levers or 170-pt mini breadboard + 470 µF cap + 330 Ω resistor", role: "Common GND/5V/3.3V & LED protection" },
  { part: "36 mm NEMA 14 pancake stepper", spec: "20 mm body, shaft up", role: "Car loop drive" },
  { part: "20T GT2 pulley + 208 mm GT2 belt", spec: "+ 8 × MR63ZZ (6 mm OD) bearings", role: "Hidden magnetic loop" },
  { part: "Bare 2.0\" ST7789 + 0.96\" SPI IPS", spec: "Landscape front + portrait LW + FPC breakouts", role: "Dual live displays" },
  { part: "Hall sensor + pre-wired WS2812B", spec: "+ 0.75–1.0 mm fiber-optic pipes", role: "Homing + 10-stop city lighting" },
];

export function HardwarePanel({ hardwareParts, clearances }: HardwarePanelProps) {
  const [hovered, setHovered] = useState<PartMeta | null>(null);

  const uniqueParts = useMemo(() => {
    const seen = new Map<string, PartMeta>();
    for (const p of hardwareParts) {
      if (p.meta && !seen.has(p.meta.id)) seen.set(p.meta.id, p.meta);
    }
    return Array.from(seen.values());
  }, [hardwareParts]);

  return (
    <div className="space-y-5">
      {/* Large 3D hardware cutaway + live hover inspector sidebar */}
      <div className="grid grid-cols-1 gap-4 lg:grid-cols-12">
        <div className="lg:col-span-9">
          <div className="mb-2 flex flex-wrap items-center justify-between gap-2">
            <h2 className="text-xs font-semibold uppercase tracking-wider text-slate-300">
              Hollow Plinth 3D Hardware Cutaway — Hover any part to inspect
            </h2>
            <span className="text-xs text-slate-400">
              Includes 10-stop WS2812B LED chain, mini power bus, dual-header ESP32-S3 &amp; TMC2209
            </span>
          </div>
          <Scene3DCanvas
            parts={hardwareParts}
            targetZ={22}
            initialDist={195}
            highlightId={hovered?.id ?? null}
            onHoverPart={setHovered}
            className="h-[620px] w-full"
          />
        </div>

        {/* Short live 3D Hover Sidebar */}
        <aside className="flex h-[620px] flex-col rounded-xl border border-slate-800 bg-slate-900/70 p-4 lg:col-span-3">
          <h2 className="mb-2 flex items-center gap-1.5 text-xs font-semibold uppercase tracking-wider text-slate-400">
            <Crosshair className="h-3.5 w-3.5 text-amber-400" />
            3D Part Inspector
          </h2>

          <div className="mb-3 rounded-lg border border-amber-400/30 bg-slate-950/80 p-3">
            {hovered ? (
              <>
                <div className="flex items-center justify-between gap-2">
                  <span className="text-sm font-semibold text-amber-300">{hovered.name}</span>
                  <span className="rounded bg-slate-800 px-1.5 py-0.5 text-[10px] text-slate-300">
                    {hovered.category}
                  </span>
                </div>
                <p className="mt-1.5 text-xs leading-relaxed text-slate-300">{hovered.detail}</p>
              </>
            ) : (
              <p className="text-xs text-slate-400">
                Hover over any module, bearing, belt, display, or LED in the 3D view (or in the list below) to highlight it.
              </p>
            )}
          </div>

          <div className="min-h-0 flex-1 space-y-1 overflow-y-auto pr-1">
            {uniqueParts.map((m) => {
              const isAct = hovered?.id === m.id;
              return (
                <button
                  key={m.id}
                  type="button"
                  onMouseEnter={() => setHovered(m)}
                  onMouseLeave={() => setHovered(null)}
                  className={`flex w-full items-center justify-between rounded-md border px-2.5 py-1.5 text-left text-xs transition ${
                    isAct
                      ? "border-amber-400/70 bg-amber-400/15 text-amber-200"
                      : "border-transparent bg-slate-950/40 text-slate-300 hover:border-slate-700 hover:bg-slate-800/70"
                  }`}
                >
                  <span className="truncate font-medium">{m.name}</span>
                  <span className="ml-2 shrink-0 text-[10px] text-slate-500">{m.category}</span>
                </button>
              );
            })}
          </div>
        </aside>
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
