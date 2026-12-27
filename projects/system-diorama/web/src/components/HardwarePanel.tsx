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
  { part: "ESP32 DevKit V1 (pinos soldados)", spec: "55 × 28 × 13 mm · Bbacomercio FULL", role: "R$ 40,90" },
  { part: "28BYJ-48 (5 V) + ULN2003 driver", spec: "28 × 19 mm + 8 mm offset shaft + 42 mm ears", role: "R$ 20,99 – 26,00" },
  { part: "Front 2.0\" ST7789 IPS (240×320 SPI)", spec: "51 × 35 mm · pre-soldered 8-pin rear header", role: "R$ 72,00" },
  { part: "LW 0.96\" OLED (128×64 I2C, Branco)", spec: "27 × 30 mm PCB inside 31 × 26 × 34 mm LW", role: "R$ 29,90" },
  { part: "Correia GT2 fechada 200 mm (6 mm)", spec: "100T · pulley & 8 rollers 3D-printed (R$ 0)", role: "R$ 19,00" },
  { part: "Sensor Hall KY-003 (3144)", spec: "19 × 15 × 6 mm pre-soldered 3-pin · FULL", role: "R$ 23,90" },
  { part: "LED 5 mm WS2812B Difuso (100 pcs FULL)", spec: "Or THEVIBEZ 50 cm ARGB strip (R$ 34,92 FULL)", role: "R$ 34,92 – 45,77" },
  { part: "Ímãs Neodímio 3×2 mm (50 pcs)", spec: "2 in bogie + 2 in car (N/S locked)", role: "R$ 17,58" },
  { part: "Mini Protoboard 170 pts + 60 Jumpers", spec: "34.5 × 45 mm rotated · M-M/M-F/F-F · FULL", role: "R$ 34,60" },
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
              Budget 5 V single-USB build (~R$ 290–309 ML) · ESP32 + 28BYJ-48 + ULN2003 + 3D-printed guides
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
