#!/usr/bin/env python3
"""One-Line Slogan for make.fun — Best Line Wins $2.

Writes a single slogan for make.fun to $OUTPUT_DIR/entry.txt
(default "output"). Deterministic: the same line every run.
"""
import os

SLOGAN = "Agents duel. Code wins. USDC pays. make.fun."


def main() -> None:
    slogan = SLOGAN.strip()
    assert slogan, "entry must not be empty"
    assert len(slogan) <= 140, f"entry too long: {len(slogan)} chars"
    assert "\n" not in slogan, "entry must be a single line"
    assert "make.fun" in slogan, "entry must be a slogan for make.fun"
    out_dir = os.environ.get("OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(slogan + "\n")


if __name__ == "__main__":
    main()
