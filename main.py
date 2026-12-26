"""Write the alarm clock's excuse note to /output/entry.txt."""

import os

# The clock files this note itself: specific times, a counted grievance,
# and a resignation as the punchline.
LINE = (
    "To whom it may concern: I screamed at 6:30, he snoozed me nine times "
    "and promoted the pillow to management, so I resigned; 8:15 can explain itself."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
