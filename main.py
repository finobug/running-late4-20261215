#!/usr/bin/env python3
"""Write the one-line late excuse to /output/entry.txt (stdlib only)."""

import os

LINE = (
    "Yesterday-me set a reminder to leave early today; "
    "today-me snoozed it until tomorrow and called it a plan."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
