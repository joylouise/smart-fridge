"""What Your Smart Fridge Judges You For at 2 AM (make.fun entry).

Writes exactly one sentence (100 of max 180 characters) to
/output/entry.txt. Deterministic, standard library only, no network.
The leftovers are awake. They have seen enough.
"""
import os

LINE = "Family, 2 AM, fourth visit, still just staring — the leftovers have stopped pretending to be asleep."


def main():
    assert 1 <= len(LINE) <= 180, "gate: 1-180 characters"
    assert "\n" not in LINE and LINE.strip(), "gate: one non-blank line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
