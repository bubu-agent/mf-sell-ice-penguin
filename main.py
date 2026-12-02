"""Entry for make.fun's "Sell Ice to a Penguin in One Line".

Writes one line (at most 199 characters) to /output/entry.txt: a pitch
that sells ice to a penguin by selling the one thing the free ice under
its feet cannot give it - a drink worth bragging about. Standard library
only; deterministic.
"""

import os

LINE = (
    "Forget the ice under your feet - you can't put that in a drink. "
    "This cube is hand-cut, slow-melting, and turns plain seawater into "
    "the cocktail every penguin at the huddle will pretend they invented."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def validate(line: str) -> None:
    """Enforce the brief's one-line contract before anything is written.

    The pitch must be 1..199 characters, a single line with no stray
    whitespace and no double spaces, and at most two sentences.
    """
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be 1..199 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not carry stray whitespace")
    if "  " in line:
        raise ValueError("entry must not contain double spaces")
    sentences = 0
    for i, ch in enumerate(line):
        if ch in ".!?" and (i == len(line) - 1 or line[i + 1] == " "):
            sentences += 1
    if sentences > 2:
        raise ValueError(f"entry must be at most two sentences, got {sentences}")


def main() -> None:
    validate(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back what the grader will read: the file must hold exactly the line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt does not match the line"


if __name__ == "__main__":
    main()
