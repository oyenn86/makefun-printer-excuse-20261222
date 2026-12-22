"""Printer excuse entry.

Revision: replaced the generic first draft ("tired / paper looked
difficult") with a specific, petty machine grudge — page 47 of a
thesis, five minutes before submission, a cyan cartridge swearing
it is empty — and moved the punchline to the back half: spite is
the only remaining toner.
"""

import os

LINE = (
    "I jammed on page 47 of your thesis, five minutes before submission, "
    "because cyan swore it was empty — spite is my only remaining toner."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
