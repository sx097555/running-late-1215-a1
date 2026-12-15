#!/usr/bin/env python3
"""Write one funny line: the funniest reason you are running late today."""
import os

LINE = "Sorry I'm late — I was stuck behind a man parallel-parking since 2019, and after investing that long, leaving before the ending felt rude."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
