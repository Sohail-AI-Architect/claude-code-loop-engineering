---
name: fix-and-review
description: Draft a fix for a bug in an isolated branch/worktree, then run an independent reviewer step that approves (PASS) or rejects (FAIL) before opening a PR.
---

# Fix and Review Skill

Use this workflow to reliably isolate bug fixing and enforce strict reviewer verification before creating a pull request.

## Workflow Overview

1. **Implementer Step**: Draft a bug fix in an isolated worktree/branch.
2. **Reviewer Step**: Independently run tests and evaluate the code. Respond with `PASS` or `FAIL`. Only open a PR on `PASS`.

---

## 1. Implementer Step (Draft Fix)

1. Create and switch to a dedicated worktree or branch for the fix:
   - Branch format: `fix/<issue-name>`
   - Alternatively, use `EnterWorktree` for isolated environment work.
2. Run `pytest` to observe and verify the failing test case.
3. Apply the minimal necessary fix in `calc.py`.
4. Re-run `pytest` locally to confirm the fix addresses the failing test without breaking existing functionality.
5. Commit the fix with a descriptive commit message.

---

## 2. Reviewer Step (Verify & Decide)

1. Check out the fix branch/worktree in a reviewer execution context.
2. Execute the test suite independently:
   ```bash
   pytest
   ```
3. Inspect the git diff and test output:
   - **FAIL**: If any tests fail, edge cases are missed, or regressions are introduced:
     - Output `FAIL` along with detailed output and root-cause feedback.
     - Do **NOT** open a pull request. Send feedback back to the implementer step for refinement.
   - **PASS**: If all tests pass cleanly and the diff is sound:
     - Output `PASS` with a short summary of verification results.
     - Push the branch and open a Pull Request (e.g. using `gh pr create`).
