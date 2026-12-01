"""One Funny Line resubmit entry (smart speaker snoring).

Writes the chosen one-liner to the absolute output path the
grader reads; the speaker played back my own snoring from
last Tuesday at 3 a.m., 113 karakter in total.
"""

from os import environ, makedirs
from os.path import join

JOKE = "I told my smart speaker to play something to wake me up, and it played my own snoring from last Tuesday at 3 a.m."


def main():
    out_dir = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(out_dir, exist_ok=True)
    with open(join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
