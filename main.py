"""Write the product-photo prompt formula to /output/entry.txt."""
import os

TEXT = 'FORMULA: [PRODUCT: material, color, finish, detail] on [SURFACE] against [BACKGROUND], [PROPS: 0-2/none]; [LIGHTING: source+direction], soft highlights, contact shadow, true color; [ANGLE], [LENS] at f/[APERTURE], focus [HERO DETAIL], 70% frame fill, [ASPECT]; [MOOD] photorealistic studio ecommerce photo; preserve shape/label/colors; no text, logos, hands, clutter.\n\nEXAMPLE: Frosted amber glass serum dropper bottle, matte black cap, on wet travertine, beige seamless backdrop, one eucalyptus sprig; softbox upper left, soft highlights, contact shadow, true color; 45-degree eye-level, 85mm at f/8, focus dropper+label, 70% frame fill, 4:5; calm luxury photorealistic studio ecommerce photo; preserve shape/label/colors; no text, logos, hands, clutter.'

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
