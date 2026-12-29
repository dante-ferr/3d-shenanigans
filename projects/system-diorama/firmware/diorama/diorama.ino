// System Diorama — Budget 5 V Single-USB ESP32 Firmware (Arduino / PlatformIO)
// Hardware: 100% pre-soldered off-the-shelf 5 V modules
//   - Standard ESP32 DevKit V1 (single USB 5 V + data at back wall)
//   - Front 2.0" ST7789 SPI IPS (320x240 landscape)
//   - LW 0.96" SSD1306 I2C OLED (128x64 portrait)
//   - 28BYJ-48 5 V geared stepper + ULN2003 driver (coils powered OFF when parked!)
//   - Hall KY-003 home sensor under Stop 1 (GPIO14, INPUT_PULLUP)
//   - 22x 5050 WS2812B LED strip segments on GPIO13 (1-pass spatial sweep + 1 courtyard underpass)
//     with per-LED RGB control over USB serial and 250 mA firmware current cap.

#include <Arduino.h>
#if __has_include(<Adafruit_NeoPixel.h>)
  #include <Adafruit_NeoPixel.h>
  #define HAS_NEOPIXEL 1
#else
  #define HAS_NEOPIXEL 0
#endif

constexpr int PIN_IN1  = 25;
constexpr int PIN_IN2  = 26;
constexpr int PIN_IN3  = 27;
constexpr int PIN_IN4  = 32;
constexpr int PIN_HALL = 14; // Active LOW magnetic Hall trigger at Stop 1 (use 10k/15k divider on 5V KY-003 S!)
constexpr int PIN_LEDS = 13; // 1-wire WS2812B data (22 zones)

constexpr int NUM_STOPS = 10;
constexpr int NUM_LEDS  = 22;
constexpr int LED_MAX_MA = 250;          // Hard USB 5 V current ceiling for all 22 LEDs
// 200 mm (100T) GT2 belt / 20T pulley = 5.0 shaft revs; 28BYJ-48 gear ratio = 63.68395:1 -> 4075.77 * 5 = 20379 half-steps!
constexpr int HALFSTEPS_PER_LOOP = 20379;

#if HAS_NEOPIXEL
Adafruit_NeoPixel strip(NUM_LEDS, PIN_LEDS, NEO_GRB + NEO_KHZ800);
#endif

// Named LED zone indices — 1-pass spatial perimeter sweep (0..17) + 1 courtyard underpass (18..21)
// Shared-light zones: B1W2 (#3) lights Stop 2 + W2; 4 (#6) lights Stop 4 + W4; 7 (#12) lights Stop 7 + E7.
const char* const LED_NAMES[NUM_LEDS] = {
  "LW", "LE", "1", "B1W2", "3", "BR", "4", "5",
  "S5RF", "6", "APRON_E2", "APRON_E1", "7", "8", "W8",
  "B", "APRON_W", "10", "N9E9", "9", "MON", "T",
};
// Chain index for workspace stops 1..10 (Stop 2 shares B1W2 tray at index 3!)
const uint8_t STOP_LED_IDX[NUM_STOPS] = {
  2, 3, 4, 6, 7, 9, 12, 13, 19, 17,
};

struct Rgb { uint8_t r, g, b; };
Rgb ledBuf[NUM_LEDS];
uint8_t globalBright = 180;

const uint8_t SEQ[8][4] = {
  {1, 0, 0, 0}, {1, 1, 0, 0}, {0, 1, 0, 0}, {0, 1, 1, 0},
  {0, 0, 1, 0}, {0, 0, 1, 1}, {0, 0, 0, 1}, {1, 0, 0, 1},
};

int currentWs = 1;
int currentStep = 0;
int seqIdx = 0;
int stopSteps[NUM_STOPS];

int findLedIndex(const String& token) {
  for (int i = 0; i < NUM_LEDS; i++) {
    if (token.equalsIgnoreCase(LED_NAMES[i])) return i;
  }
  int idx = token.toInt();
  if (idx >= 0 && idx < NUM_LEDS && (idx != 0 || token == "0")) return idx;
  return -1;
}

void flushLeds() {
  // Software USB current limiter: scale brightness proportionally if requested RGBs exceed LED_MAX_MA.
  // In full build with FastLED: FastLED.setMaxPowerInVoltsAndMilliamps(5, LED_MAX_MA); FastLED.show();
  uint32_t estMa = NUM_LEDS; // ~1 mA quiescent per WS2812B
  for (int i = 0; i < NUM_LEDS; i++) {
    uint32_t sum = (uint32_t)ledBuf[i].r + ledBuf[i].g + ledBuf[i].b;
    estMa += (sum * globalBright * 20UL) / (255UL * 255UL);
  }
  uint8_t scale = globalBright;
  if (estMa > LED_MAX_MA) {
    scale = (uint8_t)((uint32_t)globalBright * LED_MAX_MA / estMa);
  }
#if HAS_NEOPIXEL
  strip.setBrightness(scale);
  for (int i = 0; i < NUM_LEDS; i++) {
    strip.setPixelColor(i, strip.Color(ledBuf[i].r, ledBuf[i].g, ledBuf[i].b));
  }
  strip.show();
#else
  (void)scale;
#endif
}

void applyDefaultAmbient(int activeWs) {
  for (int i = 0; i < NUM_LEDS; i++) {
    ledBuf[i] = Rgb{36, 30, 20}; // Subtle warm ambient on secondary buildings
  }
  for (int s = 0; s < NUM_STOPS; s++) {
    ledBuf[STOP_LED_IDX[s]] = (s == activeWs - 1) ? Rgb{255, 195, 70} : Rgb{48, 36, 18};
  }
  flushLeds();
}

void releaseMotor() {
  // Power down all 4 coils when parked: 0 mA, zero heat, zero hum
  digitalWrite(PIN_IN1, LOW);
  digitalWrite(PIN_IN2, LOW);
  digitalWrite(PIN_IN3, LOW);
  digitalWrite(PIN_IN4, LOW);
}

bool hallLatched = false;

void stepOnce() {
  seqIdx = (seqIdx + 1) % 8;
  digitalWrite(PIN_IN1, SEQ[seqIdx][0]);
  digitalWrite(PIN_IN2, SEQ[seqIdx][1]);
  digitalWrite(PIN_IN3, SEQ[seqIdx][2]);
  digitalWrite(PIN_IN4, SEQ[seqIdx][3]);
  delayMicroseconds(1100);
}

void homeCar() {
  // Advance up to 1.1 full loops until Hall sensor triggers LOW at Stop 1
  int maxSteps = (HALFSTEPS_PER_LOOP * 11) / 10;
  for (int i = 0; i < maxSteps; i++) {
    if (digitalRead(PIN_HALL) == LOW) {
      currentStep = 0;
      currentWs = 1;
      hallLatched = true;
      releaseMotor();
      Serial.println("HOME: Stop 1");
      return;
    }
    stepOnce();
  }
  releaseMotor();
  Serial.println("HOME: timeout");
}

void moveCarToStepOneWay(int targetStep) {
  targetStep = ((targetStep % HALFSTEPS_PER_LOOP) + HALFSTEPS_PER_LOOP) % HALFSTEPS_PER_LOOP;
  int delta = (targetStep - currentStep + HALFSTEPS_PER_LOOP) % HALFSTEPS_PER_LOOP;
  if (delta == 0) return;

  for (int i = 0; i < delta; i++) {
    stepOnce();
  }
  releaseMotor();
  currentStep = targetStep;
}

void moveCarOneWay(int targetWs) {
  moveCarToStepOneWay(stopSteps[targetWs - 1]);
}

static uint8_t hexByte(const String& s, int pos) {
  char buf[3] = { s[pos], s[pos + 1], '\0' };
  return (uint8_t)strtoul(buf, nullptr, 16);
}

void setup() {
  Serial.begin(115200);
  for (int i = 0; i < NUM_STOPS; i++) {
    stopSteps[i] = (i * HALFSTEPS_PER_LOOP) / NUM_STOPS;
  }
  pinMode(PIN_IN1, OUTPUT);
  pinMode(PIN_IN2, OUTPUT);
  pinMode(PIN_IN3, OUTPUT);
  pinMode(PIN_IN4, OUTPUT);
  releaseMotor();
  pinMode(PIN_HALL, INPUT_PULLUP);
#if HAS_NEOPIXEL
  strip.begin();
#endif
  applyDefaultAmbient(currentWs);
  Serial.println("System Diorama 5V firmware ready (home, ws, pos, map, led <id> <r> <g> <b>, all <r> <g> <b>, frame <hex>, bright <0..255>)");
}

void loop() {
  bool hallNow = (digitalRead(PIN_HALL) == LOW);
  if (hallNow && !hallLatched) {
    hallLatched = true;
    currentStep = 0;
    currentWs = 1;
    Serial.println("HOME: Stop 1");
  } else if (!hallNow) {
    hallLatched = false;
  }
  if (Serial.available()) {
    String cmd = Serial.readStringUntil('\n');
    cmd.trim();
    if (cmd == "home") {
      homeCar();
    } else if (cmd.startsWith("ws ")) {
      int ws = constrain(cmd.substring(3).toInt(), 1, NUM_STOPS);
      moveCarOneWay(ws);
      currentWs = ws;
      applyDefaultAmbient(currentWs);
      Serial.printf("WS %d @ %d\n", currentWs, currentStep);
    } else if (cmd.startsWith("pos ")) {
      int step = cmd.substring(4).toInt();
      moveCarToStepOneWay(step);
      Serial.printf("POS %d\n", currentStep);
    } else if (cmd.startsWith("map ")) {
      int sp = cmd.indexOf(' ', 4);
      if (sp > 0) {
        int ws = constrain(cmd.substring(4, sp).toInt(), 1, NUM_STOPS);
        int step = ((cmd.substring(sp + 1).toInt() % HALFSTEPS_PER_LOOP) + HALFSTEPS_PER_LOOP) % HALFSTEPS_PER_LOOP;
        stopSteps[ws - 1] = step;
        Serial.printf("MAP %d -> %d\n", ws, step);
      }
    } else if (cmd.startsWith("led ")) {
      // Mutate any individual stop or secondary zone: `led T 0 180 255` or `led 3 255 190 60`
      int s1 = cmd.indexOf(' ', 4);
      int s2 = (s1 > 0) ? cmd.indexOf(' ', s1 + 1) : -1;
      int s3 = (s2 > 0) ? cmd.indexOf(' ', s2 + 1) : -1;
      if (s1 > 0 && s2 > 0 && s3 > 0) {
        int idx = findLedIndex(cmd.substring(4, s1));
        if (idx >= 0) {
          ledBuf[idx] = Rgb{
            (uint8_t)constrain(cmd.substring(s1 + 1, s2).toInt(), 0, 255),
            (uint8_t)constrain(cmd.substring(s2 + 1, s3).toInt(), 0, 255),
            (uint8_t)constrain(cmd.substring(s3 + 1).toInt(), 0, 255),
          };
          flushLeds();
          Serial.printf("LED %s=%d,%d,%d\n", LED_NAMES[idx], ledBuf[idx].r, ledBuf[idx].g, ledBuf[idx].b);
        }
      }
    } else if (cmd.startsWith("all ")) {
      int s1 = cmd.indexOf(' ', 4);
      int s2 = (s1 > 0) ? cmd.indexOf(' ', s1 + 1) : -1;
      if (s1 > 0 && s2 > 0) {
        Rgb c{
          (uint8_t)constrain(cmd.substring(4, s1).toInt(), 0, 255),
          (uint8_t)constrain(cmd.substring(s1 + 1, s2).toInt(), 0, 255),
          (uint8_t)constrain(cmd.substring(s2 + 1).toInt(), 0, 255),
        };
        for (int i = 0; i < NUM_LEDS; i++) ledBuf[i] = c;
        flushLeds();
        Serial.printf("ALL=%d,%d,%d\n", c.r, c.g, c.b);
      }
    } else if (cmd.startsWith("frame ")) {
      // Bulk update all 21 zones in one USB packet: `frame <126 hex chars = 21 * RRGGBB>`
      String hex = cmd.substring(6);
      hex.trim();
      int count = min(NUM_LEDS, (int)(hex.length() / 6));
      for (int i = 0; i < count; i++) {
        ledBuf[i] = Rgb{ hexByte(hex, i * 6), hexByte(hex, i * 6 + 2), hexByte(hex, i * 6 + 4) };
      }
      flushLeds();
      Serial.printf("FRAME %d\n", count);
    } else if (cmd.startsWith("bright ")) {
      globalBright = (uint8_t)constrain(cmd.substring(7).toInt(), 0, 255);
      flushLeds();
      Serial.printf("BRIGHT %d\n", globalBright);
    }
  }
}
