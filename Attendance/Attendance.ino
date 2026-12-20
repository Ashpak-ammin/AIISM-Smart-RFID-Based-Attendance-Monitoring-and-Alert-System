#include <SPI.h>
#include <MFRC522.h>
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

// Arduino Uno + RC522. Use 3.3 V power and appropriate logic-level shifting.
const byte SS_PIN = 10, RST_PIN = 9;
const byte GREEN_LED = 4, RED_LED = 5, BUZZER = 6;
MFRC522 reader(SS_PIN, RST_PIN);
LiquidCrystal_I2C lcd(0x27, 16, 2);

void setup() {
  Serial.begin(9600);
  pinMode(GREEN_LED, OUTPUT);
  pinMode(RED_LED, OUTPUT);
  pinMode(BUZZER, OUTPUT);
  SPI.begin();
  reader.PCD_Init();
  lcd.init();
  lcd.backlight();
  lcd.print("AIISM Attendance");
  delay(1200);
  lcd.clear();
  lcd.print("Scan your card");
}

void loop() {
  if (!reader.PICC_IsNewCardPresent() || !reader.PICC_ReadCardSerial()) return;
  // Send a hexadecimal card identifier to the local attendance dashboard.
  Serial.print("SCAN,");
  for (byte i = 0; i < reader.uid.size; i++) {
    if (reader.uid.uidByte[i] < 16) Serial.print('0');
    Serial.print(reader.uid.uidByte[i], HEX);
  }
  Serial.println();
  digitalWrite(GREEN_LED, HIGH);
  tone(BUZZER, 1000, 150);
  lcd.clear();
  lcd.print("Card scanned");
  lcd.setCursor(0, 1);
  lcd.print("Sent to dashboard");
  reader.PICC_HaltA();
  reader.PCD_StopCrypto1();
  delay(1200);
  digitalWrite(GREEN_LED, LOW);
  lcd.clear();
  lcd.print("Scan your card");
}
