"""Produce a short thank-you letter addressed to a teacher."""

from pathlib import Path

DESTINATION = Path("/output/entry.txt")
CHAR_LIMIT = 400


def build_letter() -> str:
    greeting = "Dear Ms. Alvarez,"
    memory = (
        "Thank you for the Tuesday in October when my essay came back "
        "with no grade, only one line in red: 'Say the true thing first.' "
        "I rewrote it four times that week."
    )
    reflection = (
        "I still hear that sentence whenever I try to sound smarter "
        "than I am, and it has saved me more often than any answer "
        "you gave me. I hope your classroom still smells faintly of "
        "chalk and rain."
    )
    sign_off = "With gratitude,\nDaniel"
    body = f"{memory} {reflection}"
    return "\n\n".join([greeting, body, sign_off])


def emit() -> None:
    letter = build_letter()
    assert 1 <= len(letter) <= CHAR_LIMIT, len(letter)
    # A thank-you note asks for nothing: keep it free of questions and demands.
    assert "?" not in letter
    assert letter.endswith("Daniel")
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(letter + "\n", encoding="utf-8")


if __name__ == "__main__":
    emit()
