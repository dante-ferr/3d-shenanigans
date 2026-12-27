"use client";

import Link from "next/link";
import { useCallback, useEffect, useState } from "react";
import { Box, Cpu, Layers, Printer, RefreshCw, Sparkles } from "lucide-react";
import { HardwarePanel } from "./HardwarePanel";
import { PrintablePanel } from "./PrintablePanel";
import { Scene3DCanvas } from "./Scene3DCanvas";
import { SimulatorPanel } from "./SimulatorPanel";
import type { LayoutPayload, ScenePart, ScenePayload } from "@/lib/types";

export type Tab = "diorama" | "printable" | "simulator" | "hardware";
type DioramaSubView = "3d" | "plan" | "front";

export function StudioApp({ initialTab = "diorama" }: { initialTab?: Tab }) {
  const tab = initialTab;
  const [subView, setSubView] = useState<DioramaSubView>("3d");
  const [layout, setLayout] = useState<LayoutPayload | null>(null);
  const [cityParts, setCityParts] = useState<ScenePart[]>([]);
  const [hardwareParts, setHardwareParts] = useState<ScenePart[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  const [activeWs, setActiveWs] = useState(1);
  const [cpu, setCpu] = useState(34);
  const [ram, setRam] = useState(58);

  const loadAll = useCallback(async () => {
    try {
      setError(null);
      const [layoutRes, cityRes, hwRes] = await Promise.all([
        fetch("/api/layout", { cache: "no-store" }),
        fetch("/api/scene?mode=city", { cache: "no-store" }),
        fetch("/api/scene?mode=hardware&cutaway=true", { cache: "no-store" }),
      ]);
      if (!layoutRes.ok || !cityRes.ok || !hwRes.ok) {
        throw new Error("Failed to load CAD/layout data from Python backend");
      }
      const [lData, cData, hData] = (await Promise.all([
        layoutRes.json(),
        cityRes.json(),
        hwRes.json(),
      ])) as [LayoutPayload, ScenePayload, ScenePayload];
      setLayout(lData);
      setCityParts(cData.parts);
      setHardwareParts(hData.parts);
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    loadAll();
  }, [loadAll]);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.target instanceof HTMLInputElement || e.target instanceof HTMLTextAreaElement) return;
      if (e.key >= "1" && e.key <= "9") setActiveWs(Number(e.key));
      if (e.key === "0") setActiveWs(10);
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);

  return (
    <div className="w-full px-4 py-4 sm:px-6">
      <header className="mb-4 flex flex-wrap items-center justify-between gap-4 border-b border-slate-800 pb-3.5">
        <div className="flex items-center gap-3">
          <div className="flex h-10 w-10 items-center justify-center rounded-xl bg-amber-400/15 text-amber-400 ring-1 ring-amber-400/30">
            <Sparkles className="h-5 w-5" />
          </div>
          <div>
            <h1 className="text-lg font-semibold tracking-tight text-slate-100">System Diorama Studio</h1>
            <p className="text-xs text-slate-400">
              Live from <code className="text-slate-300">layout.toml</code> · Next.js + React + Tailwind · Keys 1–9, 0 switch workspace
            </p>
          </div>
        </div>

        <nav className="flex items-center gap-1.5 rounded-xl border border-slate-800 bg-slate-900/80 p-1">
          {(
            [
              ["diorama", "3D Diorama & Plans", Box],
              ["printable", "Printable 3D (Live)", Printer],
              ["simulator", "Electronics & Motion Sim", Layers],
              ["hardware", "Hardware & BOM", Cpu],
            ] as const
          ).map(([id, label, Icon]) => (
            <Link
              key={id}
              href={`/${id}`}
              className={`flex items-center gap-2 rounded-lg px-3.5 py-2 text-xs font-medium transition ${
                tab === id
                  ? "bg-amber-400 text-slate-950 shadow-sm"
                  : "text-slate-300 hover:bg-slate-800 hover:text-white"
              }`}
            >
              <Icon className="h-3.5 w-3.5" />
              {label}
            </Link>
          ))}
        </nav>

        <button
          type="button"
          onClick={loadAll}
          className="flex items-center gap-1.5 rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-xs font-medium text-slate-200 transition hover:border-amber-400/60 hover:text-amber-300"
        >
          <RefreshCw className="h-3.5 w-3.5" />
          Reload CAD
        </button>
      </header>

      {error && (
        <div className="mb-4 rounded-xl border border-red-500/40 bg-red-950/40 p-3 text-sm text-red-200">
          {error}
        </div>
      )}

      {loading || !layout ? (
        <div className="flex h-[480px] items-center justify-center rounded-xl border border-slate-800 bg-slate-900/40 text-sm text-slate-400">
          Loading live 3D model and layout…
        </div>
      ) : (
        <>
          {tab === "diorama" && (
            <div className="space-y-3">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <div className="flex items-center gap-1.5 rounded-lg border border-slate-800 bg-slate-900/70 p-1">
                  {(
                    [
                      ["3d", "3D Massing"],
                      ["plan", "2D Plan (SVG)"],
                      ["front", "Front Elevation (SVG)"],
                    ] as const
                  ).map(([id, label]) => (
                    <button
                      key={id}
                      type="button"
                      onClick={() => setSubView(id)}
                      className={`rounded-md px-3 py-1.5 text-xs font-medium transition ${
                        subView === id ? "bg-slate-700 text-white" : "text-slate-400 hover:text-slate-200"
                      }`}
                    >
                      {label}
                    </button>
                  ))}
                </div>
                <span className="font-mono text-xs text-slate-400">
                  {cityParts.length.toLocaleString()} primitives · 150 × 100 mm footprint
                </span>
              </div>

              {subView === "3d" && (
                <Scene3DCanvas parts={cityParts} className="h-[calc(100vh-176px)] min-h-[680px] w-full" />
              )}
              {subView === "plan" && (
                <div className="overflow-hidden rounded-xl border border-slate-800 bg-[#f4f0e6] p-4">
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  <img
                    src={`/api/plan?view=plan&rev=${encodeURIComponent(layout.rev)}`}
                    alt="Live 2D plan from layout.toml"
                    className="mx-auto max-h-[640px] w-auto object-contain"
                  />
                </div>
              )}
              {subView === "front" && (
                <div className="overflow-hidden rounded-xl border border-slate-800 bg-[#f4f0e6] p-4">
                  {/* eslint-disable-next-line @next/next/no-img-element */}
                  <img
                    src={`/api/plan?view=front&rev=${encodeURIComponent(layout.rev)}`}
                    alt="Live front elevation from layout.toml"
                    className="mx-auto max-h-[640px] w-auto object-contain"
                  />
                </div>
              )}
            </div>
          )}

          {tab === "printable" && <PrintablePanel />}

          {tab === "simulator" && (
            <SimulatorPanel
              layout={layout}
              activeWs={activeWs}
              onSelectWs={setActiveWs}
              cpu={cpu}
              ram={ram}
              onCpuChange={setCpu}
              onRamChange={setRam}
            />
          )}

          {tab === "hardware" && (
            <HardwarePanel hardwareParts={hardwareParts} clearances={layout.clearances} />
          )}
        </>
      )}
    </div>
  );
}
