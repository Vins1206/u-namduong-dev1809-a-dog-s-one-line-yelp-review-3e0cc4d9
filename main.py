"""A Dog's One-Line Yelp Review.

Writes a single dog-voiced Yelp review to /output/entry.txt.
Pure Python stdlib. One line, 179 characters, UTF-8.
"""

import os

REVIEW = (
    "Bath time \u2605\u2605\u2605\u2605\u2605: water fell from the sky indoors and "
    "murdered my best smell, then they wrapped me in a warm towel like a "
    "burrito \u2014 five stars, would get wet again for the burrito."
)


def main() -> None:
    # Gate: the scorer only accepts 1-200 chars, one line, non-blank.
    assert 1 <= len(REVIEW) <= 200, len(REVIEW)
    assert "\n" not in REVIEW and REVIEW.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
