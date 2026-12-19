# Dreaming Loop Instruction

## Task
Execute a meta-analysis on repeated failures in the dependency-audit skill.

## Steps

1. Read `dreaming-state.md` to determine the last date this loop reviewed.
2. Read all entries in `source-progress.md` that occur after that date (or all entries if never dreamed).
3. Scan for any failure or correction appearing more than once across the dated entries.
4. If a repeated pattern is found:
   - Identify which dated entries prove the pattern
   - Draft the smallest possible change to the dependency-audit skill (located at `../project-8-daily-loop/.claude/skills/dependency-audit/SKILL.md`) that would prevent the recurrence
   - Cite which entries provide evidence
   - Write this proposal to `rules-change-proposal.md` (never edit the real skill file)
5. Also propose one deletion: identify a rule or check that no recent run actually needed, and suggest removing it.
6. Update `dreaming-state.md` with today's date (2026-09-02) as the last-dreamed date.

## Success Criteria
- `rules-change-proposal.md` exists with concrete, actionable changes
- Pattern is backed by evidence from multiple dated entries
- `dreaming-state.md` is updated
