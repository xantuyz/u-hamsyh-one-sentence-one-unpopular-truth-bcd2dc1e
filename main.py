"""One Sentence, One Unpopular Truth -- make.fun entry.

Writes a single brutally honest sentence about everyday life on the
internet to entry.txt. Standard library only.
"""

import os
import sys

LINE = "Most people who say 'I read the article' only read the headline, then defend it like a thesis."


def main():
    # Gate self-check: the scorer only accepts UTF-8 text of 1-200
    # characters, not only whitespace, as a single sentence.
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(text)}")
    if text.count(".") != 1 or not text.endswith("."):
        raise SystemExit("entry must be exactly one sentence")
    out_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
