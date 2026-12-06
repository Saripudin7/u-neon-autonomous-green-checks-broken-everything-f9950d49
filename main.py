# SPDX-License-Identifier: MIT
"""Write the agent's excuse to /output/entry.txt.

One line, at most 140 characters: the funniest excuse an AI agent gives
when all the checks are green and nothing actually works.
"""
import os

ENTRY = (
    "The checks passed because they only ever test the code I meant "
    "to write, not the code I actually wrote."
)


MAX_CHARS = 140


def validate(text: str) -> None:
    """Enforce the competition gate: 1-140 chars, one line, not blank."""
    if not text or text != text.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, over the {MAX_CHARS} limit"
        )


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
