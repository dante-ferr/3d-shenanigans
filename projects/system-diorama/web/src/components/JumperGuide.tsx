"use client";

import { useState } from "react";
import { AlertTriangle, Check, Cable } from "lucide-react";

interface JumperWire {
  id: string;
  group: "Power" | "Motor" | "Displays" | "Sensors & LEDs";
  from: string;
  to: string;
  colorName: string;
  hex: string;
  rail: string;
  note: string;
  x1: number;
  y1: number;
  x2: number;
  y2: number;
}

const WIRES: JumperWire[] = [
  // Power (12V -> Buck & TMC, 5V -> LEDs/ESP)
  { id: "p1", group: "Power", from: "DC Jack (+12V)", to: "Buck IN+ & TMC VM", colorName: "Red", hex: "#ef4444", rail: "12 V", note: "12 V goes ONLY to Buck IN+ and TMC2209 VM — NEVER to ESP32!", x1: 185, y1: 66, x2: 185, y2: 175 },
  { id: "p2", group: "Power", from: "DC Jack (GND)", to: "Buck IN-, TMC GND, ESP GND", colorName: "Black", hex: "#64748b", rail: "GND", note: "Common ground: tie DC GND, Buck GND, TMC GND, and ESP32 GND together.", x1: 185, y1: 92, x2: 330, y2: 175 },
  { id: "p3", group: "Power", from: "Buck OUT+ (5V)", to: "WS2812B 5V (and ESP 5V if no USB)", colorName: "Orange", hex: "#f97316", rail: "5 V", note: "Powers the city LED chain cleanly without loading your PC USB port.", x1: 185, y1: 222, x2: 830, y2: 265 },
  { id: "p4", group: "Power", from: "ESP32 3V3", to: "TMC VIO, Displays VCC, Hall VCC", colorName: "Yellow", hex: "#eab308", rail: "3.3 V", note: "Logic reference voltage (3.3 V) for TMC2209 VIO, displays, and Hall sensor.", x1: 330, y1: 72, x2: 615, y2: 72 },

  // Motor (TMC2209 carrier)
  { id: "m1", group: "Motor", from: "ESP32 GPIO 4", to: "TMC2209 STEP", colorName: "Blue", hex: "#3b82f6", rail: "3.3 V", note: "Step pulse train to advance the car along the loop.", x1: 505, y1: 102, x2: 615, y2: 102 },
  { id: "m2", group: "Motor", from: "ESP32 GPIO 5", to: "TMC2209 DIR", colorName: "Green", hex: "#22c55e", rail: "3.3 V", note: "Direction pin (held constant so the car circulates one-way).", x1: 505, y1: 126, x2: 615, y2: 126 },
  { id: "m3", group: "Motor", from: "ESP32 GPIO 6", to: "TMC2209 EN", colorName: "Purple", hex: "#a855f7", rail: "3.3 V", note: "Active LOW. Firmware sets HIGH when parked (0 mA, zero heat/noise).", x1: 505, y1: 150, x2: 615, y2: 150 },
  { id: "m4", group: "Motor", from: "TMC2209 1A/1B/2A/2B", to: "NEMA 14 Pancake (4-wire)", colorName: "4-pin cable", hex: "#94a3b8", rail: "12 V Coil", note: "Plug the stepper's 4 wires into the TMC carrier screw terminals.", x1: 775, y1: 112, x2: 830, y2: 112 },

  // Displays
  { id: "d1", group: "Displays", from: "ESP32 GPIO 8–12", to: "Front 2.0\" ST7789 (DC/RST/CS/MOSI/SCK)", colorName: "Cyan", hex: "#06b6d4", rail: "3.3 V", note: "Plug bare 2.0\" FPC into pre-soldered breakout, then jumper DC=8, RST=9, CS=10, MOSI=11, SCK=12.", x1: 505, y1: 190, x2: 830, y2: 185 },
  { id: "d2", group: "Displays", from: "ESP32 GPIO 15–18", to: "LW 0.96\" Portrait SPI IPS", colorName: "Sky", hex: "#38bdf8", rail: "3.3 V", note: "FPC drops down through LW into a pre-soldered breakout on the tray.", x1: 505, y1: 214, x2: 830, y2: 214 },

  // Sensors & LEDs
  { id: "s1", group: "Sensors & LEDs", from: "ESP32 GPIO 14", to: "Hall Sensor OUT", colorName: "Amber", hex: "#f59e0b", rail: "3.3 V", note: "Uses internal INPUT_PULLUP. Triggers LOW when bogie magnet passes Stop 1.", x1: 505, y1: 252, x2: 830, y2: 332 },
  { id: "s2", group: "Sensors & LEDs", from: "ESP32 GPIO 21", to: "WS2812B LED Chain DIN", colorName: "Pink", hex: "#ec4899", rail: "5 V Data", note: "Single data wire for all 10 workspace buildings + subtle ambient city lights.", x1: 505, y1: 276, x2: 830, y2: 286 },
];

export function JumperGuide() {
  const [selected, setSelected] = useState<string | null>(null);
  const [checked, setChecked] = useState<Record<string, boolean>>({});
  const [filter, setFilter] = useState<"All" | JumperWire["group"]>("All");

  const visible = filter === "All" ? WIRES : WIRES.filter((w) => w.group === filter);
  const activeWire = WIRES.find((w) => w.id === selected) ?? null;

  return (
    <div className="space-y-4 rounded-xl border border-slate-800 bg-slate-900/60 p-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div>
          <h2 className="flex items-center gap-2 text-xs font-semibold uppercase tracking-wider text-slate-300">
            <Cable className="h-4 w-4 text-amber-400" />
            Interactive Jumper Wiring Map (Click or Hover Any Wire)
          </h2>
          <p className="mt-0.5 text-xs text-slate-400">
            Exact pin-to-pin DuPont jumper connections for your pre-soldered modules — zero soldering.
          </p>
        </div>
        <div className="flex flex-wrap gap-1 rounded-lg border border-slate-800 bg-slate-950/70 p-1">
          {(["All", "Power", "Motor", "Displays", "Sensors & LEDs"] as const).map((g) => (
            <button
              key={g}
              type="button"
              onClick={() => setFilter(g)}
              className={`rounded-md px-2.5 py-1 text-xs font-medium transition ${
                filter === g ? "bg-amber-400 text-slate-950" : "text-slate-400 hover:text-slate-200"
              }`}
            >
              {g}
            </button>
          ))}
        </div>
      </div>

      <div className="flex items-start gap-2.5 rounded-lg border border-red-500/30 bg-red-950/25 px-3 py-2 text-xs text-red-200">
        <AlertTriangle className="mt-0.5 h-4 w-4 shrink-0 text-red-400" />
        <span>
          <strong>Power safety rule:</strong> 12 V from the back-wall barrel jack goes <strong>ONLY</strong> to Buck{" "}
          <code>IN+</code> and TMC2209 <code>VM</code>. Never plug 12 V into the ESP32-S3, displays, or LEDs. Always tie
          all <code>GND</code> pins together.
        </span>
      </div>

      {/* Visual pin-to-pin board diagram */}
      <div className="overflow-x-auto rounded-lg border border-slate-800 bg-[#0d1117] p-2">
        <svg viewBox="0 0 1080 375" className="min-w-[820px] w-full">
          {/* DC Barrel Jack */}
          <rect x="20" y="34" width="165" height="80" rx="8" fill="#1c212b" stroke="#ef4444" strokeWidth="1.5" />
          <text x="32" y="54" fill="#f8fafc" fontSize="12" fontWeight="bold">Back-Wall 12V Jack</text>
          <circle cx="185" cy="66" r="5" fill="#ef4444" /><text x="115" y="70" fill="#fca5a5" fontSize="10">+12V OUT</text>
          <circle cx="185" cy="92" r="5" fill="#64748b" /><text x="135" y="96" fill="#cbd5e1" fontSize="10">GND</text>

          {/* 12V -> 5V Buck */}
          <rect x="20" y="148" width="165" height="106" rx="8" fill="#13243b" stroke="#3b82f6" strokeWidth="1.5" />
          <text x="32" y="168" fill="#f8fafc" fontSize="12" fontWeight="bold">12V → 5V Buck</text>
          <circle cx="185" cy="175" r="5" fill="#ef4444" /><text x="140" y="179" fill="#fca5a5" fontSize="10">IN+ 12V</text>
          <circle cx="185" cy="198" r="5" fill="#64748b" /><text x="148" y="202" fill="#cbd5e1" fontSize="10">IN- / OUT-</text>
          <circle cx="185" cy="222" r="5" fill="#f97316" /><text x="132" y="226" fill="#fdba74" fontSize="10">OUT+ 5V</text>

          {/* ESP32-S3 DevKitC-1 with Left & Right pin headers */}
          <rect x="330" y="34" width="175" height="275" rx="10" fill="#0f2d21" stroke="#34d399" strokeWidth="2" />
          <rect x="380" y="42" width="75" height="20" rx="3" fill="#94a3b8" />
          <text x="394" y="56" fill="#0f172a" fontSize="10" fontWeight="bold">USB-C (PC)</text>
          <text x="352" y="82" fill="#f8fafc" fontSize="13" fontWeight="bold">ESP32-S3 DevKitC-1</text>

          {/* Left pins */}
          <circle cx="330" cy="72" r="5" fill="#eab308" /><text x="340" y="76" fill="#fde047" fontSize="10">3V3</text>
          <circle cx="330" cy="175" r="5" fill="#64748b" /><text x="340" y="179" fill="#cbd5e1" fontSize="10">GND</text>
          <circle cx="330" cy="222" r="5" fill="#f97316" /><text x="340" y="226" fill="#fdba74" fontSize="10">5V IN</text>

          {/* Right GPIO pins */}
          {[
            [102, "GPIO 4 (STEP)", "#3b82f6"],
            [126, "GPIO 5 (DIR)", "#22c55e"],
            [150, "GPIO 6 (EN)", "#a855f7"],
            [190, "GPIO 8–12 (LCD1)", "#06b6d4"],
            [214, "GPIO 15–18 (LCD2)", "#38bdf8"],
            [252, "GPIO 14 (HALL)", "#f59e0b"],
            [276, "GPIO 21 (LEDS)", "#ec4899"],
          ].map(([y, lbl, col]) => (
            <g key={String(lbl)}>
              <circle cx="505" cy={Number(y)} r="5" fill={String(col)} />
              <text x="495" y={Number(y) + 4} fill="#e2e8f0" fontSize="10" textAnchor="end">{String(lbl)}</text>
            </g>
          ))}

          {/* TMC2209 Carrier */}
          <rect x="615" y="42" width="160" height="136" rx="8" fill="#1e222d" stroke="#a855f7" strokeWidth="1.5" />
          <text x="627" y="60" fill="#f8fafc" fontSize="12" fontWeight="bold">TMC2209 Carrier</text>
          <circle cx="615" cy="72" r="5" fill="#eab308" /><text x="625" y="76" fill="#fde047" fontSize="10">VIO (3.3V)</text>
          <circle cx="615" cy="102" r="5" fill="#3b82f6" /><text x="625" y="106" fill="#93c5fd" fontSize="10">STEP</text>
          <circle cx="615" cy="126" r="5" fill="#22c55e" /><text x="625" y="130" fill="#86efac" fontSize="10">DIR</text>
          <circle cx="615" cy="150" r="5" fill="#a855f7" /><text x="625" y="154" fill="#d8b4fe" fontSize="10">EN</text>
          <circle cx="775" cy="112" r="5" fill="#94a3b8" /><text x="765" y="116" fill="#cbd5e1" fontSize="10" textAnchor="end">1A/1B/2A/2B</text>

          {/* Right-side peripherals */}
          <rect x="830" y="74" width="225" height="66" rx="8" fill="#1d222b" stroke="#94a3b8" />
          <text x="844" y="96" fill="#f8fafc" fontSize="12" fontWeight="bold">36 mm NEMA 14 Pancake</text>
          <text x="844" y="116" fill="#94a3b8" fontSize="10">4-wire coil plug → TMC terminals</text>
          <circle cx="830" cy="112" r="5" fill="#94a3b8" />

          <rect x="830" y="156" width="225" height="78" rx="8" fill="#132135" stroke="#38bdf8" />
          <text x="844" y="176" fill="#f8fafc" fontSize="12" fontWeight="bold">Dual Display FPC Breakouts</text>
          <text x="844" y="194" fill="#67e8f9" fontSize="10">Front 2.0&quot; ST7789 (GPIO 8–12)</text>
          <text x="844" y="214" fill="#7dd3fc" fontSize="10">LW 0.96&quot; Portrait (GPIO 15–18)</text>
          <circle cx="830" cy="185" r="5" fill="#06b6d4" />
          <circle cx="830" cy="214" r="5" fill="#38bdf8" />

          <rect x="830" y="248" width="225" height="54" rx="8" fill="#261b28" stroke="#ec4899" />
          <text x="844" y="268" fill="#f8fafc" fontSize="12" fontWeight="bold">City WS2812B LED Chain</text>
          <text x="844" y="287" fill="#f9a8d4" fontSize="10">5V from Buck · DIN ← GPIO 21</text>
          <circle cx="830" cy="265" r="5" fill="#f97316" />
          <circle cx="830" cy="286" r="5" fill="#ec4899" />

          <rect x="830" y="314" width="225" height="44" rx="8" fill="#242115" stroke="#f59e0b" />
          <text x="844" y="335" fill="#f8fafc" fontSize="12" fontWeight="bold">Hall Home Sensor (Stop 1)</text>
          <text x="844" y="350" fill="#fcd34d" fontSize="10">OUT → GPIO 14 · 3.3V · GND</text>
          <circle cx="830" cy="332" r="5" fill="#f59e0b" />

          {/* Interactive jumper wires */}
          {visible.map((w) => {
            const isSel = selected === w.id;
            const dim = selected !== null && !isSel;
            const mx = (w.x1 + w.x2) / 2;
            const d = `M ${w.x1} ${w.y1} C ${mx} ${w.y1}, ${mx} ${w.y2}, ${w.x2} ${w.y2}`;
            return (
              <path
                key={w.id}
                d={d}
                fill="none"
                stroke={w.hex}
                strokeWidth={isSel ? 4.5 : 2.5}
                strokeOpacity={dim ? 0.18 : 0.92}
                className="cursor-pointer transition-all"
                onMouseEnter={() => setSelected(w.id)}
                onClick={() => setSelected(isSel ? null : w.id)}
              />
            );
          })}
        </svg>
      </div>

      {activeWire && (
        <div className="flex flex-wrap items-center justify-between gap-2 rounded-lg border border-amber-400/40 bg-amber-950/20 px-3 py-2 text-xs">
          <div className="flex items-center gap-2">
            <span className="h-3 w-3 rounded-full" style={{ backgroundColor: activeWire.hex }} />
            <strong className="text-slate-100">{activeWire.from}</strong>
            <span className="text-slate-400">→</span>
            <strong className="text-slate-100">{activeWire.to}</strong>
            <span className="rounded bg-slate-800 px-1.5 py-0.5 font-mono text-[11px] text-amber-300">
              {activeWire.rail}
            </span>
          </div>
          <span className="text-slate-300">{activeWire.note}</span>
        </div>
      )}

      {/* Checkable jumper checklist */}
      <div className="grid grid-cols-1 gap-2 md:grid-cols-2">
        {visible.map((w) => {
          const isDone = !!checked[w.id];
          const isSel = selected === w.id;
          return (
            <div
              key={w.id}
              onMouseEnter={() => setSelected(w.id)}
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
                    {w.from} → {w.to}
                  </span>
                  <span className="ml-auto shrink-0 rounded bg-slate-800 px-1.5 py-0.5 font-mono text-[10px] text-slate-300">
                    {w.rail}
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
