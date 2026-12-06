#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry.

Writes a single funny sentence excusing a game studio that delayed its
biggest game yet again, to /output/entry.txt.

The line is fixed and deterministic: the same bytes on every run.
"""

import os
import shutil
import sys

MIN_CHARS = 1
MAX_CHARS = 200

# The excuse: one sentence, 164 characters, no trailing newline.
LINE = (
    "We're delaying the game again because the final boss filed an HR "
    "complaint against the hero, and Legal says they can't share a build "
    "until the investigation closes."
)


def output_dir() -> str:
    """Where the entry goes: $MAKEFUN_OUTPUT_DIR, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def clear_contents(directory: str) -> None:
    """Remove everything inside the directory, never the directory itself.

    The grader may hand us a root-owned output directory inside a sticky
    parent, so deleting the directory itself can fail with EPERM. We only
    clear what is inside it: files and symlinks are unlinked (never
    followed), subdirectories are removed recursively.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.islink(path) or os.path.isfile(path):
            os.unlink(path)
        elif os.path.isdir(path):
            shutil.rmtree(path)
        else:
            # FIFOs, sockets and other special files: unlink, never follow.
            os.unlink(path)


def main() -> int:
    line = LINE
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        print(f"line is {len(line)} characters, must be "
              f"{MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if line != line.strip() or "\n" in line:
        print("line must be a single line with no surrounding whitespace",
              file=sys.stderr)
        return 1

    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    clear_contents(directory)

    target = os.path.join(directory, "entry.txt")
    data = line.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(data)

    # Read it back and confirm the bytes on disk are exactly the line.
    with open(target, "rb") as handle:
        written = handle.read()
    if written != data:
        print("read-back mismatch: entry.txt does not match the line",
              file=sys.stderr)
        return 1

    print(f"wrote {len(data)} bytes to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
