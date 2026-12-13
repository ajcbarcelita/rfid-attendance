# attendance-tap

A prototype for **room-level, face-to-face faculty attendance**. A professor taps their DLSU ID on a reader registered to a classroom, and the tap is checked against the class they are scheduled to teach in that room at that time.

It is an IoT elective project (ESP32) and a separate proof of concept beside the capstone, FACSY, which records attendance with QR codes and geofencing. It does not change FACSY. Its purpose is to show whether card-based attendance is feasible and affordable, since the university's main objection to RFID has been capital cost.

## Docs

| File | What it covers |
|---|---|
| [docs/PLAN.md](docs/PLAN.md) | Goal, background, scope, architecture, deployment options, milestones, open questions |
| [docs/DECISIONS.md](docs/DECISIONS.md) | Choices made so far and why |
| [docs/event-schema.md](docs/event-schema.md) | The tap event: the contract between readers and the backend |
| [docs/hardware.md](docs/hardware.md) | The card, reader options, parts list, wiring notes |
| [docs/evaluation.md](docs/evaluation.md) | What to measure: cost per room, reliability, offline behavior, security |
| [docs/workflow.md](docs/workflow.md) | Git branching and commit conventions |
| [docs/agents/ROUTING.md](docs/agents/ROUTING.md) | Which AI model handles which kind of task |
| [AGENTS.md](AGENTS.md) | Rules for AI coding agents working in the repo |

## Privacy

Only test cards from consenting volunteers are enrolled. No real faculty data, real card UIDs, or credentials belong in the repository.
