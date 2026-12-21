#!/usr/bin/env python3
"""Good Girl, Inspired: A Kitchen Perfumery Recipe.

Writes a kitchen perfumery recipe into entry.txt, inspired by
the public Good Girl notes (almond, coffee, jasmine sambac,
tuberose, tonka, cacao): grams per material, beginner mixing
and maceration steps, curing time, and patch-test safety. It
is an inspired-by home blend, not a copy of the formula.
"""
import os
from pathlib import Path

RECIPE = (
    "Good Girl, inspired (kitchen version, 30 g batch). "
    "You need a 0.01 g scale, amber bottle, 25 g perfumer's alcohol "
    "or 190-proof vodka. Blend in this order, swirling 30 seconds "
    "between each: tonka absolute 0.9 g, cacao absolute 0.6 g (warm "
    "base), coffee absolute 0.45 g, benzoin resinoid 0.3 g for hold, "
    "jasmine sambac absolute 0.75 g, tuberose absolute 0.6 g, bitter "
    "almond oil 0.12 g (sparingly, it shouts), bergamot oil 0.28 g "
    "last for lift. Top up with alcohol to 30 g, cap, shake 1 "
    "minute. Macerate dark 14 days, shaking daily; the coffee-almond "
    "opening softens and white flowers come forward around day 10. "
    "Rest 2 days, decant off sediment through a coffee filter. "
    "Curing total: about 2.5 weeks. Safety: inspired-by home blend, "
    "not the original formula. Patch test one drop inside the "
    "elbow, wait 24 hours, stop if it itches or reddens. Keep off "
    "broken skin, away from eyes, children and flame; almond and "
    "bergamot can irritate, so never wear it stronger than this."
)


def main() -> None:
    # The gate accepts 1 to 1000 characters.
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
