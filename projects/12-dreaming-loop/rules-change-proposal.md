# Rules Change Proposal

## Repeated Pattern Detected

**Issue**: Version comparison for 'flask' package produces ambiguous results when comparing post-release versions (e.g., 1.0.2 vs 1.0.2.post1).

**Evidence**:
- **2026-09-04**: Reviewer flagged ambiguous version comparison for flask (1.0.2 vs 1.0.2.post1 format not clearly handled)
- **2026-09-05**: Same reviewer flag - flask version comparison ambiguity recurred

This is a critical pattern: the skill's version comparison logic does not properly normalize PEP 440 post-release version strings before comparison, leading to false ambiguities in the Reviewer phase.

## Proposed Change to dependency-audit Skill

**Location**: `../project-8-daily-loop/.claude/skills/dependency-audit/SKILL.md`

**Change**: Add explicit normalization step in the Reviewer phase to handle PEP 440 version formats.

**Specific addition to Phase 2 (Reviewer)**:
- Before comparing versions, normalize both strings using PEP 440 rules (strip `.post` suffixes when comparing base versions, or use packaging.version.Version for canonical comparison)
- Document that post-release versions (1.0.2.post1) are treated as equivalent to their base version (1.0.2) for the purposes of "outdated" determination

**Rationale**: The repeated flagging on 2026-09-04 and 2026-09-05 shows the Reviewer is catching the same ambiguity twice, indicating the implementer phase is not normalizing versions before comparison.

## Proposed Deletion

**Rule to remove**: The generic "Verify all packages were checked" bullet in Phase 2 Reviewer instructions. 

**Reason**: No recent runs (2026-09-02 through 2026-09-05) flagged missing package checks - all corrections were about version format handling, not missing packages. This check adds overhead without catching real issues in the current pipeline.

## Next Steps
- Implement the version normalization in the skill's reference comparison logic
- Update Phase 2 instructions to clarify PEP 440 handling
- Re-run the audit with the corrected skill
