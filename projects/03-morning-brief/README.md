# Project 3: Morning Brief

![Type](https://img.shields.io/badge/Type-Docs%20%2B%20Spine%20Demo-0f766e)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![CI](https://github.com/Sohail-AI-Architect/project-3-morning-brief/actions/workflows/ci.yml/badge.svg)
![Focus](https://img.shields.io/badge/Focus-Spine%20%2F%20Non--Duplication-orange)

A spine-based workflow demo that scans TODOs, logs findings to `progress.md`, and proves non-duplicate, failure-aware run tracking across repeated executions.

## What This Solves

Repeated agent/workflow runs can duplicate the same findings or fail silently. This project demonstrates a simple "spine" pattern (`progress.md`) so each run can read prior state, append only what matters, and leave an auditable trail.

## Architecture

```mermaid
flowchart LR
    A[prompt.md instructions] --> B[Read progress.md spine]
    B --> C[Scan app.py / repo TODOs]
    C --> D{New finding or failure?}
    D -- New TODOs --> E[Append dated findings]
    D -- Already logged --> F[No duplicate entry]
    D -- Error --> G[Append failure line/status]
    E --> H[progress.md audit trail]
    F --> H
    G --> H
```

## Files

| File | Purpose |
|---|---|
| `app.py` | Source code containing example TODO items (`add error handling`, `validate input`, `write tests`) |
| `progress.md` | Spine/progress log that tracks recorded findings by date to prevent repeated reporting |
| `prompt.md` | Instructions: read `progress.md`, find TODO comments, summarize findings, update `progress.md` without duplicates; never fail silently |
| `observability.md` | Preserved cost-note evidence (kept as-is) |

## How to Run

Run the following commands in order:

1. **Start Claude Code:**
   ```text
   claude
   ```

2. **Run 1 (Finds and logs TODOs):**
   ```text
   follow the instructions in prompt.md
   ```
   *Scans `app.py`, identifies `TODO` comments, and logs them in `progress.md` under today's date.*

3. **Run 2 (Proves non-duplication):**
   ```text
   follow the instructions in prompt.md
   ```
   *Reads `progress.md` first, confirms the `TODO` comments are already logged, and reports no new findings without duplicating entries.*

4. **Verify results:**
   ```text
   type progress.md
   ```
   *Outputs `progress.md` to confirm there are no duplicate entries.*

## Proof of Spine Functionality (Preserved Evidence)

The spine file mechanism proved successful because on Run 2, the process read `progress.md` prior to analyzing findings, recognized that the discovered `TODO` comments were already logged, and reported "already logged" instead of re-adding the same items. Consequently, `progress.md` contains only a single dated TODO-findings entry.

### Actual `progress.md` evidence

```md
### 2026-09-01
- Found TODO comments in `app.py`:
  - `TODO: add error handling`
  - `TODO: validate input`
  - `TODO: write tests`

### 2026-09-02
- **Attempted**: Read yesterday-report.txt, scan for TODOs, update progress
- **Broke**: FileNotFoundError - yesterday-report.txt does not exist
- Status: FAILED at step 1
```

This also shows the "never fail silently" behavior present in `prompt.md`: the failed run was recorded in the spine instead of disappearing.

## Cost Note

See `observability.md` for preserved cost-note evidence (kept unchanged).

## Quality / CI

GitHub Actions quality CI (`.github/workflows/ci.yml`) runs on push/PR to `main`/`master` and checks:
- required files exist and are non-empty
- UTF-8 decode, no BOM, no NUL bytes, no `U+FFFD`, LF line endings
- lightweight Markdown/YAML sanity (plain-text `prompt.md` compatible)
- `python -m py_compile app.py`

## Limitations

- Small demo artifact (not a production scheduler/agent system).
- The prompt includes a deliberate missing-file read (`yesterday-report.txt`) to exercise failure logging.
- `observability.md` is preserved as-is as evidence.

## License

MIT - see [LICENSE](./LICENSE).