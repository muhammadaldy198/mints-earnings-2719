"""Emit the subsidy-earnings call."""

import os

CALL = (
    "AI stocks will beat Bitcoin over the next 12 months: "
    "Bitcoin mints 450 coins a day to pay its guards; "
    "AI mints earnings."
)
OUTPUT = "/output/entry.txt"


def write_call():
    # Coins minted, earnings made.
    assert 1 <= len(CALL) <= 180
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    with open(OUTPUT, "w", encoding="utf-8") as stream:
        stream.write(CALL + "\n")


if __name__ == "__main__":
    write_call()
