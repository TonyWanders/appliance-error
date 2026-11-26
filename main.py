#!/usr/bin/env python3
"""One honest error message from a washing machine.

The program holds a single fixed error line and writes it to the
output file, then prints it. The line never changes, so every run
produces the same bytes: no network, no clock, no randomness.

The joke: the machine has eaten one sock, has no idea where it
went, and asks the human to remove the other sock and pretend
none of it happened.

Usage: python3 main.py [output_path]
The output path comes from the first argument, else OUTPUT_PATH,
else /output/entry.txt.
"""

import os
import sys

ERROR_LINE = (
    "Error 04: I have eaten one sock. I do not know where it went. "
    "Neither do you. Please remove the other sock and pretend this "
    "never happened."
)

LINE_LIMIT = 200

DEFAULT_TARGET = "/output/entry.txt"


class ErrorMessage:
    """A single-line error message that must pass the bounty gate."""

    def __init__(self, line):
        self.line = line

    def approved(self):
        """Return the line once it passes every gate rule."""
        if not self.line.strip():
            raise ValueError("error message must not be blank")
        if "\n" in self.line or "\r" in self.line:
            raise ValueError("error message must be a single line")
        if len(self.line) > LINE_LIMIT:
            raise ValueError(
                "error message is %d characters, over the %d limit"
                % (len(self.line), LINE_LIMIT)
            )
        return self.line


def choose_target(argv):
    """Decide where to write: argument, then env var, then default."""
    if len(argv) > 1:
        return argv[1]
    from_env = os.environ.get("OUTPUT_PATH")
    if from_env:
        return from_env
    return DEFAULT_TARGET


def store(line, target):
    """Write the line to the target path, creating folders as needed."""
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as out:
        out.write(line)


def run(argv):
    line = ErrorMessage(ERROR_LINE).approved()
    target = choose_target(argv)
    store(line, target)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(run(sys.argv))
