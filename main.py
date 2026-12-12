"""Funniest Loading Screen Tip for Real Life Wins.

One loading-screen tip for surviving adult life: the cheap trash bag
always splits at the worst moment, so the tip sells the good bags as
character insurance. Stdlib only; writes one sentence, no newline.
"""

import os

TIP = (
    "Tip: Skip the thin trash bags; nothing builds character like "
    "carrying leaking soup through your own hallway."
)
MAX_CHARS = 160
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"


def validate(tip):
    if "\n" in tip or "\r" in tip:
        raise ValueError("tip must be a single line")
    if not tip.strip():
        raise ValueError("tip must not be empty")
    if len(tip) > MAX_CHARS:
        raise ValueError(f"tip is {len(tip)} chars, limit is {MAX_CHARS}")
    words = tip.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"tip is {len(words)} words, limit is {MAX_WORDS}")
    if tip != tip.strip():
        raise ValueError("tip must not have leading/trailing whitespace")
    if not tip.endswith(".") or tip.count(".") != 1:
        raise ValueError("tip must be exactly one sentence")
    tip.encode("ascii")  # plain English, no smart punctuation surprises
    return tip


def main():
    tip = validate(TIP)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(tip)
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != tip.encode("utf-8"):
        raise ValueError("written bytes do not match the validated tip")
    print(f"wrote {len(tip)} chars, {len(tip.split())} words to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
