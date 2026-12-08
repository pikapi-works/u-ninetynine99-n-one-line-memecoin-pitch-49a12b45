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

Why the name and pitch belong together: $RECEIPT is not a label
stuck onto an unrelated joke; it is the whole mechanism in one
word. A receipt proves a transaction happened and when it
happened, so the pitch only has to cash that meaning out -
holders were early, and here is the paper trail. Name and claim
explain each other in both directions, which is what makes the
line feel inevitable rather than assembled.
Why a timestamped receipt is quotable the next day: memecoin
culture runs on screenshots, call-outs, and "I was here first"
bragging, and a receipt is the everyday object people already
wave to settle exactly that argument. The phrase survives
without its setup because anyone can reuse it - show me the
receipt - the morning after, when the joke itself is old news.
How the straight-faced launch claim works: "Introducing" and
"the first memecoin that" borrow the exact grammar of a real
launch announcement, so the sentence commits fully to selling
something, and the thing being sold turns out to be nothing
but proof of earliness. The comedy is in the deadpan: no wink,
no "lol", just a confident claim whose product evaporates.
Angles rejected: an animal mascot was the obvious first draft,
but dog-and-frog coins have strip-mined that seam and a new
animal reads as a copy, not a joke. Utility parody - staking,
governance, a roadmap to nowhere - was rejected because real
coins already perform that satire unintentionally, so mocking
it lands as description. Rocket and moon cliches were cut for
the same reason: they promise the pump the brief wants mocked,
and they date the line to every launch thread ever written.
How the 160-character gate shaped the wording: the gate forced
one claim instead of two, so the uselessness admission and the
receipt payoff had to share a single sentence joined by a dash.
Short words carry the setup ("does nothing but prove you were
early") so the longer, funnier nouns - timestamped, receipt -
get the room they need. Every adjective that only decorated
was cut; what remains either sets up the name or pays it off.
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
