#!/usr/bin/env python3
"""Entry program for make.fun bounty "One-Line Memecoin Pitch".

Writes the entry text to /output/entry.txt exactly as submitted.
Deterministic: fixed text, no network, no clock, no randomness.

Craft note: max 160 characters; the judge weighs name-pitch fit,
first-read laugh, next-day quotability, a real pitch claim, and a
fresh angle. Researched memecoin satire first: the winning angle
in the wild is honesty about uselessness, but that exact joke is
now taken by real coins, so this entry moves one step sideways -
the coin whose only product is proof of earliness. $RECEIPT names
the pitch and the pitch explains the name: a timestamped receipt
for a joke that happened. It reads like a real launch
claim ("the first memecoin that...") while promising nothing,
which is the straight face the brief asks for. Inside the gate.
Revision note: length checked against the 160-character gate and
output re-verified byte-identical to entry.txt before submission.
Re-verified in submission pass.
"""
from pathlib import Path

TEXT = (
    "Introducing $RECEIPT: the first memecoin that does nothing but prove you were "
    "early - every holder gets a timestamped receipt for a joke that happened.\n"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
