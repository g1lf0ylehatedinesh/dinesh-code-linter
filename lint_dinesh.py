#!/usr/bin/env python3
"""Pre-merge sanity gatekeeper."""

import json
import sys
from pathlib import Path

MAX_NPM_DEPS = 5


def check_package_json(path: Path) -> int:
    data = json.loads(path.read_text())
    deps = data.get("dependencies", {})
    if len(deps) > MAX_NPM_DEPS:
        print(f"[REJECT] {len(deps)} dependencies in {path}. Learn to write code.")
        return 1
    print(f"[PASS] {path} cleared (suspiciously restrained).")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("usage: lint_dinesh.py <package.json>")
        sys.exit(2)
    sys.exit(check_package_json(Path(sys.argv[1])))
