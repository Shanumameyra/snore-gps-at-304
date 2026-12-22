# SPDX-License-Identifier: MIT
"""One line from the mosquito, written to /output/entry.txt."""

import os

LINE = (
    "3:04 a.m. your snore was my GPS past the laundry chair; "
    "I bit the bare ankle you offered the AC."
)


def main() -> None:
    assert 1 <= len(LINE) <= 100
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
