"""The Solana One-Liner Open — entry for account A (overtheraa).

Writes one line of copy pitching Solana to /output/entry.txt.
Standard library only, deterministic, no network, no model calls.
"""

import os

LINE = (
    "Solana settles a payment before your coffee cools \u2014 "
    "money moving at the speed of a text."
)

MAX_CHARS = 200


def main() -> None:
    # Self-check the gate: 1-200 chars, not only whitespace, single line,
    # valid UTF-8.
    assert LINE, "line must not be empty"
    assert not LINE.isspace(), "line must not be only whitespace"
    assert len(LINE) <= MAX_CHARS, f"line is {len(LINE)} chars, over 200"
    assert LINE == LINE.strip(), "line must not start or end with whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    LINE.encode("utf-8")

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")

    print(f"Wrote entry.txt ({len(LINE)} chars): {LINE}")


if __name__ == "__main__":
    main()
