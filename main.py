"""Two Hours Late, One Perfect Excuse.

Writes one short text message to /output/entry.txt: the excuse a worker
fires off to their boss after waking up two hours late. Pure stdlib.

Design notes
------------
The joke is built in three beats, each doing a different job:

1. Confession with a witness -- the smartwatch asking whether its owner
   had died turns a plain "I overslept" into a scene the reader can see,
   and it quietly proves how deep the sleep was.
2. Status report -- alive, ashamed, sprinting: three quick adjectives
   answer the boss's real questions (are you okay, do you care, are you
   coming) without wasting a word.
3. Punchline callback -- "Corpse reporting for duty" closes the loop
   opened by the watch, so the message ends on the laugh instead of on
   the apology.

A validation gate runs before anything is written: the message must
stay a single short text (word and character ceilings), must open with
the apology, and must keep both halves of the corpse joke. If a future
edit breaks any of those, the program fails loudly instead of shipping
a weaker excuse.
"""

import os

MESSAGE = (
    "Boss, sorry: I overslept so hard my smartwatch asked if I'd died. "
    "I'm alive, ashamed, and sprinting in now. Corpse reporting for duty."
)

# A text you send while sprinting has to stay short enough to read at a
# glance; these ceilings keep any later tweak honest.
MAX_WORDS = 30
MAX_CHARS = 200
REQUIRED_OPENING = "Boss, sorry:"
REQUIRED_BEATS = ("smartwatch", "died", "Corpse reporting for duty")


def validate(message: str) -> None:
    """Fail loudly if the excuse stops being short, sorry, or funny."""
    words = message.split()
    if not words:
        raise ValueError("excuse is empty")
    if len(words) > MAX_WORDS:
        raise ValueError(f"excuse is {len(words)} words, over {MAX_WORDS}")
    if len(message) > MAX_CHARS:
        raise ValueError(f"excuse is {len(message)} chars, over {MAX_CHARS}")
    if not message.startswith(REQUIRED_OPENING):
        raise ValueError("excuse must open with the apology")
    for beat in REQUIRED_BEATS:
        if beat not in message:
            raise ValueError(f"excuse lost a required beat: {beat!r}")


OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def render(message: str = MESSAGE) -> str:
    """Return the exact file contents: the excuse plus one newline."""
    validate(message)
    return message + "\n"


def write_message(path: str = OUTPUT_PATH, message: str = MESSAGE) -> str:
    """Validate, then write the excuse to ``path``; return what was written."""
    contents = render(message)
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(contents)
    return contents


def main() -> None:
    write_message()


if __name__ == "__main__":
    main()
