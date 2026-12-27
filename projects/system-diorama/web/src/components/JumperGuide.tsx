"use client";

import { useState } from "react";
import { Cable, Check } from "lucide-react";
import {
  HARDWARE_CONNECTIONS,
  formatConnectionEndpoints,
  type HardwareGroup,
} from "@/lib/hardware";

interface JumperGuideProps {
  filter: "All" | HardwareGroup;
  selectedNetId: string | null;
  onSelectNet: (id: string | null) => void;
}

export function JumperGuide({ filter, selectedNetId, onSelectNet }: JumperGuideProps) {
  const [checked, setChecked] = useState<Record<string, boolean>>({});

  const visible =
    filter === "All"
      ? HARDWARE_CONNECTIONS
      : HARDWARE_CONNECTIONS.filter((w) => w.group === filter);
  const doneCount = visible.filter((w) => checked[w.id]).length;

  return (
    <div className="space-y-3 rounded-xl border border-slate-800 bg-slate-900/60 p-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-300">
          <Cable className="h-4 w-4 text-amber-400" />
          Pin-by-Pin Jumper Checklist ({doneCount}/{visible.length} wired)
        </h2>
        <span className="text-xs text-slate-400">
          Hover a row to highlight it in the schematic above · Click to mark wired
        </span>
      </div>

      <div className="grid grid-cols-1 gap-2 md:grid-cols-2">
        {visible.map((w) => {
          const isDone = Boolean(checked[w.id]);
          const isSel = selectedNetId === w.id;
          const ep = formatConnectionEndpoints(w);
          return (
            <div
              key={w.id}
              onMouseEnter={() => onSelectNet(w.id)}
              onMouseLeave={() => onSelectNet(null)}
              onClick={() => setChecked((prev) => ({ ...prev, [w.id]: !prev[w.id] }))}
              className={`flex cursor-pointer items-start gap-2.5 rounded-lg border p-2.5 text-xs transition ${
                isSel
                  ? "border-amber-400/70 bg-slate-800/90"
                  : isDone
                    ? "border-emerald-500/30 bg-emerald-950/20 opacity-75"
                    : "border-slate-800 bg-slate-950/60 hover:border-slate-700"
              }`}
            >
              <span
                className={`mt-0.5 flex h-4 w-4 shrink-0 items-center justify-center rounded border ${
                  isDone ? "border-emerald-400 bg-emerald-400 text-slate-950" : "border-slate-600"
                }`}
              >
                {isDone && <Check className="h-3 w-3" />}
              </span>
              <div className="min-w-0 flex-1">
                <div className="flex items-center gap-1.5">
                  <span className="h-2.5 w-2.5 shrink-0 rounded-full" style={{ backgroundColor: w.hex }} />
                  <span className="truncate font-medium text-slate-100">
                    {ep.from} → {ep.to}
                  </span>
                  <span className="ml-auto shrink-0 rounded bg-slate-800 px-1.5 py-0.5 font-mono text-[10px] text-slate-300">
                    {w.railLabel}
                  </span>
                </div>
                <p className="mt-1 text-[11px] text-slate-400">{w.note}</p>
              </div>
            </div>
          );
        })}
      </div>
    </div>
  );
}
