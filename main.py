"""Introduced Luis to Luis

Attempt 6, the last one, for a broken-resolution one-liner contest.
Attempt 1, the gossip vow measured against a sister's engagement,
was the best so far at rank 70 of 2056; the generic card-tap and
declutter scenes fell to 435 and 768. So this final attempt returns
to attempt 1's winning family — a personal, specific, self-
deprecating confession with a concrete person and a concrete date —
in a scene none of the earlier attempts touched. The vow to
remember names does not die in a vague relapse; it dies on
January 3, in front of the victim, twice. Introducing Luis to Luis
is the instant visual, and stepping back to let the two Luises sort
it out is the cowardice that closes the line. No gym, diet, phone,
planner, sister, ex, swear jar, declutter bag, or card reader
anywhere in it. A second pass pinned the break to January 3 and
gave the ending its plural: the two Luises, sorting it out.
"""

import os

ENTRY = (
    "I resolved to remember names this year. On January 3, I "
    "introduced my neighbor Luis to Luis, then let the two Luises "
    "sort it out."
)

assert 1 <= len(ENTRY) <= 160, len(ENTRY)
assert "\n" not in ENTRY


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        out_path = "/output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        out_path = "output/entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"{len(ENTRY)} chars")


if __name__ == "__main__":
    main()
