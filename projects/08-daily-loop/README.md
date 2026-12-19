# Project 8: Daily Dependency Audit Loop

![Type](https://img.shields.io/badge/Type-Docs%20%2B%20Skill%20Artifact-0f766e)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![CI](https://github.com/Sohail-AI-Architect/project-8-daily-loop/actions/workflows/ci.yml/badge.svg)
![Loop](https://img.shields.io/badge/Pattern-Skill--Driven%20Audit%20Loop-orange)

A skill-driven recurring automation demo that runs a daily dependency audit, verifies findings with a maker-checker pass, and records results in a progress spine with auditable commit history.

## What This Solves

Dependency checks become noisy when they repeat the same findings every day without memory. This project demonstrates a small but complete loop that:

- reads prior audit memory before acting (progress.md)
- checks equirements.txt against a frozen reference (.claude/skills/dependency-audit/reference.md)
- uses an **Implementer + Reviewer** skill flow
- records only meaningful updates in a durable audit spine
- leaves a git-auditable trail

## Architecture (6-Part Loop)

`mermaid
flowchart LR
    A[Manual heartbeat\n(simulated daily trigger)] --> B[prompt.md\nrun instructions]
    B --> C[Read progress.md spine\nmemory of prior findings]
    C --> D[Dependency Audit Skill\nImplementer]
    D --> E[Reviewer\nPASS / FAIL]
    E --> F[Append progress.md\nnew dated entry]
    F --> G[Git commit\naudit trail]
    G --> C
`

## Six Parts of the Loop (Preserved)

### 1. Heartbeat (Schedule Trigger)
**Manual daily trigger** simulating a scheduled run. Uses claude CLI command to invoke Claude Code, then runs prompt.md instructions.

Why manual instead of GitHub Actions? See the external reference to Project 6's documented blocker (../project-6-gha-limits/BLOCKER.md, *external sibling project, not bundled in this repo*) - paid GitHub Actions and native Routines were unavailable during development. This manual heartbeat is a lightweight stand-in that proves the logic works; a real deployment would replace it with a true scheduler (cron, GitHub Actions, AWS EventBridge, etc.).

### 2. Worktree (Branch Isolation)
Each audit day can run in an isolated git branch. Documented in [NOTE.md](NOTE.md) as a lightweight alternative to full feature branches - one branch per audit run is sufficient for a self-contained audit trail.

### 3. Skill (Audit Definition)
.claude/skills/dependency-audit/ defines the audit in two phases:
- **Implementer**: Reads equirements.txt, compares each package version against .claude/skills/dependency-audit/reference.md (hardcoded latest known versions), logs outdated packages with version gaps.
- **Reviewer**: Independent verification - checks all packages were scanned, version comparisons are correct, no false positives or missed packages. Replies **PASS** or **FAIL**.

See [SKILL.md](.claude/skills/dependency-audit/SKILL.md) and [reference.md](.claude/skills/dependency-audit/reference.md).

### 4. Maker-Checker (Verification)
Implementer drafts the audit (list of outdated packages). Reviewer independently grades it. Prevents a single point of error - the implementer could miss a package or miscalculate a version; the reviewer catches it.

Example: Day 1 found 4 outdated packages; reviewer verified all 4 comparisons were correct and no packages were skipped. Verdict: **PASS**.

### 5. Connector (Action Taken)
Results are committed to git. progress.md is the sole source of truth; each day's audit appends a new dated entry. The commit message includes what was found and the verdict.

Git + commit history = audit trail. Anyone can inspect the history of runs, findings, and verdicts.

### 6. Spine (Memory)
progress.md is the project's memory. It holds:
- All dated audit runs
- Packages flagged in each run (never duplicated across days)
- Reviewer verdicts

The loop reads progress.md before each run. Day 2 saw the same 4 packages were still outdated, but because all 4 were already logged on Day 1, it correctly wrote \"Found: none, all previously flagged packages remain unresolved\" instead of repeating the same list.

## Spine Proof (Preserved Evidence)

After two simulated days, progress.md records:

`md
### 2026-09-02
- **Found**: requests (2.25.1→2.32.0), numpy (1.19.0→1.26.0), pandas (1.2.0→2.1.0), flask (1.0.2→3.0.0)
- **Verdict**: PASS

### 2026-09-03
- **Found**: none, all previously flagged packages remain unresolved
- **Verdict**: PASS
`

**Why Day 2 proves the spine works:** Day 2 re-ran the same audit on unchanged files and found the same 4 outdated packages, but it did **not** duplicate them because prompt.md instructs the loop to read progress.md first and never flag the same package twice.

## How to Run (Manual Simulation)

### Day 1
`ash
claude
# In Claude Code prompt, type:
follow the instructions in prompt.md for today's audit run
`
Expected output: Found 4 outdated packages (requests, numpy, pandas, flask). Reviewer verdict: PASS. Entry appended to progress.md and committed.

### Day 2
`ash
# In Claude Code prompt, type:
follow the instructions in prompt.md for today's audit run — treat this as the next day's run
`
Expected output: Found none (all 4 packages already flagged on Day 1). Entry appended to progress.md correctly avoiding duplication, and committed.

### Verify
`	ext
type progress.md
`
Should show both dated entries side by side, with Day 2 correctly logging \"none, unresolved\" instead of re-listing the same packages.

## Concept 15 Self-Check (Preserved)

**Question:** Did running this loop for two simulated days change anything about the project that a human should specifically re-read?

**Answer:** No. No code was modified. Only the audit log (progress.md) grew with two dated entries. The loop's behavior, the skill definition, the reference data - all unchanged.

**Why this matters:** In a real week-long run that *did* modify files (e.g., updating package versions, refactoring code), a human would need to re-read the diffs, re-verify assumptions, and re-check whether the changes broke anything. This check would be critical.

**For a real deployment:** If this loop ran unattended for a month and updated actual package versions in equirements.txt, then yes - the human running it should carefully re-read all the changes before merging them to main. The spine would tell you what was attempted; you'd verify it worked.

## Running Notes / Cost (Preserved)

This project was run **manually as a simulation** rather than on a true unattended schedule.

1. **Credential reasons**: External Project 6 blocker reference (../project-6-gha-limits/BLOCKER.md, not bundled in this repo). No paid GitHub Actions account or AWS credentials for this demo.
2. **Proof of concept**: A manual run proves the logic works. A real deployment would replace the manual claude invocation with a true scheduler (cron, GitHub Actions, AWS EventBridge, etc.).

**Cost estimate** (see [BUDGET.md](BUDGET.md)): ~$0.003 per audit run (implementer + reviewer phases). A real scheduled version running daily would cost ~.09/month.

## Files

- prompt.md - Instructions for each audit run (read by user or scheduler)
- progress.md - Audit log spine; appended after each run
- equirements.txt - Target file being audited
- NOTE.md - Technical notes on branch strategy and worktree usage
- BUDGET.md - Cost estimate for scheduled runs
- .claude/skills/dependency-audit/SKILL.md - Skill definition (implementer + reviewer phases)
- .claude/skills/dependency-audit/reference.md - Hardcoded latest known versions

## External References (Not Bundled)

- ../project-6-gha-limits/BLOCKER.md (external sibling project)
- ../project-7-observability/ (external sibling project)
- ../project-6-cicd/ (external sibling project)

## Quality / CI

GitHub Actions quality CI (.github/workflows/ci.yml) runs on push/PR to main/master and checks:
- required files exist and are non-empty (including the skill files)
- UTF-8 decode, no BOM, no NUL bytes, no U+FFFD, LF line endings
- lightweight Markdown/YAML sanity

## License

MIT - see [LICENSE](./LICENSE).