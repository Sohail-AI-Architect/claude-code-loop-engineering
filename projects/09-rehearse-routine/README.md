# Project 9: Rehearse Routine

![Type](https://img.shields.io/badge/Type-Docs%20%2F%20Workflow%20Drill-0f766e)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![CI](https://github.com/Sohail-AI-Architect/project-9-rehearse-routine/actions/workflows/ci.yml/badge.svg)
![Focus](https://img.shields.io/badge/Focus-A5%20Rehearsal-orange)

A GitHub Actions drill that rehearses a routine's two-run pattern (Concepts A1, A3, A5) and proves the A5 lesson from an unexpected angle: two RED runs can have completely different root causes, so the status color never tells the whole story.

## What This Solves

Automation status badges are tempting to trust, but "green" or "red" alone hides what actually happened. This project rehearses a workflow before committing to a real schedule, then uses the run transcripts to show why observability matters more than status color.

## Architecture

```mermaid
flowchart LR
    A[workflow_dispatch\nmanual rehearsal run] --> B[GitHub Actions job]
    B --> C{OIDC / permission gate}
    C -- missing id-token: write --> D[Run 1: RED\ninfrastructure failure]
    C -- permission fixed --> E{Anthropic auth gate}
    E -- credential wall --> F[Run 2: RED\nauth failure before task]
    E -- authenticated --> G[Claude summarizes\nyesterday-log.txt]
    D --> H[Read transcript]
    F --> H
    G --> H
    H --> I[Compare status vs actual story]
```

## Preserved Evidence Files

| File | Purpose |
|---|---|
| `.github/workflows/summary-routine.yml` | Workflow evidence (manual trigger, permissions, action, prompt/behavior) |
| `NOTE.md` | Rehearsal-drill limitation/simulation notes (`workflow_dispatch` stand-in) |
| `summary.md` | Sample summary artifact content |
| `README.md` | Case-study documentation and preserved evidence |

## What This Project Does

This project rehearses a routine's two-run pattern — Concepts A1, A3, A5 — before committing to a real schedule.

The drill tests a GitHub Actions workflow that uses Claude Code to summarize yesterday's commits. The workflow demonstrates:
- **A1 (Infrastructure)**: Setting up automation that talks to external services
- **A3 (Observability)**: Reading workflow transcripts to understand what actually happened
- **A5 (The Red/Green Trap)**: Proving that a green checkmark alone doesn't tell you if a task succeeded

## What Actually Happened: Two Workflow Runs (Preserved Evidence)

### Run 1: Infrastructure Error

**Status**: Failed (RED)

The first `workflow_dispatch` run failed at the OIDC token step. GitHub Actions returned an error: the workflow lacked the `id-token: write` permission needed to obtain an OIDC token for workload identity federation.

**Root cause**: The workflow file had no `permissions:` section, so the job ran with default minimal permissions.

**Fix**: Added a `permissions:` section at the job level with `contents: read`, `pull-requests: write`, and `id-token: write`. Committed as "add id-token permission for OIDC auth".

### Run 2: Authentication Dead End

**Status**: Failed (RED)

After the permission fix, the workflow progressed much further:
- ✓ Checked out code
- ✓ OIDC token obtained successfully
- ✓ GitHub app token obtained successfully
- ✓ Claude Code v2.1.258 installed successfully
- ✗ Failed at the final Anthropic authentication step

The workflow tried to authenticate with Anthropic but hit the same credential wall documented in Project 6: no `ANTHROPIC_API_KEY`, no `CLAUDE_CODE_OAUTH_TOKEN`, and no workload identity federation available to this account.

The actual task (reading `yesterday-log.txt` and summarizing it) was never reached because authentication failed first.

## Why This Project's Original Goal Couldn't Be Completed

A5's lesson requires two GREEN runs whose transcripts differ in a meaningful way — one real success, one real task failure reading a missing file. The drill can then show that a green checkmark alone doesn't mean the task succeeded; you have to read the transcript.

Both runs here died at the authentication step before ever reaching the task logic. Neither run achieved a true success state (green), so the original two-run comparison isn't possible with the current account setup. The workflow never got far enough to demonstrate different kinds of task failures.

## What This Proves Anyway

The two runs still teach a version of the A5 lesson from an unexpected angle.

Run 1 and Run 2 were both RED, but for two completely different reasons:
- **Run 1 RED**: Missing workflow permission (infrastructure layer)
- **Run 2 RED**: Missing Anthropic credential (authentication layer)

The GitHub Actions status column shows "Failed" for both. But the transcripts tell completely different stories. You could only tell them apart by reading the logs, not the status.

This confirms A5's core claim even without reaching a true success case: **the status color never tells the whole story**. Two RED runs can mean radically different things. Automation that relies solely on status checks will miss critical distinctions that only a human reading the transcript would catch.

That's the lesson A5 was designed to teach, and this project's two-run pattern proves it — just from a different vantage point than originally planned.

## Limitations

- This is a rehearsal/evidence artifact, not a production automation.
- `workflow_dispatch` is used as a manual stand-in because the one-off Routines schedule feature was unavailable (see `NOTE.md`).
- The workflow evidence is preserved as-is; no secrets/credentials are stored in this repo.

## Quality / CI

GitHub Actions quality CI (`.github/workflows/ci.yml`) runs on push/PR to `main`/`master` and checks:
- required files exist and are non-empty (`README.md`, `NOTE.md`, `summary.md`, `.github/workflows/summary-routine.yml`, `LICENSE`, `.env.example`)
- UTF-8 decode, no BOM, no NUL bytes, no `U+FFFD`, LF line endings
- lightweight Markdown/YAML sanity (YAML parse for workflows)

## License

MIT - see [LICENSE](./LICENSE).
