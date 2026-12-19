import os
from pathlib import Path

# One sentence, 17 words: job named plainly, grocery-list anticlimax as punchline.
LINE = "Grandma, I'm a data analyst: I studied 10,000 grocery lists and discovered everyone forgets exactly one thing."


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
