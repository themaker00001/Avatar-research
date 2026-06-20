"""
research/evaluate.py

Generates the comparison data used in the write-up:
  1. Diversity metrics: uniform random vs stratified diverse sampling,
     at a batch size matching a typical "browse generated avatars" session.
  2. A folder of paired SVGs (harmony-palette vs random-palette, same
     attributes) ready to drop into a side-by-side survey (e.g. Google Forms).

Run with:
    python -m research.evaluate
from the project root.
"""

import os
import random
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from avatar_generator import (  # noqa: E402
    ATTRIBUTES,
    uniform_random_batch,
    stratified_diverse_batch,
    batch_diversity_report,
    generate_palette,
    generate_random_baseline_palette,
    render_avatar_svg,
)

OUT_DIR = os.path.join(os.path.dirname(__file__), "output")
SURVEY_DIR = os.path.join(OUT_DIR, "survey_pairs")


def run_diversity_comparison(batch_size: int = 12, trials: int = 200):
    """Average diversity over many trials so the comparison isn't a fluke
    of one random seed -- this is the number you report in the write-up."""
    random_totals = []
    diverse_totals = []
    for t in range(trials):
        rb = uniform_random_batch(batch_size, seed=t)
        db = stratified_diverse_batch(batch_size, seed=t)
        random_totals.append(batch_diversity_report(rb)["_average"])
        diverse_totals.append(batch_diversity_report(db)["_average"])

    avg_random = sum(random_totals) / trials
    avg_diverse = sum(diverse_totals) / trials
    print(f"\n=== Diversity comparison (batch_size={batch_size}, trials={trials}) ===")
    print(f"Uniform random sampling   -> avg normalized entropy: {avg_random:.4f}")
    print(f"Stratified diverse sampling -> avg normalized entropy: {avg_diverse:.4f}")
    print(f"Improvement: {(avg_diverse - avg_random) / avg_random * 100:.1f}%")
    return avg_random, avg_diverse


def generate_survey_pairs(n_pairs: int = 20):
    """For each pair: same random attribute set, two palettes (harmony vs
    random baseline). Save both SVGs so they can be dropped side-by-side
    into a survey without revealing which is which."""
    os.makedirs(SURVEY_DIR, exist_ok=True)
    rng = random.Random(7)

    for i in range(n_pairs):
        attrs = {k: rng.choice(v) for k, v in ATTRIBUTES.items()}
        harmony_palette = generate_palette(seed=i)
        random_palette = generate_random_baseline_palette(seed=i)

        svg_a = render_avatar_svg(attrs, harmony_palette)
        svg_b = render_avatar_svg(attrs, random_palette)

        with open(os.path.join(SURVEY_DIR, f"pair_{i:02d}_harmony.svg"), "w") as f:
            f.write(svg_a)
        with open(os.path.join(SURVEY_DIR, f"pair_{i:02d}_random.svg"), "w") as f:
            f.write(svg_b)

    print(f"\n=== Survey pairs ===")
    print(f"Wrote {n_pairs} harmony/random SVG pairs to {SURVEY_DIR}")
    print("Drop these into a Google Form (side by side, randomized left/right)")
    print("and ask: 'Which color combination looks more intentional / pleasing?'")


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    run_diversity_comparison()
    generate_survey_pairs()
