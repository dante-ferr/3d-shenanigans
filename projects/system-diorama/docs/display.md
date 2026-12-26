# Display

Status: proposal.

## Requirements

- Full RGB color, with no palette lock
- At least 60 Hz panel refresh
- Readable as a building wall on the long front side
- Fits a left-hand civic building on a 150 × 80 mm plinth

## Recommendation

Use a **2.0 inch IPS** panel with an **ST7789** controller:

- Resolution: 240 × 320
- Color: 262K, RGB565 or RGB666
- Active area: 30.60 × 40.80 mm
- Typical module: about 36 × 51 mm
- Backlight: about 40–80 mA

A 1.3 inch panel is small for a face and for later driver modes. A 2.0 inch
portrait panel reads as a window or a civic screen. The left building should
grow to about 44 mm wide and 62 mm tall.

## 60 Hz

The ST7789 panel refreshes at 60 Hz from its own frame memory. The host still
has to write pixels fast enough for 60 fps animation.

- 4-wire SPI on 240 × 320 often lands around 20–30 full frames per second.
- 8-bit 8080 parallel can write a full frame in about 10 ms, which leaves room
  for 60 fps.

Choose a 2.0 inch IPS module that exposes the **8-bit parallel** bus. Use SPI
only if later tests show the chosen board can sustain 60 fps with DMA.

## Power

A 2.0 inch backlight is modest. The tighter limit is the combination of
backlight, MCU, motor peaks, and LEDs on a USB port.

- Keep USB for data.
- Add a dedicated 5 V input if the measured peak approaches the port budget.
- Desktop USB is Type-A on the Gigabyte B550M AORUS ELITE.
