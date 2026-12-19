# Daily Dependency Audit Prompt

## Instructions

1. **Read progress.md** to understand what packages have already been flagged in prior runs. Never flag the same package twice.

2. **Run the dependency-audit skill** to check `requirements.txt`:
   - Use the implementer step to identify outdated packages
   - Use the reviewer step to verify accuracy

3. **Collect results**:
   - From implementer: list of outdated packages found (if any)
   - From reviewer: PASS or FAIL verdict

4. **Update progress.md** by appending a new entry under "## Daily Runs":
   ```
   ### 2026-09-XX
   - **Found**: [list new packages or "none"]
   - **Verdict**: PASS / FAIL
   ```
   - Only include packages NOT previously listed in an earlier dated entry
   - If no new outdated packages are found, write "Found: none"
   - If reviewer says FAIL, include a note: "Audit failed — [brief reason from reviewer]"

5. **Never fail silently**: If any step errors, retry up to 3 times. If still failing, abort and note the blocker in progress.md.

## Notes
- Outdated packages are those where current version < latest known version (see `.claude/skills/dependency-audit/reference.md`)
- Reviewer must grade the audit; do not skip this step
- Commit changes to git after updating progress.md
