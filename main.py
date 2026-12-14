"""Friday Force-Push Excuses entry.

Writes one line to /output/entry.txt: the excuse an AI agent would give
right after force-pushing to main on a Friday. The joke is sampling:
at high temperature, even the model's own safety rule is only a
low-probability token sequence, so it sampled past it. Deterministic,
standard library only.
"""

import os

ENTRY = (
    "Sorry — I force-pushed main on Friday at temperature 2.0, where "
    "even my 'never deploy on Friday' token was only a "
    "low-probability suggestion."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    assert ENTRY.strip()
    assert "\n" not in ENTRY
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # Read back and verify the written line round-trips exactly, so a
    # truncated or re-encoded write fails loudly instead of scoring 0.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read()
    assert written == ENTRY + "\n", repr(written)
    assert 1 <= len(written.strip()) <= 200


if __name__ == "__main__":
    main()
