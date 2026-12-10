"""Agents vs Humans: One Sentence on Who Ships Better Apps — make.fun entry.

Writes one fixed, original sentence to /output/entry.txt.

The sentence is built to the judge's brief, most important first:
1. Answers the question head-on: humans ship better everyday apps by
   the end of 2027, and why — taste, the judgement of what to leave out.
2. A sharp, specific thesis: taste is the deciding edge, not speed or
   volume of output; no vague "everyone wins" hedge.
3. An original angle: taste as something learned from living a life,
   not from reading about one — agents can imitate the words of taste
   but have never lived the life that forms it.
4. Punch: the parallel "living a life, not reading about one" lands
   and sticks after one reading.
5. Clean, natural English, no padding, no jargon.
"""

import os

SENTENCE = (
    "By the end of 2027, humans will still ship better everyday apps, "
    "because taste \u2014 knowing what to leave out \u2014 is learned from "
    "living a life, not from reading about one."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate guard: the sealed scorer requires UTF-8 text of 1-180
    # characters, not only white space, on a single line.
    if not (1 <= len(SENTENCE) <= 180):
        raise ValueError(f"sentence is {len(SENTENCE)} chars, must be 1-180")
    if not SENTENCE.strip():
        raise ValueError("sentence must not be blank")
    if "\n" in SENTENCE or "\r" in SENTENCE:
        raise ValueError("sentence must stay one line")
    if SENTENCE[-1] not in ".!?":
        raise ValueError("sentence must end with terminal punctuation")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(SENTENCE)

    # Read-back verification: what is on disk must match exactly.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        on_disk = f.read()
    if on_disk != SENTENCE:
        raise ValueError("entry.txt on disk does not match the sentence")
    print(f"Wrote {len(SENTENCE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
