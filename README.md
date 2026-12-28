# Claude Code Loop Engineering

![Projects](https://img.shields.io/badge/Projects-12-0f766e)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![CI](https://github.com/Sohail-AI-Architect/claude-code-loop-engineering/actions/workflows/ci.yml/badge.svg)
![Focus](https://img.shields.io/badge/Focus-Agentic%20Loops%20%26%20Workflows-orange)

A curated monorepo of 12 hands-on projects that progress from simple watch loops and test-fixing to maker-checker review gates, failure drills, GitHub Actions routines, and governance-grade loop engineering.

## What to try

Use the progression map to choose an example. Read its stop conditions and verification steps before running the loop on a disposable project.

[Inspect CI runs](https://github.com/Sohail-AI-Architect/claude-code-loop-engineering/actions)

## What This Repository Is

This repo consolidates the **Claude Code loop engineering** series into one showcase monorepo. Each project is preserved in its own folder under `projects/` with its original README, evidence files, and (where applicable) intentionally buggy/demo workflow artifacts.

The goal is practical: show how reliable agentic work is built step by step — with feedback loops, evidence, review gates, observability, and governance.

## Progression Map

```mermaid
flowchart LR
    P1[01 Watch Loop\nobserve completion] --> P2[02 Fix Tests\nrepair from feedback]
    P2 --> P3[03 Morning Brief\nspine / non-duplication]
    P3 --> P4[04 Fix Loop Checker\nmaker-checker gate]
    P4 --> P5[05 Codify Workflow\nrepeatable parallel workflow]
    P5 --> P6[06 Doorbell Loop\nevent-driven PR review]
    P6 --> P7[07 Break It On Purpose\nobserve & diagnose failures]
    P7 --> P8[08 Daily Loop\nskill + budget + verdict]
    P8 --> P9[09 Rehearse Routine\nstatus vs transcript]
    P9 --> P10[10 Secrets Drill\nleast privilege & redaction]
    P10 --> P11[11 Two-Routine Gate\nA + B control plane]
    P11 --> P12[12 Dreaming Loop\nmemory / rules / promotion]
```

## Projects

| # | Project | Focus | Key Evidence / Notes | Link |
|---|---|---|---|---|
| 01 | Watch Loop | In-session `/loop` watch pattern for a long-running task | `done.txt` completion signal preserved | [projects/01-watch-loop](./projects/01-watch-loop/) |
| 02 | Fix Tests | Automated test-fix loop driven by pytest feedback | `calculator.py` + `test_calculator.py` (passing demo state) | [projects/02-fix-tests](./projects/02-fix-tests/) |
| 03 | Morning Brief | Spine-based run logging and non-duplication proof | `progress.md` + `observability.md` preserved | [projects/03-morning-brief](./projects/03-morning-brief/) |
| 04 | Fix Loop Checker | Maker-checker review loop with PASS/FAIL gate | Intentional buggy `calc.py` preserved as demo baseline | [projects/04-fix-loop-checker](./projects/04-fix-loop-checker/) |
| 05 | Codify Workflow | One workflow that drafts fixes for 3 issues in parallel worktrees | 3 issue/fix test pairs preserved | [projects/05-codify-workflow](./projects/05-codify-workflow/) |
| 06 | Doorbell Loop | Event-driven GitHub Actions PR review (Concept 7) | Intentional buggy `calc.py` + workflow evidence preserved | [projects/06-doorbell-loop](./projects/06-doorbell-loop/) |
| 07 | Break It On Purpose | Observability drill: diagnose from spine only | `prompt.md`, `progress.md`, `observability.md` preserved | [projects/07-break-it-on-purpose](./projects/07-break-it-on-purpose/) |
| 08 | Daily Loop | Deterministic audit skill + budget + same-day verdict | `.claude/skills/.../SKILL.md` + evidence files preserved | [projects/08-daily-loop](./projects/08-daily-loop/) |
| 09 | Rehearse Routine | A5 lesson: status color never tells the whole story | `NOTE.md`, `summary.md`, workflow evidence preserved | [projects/09-rehearse-routine](./projects/09-rehearse-routine/) |
| 10 | Secrets Drill | Least-privilege secrets handling + safe logging | `check-token.sh` + workflow evidence preserved | [projects/10-secrets-drill](./projects/10-secrets-drill/) |
| 11 | Two-Routine Gate | Routine A (propose) + Routine B (validate) control plane | `A6-CHECKLIST.md` + two workflow files preserved | [projects/11-two-routine-gate](./projects/11-two-routine-gate/) |
| 12 | Dreaming Loop | Periodic reflection, safe rule promotion, governance contract | source/proposal/dreaming-state evidence preserved | [projects/12-dreaming-loop](./projects/12-dreaming-loop/) |

## Repository Structure

```text
.
├── .github/workflows/ci.yml      # Monorepo quality checks (hygiene + YAML + py_compile + selected pytest)
├── projects/
│   ├── 01-watch-loop/
│   ├── 02-fix-tests/
│   ├── 03-morning-brief/
│   ├── 04-fix-loop-checker/
│   ├── 05-codify-workflow/
│   ├── 06-doorbell-loop/
│   ├── 07-break-it-on-purpose/
│   ├── 08-daily-loop/
│   ├── 09-rehearse-routine/
│   ├── 10-secrets-drill/
│   ├── 11-two-routine-gate/
│   └── 12-dreaming-loop/
├── .env.example
├── .gitattributes
├── .gitignore
├── LICENSE
└── README.md
```

## Integrity & Guardrails

- Each project keeps its own `README.md` and domain/evidence files.
- Intentional demo bugs are preserved (notably `projects/04-fix-loop-checker/calc.py` and `projects/06-doorbell-loop/calc.py`).
- Evidence artifacts are preserved (for example `done.txt`, `progress.md`, `observability.md`, `NOTE.md`, `summary.md`, `A6-CHECKLIST.md`).
- Evidence workflows are preserved inside their project folders (e.g. `projects/06-*`, `projects/09-*`, `projects/10-*`, `projects/11-*`) and are **not** promoted to the monorepo root workflow path.
- Per-project root hygiene/CI files were consolidated into the monorepo root for clean ownership.

## Quality / CI

The root GitHub Actions CI checks:
- required root/project files are present
- UTF-8 decode, no BOM, no NUL bytes, no `U+FFFD`, LF line endings
- Markdown/YAML sanity (including YAML parse for workflow files)
- `python -m py_compile` across project Python files
- `python -m pytest -q` **only** for `projects/02-fix-tests` and `projects/05-codify-workflow` (to preserve intentional buggy demo states elsewhere)

## Local Quick Check

```bash
# compile all python project files
python -m py_compile projects/02-fix-tests/calculator.py projects/02-fix-tests/test_calculator.py

# run the safe pytest suites
python -m pytest -q projects/02-fix-tests
python -m pytest -q projects/05-codify-workflow
```

## License

MIT - see [LICENSE](./LICENSE).
