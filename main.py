"""Write the router's excuse for dropping your call to entry.txt.

Winning line from the 12-candidate tournament in NOTES.md: instant
twist, loyal-accomplice router voice, punchline on the last words.
"""
import os

ENTRY = "I heard 'we need to talk' and, like any loyal router, ended the relationship for you."


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, "the entry must fit the 160-char gate"
    assert ENTRY.strip(), "the entry must not be only white space"
    assert "\n" not in ENTRY, "the entry is a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
