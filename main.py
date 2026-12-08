#!/usr/bin/env python3
"""One-Line Memecoin Pitch — GASFEE ($GAS).

Writes one funny sentence pitching an invented memecoin to /output/entry.txt.
Gate: UTF-8 text of 1 to 160 characters, not only white space.
"""
import os

ENTRY = "GASFEE ($GAS): every transaction costs more than the coin itself, so holders simply never sell \u2014 genius tokenomics."
# The pitch turns crypto's gas-fee pain into the coin's whole tokenomics:
# the name and the joke need each other, and the straight-faced claim
# ("genius tokenomics") is the punchline.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, gate is 1-160"
    assert text.strip(), "entry must not be only white space"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
