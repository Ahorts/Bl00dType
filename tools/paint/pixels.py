"""Turns every face into the 32 by 32 portrait in its character's file, for terminals without pictures.
Usage: python tools/paint/pixels.py [SHEET.png] [--from FOLDER], from the project's folder. FOLDER is as for build.py."""
import glob, re, sys
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context
import numpy as np
from PIL import Image, ImageFilter
from people import ALL

SIZE = 32
WIDE = ('donor', 'twins', 'nick', 'defibrillator', 'embolus')  # Those with a lot to them.
FROM = sys.argv[sys.argv.index("--from") + 1] if "--from" in sys.argv else None
found = re.findall(r"'(\w)' => 0x([0-9A-F]{6})", open("src/cast.blood").read())
LETTERS = [k for k, _ in found]
INKS = np.array([[int(c[i:i + 2], 16) for i in (0, 2, 4)] for _, c in found], float)
WEIGHTS = np.array([.35, .5, .15]) ** .5

def pixels(slug):
    a = np.asarray(Image.open(f"{FROM}/{slug}-0.png") if FROM else ALL[slug](0).png(1)).astype(float)
    # Closer in than the big portrait, on the head: a face this small needs all the room there is.
    top = np.argmax((a[..., 3] > 150).sum(1) > 6); across = np.flatnonzero((a[top:top + 260, :, 3] > 150).sum(0) > 40)
    side = 512 if slug in WIDE else 352; left = int(np.clip((across[0] + across[-1] - side) / 2, 0, 512 - side)); top = int(np.clip(top - 6, 0, 512 - side))
    a = a[top:top + side, left:left + side]; near = np.asarray(Image.fromarray(a.astype("uint8")).convert("RGB").filter(ImageFilter.BoxBlur(22))).astype(float)
    step = side // SIZE
    rows = []
    for y in range(SIZE):
        row = ""
        for x in range(SIZE):
            cell = a[y * step:(y + 1) * step, x * step:(x + 1) * step].reshape(-1, 4)
            if (cell[:, 3] > 150).mean() < .5: row += "."; continue
            solid = cell[:, 3] > 150; around = near[y * step:(y + 1) * step, x * step:(x + 1) * step].reshape(-1, 3)[solid]; cell = cell[solid][:, :3]
            which = (((cell[:, None] - INKS[None]) * WEIGHTS) ** 2).sum(-1).argmin(-1)
            # What stands out from what is around it, such as an eye or a mouth, counts for more.
            count = np.bincount(which, 1 + (np.abs(cell - around).sum(1) / 160) ** 2 * (slug != 'donor'), minlength=len(LETTERS))
            # A little light goes a long way at this size, and outlines are thinner than they look.
            light = INKS.max(1); count *= np.where(light > 235, 1.7, np.where(light < 45, .75, 1))
            row += LETTERS[int(count.argmax())]
        rows.append(row)
    return rows

if __name__ == "__main__":
    with ProcessPoolExecutor(6, get_context("fork")) as pool: done = dict(zip(ALL, pool.map(pixels, ALL)))
    files = [(f.split("/")[-1].split(".")[0], f) for f in glob.glob("bosses/*.boss") + glob.glob("rivals/*") + glob.glob("types/*")]
    for slug, file in files:
        text = open(file).read()
        open(file, "w").write(text[:text.index("@portrait")] + "@portrait\n" + "\n".join(done[slug]) + "\n")
    if len(sys.argv) > 1 and sys.argv[1] != "--from":
        sheet = Image.new("RGB", (7 * 270, 4 * 270), (18, 10, 12))
        for i, rows in enumerate(done.values()):
            im = Image.new("RGB", (SIZE, SIZE), (18, 10, 12))
            for y, r in enumerate(rows):
                for x, c in enumerate(r):
                    if c != ".": im.putpixel((x, y), tuple(int(v) for v in INKS[LETTERS.index(c)]))
            sheet.paste(im.resize((256, 256), Image.NEAREST), (i % 7 * 270, i // 7 * 270))
        sheet.save(sys.argv[1])
