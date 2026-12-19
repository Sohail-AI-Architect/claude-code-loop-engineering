# Project 12: The Dreaming Loop

![Type](https://img.shields.io/badge/Type-Docs--Only%20Artifact-0f766e)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![CI](https://github.com/Sohail-AI-Architect/project-12-dreaming-loop/actions/workflows/ci.yml/badge.svg)
![Human Gate](https://img.shields.io/badge/Safety-Human--Gate%20Required-orange)

A meta-observability demo that reads repeated audit logs, detects recurring reviewer failures, and proposes **human-reviewed** rule changes as a document - without auto-editing the target skill.

## What the Dreaming Loop Solves

Repeated AI/automation loops can fail the same way more than once. Fixes are often applied ad hoc, but the underlying rule/skill stays weak and the same issue returns.

The Dreaming Loop closes that feedback gap:
- reads historical run logs (`source-progress.md`)
- detects repeated failure patterns (same issue, multiple dated runs)
- drafts the smallest rule-change proposal (`rules-change-proposal.md`)
- keeps a human review gate before any real skill/rule file is changed

## Repository Contents (Evidence Artifact)

| File | Role | Notes |
|---|---|---|
| `source-progress.md` | Source audit log (evidence) | Contains 2026-09-02 to 2026-09-05 entries, including a repeated `flask` version-comparison ambiguity. |
| `prompt.md` | Dreaming-loop instruction | Defines the meta-analysis steps and success criteria. |
| `dreaming-state.md` | Loop spine/state | Records last dreamed date (`2026-09-02`). |
| `rules-change-proposal.md` | Proposed rule change output | Cites repeated evidence and proposes a change + one deletion; no target skill auto-edit. |
| `README.md` | Case-study documentation | Explains the pattern, proof, and review workflow. |

## Architecture (Human-Gated)

```mermaid
flowchart LR
    A[source-progress.md\nRepeated run logs] --> B[Dreaming Loop Review\nprompt.md + dreaming-state.md]
    B --> C{Repeated pattern found?}
    C -- No --> D[Update state / no proposal]
    C -- Yes --> E[rules-change-proposal.md\nSmallest proposed change + deletion]
    E --> F[Human Review Gate]
    F -- Approved --> G[Apply change to target skill\n(external repo/path)]
    F -- Rejected / Revise --> H[Proposal remains a document]
    G -. never auto-edited by this loop .-> I[Target skill remains untouched without approval]
```

## Evidence / Proof (Exact Dates)

The proposal is grounded in real entries from `source-progress.md`:

| Date | Log evidence (from `source-progress.md`) | Why it matters |
|---|---|---|
| 2026-09-02 | Found: `requests (2.25.1 -> 2.32.0), numpy (1.19.0 -> 1.26.0), pandas (1.2.0 -> 2.1.0), flask (1.0.2 -> 3.0.0)`; Verdict: PASS | Baseline run (issue not yet flagged). |
| 2026-09-03 | Found: none, all previously flagged packages remain unresolved; Verdict: PASS | No new correction recorded. |
| 2026-09-04 | Found same package set; **Correction:** reviewer flagged ambiguous version comparison for `flask` (`1.0.2` vs `1.0.2.post1` format not clearly handled); Verdict: PASS (with caveat) | First observed reviewer correction. |
| 2026-09-05 | Found: none, versions stable; **Correction:** same reviewer flag - flask version comparison ambiguity recurred; Verdict: PASS (with caveat) | Repetition confirms pattern (not a one-off). |

`rules-change-proposal.md` cites the 2026-09-04 and 2026-09-05 entries and proposes:
- a normalization step for PEP 440/post-release version comparison in the reviewer phase
- deletion of a generic "verify all packages were checked" rule because recent runs did not need it (the repeated issue was version-format handling)

## Human-Gate Safety (Important)

This repo **does not auto-apply** rule changes.
- The output is a proposal document (`rules-change-proposal.md`) for human review.
- The target skill path referenced by the prompt/proposal is external by design: `../project-8-daily-loop/.claude/skills/dependency-audit/SKILL.md`.
- That external target skill is **not modified by this artifact** and should only change through an explicit human-approved edit in its own repository.

## How to Run / Review the Loop

This is a docs-only artifact (no runtime app). To review or replay the process manually:

1. Read `dreaming-state.md` to see the last dreamed date.
2. Read `source-progress.md` and identify repeated failures/corrections after that date.
3. Read `prompt.md` for the exact loop instruction/contract.
4. Review `rules-change-proposal.md` and verify every claim is backed by cited log entries.
5. If approved, apply the proposed change in the **external** target skill repo/path (human action), then update state in a future loop run.

## Quality / CI

GitHub Actions runs a lightweight docs sanity check on push/PR:
- required files exist and are non-empty
- Markdown files decode as UTF-8
- no mojibake replacement characters (`U+FFFD`)

## Limitations

- No executable code/runtime in this repo (artifact/demo only).
- The target skill path (`../project-8-daily-loop/...`) is intentionally external and not included here.
- The pattern is a small planted example (single repeated issue) to demonstrate the mechanism clearly.
- `dreaming-state.md` is intentionally minimal; a production loop would track richer run metadata.

## License

MIT - see [LICENSE](./LICENSE).