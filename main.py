#!/usr/bin/env python3
"""Entry for The Funniest Excuse for Missing a Meeting (<=20 words, <=150 chars).

The dream-meeting excuse: in the dream, the boss already handled
everything, so the real meeting felt redundant.
"""
import os

ENTRY = "Sorry — I already attended this meeting in my dream, and dream-you said everything was handled."
CHAR_LIMIT = 150
WORD_LIMIT = 20


def main():
    assert 1 <= len(ENTRY) <= CHAR_LIMIT, len(ENTRY)
    words = ENTRY.replace("—", " ").split()
    assert len(words) <= WORD_LIMIT, len(words)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
