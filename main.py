"""One-Line Tech Roast — make.fun entry.

Writes a single original one-line tech roast (no trailing newline)
to $MAKEFUN_OUTPUT_DIR/entry.txt. Stdlib only.
"""

import os

LINE = "My AI apologized for the wrong answer, then confidently apologized for the apology."


def main():
    # Guard: never write an empty or whitespace-only line.
    if not LINE.strip():
        raise ValueError("LINE must not be empty")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/tmp"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
