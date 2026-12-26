"""Write one line that names Santa's backup reindeer."""

import os
import sys
from pathlib import Path

LINE = (
    "Santa's backup reindeer is named Soup. "
    "He makes it for Rudolph's colds, and it always works, "
    "which is why you've never heard of him."
)


def problem(line: str) -> str:
    """Say what is wrong with the line, or nothing if it can be written."""
    if not line.strip():
        return "the line is blank"
    if len(line) > 160:
        return f"the line has {len(line)} characters, the most is 160"
    if len(line.splitlines()) != 1:
        return "the text is more than one line"
    return ""


def main() -> int:
    wrong = problem(LINE)
    if wrong:
        print(wrong, file=sys.stderr)
        return 1
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(LINE.encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
