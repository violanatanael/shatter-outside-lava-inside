"""Shatter Outside, Lava Inside.

Writes one complete grilled-cheese recipe as a single sentence
(197 characters) to the output gate path. Runs fully offline.
"""

import os

LINE = (
    "Butter outsides of two 19mm sourdough slices, stack 47g grated "
    "Gruyère + 31g sharp cheddar, cook 4 min/side at 149°C, finishing "
    "flipped onto 7g parmesan for 37 seconds—shatter outside, lava inside."
)


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def check_gate(line):
    """Fail loudly if the recipe would miss the one-line gate."""
    assert 0 < len(line) <= 200, f"line is {len(line)} characters, gate is 200"
    assert line.count(".") == 1 and line.endswith("."), "not one sentence"
    assert "\n" not in line, "line must stay on one line"
    return len(line)


def main():
    count = check_gate(LINE)
    dest = output_path()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(dest, 0o644)
    print(f"wrote {dest} ({count} characters, one sentence)")
    return dest


if __name__ == "__main__":
    main()
