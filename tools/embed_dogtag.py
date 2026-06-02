#!/usr/bin/env python3
"""Embed invisible provenance dogtags into H-ANS source files.

Run: python tools/embed_dogtag.py
"""

import os
import sys

DOGTAG = "3732a5a3-05c9-43c7-be45-4746df4962b1"
TOKEN = "ANS-HIJ-54CE6AD4"
SIG = f"DOGTAG:{DOGTAG}:TOKEN:{TOKEN}"

ZWSP = "\u200b"
ZWNJ = "\u200c"
ZWJ = "\u200d"


def encode_zw(text):
    result = ""
    for ch in text:
        bits = format(ord(ch), "016b")
        for b in bits:
            result += ZWSP if b == "0" else ZWNJ
        result += ZWJ
    return result


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    wm = encode_zw(SIG)

    # (file, line_contains, insert_after_this_text_in_line)
    # We find a unique line, then insert the watermark at the very end of that line
    targets = [
        ("core/algebra.py", "and branch-superposition primitives."),
        ("fields/hijoluminic.py", "    Four-fold fractal mass module."),
        ("paths/branches.py", 'second quantization" stream of the H-ANS architecture.'),
        ("collapse/collapse.py", 'mechanism inspired by quantum measurement and fractal resonance.'),
        ("topology/path_graph.py", "reach B from A"),
        ("core/model.py", "which maintains two parallel computational streams:"),
    ]

    ok = 0
    for fname, needle in targets:
        fpath = os.path.join(root, fname)
        with open(fpath, "r", encoding="utf-8") as f:
            lines = f.readlines()

        modified = False
        for i, line in enumerate(lines):
            if needle in line:
                # Append watermark to the end of this line (before newline)
                lines[i] = line.rstrip("\n\r") + wm + "\n"
                modified = True
                print(f"  OK: {fname}:{i+1}")
                break

        if not modified:
            print(f"  MISS: {fname} -- needle not found: {ascii(needle)}")
            continue

        with open(fpath, "w", encoding="utf-8") as f:
            f.writelines(lines)
        ok += 1

    print(f"\nEmbedded in {ok}/{len(targets)} files ({len(wm)} inviz chars)")
    print(f"SIG: {SIG}")

    # Verify
    verified = 0
    for fname, needle in targets:
        fpath = os.path.join(root, fname)
        with open(fpath, "r", encoding="utf-8") as f:
            c = f.read()
        if wm in c:
            verified += 1
        else:
            print(f"  FAIL: {fname}")
    print(f"Verify: {verified}/{len(targets)}")

    return 0 if verified == len(targets) else 1


if __name__ == "__main__":
    sys.exit(main())
