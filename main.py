"""Emit the three-word production outage alert.

Rationale for the line: the counted R2 entry ranked 1647/4434
(score 447826), below the top-500 contender screen, so a
post-cutoff bypass needs a genuinely different joke family, not
a rewording of the screened-out entry. The mechanism here is a
benign violation of a norm every engineer knows: never deploy on
Friday. Three stacked specifics make it concrete rather than
generic -- the button itself said "do not", it said so in red,
and the intern pushed anyway at 4:59, one minute before the
weekend. A census of 5219 unique rival titles found "intern" in
0.86%, "button" in 1.23% and "friday" in 4.04%, with no family
at or above the 15% saturation line, so this combination is
uncrowded while staying instantly legible to a blind judge.

Format contract: exactly three words, then one parenthetical
aside, 1-140 characters total, written with no trailing newline.
"""

import pathlib

LINE = "Intern Pushed Friday (the button said do not, in red, at 4:59)"


def validate(text: str) -> None:
    """Assert the bounty format before anything is written.

    Beyond the headline rules, reject anything that could make
    the graded file differ from the intended single line: embedded
    newlines or carriage returns, stray closing parentheses, and
    an empty or whitespace-only parenthetical aside.
    """
    assert 1 <= len(text) <= 140, "alert must be 1-140 characters"
    assert "\n" not in text and "\r" not in text, "alert is one line"
    assert text == text.strip(), "no leading/trailing whitespace"
    assert text.count("(") == 1, "alert must contain a single '('"
    assert text.count(")") == 1, "alert must contain a single ')'"
    assert text.endswith(")"), "alert must end with ')'"
    head, aside = text.split("(", 1)
    assert len(head.split()) == 3, "exactly three words before '('"
    assert aside[:-1].strip(), "parenthetical aside must be non-empty"


def main() -> None:
    validate(LINE)
    out_dir = pathlib.Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file is the alert and nothing else.
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
