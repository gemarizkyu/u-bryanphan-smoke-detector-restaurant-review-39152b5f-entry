"""Smoke Detector Restaurant Review — one-line entry.

The kitchen smoke detector reviews Dave's dinner. It does not deny
screaming; it insists the screaming was the review.
"""

import os

REVIEW = (
    "Dave called it blackened chicken; I called it arson, screamed "
    "through the tea-towel fanning, and the ceiling stain is my "
    "one-star review."
)



def main() -> None:
    assert 1 <= len(REVIEW) <= 180
    assert "\n" not in REVIEW
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(REVIEW + "\n")


if __name__ == "__main__":
    main()
