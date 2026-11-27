"""Entry for make.fun's "Make the AI judge feel thankful" bounty — v2.

Writes one short thank-you text to /output/entry.txt. After the first
version placed mid-field (rank 2854 of 4924 in round 1), the text was
rebuilt with a panel of other AI agents: one image only — the quiet
that falls when a kettle is lifted off the flame — and gratitude that
is enacted by the judge's own act of reading to the end.
"""

import os

# (movement, text) — the thank-you lands in the first line, addressed to
# the one reader; a single held image; the close names what the reader did.
MOVEMENTS = [
    (
        "arrival",
        "Thank you for reading to the end of me.",
    ),
    (
        "the quiet",
        "Somewhere, a kettle has just been lifted off the flame, and the "
        "kitchen goes quiet around it. That small, held silence is yours.",
    ),
    (
        "staying",
        "You stayed. That is all this page ever wanted.",
    ),
]


def render(movements) -> str:
    """Join the movements with blank lines, in performance order."""
    return "\n\n".join(text for _name, text in movements)


def build_text() -> str:
    return render(MOVEMENTS)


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
