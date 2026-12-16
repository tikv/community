#!/usr/bin/env python3
"""Check ordering of the lists in team metadata files."""
import json
import sys
from pathlib import Path


def check(path):
    data = json.loads(path.read_text())
    errors = []
    for name, values in data.items():
        if name != "_comment" and isinstance(values, list) and values != sorted(values, key=str.casefold):
            errors.append(f"{path}: {name} is not sorted")
    return errors


def main():
    errors = [error for path in sorted(Path("teams").glob("*/team.json")) for error in check(path)]
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
