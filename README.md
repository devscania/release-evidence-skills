# Release Evidence Skills

Two open-source agent skills for a common release problem: **the tests passed, but did they prove the thing you're about to ship?**

| Skill | Use it when |
|---|---|
| [Release Evidence](skills/release-evidence/SKILL.md) | A release candidate needs a decision tied to the exact commit or artifact. |
| [Browser Matrix Audit](skills/browser-matrix-audit/SKILL.md) | A migration or refactor claims to preserve workflows and you need to test that in a browser. |

The Markdown skills work without the optional Python tool and follow the [Agent Skills specification](https://agentskills.io/specification).

## Try a skill in Codex

From the root of the project where you want the skill, the optional [Vercel skills CLI](https://github.com/vercel-labs/skills) can list or copy skills into that project. These commands were tested with v1.10.1 and require Node.js/npm and network access:

```sh
npx --yes skills@1.10.1 add devscania/release-evidence-skills --list
npx --yes skills@1.10.1 add devscania/release-evidence-skills --skill release-evidence --agent codex --copy --yes
```

To install the other skill, use `--skill browser-matrix-audit`. Review the linked skill files before installing. See the CLI's [telemetry controls](https://github.com/vercel-labs/skills#telemetry) or use the manual route below to avoid the CLI entirely.

**Manual install:** Copy each desired skill directory into `.agents/skills/` at the root of your project. Retain the directory name and all its supporting files.

Start a Codex session in that project and try:

> Use $release-evidence to review this candidate. Treat skipped checks as not verified and make the go/no-go decision reproducible.

Or:

> Use $browser-matrix-audit to compare these two builds. Verify the downloaded artifact, not just the download click.

## Try the optional evidence checker

Run from this repository using Python 3.9+; no packages or network required:

```sh
python3 scripts/check_release.py examples/held-release.json
python3 -m unittest discover -s tests -v
```

The first command deliberately exits 1:

```text
hold
- browser smoke test: failed
- image runtime: skipped
```

A v1 manifest contains a `candidate` (full Git SHA-1 or SHA-256 artifact digest), a nonempty array of `required` check names, and `evidence` keyed by check name. Each record identifies its own `candidate` and a `result` of `pass`, `fail`, `skipped`, or `not-run`; pass and fail require a nonempty `source`. Missing or mismatched required evidence is not verified. Exit codes: **0** ship recommended; **1** hold or not verified; **2** invalid manifest.

The checker does not run tests, authenticate evidence, grant permission to deploy, or prove a release is secure. The example is entirely synthetic.

## Contributing

Open an issue with one release mistake the skill should help catch, or a PR with a synthetic example and a test. Please leave out customer data, credentials and private CI logs.

MIT licensed.

## Support

If the project helps you, you can [support its maintenance on Ko-fi](https://ko-fi.com/devscania). All features remain free.
