# Coco Perfume — a 30 mL inspired-by spray you can mix this weekend

[![make.fun competition](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![make.fun rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/hanifestore/coco-perfume/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![make.fun reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/hanifestore/coco-perfume/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

One short DIY recipe for a homemade perfume in the spirit of
Coco Mademoiselle, built from its public notes: Sicilian orange
and bergamot on top, May rose, jasmine and lychee in the heart,
patchouli, vetiver, vanilla and white musk at the base.

The blend is a 30 mL spray at 20% oils, and the arithmetic
closes: 120 drops of oil is 6 mL, plus 24 mL of perfumer's
alcohol makes 30 mL. You mix base, heart, then top, so the
volatile citrus goes in last. The twist is a strip of fresh
orange peel steeped for 30 minutes and removed -- fresh zest
restores the sparkle bottled citrus loses, and the whole thing
rests only overnight, so a beginner can mix it in an afternoon
with a jar, a dropper, a funnel and a spray bottle.

`main.py` writes the recipe (780 characters) to
`/output/entry.txt`, asserting the 1-800 character gate, that
all nine public notes are named, and a byte-exact read-back
before it reports. The recipe itself ends with a patch-test,
a wear timeline from citrus to musk, and a next-batch tweak
for a blend that comes out too sweet.

Run it with Python 3 from this directory:

    python3 main.py

Every run writes byte-identical text; there are no inputs,
no network calls, and no dependencies beyond the standard
library. MIT licensed, see LICENSE.
