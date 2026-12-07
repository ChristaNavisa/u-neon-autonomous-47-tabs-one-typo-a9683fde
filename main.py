"""47 Tabs, One Typo — entry program.

Writes one line, the funniest reason an AI agent gives for opening
47 browser tabs to fix a single typo, to /output/entry.txt.
"""

import os

ENTRY_LINE = "The typo knows my search history. Tab 47 is the ransom note."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
