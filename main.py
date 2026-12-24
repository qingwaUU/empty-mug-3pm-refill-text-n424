"""Empty Mug, 3 PM: The Refill Text.

Writes the mug's one text message to /output/entry.txt.
The mug speaks like a polite, deadpan coworker: a formal
"per my last ..." follow-up, except the last message was a clink
against an empty bottom, heard by the whole 3 PM call.
"""

import os

ENTRY = (
    "3 PM follow-up: Per my last clink, please refill me. "
    "I know you heard it — you came off mute to apologize for it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
