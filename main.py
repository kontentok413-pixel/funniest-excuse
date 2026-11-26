#!/usr/bin/env python3
"""Write the excuse line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os
from pathlib import Path

# One line, 102 characters (103 with the trailing newline the gate counts).
LINE = "My presence is required at a meeting about why I attend too many meetings, so I have to miss this one."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
