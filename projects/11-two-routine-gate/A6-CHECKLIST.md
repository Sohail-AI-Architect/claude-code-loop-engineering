# A6 Checklist: Two-Routine Gate

## (a) Connectors Pruned

Each workflow declares only the permissions it actually needs:

- **routine-a.yml**: `contents: write` — required to create branch, write file, commit, and push
- **routine-b.yml**: `contents: write` — required to read, update CHANGELOG.md, commit, and push

No other permissions are granted.

## (b) Unrestricted Pushes Off

routine-b.yml accepts only the specific repository_dispatch event type `approved-by-human`:

```yaml
on:
  repository_dispatch:
    types: [approved-by-human]
```

This prevents routine-b from running on generic pushes or unintended triggers. It only executes when explicitly fired via the GitHub API with the correct event type.

## (c) State File Chosen

The two state files form the audit trail:

1. **draft-proposal.md** — Created by Routine A, contains the proposed change in plain text
2. **CHANGELOG.md** — Created/appended to by Routine B, records each approval with timestamp

This allows external systems (or humans reviewing the repo) to:
- See what change was proposed (draft-proposal.md)
- See what was approved and when (CHANGELOG.md)
- Trace the full lifecycle of each decision
