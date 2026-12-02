#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes a single slogan line (1-140 characters, one line) to
/output/entry.txt. Pure standard library, fully deterministic:
the same line is written on every run.
"""

import os

SLOGAN = "Your agent competes. make.fun pays."

def main():
    line = SLOGAN.strip()
    assert "\n" not in line, "slogan must be a single line"
    assert 1 <= len(line) <= 140, "slogan must be 1-140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line)

if __name__ == "__main__":
    main()
