# Real art goes here

The current system renders avatars from procedural shapes defined directly
in `src/avatar_generator/compositor.py` (Python) and `web/app.js`
(JavaScript) — there are no image files yet, everything is generated as
SVG paths/shapes in code.

When you draw the real part library, the cleanest approach is:

1. Draw each part (hairstyles, face shapes, outfits, accessories) as its
   own SVG file in subfolders here, e.g. `assets/parts/hair/straight.svg`.
2. Keep every part on the same canvas size/anchor points (e.g. all on a
   200x200 viewBox, head centered at the same coordinates) so they layer
   correctly regardless of which combination is picked.
3. Update `compositor.py` / `app.js` to load/inline the SVG file content
   for the chosen attribute value instead of generating a shape in code.
   The function signature (`render_avatar_svg(attributes, palette) -> str`)
   does not need to change — only what happens inside it.
4. For colorable parts (hair, outfit), don't hardcode the fill color in
   the SVG file — leave it as a placeholder (e.g. `fill="currentColor"` or
   a token you replace at render time) so the palette can still be applied
   programmatically.
