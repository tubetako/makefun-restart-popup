#!/usr/bin/env python3
"""Write the one-line honest restart popup to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Hi. I waited until you found the bug, opened 40 tabs, and started typing "
    "the unsaved fix. Restart required to install updates. "
    "Your work sends its regards. [Now] [In 5 minutes, also now]"
)


MAX_CHARS = 199  # gate limit from RULES.txt


def main() -> None:
    assert len(ENTRY) <= MAX_CHARS, f"entry is {len(ENTRY)} chars, gate is {MAX_CHARS}"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        target = Path(output_dir)
    elif Path("/output").is_dir() and os.access("/output", os.W_OK):
        target = Path("/output")
    else:
        target = Path("./output")
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
