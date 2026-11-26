"""One Line, One Laugh entry.

Writes a single funny line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Deterministic: the same line every run.
Standard library only.
"""

import os

LINE = "I asked my smart speaker to laugh at my jokes, and now it is the only one in the house who respects me."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 140, "entry must be 1-140 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
