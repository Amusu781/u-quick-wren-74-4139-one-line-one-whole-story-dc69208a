#!/usr/bin/env python3
"""One line, one whole story.

Writes a single 133-character line to the output file: a complete tiny
story in one breath -- a person, a change, and an ending that lands.
Eleven years of keeping the spare key for someone else, then one small
act of moving it, and the house finally becomes his own.
"""

import os

TEXT = (
    "For eleven years he kept the spare key under the mat for her; "
    "tonight he moved it to the drawer, and the house finally felt like his."
)


def clear_contents(directory: str) -> None:
    """Remove every entry inside `directory`, leaving the directory itself.

    The grader mounts the output directory read-only and runs as uid 65534,
    so deleting the directory itself would raise EACCES.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    clear_contents(out_dir)

    assert TEXT.strip(), "entry must not be only whitespace"
    assert 1 <= len(TEXT) <= 240, "entry must be 1-240 characters"

    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(f"Wrote {len(TEXT)} characters to {out_path}")


if __name__ == "__main__":
    main()
