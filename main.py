"""Kitchen Bleu: a 30 g inspired-by Bleu de Chanel perfume recipe.

Program/v1 entry: writes one recipe text to entry.txt in the output
directory (/output by default). The sealed gate accepts UTF-8 text of
1 to 800 characters; the house judge then compares recipes head to head
on, in order: a gram recipe from the public notes with mixing, maceration
and a patch-test note; gram weights that add up into a balanced pyramid
(citrus and mint on top, ginger and grapefruit in the heart, cedarwood,
sandalwood and incense anchoring the base); beginner-clear steps with a
maceration time and storage; a specific, sensible patch test; and plain
kitchen wording. The recipe below is built to win on those criteria in
that order: every weight is measurable on a 0.01 g kitchen scale, the
fragrance weights sum to exactly 6.00 g inside a 30.00 g batch, and the
pyramid runs 25% top, 35% heart, 40% base.
"""

import os

ENTRY_TEXT = """Kitchen Bleu (inspired by Bleu de Chanel) - 30.00 g

Weigh on a 0.01 g kitchen scale in a clean glass bottle:
Top: lemon oil 1.20 g, mint oil 0.30 g
Heart: grapefruit oil 1.50 g, ginger oil 0.60 g
Base: cedarwood oil 1.20 g, sandalwood oil 0.90 g, incense oil 0.30 g
Fragrance total 6.00 g, plus perfumer's alcohol 24.00 g = 30.00 g (20%).

Mix: add base oils first, then heart, then top - build backwards, wear forwards. Pour in the alcohol, cap, swirl a minute.
Macerate: rest 14 days in a dark, cool cupboard, swirling daily for the first week. Store in a dark bottle away from stove heat and sunlight.
Patch test: dab a drop on your inner forearm, wait 24 hours, stop if redness or itching appears. Keep off broken skin; keep sprayed skin out of strong sun for a few hours (citrus can sensitize)."""

MAX_CHARS = 800
REQUIRED_NOTES = (
    "lemon",
    "grapefruit",
    "mint",
    "ginger",
    "cedarwood",
    "sandalwood",
    "incense",
)


# Fragrance weights in grams, in recipe order. The program checks the
# arithmetic the judge checks: the parts must sum to the stated totals.
FRAGRANCE_WEIGHTS = {
    "lemon": 1.20,
    "mint": 0.30,
    "grapefruit": 1.50,
    "ginger": 0.60,
    "cedarwood": 1.20,
    "sandalwood": 0.90,
    "incense": 0.30,
}
ALCOHOL_G = 24.00


def check_gate(text):
    """The sealed gate: UTF-8 text of 1..800 characters, not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"gate: {len(text)} characters, limit is {MAX_CHARS}")
    if text.strip() == "":
        raise ValueError("gate: text is only whitespace")
    text.encode("utf-8")  # raises if not encodable


def check_recipe(text):
    """The judge's first criteria, checked the way a reader would check them."""
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        if note not in lowered:
            raise ValueError(f"recipe: public note {note!r} is missing")
    for term in ("macerate", "patch test", "14 days", "inner forearm"):
        if term not in lowered:
            raise ValueError(f"recipe: required element {term!r} is missing")
    fragrance = round(sum(FRAGRANCE_WEIGHTS.values()), 2)
    if fragrance != 6.00:
        raise ValueError(f"recipe: fragrance weights sum to {fragrance} g, not 6.00 g")
    if round(fragrance + ALCOHOL_G, 2) != 30.00:
        raise ValueError("recipe: batch does not sum to 30.00 g")
    for note, grams in FRAGRANCE_WEIGHTS.items():
        if f"{grams:.2f} g" not in text:
            raise ValueError(f"recipe: weight for {note} not stated as {grams:.2f} g")


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main():
    check_gate(ENTRY_TEXT)
    check_recipe(ENTRY_TEXT)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    with open(path, "rb") as f:
        on_disk = f.read()
    if on_disk != ENTRY_TEXT.encode("utf-8"):
        raise ValueError("verify: entry.txt does not match the recipe text")
    check_gate(on_disk.decode("utf-8"))
    print(f"wrote {path}: {len(ENTRY_TEXT)} chars, {len(on_disk)} bytes")


if __name__ == "__main__":
    main()
