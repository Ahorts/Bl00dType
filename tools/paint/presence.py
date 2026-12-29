"""What makes them loom: a burning aura, light round the edges, and shadow below. It all moves in a loop."""
import math
import numpy as np
from PIL import Image, ImageFilter

def rgb(c): return np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float)

def flames(mask, t, reach=120, seed=0):
    """How much fire there is at every pixel, 0 to 1, rising from the shape."""
    h, w = mask.shape
    xs, ys = np.arange(w), np.arange(h)
    fire = np.zeros_like(mask)
    turn = 2 * math.pi * t
    for k in range(0, reach, 5):
        up = k / reach
        # Tongues lean one way and then the other, more the higher they get.
        lean = (np.sin(ys / 31 + turn + seed) * 13 + np.sin(ys / 13 - turn * 2 + seed * 2) * 5) * up
        tall = .55 + .45 * np.sin(xs / 17 + seed + np.sin(turn + xs / 41) * 1.4) * np.sin(xs / 43 - turn + seed)
        rows = np.clip(ys + k, 0, h - 1)
        cols = np.clip(xs[None, :] + lean[:, None].astype(int), 0, w - 1)
        fire = np.maximum(fire, mask[rows[:, None], cols] * np.clip(1 - up / np.maximum(tall, .12), 0, 1))
    return fire

def presence(im, colour, t, seed=0, power=1.0, side=1):
    im = im.convert("RGBA"); a = np.asarray(im).astype(float)
    s = im.width / 512
    solid = (a[..., 3] > 200).astype(float)
    small = Image.fromarray((solid * 255).astype("uint8")).resize((256, 256), Image.BOX)
    fire = flames(np.asarray(small) / 255., t, int(74 * power), seed)
    fire = np.asarray(Image.fromarray((fire * 255).astype("uint8")).resize(im.size, Image.BICUBIC).filter(ImageFilter.GaussianBlur(3 * s))) / 255.
    halo = np.asarray(Image.fromarray((solid * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(30 * s))) / 255.
    c, hot = rgb(colour), rgb(colour) * .72 + np.array([255, 236, 200]) * .28
    # Two hard steps in the fire, as in a drawing, over a soft glow.
    body = np.clip((fire - .16) * 9, 0, 1); core = np.clip((fire - .52) * 9, 0, 1)
    back = np.zeros_like(a)
    back[..., :3] = c * (.5 + .3 * body[..., None]) * (1 - core[..., None]) + hot * core[..., None]
    back[..., 3] = 255 * np.clip(np.maximum(halo * .6, np.maximum(body * .62, core * .9)), 0, 1)
    # Light from behind catches one edge brightly and the other a little.
    def edge(dx, dy, blur):
        moved = np.roll(np.roll(solid, int(dx * s), 1), int(dy * s), 0)
        return np.asarray(Image.fromarray((np.clip(solid - moved, 0, 1) * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(blur * s))) / 255. * solid
    rim = np.clip(edge(-13 * side, 9, 2) + .55 * edge(8 * side, 7, 2), 0, 1)[..., None]
    y = np.linspace(0, 1, im.height)[:, None, None]
    front = a.copy()
    front[..., :3] *= 1 - .62 * np.clip((y - .55) / .45, 0, 1) ** 1.3
    front[..., :3] = front[..., :3] * (1 - rim * .75) + hot * rim * .75
    fa, ba = front[..., 3:] / 255, back[..., 3:] / 255
    out = fa + ba * (1 - fa)
    res = np.concatenate([np.where(out > 0, (front[..., :3] * fa + back[..., :3] * ba * (1 - fa)) / np.maximum(out, 1e-6), 0), out * 255], 2)
    # Sparks, each on its own path, back where it began when the loop ends.
    rng = np.random.default_rng(seed + 5)
    yy, xx = np.mgrid[0:im.height, 0:im.width]
    for _ in range(int(22 * power)):
        x, y0, r, v = rng.uniform(30, 482), rng.uniform(0, 512), rng.uniform(1.6, 4.4), rng.integers(1, 3)
        py = (y0 - 512 * v * t) % 512; px = x + 10 * math.sin(t * 6.283 + y0)
        d = np.hypot(xx - px * s, yy - py * s) / (r * s)
        spark = np.clip(1.6 - d, 0, 1) * (1 - fa[..., 0] * .75)
        res[..., :3] = res[..., :3] * (1 - spark[..., None]) + hot * spark[..., None]; res[..., 3] = np.maximum(res[..., 3], spark * 255)
    return Image.fromarray(np.clip(res, 0, 255).astype("uint8"))
