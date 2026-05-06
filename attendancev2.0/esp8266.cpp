#include <SPI.h>
#include <MFRC522.h>
#include <LiquidCrystal_I2C.h>

#define RST_PIN 0   // Reset pin for RFID reader
#define SS_PIN 2    // SDA (SS) pin for RFID reader (Using GPIO2 to avoid boot issues)

#define SWITCH_PIN 16  // Switch directly connected to GND
#define BUZZER 15      // Buzzer connected to GPIO15

LiquidCrystal_I2C lcd(0x27, 16, 2);
MFRC522 mfrc522(SS_PIN, RST_PIN);  // Create MFRC522 instance

void setup() {
  pinMode(SWITCH_PIN, INPUT);  // Switch without pull-up
  pinMode(BUZZER, OUTPUT);     // Buzzer as output

  Serial.begin(9600);  // Initialize serial communication
  SPI.begin();         // Initialize SPI bus
  mfrc522.PCD_Init();  // Initialize the RFID reader

  lcd.init();         // Initialize the LCD
  lcd.backlight();    // Turn on the backlight

  // Display startup message
  lcd.setCursor(0, 0);
  lcd.print("Welcome to");
  lcd.setCursor(0, 1);
  lcd.print("SKI");
  delay(2000);
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("Scan the tag");
}

void loop() {
  delay(234);  // Update RFID every 234ms

  // Read switch state (directly connected to GND)
  bool flag = digitalRead(SWITCH_PIN) == LOW ? 0 : 1;  // Inverted logic: LOW = pressed (1)

  String cardUID = "";

  // Check if a new card is present
  if (mfrc522.PICC_IsNewCardPresent() && mfrc522.PICC_ReadCardSerial()) {
    cardUID = "";
    for (byte i = 0; i < mfrc522.uid.size; i++) {
      cardUID += String(mfrc522.uid.uidByte[i], HEX);
      if (i != mfrc522.uid.size - 1) {
        cardUID += " ";
      }
    }

    // Display on LCD
    lcd.clear();
    lcd.setCursor(0, 0);
    lcd.print("Tag: ");
    lcd.setCursor(0, 1);
    lcd.print(cardUID);

    // Activate buzzer
    digitalWrite(BUZZER, HIGH);
    delay(1000);
    digitalWrite(BUZZER, LOW);
  }

  // Print RFID & Switch state in correct format
  Serial.print(cardUID + "," + String(flag) + '\n');

  // Display next scan message after a while
  lcd.clear();
  lcd.setCursor(0, 0);
  lcd.print("Scan next card");

  // Halt the card for the next scan
  mfrc522.PICC_HaltA();
}

