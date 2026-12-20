"""The Funniest One-Line Out-of-Office Auto-Reply — entry program.

Prints the one-line auto-reply to stdout and writes it to
/output/entry.txt for the bounty gate. The joke: the manager
approved the leave, so the manager inherits the consequences.
"""

import os

# Setup is a perfectly professional away message; the turn hands
# every urgent email to the person who signed the leave form.
ENTRY = (
    "Out of office until Monday. Urgent? Ask my manager — they "
    "approved this leave, so every emergency is legally theirs now."
)
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= MAX_CHARS, "entry must fit the 200-char limit"
    assert "\n" not in ENTRY, "entry must stay on one line"
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
