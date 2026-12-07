---
name: release-evidence
description: Turn CI logs, local test results and manual checks into a ship, hold or not-verified decision for a specific software release. Use for go/no-go reviews, release candidates and pre-publication sign-off.
license: MIT
---

# Release evidence

Tie every claim to the exact candidate commit or artifact digest. A branch name, earlier successful build, or successful build of a different image is not evidence for the candidate.

1. Identify the release scope and candidate. Record the full Git commit and any independently versioned artifacts. Ask which checks are required if that is unclear; otherwise derive them from the repository's documented release policy.
2. Build an evidence table. For each required check, record the execution environment, command or workflow link, candidate identity, and observed result. A skipped test, missing access, or runner that could not exercise the intended boundary is **not verified**, not passed.
3. Compare claims to evidence. For example, local unit tests do not establish browser behavior, and passing container builds do not establish runtime isolation. Attach one reproducible next step to every blocker. Never include credentials, private logs, or unreleased source in a shareable report.
4. Give one decision: **hold** if a required check failed; **not verified** if a required check lacks matching evidence; **ship recommended** only if all required checks passed. Separate optional gaps from blockers. This is a recommendation, not permission to publish or deploy.

When using the accompanying repo's optional checker, supply a version-1 evidence manifest and run `python3 scripts/check_release.py MANIFEST`. It checks consistency, not whether a linked result is authentic. Read [the report template](report-template.md) for the expected summary.
