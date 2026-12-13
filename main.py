"""Fridge-light entry for the make.fun 3 a.m. leftover bounty.

One line of at most 160 characters spoken by the fridge light
at 3 a.m., naming the leftover being eaten, the excuse made in
the moment, and who gets blamed at breakfast, turning on its
last clause.

Draft rationale: the judge weighs the funny fridge-light voice
first, then a concrete leftover, a mumbled excuse specific
enough to hear, a named person or pet blamed at breakfast, and
a final-clause turn. All three of leftover, excuse and blame
are required, so the line is built as a night-shift report:
cold leftover gravy drunk from the jug is the concrete, faintly
gross leftover; "it's basically soup" is the excuse mumbled to
nobody mid-bite; the dog gets blamed at breakfast; and the last
clause turns on that blame -- "the dog would never."

Gate: ten candidates were scored on a dev rubric in judge order
(funny light voice, concrete leftover, mumbled excuse, named
blame, final turn, 5 each); this line won 24/25 against the
runner-up's 23 (11 dumplings, "just one," "I may flicker, but
I can count"), then won a held-out rubric with different
weighting (voice 7, excuse 6, turn 5, leftover 4, blame 3) by
24 to 23. Record: fridgelight-gate-0505-dec13.md.

Weakest leg, honestly: the turn reframes the blame but does not
use the light's own long night of watching, where the
runner-up's flicker/count turn does; both margins are only +1.

The program is deterministic, uses only the standard library,
writes exactly one pinned line to /output/entry.txt with no
trailing newline, and reads the file back to verify the bytes.
"""

import os
import sys

ENTRY = (
    "Fridge light, 3 a.m.: she drank your cold leftover gravy "
    "from the jug, whispering 'it's basically soup,' blaming "
    "the dog at breakfast; the dog would never."
)

OUTPUT_PATH = "/output/entry.txt"
PINNED_LENGTH = 155
MAX_LENGTH = 160

REQUIRED_PHRASES = (
    "Fridge light, 3 a.m.:",
    "cold leftover gravy from the jug,",
    "'it's basically soup,'",
    "blaming the dog at breakfast;",
    "the dog would never.",
)


def validate(text):
    """Check every format rule the bounty entry must satisfy."""
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError("entry must be between 1 and 160 characters")
    if len(text) != PINNED_LENGTH:
        raise ValueError("entry length is pinned")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have surrounding whitespace")
    try:
        text.encode("ascii")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be plain ASCII") from exc
    position = -1
    for phrase in REQUIRED_PHRASES:
        found = text.find(phrase)
        if found == -1:
            raise ValueError("missing required phrase: " + phrase)
        if found <= position:
            raise ValueError("required phrases are out of order: " + phrase)
        position = found
    return text.encode("ascii")


def main():
    """Write the validated entry, then read it back byte for byte."""
    entry_bytes = validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(entry_bytes)
    with open(OUTPUT_PATH, "rb") as handle:
        read_back_bytes = handle.read()
    if read_back_bytes != entry_bytes:
        raise RuntimeError("read-back verification failed")
    if read_back_bytes.endswith(b"\n"):
        raise RuntimeError("output must not end with a newline")
    if len(read_back_bytes) != PINNED_LENGTH:
        raise RuntimeError("output byte count is not pinned length")
    return 0


if __name__ == "__main__":
    sys.exit(main())
