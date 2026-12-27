export type HardwareGroup = "Power" | "Motor" | "Displays" | "Sensors & LEDs";

export type PinSide = "left" | "right" | "top" | "bottom";

export type RailKind = "5V" | "3V3" | "GND" | "SPI" | "I2C" | "MOTOR" | "GPIO" | "DATA";

export interface PinDef {
  id: string;
  label: string;
  side: PinSide;
  /** Offset index along the component side (in pin pitch units, starting at 0). */
  slot: number;
  rail?: RailKind;
  description?: string;
}

export interface BomSpec {
  part: string;
  spec: string;
  priceLabel: string;
}

export interface SchematicBox {
  x: number;
  y: number;
  w: number;
  h: number;
  subtitle: string;
  accent: string;
  fill: string;
  badge?: string;
  /** Vertical start offset for left/right pins (px from top of box). */
  pinStartY?: number;
  /** Vertical spacing between adjacent left/right pins (px). */
  pinPitch?: number;
  /** Horizontal start offset for top/bottom pins (px from left of box). */
  pinStartX?: number;
  /** Horizontal spacing between adjacent top/bottom pins (px). */
  pinPitchX?: number;
}

export interface HardwareComponentDef {
  /** Matches `meta.id` in `cad/diorama/hardware.py` when present in the 3D cutaway. */
  id: string;
  name: string;
  shortName: string;
  category: string;
  voltage?: string;
  /** Optional rough current notes for the power budget summary (only known/documented figures). */
  currentNote?: string;
  summary: string;
  bom?: BomSpec;
  schematic?: SchematicBox;
  pins?: PinDef[];
}

export interface HardwareConnection {
  id: string;
  group: HardwareGroup;
  rail: RailKind;
  railLabel: string;
  colorName: string;
  hex: string;
  wireType: string;
  from: { componentId: string; pinId: string };
  to: { componentId: string; pinId: string };
  note: string;
  /** Optional explicit bend X coordinate(s) for clean orthogonal routing. */
  routeX?: number[];
  /** Optional explicit bend Y coordinate(s) for clean orthogonal routing. */
  routeY?: number[];
}

/**
 * Single source of truth for the System Diorama Studio Hardware & BOM tab:
 * - Off-the-shelf BOM table (`bom`)
 * - Interactive Circuit Schematic Viewer (`schematic`, `pins`, `HARDWARE_CONNECTIONS`)
 * - Pin-by-Pin Jumper Checklist (`HARDWARE_CONNECTIONS`)
 * - Cross-highlighting with the 3D cutaway inspector (`id` matches `cad/diorama/hardware.py`)
 */
export const HARDWARE_COMPONENTS: HardwareComponentDef[] = [
  {
    id: "breadboard",
    name: "Mini Protoboard 170 pts + 60 Jumpers",
    shortName: "Mini 170-pt Bus",
    category: "Power",
    voltage: "5 V / GND",
    summary: "34.5 × 45 × 8.5 mm solderless power distribution bus (5 V & common GND) rotated 90° in the right plinth pocket.",
    bom: {
      part: "Mini Protoboard 170 pts + 60 Jumpers",
      spec: "34.5 × 45 mm rotated · M-M/M-F/F-F · FULL",
      priceLabel: "R$ 34,60",
    },
    schematic: {
      x: 34,
      y: 268,
      w: 162,
      h: 122,
      subtitle: "Power Distribution Bus",
      accent: "#f97316",
      fill: "#181e29",
      badge: "5V / GND",
      pinStartY: 56,
      pinPitch: 24,
    },
    pins: [
      { id: "5v_in", label: "5V IN", side: "right", slot: 0, rail: "5V", description: "From ESP32 VIN (USB 5 V)" },
      { id: "gnd_in", label: "GND IN", side: "right", slot: 1, rail: "GND", description: "From ESP32 GND" },
      { id: "5v_out", label: "5V BUS", side: "right", slot: 2, rail: "5V", description: "Feeds ULN2003, WS2812B & KY-003" },
    ],
  },
  {
    id: "esp32",
    name: "ESP32 DevKit V1 (30-pin)",
    shortName: "ESP32 DevKit V1",
    category: "MCU",
    voltage: "5 V USB / 3.3 V logic",
    currentNote: "Onboard 3.3 V regulator feeds both displays (~85 mA total)",
    summary: "55 × 28 × 13 mm pre-soldered 30-pin ESP32-WROOM-32. Single back-wall Micro-USB cable powers the whole 5 V build and carries telemetry.",
    bom: {
      part: "ESP32 DevKit V1 (pinos soldados)",
      spec: "55 × 28 × 13 mm · Bbacomercio FULL",
      priceLabel: "R$ 40,90",
    },
    schematic: {
      x: 274,
      y: 44,
      w: 196,
      h: 468,
      subtitle: "USB 5 V + Data (Back Wall)",
      accent: "#34d399",
      fill: "#0f261e",
      badge: "MCU",
      pinStartY: 66,
      pinPitch: 26,
    },
    pins: [
      // Left-side power pins
      { id: "vin", label: "VIN (5V)", side: "left", slot: 8, rail: "5V", description: "USB 5 V rail feed to breadboard" },
      { id: "gnd", label: "GND", side: "left", slot: 9, rail: "GND", description: "Common ground reference" },
      { id: "3v3", label: "3V3", side: "left", slot: 10, rail: "3V3", description: "Regulated 3.3 V rail for displays" },
      // Right-side motor pins
      { id: "gpio25", label: "GPIO 25", side: "right", slot: 0, rail: "MOTOR", description: "ULN2003 IN1" },
      { id: "gpio26", label: "GPIO 26", side: "right", slot: 1, rail: "MOTOR", description: "ULN2003 IN2" },
      { id: "gpio27", label: "GPIO 27", side: "right", slot: 2, rail: "MOTOR", description: "ULN2003 IN3" },
      { id: "gpio32", label: "GPIO 32", side: "right", slot: 3, rail: "MOTOR", description: "ULN2003 IN4" },
      // Right-side SPI display pins
      { id: "gpio5", label: "GPIO 5 (CS)", side: "right", slot: 5, rail: "SPI", description: "ST7789 Chip Select" },
      { id: "gpio16", label: "GPIO 16 (DC)", side: "right", slot: 6, rail: "SPI", description: "ST7789 Data/Command" },
      { id: "gpio17", label: "GPIO 17 (RST)", side: "right", slot: 7, rail: "SPI", description: "ST7789 Reset" },
      { id: "gpio18", label: "GPIO 18 (SCK)", side: "right", slot: 8, rail: "SPI", description: "ST7789 VSPI Clock" },
      { id: "gpio23", label: "GPIO 23 (MOSI)", side: "right", slot: 9, rail: "SPI", description: "ST7789 VSPI Data" },
      // Right-side I2C OLED pins
      { id: "gpio21", label: "GPIO 21 (SDA)", side: "right", slot: 11, rail: "I2C", description: "LW OLED I2C Data" },
      { id: "gpio22", label: "GPIO 22 (SCL)", side: "right", slot: 12, rail: "I2C", description: "LW OLED I2C Clock" },
      // Right-side sensor & LED pins
      { id: "gpio13", label: "GPIO 13 (DIN)", side: "right", slot: 13.8, rail: "DATA", description: "WS2812B 1-wire data" },
      { id: "gpio14", label: "GPIO 14 (HALL)", side: "right", slot: 15, rail: "GPIO", description: "KY-003 INPUT_PULLUP" },
    ],
  },
  {
    id: "uln2003",
    name: "ULN2003 5V Driver Board",
    shortName: "ULN2003 Driver",
    category: "Motor Driver",
    voltage: "5 V",
    currentNote: "~200 mA during 1–2 s hops · 0 mA parked",
    summary: "32 × 34.6 × 10 mm pre-soldered Darlington array included with the 28BYJ-48 stepper. All 4 inputs driven LOW when parked.",
    schematic: {
      x: 590,
      y: 38,
      w: 170,
      h: 174,
      subtitle: "5 V Darlington Array",
      accent: "#3b82f6",
      fill: "#112036",
      badge: "DRV",
      pinStartY: 50,
      pinPitch: 22,
    },
    pins: [
      { id: "in1", label: "IN1", side: "left", slot: 0, rail: "MOTOR" },
      { id: "in2", label: "IN2", side: "left", slot: 1, rail: "MOTOR" },
      { id: "in3", label: "IN3", side: "left", slot: 2, rail: "MOTOR" },
      { id: "in4", label: "IN4", side: "left", slot: 3, rail: "MOTOR" },
      { id: "vcc", label: "5V (+)", side: "left", slot: 4.5, rail: "5V" },
      { id: "gnd", label: "GND (-)", side: "left", slot: 5.5, rail: "GND" },
      { id: "jst", label: "5-PIN JST", side: "right", slot: 2, rail: "MOTOR", description: "Keyed white plug to 28BYJ-48" },
    ],
  },
  {
    id: "motor",
    name: "28BYJ-48 (5 V) + ULN2003 driver",
    shortName: "28BYJ-48 Stepper",
    category: "Drive",
    voltage: "5 V",
    currentNote: "~200 mA peak moving · 0 mA parked",
    summary: "28 mm Ø × 19 mm geared stepper with 8 mm offset shaft, 42 mm ears, and keyed 5-pin white JST harness.",
    bom: {
      part: "28BYJ-48 (5 V) + ULN2003 driver",
      spec: "28 × 19 mm + 8 mm offset shaft + 42 mm ears",
      priceLabel: "R$ 20,99 – 26,00",
    },
    schematic: {
      x: 842,
      y: 52,
      w: 174,
      h: 98,
      subtitle: "5 V Geared · 20T Pulley",
      accent: "#94a3b8",
      fill: "#1b2029",
      badge: "MTR",
      pinStartY: 56,
      pinPitch: 22,
    },
    pins: [
      { id: "plug", label: "5-WIRE PLUG", side: "left", slot: 0, rail: "MOTOR", description: "4 coil phases + 5 V common" },
    ],
  },
  {
    id: "lcd_front",
    name: 'Front 2.0" ST7789 IPS (240×320 SPI)',
    shortName: 'Front 2.0" ST7789',
    category: "Display",
    voltage: "3.3 V",
    summary: "51 × 35 mm landscape IPS display with pre-soldered 8-pin rear header entering the front plinth wall slot.",
    bom: {
      part: 'Front 2.0" ST7789 IPS (240×320 SPI)',
      spec: "51 × 35 mm · pre-soldered 8-pin rear header",
      priceLabel: "R$ 72,00",
    },
    schematic: {
      x: 822,
      y: 176,
      w: 194,
      h: 192,
      subtitle: "240×320 IPS · SPI",
      accent: "#06b6d4",
      fill: "#102330",
      badge: "TFT",
      pinStartY: 44,
      pinPitch: 21,
    },
    pins: [
      { id: "cs", label: "CS", side: "left", slot: 0, rail: "SPI" },
      { id: "dc", label: "DC", side: "left", slot: 1, rail: "SPI" },
      { id: "rst", label: "RST", side: "left", slot: 2, rail: "SPI" },
      { id: "sck", label: "SCK", side: "left", slot: 3, rail: "SPI" },
      { id: "mosi", label: "MOSI", side: "left", slot: 4, rail: "SPI" },
      { id: "vcc", label: "VCC / BLK", side: "left", slot: 5, rail: "3V3", description: "Both VCC and BLK tied to 3V3" },
      { id: "gnd", label: "GND", side: "left", slot: 6, rail: "GND", description: "Return to common GND bus" },
    ],
  },
  {
    id: "lcd_lw",
    name: 'LW 0.96" OLED (128×64 I2C, Branco)',
    shortName: 'LW 0.96" OLED',
    category: "Display",
    voltage: "3.3 V",
    summary: "27 × 30 mm portrait SSD1306 OLED inside the LW building (31 × 26 × 34 mm). 4 I2C wires drop down into the plinth.",
    bom: {
      part: 'LW 0.96" OLED (128×64 I2C, Branco)',
      spec: "27 × 30 mm PCB inside 31 × 26 × 34 mm LW",
      priceLabel: "R$ 29,90",
    },
    schematic: {
      x: 822,
      y: 382,
      w: 194,
      h: 124,
      subtitle: "128×64 SSD1306 · I2C",
      accent: "#38bdf8",
      fill: "#102133",
      badge: "OLED",
      pinStartY: 44,
      pinPitch: 20,
    },
    pins: [
      { id: "sda", label: "SDA", side: "left", slot: 0, rail: "I2C" },
      { id: "scl", label: "SCL", side: "left", slot: 1, rail: "I2C" },
      { id: "vcc", label: "VCC", side: "left", slot: 2, rail: "3V3" },
      { id: "gnd", label: "GND", side: "left", slot: 3, rail: "GND", description: "Return to common GND bus" },
    ],
  },
  {
    id: "leds",
    name: "LED 5 mm WS2812B Difuso (24 Zones)",
    shortName: "WS2812B LED Chain",
    category: "Lighting",
    voltage: "5 V",
    currentNote: "Firmware-capped at 250 mA",
    summary: "24 individually addressable 5 mm diffused WS2812B LEDs: 10 workspace stops + 14 secondary building/apron zones on a single 1-wire data pin.",
    bom: {
      part: "LED 5 mm WS2812B Difuso (100 pcs FULL)",
      spec: "Or THEVIBEZ 50 cm ARGB strip (R$ 34,92 FULL)",
      priceLabel: "R$ 34,92 – 45,77",
    },
    schematic: {
      x: 590,
      y: 422,
      w: 170,
      h: 108,
      subtitle: "24 Zones · 1-Wire ARGB",
      accent: "#ec4899",
      fill: "#261829",
      badge: "LED",
      pinStartY: 46,
      pinPitch: 20,
    },
    pins: [
      { id: "din", label: "DIN", side: "left", slot: 0, rail: "DATA", description: "1-wire data in (DOUT chains to next LED; last DOUT left open)" },
      { id: "5v", label: "5V", side: "left", slot: 1, rail: "5V" },
      { id: "gnd", label: "GND", side: "left", slot: 2, rail: "GND", description: "Return to common GND bus (closes the 5 V circuit)" },
    ],
  },
  {
    id: "hall",
    name: "Sensor Hall KY-003 (3144)",
    shortName: "Hall KY-003 (Stop 1)",
    category: "Sensor",
    voltage: "5 V / 3.3 V",
    summary: "19 × 15 × 6 mm pre-soldered A3144 Hall module tucked under the plinth roof behind Stop 1. Pulls LOW when the bogie magnet passes.",
    bom: {
      part: "Sensor Hall KY-003 (3144)",
      spec: "19 × 15 × 6 mm pre-soldered 3-pin · FULL",
      priceLabel: "R$ 23,90",
    },
    schematic: {
      x: 590,
      y: 544,
      w: 170,
      h: 108,
      subtitle: "A3144 Homing · Stop 1",
      accent: "#f59e0b",
      fill: "#262113",
      badge: "SENS",
      pinStartY: 46,
      pinPitch: 20,
    },
    pins: [
      { id: "sig", label: "S (OUT)", side: "left", slot: 0, rail: "GPIO" },
      { id: "vcc", label: "5V", side: "left", slot: 1, rail: "5V" },
      { id: "gnd", label: "GND", side: "left", slot: 2, rail: "GND", description: "Return to common GND bus" },
    ],
  },
  {
    id: "belt",
    name: "200 mm GT2 Closed-Loop Belt",
    shortName: "GT2 200 mm Belt",
    category: "Drive",
    summary: "100-tooth 6 mm closed-loop GT2 belt. 20T pulley and 8 corner rollers are 3D-printed on the A1 mini.",
    bom: {
      part: "Correia GT2 fechada 200 mm (6 mm)",
      spec: "100T · pulley & 8 rollers 3D-printed (R$ 0)",
      priceLabel: "R$ 19,00",
    },
  },
  {
    id: "bogie",
    name: "2-Magnet Bogie & Vintage Car",
    shortName: "Neodymium Magnets",
    category: "Drive",
    summary: "Two opposing 4 × 2 mm N35 magnets in the bogie + two in the car lock position and forward heading through the road deck.",
    bom: {
      part: "Ímãs Neodímio 4×2 mm N35 (50 pcs)",
      spec: "2 in bogie + 2 in car (N/S locked, flush 2.05 mm pockets)",
      priceLabel: "R$ 22,00",
    },
  },
];

export const HARDWARE_CONNECTIONS: HardwareConnection[] = [
  // Power rails (single 5 V USB build)
  {
    id: "p_5v_bus",
    group: "Power",
    rail: "5V",
    railLabel: "5 V",
    colorName: "Red",
    hex: "#ef4444",
    wireType: "M-F DuPont",
    from: { componentId: "esp32", pinId: "vin" },
    to: { componentId: "breadboard", pinId: "5v_in" },
    note: "Single USB cable feeds 5 V from ESP32 VIN into the mini breadboard 5 V rail.",
  },
  {
    id: "p_gnd_bus",
    group: "Power",
    rail: "GND",
    railLabel: "GND",
    colorName: "Black",
    hex: "#64748b",
    wireType: "M-F DuPont",
    from: { componentId: "esp32", pinId: "gnd" },
    to: { componentId: "breadboard", pinId: "gnd_in" },
    note: "Common ground bus: tie ESP32, ULN2003, both displays, Hall sensor, and WS2812B GND together on the mini breadboard.",
  },
  {
    id: "p_3v3_tft",
    group: "Power",
    rail: "3V3",
    railLabel: "3.3 V",
    colorName: "Yellow",
    hex: "#eab308",
    wireType: "M-F DuPont (via breadboard 3.3 V strip)",
    from: { componentId: "esp32", pinId: "3v3" },
    to: { componentId: "lcd_front", pinId: "vcc" },
    routeX: [242, 242, 792, 792],
    routeY: [370, 560, 560, 332],
    note: "Split ESP32 3V3 onto a spare 5-hole strip on the mini breadboard, then feed Front 2.0\" ST7789 VCC + BLK.",
  },
  {
    id: "p_3v3_oled",
    group: "Power",
    rail: "3V3",
    railLabel: "3.3 V",
    colorName: "Yellow",
    hex: "#facc15",
    wireType: "M-F DuPont (via breadboard 3.3 V strip)",
    from: { componentId: "esp32", pinId: "3v3" },
    to: { componentId: "lcd_lw", pinId: "vcc" },
    routeX: [242, 242, 804, 804],
    routeY: [370, 560, 560, 464],
    note: "LW 0.96\" OLED feeds off the same spare 3.3 V breadboard strip (~85 mA total across both displays).",
  },
  {
    id: "p_5v_uln",
    group: "Power",
    rail: "5V",
    railLabel: "5 V",
    colorName: "Orange",
    hex: "#f97316",
    wireType: "M-F DuPont",
    from: { componentId: "breadboard", pinId: "5v_out" },
    to: { componentId: "uln2003", pinId: "vcc" },
    routeX: [222, 222, 548, 548],
    routeY: [372, 24, 24, 187],
    note: "5 V bus powers the 28BYJ-48 coils through ULN2003 (~200 mA during 1–2 s hops).",
  },
  {
    id: "p_gnd_uln",
    group: "Power",
    rail: "GND",
    railLabel: "GND",
    colorName: "Slate",
    hex: "#475569",
    wireType: "M-F DuPont",
    from: { componentId: "breadboard", pinId: "gnd_in" },
    to: { componentId: "uln2003", pinId: "gnd" },
    routeX: [212, 212, 560, 560],
    routeY: [348, 14, 14, 209],
    note: "Ground return from ULN2003 to the mini breadboard common GND bus.",
  },
  {
    id: "p_5v_leds",
    group: "Power",
    rail: "5V",
    railLabel: "5 V",
    colorName: "Orange",
    hex: "#fb923c",
    wireType: "M-F DuPont",
    from: { componentId: "breadboard", pinId: "5v_out" },
    to: { componentId: "leds", pinId: "5v" },
    routeX: [222, 222, 548, 548],
    routeY: [372, 656, 656, 488],
    note: "WS2812B 5 V power comes directly from the breadboard 5 V bus (firmware-capped at 250 mA).",
  },
  {
    id: "p_gnd_leds",
    group: "Power",
    rail: "GND",
    railLabel: "GND",
    colorName: "Slate",
    hex: "#64748b",
    wireType: "M-F DuPont",
    from: { componentId: "breadboard", pinId: "gnd_in" },
    to: { componentId: "leds", pinId: "gnd" },
    routeX: [212, 212, 560, 560],
    routeY: [348, 666, 666, 508],
    note: "Closes the WS2812B 5 V circuit back to the common GND bus. Each LED's 5 V & GND run in parallel; DOUT chains to the next DIN (last DOUT stays open).",
  },
  {
    id: "p_5v_hall",
    group: "Power",
    rail: "5V",
    railLabel: "5 V",
    colorName: "Orange",
    hex: "#fdba74",
    wireType: "M-F DuPont",
    from: { componentId: "breadboard", pinId: "5v_out" },
    to: { componentId: "hall", pinId: "vcc" },
    routeX: [222, 222, 548, 548],
    routeY: [372, 656, 656, 610],
    note: "Hall KY-003 5 V supply from the mini breadboard bus. IMPORTANT: add a 10 kΩ / 15 kΩ voltage divider on KY-003 S -> GPIO 14 so ESP32 never sees >3.3 V.",
  },
  {
    id: "p_gnd_hall",
    group: "Power",
    rail: "GND",
    railLabel: "GND",
    colorName: "Slate",
    hex: "#64748b",
    wireType: "M-F DuPont",
    from: { componentId: "breadboard", pinId: "gnd_in" },
    to: { componentId: "hall", pinId: "gnd" },
    routeX: [212, 212, 560, 560],
    routeY: [348, 666, 666, 630],
    note: "Closes the Hall KY-003 circuit back to the common GND bus.",
  },
  {
    id: "p_gnd_tft",
    group: "Power",
    rail: "GND",
    railLabel: "GND",
    colorName: "Slate",
    hex: "#64748b",
    wireType: "M-F DuPont",
    from: { componentId: "breadboard", pinId: "gnd_in" },
    to: { componentId: "lcd_front", pinId: "gnd" },
    routeX: [212, 212, 812, 812],
    routeY: [348, 666, 666, 346],
    note: "Common GND return for the front 2.0\" ST7789 display.",
  },
  {
    id: "p_gnd_oled",
    group: "Power",
    rail: "GND",
    railLabel: "GND",
    colorName: "Slate",
    hex: "#64748b",
    wireType: "M-F DuPont",
    from: { componentId: "breadboard", pinId: "gnd_in" },
    to: { componentId: "lcd_lw", pinId: "gnd" },
    routeX: [212, 212, 812, 812],
    routeY: [348, 666, 666, 486],
    note: "Common GND return for the LW 0.96\" OLED.",
  },

  // Motor drive (28BYJ-48 + ULN2003)
  {
    id: "m_in1",
    group: "Motor",
    rail: "MOTOR",
    railLabel: "3.3 V",
    colorName: "Blue",
    hex: "#3b82f6",
    wireType: "F-F DuPont",
    from: { componentId: "esp32", pinId: "gpio25" },
    to: { componentId: "uln2003", pinId: "in1" },
    routeX: [516],
    note: "ULN2003 IN1. Firmware pulls all 4 motor pins LOW when parked (0 mA, zero heat/noise).",
  },
  {
    id: "m_in2",
    group: "Motor",
    rail: "MOTOR",
    railLabel: "3.3 V",
    colorName: "Blue",
    hex: "#60a5fa",
    wireType: "F-F DuPont",
    from: { componentId: "esp32", pinId: "gpio26" },
    to: { componentId: "uln2003", pinId: "in2" },
    routeX: [524],
    note: "ULN2003 IN2.",
  },
  {
    id: "m_in3",
    group: "Motor",
    rail: "MOTOR",
    railLabel: "3.3 V",
    colorName: "Blue",
    hex: "#2563eb",
    wireType: "F-F DuPont",
    from: { componentId: "esp32", pinId: "gpio27" },
    to: { componentId: "uln2003", pinId: "in3" },
    routeX: [532],
    note: "ULN2003 IN3.",
  },
  {
    id: "m_in4",
    group: "Motor",
    rail: "MOTOR",
    railLabel: "3.3 V",
    colorName: "Blue",
    hex: "#93c5fd",
    wireType: "F-F DuPont",
    from: { componentId: "esp32", pinId: "gpio32" },
    to: { componentId: "uln2003", pinId: "in4" },
    routeX: [540],
    note: "ULN2003 IN4.",
  },
  {
    id: "m_jst",
    group: "Motor",
    rail: "MOTOR",
    railLabel: "5 V Coil",
    colorName: "5-wire JST",
    hex: "#94a3b8",
    wireType: "5-pin JST",
    from: { componentId: "uln2003", pinId: "jst" },
    to: { componentId: "motor", pinId: "plug" },
    routeX: [800],
    note: "Keyed factory 5-pin white plug snaps straight from the 28BYJ-48 motor into the ULN2003 board.",
  },

  // Displays: Front 2.0" ST7789 (SPI)
  {
    id: "d_cs",
    group: "Displays",
    rail: "SPI",
    railLabel: "3.3 V SPI",
    colorName: "Cyan",
    hex: "#06b6d4",
    wireType: "F-F DuPont",
    from: { componentId: "esp32", pinId: "gpio5" },
    to: { componentId: "lcd_front", pinId: "cs" },
    routeX: [556],
    note: "Front ST7789 CS (VSPI Chip Select).",
  },
  {
    id: "d_dc",
    group: "Displays",
    rail: "SPI",
    railLabel: "3.3 V SPI",
    colorName: "Cyan",
    hex: "#22d3ee",
    wireType: "F-F DuPont",
    from: { componentId: "esp32", pinId: "gpio16" },
    to: { componentId: "lcd_front", pinId: "dc" },
    routeX: [564],
    note: "Front ST7789 DC (Data/Command).",
  },
  {
    id: "d_rst",
    group: "Displays",
    rail: "SPI",
    railLabel: "3.3 V SPI",
    colorName: "Cyan",
    hex: "#0891b2",
    wireType: "F-F DuPont",
    from: { componentId: "esp32", pinId: "gpio17" },
    to: { componentId: "lcd_front", pinId: "rst" },
    routeX: [572],
    note: "Front ST7789 RST (Hardware Reset).",
  },
  {
    id: "d_sck",
    group: "Displays",
    rail: "SPI",
    railLabel: "3.3 V SPI",
    colorName: "Teal",
    hex: "#14b8a6",
    wireType: "F-F DuPont",
    from: { componentId: "esp32", pinId: "gpio18" },
    to: { componentId: "lcd_front", pinId: "sck" },
    routeX: [580],
    note: "Front ST7789 SCK (VSPI Clock).",
  },
  {
    id: "d_mosi",
    group: "Displays",
    rail: "SPI",
    railLabel: "3.3 V SPI",
    colorName: "Teal",
    hex: "#2dd4bf",
    wireType: "F-F DuPont",
    from: { componentId: "esp32", pinId: "gpio23" },
    to: { componentId: "lcd_front", pinId: "mosi" },
    routeX: [588],
    note: "Front ST7789 MOSI (VSPI Data).",
  },

  // Displays: LW 0.96" OLED (I2C)
  {
    id: "d_sda",
    group: "Displays",
    rail: "I2C",
    railLabel: "3.3 V I2C",
    colorName: "Sky",
    hex: "#38bdf8",
    wireType: "F-F DuPont",
    from: { componentId: "esp32", pinId: "gpio21" },
    to: { componentId: "lcd_lw", pinId: "sda" },
    routeX: [508, 508, 782, 782],
    routeY: [396, 396, 396, 420],
    note: "LW 0.96\" OLED SDA dropping through LW's hollow shaft.",
  },
  {
    id: "d_scl",
    group: "Displays",
    rail: "I2C",
    railLabel: "3.3 V I2C",
    colorName: "Sky",
    hex: "#7dd3fc",
    wireType: "F-F DuPont",
    from: { componentId: "esp32", pinId: "gpio22" },
    to: { componentId: "lcd_lw", pinId: "scl" },
    routeX: [500, 500, 774, 774],
    routeY: [422, 404, 404, 442],
    note: "LW 0.96\" OLED SCL dropping through LW's hollow shaft.",
  },

  // Sensors & LEDs
  {
    id: "s_leds",
    group: "Sensors & LEDs",
    rail: "DATA",
    railLabel: "5 V Data",
    colorName: "Pink",
    hex: "#ec4899",
    wireType: "F-F DuPont",
    from: { componentId: "esp32", pinId: "gpio13" },
    to: { componentId: "leds", pinId: "din" },
    routeX: [524],
    note: "1-wire data to the 24-zone WS2812B LED chain (10 workspace stops + 14 secondary zones).",
  },
  {
    id: "s_hall",
    group: "Sensors & LEDs",
    rail: "GPIO",
    railLabel: "3.3 V Pull-up",
    colorName: "Amber",
    hex: "#f59e0b",
    wireType: "F-F DuPont",
    from: { componentId: "esp32", pinId: "gpio14" },
    to: { componentId: "hall", pinId: "sig" },
    routeX: [504],
    note: "Hall KY-003 output (INPUT_PULLUP). Triggers LOW when the bogie magnet passes Stop 1.",
  },
];

export const HARDWARE_GROUPS: readonly HardwareGroup[] = ["Power", "Motor", "Displays", "Sensors & LEDs"];

export const BOM_ITEMS: BomSpec[] = HARDWARE_COMPONENTS.filter(
  (c): c is HardwareComponentDef & { bom: BomSpec } => Boolean(c.bom),
).map((c) => c.bom);

export function getComponent(id: string): HardwareComponentDef | undefined {
  return HARDWARE_COMPONENTS.find((c) => c.id === id);
}

export function getPin(componentId: string, pinId: string): PinDef | undefined {
  return getComponent(componentId)?.pins?.find((p) => p.id === pinId);
}

export function getPinCoords(componentId: string, pinId: string): { x: number; y: number; side: PinSide } | null {
  const comp = getComponent(componentId);
  const box = comp?.schematic;
  const pin = comp?.pins?.find((p) => p.id === pinId);
  if (!box || !pin) return null;

  const pyStart = box.pinStartY ?? 48;
  const pPitch = box.pinPitch ?? 22;
  const pxStart = box.pinStartX ?? 32;
  const pPitchX = box.pinPitchX ?? 24;

  switch (pin.side) {
    case "left":
      return { x: box.x, y: box.y + pyStart + pin.slot * pPitch, side: "left" };
    case "right":
      return { x: box.x + box.w, y: box.y + pyStart + pin.slot * pPitch, side: "right" };
    case "top":
      return { x: box.x + pxStart + pin.slot * pPitchX, y: box.y, side: "top" };
    case "bottom":
      return { x: box.x + pxStart + pin.slot * pPitchX, y: box.y + box.h, side: "bottom" };
  }
}

export function formatConnectionEndpoints(conn: HardwareConnection): { from: string; to: string } {
  const fc = getComponent(conn.from.componentId);
  const fp = getPin(conn.from.componentId, conn.from.pinId);
  const tc = getComponent(conn.to.componentId);
  const tp = getPin(conn.to.componentId, conn.to.pinId);
  return {
    from: `${fc?.shortName ?? conn.from.componentId} ${fp?.label ?? conn.from.pinId}`,
    to: `${tc?.shortName ?? conn.to.componentId} ${tp?.label ?? conn.to.pinId}`,
  };
}
