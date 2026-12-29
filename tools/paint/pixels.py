"""Turns every face into the 32 by 32 portrait in its character's file, for terminals without pictures.
Usage: python tools/paint/pixels.py [SHEET.png], from the project's folder."""
import glob, re, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
import bloods  # Adds the people behind the blood types.
from faces import ALL

SIZE = 32
found = re.findall(r"'(\w)' => 0x([0-9A-F]{6})", open("src/cast.blood").read())
LETTERS = [k for k, _ in found]
INKS = np.array([[int(c[i:i + 2], 16) for i in (0, 2, 4)] for _, c in found], float)
WEIGHTS = np.array([.35, .5, .15]) ** .5

def pixels(paint):
    a = np.asarray(paint(0).png(1)).astype(float)
    step = a.shape[0] // SIZE
    rows = []
    for y in range(SIZE):
        row = ""
        for x in range(SIZE):
            cell = a[y * step:(y + 1) * step, x * step:(x + 1) * step].reshape(-1, 4)
            if (cell[:, 3] > 150).mean() < .5: row += "."; continue
            cell = cell[cell[:, 3] > 150][:, :3]
            which = (((cell[:, None] - INKS[None]) * WEIGHTS) ** 2).sum(-1).argmin(-1)
            count = np.bincount(which, minlength=len(LETTERS)).astype(float)
            # A little light goes a long way at this size, and outlines are thinner than they look.
            light = INKS.max(1); count *= np.where(light > 235, 1.7, np.where(light < 45, .75, 1))
            row += LETTERS[int(count.argmax())]
        rows.append(row)
    return rows

if __name__ == "__main__":
    with ThreadPoolExecutor(8) as pool: done = dict(zip(ALL, pool.map(pixels, ALL.values())))
    files = [(f.split("/")[-1].split(".")[0], f) for f in glob.glob("bosses/*.boss") + glob.glob("rivals/*") + glob.glob("types/*")]
    for slug, file in files:
        text = open(file).read()
        open(file, "w").write(text[:text.index("@portrait")] + "@portrait\n" + "\n".join(done[slug]) + "\n")
    if len(sys.argv) > 1:
        sheet = Image.new("RGB", (7 * 270, 4 * 270), (18, 10, 12))
        for i, rows in enumerate(done.values()):
            im = Image.new("RGB", (SIZE, SIZE), (18, 10, 12))
            for y, r in enumerate(rows):
                for x, c in enumerate(r):
                    if c != ".": im.putpixel((x, y), tuple(int(v) for v in INKS[LETTERS.index(c)]))
            sheet.paste(im.resize((256, 256), Image.NEAREST), (i % 7 * 270, i // 7 * 270))
        sheet.save(sys.argv[1])
