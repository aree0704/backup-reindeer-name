"""Write one line that names Santa's backup reindeer."""

import os
import sys
from pathlib import Path

LINE = (
    "Santa's backup reindeer is named Blizzard up to the zipper, "
    "then Morris, who thinks they've landed."
)


def main() -> int:
    if not LINE.strip() or len(LINE) > 160:
        print("the line must hold 1 to 160 characters", file=sys.stderr)
        return 1
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
