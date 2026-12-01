#!/usr/bin/env python3
"""Fortune in One Breath.

One line of fortune cookie wisdom for a person living in 2026, written
to /output/entry.txt. The feed forgets you by morning; the people you
call back never will. Standard library only.
"""

import os

LINE = "The feed will forget you by morning, but the people you call back never will."


def main():
    assert 1 <= len(LINE) <= 80, "entry must be 1-80 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
