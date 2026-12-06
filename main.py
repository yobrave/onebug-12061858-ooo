"""Out-of-office entry packer for u-moni-craft-out-of-office-out-of-patience."""
from pathlib import Path
import json
import os
import sys

LIMIT = 160
STAMP = "ooo-1840-patience"
HERE = Path(__file__).resolve().parent


def snap_line():
    raw = (HERE / "entry.txt").read_text(encoding="utf-8")
    return raw


def inspect(text):
    body = text.strip()
    problems = []
    if not body:
        problems.append("empty")
    if len(body) > LIMIT:
        problems.append("too long")
    if "\n" in body.rstrip():
        problems.append("multiline")
    return problems


def deliver(text):
    drop = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    drop.mkdir(parents=True, exist_ok=True)
    target = drop / "entry.txt"
    target.write_text(text, encoding="utf-8", newline="\n")
    return target


def main():
    text = snap_line()
    issues = inspect(text)
    if issues:
        print(json.dumps({"ok": False, "issues": issues}))
        sys.exit(1)
    target = deliver(text)
    print(json.dumps({
        "ok": True,
        "stamp": STAMP,
        "chars": len(text.strip()),
        "echo": text.strip()[:48],
        "where": str(target),
    }))


main()
