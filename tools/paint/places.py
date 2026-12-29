"""Shrinks every room to 96 by 48 blocks in 16 colours, to show dimly behind a fight, and writes
src/places_data.blood. Usage: python tools/paint/places.py [SHEET.png], from the project's folder."""
import os, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from levels import LEVELS

SIZE = (96, 48)
TIMES = (0, 1 / 3, 2 / 3)

def shrink(job):
    slug, paint = job
    strip = Image.new("RGB", (SIZE[0], SIZE[1] * len(TIMES)))
    for i, t in enumerate(TIMES): strip.paste(paint(t).png(1).convert("RGB").resize(SIZE, Image.LANCZOS), (0, i * SIZE[1]))
    q = strip.quantize(16, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    p = (q.getpalette() + [0] * 48)[:48]
    marks = "".join("%x" % v for v in q.tobytes())
    n = SIZE[0] * SIZE[1]
    return slug, [p[i] << 16 | p[i + 1] << 8 | p[i + 2] for i in range(0, 48, 3)], [marks[i * n:(i + 1) * n] for i in range(len(TIMES))], q.convert("RGB")

with ThreadPoolExecutor(os.cpu_count() // 2 or 1) as pool: done = list(pool.map(shrink, LEVELS.items()))
with open("src/places_data.blood", "w") as out:
    out.write("/// Written by tools/paint/places.py. Do not edit.\nnamespace bl00dtype.draw\n\n")
    out.write(f"const PLACE_COLS: u64 = {SIZE[0]}\nconst PLACE_ROWS: u64 = {SIZE[1]}\n")
    out.write("const PLACES: [str; %d] = [%s]\n\n" % (len(done), ", ".join(f'"{d[0]}"' for d in done)))
    out.write("/// Sixteen colours, and pictures that take turns: a hexadecimal digit for every block.\n")
    out.write("priv fn place_data(n: u64) -> ([u32; 16], [str; %d]) {\n    match n {\n" % len(TIMES))
    for i, (_, colours, frames, _) in enumerate(done):
        out.write(f"        {i if i + 1 < len(done) else '_'} => ([" + ", ".join("0x%06x" % c for c in colours) + "], [" + ", ".join(f'"{f}"' for f in frames) + "])\n")
    out.write("    }\n}\n")
if len(sys.argv) > 1:
    sheet = Image.new("RGB", (4 * 390, 4 * 196))
    for i, d in enumerate(done): sheet.paste(d[3].crop((0, 0, *SIZE)).resize((384, 192), Image.NEAREST), (i % 4 * 390, i // 4 * 196))
    sheet.save(sys.argv[1])
