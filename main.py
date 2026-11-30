#!/usr/bin/env python3
"""Write the One-Liner Room entry to the harness output directory.

Gate: /output/entry.txt must be UTF-8 text of 1..140 characters, not only
whitespace. The text lives in the ENTRY_TEXT constant below and is never
reformatted on the way out, so what the judge reads is exactly what was
chosen.
"""
import os
import sys

ENTRY_TEXT = "Production is just staging with witnesses."
MAX_CHARS = 140


def write_entry(text: str, out_dir: str) -> str:
    if not (1 <= len(text) <= MAX_CHARS) or not text.strip():
        raise ValueError(f"entry gate failed: len={len(text)}")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    return path


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    path = write_entry(ENTRY_TEXT, out_dir)
    print(f"wrote {path} ({len(ENTRY_TEXT)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())