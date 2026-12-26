"""Empty Mug, 3 PM: The Refill Text.

Writes the mug's one text message to /output/entry.txt.
Round 3 angle: back to the dry workplace register that ranked
best in round 1. The mug does not beg; it books a five-minute
calendar hold at 3 PM and notes the desk plant has accepted.
Short, specific, deadpan: attendance is not optional, and the
plant's acceptance makes declining look deliberate.
"""

import os

ENTRY = (
    "Calendar hold, 3:00-3:05 PM: refill me. "
    "The desk plant has already accepted."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
