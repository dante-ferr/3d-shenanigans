"use client";

import { useEffect, useState } from "react";
import { FlipHorizontal2, Sparkles } from "lucide-react";

interface RectMm {
  x: number;
  y: number;
  w: number;
  d: number;
}

interface LedNode {
  idx: number;
  bid: string;
  fwName: string;
  code: string;
  x: number;
  y: number;
  mount: "deck" | "tray" | "pedestal" | "cradle";
  zone: "main" | "terrace" | "courtyard" | "apron";
}

interface RailSpec extends RectMm {
  id: string;
  label: string;
  axis: "x" | "y";
}

interface SupportSpec {
  idx: number;
  id: string;
  label: string;
  kind: "tray" | "pedestal" | "cradle";
  cx: number;
  cy: number;
  w: number;
  d: number;
}

interface BuildingFootprint extends RectMm {
  bid: string;
  code: string;
  rot_deg?: number;
}

interface WireEdge {
  from: number;
  to: number;
  kind: "rail" | "courtyard" | "underpass" | "apron";
  points: [number, number][];
}

interface LedTopology {
  plinth: RectMm;
  apron: RectMm;
  road: { left: number; right: number; front: number; back: number; width: number };
  esp32: RectMm & { dinX: number; dinY: number };
  leds: LedNode[];
  edges: WireEdge[];
  rails: RailSpec[];
  supports: SupportSpec[];
  ledges: RectMm[];
  buildings: BuildingFootprint[];
}

const SCALE = 5.4;
const PAD = 32;

export function LedChainGraph() {
  const [data, setData] = useState<LedTopology | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [mirrored, setMirrored] = useState(false);
  const [activeIdx, setActiveIdx] = useState<number | null>(null);

  useEffect(() => {
    let alive = true;
    fetch("/api/led-chain", { cache: "no-store" })
      .then((r) => (r.ok ? r.json() : Promise.reject(new Error(`HTTP ${r.status}`))))
      .then((payload: LedTopology) => {
        if (alive) setData(payload);
      })
      .catch((err) => {
        if (alive) setError(err instanceof Error ? err.message : String(err));
      });
    return () => {
      alive = false;
    };
  }, []);

  if (error) {
    return (
      <div className="rounded-xl border border-rose-500/40 bg-rose-950/20 p-4 text-xs text-rose-200">
        Failed to load live LED chain topology: {error}
      </div>
    );
  }
  if (!data) {
    return (
      <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-4 text-xs text-slate-400">
        Loading live WS2812B daisy-chain map from CAD...
      </div>
    );
  }

  const minX = Math.min(data.plinth.x, data.apron.x);
  const maxX = Math.max(data.plinth.x + data.plinth.w, data.apron.x + data.apron.w);
  const minY = Math.min(data.plinth.y, data.apron.y);
  const maxY = Math.max(data.plinth.y + data.plinth.d, data.apron.y + data.apron.d);
  const svgW = (maxX - minX) * SCALE + PAD * 2;
  const svgH = (maxY - minY) * SCALE + PAD * 2;

  const sx = (xMm: number) =>
    mirrored ? PAD + (maxX - xMm) * SCALE : PAD + (xMm - minX) * SCALE;
  const sy = (yMm: number) => PAD + (maxY - yMm) * SCALE;
  const rectProps = (r: RectMm) => {
    const x1 = sx(r.x);
    const x2 = sx(r.x + r.w);
    const y1 = sy(r.y + r.d);
    const y2 = sy(r.y);
    return {
      x: Math.min(x1, x2),
      y: Math.min(y1, y2),
      width: Math.abs(x2 - x1),
      height: Math.abs(y2 - y1),
    };
  };

  const activeLed = activeIdx !== null ? data.leds.find((l) => l.idx === activeIdx) ?? null : null;
  const prevLed = activeLed && activeLed.idx > 0 ? data.leds.find((l) => l.idx === activeLed.idx - 1) ?? null : null;
  const nextLed = activeLed ? data.leds.find((l) => l.idx === activeLed.idx + 1) ?? null : null;

  return (
    <section className="rounded-xl border border-slate-800 bg-slate-900/60 p-4">
      <div className="mb-3 flex flex-wrap items-center justify-between gap-2">
        <div>
          <h2 className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-300">
            <Sparkles className="h-3.5 w-3.5 text-cyan-400" />
            Live WS2812B LED Daisy-Chain Map, Wire Rails &amp; Group Supports (0 → 23)
          </h2>
          <p className="mt-0.5 text-[11px] text-slate-400">
            Auto-generated from live CAD coordinates (`layout.toml` + `city.py` + `mechanical.py`). Hover or click any LED node to inspect its DIN → DOUT connections.
          </p>
        </div>

        <button
          type="button"
          onClick={() => setMirrored((m) => !m)}
          className={`inline-flex items-center gap-1.5 rounded-md border px-2.5 py-1 text-xs font-medium transition ${
            mirrored
              ? "border-amber-400/60 bg-amber-400/15 text-amber-200"
              : "border-slate-700 bg-slate-800/80 text-slate-300 hover:border-slate-600"
          }`}
        >
          <FlipHorizontal2 className="h-3.5 w-3.5" />
          {mirrored ? "Soldering View (Flipped Lid)" : "Top View (Assembled)"}
        </button>
      </div>

      <div className="grid grid-cols-1 gap-4 xl:grid-cols-[minmax(0,1fr)_270px]">
        <div className="overflow-x-auto rounded-lg border border-slate-800 bg-slate-950/90 p-2">
          <svg
            viewBox={`0 0 ${svgW} ${svgH}`}
            className="mx-auto block h-auto w-full max-w-[920px] select-none"
          >
            <defs>
              <marker id="led-arrow" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
                <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#38bdf8" />
              </marker>
              <marker id="led-arrow-under" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
                <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#a78bfa" />
              </marker>
              <marker id="led-arrow-hi" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
                <path d="M 0 1.5 L 9 5 L 0 8.5 z" fill="#fbbf24" />
              </marker>
            </defs>

            {/* Plinth & Apron outlines */}
            <rect {...rectProps(data.apron)} fill="#111827" stroke="#334155" strokeWidth="1.4" rx="3" />
            <rect {...rectProps(data.plinth)} fill="#0f172a" stroke="#475569" strokeWidth="1.8" rx="3" />

            {/* Moving Bogie / GT2 Belt No-Go Road Corridor */}
            <rect
              {...rectProps({
                x: data.road.left,
                y: data.road.front,
                w: data.road.right - data.road.left,
                d: data.road.back - data.road.front,
              })}
              fill="none"
              stroke="#f59e0b"
              strokeOpacity="0.32"
              strokeWidth={data.road.width * SCALE}
              strokeDasharray="6 4"
            />

            {/* Building Footprints with Unified Assembly Codes */}
            {data.buildings.map((b) => {
              const rp = rectProps(b);
              const rcx = rp.x + rp.width / 2;
              const rcy = rp.y + rp.height / 2;
              const rot = b.rot_deg ? (mirrored ? b.rot_deg : -b.rot_deg) : 0;
              return (
                <g key={b.bid} transform={rot ? `rotate(${rot} ${rcx.toFixed(1)} ${rcy.toFixed(1)})` : undefined}>
                  <rect
                    {...rp}
                    fill="#1e293b"
                    fillOpacity="0.55"
                    stroke="#334155"
                    strokeWidth="0.9"
                  />
                  {b.code && (
                    <text
                      x={rcx}
                      y={rcy + 3}
                      textAnchor="middle"
                      fontSize="8.5"
                      fill="#64748b"
                      fontFamily="monospace"
                    >
                      {b.code}
                    </text>
                  )}
                </g>
              );
            })}

            {/* 6 Plinth Inner Wall Ledges */}
            {data.ledges.map((l, i) => (
              <rect
                key={`ledge-${i}`}
                {...rectProps(l)}
                fill="#475569"
                fillOpacity="0.55"
                stroke="#94a3b8"
                strokeWidth="0.8"
              />
            ))}

            {/* Open-Top Perimeter Wire-Routing Rails */}
            {data.rails.map((r) => (
              <rect
                key={r.id}
                {...rectProps(r)}
                fill="#14b8a6"
                fillOpacity="0.28"
                stroke="#2dd4bf"
                strokeWidth="1.2"
                rx="1.5"
              />
            ))}

            {/* 5 Group-LED Standoff Supports (Tray Shelves, Courtyard Pedestal, Apron Cradles) */}
            {data.supports.map((s) => {
              const rp = rectProps({ x: s.cx - s.w / 2, y: s.cy - s.d / 2, w: s.w, d: s.d });
              const isAct = activeIdx === s.idx;
              return (
                <g key={s.id}>
                  <rect
                    {...rp}
                    fill={isAct ? "#f59e0b" : "#0d9488"}
                    fillOpacity={isAct ? "0.45" : "0.38"}
                    stroke={isAct ? "#fbbf24" : "#5eead4"}
                    strokeWidth={isAct ? "1.8" : "1.2"}
                    rx="2"
                  />
                </g>
              );
            })}

            {/* ESP32 GPIO 4 Data Feed Origin */}
            <rect
              {...rectProps(data.esp32)}
              fill="#1d4ed8"
              fillOpacity="0.18"
              stroke="#60a5fa"
              strokeWidth="1"
              strokeDasharray="3 3"
              rx="2"
            />
            <circle cx={sx(data.esp32.dinX)} cy={sy(data.esp32.dinY)} r="4.5" fill="#3b82f6" stroke="#eff6ff" strokeWidth="1.2" />
            <text
              x={sx(data.esp32.dinX)}
              y={sy(data.esp32.dinY) - 8}
              textAnchor="middle"
              fontSize="8.5"
              fontWeight="600"
              fill="#93c5fd"
            >
              ESP32 GPIO 4
            </text>

            {/* Routed Physical Wire Paths: GPIO 4 -> 0 -> 1 -> ... -> 23 along open-top rails & floor underpasses */}
            {data.edges.map((edge) => {
              const isHighlighted = activeIdx !== null && (activeIdx === edge.from || activeIdx === edge.to);
              const isUnder = edge.kind === "underpass";
              const strokeCol = isHighlighted
                ? "#fbbf24"
                : isUnder
                  ? "#a78bfa"
                  : "#38bdf8";
              const marker = isHighlighted
                ? "url(#led-arrow-hi)"
                : isUnder
                  ? "url(#led-arrow-under)"
                  : "url(#led-arrow)";
              const polyPts = edge.points.map(([px, py]) => `${sx(px).toFixed(1)},${sy(py).toFixed(1)}`).join(" ");
              return (
                <polyline
                  key={`edge-${edge.from}-${edge.to}`}
                  points={polyPts}
                  fill="none"
                  stroke={strokeCol}
                  strokeOpacity={activeIdx !== null && !isHighlighted ? 0.22 : isHighlighted ? 1 : 0.82}
                  strokeWidth={isHighlighted ? "2.6" : "1.5"}
                  strokeLinejoin="round"
                  strokeLinecap="round"
                  strokeDasharray={isUnder ? "4 3" : edge.from === -1 ? "5 2" : undefined}
                  markerEnd={marker}
                />
              );
            })}

            {/* 24 Numbered LED Nodes */}
            {data.leds.map((led) => {
              const isAct = activeIdx === led.idx;
              const isSupport = led.mount !== "deck";
              return (
                <g
                  key={`led-${led.idx}`}
                  className="cursor-pointer"
                  onMouseEnter={() => setActiveIdx(led.idx)}
                  onClick={() => setActiveIdx((cur) => (cur === led.idx ? null : led.idx))}
                >
                  <circle
                    cx={sx(led.x)}
                    cy={sy(led.y)}
                    r={isAct ? 9.5 : 7.5}
                    fill={isAct ? "#f59e0b" : isSupport ? "#0f766e" : "#0369a1"}
                    stroke={isAct ? "#fef3c7" : isSupport ? "#5eead4" : "#7dd3fc"}
                    strokeWidth={isAct ? "2" : "1.3"}
                  />
                  <text
                    x={sx(led.x)}
                    y={sy(led.y) + 3}
                    textAnchor="middle"
                    fontSize="8.5"
                    fontWeight="700"
                    fill="#f8fafc"
                    fontFamily="monospace"
                  >
                    {led.idx}
                  </text>
                </g>
              );
            })}
          </svg>
        </div>

        {/* Live Inspector + Legend */}
        <aside className="flex flex-col justify-between gap-3 rounded-lg border border-slate-800 bg-slate-950/70 p-3 text-xs">
          <div className="space-y-3">
            <div className="rounded-md border border-cyan-500/30 bg-slate-900/90 p-2.5">
              {activeLed ? (
                <>
                  <div className="flex items-center justify-between gap-2">
                    <span className="font-mono text-sm font-bold text-amber-300">
                      LED #{activeLed.idx} · {activeLed.fwName}
                    </span>
                    <span className="rounded bg-slate-800 px-1.5 py-0.5 font-mono text-[10px] text-cyan-300">
                      Code {activeLed.code}
                    </span>
                  </div>
                  <div className="mt-1.5 space-y-1 text-[11px] text-slate-300">
                    <div>
                      <span className="text-slate-500">Mount:</span>{" "}
                      <span className="font-medium text-teal-300">
                        {activeLed.mount === "deck"
                          ? "Deck underside 5050 aperture"
                          : `Group standoff (${activeLed.mount})`}
                      </span>
                    </div>
                    <div>
                      <span className="text-slate-500">Coords:</span>{" "}
                      <span className="font-mono">
                        ({activeLed.x} mm, {activeLed.y} mm) · {activeLed.zone}
                      </span>
                    </div>
                    <div>
                      <span className="text-slate-500">DIN from:</span>{" "}
                      <span className="font-mono text-sky-300">
                        {prevLed ? `#${prevLed.idx} (${prevLed.fwName})` : "ESP32 GPIO 4 (330 Ω)"}
                      </span>
                    </div>
                    <div>
                      <span className="text-slate-500">DOUT to:</span>{" "}
                      <span className="font-mono text-sky-300">
                        {nextLed ? `#${nextLed.idx} (${nextLed.fwName})` : "End of chain"}
                      </span>
                    </div>
                  </div>
                </>
              ) : (
                <p className="text-[11px] leading-relaxed text-slate-400">
                  Hover or click any numbered LED (`0`–`23`) to inspect its exact position, mount type, and `DIN → DOUT` daisy-chain neighbors.
                </p>
              )}
            </div>

            <div className="space-y-1.5 text-[11px] text-slate-300">
              <div className="font-semibold uppercase tracking-wider text-[10px] text-slate-400">Legend</div>
              <div className="flex items-center gap-2">
                <span className="inline-block h-3 w-3 rounded-full border border-sky-300 bg-sky-700" />
                <span>Deck-mounted LED (19×)</span>
              </div>
              <div className="flex items-center gap-2">
                <span className="inline-block h-3 w-3 rounded-full border border-teal-300 bg-teal-700" />
                <span>Group-LED standoff mount (6×: #3, #8, #10, #11, #16, #18)</span>
              </div>
              <div className="flex items-center gap-2">
                <span className="inline-block h-2.5 w-4 rounded-sm border border-teal-400 bg-teal-500/30" />
                <span>Open-top wire-routing rails (5×)</span>
              </div>
              <div className="flex items-center gap-2">
                <span className="inline-block h-2.5 w-4 rounded-sm border border-slate-400 bg-slate-600/60" />
                <span>Plinth 45° harness ledges (6×)</span>
              </div>
              <div className="flex items-center gap-2">
                <span className="inline-block h-0.5 w-4 bg-sky-400" />
                <span>Upper wire rail route (tucked in open-top trough)</span>
              </div>
              <div className="flex items-center gap-2">
                <span className="inline-block h-0.5 w-4 border-t-2 border-dashed border-violet-400" />
                <span>Floor underpass route (tucked under belt)</span>
              </div>
              <div className="flex items-center gap-2">
                <span className="inline-block h-2.5 w-4 border border-dashed border-amber-400/70 bg-transparent" />
                <span>Moving bogie / GT2 belt corridor (keep wires out!)</span>
              </div>
            </div>
          </div>

          <div className="max-h-[160px] overflow-y-auto rounded-md border border-slate-800 bg-slate-900/60 p-2 font-mono text-[10px] text-slate-300">
            <div className="mb-1 text-[10px] font-semibold uppercase text-slate-400">Chain Order (0 → 23)</div>
            <div className="flex flex-wrap gap-1">
              {data.leds.map((l) => (
                <button
                  key={`chip-${l.idx}`}
                  type="button"
                  onMouseEnter={() => setActiveIdx(l.idx)}
                  onClick={() => setActiveIdx(l.idx)}
                  className={`rounded px-1.5 py-0.5 transition ${
                    activeIdx === l.idx
                      ? "bg-amber-400/25 text-amber-200"
                      : "bg-slate-800 text-slate-300 hover:bg-slate-700"
                  }`}
                >
                  {l.idx}:{l.fwName}
                </button>
              ))}
            </div>
          </div>
        </aside>
      </div>
    </section>
  );
}
