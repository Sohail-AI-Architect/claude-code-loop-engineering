# Project Notes: Git Branches as Connector

## Architecture

This project uses **git branches** as a lightweight "connector" instead of a full PR/CI setup (which would require paid GitHub Actions from Project 6).

### Why Branches Instead of Worktrees?
- Dependency audits are self-contained, single-file updates (progress.md only)
- No need for isolated worktrees per package
- One branch per day's audit run is sufficient
- Simpler, lighter than Project 6's full PR infrastructure

### Workflow
1. Main development on `main` branch
2. For each daily audit run, create a branch: `audit/YYYY-MM-DD`
3. Run the skill, update progress.md
4. Commit on the audit branch
5. Return to main (branch is kept as an audit trail)

### No Auto-Merge
- Branches are **not automatically merged** back to main
- Each audit branch stands as a self-contained log entry
- This mimics a PR workflow without requiring Actions infrastructure

### Example
```bash
git checkout -b audit/2026-09-02
# Run audit, update progress.md
git add progress.md
git commit -m "audit: 2026-09-02 — found 2 outdated packages"
git checkout main
```

### Benefits
- Full git history of all audits
- Easy to review what changed on each audit day
- No overhead of merge requests or CI
- Clean, predictable commit messages
- Scales to multiple daily checks if needed (one branch per check)

## See Also
- [Project 7](../project-7-observability/) for observability loop
- [Project 6](../project-6-cicd/) for full PR infrastructure reference
