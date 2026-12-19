# Budget and Cost Estimate

## Execution Rules

- **Max 3 attempts per run**: If the audit or review fails, retry up to 3 times. If still failing after 3 attempts, abort and note the blocker.
- **No silent failures**: Every run must result in either an updated progress.md or a documented error.

## Token and Cost Estimate

### Per-Run Breakdown

**Files read:**
- `requirements.txt`: ~50 tokens (4 packages, simple format)
- `progress.md`: ~200 tokens (grows daily, assume ~10 entries after 10 days = 500 tokens)
- `.claude/skills/dependency-audit/reference.md`: ~150 tokens (reference table)
- **Total read**: ~400 tokens/run

**Processing:**
- Implementer agent: check 4 packages against reference, generate audit report = ~600 tokens
- Reviewer agent: review audit report, verify findings, output PASS/FAIL = ~400 tokens
- **Total processing**: ~1000 tokens

**Output:**
- Updated progress.md with new entry = ~100 tokens
- Git commit message and metadata = ~50 tokens
- **Total write**: ~150 tokens

**Per-run total: ~1550 tokens**

### Cost per Run (est.)
Assuming Haiku pricing at ~$0.80 per 1M input tokens, ~$4.00 per 1M output tokens:
- Input: ~1000 tokens × $0.80/1M = $0.0008
- Output: ~550 tokens × $4.00/1M = $0.0022
- **~$0.003 per run** (0.3 cents)

### Daily and Monthly
- **1 run per day**: $0.003/day ≈ $0.09/month
- **Sustainable indefinitely** at this cost

## Assumptions
- Requirements.txt remains ~4 packages
- Progress.md grows ~5-10 lines per month
- No major refactoring of skill structure
- Reference.md stays under 200 tokens
