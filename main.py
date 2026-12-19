"""Two Hours Late, One Perfect Excuse.

Writes one short text message to /output/entry.txt: the excuse a worker
fires off to their boss after waking up two hours late. Pure stdlib.
"""

import os

MESSAGE = (
    "Boss, sorry: I overslept so hard my smartwatch asked if I'd died. "
    "I'm alive, ashamed, and sprinting in now. Corpse reporting for duty."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")


if __name__ == "__main__":
    main()
