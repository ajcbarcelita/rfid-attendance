# Tap event schema (draft)

The contract between reader clients (ESP32 firmware, PC agent) and the backend. Change it only together with the code that uses it.

## Event

```json
{
  "event_id": "node-a-000123",
  "reader_id": "node-a",
  "reader_type": "esp32-rc522",
  "card_uid": "04A1B2C3",
  "tapped_at": "2026-12-07T08:15:30+08:00",
  "clock_source": "ntp",
  "queued": false
}
```

## Fields

| Field | Notes |
|---|---|
| `event_id` | Unique per reader: reader ID plus an increasing counter, or a UUID. Used to ignore duplicate uploads. |
| `reader_id` | A registered reader. The backend maps it to a room. |
| `reader_type` | For example `esp32-rc522`, `esp32-pn532`, `pcsc-agent`. Used in the evaluation. |
| `card_uid` | Canonical form: uppercase hex, no separators, fixed byte order. Converted at the client. |
| `tapped_at` | Time of the tap, with offset (+08:00). |
| `clock_source` | `ntp`, `rtc`, or `uncertain`. Lets the backend flag untrusted timestamps. |
| `queued` | True if the event was stored offline and synced later. |

The backend adds `received_at` when it stores the event.

## Rules

- Readers authenticate with their own credential; unknown or revoked readers are rejected.
- A duplicate `event_id` from the same reader is accepted idempotently and not stored twice.
- Taps with `clock_source: uncertain` are stored and flagged for review.
- The backend stores only what it needs. Raw UIDs never appear in logs, and are stored only as an HMAC (see `DECISIONS.md`).

## Open

- Transport: HTTPS POST, MQTT, or both.
- Exact UID byte order, and how USB-reader decimal output maps to it.
- Maximum accepted lateness for queued events.
