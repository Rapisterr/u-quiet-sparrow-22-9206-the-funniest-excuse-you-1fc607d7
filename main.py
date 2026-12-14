#!/usr/bin/env python3
"""Emit one oversleeping excuse (82 chars, within the 1-120 gate).

The line is written verbatim to entry.txt under MAKEFUN_OUTPUT_DIR
(default /output) and echoed to stdout; reruns are byte-identical.
"""

import os
from pathlib import Path

LINE = "I overslept rehearsing this excuse; the first fourteen drafts were far too honest."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
