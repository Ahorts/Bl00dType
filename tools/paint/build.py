"""Paints every picture and writes src/pictures_data.blood. Needs Pillow and rsvg-convert.
Usage: python tools/paint/build.py [SHEET.png], from the project's folder."""
import base64, io, os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageChops
from faces import ALL
from levels import LEVELS

TIMES = (0, .25, .5, .75)  # The last has the eyes shut.

def png(im, colours):
    out = io.BytesIO()
    # Scenes have no holes, which allows a method that keeps soft shadows soft.
    if im.getextrema()[3][0] == 255: im = im.convert("RGB").quantize(colours, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    else: im = im.quantize(colours, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
    im.save(out, "PNG", optimize=True)
    return base64.b64encode(out.getvalue()).decode()

def grey(im):
    r, g, b, a = im.split()
    light = Image.merge("RGB", (r, g, b)).convert("L").point(lambda v: v * 3 // 4)
    return Image.merge("RGBA", (light, light, light, a))

def frames(paint, scale, colours):
    first, *others = [paint(t).png(scale).convert("RGBA") for t in TIMES]
    out = [(0, 0, png(first, colours))]
    for im in others:
        box = ImageChops.difference(first.convert("RGBa"), im.convert("RGBa")).getbbox(alpha_only=False)
        if box: out.append((box[0], box[1], png(im.crop(box), colours)))
    return first, out

jobs = [(f"face-{k}", f, .75, 96) for k, f in ALL.items()] + [(f"level-{k}", f, 1.5, 256) for k, f in LEVELS.items()]
with ThreadPoolExecutor(os.cpu_count() // 2 or 1) as pool:
    done = list(pool.map(lambda j: (j[0], *frames(*j[1:])), jobs))
pictures = [(name, f) for name, _, f in done] + [(f"grey-{n[5:]}", [(0, 0, png(grey(im), 48))]) for n, im, _ in done if n.startswith("face-")]
with open("src/pictures_data.blood", "w") as out:
    out.write("/// Written by tools/paint/build.py. Do not edit.\nnamespace bl00dtype.pictures\n\n")
    out.write("/// The frames of a picture: how far in each goes, and a PNG in base64. The first is whole.\n")
    out.write("priv fn frames_of(name: str) -> Vec<(u64, u64, str)> {\n    match name {\n")
    for name, f in pictures:
        out.write(f'        "{name}" => [' + ", ".join(f'({x}u64, {y}u64, "{d}")' for x, y, d in f) + "].to_vec()\n")
    out.write("        _ => []\n    }\n}\n\npriv const NAMES: [str; %d] = [%s]\n" % (len(pictures), ", ".join(f'"{n}"' for n, _ in pictures)))
print(len(pictures), "pictures,", sum(len(d) for _, f in pictures for *_, d in f) // 1024, "KB")
if len(sys.argv) > 1:
    sheet = Image.new("RGB", (5 * 390, 4 * 390), (42, 12, 18))
    for i, (n, im, _) in enumerate(d for d in done if d[0].startswith("face-")): sheet.paste(im, (i % 5 * 390, i // 5 * 390), im)
    sheet.save(sys.argv[1])
