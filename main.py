#!/usr/bin/env python3
"""The Coco Mademoiselle Copycat Perfume Recipe Contest.

Writes one DIY perfume recipe (1-800 characters) to
/output/entry.txt.

Judge checklist (from the bounty brief, most important first):
1. A DIY recipe for a homemade perfume recreating the Coco
   Mademoiselle scent from its public notes.
2. Clear ordered steps and simple quantities a beginner could
   follow at home in an afternoon.
3. The public notes as described: Sicilian orange and bergamot
   on top, May rose, jasmine and lychee in the heart, patchouli,
   vetiver, vanilla and white musk at the base.
4. Ordinary ingredients and household equipment, no lab gear
   and no long maceration.
5. A distinct inspired-by blend with a fresh idea of its own.

Design: a 30 mL spray at 20% oils. The drops close exactly --
120 drops of oil is 6 mL at 20 drops per mL, plus 24 mL of
perfumer's alcohol makes 30 mL. Layers run base, heart, top so
the volatile citrus goes in last. The fresh idea is a strip of
orange peel steeped for 30 minutes and removed: fresh zest
restores the sparkle bottled citrus loses, with no long
maceration. The recipe ends with a wear timeline and a
next-batch adjustment that keeps the total at 120 drops.

Revision (13 Dec, after first run): the first draft ran 790
characters with a clumsy "Need oils below" opening, dropped
vetiver from the wear timeline, and never said patch-test.
The spec line now carries the note count, the timeline names
every base note, and trimming the solvent alternative to
"190-proof alcohol" brings the text to 780 characters, safely
inside the 800 gate even counting the trailing newline.
"""

import os

RECIPE = """Coco-inspired 30 mL spray, 20% oils, 9 notes. Need: oils, perfumer's alcohol or 190-proof alcohol, jar, dropper, funnel, 30 mL spray bottle, 2 cm orange peel.
1) Base: patchouli 8 drops, vetiver 4, vanilla 10, white musk 8. Swirl 10 seconds.
2) Heart: May rose 18, jasmine 12, lychee 18; swirl. Lychee bridges rose to vanilla: juicy, not powdery.
3) Top: Sicilian orange 24, bergamot 18. Add peel, cover 30 minutes, remove: fresh zest restores sparkle bottled citrus loses.
4) Add 24 mL alcohol (120 drops oils = 6 mL; 6+24=30). Shake 30 seconds; funnel into bottle.
5) Rest overnight in the dark, shake, patch-test, spray wrist: citrus 15 minutes, rose-jasmine-lychee next, patchouli-vetiver-vanilla-musk last. Too sharp? Wait a day. Too sweet next batch: vanilla 6, bergamot 22."""


def main() -> None:
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    for note in ("Sicilian orange", "bergamot", "May rose", "jasmine",
                 "lychee", "patchouli", "vetiver", "vanilla",
                 "white musk"):
        assert note in RECIPE, note
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    with open("/output/entry.txt", encoding="utf-8") as f:
        assert f.read() == RECIPE + "\n", "entry.txt must match RECIPE"
    print(f"{len(RECIPE)} chars")


if __name__ == "__main__":
    main()
