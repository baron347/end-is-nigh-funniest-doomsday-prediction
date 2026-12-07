#!/usr/bin/env python3
"""Write the chosen one-line doomsday prediction to /output/entry.txt.

Competition: u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b
Stdlib only, no network, deterministic: the exact same bytes every run.
"""
import os

ENTRY = "March 14, 2032: pi finally repeats itself, mathematicians declare the universe mathematically invalid and switch it off."

def check_entry():
    assert 1 <= len(ENTRY) <= 200
    assert ENTRY.strip()
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

def main():
    check_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
