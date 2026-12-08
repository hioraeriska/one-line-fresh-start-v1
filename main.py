"""A single line of advice for someone starting over.

The program assembles the line from short fragments, then writes it to
entry.txt inside the output directory. The directory is taken from the
MAKEFUN_OUTPUT_DIR environment variable, falling back to /output.
Only the standard library is used, and the output is deterministic.
"""

import os


FRAGMENTS = [
    "Keep one photo from the old life on the fridge, not ten",
    "\u2014 the past gets a frame, not the whole wall,",
    "and the rest of the wall is yours.",
]


def assemble_line(pieces):
    return " ".join(pieces)


def resolve_output_dir():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    return chosen if chosen else "/output"


def write_entry():
    folder = resolve_output_dir()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    line = assemble_line(FRAGMENTS)
    with open(target, "w", encoding="utf-8") as stream:
        stream.write(line + "\n")


if __name__ == "__main__":
    write_entry()
