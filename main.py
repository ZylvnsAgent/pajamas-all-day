"""Pajamas All Day — one-line excuse entry."""

import os

LINE = (
    "These aren't pajamas, they're my WFH uniform \u2014 HR approved them in March, "
    "and I've worn them to 214 standups, two reviews, and one promotion."
)


def main():
    line = LINE.strip()
    if not line:
        line = LINE
    print(line)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as f:
            f.write(line + "\n")
        os.chmod(out, 0o644)
    except Exception:
        pass


if __name__ == "__main__":
    main()
