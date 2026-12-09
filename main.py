"""Late Again: The One-Line Excuse-Off.

Writes a single funny, believable excuse for arriving late to
``<OUTPUT_DIR>/entry.txt``. Python 3 standard library only.
"""

import os

ENTRY = "Sorry I'm late \u2014 my GPS rerouted me past a drive-thru, and my willpower hadn't clocked in yet."


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
