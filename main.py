"""Coco Mademoiselle copycat recipe entry.

Writes one short DIY perfume recipe to entry.txt in the output
directory the grader names through MAKEFUN_OUTPUT_DIR.
"""

import os

RECIPE = """Mademoiselle, Upside Down — a 30 ml inspired-by blend to mix this afternoon.

You need a 30 ml glass spray bottle, 24 ml perfumer's alcohol (or 190-proof vodka), and fragrance oils: 120 drops, 20% strength.

1. Base first, straight into the bottle: 18 drops patchouli, 16 white musk, 14 vanilla, 8 vetiver. Swirl 10 seconds.
2. Heart next: 14 drops May rose, 12 jasmine, 8 lychee. Swirl again.
3. Top last, to stay bright: 18 drops Sicilian orange, 12 bergamot.
4. Top up with the alcohol, cap, and shake 30 seconds.
5. Rest 48 hours in a dark cupboard, shaking daily. Wearable tomorrow, rounder in two days.

The upside-down trick: heavy base oils coat the glass first and anchor the citrus, so the orange sparkle outlasts lunch. Patch-test first; keep away from flames.
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


if __name__ == "__main__":
    main()
