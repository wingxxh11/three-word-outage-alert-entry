"""Emit the three-word outage alert for the final round.

Why this line: the counted R2 entry finished at rank 1647 of
4434 with score 447826, which is below the top-500 contender
screen, so keeping it would mean being screened out before the
final heat. This post-cutoff bypass therefore switches joke
family entirely rather than rewording the loser. The chosen
mechanism is a benign violation against a named norm: everyone
knows you never deploy on Friday, the button itself warned
"do not" in red, and the intern still pushed at 4:59. A census
of 5219 unique rival titles found intern in only 0.86 percent,
button in 1.23 percent and Friday in 4.04 percent, with no
single family reaching the 15 percent saturation line, so the
combination is uncrowded. The alert is 62 characters: exactly
three words, then one parenthetical aside.
"""

import pathlib

ALERT = "Intern Pushed Friday (the button said do not, in red, at 4:59)"


def check(text: str) -> None:
    """Enforce the bounty format before anything is written."""
    if not 1 <= len(text) <= 140:
        raise ValueError("alert length outside 1..140")
    head = text.split("(", 1)[0]
    if len(head.split()) != 3:
        raise ValueError("need exactly three words before '('")
    if text.count("(") != 1 or not text.endswith(")"):
        raise ValueError("need one '(' and a closing ')'")


def main() -> None:
    check(ALERT)
    out_dir = pathlib.Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the file must be the alert and nothing else.
    (out_dir / "entry.txt").write_text(ALERT, encoding="utf-8")


if __name__ == "__main__":
    main()
