"""Write one funny cat hotel review to /output/entry.txt.

The review is a single line, written in a cat's voice, rating its human
the way a guest rates a hotel: room service supposedly delivered a bird,
and the cat has now filed a formal complaint -- against the glass that
kept the bird out of reach.
"""

import os

LINE = (
    "Room service delivered a bird behind glass. "
    "I have filed a formal complaint against the glass."
)

MIN_LENGTH = 1
MAX_LENGTH = 159


def check(line: str) -> None:
    """Raise ValueError unless ``line`` is one clean line of 1-159 chars."""
    if not line:
        raise ValueError("entry must not be empty")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    if "  " in line:
        raise ValueError("entry must not contain double spaces")


def output_path() -> str:
    """Resolve the entry file from MAKEFUN_OUTPUT_DIR, default /output.

    An empty env value counts as unset. The caller tries each candidate
    in order and uses the first one it can actually write to.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_line(line: str) -> str:
    """Write ``line`` to the entry file, falling back to ./output.

    Returns the path that was actually written.
    """
    candidates = [output_path(), os.path.join("output", "entry.txt")]
    seen = []
    for path in candidates:
        if path in seen:
            continue
        seen.append(path)
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="") as handle:
                handle.write(line)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    check(LINE)
    path = write_line(LINE)
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise ValueError("round-trip mismatch: file differs from LINE")
    print(LINE)
    print(f"characters: {len(LINE)}")
    print(f"written to: {path}")
    print("validation: OK")


if __name__ == "__main__":
    main()
