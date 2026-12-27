"use client";

import { useMemo, useState } from "react";
import { CheckCircle2, Cpu, Crosshair } from "lucide-react";
import { CircuitViewer } from "./CircuitViewer";
import { JumperGuide } from "./JumperGuide";
import { LedChainGraph } from "./LedChainGraph";
import { Scene3DCanvas } from "./Scene3DCanvas";
import { HARDWARE_COMPONENTS, type HardwareGroup } from "@/lib/hardware";
import type { PartMeta, ScenePart } from "@/lib/types";

interface HardwarePanelProps {
  hardwareParts: ScenePart[];
  clearances: string[];
}

export function HardwarePanel({ hardwareParts, clearances }: HardwarePanelProps) {
  const [hovered, setHovered] = useState<PartMeta | null>(null);
  const [filter, setFilter] = useState<"All" | HardwareGroup>("All");
  const [selectedNetId, setSelectedNetId] = useState<string | null>(null);

  const uniqueParts = useMemo(() => {
    const seen = new Map<string, PartMeta>();
    for (const p of hardwareParts) {
      if (p.meta && !seen.has(p.meta.id)) seen.set(p.meta.id, p.meta);
    }
    return Array.from(seen.values());
  }, [hardwareParts]);

  const bomComponents = useMemo(
    () => HARDWARE_COMPONENTS.filter((c) => Boolean(c.bom)),
    [],
  );

  const handleHoverComponentId = (id: string | null) => {
    if (!id) {
      setHovered(null);
      return;
    }
    const found = uniqueParts.find((m) => m.id === id) ?? null;
    if (found) {
      setHovered(found);
      return;
    }
    const spec = HARDWARE_COMPONENTS.find((c) => c.id === id);
    setHovered(
      spec
        ? { id: spec.id, name: spec.name, category: spec.category, detail: spec.summary }
        : null,
    );
  };

  return (
    <div className="space-y-5">
      {/* Large 3D hardware cutaway + live hover inspector sidebar */}
      <div className="grid grid-cols-1 gap-4 lg:h-[calc(100vh-132px)] lg:min-h-[720px] lg:grid-cols-[minmax(0,1fr)_280px] xl:grid-cols-[minmax(0,1fr)_300px]">
        <div className="flex min-h-0 flex-col">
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
            className="h-[680px] w-full lg:h-auto lg:min-h-0 lg:flex-1"
          />
        </div>

        {/* Short live 3D Hover Sidebar */}
        <aside className="flex h-[520px] min-h-0 flex-col rounded-xl border border-slate-800 bg-slate-900/70 p-4 lg:h-auto">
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
                Hover over any module, bearing, belt, display, or LED in the 3D view, schematic, or BOM to highlight it.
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

      {/* Interactive Circuit Schematic Viewer (single source of truth) */}
      <CircuitViewer
        filter={filter}
        onFilterChange={setFilter}
        selectedNetId={selectedNetId}
        onSelectNet={setSelectedNetId}
        activeComponentId={hovered?.id ?? null}
        onHoverComponent={handleHoverComponentId}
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
              const isAct = hovered?.id === comp.id;
              return (
                <div
                  key={comp.id}
                  onMouseEnter={() => handleHoverComponentId(comp.id)}
                  onMouseLeave={() => setHovered(null)}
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
