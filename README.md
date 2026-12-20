# AIISM Smart RFID Attendance

Sample implementation for the project showcase. This is a starting point, not the original team source code.

## Hardware
Arduino Uno, RC522, I2C 16x2 LCD, green LED and passive buzzer. Optional red LED is reserved in the sketch. The sensor in the reference diagram is not used by this example.

RC522 connections: SDA/SS to D10, SCK to D13, MOSI to D11, MISO to D12, RST to D9, GND to GND, VCC to 3.3 V. Use appropriate 3.3 V logic-level shifting for the reader. Connect green LED to D4 through a suitable resistor and buzzer to D6 using a driver if required. LCD SDA to A4, SCL to A5, VCC and GND as specified by its module.

## Arduino
Install the MFRC522 and LiquidCrystal_I2C libraries in Arduino IDE. Open Attendance/Attendance.ino and upload to the Uno. LCD address defaults to 0x27 and may need adjustment. Close Serial Monitor before starting the dashboard.

## Dashboard
Run `python dashboard.py --demo` for sample records. Open http://127.0.0.1:8000 .

For hardware, install pyserial with `python -m pip install pyserial`, then run `python dashboard.py --port COM3` using your Arduino port. The dashboard records each card once per day during a session and appends records to attendance.csv. The buzzer confirms a scan, while the dashboard records attendance. Card IDs are identifiers and do not establish a person's identity. Use sample cards for public demonstrations.

Hardware behavior needs verification on your actual setup.
