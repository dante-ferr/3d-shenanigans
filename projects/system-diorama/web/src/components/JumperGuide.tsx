"use client";

import { useState } from "react";
import { Check, Cable, ShieldCheck } from "lucide-react";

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
  // Single 5V USB power rail (no 12V, no buck converter!)
  { id: "p1", group: "Power", from: "ESP32 VIN (5V)", to: "Mini Breadboard 5V Bus", colorName: "Red", hex: "#ef4444", rail: "5 V", note: "Single USB cable powers ESP32, ULN2003 (5V), WS2812B LEDs, and Hall KY-003 via the mini breadboard.", x1: 235, y1: 72, x2: 50, y2: 195 },
  { id: "p2", group: "Power", from: "ESP32 GND", to: "Mini Breadboard GND Bus", colorName: "Black", hex: "#64748b", rail: "GND", note: "Common ground: tie ESP32, ULN2003, both displays, Hall sensor, and LED strip GND together on the mini breadboard.", x1: 235, y1: 102, x2: 50, y2: 222 },
  { id: "p3", group: "Power", from: "ESP32 3V3", to: "2.0\" ST7789 VCC & 0.96\" OLED VCC", colorName: "Yellow", hex: "#eab308", rail: "3.3 V", note: "Both displays run cleanly off the ESP32's onboard 3.3 V regulator (~85 mA total).", x1: 235, y1: 132, x2: 760, y2: 185 },

  // Motor (28BYJ-48 5V + ULN2003)
  { id: "m1", group: "Motor", from: "ESP32 GPIO 25/26/27/32", to: "ULN2003 IN1 / IN2 / IN3 / IN4", colorName: "Blue/Green", hex: "#3b82f6", rail: "3.3 V", note: "4 Female-to-Female DuPont jumpers. Firmware sets all 4 pins LOW when parked (0 mA, zero heat/noise).", x1: 420, y1: 102, x2: 535, y2: 102 },
  { id: "m2", group: "Motor", from: "Mini Breadboard 5V & GND", to: "ULN2003 5V (+) & GND (-)", colorName: "Red/Black", hex: "#f97316", rail: "5 V", note: "Powers the 5 V 28BYJ-48 coils directly from the 5 V bus (only ~200 mA during 1–2 s hops).", x1: 175, y1: 195, x2: 535, y2: 134 },
  { id: "m3", group: "Motor", from: "ULN2003 White 5-Pin Socket", to: "28BYJ-48 Pre-Wired Plug", colorName: "5-wire plug", hex: "#94a3b8", rail: "5 V Coil", note: "Snap the motor's factory white 5-pin plug straight into the ULN2003 board—keyed so it can't go in backwards.", x1: 705, y1: 112, x2: 760, y2: 112 },

  // Displays
  { id: "d1", group: "Displays", from: "ESP32 GPIO 5/16/17/18/23", to: "Front 2.0\" ST7789 (CS/DC/RST/SCK/MOSI)", colorName: "Cyan", hex: "#06b6d4", rail: "3.3 V SPI", note: "Standard ESP32 VSPI pins (SCK=18, MOSI=23, CS=5, DC=16, RST=17, BLK=3V3). Pre-soldered 8-pin header!", x1: 420, y1: 178, x2: 760, y2: 185 },
  { id: "d2", group: "Displays", from: "ESP32 GPIO 21 / 22", to: "LW 0.96\" OLED (SDA / SCL)", colorName: "Sky", hex: "#38bdf8", rail: "3.3 V I2C", note: "Only 4 wires total (VCC, GND, SDA=21, SCL=22) dropping down through LW's hollow shaft!", x1: 420, y1: 208, x2: 760, y2: 214 },

  // Sensors & LEDs
  { id: "s1", group: "Sensors & LEDs", from: "ESP32 GPIO 14", to: "Hall KY-003 S (OUT)", colorName: "Amber", hex: "#f59e0b", rail: "5 V / 3.3 V", note: "Uses internal INPUT_PULLUP. Triggers LOW when the bogie's magnet passes Stop 1.", x1: 420, y1: 248, x2: 760, y2: 332 },
  { id: "s2", group: "Sensors & LEDs", from: "ESP32 GPIO 13", to: "WS2812B LED Chain DIN", colorName: "Pink", hex: "#ec4899", rail: "5 V Data", note: "1-wire data for all 10 workspace buildings + subtle ambient glow (power strip from 5 V breadboard bus).", x1: 420, y1: 274, x2: 760, y2: 282 },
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
            Interactive Jumper Wiring Map — Budget 5 V Single-USB Build
          </h2>
          <p className="mt-0.5 text-xs text-slate-400">
            Hover or click any wire to highlight its exact pin-to-pin connection. Zero soldering, zero 12 V power supply.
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

      <div className="flex items-start gap-2.5 rounded-lg border border-emerald-500/30 bg-emerald-950/20 px-3 py-2 text-xs text-emerald-200">
        <ShieldCheck className="mt-0.5 h-4 w-4 shrink-0 text-emerald-400" />
        <span>
          <strong>Safe single-voltage 5 V build:</strong> Because the <code>28BYJ-48</code> runs on 5 V, there is{" "}
          <strong>no 12 V rail</strong> to accidentally fry your ESP32 or displays. Just plug one USB cable into the back wall and tie all{" "}
          <code>GND</code> pins together on the mini breadboard.
        </span>
      </div>

      <div className="overflow-x-auto rounded-lg border border-slate-800 bg-[#0d1117] p-2">
        <svg viewBox="0 0 1010 370" className="min-w-[780px] w-full">
          {/* Mini 170-pt Breadboard */}
          <rect x="20" y="165" width="155" height="92" rx="8" fill="#1e2430" stroke="#94a3b8" strokeWidth="1.5" />
          <text x="32" y="185" fill="#f8fafc" fontSize="12" fontWeight="bold">Mini 170-pt Bus</text>
          <circle cx="50" cy="195" r="5" fill="#ef4444" /><text x="62" y="199" fill="#fca5a5" fontSize="10">5V Rail</text>
          <circle cx="50" cy="222" r="5" fill="#64748b" /><text x="62" y="226" fill="#cbd5e1" fontSize="10">Common GND</text>
          <circle cx="175" cy="195" r="5" fill="#f97316" />

          {/* ESP32 DevKit V1 */}
          <rect x="235" y="34" width="185" height="270" rx="10" fill="#0f2d21" stroke="#34d399" strokeWidth="2" />
          <rect x="285" y="42" width="84" height="20" rx="3" fill="#94a3b8" />
          <text x="297" y="56" fill="#0f172a" fontSize="10" fontWeight="bold">USB 5V + Data</text>
          <text x="262" y="82" fill="#f8fafc" fontSize="13" fontWeight="bold">ESP32 DevKit V1</text>

          <circle cx="235" cy="72" r="5" fill="#ef4444" /><text x="245" y="76" fill="#fca5a5" fontSize="10">VIN (5V)</text>
          <circle cx="235" cy="102" r="5" fill="#64748b" /><text x="245" y="106" fill="#cbd5e1" fontSize="10">GND</text>
          <circle cx="235" cy="132" r="5" fill="#eab308" /><text x="245" y="136" fill="#fde047" fontSize="10">3V3</text>

          {[
            [102, "GPIO 25–32 (ULN)", "#3b82f6"],
            [178, "GPIO 5/16/17/18/23", "#06b6d4"],
            [208, "GPIO 21/22 (I2C)", "#38bdf8"],
            [248, "GPIO 14 (HALL)", "#f59e0b"],
            [274, "GPIO 13 (LEDS)", "#ec4899"],
          ].map(([y, lbl, col]) => (
            <g key={String(lbl)}>
              <circle cx="420" cy={Number(y)} r="5" fill={String(col)} />
              <text x="410" y={Number(y) + 4} fill="#e2e8f0" fontSize="10" textAnchor="end">{String(lbl)}</text>
            </g>
          ))}

          {/* ULN2003 Driver */}
          <rect x="535" y="68" width="170" height="90" rx="8" fill="#132238" stroke="#3b82f6" strokeWidth="1.5" />
          <text x="548" y="88" fill="#f8fafc" fontSize="12" fontWeight="bold">ULN2003 5V Driver</text>
          <circle cx="535" cy="102" r="5" fill="#3b82f6" /><text x="545" y="106" fill="#93c5fd" fontSize="10">IN1–IN4</text>
          <circle cx="535" cy="134" r="5" fill="#f97316" /><text x="545" y="138" fill="#fdba74" fontSize="10">5V / GND</text>
          <circle cx="705" cy="112" r="5" fill="#94a3b8" /><text x="695" y="116" fill="#cbd5e1" fontSize="10" textAnchor="end">5-pin JST</text>

          {/* Right-side peripherals */}
          <rect x="760" y="76" width="225" height="66" rx="8" fill="#1d222b" stroke="#94a3b8" />
          <text x="774" y="98" fill="#f8fafc" fontSize="12" fontWeight="bold">28BYJ-48 5V Stepper</text>
          <text x="774" y="118" fill="#94a3b8" fontSize="10">28×19 mm · 3D-printed 20T pulley</text>
          <circle cx="760" cy="112" r="5" fill="#94a3b8" />

          <rect x="760" y="156" width="225" height="78" rx="8" fill="#132135" stroke="#38bdf8" />
          <text x="774" y="176" fill="#f8fafc" fontSize="12" fontWeight="bold">Front 2.0&quot; + LW 0.96&quot; OLED</text>
          <text x="774" y="194" fill="#67e8f9" fontSize="10">Front: ST7789 SPI (pre-soldered)</text>
          <text x="774" y="214" fill="#7dd3fc" fontSize="10">LW: SSD1306 I2C (4 wires)</text>
          <circle cx="760" cy="185" r="5" fill="#06b6d4" />
          <circle cx="760" cy="214" r="5" fill="#38bdf8" />

          <rect x="760" y="248" width="225" height="54" rx="8" fill="#261b28" stroke="#ec4899" />
          <text x="774" y="268" fill="#f8fafc" fontSize="12" fontWeight="bold">City WS2812B 5V LEDs</text>
          <text x="774" y="287" fill="#f9a8d4" fontSize="10">5V from Bus · DIN ← GPIO 13</text>
          <circle cx="760" cy="282" r="5" fill="#ec4899" />

          <rect x="760" y="314" width="225" height="44" rx="8" fill="#242115" stroke="#f59e0b" />
          <text x="774" y="335" fill="#f8fafc" fontSize="12" fontWeight="bold">Hall KY-003 (Stop 1)</text>
          <text x="774" y="350" fill="#fcd34d" fontSize="10">S → GPIO 14 · 5V · GND</text>
          <circle cx="760" cy="332" r="5" fill="#f59e0b" />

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
