# Project 10: Secrets Drill

![Type](https://img.shields.io/badge/Type-Docs%20%2B%20Security%20Drill-0f766e)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![CI](https://github.com/Sohail-AI-Architect/project-10-secrets-drill/actions/workflows/ci.yml/badge.svg)
![Security](https://img.shields.io/badge/Focus-Secrets%20Hygiene-orange)

A hands-on drill that proves where credentials should live: **not in code or version control**, but in environment variables / secret stores (e.g., GitHub Secrets).

This project demonstrates **Concept A4** (credentials must be stored securely, never in code or version control) and **Concept A2** (understanding the distinction between local development and cloud execution environments), and reinforces **Concept A5** (green status != logical success).

## What This Solves

Teams often "know" secrets should not be committed, but the failure mode is still common. This drill makes the rule mechanical and observable:

- a gitignored local `.env` file exists on your machine
- the same file never reaches GitHub
- a cloud runner only sees repo content + explicitly injected secrets

## Architecture (Local vs CI Secret Injection)

```mermaid
flowchart LR
    A[Local .env\nDUMMY_TOKEN=... (gitignored)] -->|exists locally only| B[check-token.sh]
    C[GitHub Secrets\nDUMMY_TOKEN] -->|injected at runtime| D[secrets-drill.yml\nworkflow_dispatch]
    D --> B
    B --> E{DUMMY_TOKEN set?}
    E -- No --> F[TOKEN NOT FOUND]
    E -- Yes --> G[Token found, starts with: abcd...]
    H[.env never committed] -. blocked by .gitignore .-> D
```

## Files

| File | Purpose |
|---|---|
| `check-token.sh` | Shell script that attempts to read a token from the `DUMMY_TOKEN` environment variable and reports whether it was found |
| `.env` (local only, gitignored) | Local environment file containing the dummy token for local testing (**not committed**) |
| `.env.example` | Placeholder-only template (`DUMMY_TOKEN=your_dummy_token_here`); no real secrets |
| `.gitignore` | Git configuration that excludes `.env` from version control |
| `.github/workflows/secrets-drill.yml` | GitHub Actions workflow that runs the token check with `DUMMY_TOKEN` passed from GitHub Secrets |

## Two Runs, Two Results (Preserved Evidence)

### Run 1: Token in gitignored `.env` (local only)

When the workflow runs without the `DUMMY_TOKEN` secret configured:

```text
TOKEN NOT FOUND
```

The token exists in the local `.env` file but is not committed to the repository. The fresh Ubuntu runner that executes the workflow clones only the repository content - it never receives the gitignored file. Result: the script finds no token.

### Run 2: Token in GitHub Actions secret

When the workflow runs with `DUMMY_TOKEN` passed from GitHub Secrets:

```text
Token found, starts with: abc1
```

The secret is injected into the runner's environment by GitHub Actions at job start time. The script finds the token and displays its first four characters (the rest is masked in logs). Result: the script succeeds.

## The Mechanical Reason

The distinction is absolute:

- **Gitignored files** (like `.env`) are intentionally excluded from git. They live only on your local machine. When you push code to GitHub, `.env` is not included. When GitHub Actions spins up a runner to execute your workflow, it clones the repository - which does not contain `.env`. The runner has no way to access a file that was never sent to GitHub.

- **GitHub Secrets** are stored separately in GitHub's secret management system. They are not part of the repository. When you configure a workflow to use a secret (via `${{ secrets.DUMMY_TOKEN }}`), GitHub injects it into the runner's environment at job execution time, making it available as an environment variable during the run.

The same script runs in both scenarios. The difference is not the code - it is what the execution environment contains.

## A Note on Status and Success (A5)

Both runs reported a green **Success** status in GitHub Actions, even though Run 1 failed to find the token. This reinforces **Concept A5**: **green status means the job ran to completion without crashing, not that the task logically succeeded.** The workflow itself never failed - the script ran, printed output, and exited cleanly. Whether the script found the token or not is a separate question of application logic, not workflow execution.

Always verify the actual log output, not just the status badge.

## How to Run / Review

### Local (safe dummy)
1. Copy `.env.example` to `.env` and set a dummy value (do not commit `.env`).
2. Run:
   ```bash
   bash check-token.sh
   ```

### GitHub Actions (demo workflow)
- Run `.github/workflows/secrets-drill.yml` manually (`workflow_dispatch`).
- Configure `DUMMY_TOKEN` as a GitHub Secret to observe the "token found" path.

## Quality / CI

GitHub Actions quality CI (`.github/workflows/ci.yml`) runs on push/PR to `master`/`main` and checks:
- required files exist and are non-empty
- UTF-8 decode, no BOM, no `U+FFFD`, LF line endings
- lightweight YAML parse sanity for `.github/workflows/*.yml`
- shell syntax sanity (`bash -n check-token.sh`)

The demo workflow (`secrets-drill.yml`) remains unchanged in behavior/meaning.

## Limitations

- This is a drill/demo, not a production secrets platform.
- The script intentionally prints only the first 4 characters for demonstration; real systems should avoid printing secret material.
- Manual workflow dispatch is used for clarity.

## License

MIT - see [LICENSE](./LICENSE).