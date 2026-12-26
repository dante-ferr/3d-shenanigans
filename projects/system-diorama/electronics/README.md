# Electronics (Off-the-Shelf Modules + Local Simulator)

The diorama uses **100% pre-soldered off-the-shelf modules** ("the Arduino way", zero soldering) mounted in a **3D-printed snap-in tray** inside the left half of the hollow plinth (`x = 4..64`, `y = 6..74`).

## Unified local studio & circuit simulator (`make serve`)

Run the unified Next.js + TypeScript + React + Tailwind studio directly from `projects/system-diorama`:

```bash
make serve
```

Then open **`http://127.0.0.1:3000`** in your browser. It reads your real [layout.toml](../layout.toml) and combines:
- **3D Diorama & Plans:** Interactive WebGL 3D massing viewer + live `plan.svg` and `front.svg`.
- **Electronics & Motion Sim:** One-way car motion along the exact road centerline (`208.3 mm` loop), Hall homing at Stop 1, active-workspace building lighting, both live displays (front 2.0" `320×240` + LW portrait 0.96" `80×160`), and live off-the-shelf wiring signal states.
- **Hardware & BOM:** Interactive 3D hollow-plinth cutaway, 9 automated mechanical clearance checks, and the Brazil-friendly zero-solder BOM.

## Real ESP32-S3 firmware

The matching Arduino/ESP32-S3 sketch lives in [../firmware/diorama/diorama.ino](../firmware/diorama/diorama.ino). To compile and verify it locally with zero cloud tools:

```bash
sudo pacman -S arduino-cli
arduino-cli compile --fqbn esp32:esp32:esp32s3 projects/system-diorama/firmware/diorama
```

## Pinout (ESP32-S3 DevKitC-1)

| Signal | ESP32-S3 GPIO | Connects to |
| --- | --- | --- |
| USB Data | Native USB-C | Host PC / notebook (back wall) |
| Main LCD (`CS / DC / RST / MOSI / SCK`) | `10 / 8 / 9 / 11 / 12` | Front 2.0" display (8-bit 8080 or fast SPI) |
| LW Load Display (`SPI`) | `17 / 18 / ...` | Portrait 0.96" SPI IPS inside LW |
| Stepper (`STEP / DIR / EN`) | `4 / 5 / 6` | TMC2209 carrier (`EN = HIGH` disables motor when parked) |
| Hall Home Sensor | `14` | Pre-soldered Hall module under Stop 1 (`INPUT_PULLUP`) |
| City & Workspace LEDs | `21` | Pre-wired 5 V WS2812B chain (all 10 stops + ambient + fiber-optic lamps) |

## Off-the-shelf BOM (Brazil-friendly, zero soldering)

- **ESP32-S3 DevKitC-1** (pre-soldered pin headers)
- **TMC2209 StepStick + expansion/carrier board** (screw terminals for 12 V & motor, pin headers for `STEP`/`DIR`/`EN`/`UART`)
- **12 V → 5 V buck converter module** (with screw terminals)
- **Screw-terminal DC barrel jack adapter** + **12 V 1–2 A wall adapter** (enters from the back wall next to USB-C)
- **36 mm NEMA 14 pancake stepper (20 mm body)** + **20T GT2 pulley** + **208 mm GT2 closed-loop belt** + **8 × MR63ZZ (6 mm OD) flanged bearings**
- **Bare 2.0" ST7789 + bare 0.96" SPI IPS** + pre-soldered FPC breakout adapters
- **Hall effect sensor module** (pre-soldered 3-pin)
- **Pre-wired 5 V WS2812B LEDs** + **0.75–1.0 mm plastic optical fiber** for lampposts
- **DuPont jumper wires** (female-to-female / female-to-male)
