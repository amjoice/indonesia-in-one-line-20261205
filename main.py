"""Indonesia in One Line: write the entry line to /output/entry.txt.

Final line, evolved over three sparred drafts against the published
judge brief: v1 (adjective stack) lost every pair; v2 kept the
day-arc but carried filler; this version says the most in the
fewest words - one taste, one sight, one named volcano, a booking
imperative, and the 17,000-island scale as the closing joke. The
gate wants UTF-8 text of 1 to 280 characters, not only white
space; the program is deterministic and stdlib-only.
"""

import os

LINE = (
    "Indonesia fits in one day: sate at dawn, turtles at noon, "
    "Bromo smoking at dusk. Book it - the other 17,000 islands can wait."
)


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip()
    out = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out = "output/entry.txt"
        os.makedirs("output", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    print("wrote", out, len(LINE), "chars")


if __name__ == "__main__":
    main()
