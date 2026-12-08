"""EVENTUALLY — the memecoin whose roadmap just says "eventually".

Writes the one-line pitch to /output/entry.txt (UTF-8, one line,
1-160 characters, not blank) — or to $MAKEFUN_OUTPUT_DIR/entry.txt
when that variable is set.

The joke: a memecoin called EVENTUALLY whose entire roadmap is the
word "eventually" has, by definition, never once missed a deadline.
The name and the pitch need each other — the pitch's punch word IS
the coin's name — and the line is delivered with a completely
straight face, like a real pitch.
"""

import os

ENTRY = "EVENTUALLY is the only memecoin whose entire roadmap is the word 'eventually', which is why it has never once missed a deadline."


def main() -> None:
    # Self-check gate (entry.txt must be UTF-8, 1-160 chars, not blank).
    assert ENTRY and ENTRY.strip(), "entry must not be blank"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(output_path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt round-trip mismatch"


if __name__ == "__main__":
    main()
