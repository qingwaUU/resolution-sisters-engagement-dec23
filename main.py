"""Fixed in Pen.

This is attempt 3 for a broken-resolution one-liner contest. What
worked in attempt 1 was the self-trapping structure: the narrator
confesses a resolution and, in the very act of telling it, exposes
the relapse, pinned to one concrete life detail. Attempt 2 stayed
in the same sister-engagement lane and only added more detail,
and the rank slid — repeating a scene reads as stale. So this
version keeps the mechanism and the specificity but moves to an
entirely fresh setting: a vow to stop correcting people that
survives exactly one meeting before the narrator fixes the CEO's
misspelled banner. The shrunken lifespan does the comic timing,
and the closing object — a pen, not a pencil — makes the relapse
permanent and a little risky for the narrator's career. No gym,
diet, phone, planner, or sister anywhere in it. At 115 characters
it sits comfortably under the 160-character gate.
"""

import os

ENTRY = (
    "I resolved to stop correcting people. I lasted one meeting, then "
    "fixed the CEO's 'Congradulations' banner — in pen."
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
