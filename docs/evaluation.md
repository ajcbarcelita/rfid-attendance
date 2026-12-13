# Evaluation plan

Fill in with real measurements. Record the date and source of every price.

## Cost per room

Starting points from Shopee listings seen in December 2026:

| Option | Parts and prices | Notes |
|---|---|---|
| ESP32 + RC522 node | RC522 kit 65 to 119 pesos, plus ESP32, wiring, power | |
| ESP32 + PN532 node | PN532 88 to 329 pesos (about 185 from an established seller), plus ESP32 | |
| USB keyboard-style reader on room PC | about 280 pesos | Confirm 13.56 MHz |
| USB PC/SC reader on room PC (ACR122U) | about 1,380 to 2,190 pesos | Cheaper listings may be clones |
| Commercial access-control reader | | |

## Reliability

- Read success rate over N taps for each reader, bare and through a wallet or ID holder.
- Effective range, and sensitivity to nearby metal.

## Offline behavior

- Cut the network mid-demo; confirm taps are queued, timestamped correctly, and synced without duplicates.
- Queue limits and what happens when the queue is full.
- Timestamp accuracy with NTP only versus with an RTC after a reboot offline.

## Matching

- Correct results for on-time, late, absent, and wrong-room cases.
- No false absences on holidays or suspensions.

## Security and failure cases

- Rapid repeated taps.
- Tap from an unregistered or revoked reader (rejected).
- Replay of a captured event (ignored by `event_id`).
- UID cloning demonstrated only on the author's own card, to show the limit of UID-only identification.
- Keyboard-style USB reader: typed numbers are indistinguishable from taps.

## Comparison of deployment options

Trust, setup effort, cost, and whether each option works without a room PC. See the table in `PLAN.md`.
