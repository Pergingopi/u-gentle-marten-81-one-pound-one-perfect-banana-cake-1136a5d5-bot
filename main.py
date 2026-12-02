#!/usr/bin/env python3
"""One Pound, One Perfect Banana Cake.

Writes the recipe entry to <output>/entry.txt.

The output directory is taken from the OUTPUT_DIR environment variable,
or from the first command-line argument, defaulting to /output.

The entry is one literal: the recipe was tuned as a single piece of
writing against the house gate (UTF-8 text of 1 to 1000 characters),
so the program keeps it whole instead of assembling it from parts.
`check_gate` enforces that gate before anything is written, so a bad
edit fails loudly here instead of in front of the judge.
"""

import os
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Entry text (991 characters)
#
# One pound (454 g) each of flour, butter, sugar, eggs and ripe bananas,
# with mixing and baking steps, two variations and three fail-proof tips
# (moist crumb, even rise, banana flavour) for a first-time baker.
# ---------------------------------------------------------------------------

ENTRY = """ONE-POUND BANANA CAKE

Golden, moist and deeply banana-scented, with a tender crumb.

YOU NEED \u2014 1 lb (454 g) of each: plain flour; unsalted butter, softened; caster sugar; eggs, 8 large; ripe bananas, mashed. Plus 2 tsp baking powder, 1 tsp soda, 1 tsp vanilla, 1/2 tsp salt.

METHOD: Heat oven to 170\u00b0C (325\u00b0F); butter and line a 23 cm tin or 900 g loaf tin. Cream butter and sugar 4 min until pale. Beat in eggs one at a time, then vanilla and banana. Fold in the sifted dry ingredients in two goes, just until combined. Bake 55\u201365 min until a skewer comes out clean. Cool 15 min, then turn out.

VARIATIONS: (1) Chocolate swirl \u2014 fold in 100 g dark chocolate chips. (2) Walnut crunch \u2014 top with 60 g walnuts and 2 tbsp demerara sugar.

TIPS: (1) Moist crumb \u2014 weigh everything, use almost-black bananas, never over-mix. (2) Even rise \u2014 room-temperature butter and eggs; keep the door shut 40 min. (3) Banana flavour \u2014 mash bananas soupy with a pinch of salt; under-ripe ones bake bland.
"""

# House gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters,
# not only white space.
GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 1000


def check_gate(text: str) -> None:
    """Raise ValueError when the entry would fail the house gate."""
    text.encode("utf-8")  # must be encodable UTF-8 text
    if not GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-1000")
    if not text.strip():
        raise ValueError("entry is only white space")


# ---------------------------------------------------------------------------
# Entry point
# ---------------------------------------------------------------------------

def main(argv) -> int:
    check_gate(ENTRY)
    output_dir = Path(argv[1] if len(argv) > 1 else os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)
    print(f"wrote {target} ({len(ENTRY)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
