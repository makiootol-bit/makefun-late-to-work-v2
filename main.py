"""One-line excuse for being late to work.

Writes the single entry line to /output/entry.txt when that
directory is available, otherwise to a local output folder so
the program can also be checked outside the grading sandbox.
"""

import os

LINE = (
    "Sorry, a wedding party mistook the 8:10 bus for their shuttle "
    "and wouldn't let me off until I'd caught the bouquet twice."
)


def target_path():
    if os.path.isdir("/output"):
        return "/output/entry.txt"
    local_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def validate(line):
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 140, "entry must fit the 1-140 character gate"
    line.encode("utf-8")


def main():
    validate(LINE)
    path = target_path()
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
