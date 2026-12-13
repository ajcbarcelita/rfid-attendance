# Decisions

Grouped by topic. Each entry: what was chosen, what was set aside, and why. Add new entries with a date.

## Project

- **Separate from the capstone.** FACSY stays untouched; this is a proof of concept that supports a feasibility argument and can be cited as a recommendation.
- **Moved to a new repository (2026-12-13), docs only.** The first repository's code (a FastAPI and Vue scaffold, a login page, and a partial database design) was left behind. The stack will be chosen again here.

## Identification

- **Identify by card UID only.** The DLSU ID is MIFARE Classic 1K and its UID is readable without keys. Known weakness: a UID proves a card was tapped, not who held it, and UIDs can be cloned onto cheap "magic" cards. MIFARE Classic's own crypto is broken. These limits are part of the evaluation; a second factor is a stretch goal.
- **Do not store raw UIDs.** Store an HMAC-SHA256 of the UID with a server-side secret. Cards can still be looked up, but a leaked table is useless without the key. A plain hash is not enough: a 4-byte UID can be brute-forced.

## Hardware

- **RC522 first, PN532 optional.** The RC522 reads the UID, is the cheapest, and has the most ESP32 examples. A PN532 reads more card types and phone NFC; buy one for a side-by-side comparison if the budget allows.
- **Two ESP32 nodes to simulate two rooms or buildings,** instead of a real multi-room deployment.
- **Direct node-to-backend, no hub for now.** A Pi costs several times a node and adds a device to maintain. A hub with store-and-forward stays an optional layer for clusters such as library rooms.
- **Offline queue in the ESP32's flash** (LittleFS or NVS), not the AT24C32 EEPROM on RTC boards, which holds only about 4 KB (100 to 200 taps) and wears out.
- **RTC (DS3231) optional until offline queueing is built.** Without a trusted clock, offline timestamps cannot be trusted. Many DS3231 boards charge the coin cell: use a rechargeable LIR2032 or disable the charging circuit.
- **USB readers are a deployment option, not the elective build.** Keyboard-style readers can be faked by typing. PC/SC readers (ACS, e.g. ACR122U) are better but cost about 1,400 pesos and up, roughly 12 to 20 times an RC522. Not bought for now.

## Architecture

- **One backend, many reader types.** Any registered, authenticated reader can send taps; the event format is the shared contract.
- **Location comes from the reader, not GPS.** Each reader is bound to one room, so no geofencing or GIS extension is needed.
- **Schedule baseline adapted from FACSY.** Reuse its organization, place and schedule model (colleges, departments, campuses, buildings, rooms, terms, offerings, weekly meetings, dated class sessions), simplified, and drop its request workflows (F-01, Plantilla, leave, Zoom, QR).
- **No-class periods are modeled.** Without holidays and suspensions (which can be campus-specific or partial-day), every professor would show as absent on those days.
- **Matching rules live in code, constraints in the database.** Keys, foreign keys and checks protect the data; the matching rule is easier to change and test in code.

## Security

- **Dashboard login uses revocable server-side sessions, not JWT.** A random token in an HttpOnly cookie, with only its hash stored, so a session can be ended at any time. CSRF handled with a SameSite cookie plus a required custom header on state-changing requests.
- **Readers authenticate individually.** A tap from an unknown or revoked reader is rejected, whatever the transport.
- **Minimal personal data.** Store only what attendance needs: ID number, email, name, department. No phone, address or birthday.
