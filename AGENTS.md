# AGENTS.md

Instructions for AI coding agents working in this repository. Read `docs/PLAN.md` before starting work, and `docs/event-schema.md` before touching anything that sends or receives tap events.

## Project

A room-level faculty attendance prototype. Reader nodes (ESP32 with an RC522 or PN532) read the UID of a MIFARE Classic 1K card and send a tap event to a shared backend, which checks it against the class schedule. An optional PC/SC agent on room PCs is a second client of the same API. Details are in `docs/PLAN.md`.

## Hard rules

- Never commit credentials, Wi-Fi passwords, API keys, or tokens. Keep them in gitignored local config, with a committed `.example` version.
- Never commit or paste real card UIDs or real faculty data. Use clearly fake test values.
- Do not attack, clone, or probe cards or networks that are not the user's own.
- Do not commit or push unless the user asks.
- Never work directly on `main`. Use a branch named per `docs/workflow.md`, one branch per task, and leave merging to the user.
- Keep changes inside the area your task belongs to (see `docs/agents/ROUTING.md`).

## Shared contract

The tap event format in `docs/event-schema.md` is the contract between firmware, the PC agent, and the backend. If you change it, update the doc in the same change and say so in your summary.

## Conventions

- Canonical UID form: uppercase hex, no separators, fixed byte order. Convert at the client, not the backend.
- Every event has a unique `event_id`, so retries and offline syncs are idempotent.
- Readers must be registered and authenticated; taps from unknown readers are rejected.
- Prefer small, reviewable changes. Explain security-relevant code (authentication, replay protection, input validation) in comments or the summary.
- Record notable choices in `docs/DECISIONS.md`.
