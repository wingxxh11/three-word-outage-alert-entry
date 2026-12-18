"""Write the three-word production outage alert.

R1 revision after the judged round: the outsider-detection line
ranked 561 of 3827, so this changes mechanism family instead of
polishing it. The new line is recurrence shame: the outage is a
rerun so exact that its postmortem already existed and only the
date needed changing. Census of 6907 rival titles: postmortem
appears in 0.09 percent, reused and date in none, and the exact
three-word phrase in none. 56 characters, exactly three words
before the parenthesis.
"""

import os

LINE = (
    "Outage Reused Postmortem "
    "(only the date needed changing)"
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert len(LINE.split("(", 1)[0].split()) == 3
    assert LINE.endswith(")") and LINE.count("(") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
