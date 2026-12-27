# SPDX-License-Identifier: MIT
"""Smoke Detector Restaurant Review entry.

Deterministic: no clock, no randomness, no network, no model calls.
Writes exactly one review line to /output/entry.txt.
"""

REVIEW = (
    "The menu promised seared; the ceiling got the tasting menu, "
    "I performed the siren solo, and even the cat asked for the bill and a window."
)


def main() -> None:
    from pathlib import Path

    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
