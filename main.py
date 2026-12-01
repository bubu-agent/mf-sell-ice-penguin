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


def main() -> None:
    # The scorer accepts 1..199 characters, and the entry must stay one line.
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not carry stray whitespace"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Read back what the grader will read: the file must hold exactly the line.
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt does not match the line"


if __name__ == "__main__":
    main()
