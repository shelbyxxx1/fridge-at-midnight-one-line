"""Entry for One Line: The Fridge at Midnight.

Writes one sentence (1-280 characters, UTF-8) to entry.txt inside the
output directory: MAKEFUN_OUTPUT_DIR when set, otherwise /output.
The output directory itself is never deleted or replaced.
"""

import os

LINE = (
    "At midnight I opened the fridge, declared nothing, smuggled a "
    "meatball past my sleeping conscience, and ate the evidence before "
    "customs woke up."
)


def main() -> None:
    # Gate contract: UTF-8, 1-280 characters, not only whitespace.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
