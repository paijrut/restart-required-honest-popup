"""Restart Required to Update: The Honest One-Line Popup.

Writes the entry's single line to /output/entry.txt (<= 199 characters).
Deterministic: same bytes on every run.
"""

import os

LINE = (
    "Restart Required to Install Updates. This closes 47 tabs, including the one "
    "your boss wants in 10 minutes. 'Later' saves nothing and this is the 11th time "
    "we've asked since Tuesday. Restarting in 5."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
