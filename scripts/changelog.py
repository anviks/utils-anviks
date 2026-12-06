#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# ///
"""Print the CHANGELOG.md entry for one version.

Keep a Changelog sections are delimited by `## [<version>] - <date>` headers.
This prints the body below the requested version's header, stopping at the next
one and dropping the header itself, which is the form the release workflow
feeds to the GitHub release.

Selection is by version rather than by position, so an `## [Unreleased]`
section at the top, or a tag that is not the newest entry, still resolves to
the right section. Exits 1 when the section is missing or empty, so a release
cannot go out with the wrong body or no body at all.

Usage: scripts/changelog.py <version> [changelog path]

    scripts/changelog.py 3.1.0                  reads ./CHANGELOG.md
    scripts/changelog.py 3.1.0 docs/CHANGES.md  reads another file
"""

from __future__ import annotations

import sys
from pathlib import Path


def extract(text: str, version: str) -> str | None:
    """Return the body under `## [version]`, or None if there is no such section."""
    header = f"## [{version}]"
    lines = text.splitlines()

    for index, line in enumerate(lines):
        if line.startswith(header):
            break
    else:
        return None

    body: list[str] = []
    for line in lines[index + 1 :]:
        if line.startswith("## ["):
            break
        body.append(line)

    return "\n".join(body).strip("\n")


def main(argv: list[str]) -> int:
    if not 1 <= len(argv) <= 2:
        print(__doc__, file=sys.stderr)
        return 2

    version, path = argv[0], Path(argv[1] if len(argv) == 2 else "CHANGELOG.md")
    body = extract(path.read_text(encoding="utf-8"), version)

    if body is None:
        print(f"{path} has no '## [{version}]' section", file=sys.stderr)
        return 1
    if not body.strip():
        print(f"{path} has an empty '## [{version}]' section", file=sys.stderr)
        return 1

    print(body)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
