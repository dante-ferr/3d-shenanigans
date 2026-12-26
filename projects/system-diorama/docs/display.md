# Display

Status: accepted, except the bus choice.

## Requirements

- Full RGB color, with no palette lock
- At least 60 Hz panel refresh
- Readable from the desk, on the long front side
- Fits the front wall of the 40 mm plinth

## Panel

Use a **2.0 inch IPS** panel with an **ST7789** controller:

- Resolution: 240 × 320, shown landscape as 320 × 240
- Color: 262K, RGB565 or RGB666
- Active area: 40.80 × 30.60 mm
- Typical module: about 51 × 36 mm
- Backlight: about 40–80 mA
- Mount: projecting from the front plinth wall, tilted 30° back from vertical
- Frame: 2 mm massing border. The artist decides the finished trim.
- Placement: frame at x 22 mm, derived pose in `cad/model.py`
- Side walls: 2 mm triangular cheeks follow the tilted panel. The right sidewalk still meets the frame

A civic screen on a back-left building made that building much taller than
the street. The plinth mount keeps the city scale and puts the panel where
you look from the chair. The panel projects from the wall. It is not carved
into the box.

## 60 Hz

The ST7789 panel refreshes at 60 Hz from its own frame memory. The host still
has to write pixels fast enough for 60 fps animation.

- 4-wire SPI on 240 × 320 often lands around 20–30 full frames per second.
- 8-bit 8080 parallel can write a full frame in about 10 ms, which leaves room
  for 60 fps.

Choose a 2.0 inch IPS module that exposes the **8-bit parallel** bus. Use SPI
only if later tests show the chosen board can sustain 60 fps with DMA.

Prefer bare glass with an FPC into the plinth. A breakout board with pin
headers is too thick for the tilted frame. That module choice is still a
proposal. See [hardware.md](hardware.md).

## Power

A 2.0 inch backlight is modest. The tighter limit is the combination of
backlight, MCU, motor peaks, load lantern, clock, and LEDs on a USB port.

- Keep USB for data.
- Add a dedicated 5 V input if the measured peak approaches the port budget.
- Desktop USB is Type-A on the Gigabyte B550M AORUS ELITE.
