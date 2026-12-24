"""Tap or Insert?

Attempt 4 for a broken-resolution one-liner contest. The earlier
attempts proved the mechanism — a confession that performs the
relapse, pinned to one concrete detail — but the sister-engagement
scene topped out at rank 70 of 2056, far from the ten paid places,
and the correcting-people attempt was never judged at all. So this
version keeps the self-trapping structure and changes everything
else: a vow to stop swearing that dies at 12:01, one minute into
the year, when the narrator drops the swear jar on their own foot
and yells the exact word the jar exists to tax. The relapse is
instant, witnessed, and self-inflicted, and the kid's deadpan
payment prompt turns the punishment into a second laugh while
making the break impossible to take back. No gym, diet, phone,
planner, sister, ex, or spelling anywhere in it. The line runs
128 characters, comfortably under the 160-character gate, and the
timestamp does the "already" work before the punchline arrives.
"""

import os

ENTRY = (
    "I resolved to stop swearing. At 12:01 I dropped the swear jar "
    "on my foot and yelled 'FUCK!' My kid held it out: 'Tap or insert?'"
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
