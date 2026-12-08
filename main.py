"""One Line, Anyone: Advice for a Fresh Start.

Writes a single sentence of advice for someone starting over to
<output>/entry.txt. The output directory comes from MAKEFUN_OUTPUT_DIR
with a /output fallback. Standard library only; deterministic.
"""

import os

LINE = (
    "Keep one photo from the old life on the fridge, not ten \u2014 "
    "the past gets a frame, not the whole wall, "
    "and the rest of the wall is yours."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
