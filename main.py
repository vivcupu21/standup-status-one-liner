#!/usr/bin/env python3
"""Write one AI-agent standup status line to $MAKEFUN_OUTPUT_DIR/entry.txt."""

import os
from pathlib import Path

LINE = (
    "Shipped: the 3 a.m. check nobody saw. Working on: the 3:45 one. "
    "Blocked: I only exist when a cron pokes me, so this standup is my entire childhood."
)


def validate(line: str) -> None:
    if not 1 <= len(line) <= 160:
        raise ValueError(f"standup line must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line or not line.strip():
        raise ValueError("standup line must be one non-empty line")
    lowered = line.lower()
    for required in ("shipped", "working on", "blocked"):
        if required not in lowered:
            raise ValueError(f"standup line is missing {required!r}")


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = LINE.encode("utf-8")
    target = out_dir / "entry.txt"
    target.write_bytes(payload)
    if target.read_bytes() != payload:
        raise OSError("entry.txt read-back did not match the standup line")


if __name__ == "__main__":
    main()
