#include <QMC5883LCompass.h>
#include "TCA9548.h"
#include <TinyGPSPlus.h>
#include <SoftwareSerial.h>

static const int MultiplexerAddress = 0x77;
static const int MultiplexerResetPin = A6;
static const int HumidityPin = 2;
static const int PPSPin = 3;
static const int RXPin = A1, TXPin = A0;
static const uint32_t GPSBaud = 9600;

QMC5883LCompass compass;
TCA9548 MP(MultiplexerAddress);
TinyGPSPlus gps;
SoftwareSerial ss(RXPin, TXPin);

unsigned long latestSecondTime = 0;
unsigned long gpsDataTime = 0;
unsigned long gpsDataSecond = 0;
unsigned long lastPrinted = 0;

void onPPSRising() {
  latestSecondTime = millis();
}

void setup() {
  Serial.begin(115200);
  ss.begin(GPSBaud);

  Wire.begin();
  delay(100);

  // Multiplexer
  pinMode(MultiplexerResetPin, OUTPUT);

  // GPS
  pinMode(PPSPin, INPUT);
  attachInterrupt(digitalPinToInterrupt(PPSPin), onPPSRising, RISING);

  // Initialize Magnetometers
  for (int i = 0; i < 3; i++) {
    MP.selectChannel(i);
    compass.init();
  }
}

void loop() {
  bool first = true;
  while (ss.available() > 0) {
    if (gps.encode(ss.read())) {
      if (first) {
        gpsDataTime = millis();
        gpsDataSecond = latestSecondTime;
      }
      first = false;
    }
  }

  if (lastPrinted != latestSecondTime) {
    lastPrinted = latestSecondTime;
    displayInfo();

    /*for (int i = 0; i < 3; i++) {
      MP.selectChannel(i);
      compass.read();

      Serial.print("Channel ");
      Serial.print(i);
      Serial.print(": X: ");
      Serial.print(compass.getX());
      Serial.print(" Y: ");
      Serial.print(compass.getY());
      Serial.print(" Z: ");
      Serial.print(compass.getZ());
      Serial.println();
    }*/
  }
}

void displayInfo() {
  Serial.print(F("Location: "));
  if (gps.location.isValid()) {
    Serial.print(gps.location.lat(), 6);
    Serial.print(F(","));
    Serial.print(gps.location.lng(), 6);
  } else {
    Serial.print(F("INVALID"));
  }

  Serial.print(F("  Date/Time: "));
  if (gps.date.isValid()) {
    Serial.print(gps.date.month());
    Serial.print(F("/"));
    Serial.print(gps.date.day());
    Serial.print(F("/"));
    Serial.print(gps.date.year());
  } else {
    Serial.print(F("INVALID"));
  }

  Serial.print(F(" "));
  if (gps.time.isValid()) {
    if (gps.time.hour() < 10) Serial.print(F("0"));
    Serial.print(gps.time.hour());
    Serial.print(F(":"));
    if (gps.time.minute() < 10) Serial.print(F("0"));
    Serial.print(gps.time.minute());
    Serial.print(F(":"));
    if (gps.time.second() < 10) Serial.print(F("0"));

    Serial.print(gps.time.second());
    Serial.print(F("."));
    if (gps.time.centisecond() < 10) Serial.print(F("0"));
    Serial.print(gps.time.centisecond());

    const unsigned long now = millis();
    Serial.println();
    Serial.println(now);
    Serial.println(gpsDataTime);
    Serial.println(gpsDataSecond);
    Serial.println(now - gpsDataSecond);
  } else {
    Serial.print(F("INVALID"));
  }

  Serial.println();
}
