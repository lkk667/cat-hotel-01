#!/usr/bin/env python3
"""Write the one-line cat hotel review for Cat Hotel Review to /output/entry.txt.

The review is a single line of at most 159 characters, written in a cat's
voice rating its human like a hotel: the bed is fine, but housekeeping keeps
washing the sunbeam spot and the turndown service sleeps on the cat's side.
"""

import os

REVIEW = "The bed was acceptable, but housekeeping keeps washing my favourite sunbeam spot, and the turndown service is just a human lying on my side of it."

def check_gate(text, limit):
    """Refuse an entry the gate would reject: not UTF-8 text of 1..limit chars."""
    if not 1 <= len(text) <= limit or not text.strip():
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{limit}")


check_gate(REVIEW, 159)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
