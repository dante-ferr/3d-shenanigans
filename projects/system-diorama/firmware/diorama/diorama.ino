// System Diorama — ESP32-S3 DevKitC-1 Firmware (Arduino / PlatformIO)
// Hardware: off-the-shelf pre-soldered modules (zero soldering)
//   - ESP32-S3 DevKitC-1 (native USB-C at back wall)
//   - Front 2.0" ST7789 (320x240 landscape)
//   - LW 0.96" ST7735/ST7789 (80x160 portrait)
//   - TMC2209 StepStick carrier + 36 mm NEMA 14 pancake stepper (EN=HIGH when parked)
//   - Hall home sensor under Stop 1 (GPIO14, INPUT_PULLUP)
//   - Pre-wired 5 V WS2812B LED chain (10 workspace buildings + subtle ambient city glow)
//
// Compile locally with:
//   arduino-cli compile --fqbn esp32:esp32:esp32s3 projects/system-diorama/firmware/diorama

#include <Arduino.h>

constexpr int PIN_STEP = 4;
constexpr int PIN_DIR  = 5;
constexpr int PIN_EN   = 6;   // Active LOW; HIGH disables motor when parked (zero heat/noise)
constexpr int PIN_HALL = 14;  // Active LOW magnetic Hall trigger at Stop 1
constexpr int PIN_LEDS = 21;  // 1-wire WS2812B data

constexpr int NUM_STOPS = 10;
constexpr int STEPS_PER_LOOP = 1600; // 200 full steps * 8 microsteps (tune for 20T pulley & 208 mm belt)

int currentWs = 1;
int currentStep = 0;
int currentLoad = 35;

void moveCarOneWay(int targetWs) {
  int targetStep = ((targetWs - 1) * STEPS_PER_LOOP) / NUM_STOPS;
  int delta = (targetStep - currentStep + STEPS_PER_LOOP) % STEPS_PER_LOOP;
  if (delta == 0) return;

  digitalWrite(PIN_DIR, HIGH); // Circulate one way so car nose stays forward
  digitalWrite(PIN_EN, LOW);   // Enable TMC2209
  for (int i = 0; i < delta; i++) {
    digitalWrite(PIN_STEP, HIGH);
    delayMicroseconds(600);
    digitalWrite(PIN_STEP, LOW);
    delayMicroseconds(600);
  }
  digitalWrite(PIN_EN, HIGH);  // Disable TMC2209 when parked
  currentStep = targetStep;
}

void setup() {
  Serial.begin(115200);
  pinMode(PIN_STEP, OUTPUT);
  pinMode(PIN_DIR, OUTPUT);
  pinMode(PIN_EN, OUTPUT);
  digitalWrite(PIN_EN, HIGH);
  pinMode(PIN_HALL, INPUT_PULLUP);
  Serial.println("System Diorama firmware ready (commands: ws 1..10, load 0..100)");
}

void loop() {
  if (digitalRead(PIN_HALL) == LOW) {
    currentStep = 0;
    currentWs = 1;
    Serial.println("HOME: Stop 1");
    delay(250);
  }
  if (Serial.available()) {
    String cmd = Serial.readStringUntil('\n');
    cmd.trim();
    if (cmd.startsWith("ws ")) {
      int ws = constrain(cmd.substring(3).toInt(), 1, NUM_STOPS);
      moveCarOneWay(ws);
      currentWs = ws;
      Serial.printf("WS %d\n", currentWs);
    } else if (cmd.startsWith("load ")) {
      currentLoad = constrain(cmd.substring(5).toInt(), 0, 100);
      Serial.printf("LOAD %d%%\n", currentLoad);
    }
  }
}
