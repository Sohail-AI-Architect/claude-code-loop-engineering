# Project 11: Two-Routine Gate

![Type](https://img.shields.io/badge/Type-Docs%20%2B%20Workflow%20Demo-0f766e)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![CI](https://github.com/Sohail-AI-Architect/project-11-two-routine-gate/actions/workflows/ci.yml/badge.svg)
![Human Gate](https://img.shields.io/badge/Safety-Human--Gate%20Required-orange)

A proof of concept for human-gated automation: one routine drafts a change, a human reviews it, and only the human's explicit action fires a second routine to apply it.

This project demonstrates **A3** (explicit human approval), **A4** (state-based audit trail), and **A6** (pre-trust verification checklist).

## What This Solves

Automation becomes risky when "draft" and "apply" happen in the same uncontrolled path. The Two-Routine Gate separates proposal from execution:

- **Routine A** drafts a change (no apply).
- A **human reviews** the draft.
- **Routine B** applies only after an explicit human-fired approval event.
- The result is recorded as an auditable state change.

## Architecture (Human-Gated)

```mermaid
flowchart LR
    A[Human triggers\nworkflow_dispatch] --> B[Routine A\nroutine-a.yml]
    B --> C[Create branch\nclaude/draft-change]
    C --> D[Write draft-proposal.md\ncommit + push]
    D --> E[Human Review Gate\ninspect draft on branch]
    E -->|explicit API dispatch\nevent: approved-by-human| F[Routine B\nroutine-b.yml]
    F --> G[Read draft-proposal.md]
    G --> H[Append CHANGELOG.md\ncommit + push]
    H --> I[Audit trail preserved]
```

## Project Files

| File | Purpose |
|---|---|
| `.github/workflows/routine-a.yml` | Routine A: triggered on `workflow_dispatch`, creates the `claude/draft-change` branch and writes `draft-proposal.md` |
| `.github/workflows/routine-b.yml` | Routine B: triggered only via `repository_dispatch` with event type `approved-by-human`, reads the proposal and appends to `CHANGELOG.md` |
| `A6-CHECKLIST.md` | Pre-trust verification: permissions pruned, unrestricted pushes off, state files chosen |
| `draft-proposal.md` | The proposed change (created on `claude/draft-change` branch by Routine A) |
| `CHANGELOG.md` | The audit trail (updated on `claude/draft-change` branch by Routine B after human approval) |

> **Note:** `draft-proposal.md` and `CHANGELOG.md` are demo artifacts created on the `claude/draft-change` branch (not on `master`). See: `https://github.com/Sohail-AI-Architect/project-11-two-routine-gate/tree/claude/draft-change`

## How It Ran (Step by Step)

1. **Routine A fired** via GitHub Actions `workflow_dispatch` trigger (manual run from the UI).
2. **Branch and draft created**: Routine A checked out a new branch `claude/draft-change`, wrote `draft-proposal.md` with the proposed change ("Proposed: bump the version number in package.json to 2.0.0"), committed, and pushed.
3. **Human review**: The change was available on GitHub for human inspection at `https://github.com/Sohail-AI-Architect/project-11-two-routine-gate/blob/claude/draft-change/draft-proposal.md`.
4. **Approval token generated**: A GitHub Personal Access Token (PAT) was created with `repo` scope.
5. **Routine B fired via API**: A curl POST to the GitHub `repository_dispatch` API triggered Routine B with event type `approved-by-human`:
   ```bash
   curl -X POST \
     -H "Authorization: token <PAT>" \
     -H "Accept: application/vnd.github.v3+json" \
     https://api.github.com/repos/Sohail-AI-Architect/project-11-two-routine-gate/dispatches \
     -d '{"event_type":"approved-by-human"}'
   ```
6. **Run #1 failed**: Routine B attempted to read `draft-proposal.md` and pass it to `CHANGELOG.md`, but the multiline content broke due to a simple `echo` statement in `$GITHUB_OUTPUT`. The step failed because the multiline delimiter was missing.
7. **Bug fixed**: The "Read draft proposal" step was rewritten to use the GitHub Actions multiline format with `<<EOF` heredoc delimiter:
   ```bash
   echo "proposal_content<<EOF" >> $GITHUB_OUTPUT
   cat draft-proposal.md >> $GITHUB_OUTPUT
   echo "EOF" >> $GITHUB_OUTPUT
   ```
8. **Run #2 succeeded**: Routine B re-ran successfully. It read the full proposal, appended it to `CHANGELOG.md` with today's date, committed, and pushed to `claude/draft-change`.

## Proof (Done-When Conditions)

### 1. B Ran Only Because a Human Fired It (A3)

Routine B has no schedule trigger and no automatic push-based trigger. It accepts **only** the `repository_dispatch` event type `approved-by-human`:

```yaml
on:
  repository_dispatch:
    types: [approved-by-human]
```

The only way Routine B executes is if someone with a GitHub Personal Access Token explicitly calls the API. This is the human approval gate.

### 2. The CHANGELOG Line Proves the Action Happened (A4)

The final line in `CHANGELOG.md` is the immutable proof:

```text
Approved and applied: # Draft Proposal Proposed: bump the version number in package.json to 2.0.0 on 2026-09-02
```

This line was written by Routine B and pushed to the repository. It is:
- Timestamped (2026-09-02)
- Immutable (committed to git history)
- Auditable (tied to the Routine B workflow run)
- Complete (includes the full proposal text that was approved)

### 3. Pre-Trust Verification (A6)

Three checks were run before trusting this automation (see `A6-CHECKLIST.md`):

- **(a) Connectors pruned:** Routine A and Routine B each declare only `contents: write` (no extra permissions).
- **(b) Unrestricted pushes off:** Routine B does not accept generic pushes/schedules; only `approved-by-human` dispatch.
- **(c) State file chosen:** `draft-proposal.md` (what was proposed) + `CHANGELOG.md` (what was approved and when) form the audit trail.

## How to Review / Reproduce (Manual)

1. Run **Routine A** from GitHub Actions (`workflow_dispatch`).
2. Inspect `draft-proposal.md` on the `claude/draft-change` branch.
3. If approved, manually trigger **Routine B** via `repository_dispatch` with event type `approved-by-human` (PAT required; do not commit secrets).
4. Confirm `CHANGELOG.md` on `claude/draft-change` contains the approval record.

## Quality / CI

GitHub Actions quality CI (`.github/workflows/ci.yml`) runs on push/PR to `master`/`main` and checks:
- required files exist and are non-empty
- UTF-8 decode, no BOM, no `U+FFFD`, LF line endings
- lightweight YAML parse sanity for `.github/workflows/*.yml`

The demo workflows (`routine-a.yml`, `routine-b.yml`) remain unchanged in behavior/meaning.

## Limitations

- Demo artifact (not a production deployment system).
- Routine A assumes a fresh `claude/draft-change` branch creation flow as designed for the demo.
- Routine B assumes `draft-proposal.md` exists on `claude/draft-change`.
- Manual PAT-based dispatch is intentional for the human-gate proof; tokens must never be committed.

## License

MIT - see [LICENSE](./LICENSE).