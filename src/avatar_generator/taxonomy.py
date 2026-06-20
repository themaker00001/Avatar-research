"""
taxonomy.py

Defines the attribute space for the avatar system. Every avatar is a
dict mapping attribute name -> chosen value. Keeping this in one place
means the color harmony module, the diversity sampler, and the
compositor all stay in sync.

Skin tones use approximate Fitzpatrick-inspired hex anchors spread
across the full range, deliberately not clustered at one end — this
matters later for the diversity/representation analysis.
"""

from typing import Dict, List

# Each attribute: list of possible discrete values.
# Keep these lists *intentionally* diverse rather than defaulting to
# whatever was fastest to draw — that choice is part of the research framing.

ATTRIBUTES: Dict[str, List[str]] = {
    "skin_tone": [
        "#FFE0BD",  # very light
        "#F1C27D",
        "#E0AC69",
        "#C68642",
        "#8D5524",
        "#5C3317",  # deep
    ],
    "face_shape": ["oval", "round", "square", "heart", "long"],
    "hair_type": ["straight", "wavy", "curly", "coily", "shaved", "bald"],
    "hair_style": ["short", "medium", "long", "updo", "buzz"],
    "body_type": ["slim", "average", "broad", "curvy", "stocky"],
    "outfit": ["tshirt", "hoodie", "blazer", "dress", "tank_top"],
    "accessory": ["none", "glasses", "earrings", "hat", "headphones"],
}

# Attributes that get a *color* assigned by the color_harmony module,
# separate from skin_tone (which is treated as an identity attribute,
# not a "palette slot", so it is never algorithmically swapped for
# aesthetic reasons alone).
PALETTE_SLOTS: List[str] = ["hair_color", "outfit_color", "accent_color"]


def attribute_names() -> List[str]:
    return list(ATTRIBUTES.keys())


def value_count(attribute: str) -> int:
    return len(ATTRIBUTES[attribute])
