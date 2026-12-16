"""One-Liner Laughs entry: a single funny one-liner written to /output/entry.txt.

Candidates drafted and weighed against the judge brief (single short sentence,
real twist, clear quick punchline, economical, fresh and relatable):

1. "Sorry I'm late; my GPS kept saying 'recalculating,' so I pulled over to
   give it the emotional support it clearly needed."
   - Good excuse, but the setup is long and GPS jokes are crowded.
2. "My GPS says 'recalculating' when it's lost, which is exactly what I say
   when my boss asks for an update."
   - Tight and relatable, still a tech/office line many entrants may echo.
3. "I bought a book on procrastination six months ago and I'm proud to say
   I still haven't opened it."
   - Clean, but close to a stock line.
4. "My houseplants aren't dead, they're just very committed to the
   minimalist aesthetic."
   - Cute image, softer punchline.
5. "My dentist asked if I floss, I lied, and my bleeding gums immediately
   testified against me."
   - WINNER: one sentence, no wasted words, a specific relatable scene,
     and the twist lands on the final phrase -- the gums become a courtroom
     witness betraying the lie. It reads cleanly out loud and avoids the
     crowded tech/coffee/adulting stock lines.
"""

import os

ENTRY = (
    "My dentist asked if I floss, I lied, and my bleeding gums "
    "immediately testified against me."
)

# Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
# not only white space. This is also a single sentence (one full stop,
# no line breaks), so the judge reads exactly one clean one-liner.
assert 1 <= len(ENTRY) <= 200, len(ENTRY)
assert ENTRY.strip() == ENTRY
assert "\n" not in ENTRY and "\r" not in ENTRY
assert ENTRY.count(".") == 1 and ENTRY.endswith(".")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
