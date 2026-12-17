"""Write the three-word production outage alert.

Revised mechanism after the title census: personified-system alerts
(sentience, ghosted, cache-said-no) crowd the board, so this uses
outsider detection instead. Grandma reports the outage from her
porch nine minutes before the pager wakes up, which shames the
whole detection stack in one line. 76 characters, exactly three
words before the parenthesis.
"""

import os

LINE = (
    "Grandma Reported Outage "
    "(from her porch, 9 minutes before our pager woke up)"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert len(LINE.split("(", 1)[0].split()) == 3
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
