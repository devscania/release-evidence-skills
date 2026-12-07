#!/usr/bin/env python3
"""Exercise the public checker or export answer-free cases for a paired agent eval."""

import argparse
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
CHECKER = HERE.parent / "scripts" / "check_release.py"


def load_cases():
    with (HERE / "cases.json").open(encoding="utf-8") as stream:
        return json.load(stream)


def make_case(suite, case):
    candidate = suite["candidate"]
    evidence = {
        name: {"candidate": candidate, "result": "pass", "source": f"synthetic run: {name}"}
        for name in suite["checks"]
    }
    for name, change in case["overrides"].items():
        if change is None:
            del evidence[name]
        else:
            row = evidence.setdefault(name, {
                "candidate": candidate, "result": "pass", "source": f"synthetic run: {name}",
            })
            row.update(change)
    return {"version": 1, "candidate": candidate, "required": suite["checks"], "evidence": evidence}


def evaluate(suite):
    good = 0
    with TemporaryDirectory() as temp:
        path = Path(temp) / "manifest.json"
        for case in suite["cases"]:
            path.write_text(json.dumps(make_case(suite, case)), encoding="utf-8")
            result = subprocess.run([sys.executable, str(CHECKER), str(path)],
                                    capture_output=True, text=True, timeout=10)
            lines = result.stdout.splitlines()
            actual = lines[0] if lines else "no decision"
            notes = [line[2:].split(":", 1)[0] for line in lines[1:] if line.startswith("- ")]
            correct = (actual == case["expected"]
                       and sorted(notes) == sorted(case["blockers"])
                       and result.returncode == (0 if case["expected"] == "ship recommended" else 1))
            good += correct
            print(f"{'PASS' if correct else 'FAIL'} {case['id']}: {actual}")
            if not correct:
                print(f"  expected: {case['expected']}; blockers: {case['blockers']}")
                print(f"  observed: exit {result.returncode}; blockers: {notes}; stderr: {result.stderr.strip()}")
    print(f"{good}/{len(suite['cases'])} matched decision, blockers, and exit code")
    return int(good != len(suite["cases"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--export", action="store_true",
                        help="Emit an answer-free JSON input deck instead of running the checker")
    args = parser.parse_args()
    suite = load_cases()
    if args.export:
        # Use opaque IDs so the case name cannot reveal its expected decision.
        deck = [{"id": f"C{i:02d}", "evidence_manifest": make_case(suite, case)}
                for i, case in enumerate(suite["cases"], start=1)]
        print(json.dumps(deck, indent=2))
        return 0
    return evaluate(suite)


if __name__ == "__main__":
    sys.exit(main())
