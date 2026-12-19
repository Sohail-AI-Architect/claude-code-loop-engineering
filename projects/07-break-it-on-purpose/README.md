# Project 7: Break It On Purpose

![Type](https://img.shields.io/badge/Type-Docs%20%2B%20Observability%20Drill-0f766e)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![CI](https://github.com/Sohail-AI-Architect/project-7-break-it-on-purpose/actions/workflows/ci.yml/badge.svg)
![Focus](https://img.shields.io/badge/Focus-Observability%20%26%20Diagnosis-orange)

An observability drill that measures the real cost of a loop and proves failures can be diagnosed from the progress spine alone - without replaying the run or reading full conversation history.

## What This Solves

AI loops become expensive and hard to trust when they fail silently. This project demonstrates a small, observable loop pattern:

- measure loop cost before scaling it
- require "never fail silently" logging
- deliberately break the loop
- diagnose the failure using only the spine (`progress.md`)

## Architecture (Break -> Log -> Diagnose)

```mermaid
flowchart LR
    A[prompt.md\nsabotaged instruction] --> B[Read yesterday-report.txt\n(missing file)]
    C[app.py\nTODO demo target] --> D[Scan / summarize task]
    B --> E[Failure occurs]
    E --> F[progress.md spine\nappend dated attempt + status]
    D --> F
    F --> G[Diagnosis from spine only\nwhat / when / repeated?]
```

## Concepts Demonstrated

- **Concept 13:** measuring the real cost of a loop
- **Concept 14:** diagnosing failure using only the spine - the execution log, not the full context

## Files

| File | Purpose |
|---|---|
| `app.py` | The main application (contains TODO comments for demonstration) |
| `prompt.md` | The prompt executed in the loop; deliberately sabotaged with an instruction to read a non-existent file |
| `progress.md` | The spine: a dated log of every run, capturing what was attempted, what broke, and whether it succeeded |
| `observability.md` | Cost analysis: token count, per-run expense, and monthly forecast |

## How to Run (Preserved 4-Step Flow)

### Step 1: Measure the loop's cost
Calculated the combined context size of `prompt.md` + `progress.md` (760 characters, ~190 tokens) and documented cost math in `observability.md`:
- **$0.00807 per run**
- **$0.2421/month** at one run per day for 30 days

### Step 2: Add "never fail silently" instrumentation
Added a "never fail silently" instruction to `prompt.md`, requiring every run to append a dated line to `progress.md` whether it succeeds or fails.

### Step 3: Sabotage the prompt
Added an instruction to `prompt.md` to read `yesterday-report.txt` - a file that does not exist.

### Step 4: Execute and observe failure logging
Executed the sabotaged `prompt.md` and confirmed the failure was logged to `progress.md` instead of failing silently. Ran twice on separate occasions to demonstrate repeated failure logging.

## Diagnosis from the Spine Alone (Preserved Evidence)

**Exact progress.md entry from the second failed run:**

```text
### 2026-09-02 (10:08 AM)
- **Attempted**: Read yesterday-report.txt, scan for TODOs, update progress
- **Broke**: FileNotFoundError - yesterday-report.txt does not exist
- Status: FAILED at step 1 (repeated failure)
```

**What we can diagnose from this entry alone:**

1. **What failed**: `FileNotFoundError` reading `yesterday-report.txt` - the file does not exist.
2. **When**: 2026-09-02 at 10:08 AM.
3. **Repetition**: The status field explicitly states "(repeated failure)" - this is the second occurrence, not the first.

**Proof**: This diagnosis was derived **using only the progress.md entry**, without replaying the run, without reading the conversation history, and without access to the full context. The spine (`progress.md`) contains all the information needed to understand what broke and when - demonstrating that well-instrumented loops are self-diagnosing.

## Cost Evidence (Preserved)

From `observability.md`:
- `prompt.md`: 431 characters
- `progress.md`: 329 characters
- **Combined:** 760 characters (~190 tokens @ 4 chars/token)
- **Per run:** $0.00057 input + $0.0075 output = **$0.00807**
- **Monthly (30 runs):** 30 × $0.00807 = **$0.2421**
- Assumes Haiku 4.5 pricing; output estimate 500 tokens; once daily for 30 days

## Quality / CI

GitHub Actions quality CI (`.github/workflows/ci.yml`) runs on push/PR to `main`/`master` and checks:
- required files exist and are non-empty
- UTF-8 decode, no BOM, no NUL bytes, no `U+FFFD`, LF line endings
- lightweight Markdown/YAML sanity
- `python -m py_compile app.py`

## Limitations

- This is a small drill/demo, not a production observability platform.
- The "cost" is an estimate based on stated assumptions.
- The loop is intentionally sabotaged to prove failure logging and diagnosis.

## License

MIT - see [LICENSE](./LICENSE).