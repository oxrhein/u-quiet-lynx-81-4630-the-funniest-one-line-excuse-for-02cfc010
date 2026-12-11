"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes exactly one line (max 120 characters) to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

EXCUSE = (
    "My toddler hid one shoe in the rice cooker "
    "and the dog, our only witness, took a plea deal."
)


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 120, f"excuse is {len(line)} chars, gate is 1-120"
    assert "\n" not in line, "excuse must be exactly one line"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line)

    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == line, "read-back mismatch"
    print(f"entry.txt ready: {len(line)} chars, one line, gate 1-120 OK")


if __name__ == "__main__":
    main()
