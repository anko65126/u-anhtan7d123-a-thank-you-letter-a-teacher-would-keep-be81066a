"""Entry for: A Thank-You Letter a Teacher Would Keep.

Writes one short thank-you letter to /output/entry.txt.
The gate allows 1 to 400 characters; the letter is checked before writing.
"""

import os

LETTER = (
    "Dear Ms. Alvarez, thank you for staying past the bell that afternoon "
    "and walking me through fractions with the cafeteria pizza menu. I had "
    "failed that quiz twice. You never mentioned the failures; you just "
    "kept cutting the pizza smaller until the numbers behaved. I still "
    "think in slices when a problem looks too big. I hope your new class "
    "knows what it has, and your coffee is always still warm."
)


def main() -> None:
    text = LETTER.strip()
    assert 1 <= len(text) <= 400, f"letter is {len(text)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
