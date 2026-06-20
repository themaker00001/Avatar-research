"""
compositor.py

Turns an attribute dict + a color palette into a single SVG string.

NOTE: parts here are simple procedural shapes (circles/paths), not hand
drawn art — this is a functional placeholder so the whole pipeline runs
end-to-end. Swap in real SVG part files from assets/parts/ once you've
drawn them; the function signature (attributes -> svg string) doesn't
need to change, only the internals.
"""

from typing import Dict

FACE_SHAPE_RX = {
    "oval": (55, 65),
    "round": (60, 60),
    "square": (58, 58),
    "heart": (56, 64),
    "long": (50, 70),
}

HAIR_PATHS = {
    "straight": '<path d="M40,60 Q100,10 160,60 L160,90 Q100,40 40,90 Z" fill="{c}"/>',
    "wavy": '<path d="M35,65 Q60,30 100,40 Q140,30 165,65 L160,100 Q100,60 40,100 Z" fill="{c}"/>',
    "curly": '<circle cx="55" cy="55" r="20" fill="{c}"/><circle cx="100" cy="40" r="22" fill="{c}"/><circle cx="145" cy="55" r="20" fill="{c}"/>',
    "coily": '<circle cx="50" cy="50" r="16" fill="{c}"/><circle cx="80" cy="35" r="18" fill="{c}"/><circle cx="120" cy="35" r="18" fill="{c}"/><circle cx="150" cy="50" r="16" fill="{c}"/>',
    "shaved": '<path d="M45,65 Q100,35 155,65 L155,75 Q100,50 45,75 Z" fill="{c}" opacity="0.5"/>',
    "bald": "",
}

OUTFIT_SHAPES = {
    "tshirt": '<path d="M60,180 L60,140 L80,125 L120,125 L140,140 L140,180 Z" fill="{c}"/>',
    "hoodie": '<path d="M55,185 L55,135 L75,118 L100,128 L125,118 L145,135 L145,185 Z" fill="{c}"/>',
    "blazer": '<path d="M58,182 L58,138 L82,122 L100,132 L118,122 L142,138 L142,182 Z" fill="{c}"/><line x1="100" y1="132" x2="100" y2="182" stroke="black" stroke-opacity="0.15"/>',
    "dress": '<path d="M65,182 L60,135 L80,122 L120,122 L140,135 L135,182 Z" fill="{c}"/>',
    "tank_top": '<path d="M68,180 L68,140 L85,130 L115,130 L132,140 L132,180 Z" fill="{c}"/>',
}

ACCESSORY_SHAPES = {
    "none": "",
    "glasses": '<circle cx="82" cy="100" r="12" fill="none" stroke="#222" stroke-width="3"/><circle cx="118" cy="100" r="12" fill="none" stroke="#222" stroke-width="3"/><line x1="94" y1="100" x2="106" y2="100" stroke="#222" stroke-width="3"/>',
    "earrings": '<circle cx="62" cy="118" r="3" fill="{accent}"/><circle cx="138" cy="118" r="3" fill="{accent}"/>',
    "hat": '<path d="M45,55 Q100,15 155,55 L155,62 L45,62 Z" fill="{accent}"/>',
    "headphones": '<path d="M55,70 Q100,30 145,70" fill="none" stroke="{accent}" stroke-width="5"/><rect x="48" y="68" width="14" height="20" rx="4" fill="{accent}"/><rect x="138" y="68" width="14" height="20" rx="4" fill="{accent}"/>',
}


def render_avatar_svg(attributes: Dict[str, str], palette: Dict[str, str]) -> str:
    rx, ry = FACE_SHAPE_RX.get(attributes["face_shape"], (58, 62))
    skin = attributes["skin_tone"]
    hair_c = palette["hair_color"]
    outfit_c = palette["outfit_color"]
    accent_c = palette["accent_color"]

    hair_svg = HAIR_PATHS.get(attributes["hair_type"], "").format(c=hair_c)
    outfit_svg = OUTFIT_SHAPES.get(attributes["outfit"], "").format(c=outfit_c)
    accessory_template = ACCESSORY_SHAPES.get(attributes["accessory"], "")
    accessory_svg = accessory_template.format(accent=accent_c) if "{accent}" in accessory_template else accessory_template

    svg = f'''<svg viewBox="0 0 200 200" xmlns="http://www.w3.org/2000/svg">
  <rect width="200" height="200" fill="#F4F1EA"/>
  {outfit_svg}
  <ellipse cx="100" cy="95" rx="{rx}" ry="{ry}" fill="{skin}"/>
  {hair_svg}
  <circle cx="82" cy="95" r="4" fill="#222"/>
  <circle cx="118" cy="95" r="4" fill="#222"/>
  <path d="M90,115 Q100,122 110,115" fill="none" stroke="#222" stroke-width="2"/>
  {accessory_svg}
</svg>'''
    return svg


if __name__ == "__main__":
    from .taxonomy import ATTRIBUTES
    from .color_harmony import generate_palette
    import random

    rng = random.Random(0)
    sample_attrs = {k: rng.choice(v) for k, v in ATTRIBUTES.items()}
    sample_palette = generate_palette(seed=0)
    print(render_avatar_svg(sample_attrs, sample_palette))
