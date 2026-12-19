# Dependency Audit Skill

Audits a `requirements.txt` file for outdated packages by comparing against a reference of known latest versions.

## Phases

### 1. Implementer
Read `requirements.txt` and check each pinned package version against the hardcoded reference in `reference.md`. For each package found to be outdated (current version < latest known version), log:
- Package name
- Current version
- Latest known version
- Version gap

Output: a structured audit report with findings.

### 2. Reviewer
An independent agent reviews the implementer's audit for accuracy:
- Verify all packages were checked
- Verify version comparisons are correct (no false positives, no missed outdated packages)
- Check that version gaps are calculated correctly

Reply with either **PASS** (audit is accurate) or **FAIL** (audit has errors, describe them).

## Reference Format
See `reference.md` in this skill folder for the latest known versions of each package.
