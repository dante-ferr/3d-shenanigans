"use client";

import { useMemo, useState } from "react";
import { CircuitBoard, RotateCcw, ShieldCheck, ZoomIn, ZoomOut } from "lucide-react";
import {
  HARDWARE_COMPONENTS,
  HARDWARE_CONNECTIONS,
  HARDWARE_GROUPS,
  formatConnectionEndpoints,
  getComponent,
  getPinCoords,
  type HardwareConnection,
  type HardwareGroup,
} from "@/lib/hardware";

interface CircuitViewerProps {
  filter: "All" | HardwareGroup;
  onFilterChange: (g: "All" | HardwareGroup) => void;
  selectedNetId: string | null;
  onSelectNet: (id: string | null) => void;
  activeComponentId: string | null;
  onHoverComponent: (id: string | null) => void;
}

const VIEW_W = 1052;
const VIEW_H = 678;

function buildOrthoPath(conn: HardwareConnection): string {
  const a = getPinCoords(conn.from.componentId, conn.from.pinId);
  const b = getPinCoords(conn.to.componentId, conn.to.pinId);
  if (!a || !b) return "";

  const raw: Array<[number, number]> = [[a.x, a.y]];
  if (conn.routeX && conn.routeY && conn.routeX.length === conn.routeY.length) {
    for (let i = 0; i < conn.routeX.length; i++) {
      raw.push([conn.routeX[i], conn.routeY[i]]);
    }
  } else if (conn.routeX && conn.routeX.length === 1) {
    const mx = conn.routeX[0];
    raw.push([mx, a.y], [mx, b.y]);
  } else {
    const mx = Math.round((a.x + b.x) / 2);
    raw.push([mx, a.y], [mx, b.y]);
  }
  raw.push([b.x, b.y]);

  // Guarantee strict Manhattan (orthogonal) segments even if a waypoint shifts both axes.
  const pts: Array<[number, number]> = [raw[0]];
  for (let i = 1; i < raw.length; i++) {
    const [px, py] = pts[pts.length - 1];
    const [nx, ny] = raw[i];
    if (px !== nx && py !== ny) {
      pts.push([nx, py]);
    }
    if (px !== nx || py !== ny) {
      pts.push([nx, ny]);
    }
  }

  return pts.map(([x, y], i) => `${i === 0 ? "M" : "L"} ${x} ${y}`).join(" ");
}

export function CircuitViewer({
  filter,
  onFilterChange,
  selectedNetId,
  onSelectNet,
  activeComponentId,
  onHoverComponent,
}: CircuitViewerProps) {
  const [zoom, setZoom] = useState(1);

  const schematicComponents = useMemo(
    () => HARDWARE_COMPONENTS.filter((c) => c.schematic && c.pins),
    [],
  );

  const visibleConnections = useMemo(
    () => (filter === "All" ? HARDWARE_CONNECTIONS : HARDWARE_CONNECTIONS.filter((c) => c.group === filter)),
    [filter],
  );

  const paths = useMemo(
    () =>
      visibleConnections.map((conn) => ({
        conn,
        d: buildOrthoPath(conn),
        from: getPinCoords(conn.from.componentId, conn.from.pinId),
        to: getPinCoords(conn.to.componentId, conn.to.pinId),
      })),
    [visibleConnections],
  );

  const activeNet = selectedNetId
    ? HARDWARE_CONNECTIONS.find((c) => c.id === selectedNetId) ?? null
    : null;
  const activeComp = activeComponentId ? getComponent(activeComponentId) ?? null : null;

  const isConnHighlighted = (conn: HardwareConnection): boolean => {
    if (selectedNetId) return conn.id === selectedNetId;
    if (activeComponentId) {
      return conn.from.componentId === activeComponentId || conn.to.componentId === activeComponentId;
    }
    return false;
  };

  const hasHighlight = Boolean(selectedNetId || activeComponentId);

  return (
    <div className="space-y-3 rounded-xl border border-slate-800 bg-slate-900/60 p-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div>
          <h2 className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-300">
            <CircuitBoard className="h-4 w-4 text-amber-400" />
            Interactive Circuit Schematic — Single 5 V USB Build
          </h2>
          <p className="mt-0.5 text-xs text-slate-400">
            Derived from <code className="text-slate-300">lib/hardware.ts</code> (shared with BOM, jumper checklist &amp; 3D cutaway). Hover or click any wire or module.
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-2">
          <div className="flex flex-wrap gap-1 rounded-lg border border-slate-800 bg-slate-950/70 p-1">
            {(["All", ...HARDWARE_GROUPS] as const).map((g) => (
              <button
                key={g}
                type="button"
                onClick={() => onFilterChange(g)}
                className={`rounded-md px-2.5 py-1 text-xs font-medium transition ${
                  filter === g ? "bg-amber-400 text-slate-950" : "text-slate-400 hover:text-slate-200"
                }`}
              >
                {g}
              </button>
            ))}
          </div>

          <div className="flex items-center gap-1 rounded-lg border border-slate-800 bg-slate-950/70 p-1">
            <button
              type="button"
              onClick={() => setZoom((z) => Math.max(0.75, +(z - 0.15).toFixed(2)))}
              className="rounded p-1 text-slate-400 hover:bg-slate-800 hover:text-slate-100"
              title="Zoom out"
            >
              <ZoomOut className="h-3.5 w-3.5" />
            </button>
            <span className="w-10 text-center font-mono text-[10px] text-slate-300">{Math.round(zoom * 100)}%</span>
            <button
              type="button"
              onClick={() => setZoom((z) => Math.min(1.6, +(z + 0.15).toFixed(2)))}
              className="rounded p-1 text-slate-400 hover:bg-slate-800 hover:text-slate-100"
              title="Zoom in"
            >
              <ZoomIn className="h-3.5 w-3.5" />
            </button>
            <button
              type="button"
              onClick={() => {
                setZoom(1);
                onSelectNet(null);
              }}
              className="rounded p-1 text-slate-400 hover:bg-slate-800 hover:text-slate-100"
              title="Reset view"
            >
              <RotateCcw className="h-3.5 w-3.5" />
            </button>
          </div>
        </div>
      </div>

      <div className="flex items-start gap-2.5 rounded-lg border border-emerald-500/30 bg-emerald-950/20 px-3 py-2 text-xs text-emerald-200">
        <ShieldCheck className="mt-0.5 h-4 w-4 shrink-0 text-emerald-400" />
        <span>
          <strong>Safe single-voltage 5 V build:</strong> Because the <code>28BYJ-48</code> runs on 5 V, there is{" "}
          <strong>no 12 V rail</strong> to accidentally fry your ESP32 or displays. Plug one USB cable into the back wall and tie all{" "}
          <code>GND</code> pins together on the mini breadboard.
        </span>
      </div>

      <div className="overflow-auto rounded-lg border border-slate-800 bg-[#0b1018]">
        <svg
          viewBox={`0 0 ${VIEW_W} ${VIEW_H}`}
          className="block w-full min-w-[780px] select-none"
          style={{ width: `${zoom * 100}%` }}
          onClick={() => onSelectNet(null)}
        >
          <defs>
            <pattern id="circuit-grid" width="24" height="24" patternUnits="userSpaceOnUse">
              <path d="M 24 0 L 0 0 0 24" fill="none" stroke="#1e293b" strokeWidth="0.6" strokeOpacity="0.65" />
            </pattern>
          </defs>
          <rect x="0" y="0" width={VIEW_W} height={VIEW_H} fill="url(#circuit-grid)" />

          {/* Orthogonal wires */}
          <g fill="none" strokeLinecap="round" strokeLinejoin="round">
            {paths.map(({ conn, d }) => {
              const lit = isConnHighlighted(conn);
              const dim = hasHighlight && !lit;
              return (
                <g key={conn.id}>
                  {/* Invisible wider hit target */}
                  <path
                    d={d}
                    stroke="transparent"
                    strokeWidth={10}
                    className="cursor-pointer"
                    onMouseEnter={() => onSelectNet(conn.id)}
                    onClick={(e) => {
                      e.stopPropagation();
                      onSelectNet(selectedNetId === conn.id ? null : conn.id);
                    }}
                  />
                  <path
                    d={d}
                    stroke={conn.hex}
                    strokeWidth={lit ? 3.5 : 2}
                    strokeOpacity={dim ? 0.14 : lit ? 1 : 0.85}
                    className="pointer-events-none transition-all duration-150"
                  />
                </g>
              );
            })}
          </g>

          {/* Component blocks + named pins */}
          {schematicComponents.map((comp) => {
            const box = comp.schematic!;
            const isCompActive =
              activeComponentId === comp.id ||
              (activeNet
                ? activeNet.from.componentId === comp.id || activeNet.to.componentId === comp.id
                : false);
            const dimComp = hasHighlight && !isCompActive;

            return (
              <g
                key={comp.id}
                onMouseEnter={() => onHoverComponent(comp.id)}
                onMouseLeave={() => onHoverComponent(null)}
                onClick={(e) => {
                  e.stopPropagation();
                  onSelectNet(null);
                  onHoverComponent(activeComponentId === comp.id ? null : comp.id);
                }}
                className="cursor-pointer transition-opacity duration-150"
                opacity={dimComp ? 0.42 : 1}
              >
                <rect
                  x={box.x}
                  y={box.y}
                  width={box.w}
                  height={box.h}
                  rx={8}
                  fill={box.fill}
                  stroke={isCompActive ? "#fbbf24" : box.accent}
                  strokeWidth={isCompActive ? 2.5 : 1.5}
                />
                {/* Header stripe */}
                <rect
                  x={box.x + 1}
                  y={box.y + 1}
                  width={box.w - 2}
                  height={28}
                  rx={7}
                  fill="rgba(2, 6, 23, 0.45)"
                />
                <text x={box.x + 10} y={box.y + 19} fill="#f8fafc" fontSize="11.5" fontWeight="700">
                  {comp.shortName}
                </text>
                {box.badge && (
                  <g>
                    <rect
                      x={box.x + box.w - 42}
                      y={box.y + 7}
                      width={34}
                      height={16}
                      rx={3}
                      fill="rgba(15,23,42,0.85)"
                      stroke={box.accent}
                      strokeWidth={0.8}
                    />
                    <text
                      x={box.x + box.w - 25}
                      y={box.y + 18.5}
                      fill={box.accent}
                      fontSize="8.5"
                      fontWeight="700"
                      textAnchor="middle"
                    >
                      {box.badge}
                    </text>
                  </g>
                )}
                <text x={box.x + 10} y={box.y + 42} fill="#94a3b8" fontSize="9.5">
                  {box.subtitle}
                </text>

                {/* Pins */}
                {comp.pins?.map((pin) => {
                  const pt = getPinCoords(comp.id, pin.id);
                  if (!pt) return null;
                  const pinConnectedToLit = visibleConnections.some(
                    (c) =>
                      isConnHighlighted(c) &&
                      ((c.from.componentId === comp.id && c.from.pinId === pin.id) ||
                        (c.to.componentId === comp.id && c.to.pinId === pin.id)),
                  );
                  const dotColor =
                    pin.rail === "5V"
                      ? "#f97316"
                      : pin.rail === "3V3"
                        ? "#eab308"
                        : pin.rail === "GND"
                          ? "#64748b"
                          : pin.rail === "SPI"
                            ? "#06b6d4"
                            : pin.rail === "I2C"
                              ? "#38bdf8"
                              : pin.rail === "DATA"
                                ? "#ec4899"
                                : pin.rail === "GPIO"
                                  ? "#f59e0b"
                                  : "#3b82f6";

                  return (
                    <g key={pin.id}>
                      <circle
                        cx={pt.x}
                        cy={pt.y}
                        r={pinConnectedToLit ? 5 : 3.8}
                        fill={pinConnectedToLit ? "#fbbf24" : dotColor}
                        stroke="#0b1018"
                        strokeWidth={1.2}
                      />
                      <text
                        x={pt.side === "left" ? pt.x + 8 : pt.x - 8}
                        y={pt.y + 3.5}
                        fill={pinConnectedToLit ? "#fde68a" : "#e2e8f0"}
                        fontSize="9.5"
                        fontFamily="ui-monospace, SFMono-Regular, monospace"
                        textAnchor={pt.side === "left" ? "start" : "end"}
                      >
                        {pin.label}
                      </text>
                    </g>
                  );
                })}
              </g>
            );
          })}
        </svg>
      </div>

      {/* Live inspector strip */}
      <div className="min-h-[42px] rounded-lg border border-slate-800 bg-slate-950/70 px-3 py-2 text-xs">
        {activeNet ? (
          (() => {
            const ep = formatConnectionEndpoints(activeNet);
            return (
              <div className="flex flex-wrap items-center justify-between gap-2">
                <div className="flex flex-wrap items-center gap-2">
                  <span className="h-2.5 w-2.5 rounded-full" style={{ backgroundColor: activeNet.hex }} />
                  <strong className="text-slate-100">{ep.from}</strong>
                  <span className="text-slate-500">→</span>
                  <strong className="text-slate-100">{ep.to}</strong>
                  <span className="rounded bg-slate-800 px-1.5 py-0.5 font-mono text-[10px] text-amber-300">
                    {activeNet.railLabel}
                  </span>
                  <span className="rounded bg-slate-800 px-1.5 py-0.5 font-mono text-[10px] text-slate-300">
                    {activeNet.wireType}
                  </span>
                </div>
                <span className="text-slate-300">{activeNet.note}</span>
              </div>
            );
          })()
        ) : activeComp ? (
          <div className="flex flex-wrap items-center justify-between gap-2">
            <div className="flex flex-wrap items-center gap-2">
              <strong className="text-amber-300">{activeComp.name}</strong>
              <span className="rounded bg-slate-800 px-1.5 py-0.5 text-[10px] text-slate-300">
                {activeComp.category}
              </span>
              {activeComp.voltage && (
                <span className="rounded bg-slate-800 px-1.5 py-0.5 font-mono text-[10px] text-emerald-300">
                  {activeComp.voltage}
                </span>
              )}
              {activeComp.currentNote && (
                <span className="text-[11px] text-slate-400">{activeComp.currentNote}</span>
              )}
            </div>
            <span className="text-slate-300">{activeComp.summary}</span>
          </div>
        ) : (
          <div className="flex flex-wrap items-center justify-between gap-2 text-slate-400">
            <span>
              Showing <strong className="text-slate-200">{visibleConnections.length}</strong> of{" "}
              {HARDWARE_CONNECTIONS.length} nets across{" "}
              <strong className="text-slate-200">{schematicComponents.length}</strong> schematic modules.
            </span>
            <span className="flex items-center gap-3 text-[11px]">
              <span className="flex items-center gap-1"><i className="h-2 w-2 rounded-full bg-orange-500" />5 V</span>
              <span className="flex items-center gap-1"><i className="h-2 w-2 rounded-full bg-yellow-400" />3.3 V</span>
              <span className="flex items-center gap-1"><i className="h-2 w-2 rounded-full bg-slate-500" />GND</span>
              <span className="flex items-center gap-1"><i className="h-2 w-2 rounded-full bg-blue-500" />Motor</span>
              <span className="flex items-center gap-1"><i className="h-2 w-2 rounded-full bg-cyan-400" />SPI</span>
              <span className="flex items-center gap-1"><i className="h-2 w-2 rounded-full bg-sky-400" />I2C</span>
              <span className="flex items-center gap-1"><i className="h-2 w-2 rounded-full bg-pink-500" />LEDs</span>
              <span className="flex items-center gap-1"><i className="h-2 w-2 rounded-full bg-amber-500" />Hall</span>
            </span>
          </div>
        )}
      </div>
    </div>
  );
}
