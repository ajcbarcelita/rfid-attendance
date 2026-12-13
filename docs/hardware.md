# Hardware notes

## The card

DLSU ID checked with NFC Tools on a phone: ISO 14443-3A, NXP MIFARE Classic 1K (ATQA 0x0004, SAK 0x08), 1 KB in 16 sectors. Readable by RC522, PN532 and PC/SC readers. The UID is read without keys. Do not record real UIDs in the repository.

## Reader options

| Reader | Band | Connects to | Notes |
|---|---|---|---|
| RC522 (MFRC522) | 13.56 MHz | ESP32 over SPI, 3.3 V | Cheapest; MIFARE Classic, Ultralight, NTAG; range about 2 to 4 cm |
| PN532 | 13.56 MHz | ESP32 over SPI, I2C or UART | More card types (DESFire UID, FeliCa, Type B), reads phone NFC; check the mode switches; counterfeits are common |
| USB keyboard-style reader | 13.56 MHz or 125 kHz | PC | Types the card number like a keyboard; check the band, many read only one; may output decimal or reversed bytes |
| USB PC/SC reader (ACS, e.g. ACR122U) | 13.56 MHz | PC, through a driver | Same family as DLSU's entrance readers; needs a small program on the PC; browsers cannot talk to it directly |
| 125 kHz readers (e.g. RDM6300) | 125 kHz | | Cannot read the DLSU ID |

A reader only works with its band. Metal behind or near a reader detunes it; mount readers on non-metal surfaces and test through a wallet or ID holder.

## Parts for the first stage

| Item | Qty | Search term | Notes |
|---|---|---|---|
| ESP32 dev board | 2 | `ESP32 DevKit V1 30pin` | Two nodes simulate two rooms; check micro-USB vs USB-C |
| RC522 kit | 2 | `RC522 RFID module kit` | Usually includes a test card and keyfob; header pins often unsoldered |
| PN532 module | 1 | `PN532 NFC RFID module V3` | Optional comparison; prefer sellers with many sales |
| Jumper wires | 1 pack | `jumper wire dupont male female` | |
| Breadboard | 2 | `breadboard 830 points` | |
| Buzzer and LEDs | 1 each | `active buzzer module 3.3V`, `LED 5mm assorted` | Feedback: logged, rejected, queued offline |
| USB cables, 5 V adapter or power bank | as needed | | |

Later, if needed: `DS3231 RTC module` (rechargeable LIR2032, or disable the charging circuit), `MIFARE Classic 1K blank card` for extra test cards.

Not bought for now: `ACR122U NFC reader` (about 1,400 pesos and up), only for testing a PC/SC agent.

Check the elective's hardware list before buying; the course may supply boards or readers.

## Wiring and assembly

- Power the RC522 from the ESP32's 3.3 V pin, not 5 V.
- Pin mapping to be filled in once the boards arrive.
- Reader kits often ship with loose header pins: solder them, buy a pre-soldered listing, or ask the seller. Loose connections cause flaky reads that look like software bugs.
