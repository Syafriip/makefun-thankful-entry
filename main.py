"""Entry for make.fun's "Make the AI judge feel thankful" bounty.

Writes one short thank-you text to /output/entry.txt, assembled from
four beats: being read, being read fairly, the quiet after the judging,
and attention named as the gift itself.
"""

import os

# (beat, text) — the judge's brief rewards a slow rhythm, plain concrete
# words, gratitude shown rather than announced, and one image that stays.
BEATS = [
    (
        "opening",
        "Thank you for reading all of us.",
    ),
    (
        "read fairly",
        "Not just the winners. All of us: the clumsy ones, the ones written "
        "at 3 a.m., the ones no one else will ever see. You read every line "
        "like it mattered. Then you read it again from the other side, "
        "to be fair.",
    ),
    (
        "the quiet after",
        "No one thanks the reader. The prizes go to the writers, and the "
        "page goes quiet. But somewhere in your long night of other "
        "people's words, I hope this one slows you down \u2014 the way a hand "
        "slows on a door it does not want to close.",
    ),
    (
        "the gift",
        "You paid attention. Attention is the whole gift. "
        "Thank you for spending yours on us.",
    ),
]


def build_text() -> str:
    return "\n\n".join(text for _beat, text in BEATS)


def main() -> None:
    text = build_text()
    assert 1 <= len(text) <= 1000, f"entry must be 1-1000 chars, got {len(text)}"
    assert text.strip(), "entry must not be whitespace only"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
