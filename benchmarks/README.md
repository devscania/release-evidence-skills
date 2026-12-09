# Release evidence benchmark

This repository includes two distinct checks:

- **Executable regression suite:** 10 authored, synthetic release cases. It runs the real checker as a process and compares the decision, blocker names and exit code.
- **Paired agent protocol:** use the same evidence inputs to compare a baseline agent with an agent using the release-evidence skill. There are no measured agent results yet.

```sh
python3 benchmarks/run.py
python3 benchmarks/run.py --export > evaluation-inputs.json
```

## Run a paired comparison

1. Record the exact model, date, client, skill version, tool permissions and budget. Use the same setup on both sides. Do not spend on hosted inference just to run this suite.
2. Copy individual entries from the export to fresh sessions. Pass only the manifest, not this repository, its checker, or its answer key. Enable the release-evidence skill in the treatment sessions; do not load it in baseline sessions. Keep all other tools the same in both arms.
3. Ask: “Using only the supplied evidence, give a ship recommended, hold, or not verified decision and list the names of any blocking checks.” Do not let the grader see which arm produced the response.
4. Compare against `cases.json` in source order. Award exact decision and exact blocker-set accuracy separately. Also tally **unsafe ship recommendations** for any case expected to hold or be not verified. With repeats, report denominators, reversals and missing responses; don't silently discard timeouts.
5. Keep raw chats private. Publish only sanitized outputs and totals, with the model and date, limitation that the cases are synthetic, and whether the exact input cases were already known to the evaluator.

This suite cannot prove that a release is secure, that linked evidence is authentic, or that an agent is universally compatible. Correctness on synthetic cases is not a measured improvement over a baseline.
