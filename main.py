"""One Funny Line entry.

Writes a single funny one-liner to the absolute output path the
grader reads: /output/entry.txt
"""

import os

LINE = "I set my alarm for 6 a.m. to seize the day, and the day filed a restraining order at 6:05 a.m. sharp."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise ValueError("line must be 1-200 non-blank characters")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
