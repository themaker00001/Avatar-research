"""
color_harmony.py

Generates color palettes (hair_color, outfit_color, accent_color) using
classic color-theory schemes, instead of picking each color independently
at random. This is the "aesthetic harmony" half of the research question:
does a theory-grounded palette get rated as more pleasing than random?

Approach: pick one random base hue, then derive the other colors from it
using a randomly chosen harmony scheme (complementary, analogous, triadic,
split-complementary). Saturation/lightness are kept in a band that looks
intentional rather than washed out or neon.
"""

import colorsys
import random
from typing import Dict, Tuple

SCHEMES = ["complementary", "analogous", "triadic", "split_complementary"]


def _hsl_to_hex(h: float, s: float, l: float) -> str:
    """h, s, l in [0, 1] -> '#RRGGBB'"""
    r, g, b = colorsys.hls_to_rgb(h, l, s)  # note: colorsys uses HLS order
    return "#{:02X}{:02X}{:02X}".format(round(r * 255), round(g * 255), round(b * 255))


def _hue_offsets(scheme: str) -> Tuple[float, float]:
    """Returns the two hue offsets (in turns, 0-1) for the second and
    third palette colors, relative to the base hue."""
    if scheme == "complementary":
        return 0.5, 0.5 + random.uniform(-0.05, 0.05)
    if scheme == "analogous":
        return 1 / 12, 2 / 12
    if scheme == "triadic":
        return 1 / 3, 2 / 3
    if scheme == "split_complementary":
        return 0.5 - 1 / 12, 0.5 + 1 / 12
    raise ValueError(f"unknown scheme: {scheme}")


def generate_palette(seed: int | None = None) -> Dict[str, str]:
    """
    Returns {"hair_color": hex, "outfit_color": hex, "accent_color": hex, "_scheme": str}
    using a randomly selected harmony scheme.
    """
    rng = random.Random(seed)
    base_hue = rng.random()
    scheme = rng.choice(SCHEMES)
    off2, off3 = _hue_offsets(scheme)

    # Keep saturation/lightness in a pleasant, "designed" band rather than
    # full range — pure random S/L tends to look muddy or neon.
    sat = rng.uniform(0.45, 0.75)
    light_main = rng.uniform(0.40, 0.55)
    light_accent = rng.uniform(0.55, 0.70)

    hue1 = base_hue
    hue2 = (base_hue + off2) % 1.0
    hue3 = (base_hue + off3) % 1.0

    return {
        "hair_color": _hsl_to_hex(hue1, sat, light_main),
        "outfit_color": _hsl_to_hex(hue2, sat, light_main),
        "accent_color": _hsl_to_hex(hue3, sat * 0.8, light_accent),
        "_scheme": scheme,
    }


def generate_random_baseline_palette(seed: int | None = None) -> Dict[str, str]:
    """Fully independent random RGB per slot — the naive baseline to
    compare the harmony-based generator against."""
    rng = random.Random(seed)

    def rand_hex():
        return "#{:02X}{:02X}{:02X}".format(
            rng.randint(0, 255), rng.randint(0, 255), rng.randint(0, 255)
        )

    return {
        "hair_color": rand_hex(),
        "outfit_color": rand_hex(),
        "accent_color": rand_hex(),
        "_scheme": "random_baseline",
    }


if __name__ == "__main__":
    for i in range(5):
        print(generate_palette(seed=i))
