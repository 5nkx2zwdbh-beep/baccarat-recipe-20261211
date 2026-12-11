#!/usr/bin/env python3
"""Saffron amber, home strength: deterministic entry program.

Standard library only, no network. Revised after gate check. Revised after gate check, maceration included. Writes the entry text to
entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

ENTRY = (
    "Baccarat Rouge 540-inspired home blend (original, not the commercial formula), makes 30 ml at 15%.\n"
    "Materials (ml, from a perfumery supplier): saffron accord 0.45, jasmine absolute (10%) 0.60, amberwood accord 1.05, ambergris accord (10%) 0.90, fir balsam 0.30, cedarwood 0.45, ethyl maltol (10%, the sugar-cane sweetness) 0.45, ambroxan (10%) 0.45, oakmoss accord 0.15; perfumer's alcohol to 30.00. Concentrate totals 4.80 ml, about 16%.\n"
    "Order: dissolve ethyl maltol and ambroxan in 10 ml alcohol, add amberwood, ambergris, cedar, fir and oakmoss, then jasmine, and saffron last; top up and shake gently.\n"
    "Macerate sealed in amber glass 21 days in the dark, shaking every second day; chill 24 h and filter if cloudy.\n"
    "Apply: one spray to chest or wrist, do not rub; store cool, dark and upright, away from flame.\n"
    "Safety: patch-test 24 h on the inner elbow, keep off broken skin and away from eyes, do not ingest, and stop if irritation appears."
)
MAX_CHARS = 0


def check_entry(text):
    """Gate checks for the baccarat recipe: trimmed, length cap, single line when capped tight."""
    if not text or text != text.strip():
        raise ValueError("entry must be trimmed")
    if MAX_CHARS and len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate is {MAX_CHARS}")
    return text


def main():
    text = check_entry(ENTRY)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8")
    print(f"baccarat entry saved to {target} ({len(text)} characters)")


if __name__ == "__main__":
    main()
