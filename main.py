"""The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call.

Gate: /output/entry.txt, UTF-8, 1-160 characters.
"""

import os

ENTRY = "I didn't drop your call. I saw your boss join, panicked on your behalf, and filed it under 'emotional support outage.' You're welcome."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Creative note: Router as loyal accomplice: it saw the boss join and chose mercy, then expects thanks.
