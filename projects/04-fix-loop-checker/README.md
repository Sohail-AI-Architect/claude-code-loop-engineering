# Project 4: Fix Loop Checker

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![CI](https://github.com/Sohail-AI-Architect/project-4-fix-loop-checker/actions/workflows/ci.yml/badge.svg)
![Pattern](https://img.shields.io/badge/Pattern-Maker--Checker-orange)

A Claude Code skill demo for a **Maker-Checker Fix Loop**: an **Implementer** drafts a bug fix in an isolated branch/worktree, and an independent **Reviewer** runs tests, inspects the diff, and issues **PASS** or **FAIL** before any PR is opened.

## What This Solves

"Fix it" is not enough if no independent check validates the fix. This project demonstrates a simple, auditable workflow where a reviewer can block bad fixes and approve good ones based on real test results.

## Architecture

```mermaid
flowchart LR
    A[Buggy calc.py + test_calc.py] --> B[Implementer\nfix branch/worktree]
    B --> C[Reviewer\nrun pytest + inspect diff]
    C -->|PASS| D[Approve / open PR]
    C -->|FAIL| E[Block PR + return feedback]
```

## Project Structure

| File | Purpose |
|---|---|
| `calc.py` | Python module containing the `average()` function (intentionally buggy on `main`) |
| `test_calc.py` | Pytest tests covering basic average and a single-element edge case |
| `.claude/skills/fix-and-review/SKILL.md` | Claude Code skill definition for the implementer/reviewer workflow |
| `README.md` | Case-study documentation and preserved evidence |

## The Bug (Preserved on `main`)

In `calc.py`, the `average()` function contains a formula error:

```python
# Bug: dividing by len(numbers) - 1 instead of len(numbers)
return sum(numbers) / (len(numbers) - 1)
```

- **Division by Zero:** For a single-element list like `[5.0]`, `len(numbers) - 1` evaluates to `0`, throwing a `ZeroDivisionError`.
- **Incorrect Calculation:** For a list like `[10.0, 20.0, 30.0]`, it divided by `2` instead of `3`, producing `30.0` instead of `20.0`.

> **Note:** `main` intentionally keeps this buggy demo state. The PASS/FAIL evidence below was produced by running the fix-and-review skill in isolated fix branches/worktrees.

## How to Run

Execute the following commands in exact order:

```bash
# 1. Start Claude Code
claude

# 2. Set up version control (if initializing fresh)
git init
git add .
git commit -m "initial buggy state"

# 3. Invoke the fix-and-review skill
run the fix-and-review skill on the bug in calc.py

# 4. Verify the fix landed on its own branch
git log --all --oneline --graph
```

## Checker Validation & Proof of Real Reviewer Evaluation (Preserved Evidence)

To prove that the Reviewer step is active and rigorous - rather than a rubber-stamp that approves all submissions - the skill was tested under two different scenarios:

### Test Run 1: Real Fix -> VERDICT: PASS
- **Implementer Action:** Updated formula to `sum(numbers) / len(numbers)` on branch `fix/average-calculation`.
- **Reviewer Evaluation:**
  - Independently executed `pytest`.
  - Both tests (`test_average_basic` and `test_average_single_element`) passed cleanly.
  - Inspected the diff to confirm minimal, correct changes.
- **Outcome:** **PASS** verdict issued; pull request approval granted.

### Test Run 2: Planted Bad Fix -> VERDICT: FAIL
- **Implementer Action:** Deliberately introduced an incorrect fix returning `sum(numbers) / len(numbers) + 1` on branch `fix/average-add-one`.
- **Reviewer Evaluation:**
  - Independently executed `pytest`.
  - Both tests failed (`AssertionError`: `21.0 == 20.0` and `6.0 == 5.0`).
  - **Reviewer's Exact Reasoning:** Identified that `sum(numbers) / len(numbers) + 1` introduces an artificial `+1` constant offset to the calculated arithmetic mean, corrupting valid inputs across the board.
- **Outcome:** **FAIL** verdict issued; pull request creation explicitly blocked with actionable root-cause feedback.

### Why Both Results Prove the Checker Is Real

If the reviewer were a dummy step or auto-approved changes, the deliberate `+1` bug would have passed and been queued for PR creation. The fact that valid code receives a `PASS` while flawed code receives a `FAIL` with precise failure analysis proves that the reviewer independently runs tests and evaluates correctness before permitting merges or PRs.

## Quality / CI

GitHub Actions quality CI (`.github/workflows/ci.yml`) runs on push/PR to `main`/`master` and checks:
- required files exist and are non-empty (including `.claude/skills/fix-and-review/SKILL.md`)
- UTF-8 decode, no BOM, no NUL bytes, no `U+FFFD`, LF line endings
- lightweight Markdown/YAML sanity
- `python -m py_compile calc.py test_calc.py` (syntax/compile sanity only)

CI intentionally does **not** run `pytest` on `main` because the demo keeps the buggy `calc.py` state intact as evidence.

## Limitations

- Small demo artifact (single function/bug), not a production review system.
- The PASS/FAIL runs are documented evidence from skill-driven branch/worktree runs; this repo keeps the buggy baseline on `main`.
- Local `__pycache__/` and `.claude/worktrees/` residues are ignored and not committed.

## License

MIT - see [LICENSE](./LICENSE).