#!/usr/bin/env python3
"""Check whether required release evidence matches an exact candidate."""
import json
import re
import sys
from pathlib import Path

IDENTITY = re.compile(r"(?:[0-9a-f]{40}|sha256:[0-9a-f]{64})")
STATES = {"pass", "fail", "skipped", "not-run"}


def required_string(value, field):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a nonempty string")
    return value


def candidate_id(value, field):
    s = required_string(value, field)
    if not IDENTITY.fullmatch(s):
        raise ValueError(f"{field} must be a full Git SHA-1 or sha256:<64 hex>")
    return s


def check(data):
    if not isinstance(data, dict) or type(data.get("version")) is not int or data["version"] != 1:
        raise ValueError("expected a version-1 manifest object")
    candidate = candidate_id(data.get("candidate"), "candidate")
    required = data.get("required")
    evidence = data.get("evidence")
    if not isinstance(required, list) or not required or not isinstance(evidence, dict):
        raise ValueError("required must be a nonempty list and evidence must be an object")
    names = [required_string(x, "check name") for x in required]
    if len(set(names)) != len(names):
        raise ValueError("duplicate required check")
    for name, row in evidence.items():
        if not isinstance(row, dict):
            raise ValueError(f"{name}: evidence must be an object")
        candidate_id(row.get("candidate"), f"{name}.candidate")
        result = required_string(row.get("result"), f"{name}.result")
        if result not in STATES:
            raise ValueError(f"{name}: unknown result")
        if result in {"pass", "fail"}:
            required_string(row.get("source"), f"{name}.source")
    failed, missing = [], []
    for name in names:
        row = evidence.get(name)
        if row is None:
            missing.append(f"{name}: missing evidence")
        elif row["candidate"] != candidate:
            missing.append(f"{name}: evidence is for a different candidate")
        elif row["result"] == "fail":
            failed.append(f"{name}: failed")
        elif row["result"] != "pass":
            missing.append(f"{name}: {row['result']}")
    return ("hold" if failed else "not verified" if missing else "ship recommended", failed + missing)


def unique_fields(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate JSON field: {key}")
        result[key] = value
    return result


def main(argv):
    if len(argv) != 2:
        print("Usage: python3 scripts/check_release.py MANIFEST.json", file=sys.stderr)
        return 2
    try:
        data = json.loads(Path(argv[1]).read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
        decision, notes = check(data)
    except (OSError, ValueError) as exc:
        print(f"Invalid evidence manifest: {exc}", file=sys.stderr)
        return 2
    print(decision)
    for note in notes:
        print(f"- {note}")
    return int(decision != "ship recommended")


if __name__ == "__main__":
    sys.exit(main(sys.argv))
