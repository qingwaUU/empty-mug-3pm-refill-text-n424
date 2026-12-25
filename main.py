"""Empty Mug, 3 PM: The Refill Text.

Writes the mug's one text message to /output/entry.txt.
Round 2 angle: physical comedy. The owner, hoping for one more
sip at 3 PM, lifts, tilts and shakes the empty mug like a
vending machine — and gets a single crumb for the effort.
The mug files that crumb as evidence it has earned a refill.
One scene, one payoff: the crumb is the whole case for coffee.
"""

import os

ENTRY = (
    "You lifted me, tilted me, and shook me like a vending machine "
    "— and got one crumb. Surely that earns me a refill."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
