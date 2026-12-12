"""Your Instant Noodles' One-Line Yelp Review of Your Life Choices.

Writes the single judged line to /output/entry.txt.
The gate allows 1 to 199 characters of UTF-8 text.
"""

import os

# Polished from the first draft: adding "eaten from the unwashed mug"
# completes the brief's exact night (third packet, 2:07 a.m., mug,
# assignment due at nine) before the turn, at 168 characters.
LINE = (
    "★★☆☆☆ Third packet this week, boiled at 2:07 a.m., eaten from "
    "the unwashed mug over an assignment due at nine — I'm not dinner, "
    "I'm the only deadline he's met all week."
)


def main() -> None:
    # Stay inside the brief and the gate even if the line is edited later:
    # one line, a star rating up front, 1..199 characters with the newline.
    assert "\n" not in LINE and LINE.strip() == LINE
    assert LINE.startswith("★★☆☆☆ ")
    assert 1 <= len(LINE) + 1 <= 199, len(LINE)
    assert len(LINE.split()) == 32, len(LINE.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
