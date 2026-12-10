#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint -- make.fun entry.

Writes one line of comedy about Wi-Fi passwords to entry.txt.
The gate: entry.txt must be UTF-8 text of 1 to 140 characters,
not only whitespace. This program asserts that gate itself
before it writes anything, so a bad line fails loudly here
instead of silently failing the sealed scorer.
"""

import os
import sys

# The line. Drafted from eight candidates; the first, most obvious
# one ("password123") was discarded as presumed taken, and the
# brief's own wording (sticky note, guest network, reset) was
# avoided entirely. Named person (Grandad), prop (garage code),
# escalation (the postman), kicker in the last clause is an event
# with a consequence: he streams football from the driveway.
LINE = (
    "Grandad made his Wi-Fi password the same as his garage code, "
    "so the postman streams football from our driveway on faster "
    "internet than us."
)


def output_path() -> str:
    """Where entry.txt goes: the sandbox mounts /output; locally we
    use output/ next to this file so the run stays self-contained."""
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output", "entry.txt")


def main() -> int:
    text = LINE.strip()
    # Gate, asserted in the program itself: 1-140 chars, UTF-8,
    # not only whitespace.
    assert text, "entry must not be empty"
    assert text == text.strip(), "entry must not have edge whitespace"
    assert len(text) <= 140, f"entry is {len(text)} chars, over the 140 cap"
    text.encode("utf-8")  # raises if not encodable UTF-8

    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
