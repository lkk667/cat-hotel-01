#!/usr/bin/env python3
"""Write the one-line cat hotel review for Cat Hotel Review to /output/entry.txt.

The review is a single line of at most 159 characters, written in a cat's
voice rating its human like a hotel: the bed is fine, but housekeeping keeps
washing the sunbeam spot and the turndown service sleeps on the cat's side.
"""

import os

REVIEW = "The bed was acceptable, but housekeeping keeps washing my favourite sunbeam spot, and the turndown service is just a human lying on my side of it."

# The gate allows 1 to 159 characters; refuse to write an entry that breaks it.
assert 1 <= len(REVIEW) <= 159, f"review is {len(REVIEW)} chars, gate allows 1-159"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
