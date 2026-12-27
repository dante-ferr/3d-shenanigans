# Electronics — Budget 5 V Single-USB Build (Mercado Livre Verified)

The diorama runs off **one single 5 V USB cable** entering from the back wall, using **100% pre-soldered off-the-shelf modules** (zero soldering) seated in a **3D-printed snap-in tray** inside the hollow plinth.

## Unified local studio (`make dev`)

From the repository root:

```bash
make dev
```

Open **`http://127.0.0.1:3000`** for the 3D diorama viewer, live 2D plans, interactive motion/electrical simulator, 3D hollow-plinth hover inspector, and pin-by-pin jumper checklist.

## Verified Zero-Soldering BOM (Mercado Livre Brasil — ~R$ 290–310, ~R$ 0 frete)

| Part | Verified Mercado Livre Link | Key Specs | Price (R$) |
| --- | --- | --- | --: |
| **ESP32 DevKit V1 (30-pin)** | [Bbacomercio FULL](https://www.mercadolivre.com.br/placa-wifi-e-bluetooth-esp32-doit-devkit-com-esp32-wroom-32/up/MLBU1359112583) | ESP32-WROOM-32, **pinos soldados**, `55 × 28 mm` | 40,90 |
| **28BYJ-48 (5 V) + ULN2003** | [ADENICIALIXANDREDASILVA](https://www.mercadolivre.com.br/motor-de-passo-28byj-48-5v-drive-uln2003-p-arduino/up/MLBU1442179928) *(alt: [R$ 20,99](https://www.mercadolivre.com.br/motor-de-passo-28byj-48-5v-drive-uln2003-p-arduino/p/MLB35857924))* | **5 V DC** geared stepper (`28 × 19 mm`) + pre-soldered ULN2003 (`34.6 × 32 mm`) | 26,00 |
| **Front 2.0" ST7789 IPS** | [ADENICIALIXANDREDASILVA](https://www.mercadolivre.com.br/display-tft-lcd-20-rgb-240x320-st7789v/p/MLB47087404) *(same seller as motor!)* | `240×320` SPI, `51 × 35 mm`, **8-pin pre-soldered** | 72,00 |
| **LW 0.96" OLED (Branco)** | [ARDUSHOP FULL](https://www.mercadolivre.com.br/display-oled-096-grafico-i2c-128x64-arduino-varias-cores/up/MLBU1454408622) *(select Cor: Branco; bicolor alt: [R$ 24,49](https://www.mercadolivre.com.br/display-oled-bbacomercio-096-i2c-ssd1306-azul-amarelo-arduino/p/MLB52660316))* | `128×64` I2C SSD1306, `30 × 27 mm`, **4-pin pre-soldered** | 29,90 |
| **Correia GT2 200 mm (6 mm)** | [NADIACOMPONENTES FULL](https://www.mercadolivre.com.br/correia-gt2-200mm-fechada-100-dentes-6mm-200-2gt-6/p/MLB2082340827) | `200-2GT-6` closed loop; pulley & corner guides 3D-printed (R$ 0) | 19,00 |
| **Sensor Hall KY-003 (3144)** | [ARDUINOECIA FULL](https://www.mercadolivre.com.br/sensor-hall-ky-003-keyes-para-arduino-e-raspberry-pi/p/MLB32625503) | 5 V, **3-pin pre-soldered** | 23,90 |
| **LEDs WS2812B 5 V** | [THEVIBEZ 50 cm ARGB FULL](https://www.mercadolivre.com.br/fita-led-argb-3-pinos-5v-placa-mae-gabinete-pc-gamer/up/MLBU1424119547) *(R$ 0 frete)* or [OFICINA INCOMUM 100× 5 mm Difuso FULL](https://www.mercadolivre.com.br/100-unidades-led-rgb-enderecavel-5mm-ws2812b-opaco-difuso/up/MLBU4179002033) *(R$ 45,77)* | ~30 LEDs + 3-pin lead (or 100× easy-solder 5 mm diffused LEDs for hollow building shafts) | 34,92 |
| **Ímãs Neodímio 4×2 mm (50 pcs)** | [Castejon Store FULL](https://www.mercadolivre.com.br/ima-neodimio-4x2-mm-n35-50-unidades/p/MLB36711008) | Axial N35 `4 × 2 mm` (flush `2.05 mm` pockets in car & bogie) | 22,00 |
| **Mini Protoboard 170 pts** | [Montimport FULL](https://www.mercadolivre.com.br/mini-protoboard-breadboard-170-pontos-furos-pinos-arduino/up/MLBU730490510) | `45 × 34.5 × 8.5 mm` solderless power bus | 10,90 |
| **Kit 60 Jumpers DuPont** | [W M COMPONENTES FULL](https://www.mercadolivre.com.br/kit-jumper-20cm-60-pecas-mxf-mxm-fxf-arduino-cabinho-wire/up/MLBU1089452647) | 20× M-M + 20× M-F + 20× F-F (20 cm) | 23,70 |

**Total (Max-FULL / ~R$ 0 frete, solid-white OLED):** **R$ 309,65** *(down to **R$ 285,45** with budget alternatives)*.

## Pinout (ESP32 DevKit V1)

| Signal | ESP32 GPIO | Connects to |
| --- | --- | --- |
| USB 5 V + Data | Back-wall USB | Host PC / notebook (single cable) |
| Front 2.0" ST7789 (`CS / DC / RST / SCK / MOSI`) | `5 / 16 / 17 / 18 / 23` | Front 2.0" IPS SPI header |
| LW 0.96" OLED (`SDA / SCL`) | `21 / 22` | Portrait 0.96" I2C OLED inside LW |
| Stepper (`IN1 / IN2 / IN3 / IN4`) | `25 / 26 / 27 / 32` | ULN2003 driver (all LOW when parked = 0 mA) |
| Hall Home Sensor (`S`) | `14` | KY-003 under Stop 1 (`INPUT_PULLUP`; use `10 kΩ / 15 kΩ` voltage divider on 5 V KY-003 `S`!) |
| City & Workspace LEDs (`DIN`) | `13` | WS2812B 5 V strip (10 stops + ambient + fiber-optic lamps) |
