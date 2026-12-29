"use client";

import { useMemo, useState } from "react";
import { CheckCircle2, Cpu } from "lucide-react";
import { CircuitViewer } from "./CircuitViewer";
import { JumperGuide } from "./JumperGuide";
import { LedChainGraph } from "./LedChainGraph";
import { HARDWARE_COMPONENTS, type HardwareGroup } from "@/lib/hardware";
import type { ScenePart } from "@/lib/types";

interface HardwarePanelProps {
  hardwareParts?: ScenePart[];
  clearances: string[];
}

export function HardwarePanel({ clearances }: HardwarePanelProps) {
  const [hoveredId, setHoveredId] = useState<string | null>(null);
  const [filter, setFilter] = useState<"All" | HardwareGroup>("All");
  const [selectedNetId, setSelectedNetId] = useState<string | null>(null);

  const bomComponents = useMemo(
    () => HARDWARE_COMPONENTS.filter((c) => Boolean(c.bom)),
    [],
  );

  return (
    <div className="space-y-5">
      {/* Interactive Circuit Schematic Viewer (single source of truth) */}
      <CircuitViewer
        filter={filter}
        onFilterChange={setFilter}
        selectedNetId={selectedNetId}
        onSelectNet={setSelectedNetId}
        activeComponentId={hoveredId}
        onHoverComponent={setHoveredId}
      />

      {/* Live WS2812B LED Daisy-Chain Map, Wire Rails & Group Supports */}
      <LedChainGraph />

      {/* Interactive Pin-by-Pin Jumper Checklist (synced with schematic above) */}
      <JumperGuide
        filter={filter}
        selectedNetId={selectedNetId}
        onSelectNet={setSelectedNetId}
      />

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
            {bomComponents.map((comp) => {
              const isAct = hoveredId === comp.id;
              return (
                <div
                  key={comp.id}
                  onMouseEnter={() => setHoveredId(comp.id)}
                  onMouseLeave={() => setHoveredId(null)}
                  className={`flex cursor-pointer items-start justify-between gap-3 rounded-md px-2 py-2 transition ${
                    isAct ? "bg-amber-400/10" : "hover:bg-slate-800/40"
                  }`}
                >
                  <div>
                    <div className={`font-medium ${isAct ? "text-amber-300" : "text-slate-100"}`}>
                      {comp.bom!.part}
                    </div>
                    <div className="text-slate-400">{comp.bom!.spec}</div>
                  </div>
                  <span className="shrink-0 rounded bg-slate-800 px-2 py-0.5 text-[11px] text-slate-300">
                    {comp.bom!.priceLabel}
                  </span>
                </div>
              );
            })}
          </div>
        </div>
      </div>
    </div>
  );
}
