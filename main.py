# SPDX-License-Identifier: MIT
"""Write the elevator's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I paused between 7 and 8 because the man from 7 keeps stabbing "
    "my Close Door button, then wedging it open for his "
    "chihuahua\u2014pick a side, Gary."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
