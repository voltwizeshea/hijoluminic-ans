#!/usr/bin/env python3
"""Replace all non-ASCII characters in demo files with ASCII equivalents."""

import sys

FILES = [
    "tools/demo_zeroday_encrypted.py",
    "tools/demo_bci_encrypted.py",
]

REPLACEMENTS = {
    "\u2014": "--",   # em dash
    "\u2013": "-",    # en dash
    "\u2192": "->",   # right arrow
    "\u2190": "<-",   # left arrow
    "\u2018": "'",    # left single quote
    "\u2019": "'",    # right single quote
    "\u201c": '"',    # left double quote
    "\u201d": '"',    # right double quote
    "\u2026": "...",  # ellipsis
    "\u2022": "*",    # bullet
    "\u2713": "[OK]", # check mark
    "\u2714": "[OK]",
    "\u2716": "[X]",
    "\u274c": "[X]",
    "\u26a0": "[WARN]",
    "\u2757": "[!]",
    "\u25cf": "O",
    "\u25b6": ">",
    "\u25c0": "<",
    "\u2500": "-",    # box drawing horizontal
    "\u2502": "|",    # box drawing vertical
    "\u250c": "+",    # box drawing top-left
    "\u2510": "+",    # box drawing top-right
    "\u2514": "+",    # box drawing bottom-left
    "\u2518": "+",    # box drawing bottom-right
    "\u251c": "+",    # box drawing left T
    "\u2524": "+",    # box drawing right T
    "\u252c": "+",    # box drawing top T
    "\u2534": "+",    # box drawing bottom T
    "\u253c": "+",    # box drawing cross
    "\u2550": "=",    # double line horizontal
    "\u2551": "|",    # double line vertical
    "\u2554": "+",    # double line top-left
    "\u2555": "+",
    "\u2556": "+",
    "\u2557": "+",    # double line top-right
    "\u2558": "+",
    "\u2559": "+",
    "\u255a": "+",    # double line bottom-left
    "\u255b": "+",
    "\u255c": "+",
    "\u255d": "+",    # double line bottom-right
    "\u255e": "+",
    "\u255f": "+",
    "\u2560": "+",
    "\u2561": "+",
    "\u2562": "+",
    "\u2563": "+",
    "\u2564": "+",
    "\u2565": "+",
    "\u2566": "+",
    "\u2567": "+",
    "\u2568": "+",
    "\u2569": "+",
    "\u256a": "+",
    "\u256b": "+",
    "\u256c": "+",
}

for fpath in FILES:
    try:
        with open(fpath, "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        print(f"NOT FOUND: {fpath}")
        continue

    for old, new in REPLACEMENTS.items():
        content = content.replace(old, new)

    # Check for remaining non-ASCII
    remaining = set()
    for ch in content:
        if ord(ch) > 127:
            remaining.add(ch)

    with open(fpath, "w", encoding="utf-8") as f:
        f.write(content)

    if remaining:
        print(f"{fpath}: {len(remaining)} REMAINING Unicode:")
        for ch in sorted(remaining, key=ord):
            print(f"  U+{ord(ch):04X} rep={repr(ch)}")
    else:
        print(f"{fpath}: ALL CLEAN")

print("\nDone.")
