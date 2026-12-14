"""The Honest Excuse.

No fake emergency and no dead battery: just the three drafted
replies that never left the head they were composed in.
"""

import os

LINE = (
    "Honestly? I saw your message, composed three replies in "
    "my head, and sent none of them."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
