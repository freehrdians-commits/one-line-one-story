"""One Line, One Whole Story — entry program.

Writes a single one-line story (1-240 UTF-8 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).

The story: Mara, a widow who kept her dead husband's voicemail for eleven
years, deletes it halfway through — and hears her own voice answer.
Character, turn, and an ending that reframes everything before it.
"""

import os

STORY = (
    "For eleven years Mara kept her dead husband's voicemail, playing it "
    "every birthday; this year she deleted it halfway through \u2014 and "
    "for the first time, she heard herself answer."
)


def main() -> None:
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-240
    # characters, not only whitespace, on exactly one line.
    text = STORY.strip()
    assert 1 <= len(text) <= 240, f"story is {len(text)} chars, must be 1-240"
    assert "\n" not in text, "story must be a single line"
    assert text, "story must not be blank"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
