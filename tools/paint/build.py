"""Paints every picture and writes src/pictures_data.blood. Needs Pillow, rsvg-convert and $MAKEHUMAN
(see human.py). Usage: python tools/paint/build.py [SHEET.png] [--from FOLDER], from the project's folder. FOLDER has
portraits that are already painted, as SLUG-N.png."""
import base64, io, os, sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from multiprocessing import get_context
import numpy as np
from PIL import Image, ImageChops
from people import ALL, AURA, TYPES, portrait
from levels import LEVELS
from presence import presence

ROOM_TIMES = (0, .25, .5, .75)
FACE_TIMES = tuple(i / 6 for i in range(6))
FROM = sys.argv[sys.argv.index("--from") + 1] if "--from" in sys.argv else None
PAINTED = {}

def painted(job): return Image.open(f"{FROM}/{job[0]}-{job[1]}.png").convert("RGBA") if FROM else portrait(job[0], job[1] / 6)

def cutout(im, colours):
    """A PNG with a palette whose colours may be see-through: most for the figure, and one for each step of the fire."""
    a = np.asarray(im); rgb, alpha = a[..., :3], a[..., 3].astype(int)
    solid = alpha > 246; steps = 24
    index = np.full(alpha.shape, colours, "uint8"); palette, clear = [], []
    figure = Image.fromarray(rgb[solid][None]) if solid.any() else Image.new("RGB", (1, 1))
    q = figure.quantize(colours, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    if solid.any(): index[solid] = np.asarray(q)[0]
    palette = ((q.getpalette() or []) + [0] * colours * 3)[:colours * 3] + [0, 0, 0]; clear = [255] * colours + [0]
    for k in range(steps):
        part = ~solid & (alpha > 4 + k * 242 // steps) & (alpha <= 4 + (k + 1) * 242 // steps)
        index[part] = colours + 1 + k
        palette += [int(v) for v in rgb[part].mean(0)] if part.any() else [0, 0, 0]; clear.append(int(alpha[part].mean()) if part.any() else 0)
    out = Image.fromarray(index, "P"); out.putpalette(palette); data = io.BytesIO()
    out.save(data, "PNG", optimize=True, transparency=bytes(clear)); return data.getvalue()

def png(im, colours):
    out = io.BytesIO()
    # Scenes have no holes, which allows a method that keeps soft shadows soft.
    if im.getextrema()[3][0] == 255: im = im.convert("RGB").quantize(colours, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    else: return base64.b64encode(cutout(im, colours)).decode()
    im.save(out, "PNG", optimize=True)
    return base64.b64encode(out.getvalue()).decode()

def grey(im):
    r, g, b, a = im.split()
    light = Image.merge("RGB", (r, g, b)).convert("L").point(lambda v: v * 3 // 4)
    return Image.merge("RGBA", (light, light, light, a))

def face(slug, scale):
    return lambda t: presence(PAINTED[slug, round(t * 6)], AURA[slug], t, seed=sum(map(ord, slug)) % 40).resize((int(512 * scale),) * 2, Image.LANCZOS)

def room(slug, scale): return lambda t: LEVELS[slug](t).png(scale).convert("RGBA")

def frames(paint, times, colours):
    first, *others = [paint(t) for t in times]
    out = [(0, 0, png(first, colours))]
    for im in others:
        box = ImageChops.difference(first.convert("RGBa"), im.convert("RGBa")).getbbox(alpha_only=False)
        if box: out.append((box[0], box[1], png(im.crop(box), colours)))
    return first, out

people = [(k, i) for k in ALL for i in range(6)]
with ProcessPoolExecutor(os.cpu_count() // 2 or 1, get_context("fork")) as pool: PAINTED.update(zip(people, pool.map(painted, people)))
jobs = [(f"face-{k}", face(k, .75), FACE_TIMES, 80) for k in ALL] + [(f"level-{k}", room(k, 1.5), ROOM_TIMES, 256) for k in LEVELS]
with ThreadPoolExecutor(os.cpu_count() // 2 or 1) as pool:
    done = list(pool.map(lambda j: (j[0], *frames(*j[1:])), jobs))
pictures = [(name, f) for name, _, f in done] + [(f"grey-{n[5:]}", [(0, 0, png(grey(im), 48))]) for n, im, _ in done if n.startswith("face-") and n[5:] not in TYPES]
with open("src/pictures_data.blood", "w") as out:
    out.write("/// Written by tools/paint/build.py. Do not edit.\nnamespace bl00dtype.pictures\n\n")
    out.write("/// The text-only download has none: see tools/text_only.py.\npub const HAS_PICTURES: bool = true\n\n")
    out.write("/// The frames of a picture: how far in each goes, and a PNG in base64. The first is whole.\n")
    out.write("priv fn frames_of(name: str) -> Vec<(u64, u64, str)> {\n    match name {\n")
    for name, f in pictures:
        out.write(f'        "{name}" => [' + ", ".join(f'({x}u64, {y}u64, "{d}")' for x, y, d in f) + "].to_vec()\n")
    out.write("        _ => []\n    }\n}\n\npriv const NAMES: [str; %d] = [%s]\n" % (len(pictures), ", ".join(f'"{n}"' for n, _ in pictures)))
print(len(pictures), "pictures,", sum(len(d) for _, f in pictures for *_, d in f) // 1024, "KB")
if len(sys.argv) > 1 and sys.argv[1] != "--from":
    sheet = Image.new("RGB", (6 * 390, 5 * 390), (42, 12, 18))
    for i, (n, im, _) in enumerate(d for d in done if d[0].startswith("face-")): sheet.paste(im, (i % 6 * 390, i // 6 * 390), im)
    sheet.save(sys.argv[1])
