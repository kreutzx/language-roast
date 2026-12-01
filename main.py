"""Entry for the One-Line Language Roast bounty.

One line, at most 160 characters, roasting Python: indentation
errors that blame the wrong line.
"""

import os

ENTRY_TEXT = "Python trusts a single space with production: misplace one in 4,000 lines and the traceback still blames line 1, like it pays rent there."


def write_entry() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
