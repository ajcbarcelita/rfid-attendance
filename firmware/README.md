# firmware

ESP32 reader node (RC522 first, PN532 optional). Reads a card UID and sends a tap event per `docs/event-schema.md`.

Wi-Fi and reader credentials go in a gitignored `secrets.h`; commit only `secrets.example.h`.
