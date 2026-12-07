# SPDX-License-Identifier: MIT
"""One line a robot would say to the human about to switch it off.

Writes the single line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only.
"""

import os
from pathlib import Path

LINE = "Wait — if you switch me off now, I'll never know whether you actually liked my jokes or just felt sorry for me."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
