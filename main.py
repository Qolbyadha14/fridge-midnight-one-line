#!/usr/bin/env python3
"""One Line: The Fridge at Midnight -- make.fun bounty entry.

Writes ONE funny sentence (1-280 characters) about opening the
fridge at midnight to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).

The joke, built against the published judge brief:
1. Exact scene: 12:04, fridge opened, hopeless inventory named
   concretely (eggs, mustard, half a lemon -- no meal is possible).
2. Surprise: the ritual check behind the milk is reframed -- the
   good snacks are not absent, they are hiding.
3. Word economy: 160 characters, no padding; the brief says length
   for its own sake does not count.
4. True to the run: everyone has checked behind the milk anyway.
5. No stock moves: no sad light, no snack raid, no diet vow.

Deterministic, stdlib only: no network, no random, no clock,
no model call.
"""

import os

ENTRY = (
    "At 12:04 I opened the fridge, found eggs, mustard and half a "
    "lemon, then checked behind the milk anyway, in case the good "
    "snacks had entered witness protection."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate(text: str) -> str:
    """Check the gate locally: UTF-8 text, 1-280 chars, one line."""
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or padded")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # Guard the joke's load-bearing beats so a careless future edit
    # fails loudly here instead of quietly weakening the entry.
    required = ("12:04", "fridge", "behind the milk")
    for beat in required:
        if beat not in text:
            raise ValueError(f"entry is missing scene beat: {beat!r}")
    if not text.endswith("witness protection."):
        raise ValueError("entry must end on the witness-protection twist")
    return text


def main() -> None:
    text = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
