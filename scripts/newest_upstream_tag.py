#!/usr/bin/env python3
"""Print NuvioTV's newest release tag (by version, betas included).

    python3 scripts/newest_upstream_tag.py https://github.com/NuvioMedia/NuvioTV

Tags look like 1.2.0-beta.10 or 1.1.1; anything else is ignored. Ordering follows semver, the
same order the app's updater uses (1.2.0-beta.9 < 1.2.0-beta.10 < 1.2.0).
"""
from __future__ import annotations

import re
import subprocess
import sys

TAG = re.compile(r"^v?(\d+)\.(\d+)\.(\d+)(?:-([0-9A-Za-z.-]+))?$")


def sort_key(tag: str):
    match = TAG.match(tag)
    assert match
    major, minor, patch, pre = match.groups()
    # A release sorts after its prereleases; identifiers compare numerically when numeric.
    pre_key = (1,) if not pre else (0,) + tuple(
        (0, int(part), "") if part.isdigit() else (1, 0, part) for part in pre.split(".")
    )
    return (int(major), int(minor), int(patch), pre_key)


def newest(tags: list[str]) -> str:
    valid = [tag for tag in tags if TAG.match(tag)]
    if not valid:
        raise SystemExit("no release tags found upstream")
    return max(valid, key=sort_key)


def main() -> int:
    url = sys.argv[1]
    out = subprocess.run(
        ["git", "ls-remote", "--tags", "--refs", url], check=True, capture_output=True, text=True
    ).stdout
    tags = [line.split("refs/tags/", 1)[1] for line in out.splitlines() if "refs/tags/" in line]
    print(newest(tags))
    return 0


if __name__ == "__main__":
    sys.exit(main())
