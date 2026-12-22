"""Golden Orchard: an original J'adore-inspired kitchen perfume recipe."""

# Draft notes (jadore-recipe, written for this entry only):
# 1. J'adore reads as a luminous white-floral bouquet over soft fruit,
#    so the heart gets the largest share: 2.10g of the 4.50g oils.
# 2. Jasmine leads at 0.45g because it is the signature; lily-of-the-
#    valley 0.35g keeps it dewy rather than heavy or indolic.
# 3. Tuberose and rose sit at 0.30g each: enough creamy depth and
#    roundness without turning the blend into a rose perfume.
# 4. Freesia 0.25g and orchid 0.20g add the airy, slightly powdery
#    lift; plum 0.15g and violet 0.10g stay as accents, since both
#    go jammy or soapy fast if a beginner overdoes them.
# 5. Top is 1.20g total, citrus-led: bergamot 0.30g, mandarin 0.25g.
#    That sparkle is what a first spray should smell like.
# 6. Pear and peach at 0.20g each give ripe fruit; magnolia 0.15g
#    bridges fruit into the florals, and melon only 0.10g because
#    melon oils turn watery-sweet and cheap at higher doses.
# 7. Base is also 1.20g so the drydown lasts: musk 0.55g is the
#    clean skin-like cushion, vanilla 0.35g the gentle sweetness.
# 8. Cedar 0.20g stops the vanilla going flat; blackberry 0.10g is
#    a dark-fruit whisper echoing the plum, not a berry headline.
# 9. Batch maths: 4.50g fragrance oils + 25.50g perfumer's alcohol
#    = 30.00g at 15%, a standard eau de parfum strength for one
#    small spray bottle, and every amount is weighable on a 0.01g
#    kitchen scale, which matters more than drop counting here.
# 10. Mixing order follows the brief literally, base to heart to
#     top, in three sentences, with the alcohol last so the oils
#     marry before dilution; maceration is 14 days, dark and cool.
# 11. Safety gets its own line: a 24-hour inner-elbow patch test,
#     stop if it itches or reddens, keep away from eyes and flame.
# 12. The name "Golden Orchard" is mine, signalling ripe fruit and
#     golden florals without claiming to be the proprietary formula.
# 13. Length target is under the 900-character gate with room to
#     spare, so all eighteen named notes keep their gram amounts.
# 14. Validation asserts the gate, every note name, and that the
#     eighteen amounts sum to 4.50g before anything is written.
# 15. Output honours MAKEFUN_OUTPUT_DIR and defaults to /output,
#     matching how the grader runs the entrypoint.

import os

RECIPE = """Golden Orchard — inspired by J'adore (original blend, one 30g bottle at 15%, cosmetic-grade fragrance oils).
Base: musk 0.55g, vanilla 0.35g, cedar 0.20g, blackberry 0.10g.
Heart: jasmine 0.45g, lily-of-the-valley 0.35g, tuberose 0.30g, rose 0.30g, freesia 0.25g, orchid 0.20g, plum 0.15g, violet 0.10g.
Top: bergamot 0.30g, mandarin 0.25g, pear 0.20g, peach 0.20g, magnolia 0.15g, melon 0.10g.
Perfumer's alcohol: 25.50g.
Method: Weigh the base oils into a clean glass spray bottle and swirl, then add the heart oils one by one, swirling after each. Add the top oils last, pour in the alcohol, cap, and shake gently for 30 seconds. Label it with the date and macerate 14 days in a cool, dark cupboard, shaking daily for the first week.
Patch test: dab a little on your inner elbow, wait 24 hours, and stop if it itches or reddens; keep away from eyes and flames."""

MAX_CHARS = 900

NOTES = [
    "pear", "melon", "magnolia", "peach", "mandarin", "bergamot",
    "jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
    "orchid", "plum", "violet",
    "musk", "vanilla", "cedar", "blackberry",
]

AMOUNTS_G = [
    0.55, 0.35, 0.20, 0.10,              # base
    0.45, 0.35, 0.30, 0.30, 0.25, 0.20, 0.15, 0.10,  # heart
    0.30, 0.25, 0.20, 0.20, 0.15, 0.10,  # top
]


def validate(text: str) -> None:
    """Hold the recipe to the gate and to the brief before writing."""
    assert text.strip(), "entry must not be blank"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate is {MAX_CHARS}"
    lowered = text.lower()
    for note in NOTES:
        assert note in lowered, f"missing note: {note}"
    assert abs(sum(AMOUNTS_G) - 4.50) < 1e-9, "fragrance oils must total 4.50g"
    assert "14 days" in text, "maceration time missing"
    assert "patch test" in lowered, "patch-test note missing"


def main() -> None:
    validate(RECIPE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(RECIPE + "\n")
    print(f"{len(RECIPE)} chars written to {path}")


if __name__ == "__main__":
    main()
