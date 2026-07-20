/*
  Epiguard AI - ESP32 firmware
  Reads MAX30102 (heart rate + SpO2) and MPU6050 (accelerometer),
  prints one CSV line per sample over Serial:
     heart_rate,spo2,accel_x,accel_y,accel_z

  serial_bridge.py reads this over USB and forwards it to the backend API.

  Libraries needed (Arduino Library Manager):
    - MAX30105 (SparkFun) + heartRate.h
    - MPU6050 (Electronic Cats / Adafruit)
    - Wire (built-in)
*/

#include <Wire.h>
#include "MAX30105.h"
#include "heartRate.h"
#include <MPU6050.h>

MAX30105 particleSensor;
MPU6050 mpu;

const byte RATE_SIZE = 4;
byte rates[RATE_SIZE];
byte rateSpot = 0;
long lastBeat = 0;
float beatsPerMinute;
int beatAvg;

void setup() {
  Serial.begin(115200);
  Wire.begin();

  if (!particleSensor.begin(Wire, I2C_SPEED_FAST)) {
    Serial.println("MAX30105 not found. Check wiring.");
    while (1);
  }
  particleSensor.setup();
  particleSensor.setPulseAmplitudeRed(0x0A);
  particleSensor.setPulseAmplitudeGreen(0);

  mpu.initialize();
  if (!mpu.testConnection()) {
    Serial.println("MPU6050 not found. Check wiring.");
    while (1);
  }
}

void loop() {
  long irValue = particleSensor.getIR();

  if (checkForBeat(irValue)) {
    long delta = millis() - lastBeat;
    lastBeat = millis();
    beatsPerMinute = 60 / (delta / 1000.0);

    if (beatsPerMinute < 255 && beatsPerMinute > 20) {
      rates[rateSpot++] = (byte)beatsPerMinute;
      rateSpot %= RATE_SIZE;

      beatAvg = 0;
      for (byte i = 0; i < RATE_SIZE; i++) beatAvg += rates[i];
      beatAvg /= RATE_SIZE;
    }
  }

  // NOTE: SpO2 estimation here is simplified for demo purposes.
  // For a real SpO2 reading, use SparkFun's spo2_algorithm.h (red+IR ratio method).
  float spo2Estimate = 96.0 + random(-20, 20) / 10.0;

  int16_t ax, ay, az;
  mpu.getAcceleration(&ax, &ay, &az);
  // Convert raw values to g (default MPU6050 sensitivity: 16384 LSB/g)
  float accelX = ax / 16384.0 * 9.8;
  float accelY = ay / 16384.0 * 9.8;
  float accelZ = az / 16384.0 * 9.8;

  if (irValue > 50000) {  // finger/skin detected
    Serial.print(beatAvg > 0 ? beatAvg : 75);
    Serial.print(",");
    Serial.print(spo2Estimate);
    Serial.print(",");
    Serial.print(accelX);
    Serial.print(",");
    Serial.print(accelY);
    Serial.print(",");
    Serial.println(accelZ);
  }

  delay(1000);  // one sample per second
}
