# Agent routing

Which model handles which task, and at what effort. Nothing enforces this; follow it when delegating, and edit it as the experiment teaches you something.

## Models

| Model | Provider | Effort setting | Role |
|---|---|---|---|
| Claude Opus 5.5 | Claude | `effort`: low … max | Lead. Plans, contracts, security, reviews, hard debugging. |
| Claude Sonnet 5.5 | Claude | `effort`: low … max | Main implementer for feature work. |
| Claude Haiku 5.5 | Claude | `effort`: low … max | Mechanical and lookup tasks. |
| DeepSeek V4.1 Flash | Mistral Vibe (Mistral-hosted) | `thinking`: off, low, high, max | Cheap bulk work and an independent second opinion from a different model family. |

Mistral Vibe `mode`: use `accept-edits` (the default). Never `auto-approve`; the agent can then run any command.

## Routing by task

Pick the first row that matches. Effort is the starting level; raise it one step if the first attempt misses.

| Task | Model | Effort |
|---|---|---|
| Changing `docs/event-schema.md`, the auth design, or the database design | Opus | high |
| Auth, sessions, reader credentials, replay/duplicate protection, TLS, input validation at trust boundaries | Opus | high (xhigh for the first version) |
| Reviewing any security-relevant diff, whoever wrote it | Opus | high |
| Planning a milestone or splitting it into tasks | Opus | high |
| Debugging that one cheaper attempt has already failed | Opus | xhigh (max only if xhigh fails) |
| Database migrations and models | Sonnet | high |
| Backend endpoints, services, and their tests | Sonnet | medium |
| Frontend views, state, and API clients | Sonnet | medium |
| Firmware: reader loop, offline queue, NTP/RTC, network client | Sonnet | high (hardware timing and memory limits) |
| PC/SC agent | Sonnet | medium |
| Extra test cases for code that already exists | DeepSeek Flash | low |
| Fake fixtures and seed data (clearly fake UIDs and names) | DeepSeek Flash | off |
| First drafts of docs and the evaluation write-up | DeepSeek Flash | high |
| Second-opinion review before merging (alongside, not instead of, Opus on security code) | DeepSeek Flash | high |
| Lint/format fixes, renames, dependency bumps, typo fixes | Haiku | low |
| Codebase search, summarizing CI logs or a diff | Haiku | low |
| Boilerplate that copies an existing pattern (another route, view, or test like one already there) | Haiku | medium |

## Escalation

- A task fails CI twice, or the agent asks the same question twice: move up one tier (Haiku → Sonnet → Opus; DeepSeek Flash → Sonnet).
- Work that turns out to touch a shared contract or security code moves to Opus mid-task.
- Never move down a tier on security code to save cost.

## Per-area handoff

| Area | May touch | Before handing off |
|---|---|---|
| Firmware | `firmware/` | Update `docs/event-schema.md` if the payload changes |
| Backend | `backend/` | Lint, type-check and tests pass; note schema changes |
| Frontend | `frontend/` | Lint, type-check and build pass; check against the API contract |
| PC agent | `agent/` (created when needed) | Same event schema |
| Docs and write-up | `docs/` | Author reviews before commit |

Fill in the check commands once the stack is chosen. Dev scripts such as the fake-tap sender live in `tools/`.

## Rules for every agent

- Read `AGENTS.md`, `docs/PLAN.md`, and `docs/event-schema.md` first.
- No secrets, real UIDs, or real faculty data in code, comments, prompts, or commits. This matters more for DeepSeek Flash: prompts go to Mistral's servers.
- Do not commit or push unless asked. Work on your own branch, never `main`; two agents never share a branch.
- Review security-relevant code (authentication, replay protection, input validation) yourself before relying on it.
- Record anything you learn about which model suits which task in the log below.

## Log

Add a dated line when a routing choice clearly worked or failed.

- 2026-12-13: Policy created. No results yet.
