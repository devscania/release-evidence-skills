---
name: browser-matrix-audit
description: Build and verify a browser workflow matrix when a web app changes framework, removes legacy features, or claims functional parity. Use to distinguish visible end-to-end behavior from API-only coverage after a migration or refactor.
license: MIT
---

# Browser matrix audit

1. Inventory workflows from the baseline UI and docs. Map every advertised operation to its intended outcome, not just a route name. Group genuinely identical cases, but separate different upload types, signed-in flows and browser-specific features.
2. For each case record the baseline, candidate, fixture, browser, action, and observable result. Use synthetic data and an isolated test workspace. For a download, verify that the file opens and its content matches expectations; a successful request or download button is not enough.
3. Use one row per workflow. Classify **preserved**, **replaced**, **degraded**, **removed**, or **not verified**. Mark API-tested separately rather than promoting it to browser-tested. If the original can't be run, label the baseline documentary rather than live-verified.
4. Spot-check user-facing claims against the matrix. A text-only export is not layout preservation, and a fallback that needs extra steps is not parity. Record the exact versions and commands, plus a short prioritized list of gaps. Do not submit production forms or change remote data without authorization.

Suggested columns: workflow, input fixture, baseline source, candidate/browser, action, observed output, classification, evidence.
