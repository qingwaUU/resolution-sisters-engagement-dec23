"""Nine Days, and He Still Has a Key.

One-liner entry built on a performative contradiction: the confession
that the no-gossip resolution was broken is itself gossip about the
sister, so the speaker relapses in the act of reporting the relapse.
The boast then shrinks on inspection — outlasting an engagement sounds
impressive until it is pinned to exactly nine days. The house key is
both proof of the relapse and the final beat: a concrete, slightly
alarming detail no one asked for. The line avoids the saturated
gym, phone, cake, and planner lanes for a family-scandal angle.
"""

import os

ENTRY = "I resolved to quit gossiping. I lasted longer than my sister's engagement — nine days, and her ex still has our house key."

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
