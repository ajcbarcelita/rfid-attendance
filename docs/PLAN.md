# Plan

## Goal

Record which professor tapped their DLSU ID, in which room, and when, then compare that against the class schedule: present, late, absent, or in the wrong room. Build it as a small proof of concept that:

- shows room-level presence, which FACSY's QR codes and geofencing cannot prove as strongly (indoor GPS is imprecise and location can be spoofed);
- runs beside FACSY without changing it;
- produces real cost and reliability numbers for a feasibility argument, since the university's objection to RFID is capital cost.

## Background

- **The card.** The DLSU ID is a MIFARE Classic 1K (ISO 14443-3A, 13.56 MHz). Its UID can be read without keys; the sector data is locked behind university keys and is not needed.
- **The university's position.** It has been hesitant about RFID because of capital expense, and prefers to pilot it at small scale elsewhere first (library room booking).
- **Existing readers.** DLSU already has ACS desktop readers at building entrances. They show building entry, not which room someone is in.
- **The capstone.** FACSY (QR + geofencing) already models the schedule: colleges, departments, rooms, terms, course offerings, weekly meetings and dated class sessions. That model can be reused as the baseline taps are checked against.

## How it works

```
[Reader node in room] --\
                         >--> [Backend] --> [Database] --> [Web dashboard]
[PC agent on room PC] --/
```

1. A reader registered to a room reads the card UID.
2. It sends a tap event (`event-schema.md`) to the backend, authenticating as that reader.
3. The backend maps reader to room and card to faculty member, and stores the tap.
4. A matching rule compares taps with expected class sessions: right faculty, right room, inside a time window around the start time.
5. The dashboard shows attendance, enrollment of cards and readers, and reader health.

Two kinds of reader client use the same API: the ESP32 node (the elective deliverable) and an optional PC/SC agent for room PCs (a deployment option).

## Scope for the term

1. **Core loop.** ESP32 + RC522 reads a UID and sends a tap; the backend logs it against an enrolled test faculty member and a registered room.
2. **Resilience.** Local queue on the node, unique event IDs, trusted timestamps (NTP plus an optional RTC), sync after reconnect.
3. **Schedule baseline and matching.** Terms, offerings, a simplified Plantilla (faculty teaching assignments entered directly), weekly meetings and dated class sessions; the rule that turns taps into attendance results. No-class days (holidays, suspensions) must not count as absences.
4. **Web app.** Card and reader enrollment, attendance log with filters, reader health (last seen, queue size), login.
5. **Security basics.** Per-reader credentials, TLS, replay and duplicate protection, revocable dashboard sessions, minimal personal data, role-based visibility (Chair sees a department, Dean a college).
6. **Evaluation.** Cost per room, read reliability, offline behavior, failure cases (`evaluation.md`).

## Stretch

- PN532 compared side by side with the RC522.
- A second factor (PIN or phone confirmation) to address buddy punching.
- A local hub per building cluster with store-and-forward.
- A PC/SC agent as a second client, for rooms with PCs.
- A building-entry signal from the existing entrance readers as supporting evidence.

## Out of scope

- Any change to the FACSY codebase.
- FACSY's request workflows (F-01, leave, Zoom, QR) and the Plantilla's full transaction flow.
- Real faculty data or real card UIDs.
- Cracking or cloning anyone else's card, or the university's sector keys.

## Deployment options

How taps could reach the system if this were deployed. The prototype builds option 3; the write-up compares all of them.

| # | Option | Cost per room | Trust | Setup effort | Needs a room PC |
|---|---|---|---|---|---|
| 1 | USB keyboard-style reader on the room PC | Lowest | Low: typed numbers look like taps; input goes to whatever window has focus | Low | Yes |
| 2 | USB PC/SC reader (ACS family) with a small agent on the PC | Low to medium | Medium | Medium: software on managed PCs | Yes |
| 3 | Standalone ESP32 + reader at the door | Low | High: own credential and offline queue | Medium: mounting, power, Wi-Fi | No |
| 4 | ESP32 + reader powered over USB by the PC | Low | Medium to high | Medium | Yes |
| 5 | Hub per building or hallway (e.g. a Pi) with store-and-forward | Medium | High | High | No |
| 6 | Commercial networked access-control readers | High | Highest | Low for us, high for IT | No |
| 7 | Data from the existing entrance readers | Lowest hardware cost | Depends on the system; building-level only | Needs university approval | No |

A proposal can be staged: a low-cost option (1 or 2), a trustworthy option (3 or 4, which the prototype proves), and an institutional option (6 or 7). A layered design is also possible: building entry (7) plus room tap plus FACSY's existing method, where a room tap with no building entry that day gets flagged.

## Milestones

1. Parts arrive; a "read UID, print to serial" sketch works.
2. A tap event goes from the ESP32 to a stub endpoint.
3. Backend stores taps; reader and card registration works.
4. Offline queue, trusted timestamps, idempotent sync, shown by cutting the network mid-demo.
5. Schedule baseline and matching produce attendance results.
6. Dashboard and enrollment UI.
7. Security pass and evaluation write-up.

Before hardware arrives, a script that sends fake taps (bursts, duplicates, backdated offline events) lets the backend and matching be built and tested.

## Open questions

- The elective's hardware list and rules, including AI-use disclosure.
- Stack for firmware (backend and frontend are decided; see `DECISIONS.md`).
- Whether DLSU room PCs are locked down or reset on reboot (decides options 1, 2 and 4).
- Who owns the entrance-reader system and whether it can share data (option 7).
- What hardware the library room-booking pilot uses.
- Transport for taps: HTTPS, MQTT, or both.
