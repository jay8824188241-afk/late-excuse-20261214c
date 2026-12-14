#!/usr/bin/env python3
"""Emit one late excuse, assembled from its beats and gate-checked."""

import os
import sys

# The line is built in beats so the apology, culprit and punchline
# stay in order and each can be read at a glance.
BEATS = (
    "Sorry, running 10 minutes late",
    "my cat fell asleep on my keys",
    "and I lost the negotiation to move her.",
)

GATE_LIMIT = 140


def build_line() -> str:
    opener, incident, closer = BEATS
    return f"{opener} — {incident} {closer}"


def check_gate(text: str) -> None:
    if not text.strip():
        raise SystemExit("entry is blank")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if len(text) > GATE_LIMIT:
        raise SystemExit(f"entry is {len(text)} chars, gate is {GATE_LIMIT}")


def main(argv: list[str]) -> int:
    line = build_line()
    check_gate(line)
    destination = argv[1] if len(argv) > 1 else "/output/entry.txt"
    folder = os.path.dirname(os.path.abspath(destination))
    os.makedirs(folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"{len(line)} characters (gate {GATE_LIMIT})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
