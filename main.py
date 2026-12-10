"""Write one line of first-day advice to /output/entry.txt.

The advice is concrete: read twice, record surprises, and leave notes
for a future self who may not remember today.
"""

import os

LINE = (
    "On your first day, read twice before acting and write down every "
    "surprise; tomorrow's you may be a stranger relying on today's notes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    assert "\n" not in LINE, "entry must be exactly one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
