# Project 5: Codify Workflow

![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![Tests](https://img.shields.io/badge/Tests-pytest-0A9EDC?logo=pytest&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![CI](https://github.com/Sohail-AI-Architect/project-5-codify-workflow/actions/workflows/ci.yml/badge.svg)
![Type](https://img.shields.io/badge/Pattern-Codified%20Workflow-orange)

A Python workflow demo that codifies a fix-and-review body into a single re-runnable dynamic workflow: draft fixes for three separate bugs in parallel worktrees, then have a reviewer subagent grade each fix.

## What This Solves

One-off debugging prompts are easy to lose. This project shows the next step: package a repeatable fix-and-review workflow so the same process can be rerun consistently across multiple issues.

## Architecture (Workflow, Not a Loop)

```mermaid
flowchart LR
    A[One workflow run] --> B[Parallel worktree fix drafts]
    B --> C[issue1.py fix draft]
    B --> D[issue2.py fix draft]
    B --> E[issue3.py fix draft]
    C --> F[Reviewer grading]
    D --> F
    E --> F
    F --> G[Verified fixes + pytest]
    G --> H[Run ends\n(no heartbeat, no progress spine)]
```

## Project Structure & Evidence

| Issue | Files | Bug (as described) | Expected fix |
|---|---|---|---|
| Issue 1 | `issue1.py`, `test_issue1.py` | `get_first_n(items, n)` returns `items[:n + 1]` instead of `items[:n]` | `return items[:n]` |
| Issue 2 | `issue2.py`, `test_issue2.py` | `is_adult(age)` returns `age < 18` instead of `age >= 18` | `return age >= 18` |
| Issue 3 | `issue3.py`, `test_issue3.py` | `calculate_rectangle_area(width, height)` returns `width * width` instead of `width * height` | `return width * height` |

## How to Run

1. Start Claude Code:
   ```bash
   claude
   ```
2. Run the dynamic workflow:
   ```text
   use a workflow to draft fixes for these three issues (issue1.py, issue2.py, issue3.py) in parallel worktrees, and have a reviewer grade each one
   ```
3. Verify all fixes with pytest:
   ```bash
   pytest test_issue1.py test_issue2.py test_issue3.py -v
   ```

## What Actually Happened (Preserved Evidence)

- **`issue2.py`:** The workflow fully completed - the fixer subagent drafted the fix (`return age >= 18`), submitted it to the reviewer subagent, and received a grade of **A+** with written feedback confirming correctness and test pass.
- **`issue1.py` & `issue3.py`:** The workflow's subagents correctly identified and drafted the right fixes (`return items[:n]` and `return width * height`), but were interrupted before submitting their output to the reviewer subagent, so they were never graded by the reviewer. Both were completed manually using the workflow's own drafted solutions.

## Why This Is Not a Loop

After this workflow run finished, a brand new session would have no memory of these results at all - there was no progress file and no heartbeat, only a single one-time run.

To turn this workflow into a real loop, two things would need to be added:

1. **A Heartbeat:** A recurring schedule trigger (such as a `/schedule` trigger or cron interval) to fire the execution automatically over time.
2. **A Progress File:** A persistent state or progress file that each run reads first upon launch and updates last upon exit, ensuring future runs do not repeat completed work or lose what was learned across sessions.

## Quality / CI

GitHub Actions quality CI (`.github/workflows/ci.yml`) runs on push/PR to `main`/`master` and checks:
- required files exist and are non-empty
- UTF-8 decode, no BOM, no NUL bytes, no `U+FFFD`, LF line endings
- lightweight Markdown/YAML sanity
- `python -m pytest -q`

## Limitations

- Small demo artifact (3 toy bugs), not a production workflow engine.
- Local `.claude/worktrees/` residue is intentionally ignored and not committed.
- The workflow narrative is preserved as evidence; this repo does not include the original Claude runtime session logs.

## License

MIT - see [LICENSE](./LICENSE).