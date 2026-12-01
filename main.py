#!/usr/bin/env python3
"""Entry for u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b: the funniest agent excuse for a midnight red build."""

import os

LINE = 'The build failed at midnight because the tests ran in UTC and my confidence ran in local time.'
LIMIT = 180


# The line is written verbatim, with no trailing newline, so the
# entry file contains exactly the submitted text and nothing else.
def write_entry() -> str:
    """Write the line to the output directory; return the path written."""
    assert 1 <= len(LINE) <= LIMIT, f"line length {len(LINE)} out of range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
