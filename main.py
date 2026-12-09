"""Your Cat's One-Line Review of Your Life Choices.

Writes one line (at most 199 characters) to /output/entry.txt:
the review a cat would leave its human, judging the career, the
hours, the dating record and the 3 a.m. lap audit in one breath.
"""

import os

LINE = (
    "Two stars: he works sixty hours to afford a sofa he never sits "
    "on, dates people who dislike cats, and calls my 3 a.m. lap audit "
    "a phase. Staff. Barely trainable."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 199, len(line)
    assert "\n" not in line and line == line.strip()
    assert "cat" not in line.lower()  # the cat never explains itself
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
