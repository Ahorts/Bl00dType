"""Three seconds of every boss: their room, their outline, and then them, with their move.
Usage: python tools/paint/films.py, from the project's folder. Writes src/films_*data.blood, and with
--mp4 DIR also a video file of each (needs ffmpeg)."""
import base64, io, math, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
from faces import ALL, AURA
from kit import Art, INK
from levels import LEVELS
from presence import presence, rgb

W, H = 640, 320
FRAMES, FPS = 30, 10
# Where the eyes are, on the 512 by 512 portrait. They light up first.
EYES = dict(nick=((190, 222), (330, 190)), scab=((206, 246), (306, 246)), bruise=((212, 222), (306, 226)), rat=((206, 216), (306, 216)), needle=((206, 218), (306, 218)), systolic=((210, 228), (302, 228)),
    tourniquet=((212, 246), (300, 246)), plasma=((218, 226), (300, 226)), twins=((112, 254), (188, 254), (324, 250), (400, 250)), haemoglobin=((208, 250), (304, 250)), aorta=((202, 230), (310, 230)),
    bypass=((210, 230), (302, 230)), leucocyte=((214, 244), (298, 244)), defibrillator=((202, 184), (310, 184)), nosferatype=((210, 214), (302, 214)), donor=((214, 244), (298, 244)))
R = lambda n, k=0: (math.sin(n * 127.1 + k * 311.7) * 43758.5453) % 1  # The same chance every time.

def bolt(a, x0, y0, x1, y1, seed, w=7, c='#FFE02A'):
    p = [(x0 + (x1 - x0) * q / 9 + (R(seed, q) - .5) * 60 * (0 < q < 9), y0 + (y1 - y0) * q / 9 + (R(seed + 9, q) - .5) * 50 * (0 < q < 9)) for q in range(10)]
    d = 'M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in p)
    a.line(d, c, w * 3, opacity=.35); a.line(d, c, w); a.line(d, '#FFFFFF', w * .45)

def behind(slug, a, u, n):
    """What the move does behind them. u goes from 0 to 1, n counts frames."""
    c = AURA[slug]; cx, cy = W / 2, H / 2
    if slug == 'rat':
        for k in range(7):
            r = ((k / 7 + u * 1.2) % 1) * 420; a.ell(cx, 130, r, r * .8, 'none', stroke=c, stroke_width=10 + r / 22, opacity=.6 * (1 - r / 440), stroke_dasharray=f'{r * 1.1 + 8:.0f} {r * .5 + 5:.0f}', transform=f'rotate({u * 260 + k * 40} {cx} 130)')
    elif slug in ('aorta', 'donor'):
        for k in range(18): g = k * math.pi / 9 + u * .5; a.path(f'M{cx} 120 L{cx + 520 * math.cos(g - .06):.0f} {120 + 520 * math.sin(g - .06):.0f} L{cx + 520 * math.cos(g + .06):.0f} {120 + 520 * math.sin(g + .06):.0f}Z', c, opacity=.32 * min(1, u * 4))
        if slug == 'aorta':
            for k in range(-3, 4):
                if k: h = min(1, u * 3 - abs(k) * .25) * 330; x = cx + k * 96; h > 0 and (a.rect(x - 24, H - h, 48, h, a.lin('#8C0A1C', '#FF4A4A', '#5A0414', a=0), 10, stroke=INK, stroke_width=5), a.ell(x, H - h, 25, 9, '#2A0208', stroke='#FFC22E', stroke_width=4))
    elif slug == 'nosferatype':
        for k in range(26):
            if u * 1.6 > R(k): x, y, s = R(k, 1) * W, 14 + R(k, 2) * (H - 60), 5 + R(k, 3) * 9; shut = (n + k * 3) % 11 == 0; [a.ell(x + d * s * 1.5, y, s, 1 if shut else s * .75, '#FFE22A') or a.ell(x + d * s * 1.5, y, s * .2, s * .6, INK) for d in (-1, 1)]
    elif slug == 'plasma':
        for k in range(5): a.line('M' + ' L'.join(f'{x} {70 + k * 24 + 34 * math.sin(x / 90 + u * 7 + k * .12):.0f}' for x in range(-10, W + 20, 20)), '#FFD65A', 4, opacity=.85 * min(1, u * 4))
        for k in range(9): x = (k * 80 + u * 260) % (W + 40) - 20; y = 116 + 34 * math.sin(x / 90 + u * 7) + (k % 3 - 1) * 26; a.ell(x, y, 11, 8, '#FFF3C0', stroke=INK, stroke_width=3); a.line(f'M{x + 9:.0f} {y:.0f} v-42 q14 6 14 20', '#FFF3C0', 5)
    elif slug == 'systolic':
        for k in range(20):
            x, y, s = cx + (R(k, 1) - .5) * W * 1.3 * min(1, u * 2.2), 150 - (R(k, 2) - .2) * 220 * min(1, u * 2), .5 + R(k, 3); f = 14 * (1 if (n + k) % 4 < 2 else -.7)
            a.path(f'M{x:.0f} {y:.0f} q{-10 * s:.0f} {-f * s:.0f} {-34 * s:.0f} {-f * .7 * s:.0f} q{6 * s:.0f} {10 * s:.0f} {2 * s:.0f} {18 * s:.0f} q{16 * s:.0f} {-8 * s:.0f} {32 * s:.0f} {4 * s:.0f} q{16 * s:.0f} {-12 * s:.0f} {32 * s:.0f} {-4 * s:.0f} q{-4 * s:.0f} {-8 * s:.0f} {2 * s:.0f} {-18 * s:.0f} q{-24 * s:.0f} {-f * .3 * s:.0f} {-34 * s:.0f} {f * .7 * s:.0f}Z', '#0A0206', stroke='#E0102C', stroke_width=2)
    elif slug == 'haemoglobin':
        for k in range(12): x = R(k) * W; y = H - ((u * 1.3 + R(k, 1)) % 1) * 380; a.line(f'M{x:.0f} {y:.0f} q22 -30 0 -60 q-22 -30 0 -60', '#FFD0A0', 12, opacity=.35)

def before(slug, a, u, n):
    """And in front of them."""
    c = AURA[slug]; cx = W / 2
    if slug == 'nick':
        for k, (x0, y0, x1, y1) in enumerate(((40, 20, 600, 290), (600, 10, 60, 300), (0, 190, 640, 120))):
            v = u * 5 - k * .9
            if v > 0: e = min(1, v * 1.6); o = max(0, 1.25 - v * .28); w = 16 * o; X, Y = x0 + (x1 - x0) * e, y0 + (y1 - y0) * e; a.path(f'M{x0} {y0} L{(x0 + X) / 2 - w * .6:.0f} {(y0 + Y) / 2 - w:.0f} L{X:.0f} {Y:.0f} L{(x0 + X) / 2 + w * .6:.0f} {(y0 + Y) / 2 + w:.0f}Z', '#FFFFFF', stroke=c, stroke_width=5, opacity=min(1, o))
        for k in range(16): x = R(k) * W + u * 60; y = (R(k, 1) * H + u * 190) % H; a.rect(x, y, 20, 14, '#F4E8D0', 1, stroke=INK, stroke_width=2, transform=f'rotate({u * 400 * (R(k, 2) - .5) + k * 40:.0f} {x:.0f} {y:.0f})')
    elif slug == 'scab':
        d = min(1, u * 5); y = -330 + d * 340
        a.open(transform=f'translate(0 {y:.0f})'); a.path('M462 0 H500 V236 L481 276 L462 236Z', a.lin('#FFFFFF', '#9AA2B4', '#5A6072', a=0), stroke=INK, stroke_width=6); a.line('M481 6 V232', '#6A7288', 5); a.rect(424, -26, 114, 26, '#A3541C', 6, stroke=INK, stroke_width=6); a.close()
        if d >= 1:
            v = (u - .2) / .8; [a.line(f'M481 {288} l{math.cos(g) * (40 + 330 * v):.0f} {-abs(math.sin(g)) * (20 + 130 * v):.0f}', '#FFB07A', max(1, 9 * (1 - v)), opacity=max(0, 1 - v)) for g in [k * math.pi / 12 for k in range(13)]]
            [a.ell(481 + s * (60 + v * 330) * (.4 + R(k) * .7), 300 - R(k, 1) * 46 * math.sin(min(1, v * 1.5) * 3.14), 20 + 26 * v, 12 + 12 * v, '#8A6A5A', opacity=.55 * (1 - v)) for k in range(9) for s in (-1, 1)]
    elif slug == 'bruise':
        for k, side in enumerate((-1, 1)):
            v = (u * 2 - k * .8)
            if 0 < v < 1.05:
                s = 24 + 150 * min(1, v * 1.7) ** 2; x = cx + side * (210 - 90 * v); y = 210 - 30 * v; b = a.rad('#FF7A6A', '#C8142A', '#4A0410', cx=.35, cy=.25, r=.85); a.ell(x, y, s, s * .86, b, stroke=INK, stroke_width=9); a.ell(x - s * .35, y - s * .4, s * .26, s * .15, '#FFD0C8', opacity=.8); t0 = -side; a.path(f'M{x + t0 * s * .2:.0f} {y + s * .5:.0f} Q{x + t0 * s * .1:.0f} {y - s * .05:.0f} {x + t0 * s * .62:.0f} {y - s * .12:.0f} Q{x + t0 * s * .98:.0f} {y + s * .02:.0f} {x + t0 * s * .8:.0f} {y + s * .34:.0f}', b, stroke=INK, stroke_width=8, stroke_linecap='round')
                if v > .55: pts = ' L'.join(f'{x + math.cos(q * math.pi / 9) * s * (1.6 if q % 2 else 1.1):.0f} {y + math.sin(q * math.pi / 9) * s * (1.4 if q % 2 else .95):.0f}' for q in range(18)); a.path('M' + pts + 'Z', 'none', stroke='#FFE02A', stroke_width=12, stroke_linejoin='round')
    elif slug == 'needle':
        for k in range(26):
            v = (R(k, 1) + u * (1.6 + R(k, 2))) % 1; x = R(k) * (W + 200) - 120 + v * 120; y = v * 470 - 110; s = .5 + R(k, 3) * .8
            a.open(transform=f'translate({x:.0f} {y:.0f}) rotate(-20) scale({s:.2f})'); a.line('M0 34 V96', '#F2F8FF', 5); a.rect(-9, -34, 18, 70, '#C8F0FF', 4, stroke=INK, stroke_width=4); a.rect(-6, -4, 12, 38, '#E0142C', 2); a.line('M0 -34 V-54 M-12 -54 H12', '#C9D0DC', 6); a.close()
    elif slug == 'tourniquet':
        for k in range(6):
            v = min(1, max(0, u * 4 - k * .42)); s = 1 if k % 2 else -1; y0, y1 = 24 + k * 54, 24 + k * 54 + (R(k) - .5) * 90
            if v: x0 = 0 if s > 0 else W; x1 = x0 + s * W * v; sag = 24 * (1 - min(1, u * 2)); d = f'M{x0} {y0:.0f} Q{(x0 + x1) / 2:.0f} {(y0 + y1) / 2 + sag:.0f} {x1:.0f} {y0 + (y1 - y0) * v:.0f}'; o = .95 if k in (0, 1, 4, 5) else .55; a.line(d, INK, 28, opacity=o); a.line(d, '#B8122A', 19, opacity=o); a.line(d, '#FF6A7A', 4, opacity=o); a.rect(x1 - 17, y0 + (y1 - y0) * v - 15, 34, 30, '#D8A83C', 4, stroke=INK, stroke_width=6, opacity=o)
    elif slug == 'haemoglobin':
        for k in range(26): v = (R(k, 1) + u * (.8 + R(k, 2))) % 1; x = R(k) * W + 10 * math.sin(v * 9 + k); r = (6 + R(k, 3) * 20) * (1 - v * .4); a.ell(x, H + 20 - v * 330, r, r, a.rad('#FFF0B0', '#FF8A2A', '#B8280C', cx=.35, cy=.3), stroke=INK, stroke_width=3, opacity=1 - v)
        a.path(f'M0 {H} V{300 - 26 * u:.0f} ' + ' '.join(f'Q{x + 20} {276 - 30 * u + 9 * math.sin(n + x):.0f} {x + 40} {300 - 26 * u:.0f}' for x in range(0, W, 40)) + f' V{H}Z', a.lin('#FFB02A', '#C8281C'), stroke=INK, stroke_width=6)
    elif slug == 'leucocyte':
        for k in range(64):
            g = R(k) * 6.283; far = 460 - (460 - (150 + R(k, 1) * 190)) * min(1, u * 1.7 + R(k, 2) * .3); x, y, s = cx + far * math.cos(g), 160 + far * .72 * math.sin(g), 13 + R(k, 3) * 20
            a.ell(x, y, s, s, a.rad('#FFFFFF', '#CDB8F0', '#5A3C9C', cx=.35, cy=.3, r=.8), stroke=INK, stroke_width=4); a.ell(x - s * .15, y, s * .34, s * .3, '#5A2CB0'); a.ell(x + s * .25, y - s * .2, s * .26, s * .22, '#5A2CB0')
    elif slug == 'defibrillator':
        # New lightning three times a second, no faster.
        q = n // 4
        for k in range(5): bolt(a, R(q, k) * W, -10, R(q, k + 20) * W, H + 10, q * 7 + k, 5 + 4 * R(q, k + 40))
    elif slug == 'donor':
        y = H + 20 - 120 * min(1, u * 1.3)
        a.path(f'M0 {H} V{y:.0f} ' + ' '.join(f'Q{x + 40} {y - 26 + 14 * math.sin(u * 9 + x):.0f} {x + 80} {y:.0f}' for x in range(0, W, 80)) + f' V{H}Z', a.lin('#FF2A3C', '#5A0410'), stroke=INK, stroke_width=6)
        for k in range(15): x = k * 45 + 8; h = min(1, u * 1.6) * (30 + R(k) * 120); a.path(f'M{x} -5 V{h:.0f} q7 16 14 0 V-5Z', '#C8102A', stroke=INK, stroke_width=3)
    elif slug == 'plasma':
        q = n // 4
        for k in range(3): bolt(a, 440, 90, R(q, k) * W, R(q, k + 5) * H, q * 5 + k, 4, '#7CE0FF')

def figure(slug, t):
    im = presence(ALL[slug](t).png(1), AURA[slug], t, seed=sum(map(ord, slug)) % 40, power=1.2)
    # The portrait's edge would be a straight cut across the shoulders.
    a = np.asarray(im).astype(float); x = np.arange(512); a[..., 3] *= np.clip(np.minimum(x, 511 - x) / 60, 0, 1) ** .8
    return Image.fromarray(a.astype('uint8'))

def put(shot, im, size, x, y, opacity=1.0):
    im = im.resize((int(size), int(size)), Image.LANCZOS)
    if opacity < 1: im.putalpha(im.getchannel('A').point(lambda v: int(v * opacity)))
    shot.paste(im, (int(x - size / 2), int(y - size / 2)), im)

def frame(job):
    slug, n = job
    T = n / (FRAMES - 1); t = n / FPS % 1; c = rgb(AURA[slug])
    zoom = 1 + .2 * T; back = LEVELS[slug](t).png(zoom).convert('RGB')
    x0, y0 = (back.width - W) // 2, int((back.height - H) * .6); back = back.crop((x0, y0, x0 + W, y0 + H))
    REVEAL = .47
    if T < REVEAL:
        u = T / REVEAL
        shot = ImageEnhance.Brightness(back).enhance(1.05 - .75 * max(0, u - .35) / .65).convert('RGBA')
        if u > .38:
            v = (u - .38) / .62; size = 330 + 26 * v; im = figure(slug, t); a = np.asarray(im).astype(float)
            solid = np.asarray(ALL[slug](t).png(1))[..., 3:] / 255.
            # Only an outline, with the fire coming up behind it.
            a[..., :3] = a[..., :3] * (1 - solid * .95); a[..., 3:] = np.maximum(a[..., 3:] * v, solid * 255 * min(1, v * 3))
            put(shot, Image.fromarray(a.astype('uint8')), size, W / 2, H - size * .47 + 10)
            if v > .25:
                e = Art(W, H); lit = min(1, (v - .25) * 4)
                for ex, ey in EYES[slug]: x, y = W / 2 + (ex - 256) * size / 512, H - size * .47 + 10 + (ey - 256) * size / 512; e.glow(x, y, 34 * lit, AURA[slug], 1); e.ell(x, y, 11 * lit, 3.4 * lit, '#FFFFFF')
                shot.alpha_composite(e.png(1))
    else:
        u = (T - REVEAL) / (1 - REVEAL); punch = max(0, 1 - u * 5); size = 352 * (1 + .3 * punch ** 2 + .03 * u); shake = 9 * max(0, 1 - u * 2.4)
        dx, dy = shake * math.sin(n * 2.7), shake * math.cos(n * 3.9)
        shot = Image.blend(ImageEnhance.Brightness(back.filter(ImageFilter.GaussianBlur(2))).enhance(.5), Image.new('RGB', (W, H), tuple(int(v * .5) for v in c)), .3).convert('RGBA')
        b = Art(W, H); behind(slug, b, u, n); shot.alpha_composite(b.png(1)); im = figure(slug, t); y = H - size * .47 + 10 + dy
        if slug == 'twins':
            for k in (3, 2, 1):
                for s in (-1, 1): put(shot, im, size * (1 - k * .1), W / 2 + s * k * 84 * min(1, u * 2.4), y + k * 12, .55 - k * .1)
        if slug == 'bypass':
            for k in range(5, 0, -1): put(shot, im, size, W / 2 - k * 52 * min(1, u * 3) + 60, y, .5 - k * .07)
        put(shot, im, size, W / 2 + dx + (60 * min(1, u * 3) if slug == 'bypass' else 0), y)
        f = Art(W, H); before(slug, f, u, n); shot.alpha_composite(f.png(1))
        if slug == 'bypass':
            a = np.asarray(shot).copy()
            for k in range(7): yy = int(R(n // 3, k) * (H - 24)); a[yy:yy + 8 + int(R(k, n // 3) * 14)] = np.roll(a[yy:yy + 8 + int(R(k, n // 3) * 14)], int((R(n // 3, k + 9) - .5) * 90 * (1 - u * .7)), 1)
            shot = Image.fromarray(a)
        # One flash, as they appear.
        if u < .16: shot = Image.blend(shot.convert('RGB'), Image.new('RGB', (W, H), tuple(int(v * .6 + 102) for v in c)), .62 * (1 - u / .16)).convert('RGBA')
    shot = np.asarray(shot.convert('RGB')).astype(float)
    yy, xx = np.mgrid[0:H, 0:W]; shot *= (1 - .55 * np.clip(np.hypot((xx - W / 2) / (W * .62), (yy - H / 2) / (H * .72)) - .45, 0, 1))[..., None]
    return Image.fromarray(np.clip(shot * min(1, n / 3 + .15), 0, 255).astype('uint8'))

# The text version: letters from dark to light, and a colour for each.
COLS, ROWS = 112, 28
RAMP = " .:-=+*#%@"

def letters(film):
    """Every frame as a string of letters and one of colours, and the sixteen colours."""
    small = [np.asarray(im.resize((COLS, ROWS), Image.BOX)).astype(float) for im in film]
    strip = np.concatenate(small)
    top = strip.max(2, keepdims=True)
    # The letter says how light it is, so the colour only has to say which colour.
    pure = Image.fromarray(np.clip(strip * 235 / np.maximum(top, 24), 0, 255).astype("uint8")).quantize(16, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    colours = (pure.getpalette() + [0] * 48)[:48]
    which = np.asarray(pure).reshape(len(film), -1)
    light = np.clip((top[..., 0] / 255) ** .8 * len(RAMP), 0, len(RAMP) - 1).astype(int).reshape(len(film), -1)
    return [("".join(RAMP[v] for v in light[n]), "".join("%x" % v for v in which[n])) for n in range(len(film))], [colours[k] << 16 | colours[k + 1] << 8 | colours[k + 2] for k in range(0, 48, 3)]

def png(im):
    out = io.BytesIO(); im.quantize(32, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(out, "PNG", optimize=True)
    return base64.b64encode(out.getvalue()).decode()

if __name__ == "__main__":
    slugs = [s for s in ALL if s in EYES]
    with ProcessPoolExecutor(os.cpu_count() // 2 or 1) as pool:
        every = list(pool.map(frame, [(s, n) for s in slugs for n in range(FRAMES)], chunksize=5))
        pngs = list(pool.map(png, every, chunksize=5))
    films = {s: every[i * FRAMES:(i + 1) * FRAMES] for i, s in enumerate(slugs)}
    with open("src/films_data.blood", "w") as out:
        out.write("/// Written by tools/paint/films.py. Do not edit.\nnamespace bl00dtype.films\n\n")
        out.write(f"pub const FRAMES: u64 = {FRAMES}\npub const FRAME_MS: u64 = {1000 // FPS}\npub const COLS: u64 = {COLS}\npub const ROWS: u64 = {ROWS}\n")
        out.write("const NAMES: [str; %d] = [%s]\n\n" % (len(slugs), ", ".join(f'"{s}"' for s in slugs)))
        out.write("/// The frames of a film, each a PNG in base64. In two files, because Blood reads none over 16 MB.\npriv fn pictures_of(n: u64) -> Vec<str> { if n < 8 { pictures_one(n) } else { pictures_two(n - 8) } }\n\n")
        out.write("/// The same film in letters: every frame's letters and a digit for the colour of each, and the colours.\npriv fn letters_of(n: u64) -> Reel {\n    match n {\n")
        for i, s in enumerate(slugs):
            frames, colours = letters(films[s])
            out.write(f"        {i if i + 1 < len(slugs) else '_'} => Reel {{ frames: [" + ", ".join(f'("{a}", "{b}")' for a, b in frames) + "].to_vec(), colours: [" + ", ".join("0x%06x" % c for c in colours) + "] }\n")
        out.write("    }\n}\n")
    for part, name in enumerate(("one", "two")):
        with open(f"src/films_{name}_data.blood", "w") as out:
            out.write(f"/// Written by tools/paint/films.py. Do not edit.\nnamespace bl00dtype.films\n\npriv fn pictures_{name}(n: u64) -> Vec<str> {{\n    match n {{\n")
            for k in range(8): out.write(f"        {k if k < 7 else '_'} => [" + ", ".join(f'"{d}"' for d in pngs[(part * 8 + k) * FRAMES:(part * 8 + k + 1) * FRAMES]) + "].to_vec()\n")
            out.write("    }\n}\n")
    print(len(slugs), "films,", sum(os.path.getsize(f"src/films_{n}data.blood") for n in ("", "one_", "two_")) // 1024, "KB")
    if "--mp4" in sys.argv:
        where = sys.argv[sys.argv.index("--mp4") + 1]; os.makedirs(where, exist_ok=True)
        for s, film in films.items():
            raw = b"".join(im.tobytes() for im in film)
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-vf", "scale=1280:640:flags=lanczos,tpad=stop_mode=clone:stop_duration=1", "-pix_fmt", "yuv420p", "-r", "30", f"{where}/{s}.mp4"], input=raw, check=True)
