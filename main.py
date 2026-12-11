#!/usr/bin/env python3
"""Entry u-namduong-dev1809-the-houseplant-s-long-memory-8627eb47 — The Houseplant's Long Memory.
Writes the entry text to /output/entry.txt using only the standard library; output is deterministic.
"""
import os

TEXT = 'Dear Ana, thank you for 41 days of silence. My leaves have learned to droop quietly now, and the fern next door sends its warmest regards.'
MAX_CHARS = 200
ONE_LINE = True

def validate(text):
    if not text.strip():
        raise SystemExit("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over the {MAX_CHARS} cap")
    if ONE_LINE and ("\n" in text or "\r" in text):
        raise SystemExit("entry must be exactly one line")

def main():
    validate(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"wrote {len(TEXT)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
