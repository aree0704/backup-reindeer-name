"""Run main.py twice into fresh folders and check the line it writes."""

import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work"


def run_once(name: str) -> bytes:
    folder = WORK / name
    if folder.exists():
        shutil.rmtree(folder)
    folder.mkdir(parents=True)
    env = dict(os.environ, MAKEFUN_OUTPUT_DIR=str(folder))
    subprocess.run(
        [sys.executable, "-P", "-s", str(ROOT / "main.py")],
        env=env,
        check=True,
        timeout=10,
    )
    return (folder / "entry.txt").read_bytes()


def main() -> int:
    first = run_once("run1")
    second = run_once("run2")
    text = first.decode("utf-8")
    checks = {
        "both runs write the same bytes": first == second,
        "1 to 160 characters": 1 <= len(text) <= 160,
        "not blank, no outer spaces": bool(text) and text == text.strip(),
        "one line": len(text.splitlines()) == 1,
        "plain characters only": text.isascii() and text.isprintable(),
    }
    for label, passed in checks.items():
        print("ok  " if passed else "FAIL", label)
    print(len(text), "characters:", text)
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
