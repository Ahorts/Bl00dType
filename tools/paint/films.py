"""Three seconds of every boss, from head to foot, each a scene of its own. The staging borrows from anime and old
films; see the README. Usage: python tools/paint/films.py, from the project's folder. Writes src/films_*data.blood,
and with --mp4 DIR also a video file of each (needs ffmpeg). The people need $MAKEHUMAN: see human.py. With --from FOLDER
it takes frames that are already painted, SLUG-NN.png."""
import base64, io, math, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter
from bodies import LOOK, POSES, mix, pair, person, tiny
from people import AURA
from kit import Art, INK
from levels import LEVELS
from presence import presence, rgb

W, H, CX = 640, 320, 320
FRAMES, FPS = 30, 10
sin, cos, pi = math.sin, math.cos, math.pi
R = lambda n, k=0: (math.sin(n * 127.1 + k * 311.7) * 43758.5453) % 1  # The same chance every time.

def ease(v): v = min(1, max(0, v)); return v * v * (3 - 2 * v)
def part(v, a, b): return min(1, max(0, (v - a) / (b - a)))
def over(shot, a): shot.alpha_composite(a.png(1)); return shot
def poly(pts): return 'M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in pts)

def put(shot, im, high, x, foot, turn=0, o=1.0, wide=1.0):
    """A figure this high, standing with its feet here."""
    if high < 8: return
    k = high / 960; im = im.resize((max(1, int(im.width * k * wide)), int(im.height * k)), Image.LANCZOS)
    if turn: im = im.rotate(turn, Image.BICUBIC, expand=True)
    if o < 1: im.putalpha(im.getchannel('A').point(lambda v: int(v * o)))
    shot.paste(im, (int(x - im.width / 2), int(foot - high - (im.height - 1000 * k) / 2)), im)

def dark(im, colour=(8, 4, 10), o=1.0):
    out = Image.new('RGBA', im.size, colour + (0,)); out.putalpha(im.getchannel('A').point(lambda v: int((v > 90) * 255 * o))); return out

def burn(im, slug, t, power=1.2):
    """Fire round the whole figure."""
    side = max(im.size); sq = Image.new('RGBA', (side, side)); at = ((side - im.width) // 2, side - im.height); sq.paste(im, at); k = side / 512
    fire = presence(sq.resize((512, 512), Image.LANCZOS), AURA[slug], t, seed=sum(map(ord, slug)) % 40, power=power).resize((side, side), Image.LANCZOS); out = fire.crop((at[0], at[1], at[0] + im.width, at[1] + im.height)); out.alpha_composite(im); return out

def bolt(a, x0, y0, x1, y1, seed, w=7, c='#FFE02A'):
    p = [(x0 + (x1 - x0) * q / 9 + (R(seed, q) - .5) * 60 * (0 < q < 9), y0 + (y1 - y0) * q / 9 + (R(seed + 9, q) - .5) * 50 * (0 < q < 9)) for q in range(10)]
    a.line(poly(p), c, w * 3, opacity=.35); a.line(poly(p), c, w); a.line(poly(p), '#FFFFFF', w * .45)

def bat(a, x, y, s, n, fill='#0A0206'):
    f = 16 * (1 if n % 4 < 2 else -.6)
    a.path(f'M{x:.0f} {y - 6 * s:.0f} l{-5 * s:.0f} {-7 * s:.0f} l{-2 * s:.0f} {8 * s:.0f} Q{x - 24 * s:.0f} {y - f * s:.0f} {x - 46 * s:.0f} {y - f * .5 * s:.0f} Q{x - 36 * s:.0f} {y + 2 * s:.0f} {x - 32 * s:.0f} {y + 12 * s:.0f} Q{x - 18 * s:.0f} {y + 2 * s:.0f} {x:.0f} {y + 16 * s:.0f} Q{x + 18 * s:.0f} {y + 2 * s:.0f} {x + 32 * s:.0f} {y + 12 * s:.0f} Q{x + 36 * s:.0f} {y + 2 * s:.0f} {x + 46 * s:.0f} {y - f * .5 * s:.0f} Q{x + 24 * s:.0f} {y - f * s:.0f} {x + 7 * s:.0f} {y - 5 * s:.0f} l{-2 * s:.0f} {-8 * s:.0f}Z', fill)

def speed(a, x, y, n, c='#FFFFFF', count=40, near=130, o=.8):
    """Lines rushing in, as in a comic."""
    for k in range(count): g = k * 2 * pi / count + R(n // 2, k) * .12; r = near + R(n // 2, k + 50) * 90; w = .012 + R(k) * .02; a.path(poly(((x + r * cos(g), y + r * .8 * sin(g)), (x + 700 * cos(g - w), y + 700 * sin(g - w)), (x + 700 * cos(g + w), y + 700 * sin(g + w)))) + 'Z', c, opacity=o)

def syringe(a, x, y, g, s):
    a.open(transform=f'translate({x:.0f} {y:.0f}) rotate({g:.0f}) scale({s:.2f})'); a.line('M0 34 V100', '#F2F8FF', 5); a.rect(-10, -34, 20, 70, '#C8F0FF', 4, stroke=INK, stroke_width=5); a.rect(-7, -4, 14, 38, '#E0142C', 2); a.line('M0 -34 V-54 M-13 -54 H13', '#C9D0DC', 7); a.close()

def city(a, y, c, step=46, high=80, seed=0): [a.rect(x, y - 20 - R(x, seed) * high, step + 1, 400, c) for x in range(-10, W + step, step)]
def canvas(): return Image.new('RGBA', (W, H), (0, 0, 0, 255))

def nick(n, v, t):
    # One cut, and then a wait, and then it lands.
    a = Art(W, H); a.rect(0, 0, W, H, a.lin('#FFB85A', '#F0603A', '#8C1C34')); a.ell(420, 190, 112, 112, '#FFF0C8'); [a.path(f'M{x} 330 q{8 * sin(n * .4 + x)} -40 {14 + 16 * sin(n * .4 + x):.0f} {-50 - R(x) * 40:.0f} q-4 40 4 90Z', '#3A0A1C') for x in range(0, W, 13)]
    if .24 <= v < .36:
        a = Art(W, H); a.rect(0, 0, W, H, '#0A0206'); a.path(f'M-10 214 L{CX} 158 L650 96 L{CX} 164Z', '#FFFFFF'); a.path(f'M-10 218 L{CX} 164 L650 100 L{CX} 170Z', '#E0142C'); s = canvas(); over(s, a); put(s, dark(tiny(t, 'throw'), (240, 232, 214)), 120, 90 + 460 * part(v, .24, .36), 262, 14); return s
    s = canvas(); over(s, a)
    b = Art(W, H)
    for k in range(16): x = (R(k) * W + n * 9) % W; y = (R(k, 1) * H + n * 5) % H; b.rect(x, y, 13, 9, '#FFF6E0', 1, stroke=INK, stroke_width=2, transform=f'rotate({n * 20 * (R(k) - .5) + k * 40:.0f} {x:.0f} {y:.0f})')
    over(s, b)
    if v < .24: put(s, tiny(t, 'guard', n / 5), 190, 120, 300); return s
    e = part(v, .62, 1) ** 1.5
    if e:
        w = s.copy(); out = Image.new('RGBA', (W, H), (150, 8, 24, 255)); m = np.asarray(w).copy(); yy, xx = np.mgrid[0:H, 0:W]; top = yy < 214 - (xx + 10) * .182
        for up, dx, dy in ((True, 70 * e, -34 * e), (False, -46 * e, 40 * e)): q = m.copy(); q[..., 3] = np.where(top == up, 255, 0); out.paste(Image.fromarray(q), (int(dx), int(dy)), Image.fromarray(q))
        c = Art(W, H); [c.ell(30 + k * 24 + 40 * e * (R(k) - .5), 212 - k * 4.4 - 120 * e * (R(k, 1) - .3) * 1.4, 4 + 9 * R(k, 2), 4 + 9 * R(k, 2), '#E0142C', stroke=INK, stroke_width=2) for k in range(26)]; s = over(out, c)
    put(s, tiny(t, 'point' if v > .8 else 'stand'), 250, 500, 312); return s

def sword(a, x, y, g, s=1.0): a.open(transform=f'translate({x:.0f} {y:.0f}) rotate({g:.0f}) scale({s})'); a.path('M-17 -14 L-20 -236 L0 -268 L20 -236 L17 -14Z', a.lin('#FFFFFF', '#A8B0C0', '#565E70', a=0), stroke=INK, stroke_width=6); a.path('M-19 -90 l12 8 l-10 14Z M19 -170 l-11 10 l10 12Z', '#B8541C'); a.rect(-40, -16, 80, 15, '#B8541C', 4, stroke=INK, stroke_width=5); a.rect(-7, 0, 14, 44, '#4A2414', 3, stroke=INK, stroke_width=5); a.close()

def scab(n, v, t):
    # He comes down like a comet, under an eclipse.
    a = Art(W, H); a.rect(0, 0, W, H, a.lin('#2A040C', '#8C1A14', '#F0702A')); a.ell(CX, 120, 118, 118, '#FFB05A', opacity=.45); a.ell(CX, 120, 94, 94, '#FFE8A8'); a.ell(CX, 120, 86, 86, '#0A0206'); city(a, 270, '#2A0810', 52, 60)
    hit = part(v, .3, .62)
    if v < .3: e = (v / .3) ** 2; x, y = 560 - 240 * e, -40 + 300 * e; a.path(poly(((x - 20, y - 20), (x + 330, y - 420), (x + 420, y - 330), (x + 26, y + 20))) + 'Z', '#FF9A3A', opacity=.75); a.path(poly(((x - 12, y - 12), (x + 250, y - 330), (x + 300, y - 280), (x + 14, y + 14))) + 'Z', '#FFF6C8'); a.ell(x, y, 30, 30, '#FFFFFF', stroke='#FF6A2A', stroke_width=8)
    else:
        a.path(f'M0 {H} V286 L120 276 L220 296 L320 306 L420 296 L520 276 L640 286 V{H}Z', '#1C060A')
        for k in range(15): g = pi + k * pi / 14; r = 60 + 420 * hit; a.path(poly([(CX + r * cos(g) + q, 300 + r * .7 * sin(g) * (1 - .5 * hit) + 130 * hit * hit + z) for q, z in ((-14, 4), (0, -13), (15, 2), (4, 13))]) + 'Z', '#5A1C14', stroke=INK, stroke_width=4)
        a.ell(CX, 300, 60 + 380 * hit, 10 + 40 * hit, 'none', stroke='#FFE0A0', stroke_width=max(1, 16 * (1 - hit)))
    s = canvas(); over(s, a)
    if v >= .3:
        up = ease(part(v, .55, .8)); im = person('scab', mix(POSES['land'], POSES['rise'], up * .8), t, .6); jolt = 9 * (1 - part(v, .3, .5)) * (-1) ** n; high = 262
        b = Art(W, H); g = 24 - 150 * ease(part(v, .74, .9)); hand = (CX + 46 + 34 * up * .2, 160 + jolt); 
        sword(b, hand[0] + 28, hand[1] - 8, g, .92)
        over(s, b); put(s, im, high, CX, 306 + jolt)
        c = Art(W, H); q = part(v, .78, .97); 0 < q < 1 and c.path(f'M{CX + 170} 40 Q{CX - 60} -60 {CX - 280} 190 Q{CX - 60} 20 {CX + 170} 40Z', '#FFF6E0', opacity=1 - q * .7); [c.ell(CX + (R(k) - .5) * 700, 306, 50 * (1 - hit * .4), 24, '#C8886A', opacity=.6 * (1 - hit)) for k in range(12)]; over(s, c)
    return s

def glove(a, x, y, s, side):
    b = a.rad('#FF8A7A', '#D8182E', '#5A0412', cx=.35, cy=.28, r=.85); a.ell(x, y, s, s * .88, b, stroke=INK, stroke_width=3 + s * .08); a.path(f'M{x - side * s * .2:.0f} {y + s * .5:.0f} Q{x - side * s * .1:.0f} {y - s * .05:.0f} {x - side * s * .62:.0f} {y - s * .1:.0f} Q{x - side * s * .96:.0f} {y + s * .05:.0f} {x - side * s * .76:.0f} {y + s * .36:.0f}', b, stroke=INK, stroke_width=3 + s * .06, stroke_linecap='round'); a.ell(x - s * .3, y - s * .4, s * .24, s * .13, '#FFD8D0', opacity=.8)

def star(a, x, y, r, n, c, points=11): a.path(poly([(x + cos(q * pi / points + n) * r * (1 if q % 2 else .66), y + sin(q * pi / points + n) * r * .8 * (1 if q % 2 else .66)) for q in range(points * 2)]) + 'Z', c, stroke=INK, stroke_width=6)

def bruise(n, v, t):
    # More fists than anybody has.
    a = Art(W, H); a.rect(0, 0, W, H, a.lin('#1C1040', '#5A2CB0', '#2A1660')); [a.path(f'M{x} 0 L{x - 90} 330 L{x + 90} 330Z', '#FFF6C0', opacity=.18) for x in (80, 240, 400, 560)]; [a.line(f'M0 {y} H{W}', c, 8) for y, c in ((206, '#FF4A4A'), (242, '#FFFFFF'), (278, '#4C8CFF'))]
    rush = .2 < v < .74; rush and speed(a, CX, 150, n, '#C8B0FF', o=.55); s = canvas(); over(s, a)
    if v < .74:
        bob = 7 * sin(n * 1.6); put(s, person('bruise', 'guard', t), 285 + 40 * ease(part(v, 0, .2)), CX, 316 + bob)
        if rush:
            b = Art(W, H)
            for k in range(20): age = (n * .5 + R(k)) % 1; g = R(int(n * .5 + R(k)), k) * 6.28; d = 40 + 290 * age; x, y = CX + d * cos(g) * 1.15, 150 + d * .62 * sin(g); side = 1 if x > CX else -1; b.line(f'M{CX + side * 50} 165 L{x:.0f} {y:.0f}', '#4A3488', 10 + 16 * age, opacity=.55); glove(b, x, y, 14 + 62 * age ** 1.6, side)
            over(s, b)
    else:
        e = ease(part(v, .74, .86)); b = Art(W, H); star(b, CX + 90, 100, 60 + 190 * e, .2, '#FFE02A'); star(b, CX + 90, 100, 40 + 120 * e, .5, '#FFFFFF'); over(s, b); put(s, person('bruise', (((-90, 90), (-60, 190)), ((60, -60), (95, -270)), ((-50, 170), (-120, 340)), ((60, 140), (60, 330))), t), 320, CX - 20, 332 - 24 * e, -8); c = Art(W, H); glove(c, CX + 72, 78 - 18 * e, 52 + 14 * e, 1); over(s, c)
    return s

def rat(n, v, t):
    # The dance. Everybody ends up doing it.
    a = Art(W, H); a.rect(0, 0, W, H, '#1C0A2C'); g = n * .16; [a.path(poly(((CX, 130), (CX + 600 * cos(q), 130 + 600 * sin(q)), (CX + 600 * cos(q + .2), 130 + 600 * sin(q + .2)))) + 'Z', '#2CB878' if k % 2 else '#7A1C4C', opacity=.4 + .35 * part(v, .4, .6)) for k in range(16) for q in (k * pi / 8 + g,)]
    a.path(f'M0 {H} V270 H{W} V{H}Z', a.lin('#8C4A1C', '#3A1808')); [a.line(f'M{CX + x} 270 L{CX + x * 1.7} {H}', INK, 3) for x in range(-400, 401, 50)]
    for k in range(5): x = 40 + k * 140; a.path(f'M{x - 30} 0 h60 v14 q-30 60 -60 0Z', '#C8A02C', stroke=INK, stroke_width=4)
    s = canvas(); over(s, a); step = n // 3; hop = 16 * abs(sin(n * pi / 3)); im = person('rat', 'kick_l' if step % 2 else 'kick_r', t); lean = 5 if step % 2 else -5
    if v > .42:
        for k in (3, 2, 1):
            for z in (-1, 1): put(s, dark(im, (20, 90, 60), .9) if k == 3 else im, 176 - k * 18, CX + z * (k * 104 + 20), 312 - k * 8 - hop, lean, part(v, .42 + k * .04, .56 + k * .04))
    put(s, im, 262, CX, 338 - hop, lean); b = Art(W, H)
    if v > .6: [b.ell(CX + d * 7 - 6, 136 - hop, 7 + 60 * ((v * 5 + q / 3) % 1), 5 + 40 * ((v * 5 + q / 3) % 1), 'none', stroke='#4CFFA8', stroke_width=4, opacity=1 - (v * 5 + q / 3) % 1) for d in (-1, 1) for q in range(3)]
    return over(s, b)

def needle(n, v, t):
    # A roof, a moon, and a coat with its own weather.
    a = Art(W, H); a.rect(0, 0, W, H, a.lin('#04181C', '#0C4448', '#2A8C88')); a.ell(400, 130, 146, 146, '#D8FFF4', opacity=.25); a.ell(400, 130, 118, 118, a.rad('#FFFFFF', '#E0FFF4', '#8CE0D0')); [a.ell(x, y, r, r * .8, '#9CD8CC', opacity=.6) for x, y, r in ((360, 90, 20), (440, 160, 28), (380, 180, 13))]; [a.path(f'M{(x + n * 3) % 800 - 120} {y} q60 -26 120 0 q50 -16 90 8 q-100 16 -210 -8Z', '#0A3438', opacity=.7) for x, y in ((0, 90), (330, 190), (610, 60))]
    city(a, 300, '#041014', 58, 60, 3); s = canvas(); over(s, a); jump = sin(pi * part(v, .1, .6)); x = 130 + 270 * ease(part(v, .1, .55)); foot = 300 - 46 * jump - 14 * part(v, .6, 1); back = person('needle', 'stand' if v < .1 else 'throw' if v > .5 else 'rise', t, .9 * (1 if n % 2 else .75)); put(s, back, 240, x, foot, -14 * jump * cos(pi * part(v, .1, .6)))
    b = Art(W, H)
    if v > .5:
        fan = part(v, .5, .64); fire = part(v, .7, 1)
        for k in range(13): g = -pi * (k + .5) / 13; d = 150 * ease(fan); px, py = x + d * cos(g), 150 + d * .8 * sin(g); q = max(0, fire * 1.7 - R(k) * .7); q = min(1, q) ** 2; tx, ty = CX + (k - 6) * 120, 330 + 60 * R(k, 2); syringe(b, px + (tx - px) * q, py + (ty - py) * q, math.degrees(math.atan2(ty - py, tx - px)) - 90 if fire else math.degrees(g) - 90, .4 * fan + 2.6 * q)
    return over(s, b)

def systolic(n, v, t):
    # Bats, then a man, then a pose. His heart is loud enough to read.
    a = Art(W, H); a.rect(0, 0, W, H, a.lin('#2A0420', '#8C1034', '#E0403C')); a.ell(CX, 140, 150, 150, a.rad('#FFF6E0', '#FFB08C', '#F0505A')); [a.path(f'M{x} {H} V{150 - R(x) * 50:.0f} l24 -56 l24 56 V{H}Z', '#1C0414') for x in (0, 60, 120, 480, 540, 600)]
    [a.path(f'M{CX - 110 - k * 30} {H} L{CX - 100 - k * 24} {250 + k * 18} H{CX + 100 + k * 24} L{CX + 110 + k * 30} {H}Z', '#4A0C24' if k % 2 else '#6A1430', stroke=INK, stroke_width=4) for k in range(5)]; s = canvas(); over(s, a); e = ease(part(v, .28, .5)); im = person('systolic', 'lean', t, .35 * sin(n * .5)); put(s, im, 250 + 30 * part(v, .5, 1), CX, 292 + 12 * part(v, .5, 1), 0, e)
    b = Art(W, H)
    for k in range(64): q = R(k) * 6.283 + v * 5; far = 430 * (1 - ease(v * 3)) + 24 + R(k, 1) * 90 + 700 * ease(part(v, .4, .8)); bat(b, CX + far * cos(q), 160 + far * .6 * sin(q), .4 + R(k, 2) * .9 + part(v, .4, .8), n + k)
    if v > .5: [b.text(x, y + 6 * sin(n * 1.2 + k), 'THUMP', z, '#7A1CC8', stroke='#FFF0F8', stroke_width=2, transform=f'rotate({g} {x} {y})', opacity=part(v, .5 + k * .08, .56 + k * .08)) for k, (x, y, z, g) in enumerate(((112, 104, 40, -12), (522, 88, 44, 10), (108, 236, 46, -8), (528, 226, 48, 8)))]
    return over(s, b)

def tourniquet(n, v, t):
    # Gates open in the air, and something comes out of every one of them.
    back = LEVELS['tourniquet'](t).png(1).convert('RGB').resize((W, H)); s = ImageEnhance.Brightness(back).enhance(1.15).convert('RGBA')
    a = Art(W, H); a.path(f'M{CX - 60} 0 L{CX - 170} {H} H{CX + 170} L{CX + 60} 0Z', '#FFD8C0', opacity=.22); gates = [(70, 70), (190, 40), (450, 40), (570, 70), (40, 180), (150, 150), (490, 150), (600, 180), (320, 30)]
    for k, (x, y) in enumerate(gates):
        o = ease(part(v, .22 + k * .025, .4 + k * .025)); r = 44 * o
        if o: [a.ell(x, y, r * q, r * q * .9, 'none' if q < 1 else '#3A0414', stroke='#FFC84A', stroke_width=4) for q in (1, .74, .45)]; [a.line(f'M{x + r * .5 * cos(z):.0f} {y + r * .45 * sin(z):.0f} L{x + r * cos(z):.0f} {y + r * .9 * sin(z):.0f}', '#FFC84A', 3) for z in [w * pi / 4 + n * .15 for w in range(8)]]
    over(s, a); put(s, person('tourniquet', mix(POSES['stand'], POSES['rise'], ease(part(v, .1, .35))), t), 262, CX, 306); b = Art(W, H)
    for k, (x, y) in enumerate(gates):
        q = part(v, .55 + R(k) * .12, .78 + R(k) * .12) ** 1.6
        if q: tx, ty = CX + (x - CX) * 2.1 + (R(k, 3) - .5) * 160, 380; mx, my = (x + tx) / 2 + 60 * sin(n * .8 + k), (y + ty) / 2 - 40; w = 12 + 40 * q; ex, ey = x + (tx - x) * q, y + (ty - y) * q; d = f'M{x} {y} Q{x + (mx - x) * q:.0f} {y + (my - y) * q:.0f} {ex:.0f} {ey:.0f}'; b.line(d, INK, w + 10); b.line(d, '#C8142A', w); b.line(d, '#FF7A8A', w * .2); b.rect(ex - w * .7, ey - w * .6, w * 1.4, w * 1.2, '#E8B83C', 5, stroke=INK, stroke_width=6)
    return over(s, b)

def plasma(n, v, t):
    # He conducts the sky. It is in tune.
    a = Art(W, H); a.rect(0, 0, W, H, a.lin('#0A0830', '#2C1C7A', '#8C3CA0')); [a.ell(R(k) * W, R(k, 1) * 220, 1.5 + 2 * R(k, 2), 1.5 + 2 * R(k, 2), '#FFF6D0') for k in range(70)]; sweep = part(v, 0, .3)
    for k in range(26):
        z0, z1 = [((k + d + n * .25) % 26) / 26 for d in (0, .9)]
        if z1 < z0: continue
        f = lambda z, side: (CX + 150 * sin(z * 5 + 1) * (1 - z) + side * (16 + 330 * z ** 1.7), 150 + 190 * z ** 1.5); a.path(poly((f(z0, -1), f(z0, 1), f(z1, 1), f(z1, -1))) + 'Z', '#FFF8E8' if (k + int(n * .25)) % 2 else '#F0E0C8', stroke=INK, stroke_width=3); q = f(z0, -.1), f(z0, .55), f(z1, .55), f(z1, -.1); (k % 7) not in (2, 6) and a.path(poly(((q[0]), (q[1]), ((q[1][0] + q[2][0]) / 2, (q[1][1] + q[2][1]) / 2), ((q[0][0] + q[3][0]) / 2, (q[0][1] + q[3][1]) / 2))) + 'Z', '#14101C')
    if sweep > .05: [a.line(poly([(x, 50 + k * 15 + 40 * sin(x / 100 + n * .25)) for x in range(-10, int(660 * sweep) + 10, 20)]), '#FFD65A', 3) for k in range(5)]
    for k in range(12): x = (k * 61 + n * 11) % 690 - 25; y = 80 + 40 * sin(x / 100 + n * .25) + (k % 4 - 1.5) * 15; x < 660 * sweep and (a.ell(x, y, 11, 8, '#FFF3C0', stroke=INK, stroke_width=3), a.line(f'M{x + 9:.0f} {y:.0f} v-38 q13 6 13 18', '#FFF3C0', 5))
    s = canvas(); over(s, a); beat = sin(n * pi / 5); up = POSES['rise']; down = (((-140, 40), (-230, 120)), ((130, 60), (210, 130)), *up[2:]); put(s, person('plasma', mix(up, down, .5 + .5 * beat), t, .4 * beat), 236, CX, 270 + 10 * sin(n * .5)); b = Art(W, H)
    if v > .5: q = n // 5; [bolt(b, CX + z * 60, 100, z * 300 + CX + (R(q, z + 3) - .5) * 100, 320, q * 3 + z, 6, '#8CE0FF') for z in (-1, 1)]
    return over(s, b)

def twins(n, v, t):
    # You have seen this dance. Nobody has seen it go well.
    a = Art(W, H); a.path(f'M0 0 H{CX + 60} L{CX - 60} {H} H0Z', '#F0B42A'); a.path(f'M{CX + 60} 0 H{W} V{H} H{CX - 60}Z', '#D8203C'); [a.ell(x + (y // 26 % 2) * 13, y, 2 + y / 60, 2 + y / 60, '#5A0A1C', opacity=.35) for y in range(0, H, 26) for x in range(0, W, 26)]
    q = ease(part(v, .18, .5)); gap = int(330 - 150 * q); join = part(v, .5, .66); arch = (((60, -100), (190, -150)), ((90, -60), (230, -90)), ((-60, 150), (-150, 340)), ((30, 160), (20, 350))); flip = lambda p: tuple(((-j[0][0], j[0][1]), (-j[1][0], j[1][1])) for j in (p[1], p[0], p[3], p[2])); left = mix(POSES['guard'], arch, q)
    if v < .5: s = canvas(); over(s, a); put(s, pair(t, left, flip(left), gap), 250, CX, 312, 0); return s
    if v < .66: speed(a, CX, 150, n, '#FFFFFF', 50, 40 + 60 * join); [a.ell(CX, 160, r * (1 + 2.4 * join), r * (1 + 2.4 * join), c) for r, c in ((90, '#FFD65A'), (70, '#FFF6C0'), (50, '#FFFFFF'))]; s = canvas(); over(s, a); put(s, dark(pair(t, left, flip(left), 150), (90, 10, 30), 1 - join), 250, CX, 312); return s
    speed(a, CX, 170, n, '#FFF0C0', 36, 200, .55); s = canvas(); over(s, a); e = part(v, .66, .78)
    for k in (3, 2, 1): put(s, pair(t, 'rise', 'throw', 130), 230 - k * 14, CX - k * 88 * e, 306, 0, .55 - k * .1); put(s, pair(t, 'rise', 'throw', 130), 230 - k * 14, CX + k * 88 * e, 306, 0, .55 - k * .1)
    put(s, burn(pair(t, 'rise', 'throw', 130), 'twins', t), 290 + 16 * e, CX, 324); return s

def haemoglobin(n, v, t):
    # The lid comes off, and it is so good that it glows.
    a = Art(W, H); a.rect(0, 0, W, H, a.lin('#7A2414', '#E8702A', '#FFC05A')); e = ease(part(v, .22, .5)); g = n * .05; [a.path(poly(((CX, 200), (CX + 600 * cos(q), 200 + 600 * sin(q)), (CX + 600 * cos(q + .13), 200 + 600 * sin(q + .13)))) + 'Z', '#FFF6B0', opacity=.55 * e) for q in [k * pi / 11 + g for k in range(22)]]; s = canvas(); over(s, a)
    put(s, burn(person('haemoglobin', mix(POSES['stand'], POSES['rise'], e), t), 'haemoglobin', t) if e > .5 else person('haemoglobin', mix(POSES['stand'], POSES['rise'], e), t), 230 + 150 * e, CX, 300 + 100 * e); b = Art(W, H)
    b.path(f'M0 {H} V268 H{W} V{H}Z', b.lin('#A85A24', '#5A2810'), stroke=INK, stroke_width=6); b.ell(CX, 226, 108, 22, '#FFE86A' if e else '#3A1008', stroke=INK, stroke_width=6); b.path('M210 226 Q214 296 260 304 H380 Q426 296 430 226 Q320 262 210 226Z', b.lin('#F0F4FA', '#5A6478', a=0), stroke=INK, stroke_width=7); ly = 214 - 260 * e; b.path(f'M206 {ly:.0f} Q{CX} {ly - 84:.0f} 434 {ly:.0f}Z', b.lin('#FFFFFF', '#7A8498'), stroke=INK, stroke_width=7, transform=f'rotate({50 * e:.0f} {CX} {ly:.0f})')
    for k in range(26):
        q = max(0, part(v, .3, 1) * 2.2 - R(k)) % 1.2; z = k * 2.4 + v * 9
        if q > .02: x, y, r = CX + (30 + 260 * q) * cos(z), 220 - 230 * q + 26 * sin(z), 7 + 13 * R(k, 2); [lambda: b.ell(x, y, r, r, b.rad('#FF9A8A', '#D8182E', '#7A0818'), stroke=INK, stroke_width=4), lambda: b.path(f'M{x - r:.0f} {y + r:.0f} L{x:.0f} {y - r * 1.8:.0f} L{x + r:.0f} {y + r:.0f}Z', '#FF9A2A', stroke=INK, stroke_width=4), lambda: b.ell(x, y, r * 1.3, r * .7, '#6AC84A', stroke=INK, stroke_width=4)][k % 3]()
    return over(s, b)

def aorta(n, v, t):
    # The clouds part, and there is a great deal more of him.
    a = Art(W, H); a.rect(0, 0, W, H, a.lin('#F8C85A', '#FFE8B0', '#E8803A')); [a.path(poly(((CX, 60), (CX + 700 * cos(q), 60 + 700 * sin(q)), (CX + 700 * cos(q + .1), 60 + 700 * sin(q + .1)))) + 'Z', '#FFFFFF', opacity=.4) for q in [k * pi / 9 + n * .01 for k in range(18)]]; s = canvas(); over(s, a)
    step = min(2, int(v * 4)); jolt = 6 * max(0, 1 - (v * 4 - step) * 2.5) * (-1) ** n if v < .75 else 0; rise = ease(part(v, 0, .55)); im = person('aorta', mix(POSES['stand'], POSES['rise'], ease(part(v, .55, .8))), t, .3); put(s, im, 660, CX, 940 - 270 * rise + jolt); haze = Image.new('RGBA', (W, H), (255, 214, 140, int(120 * (1 - rise * .7)))); s.alpha_composite(haze)
    b = Art(W, H); o = 260 * rise
    for k in range(9): z = -1 if k % 2 else 1; x = CX + z * (20 + (k // 2) * 80 + o * 1.1); y = 60 + (k * 53) % 170; b.path(f'M{x - 110:.0f} {y} q10 -46 60 -34 q26 -36 66 -8 q52 -14 56 26 q46 2 34 32 H{x - 112:.0f} q-30 -6 -4 -16Z', '#FFFFFF', opacity=.92)
    city(b, 296 + jolt, '#C87A3A', 30, 46, 1); city(b, 318 + jolt, '#6A2A1C', 38, 40, 2); [b.rect(x + 8, 300 + jolt - R(x, 2) * 30, 6, 7, '#FFE88A') for x in range(-10, W, 38)]
    if v > .7: [b.path(poly(((x, 330), (x - 13, 330), (x - 13, 330 - h), (x, 330 - h - 40), (x + 13, 330 - h), (x + 13, 330))) + 'Z', b.lin('#FFF6B0', '#E8A01C'), stroke=INK, stroke_width=4) for k in range(11) for x, h in ((CX + (k - 5) * 62, 250 * ease(part(v, .7 + abs(k - 5) * .02, .84 + abs(k - 5) * .02)) * (.35 + .13 * abs(k - 5))),) if h > 4]
    return over(s, b)

def bypass(n, v, t):
    # Time stops. He does not.
    grey = part(v, .24, .32); a = Art(W, H); a.rect(0, 0, W, H, a.lin('#8CD8F0', '#E8FCFF', '#5CB0C8')); hand = n * .5 if v < .28 else 4.2
    a.ell(CX, 160, 196, 196, '#FFFFFF', stroke='#1C4C5C', stroke_width=12); [a.line(f'M{CX + 164 * cos(k * pi / 6):.0f} {160 + 164 * sin(k * pi / 6):.0f} L{CX + 184 * cos(k * pi / 6):.0f} {160 + 184 * sin(k * pi / 6):.0f}', '#1C4C5C', 9 if k % 3 == 0 else 5) for k in range(12)]; a.line(f'M{CX} 160 L{CX + 150 * cos(hand):.0f} {160 + 150 * sin(hand):.0f}', '#D8182E', 5); a.line(f'M{CX} 160 L{CX + 90 * cos(hand / 9 - 1):.0f} {160 + 90 * sin(hand / 9 - 1):.0f}', '#1C4C5C', 10)
    fall = min(v, .28) * 620; [a.path(f'M{x} {y:.0f} q13 24 0 30 q-13 -6 0 -30Z', '#D8182E', stroke=INK, stroke_width=3) for k in range(24) for x, y in ((R(k) * W, (R(k, 1) * H + fall) % H),)]; s = canvas(); over(s, a)
    if grey: m = np.asarray(s.convert('RGB')).astype(float); g = m.mean(2, keepdims=True) * np.array((.62, .74, .86)); yy, xx = np.mgrid[0:H, 0:W]; hit = (np.hypot(xx - CX, yy - 160) < 420 * grey)[..., None]; s = Image.fromarray(np.where(hit, g, m).astype('uint8')).convert('RGBA')
    stops = [(90, 200, 'stand'), (210, 240, 'point'), (430, 250, 'throw'), (560, 220, 'rise')]; k = min(4, int(part(v, .34, .74) * 4.99))
    if v < .34: put(s, person('bypass', 'stand', t), 230, 90, 308); return s
    for q in range(min(k, 4)): x, h, pose = stops[q]; put(s, dark(person('bypass', pose, t), (70, 220, 240), .5), h, x, 310)
    x, h, pose = stops[k] if k < 4 else (CX, 300, 'throw'); put(s, burn(person('bypass', pose, t, .3), 'bypass', t), h, x, 316); b = Art(W, H)
    if v > .74: q = part(v, .74, .95); [b.path(poly(((x0, y0), (x0 + (x1 - x0) * q, y0 + (y1 - y0) * q - 4), (x0 + (x1 - x0) * q, y0 + (y1 - y0) * q + 4))) + 'Z', '#FFFFFF', stroke='#2CC8E8', stroke_width=2) for x0, y0, x1, y1 in ((0, 40, 640, 260), (640, 30, 0, 230), (0, 290, 640, 90), (640, 300, 0, 130), (200, 0, 480, 320))]
    return over(s, b)

def leucocyte(n, v, t):
    # A transformation, with ribbons. Then the court arrives.
    a = Art(W, H); a.rect(0, 0, W, H, a.rad('#FFF0FF', '#C89CFF', '#5A2CB8', r=.8)); [a.ell(R(k) * W, (R(k, 1) * H - n * 6) % H, 3 + 7 * R(k, 2), 3 + 7 * R(k, 2), '#FFFFFF', opacity=.7) for k in range(40)]; s = canvas(); over(s, a); spin = v < .56; im = person('leucocyte', 'stand' if spin else 'rise', t, 0 if spin else .4)
    front, rear = Art(W, H), Art(W, H)
    if spin or v < .7:
        for k in range(46): q = k / 46; g = q * 15 - n * .7; r = (60 + 60 * sin(q * pi)) * ease(v * 4) * (1 + 6 * part(v, .52, .7)); x, y = CX + r * cos(g), 310 - 300 * q; b = front if sin(g) > 0 else rear; g2 = g + .33; b.path(poly(((x, y), (CX + r * cos(g2), y - 7), (CX + r * cos(g2), y + 13), (x, y + 20))) + 'Z', '#FF7AC8' if k % 2 else '#FFFFFF', stroke='#8C2CB8', stroke_width=2)
    over(s, rear)
    if spin: put(s, dark(im, (255, 255, 255)) if v < .4 else im, 250, CX, 312 - 16 * sin(pi * v / .56), 0, 1, max(.12, abs(cos(n * .8))) if v < .4 else 1); return over(s, front)
    e = ease(part(v, .6, .85))
    b = Art(W, H); [b.path(poly(((CX, 150), (CX + 600 * cos(q), 150 + 600 * sin(q)), (CX + 600 * cos(q + .1), 150 + 600 * sin(q + .1)))) + 'Z', '#FFFFFF', opacity=.35) for q in [k * pi / 8 + n * .03 for k in range(16)]]; over(s, b); put(s, burn(im, 'leucocyte', t), 300, CX, 316); over(s, front); c = Art(W, H)
    for k in range(34): row = k % 3; x = (k // 3) * 58 + row * 20; y = 336 + 70 * (1 - e) + abs(x - CX) * -.13 + row * 14 - 6 * abs(sin(n * .8 + k)); r = 19 + row * 3; c.ell(x, y, r, r, c.rad('#FFFFFF', '#D8C8F8', '#7A5CB8', cx=.35, cy=.3, r=.8), stroke=INK, stroke_width=4); [c.ell(x + z * 7, y - 3, 3, 5, INK) for z in (-1, 1)]; c.path(f'M{x - 9:.0f} {y - r + 3:.0f} l-3 -13 l7 6 l5 -9 l5 9 l7 -6 l-3 13Z', '#FFD65A', stroke=INK, stroke_width=2)
    return over(s, c)

def defibrillator(n, v, t):
    # He charges for most of an episode.
    a = Art(W, H); a.rect(0, 0, W, H, a.lin('#0C2454', '#2C6CC8', '#F0A83A')); [a.path(f'M{x} 280 l40 {-60 - 60 * R(x)} l44 {70 + 40 * R(x)}Z', '#1C3464') for x in range(-30, W, 70)]; a.path(f'M0 {H} V268 L160 262 L320 276 L480 262 L640 268 V{H}Z', '#6A3A1C', stroke=INK, stroke_width=5); up = ease(part(v, .08, .6)); [a.line(f'M{CX} 280 L{CX + 330 * cos(g) * up:.0f} {290 + 40 * sin(g):.0f}', '#2A1408', 5) for g in (.1, .7, 2.4, 3, 5.6, 3.8)]
    flick = [1, 1.07, .96][n % 3]
    for k, (c, r) in enumerate((('#FFB01C', 1), ('#FFE84A', .78), ('#FFFFE0', .52))): h = 330 * up * flick * r; w = 150 * r * (.5 + .5 * up); up > .05 and a.path(poly([(CX + w * cos(pi * q / 10) * (1.25 if q % 2 else .85), 306 - h * sin(pi * q / 10) * (1.12 if q % 2 else .8)) for q in range(11)]) + 'Z', c, opacity=.8)
    fire = part(v, .68, .8); s = canvas(); over(s, a); jolt = 4 * up * (-1) ** n if v < .68 else 0; reach = (((-70, 60), (-50, 90)), ((70, 60), (50, 90)), *POSES['guard'][2:]); put(s, person('defibrillator', mix(POSES['guard'], POSES['rise'], up) if v < .62 else mix(POSES['rise'], reach, part(v, .62, .7)), t), 250, CX + jolt, 300)
    b = Art(W, H); [b.path(poly([(x + q * z, 300 - (40 + 190 * R(k, 1)) * up * (1 + .1 * sin(n * .7 + k)) + w * z) for q, w in ((-13, 4), (-3, -11), (12, -4), (6, 11))]) + 'Z', '#8C5A34', stroke=INK, stroke_width=4) for k in range(12) for x, z in (((k * 61 + 20) % W, .6 + R(k, 2)),) if abs(x - CX) > 70]
    if v < .68 and up > .3: q = n // 4; [bolt(b, CX + z * 70, 110, CX + z * (170 + 120 * R(q, z + 2)), 90 + 200 * R(q, z + 7), q * 5 + z, 5) for z in (-1, 1)]
    if fire: [b.ell(CX, 150, r * fire ** 1.6 * flick, r * .82 * fire ** 1.6 * flick, c, opacity=o) for r, c, o in ((300, '#FFB01C', .75), (230, '#FFE84A', .9), (160, '#FFFFF0', 1))]; fire >= 1 and v > .86 and (b.text(CX, 172, 'CLEAR!', 64, '#C8182E', stroke=INK, stroke_width=3))
    return over(s, b)

def nosferatype(n, v, t):
    # An old print. The shadow gets there first.
    a = Art(W, H)
    if v < .2: a.rect(0, 0, W, H, '#14120E'); a.rect(36, 30, W - 72, H - 60, 'none', 6, stroke='#E8DCC0', stroke_width=4); a.text(CX, 150, 'He never logs off.', 48, '#F0E8D0'); a.text(CX, 204, 'Reel One', 24, '#C8BCA0'); s = canvas(); over(s, a)
    elif v < .74:
        q = part(v, .2, .7); a.rect(0, 0, W, H, a.lin('#E8DCC0', '#A89C80', a=0)); steps = [(k * 58, 320 - k * 21) for k in range(13)]; s = canvas(); over(s, a); claw = (((-150, -10), (-250, 60)), ((150, -60), (300, -20)), *POSES['stand'][2:]); sh = dark(person('nosferatype', claw, t), (18, 14, 10), .86).filter(ImageFilter.GaussianBlur(5)); put(s, sh, 250 + 60 * q, 60 + 380 * int(q * 9) / 9, 330 - 130 * int(q * 9) / 9)
        b = Art(W, H); b.path('M-5 330 ' + ' '.join(f'L{x} {y} H{x + 58}' for x, y in steps) + f' V{H + 5} H-5Z', '#2A241A'); [b.line(f'M{x + 28} {y} v-78', '#1C1810', 6) for x, y in steps]; b.line(f'M{steps[0][0] + 28} {steps[0][1] - 78} L{steps[-1][0] + 28} {steps[-1][1] - 78}', '#1C1810', 10); b.path('M560 70 h80 v-80 h-80Z', '#1C1810', opacity=.6); over(s, b)
    else:
        q = part(v, .74, 1); a.rect(0, 0, W, H, '#1C1810'); a.path(f'M{CX - 110} {H} V110 Q{CX} -40 {CX + 110} 110 V{H}Z', a.rad('#FFF6DC', '#C8BCA0', '#7A705A'), stroke='#0A0806', stroke_width=12); s = canvas(); over(s, a); put(s, person('nosferatype', mix(POSES['stand'], POSES['rise'], ease(q * 1.6)), t), 260 + 70 * q, CX, 318 + 34 * q)
    m = np.asarray(s.convert('RGB')).astype(float); g = (m * (.3, .59, .11)).sum(2, keepdims=True) * np.array((1.08, .98, .8)) + (np.random.default_rng(n).random((H, W, 1)) - .5) * 30; g[:, int(R(n // 3) * (W - 4)):][:, :2] += 50; hot = ((m[..., 0] > 200) & (m[..., 1] > 170) & (m[..., 2] < 110))[..., None]; return Image.fromarray(np.clip(np.where(hot, m, g), 0, 255).astype('uint8')).convert('RGBA')

def donor(n, v, t):
    # Domain expansion. Everybody inside has the same blood.
    if v < .3:
        a = Art(W, H); a.rect(0, 0, W, H, a.rad('#5A0818', '#14020A', '#000000', r=.8)); v > .14 and speed(a, CX, 170, n, '#E0142C', 40, 170, .6); s = canvas(); over(s, a); z = ease(v / .28); put(s, person('donor', mix(POSES['stand'], POSES['sign'], ease(v / .16)), t), 280 + 330 * z, CX, 304 + 210 * z); b = Art(W, H); v > .18 and (b.glow(CX, 206, 70 * part(v, .18, .26), '#FF3B4C', .9)); return over(s, b)
    if v < .46:
        q = part(v, .3, .46); a = Art(W, H); a.rect(0, 0, W, H, '#000000'); a.ell(CX, 214, 900 * q ** 1.5, 230 * q ** 1.5, '#C8102A'); a.ell(CX, 214, 900 * q ** 1.5 + 14, 230 * q ** 1.5 + 6, 'none', stroke='#FFE0E0', stroke_width=5); s = canvas(); over(s, a); put(s, dark(person('donor', 'sign', t), (0, 0, 0) if q > .3 else (120, 10, 26)), 170, CX, 232); return s
    q = ease(part(v, .46, .72)); a = Art(W, H); a.rect(0, 0, W, 226, a.lin('#0A0004', '#5A0414', '#E0203C')); a.ell(CX, 120, 104, 104, '#FFE8E0'); a.ell(CX, 120, 90, 90, '#0A0004')
    # The shrine: ribs, and a bag hung from every one.
    for z in (-1, 1):
        for k in range(6): x = CX + z * (84 + k * 46); top = 226 - (210 - k * 22) * q; a.line(f'M{x + z * 26} 230 Q{x + z * 60} {top + 60:.0f} {x - z * 26} {top:.0f}', INK, 24); a.line(f'M{x + z * 26} 230 Q{x + z * 60} {top + 60:.0f} {x - z * 26} {top:.0f}', '#F0DCD0', 13); w = 5 * sin(n * .5 + k); a.line(f'M{x - z * 26} {top:.0f} l{w:.0f} 20', '#C8102A', 3); a.rect(x - z * 26 + w - 11, top + 18, 22, 30, '#D8142A', 6, stroke='#FFE0D8', stroke_width=3)
    s = canvas(); over(s, a); im = burn(person('donor', mix(POSES['sign'], POSES['rise'], ease(part(v, .7, .88))), t, .3), 'donor', t); put(s, im, 196 + 14 * q, CX, 232); m = s.crop((0, 226 - 94, W, 226)).transpose(Image.FLIP_TOP_BOTTOM); arr = np.asarray(m.convert('RGB')).astype(float); rows = np.stack([np.roll(arr[y], int(4 * sin(y * .5 + n * .9) * (1 + y / 40)), 0) for y in range(94)]); s.paste(Image.fromarray(np.clip(rows * (.55, .3, .34) + (88, 0, 10), 0, 255).astype('uint8')), (0, 226)); b = Art(W, H)
    [b.ell(CX, 236, r, r * .16, 'none', stroke='#FF8A94', stroke_width=3, opacity=max(0, 1 - r / 420)) for r in [((n * 14 + k * 140) % 420) for k in range(3)]]; [b.path(f'M{x} {y:.0f} q8 -16 0 -26 q-8 10 0 26Z', '#FF2A3C', stroke=INK, stroke_width=2) for k in range(26) for x, y in ((R(k) * W, 240 - ((n * 9 + R(k, 1) * 300) % 300)),)]
    return over(s, b)

SCENES = dict(nick=nick, scab=scab, bruise=bruise, rat=rat, needle=needle, systolic=systolic, tourniquet=tourniquet, plasma=plasma, twins=twins, haemoglobin=haemoglobin, aorta=aorta, bypass=bypass, leucocyte=leucocyte, defibrillator=defibrillator, nosferatype=nosferatype, donor=donor)

def frame(job):
    slug, n = job
    if "--from" in sys.argv: return Image.open(f"{sys.argv[sys.argv.index('--from') + 1]}/{slug}-{n:02d}.png").convert("RGB")
    return SCENES[slug](n, n / (FRAMES - 1), n / FPS % 1).convert('RGB')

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

def png(im, colours=32):
    out = io.BytesIO(); im.quantize(colours, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).save(out, "PNG", optimize=True)
    return base64.b64encode(out.getvalue()).decode()

if __name__ == "__main__":
    slugs = list(SCENES)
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
