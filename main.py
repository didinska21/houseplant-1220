"""The houseplant that gave up, admiring consistency from a dry pot.

The plastic fern gets watered every Sunday; this program just writes the
plant's one resigned line to the gate's file, exactly and only once.
"""

import os

PLASTIC_FERN = (
    "It's fine. You water the plastic fern every Sunday; I've learned "
    "to admire consistency from a dry pot."
)


def wilt() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as pot:
        pot.write(PLASTIC_FERN)


if __name__ == "__main__":
    wilt()
