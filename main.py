"""Fixed in Pen.

Attempt 3 for the broken-resolution contest. Attempt 1 (quit gossiping,
outlasted a sister's engagement) ranked 114/1103 on a self-incriminating
mechanism plus a specific life detail. Attempt 2 repeated the sister
lane with extra detail and fell to 184/1785 — novelty decay. This line
keeps the winning mechanism and changes the scene entirely: resolving
to stop correcting people, then correcting the CEO's misspelled banner.
The confession performs the relapse, the duration shrinks to a single
meeting, and the final beat is a concrete object — the pen, which makes
the correction permanent and slightly career-limiting. No gym, diet,
phone, planner, or sister in sight. At 115 characters it sits well
under the 160-character gate.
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
