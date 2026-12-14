"""Write the funniest one-line late excuse to /output/entry.txt.

Deterministic and standard-library only: every run writes the same
single sentence (plus a trailing newline), so repeated grading runs
produce byte-identical output.
"""

import os

# One sentence, well under the 160-character gate: a real excuse with a
# small ransom negotiation as the twist.
LINE = "Sorry I'm late — my toddler hid one shoe and charged a cookie for its location."


def validate(line: str) -> None:
    """Guard the gate: one non-blank line of 1-160 characters."""
    assert 1 <= len(line) <= 160, f"line is {len(line)} chars, gate allows 1-160"
    assert line.strip(), "line must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
