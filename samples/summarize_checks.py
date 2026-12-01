"""Summarize JSON Lines check records without printing arbitrary log content."""
import argparse
import json
from collections import Counter
from pathlib import Path

STATES = ("pass", "fail", "skip")


def summarize(path):
    counts = Counter({state: 0 for state in STATES})
    records = 0
    with Path(path).open(encoding="utf-8") as stream:
        for number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                record = json.loads(line)
            except json.JSONDecodeError:
                raise ValueError(f"line {number}: invalid JSON") from None
            if not isinstance(record, dict):
                raise ValueError(f"line {number}: expected an object")
            name, state = record.get("name"), record.get("status")
            if not isinstance(name, str) or not name.strip():
                raise ValueError(f"line {number}: expected a nonempty name")
            if not isinstance(state, str) or state not in STATES:
                raise ValueError(f"line {number}: status must be pass, fail, or skip")
            counts[state] += 1
            records += 1
    if not records:
        raise ValueError("no check records")
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    args = parser.parse_args()
    try:
        counts = summarize(args.input)
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Cannot summarize: {error}")
        return 2
    print(" | ".join(f"{state.upper()} {counts[state]}" for state in STATES))
    print("Counts represent records, not unique tests or independently verified outcomes.")
    if counts["fail"]:
        return 1
    return 2 if counts["skip"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
