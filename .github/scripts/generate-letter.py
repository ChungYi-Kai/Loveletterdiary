#!/usr/bin/env python3
"""Generate one daily love letter from the rotating list.

Usage: generate-letter.py YYYY-MM-DD

Picks entry (days since 2025-08-06) % len(entries) from love-letters.json,
so every day gets a different letter and nothing repeats within a 31-day
cycle. The count is continuous (not day-of-year), so it never collides
across a New Year.
Writes letters/YYYY-MM-DD.html in the same 3-line format the old workflow
produced, so the site needs no changes.
"""

import json
import os
import sys
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
REPO_ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
ANCHOR = date(2025, 8, 6)  # first letter; also the site's day counter anchor


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: generate-letter.py YYYY-MM-DD", file=sys.stderr)
        return 2

    try:
        day = date.fromisoformat(sys.argv[1])
    except ValueError:
        print(f"invalid date: {sys.argv[1]}", file=sys.stderr)
        return 2

    with open(os.path.join(REPO_ROOT, "love-letters.json"), encoding="utf-8") as f:
        entries = json.load(f)

    index = (day - ANCHOR).days % len(entries)
    entry = entries[index]

    letters_dir = os.path.join(REPO_ROOT, "letters")
    os.makedirs(letters_dir, exist_ok=True)

    out_path = os.path.join(letters_dir, f"{day.isoformat()}.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"<h2>{day.isoformat()} 的情書</h2>\n")
        f.write(f"<p>{entry['text']}</p>\n")
        f.write(f"<p>🎵 {entry['song']}</p>\n")

    print(f"wrote {out_path} (entry {index + 1}/{len(entries)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
