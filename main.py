# SPDX-License-Identifier: MIT
"""One-Liner Laughs: write one short joke to /output/entry.txt.

Drafting notes (judge brief: one short sentence, light humour, lands fast):
- GPS "recalculating" excuse: relatable, but the setup eats the punchline.
- Procrastination book never opened: clean, but close to a stock line.
- Houseplants committed to minimalism: cute image, softer twist.
- Dentist/floss lie: a specific scene everyone knows, and the betrayal
  can land in the final word if the sentence stays economical.

Chosen line keeps the dentist scene but cuts it to one breath: the lie
is told, then the gums volunteer as a witness. Second pass swapped
"floss" for "flossed" (the question is about habit, the answer is the
lie) and dropped "immediately" -- "asked to testify" lands harder as
the last three words than a longer courtroom phrase. No tech, coffee,
or adulting stock material, nothing mean, one full stop.
"""

import os
import pathlib
import sys

ENTRY = (
    "My dentist asked if I flossed; I said yes, and my gums "
    "asked to testify."
)


def validate(text: str) -> str:
    """Enforce the gate before writing: one line, 1-200 UTF-8 chars."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry is {len(text)} chars, gate is 1-200")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be blank or carry edge whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")
    text.encode("utf-8")
    return text


def main() -> int:
    text = validate(ENTRY)
    out_dir = pathlib.Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(f"{len(text)} chars: {text}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
