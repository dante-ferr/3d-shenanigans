"use client";

import { useEffect, useMemo, useRef, useState } from "react";
import { Play, Pause, Magnet } from "lucide-react";
import type { LayoutPayload } from "@/lib/types";

interface SimulatorPanelProps {
  layout: LayoutPayload;
  activeWs: number;
  onSelectWs: (ws: number) => void;
  cpu: number;
  ram: number;
  onCpuChange: (v: number) => void;
  onRamChange: (v: number) => void;
}

interface LoopPt {
  x: number;
  y: number;
  s: number;
}

function buildLoop(cl: LayoutPayload["centerline"]): { pts: LoopPt[]; len: number } {
  const { left, front, right, back, radius: r } = cl;
  const raw: Array<{ x: number; y: number }> = [];
  const arc = (cx: number, cy: number, a0: number, a1: number, n = 20) => {
    for (let i = 0; i <= n; i++) {
      const a = a0 + (a1 - a0) * (i / n);
      raw.push({ x: cx + r * Math.cos(a), y: cy + r * Math.sin(a) });
    }
  };
  arc(right - r, back - r, Math.PI / 2, 0);
  arc(right - r, front + r, 0, -Math.PI / 2);
  arc(left + r, front + r, -Math.PI / 2, -Math.PI);
  arc(left + r, back - r, Math.PI, Math.PI / 2);
  raw.push({ ...raw[0] });

  let acc = 0;
  const pts: LoopPt[] = [{ ...raw[0], s: 0 }];
  for (let i = 1; i < raw.length; i++) {
    acc += Math.hypot(raw[i].x - raw[i - 1].x, raw[i].y - raw[i - 1].y);
    pts.push({ ...raw[i], s: acc });
  }
  return { pts, len: acc };
}

export function SimulatorPanel({
  layout,
  activeWs,
  onSelectWs,
  cpu,
  ram,
  onCpuChange,
  onRamChange,
}: SimulatorPanelProps) {
  const { pts: loopPts, len: loopLen } = useMemo(() => buildLoop(layout.centerline), [layout.centerline]);
  const stopS = useMemo(() => {
    const map: Record<number, number> = {};
    for (const st of layout.stops) {
      let bestD = Infinity, bestS = 0;
      for (const p of loopPts) {
        const d = Math.hypot(p.x - st.cx, p.y - st.cy);
        if (d < bestD) { bestD = d; bestS = p.s; }
      }
      map[st.id] = bestS;
    }
    return map;
  }, [layout.stops, loopPts]);

  const [demo, setDemo] = useState(false);
  const [supplyV, setSupplyV] = useState(12.0);
  const [hud, setHud] = useState({ moving: false, posMm: 0, hall: false, stepToggle: false });

  const cityRef = useRef<HTMLCanvasElement | null>(null);
  const mainLcdRef = useRef<HTMLCanvasElement | null>(null);
  const lwLcdRef = useRef<HTMLCanvasElement | null>(null);

  const simRef = useRef({
    s: stopS[activeWs] ?? 0,
    targetS: stopS[activeWs] ?? 0,
    moving: false,
    hallPulse: 0,
    stepToggle: false,
    loadHist: Array<number>(24).fill(Math.round((cpu + ram) / 2)),
    lastDemo: 0,
    activeWs,
    cpu,
    ram,
    demo,
  });

  useEffect(() => {
    const target = stopS[activeWs] ?? 0;
    const dist = (target - simRef.current.s + loopLen) % loopLen;
    simRef.current.activeWs = activeWs;
    simRef.current.targetS = target;
    simRef.current.moving = dist > 0.5;
  }, [activeWs, stopS, loopLen]);

  useEffect(() => {
    simRef.current.cpu = cpu;
    simRef.current.ram = ram;
    simRef.current.loadHist.push(Math.round((cpu + ram) / 2));
    if (simRef.current.loadHist.length > 24) simRef.current.loadHist.shift();
  }, [cpu, ram]);

  useEffect(() => {
    simRef.current.demo = demo;
  }, [demo]);

  useEffect(() => {
    const sample = (s: number) => {
      const w = ((s % loopLen) + loopLen) % loopLen;
      for (let i = 1; i < loopPts.length; i++) {
        if (loopPts[i].s >= w) {
          const a = loopPts[i - 1], b = loopPts[i];
          const t = (w - a.s) / Math.max(b.s - a.s, 1e-6);
          return { x: a.x + (b.x - a.x) * t, y: a.y + (b.y - a.y) * t, ang: Math.atan2(b.y - a.y, b.x - a.x) };
        }
      }
      return { x: loopPts[0].x, y: loopPts[0].y, ang: 0 };
    };

    let last = performance.now();
    let lastHud = 0;
    let raf = 0;

    const tick = (now: number) => {
      const dt = Math.min((now - last) / 1000, 0.05);
      last = now;
      const st = simRef.current;

      if (st.moving) {
        const rem = (st.targetS - st.s + loopLen) % loopLen;
        const step = 90 * dt;
        st.stepToggle = !st.stepToggle;
        if (rem <= step) {
          st.s = st.targetS;
          st.moving = false;
        } else {
          const prev = st.s;
          st.s = (st.s + step) % loopLen;
          const homeS = stopS[1] ?? 0;
          if ((prev < homeS && st.s >= homeS) || (prev > st.s && homeS <= st.s)) st.hallPulse = 0.45;
        }
      }
      if (st.hallPulse > 0) st.hallPulse = Math.max(0, st.hallPulse - dt);

      if (st.demo && now - st.lastDemo > 2500 && !st.moving) {
        st.lastDemo = now;
        onCpuChange(Math.max(8, Math.min(96, st.cpu + Math.round((Math.random() - 0.48) * 26))));
        onRamChange(Math.max(20, Math.min(92, st.ram + Math.round((Math.random() - 0.5) * 14))));
        onSelectWs((st.activeWs % 10) + 1);
      }

      if (now - lastHud > 80) {
        lastHud = now;
        setHud({ moving: st.moving, posMm: st.s, hall: st.hallPulse > 0, stepToggle: st.stepToggle });
      }

      // Draw city top-down canvas
      const cv = cityRef.current;
      if (cv) {
        const ctx = cv.getContext("2d")!;
        const W = cv.width, H = cv.height;
        const sc = W / 150;
        const toX = (x: number) => x * sc;
        const toY = (y: number) => H - y * sc;

        ctx.fillStyle = "#11151d";
        ctx.fillRect(0, 0, W, H);

        ctx.save();
        ctx.beginPath();
        loopPts.forEach((p, i) => (i ? ctx.lineTo(toX(p.x), toY(p.y)) : ctx.moveTo(toX(p.x), toY(p.y))));
        ctx.closePath();
        ctx.strokeStyle = "#4b5563";
        ctx.lineWidth = (layout.road.width + 4) * sc;
        ctx.stroke();
        ctx.strokeStyle = "#262c36";
        ctx.lineWidth = layout.road.width * sc;
        ctx.stroke();
        ctx.setLineDash([8, 6]);
        ctx.strokeStyle = "#e2d6b388";
        ctx.lineWidth = 1.4;
        ctx.stroke();
        ctx.restore();

        for (const f of layout.fillers) {
          ctx.fillStyle = f.kind === "tower" ? "#264653" : "#333946";
          ctx.fillRect(toX(f.x), toY(f.y + f.d), f.w * sc, f.d * sc);
          ctx.strokeStyle = "#5c533c";
          ctx.lineWidth = 1;
          ctx.strokeRect(toX(f.x), toY(f.y + f.d), f.w * sc, f.d * sc);
        }

        for (const ld of layout.loads) {
          ctx.fillStyle = "#5c4d35";
          ctx.fillRect(toX(ld.x), toY(ld.y + ld.d), ld.w * sc, ld.d * sc);
          ctx.fillStyle = "#e6ebf2";
          ctx.font = "bold 12px sans-serif";
          ctx.textAlign = "center";
          ctx.fillText(ld.label, toX(ld.x + ld.w / 2), toY(ld.y + ld.d / 2) + 4);
          if (ld.display_w && ld.display_inset_x !== undefined) {
            ctx.fillStyle = "#38bdf8";
            ctx.fillRect(toX(ld.x + ld.display_inset_x), toY(ld.y + 1.8), ld.display_w * sc, 2.2 * sc);
          }
        }

        const m = layout.monument;
        ctx.fillStyle = "#7a3444";
        ctx.fillRect(toX(m.cx - m.platform_w / 2), toY(m.cy + m.platform_d / 2), m.platform_w * sc, m.platform_d * sc);

        for (const stop of layout.stops) {
          const isAct = stop.id === st.activeWs;
          ctx.save();
          if (isAct) {
            ctx.shadowColor = "#fbbf24";
            ctx.shadowBlur = 24;
            ctx.fillStyle = "#f59e0b";
          } else {
            ctx.shadowColor = "#fbbf2433";
            ctx.shadowBlur = 6;
            ctx.fillStyle = "#463d2d";
          }
          ctx.fillRect(toX(stop.x), toY(stop.y + stop.d), stop.w * sc, stop.d * sc);
          ctx.strokeStyle = isAct ? "#fef3c7" : "#806d4d";
          ctx.lineWidth = isAct ? 2.2 : 1;
          ctx.strokeRect(toX(stop.x), toY(stop.y + stop.d), stop.w * sc, stop.d * sc);
          ctx.restore();

          ctx.fillStyle = isAct ? "#111" : "#ded3bc";
          ctx.font = "bold 12px sans-serif";
          ctx.textAlign = "center";
          ctx.fillText(String(stop.id), toX(stop.x + stop.w / 2), toY(stop.y + stop.d / 2) + 4);

          ctx.beginPath();
          ctx.arc(toX(stop.cx), toY(stop.cy), 4.5, 0, Math.PI * 2);
          ctx.strokeStyle = stop.id === 1 && st.hallPulse > 0 ? "#fde047" : "#f0d27a88";
          ctx.lineWidth = stop.id === 1 && st.hallPulse > 0 ? 3 : 1.3;
          ctx.stroke();
        }

        const pose = sample(st.s);
        ctx.save();
        ctx.translate(toX(pose.x), toY(pose.y));
        ctx.rotate(-pose.ang);
        const cw = layout.car.w * sc, cd = layout.car.d * sc;
        ctx.fillStyle = "#f1e8d6";
        ctx.strokeStyle = "#111";
        ctx.lineWidth = 1.5;
        ctx.fillRect(-cw / 2, -cd / 2, cw, cd);
        ctx.strokeRect(-cw / 2, -cd / 2, cw, cd);
        ctx.fillStyle = "#ef4444";
        ctx.fillRect(cw / 2 - 4, -cd / 2 + 2, 3, cd - 4);
        ctx.restore();
      }

      // Draw Front 2.0" Landscape Display
      const ml = mainLcdRef.current;
      if (ml) {
        const ctx = ml.getContext("2d")!;
        ctx.fillStyle = "#0a111d";
        ctx.fillRect(0, 0, 320, 240);
        const timeStr = new Date().toTimeString().slice(0, 8);
        ctx.fillStyle = "#94a3b8";
        ctx.font = "bold 12px monospace";
        ctx.fillText("SYSTEM DIORAMA", 16, 26);
        ctx.fillStyle = "#f8fafc";
        ctx.fillText(timeStr, 236, 26);

        ctx.fillStyle = "#fbbf24";
        ctx.font = "bold 54px sans-serif";
        ctx.fillText("WS " + st.activeWs, 16, 102);

        const bar = (lbl: string, val: number, y: number, col: string) => {
          ctx.fillStyle = "#94a3b8";
          ctx.font = "13px monospace";
          ctx.fillText(`${lbl} ${val}%`, 16, y);
          ctx.fillStyle = "#1e293b";
          ctx.fillRect(102, y - 11, 198, 13);
          ctx.fillStyle = col;
          ctx.fillRect(102, y - 11, (198 * val) / 100, 13);
        };
        bar("CPU", st.cpu, 146, "#38bdf8");
        bar("RAM", st.ram, 174, "#34d399");

        ctx.fillStyle = st.moving ? "#fbbf24" : "#34d399";
        ctx.font = "12px monospace";
        ctx.fillText(st.moving ? "MOTOR: MOVING (TMC2209 StealthChop)" : "MOTOR: PARKED (EN=HIGH, 0 mA)", 16, 218);
      }

      // Draw LW Portrait 0.96" Display
      const ll = lwLcdRef.current;
      if (ll) {
        const ctx = ll.getContext("2d")!;
        ctx.fillStyle = "#080d16";
        ctx.fillRect(0, 0, 80, 160);
        const avg = Math.round((st.cpu + st.ram) / 2);
        ctx.fillStyle = "#7dd3fc";
        ctx.font = "bold 10px monospace";
        ctx.fillText("LW LOAD", 12, 16);
        ctx.fillStyle = "#fff";
        ctx.font = "bold 20px monospace";
        ctx.fillText(avg + "%", 18, 42);
        ctx.strokeStyle = "#334155";
        ctx.strokeRect(24, 52, 32, 72);
        const fh = Math.round((68 * avg) / 100);
        ctx.fillStyle = avg > 80 ? "#f87171" : avg > 50 ? "#fbbf24" : "#38bdf8";
        ctx.fillRect(26, 54 + (68 - fh), 28, fh);

        ctx.strokeStyle = "#34d399";
        ctx.beginPath();
        st.loadHist.forEach((v, i) => {
          const x = 6 + (i / (st.loadHist.length - 1)) * 68;
          const y = 152 - (v / 100) * 20;
          if (i === 0) ctx.moveTo(x, y);
          else ctx.lineTo(x, y);
        });
        ctx.stroke();
      }

      raf = requestAnimationFrame(tick);
    };
    raf = requestAnimationFrame(tick);
    return () => cancelAnimationFrame(raf);
  }, [layout, loopPts, loopLen, stopS, onCpuChange, onRamChange, onSelectWs]);

  const enCol = hud.moving ? "#34d399" : "#64748b";
  const stepCol = hud.moving && hud.stepToggle ? "#fbbf24" : "#334155";
  const hallCol = hud.hall ? "#fde047" : "#475569";

  // Real Ohm's-law / power-rail electrical model (3.3 V LDO -> 5 V Buck -> 12 V Wall Supply)
  const i3v3Ma = 110 + 60 + 25 + 5 + 2; // ESP32 + 2.0" BL + 0.96" BL + Hall + TMC VIO = 202 mA (max 500 mA LDO)
  const iLedsMa = 1 * 20 + 9 * 10 + 42 + 6 * 12; // 20 quiescent + 9 ambient stops + 1 bright active stop + 6 lamps = ~224 mA
  const i5vTotalMa = i3v3Ma + iLedsMa;
  const iMotorSupplyMa = hud.moving ? Math.round((0.5 * 0.5 * 2.4 + 0.6) / Math.max(supplyV, 4.0) * 1000 * 1.35) : 0;
  const iBuckInMa = Math.round(((5.0 * (i5vTotalMa / 1000)) / (0.88 * Math.max(supplyV, 4.0))) * 1000);
  const iSupplyTotalMa = iBuckInMa + iMotorSupplyMa;
  const vRailDroop = supplyV - (iSupplyTotalMa / 1000) * 0.4; // 0.4 ohm adapter + cable resistance
  const tmcUvloTripped = vRailDroop < 4.75;
  const totalWatts = (supplyV * iSupplyTotalMa) / 1000;

  return (
    <div className="space-y-4">
      <div className="flex flex-wrap items-center gap-3 rounded-xl border border-slate-800 bg-slate-900/70 p-3">
        <span className="text-xs font-medium uppercase tracking-wider text-slate-400">Workspace</span>
        <div className="flex flex-wrap gap-1.5">
          {Array.from({ length: 10 }, (_, i) => i + 1).map((ws) => (
            <button
              key={ws}
              type="button"
              onClick={() => {
                setDemo(false);
                onSelectWs(ws);
              }}
              className={`h-8 min-w-8 rounded-lg border px-2 text-xs font-semibold transition ${
                ws === activeWs
                  ? "border-amber-400 bg-amber-400 text-slate-950 shadow-sm shadow-amber-400/40"
                  : "border-slate-700 bg-slate-800/80 text-slate-200 hover:border-slate-500"
              }`}
            >
              {ws}
            </button>
          ))}
        </div>
        <div className="ml-auto flex flex-wrap items-center gap-2">
          <button
            type="button"
            onClick={() => setDemo((d) => !d)}
            className={`flex items-center gap-1.5 rounded-lg border px-3 py-1.5 text-xs font-medium transition ${
              demo
                ? "border-emerald-400 bg-emerald-400 text-slate-950"
                : "border-slate-700 bg-slate-800 text-slate-200 hover:border-slate-500"
            }`}
          >
            {demo ? <Pause className="h-3.5 w-3.5" /> : <Play className="h-3.5 w-3.5" />}
            Auto Demo
          </button>
          <button
            type="button"
            onClick={() => {
              simRef.current.hallPulse = 0.6;
              simRef.current.s = stopS[1] ?? 0;
              simRef.current.targetS = stopS[1] ?? 0;
              simRef.current.moving = false;
              onSelectWs(1);
            }}
            className="flex items-center gap-1.5 rounded-lg border border-slate-700 bg-slate-800 px-3 py-1.5 text-xs font-medium text-slate-200 hover:border-amber-400/60"
          >
            <Magnet className="h-3.5 w-3.5 text-amber-400" />
            Hall Home
          </button>
          <label className="flex items-center gap-2 text-xs text-slate-400">
            CPU
            <input type="range" min={0} max={100} value={cpu} onChange={(e) => onCpuChange(Number(e.target.value))} className="w-20 accent-sky-400" />
            <span className="w-8 font-mono text-slate-200">{cpu}%</span>
          </label>
          <label className="flex items-center gap-2 text-xs text-slate-400">
            RAM
            <input type="range" min={0} max={100} value={ram} onChange={(e) => onRamChange(Number(e.target.value))} className="w-20 accent-emerald-400" />
            <span className="w-8 font-mono text-slate-200">{ram}%</span>
          </label>
        </div>
      </div>

      <div className="grid grid-cols-1 gap-4 lg:grid-cols-12">
        <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-4 lg:col-span-7">
          <div className="mb-3 flex items-center justify-between">
            <h2 className="text-xs font-semibold uppercase tracking-wider text-slate-400">
              Live City Loop, Car Drive &amp; Building Lights
            </h2>
            <span className="font-mono text-xs text-slate-400">Loop {loopLen.toFixed(1)} mm · R = 11.5 mm</span>
          </div>
          <canvas ref={cityRef} width={750} height={400} className="w-full rounded-lg border border-slate-800" />
          <div className="mt-3 grid grid-cols-2 gap-2 sm:grid-cols-4">
            <div className="rounded-lg border border-slate-800 bg-slate-950/70 p-2.5">
              <div className="text-[11px] text-slate-400">Active Stop</div>
              <div className="font-mono text-sm font-semibold text-amber-300">WS {activeWs}</div>
            </div>
            <div className="rounded-lg border border-slate-800 bg-slate-950/70 p-2.5">
              <div className="text-[11px] text-slate-400">TMC2209 Motor</div>
              <div className="font-mono text-sm font-semibold text-emerald-300">
                {hud.moving ? "MOVING" : "IDLE (0 mA)"}
              </div>
            </div>
            <div className="rounded-lg border border-slate-800 bg-slate-950/70 p-2.5">
              <div className="text-[11px] text-slate-400">Loop Position</div>
              <div className="font-mono text-sm font-semibold text-slate-200">{hud.posMm.toFixed(1)} mm</div>
            </div>
            <div className="rounded-lg border border-slate-800 bg-slate-950/70 p-2.5">
              <div className="text-[11px] text-slate-400">Wall Supply Draw</div>
              <div className="font-mono text-sm font-semibold text-sky-300">
                {iSupplyTotalMa} mA ({totalWatts.toFixed(2)} W)
              </div>
            </div>
          </div>
        </div>

        <div className="space-y-4 lg:col-span-5">
          <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-4">
            <h2 className="mb-3 text-xs font-semibold uppercase tracking-wider text-slate-400">
              Live Simulated Displays
            </h2>
            <div className="flex flex-wrap items-end justify-center gap-5 pt-1">
              <div className="flex flex-col items-center gap-2">
                <canvas ref={mainLcdRef} width={320} height={240} className="rounded-lg border-2 border-slate-700" />
                <span className="text-xs text-slate-400">Front 2.0&quot; ST7789 (320×240)</span>
              </div>
              <div className="flex flex-col items-center gap-2">
                <canvas
                  ref={lwLcdRef}
                  width={80}
                  height={160}
                  className="h-[200px] w-[100px] rounded-lg border-2 border-slate-700"
                />
                <span className="text-xs text-slate-400">LW 0.96&quot; Portrait (80×160)</span>
              </div>
            </div>
          </div>

          <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-4">
            <div className="mb-2 flex items-center justify-between gap-2">
              <h2 className="text-xs font-semibold uppercase tracking-wider text-slate-400">
                Live Electrical Rail Model (Ohm&apos;s Law + Buck Efficiency)
              </h2>
              <label className="flex items-center gap-2 text-xs text-slate-400">
                Supply
                <input
                  type="range"
                  min={4.5}
                  max={12.0}
                  step={0.1}
                  value={supplyV}
                  onChange={(e) => setSupplyV(Number(e.target.value))}
                  className="w-20 accent-red-400"
                />
                <span className="w-11 font-mono text-slate-200">{supplyV.toFixed(1)} V</span>
              </label>
            </div>
            <div className="grid grid-cols-3 gap-2 font-mono text-xs">
              <div className={`rounded-lg border p-2 ${tmcUvloTripped ? "border-red-500/60 bg-red-950/30" : "border-slate-800 bg-slate-950/70"}`}>
                <div className="text-[10px] text-slate-400">TMC VM Rail</div>
                <div className={`font-semibold ${tmcUvloTripped ? "text-red-300" : "text-emerald-300"}`}>
                  {vRailDroop.toFixed(2)} V
                </div>
                <div className="text-[10px] text-slate-400">{tmcUvloTripped ? "UVLO BROWNOUT!" : `${iMotorSupplyMa} mA motor`}</div>
              </div>
              <div className="rounded-lg border border-slate-800 bg-slate-950/70 p-2">
                <div className="text-[10px] text-slate-400">5 V Buck Rail</div>
                <div className="font-semibold text-amber-300">{i5vTotalMa} mA</div>
                <div className="text-[10px] text-slate-400">LEDs {iLedsMa} mA · 88% eff</div>
              </div>
              <div className="rounded-lg border border-slate-800 bg-slate-950/70 p-2">
                <div className="text-[10px] text-slate-400">3.3 V ESP LDO</div>
                <div className="font-semibold text-sky-300">{i3v3Ma} / 500 mA</div>
                <div className="text-[10px] text-slate-400">{Math.round((i3v3Ma / 500) * 100)}% load (safe)</div>
              </div>
            </div>
          </div>
        </div>

        <div className="rounded-xl border border-slate-800 bg-slate-900/60 p-4 lg:col-span-12">
          <h2 className="mb-3 text-xs font-semibold uppercase tracking-wider text-slate-400">
            Off-the-Shelf Wiring &amp; Live Pin Signals (Zero Soldering)
          </h2>
          <svg viewBox="0 0 1120 260" className="w-full">
            <rect x="10" y="14" width="165" height="92" rx="8" fill="#181f2b" stroke="#475569" />
            <text x="22" y="36" fill="#e6ebf2" fontSize="13" fontWeight="bold">Back Wall Inputs</text>
            <text x="22" y="58" fill="#38bdf8" fontSize="11">● USB-C (Host Data)</text>
            <text x="22" y="78" fill="#f87171" fontSize="11">● 12 V DC Barrel Jack</text>
            <text x="22" y="96" fill="#94a3b8" fontSize="10">Two cables · Back wall</text>

            <rect x="10" y="128" width="165" height="110" rx="8" fill="#132236" stroke="#3b82f6" />
            <text x="22" y="150" fill="#e6ebf2" fontSize="13" fontWeight="bold">12V → 5V Buck</text>
            <text x="22" y="172" fill="#f87171" fontSize="11">IN: 12 V (also feeds TMC)</text>
            <text x="22" y="192" fill="#34d399" fontSize="11">OUT: 5 V (LEDs &amp; logic)</text>
            <text x="22" y="214" fill="#94a3b8" fontSize="10">Screw terminals (no solder)</text>

            <rect x="245" y="20" width="240" height="218" rx="10" fill="#102b21" stroke="#34d399" strokeWidth="2" />
            <text x="260" y="44" fill="#e6ebf2" fontSize="14" fontWeight="bold">ESP32-S3 DevKitC-1</text>
            <text x="260" y="62" fill="#94a3b8" fontSize="11">Pre-soldered headers · Arduino/C++</text>
            <text x="260" y="90" fill="#38bdf8" fontSize="11">GPIO 8–12 → Front 2.0&quot; ST7789</text>
            <text x="260" y="110" fill="#7dd3fc" fontSize="11">GPIO 17–18 → LW 0.96&quot; Display</text>
            <text x="260" y="136" fill={stepCol} fontSize="11" fontWeight="bold">GPIO 4 (STEP) · {hud.moving ? "PULSING" : "LOW"}</text>
            <text x="260" y="154" fill="#34d399" fontSize="11">GPIO 5 (DIR) · ONE-WAY</text>
            <text x="260" y="172" fill={enCol} fontSize="11" fontWeight="bold">GPIO 6 (EN) · {hud.moving ? "LOW (ACTIVE)" : "HIGH (0 mA)"}</text>
            <text x="260" y="196" fill={hallCol} fontSize="11" fontWeight="bold">GPIO 14 (HALL) · {hud.hall ? "TRIGGERED" : "OPEN"}</text>
            <text x="260" y="216" fill="#fbbf24" fontSize="11">GPIO 21 (WS2812B) · WS {activeWs} BRIGHT</text>

            <rect x="560" y="20" width="245" height="106" rx="8" fill="#1c202a" stroke={enCol} strokeWidth="2" />
            <text x="574" y="42" fill="#e6ebf2" fontSize="13" fontWeight="bold">TMC2209 Carrier + Stepper</text>
            <text x="574" y="64" fill="#f87171" fontSize="11">VM: 12 V (safe above 4.5 V UVLO)</text>
            <text x="574" y="84" fill={enCol} fontSize="11">State: {hud.moving ? "StealthChop @ 90 mm/s" : "Disabled when parked"}</text>
            <text x="574" y="104" fill="#94a3b8" fontSize="10">36 mm NEMA 14 pancake · 208 mm GT2</text>

            <rect x="560" y="144" width="245" height="94" rx="8" fill="#1c202a" stroke="#fbbf24" />
            <text x="574" y="166" fill="#e6ebf2" fontSize="13" fontWeight="bold">City &amp; Workspace LEDs</text>
            <text x="574" y="188" fill="#fbbf24" fontSize="11">1-wire 5 V WS2812B chain (GPIO 21)</text>
            <text x="574" y="208" fill="#94a3b8" fontSize="11">Stop {activeWs} bright · 9 stops subtle ambient</text>
            <text x="574" y="225" fill="#94a3b8" fontSize="10">+ fiber-optic light pipes for lamps</text>

            <rect x="865" y="20" width="240" height="106" rx="8" fill="#131f31" stroke="#38bdf8" />
            <text x="879" y="42" fill="#e6ebf2" fontSize="13" fontWeight="bold">Dual Bare IPS Displays</text>
            <text x="879" y="64" fill="#38bdf8" fontSize="11">Front: 2.0&quot; ST7789 (landscape)</text>
            <text x="879" y="84" fill="#7dd3fc" fontSize="11">LW: 0.96&quot; SPI IPS (portrait)</text>
            <text x="879" y="104" fill="#94a3b8" fontSize="10">Pre-soldered FPC breakouts on tray</text>

            <rect x="865" y="144" width="240" height="94" rx="8" fill="#212016" stroke={hallCol} strokeWidth="2" />
            <text x="879" y="166" fill="#e6ebf2" fontSize="13" fontWeight="bold">Hall Home Sensor</text>
            <text x="879" y="188" fill={hallCol} fontSize="11">Under Stop 1 · Reads bogie magnet</text>
            <text x="879" y="208" fill="#94a3b8" fontSize="10">3-pin pre-soldered module → GPIO 14</text>

            <line x1="175" y1="54" x2="245" y2="54" stroke="#38bdf8" strokeWidth="2.5" />
            <line x1="175" y1="74" x2="210" y2="74" stroke="#f87171" strokeWidth="2.5" />
            <line x1="210" y1="74" x2="210" y2="168" stroke="#f87171" strokeWidth="2.5" />
            <line x1="175" y1="168" x2="210" y2="168" stroke="#f87171" strokeWidth="2.5" />
            <line x1="175" y1="192" x2="245" y2="192" stroke="#34d399" strokeWidth="2.5" />
            <line x1="485" y1="74" x2="560" y2="74" stroke={stepCol} strokeWidth="3" />
            <line x1="485" y1="192" x2="560" y2="192" stroke="#fbbf24" strokeWidth="2.5" />
            <line x1="805" y1="74" x2="865" y2="74" stroke="#38bdf8" strokeWidth="2" strokeDasharray="5 4" />
            <line x1="805" y1="192" x2="865" y2="192" stroke={hallCol} strokeWidth="2" strokeDasharray="5 4" />
          </svg>
        </div>
      </div>
    </div>
  );
}
