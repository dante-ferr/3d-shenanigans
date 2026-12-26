// System Diorama — Budget 5 V Single-USB ESP32 Firmware (Arduino / PlatformIO)
// Hardware: 100% pre-soldered off-the-shelf 5 V modules (zero soldering)
//   - Standard ESP32 DevKit (single USB 5 V + data at back wall)
//   - Front 2.0" ST7789 SPI IPS (320x240 landscape)
//   - LW 0.96" SSD1306 I2C OLED (128x64 portrait)
//   - 28BYJ-48 5 V geared stepper + ULN2003 driver (coils powered OFF when parked!)
//   - Hall 3144 home sensor under Stop 1 (GPIO14, INPUT_PULLUP)
//   - 5 V WS2812B LED chain (10 workspace buildings + subtle ambient city glow)

#include <Arduino.h>

constexpr int PIN_IN1  = 25;
constexpr int PIN_IN2  = 26;
constexpr int PIN_IN3  = 27;
constexpr int PIN_IN4  = 32;
constexpr int PIN_HALL = 14; // Active LOW magnetic Hall trigger at Stop 1
constexpr int PIN_LEDS = 13; // 1-wire WS2812B data

constexpr int NUM_STOPS = 10;
constexpr int HALFSTEPS_PER_LOOP = 4096; // 28BYJ-48 ~4096 half-steps per rev (tune to belt loop)

const uint8_t SEQ[8][4] = {
  {1, 0, 0, 0}, {1, 1, 0, 0}, {0, 1, 0, 0}, {0, 1, 1, 0},
  {0, 0, 1, 0}, {0, 0, 1, 1}, {0, 0, 0, 1}, {1, 0, 0, 1},
};

int currentWs = 1;
int currentStep = 0;
int seqIdx = 0;
int stopSteps[NUM_STOPS];

void releaseMotor() {
  // Power down all 4 coils when parked: 0 mA, zero heat, zero hum
  digitalWrite(PIN_IN1, LOW);
  digitalWrite(PIN_IN2, LOW);
  digitalWrite(PIN_IN3, LOW);
  digitalWrite(PIN_IN4, LOW);
}

void moveCarToStepOneWay(int targetStep) {
  targetStep = ((targetStep % HALFSTEPS_PER_LOOP) + HALFSTEPS_PER_LOOP) % HALFSTEPS_PER_LOOP;
  int delta = (targetStep - currentStep + HALFSTEPS_PER_LOOP) % HALFSTEPS_PER_LOOP;
  if (delta == 0) return;

  for (int i = 0; i < delta; i++) {
    seqIdx = (seqIdx + 1) % 8;
    digitalWrite(PIN_IN1, SEQ[seqIdx][0]);
    digitalWrite(PIN_IN2, SEQ[seqIdx][1]);
    digitalWrite(PIN_IN3, SEQ[seqIdx][2]);
    digitalWrite(PIN_IN4, SEQ[seqIdx][3]);
    delayMicroseconds(1100);
  }
  releaseMotor();
  currentStep = targetStep;
}

void moveCarOneWay(int targetWs) {
  moveCarToStepOneWay(stopSteps[targetWs - 1]);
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
  Serial.println("System Diorama 5V budget firmware ready (commands: ws 1..10, pos <step>, map <ws> <step>)");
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
    }
  }
}
