"""The film before the first visit: a cut that will not bleed, a keyboard, and what it wakes up. Eight shots, one function each.
The people need MakeHuman's data folder (CC0) in $MAKEHUMAN.
Usage: python tools/paint/opening.py, from the project's folder. Writes src/opening_data.blood.
With --sheet FILE it only paints every fourth frame onto one picture; with --mp4 FILE it also makes a video (needs ffmpeg);
with --from FOLDER it takes frames 000.png and up instead of painting them."""
import math, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageChops, ImageFilter
from people import AURA
from films import FPS, H, W, R, bolt, canvas, ease, letters, over, part, png, poly
from kit import Art, INK
from doctor import both, doctor, you
from human import Camera, Mesh, Picture, box, hexed, keyboard, layout, render, tube

sin, cos, pi = math.sin, math.cos, math.pi
STAFF = ['nick', 'scab', 'bruise', 'rat', 'needle', 'systolic', 'tourniquet', 'plasma', 'twins', 'haemoglobin', 'aorta', 'bypass', 'leucocyte', 'defibrillator', 'nosferatype', 'donor']
yy, xx = np.mgrid[0:H, 0:W]
EDGE = np.clip(1.12 - .62 * np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2)) ** 2.2, .25, 1)[..., None]

def finish(im, bloom=.7, over_=150):
    """Light that spills, and dark corners."""
    im = im.convert('RGB'); spill = im.point(lambda v: max(0, v - over_) * 255 // (255 - over_)); wide = ImageChops.add(spill.filter(ImageFilter.GaussianBlur(5)), spill.filter(ImageFilter.GaussianBlur(20)))
    return Image.fromarray(np.clip((np.asarray(im).astype(float) + np.asarray(wide).astype(float) * bloom) * EDGE, 0, 255).astype('uint8'))

def closer(im, k, x=.5, y=.5):
    """The camera moves in on a point."""
    k = max(1, k); w, h = W / k, H / k; l = min(W - w, max(0, W * x - w / 2)); t = min(H - h, max(0, H * y - h / 2)); return im.resize((W, H), Image.LANCZOS, (l, t, l + w, t + h))

def rain(a, n, count, long, c, o, seed=0, slant=.22):
    for k in range(count):
        x = (R(k, seed) * (W + 120) - n * 23 * slant) % (W + 120) - 40; y = (R(k, seed + 1) * (H + long) + n * (52 + 30 * R(k, seed + 2))) % (H + long) - long
        a.line(f'M{x:.0f} {y:.0f} l{-long * slant:.0f} {long}', c, 1 + R(k, seed + 3), opacity=round(o * (.5 + .5 * R(k, seed + 4)), 2))

# ---- 1. Outside, at night.
def outside(n, v, t):
    down = 150 * (1 - ease(part(v, 0, .55))); flash = {21: 1, 22: .7, 23: .3}.get(n, 0); a = Art(W, H)
    a.rect(0, 0, W, H, a.lin('#03040C', '#0A1026', '#1C1C3C', '#4A1C34') if not flash else a.lin('#2A3058', '#5A6496', '#8C8CB4', '#9A6A8C'))
    my = 66 + down * .35; a.glow(486, my, 150, '#FF8A7A', .3); a.ell(486, my, 40, 40, a.rad('#FFF4E4', '#FFC8B0', '#F08A7A', cx=.4, cy=.35)); a.ell(474, my + 8, 8, 6, '#D88A7C', opacity=.6); a.ell(500, my - 10, 6, 5, '#D88A7C', opacity=.6)
    for k in range(9): x = (R(k) * 900 + n * (1.2 + R(k, 1))) % 940 - 150; a.ell(x, 40 + R(k, 2) * 90 + down * .4, 90 + 60 * R(k, 3), 13 + 10 * R(k, 4), '#0A0C1C' if not flash else '#3A4068', opacity=.72)
    flash == 1 and bolt(a, 210, -10, 262, 190, 4, 4, '#C8D4FF')
    a.path(f'M-5 {262 + down * .6:.0f} ' + ' '.join(f'L{x} {262 + down * .6 - 34 * R(x, 5) - 24 * sin(x * .008):.0f}' for x in range(0, W + 30, 26)) + f' V{H + 200} H-5Z', '#0C0E1E')
    a.open(transform=f'translate(0 {down:.0f})'); wall = a.lin('#241C34', '#120C1C'); side = '#0C0814'
    # The building: two wings and a tower.
    for x, y, w, h in ((150, 166, 130, 130), (360, 166, 130, 130)):
        a.rect(x, y, w, h, wall); a.path(f'M{x - 8} {y} L{x + 12} {y - 34} H{x + w - 12} L{x + w + 8} {y}Z', side)
        for q in range(4):
            a.rect(x + 18 + q * 28, y - 52, 9, 24, side) if q in (0, 3) else None
            for r in range(3):
                lit = R(x + q, r) > .52; dead = lit and R(x + q, r + 9) > .7 and n % 11 < 2; a.rect(x + 12 + q * 29, y + 14 + r * 36, 17, 24, '#FFC468' if lit and not dead else '#0A0A16', 1); a.line(f'M{x + 20.5 + q * 29} {y + 14 + r * 36} v24 M{x + 12 + q * 29} {y + 25 + r * 36} h17', '#1A1020', 2)
                lit and not dead and a.glow(x + 20 + q * 29, y + 26 + r * 36, 26, '#FF9A3C', .22)
    a.path('M282 296 V108 L320 50 L358 108 V296Z', a.lin('#2C2240', '#140E20')); a.path('M274 112 L320 34 L366 112 L358 112 L320 52 L282 112Z', side); a.path('M326 296 V62 L358 108 V296Z', '#000000', opacity=.3)
    pulse = .75 + .25 * sin(n * .9); a.glow(320, 122, 62, '#FF2A3C', .5 * pulse); a.rect(313, 100, 14, 44, '#FF3B4C', 2); a.rect(298, 115, 44, 14, '#FF3B4C', 2); a.rect(316, 104, 8, 36, '#FFD0D0', 2); a.rect(302, 119, 36, 6, '#FFD0D0', 2)
    # Some of the sign has given up.
    a.rect(258, 184, 124, 26, '#0A0812', 3, stroke='#3A2C48', stroke_width=2)
    for k, c in enumerate('HOSPITAL'): on = 2 <= k <= 5 or n < 12 or n in (15, 16); a.text(272 + k * 13.8, 203, c, 17, '#FF5A64' if on else '#3A1822')
    a.glow(320, 197, 80, '#FF2A3C', .16)
    a.path('M296 296 V254 Q320 230 344 254 V296Z', '#FFD890'); a.line('M320 242 V296', '#8C4A1C', 3); a.glow(320, 276, 62, '#FFB04A', .55); a.path('M296 296 H344 L420 480 H220Z', a.lin(('#FFB04A', .5), ('#FF8A3C', .06)))
    a.rect(-10, 296, W + 20, 300, a.lin('#14101E', '#06040A'), opacity=.86); a.path('M298 296 H342 L450 420 H190Z', a.lin(('#FFC468', .62), ('#C8502C', .1)))
    for k in range(14): x, y = 190 + R(k, 7) * 260, 300 + R(k, 8) * 20; r = (n * 3 + k * 7) % 14; a.ell(x, y, r, r * .28, 'none', stroke='#FFD8A8', stroke_width=1, opacity=round(.6 * (1 - r / 14), 2))
    # You, under an umbrella.
    a.open(transform='translate(324 326) scale(.95)'); a.path('M-9 -12 H9 L8 2 H1.5 L0 -8 L-1.5 2 H-8Z', '#040208'); a.path('M-11 -48 Q0 -56 11 -48 L15 -10 H-15Z', '#07040C'); a.ell(0, -57, 7, 8, '#07040C'); a.line('M10 -44 L12 -80', '#040208', 2.4); a.path('M-26 -72 Q12 -112 48 -72 Q40 -78 30 -72 Q22 -79 12 -72 Q2 -79 -8 -72 Q-17 -79 -26 -72Z', '#0A0610'); a.line('M-26 -72 Q12 -112 48 -72', '#FF9A6A', 1.4, opacity=.7); a.line('M15 -10 L11 -48', '#FF9A6A', 1.2, opacity=.6)
    a.close(); a.close()
    im = over(canvas(), a); b = Art(W, H); g = down * 1.5
    for x, z in ((36, 1), (W - 36, -1)): b.rect(x - 20, 178 + g, 40, 260, '#050308'); b.path(f'M{x - 28} {180 + g} h56 l-12 -16 h-32Z', '#050308'); b.ell(x, 156 + g, 11, 11, '#050308'); [b.line(f'M{x + z * (30 + q * 16)} {330 + g} V{214 + g + q * 7}', '#050308', 4) for q in range(5)]; b.line(f'M{x} {240 + g} L{x + z * 100} {264 + g}', '#050308', 5)
    b.path(f'M-10 {60 + g * .8:.0f} Q50 {54 + g * .8:.0f} 96 {20 + g * .8:.0f} M30 {56 + g * .8:.0f} Q60 {76 + g * .8:.0f} 120 {70 + g * .8:.0f} M60 {44 + g * .8:.0f} Q70 {20 + g * .8:.0f} 66 {-10 + g * .8:.0f}', 'none', stroke='#050308', stroke_width=6, stroke_linecap='round')
    rain(b, n, 90, 34, '#A8B8E8', .5); rain(b, n, 26, 70, '#D8E0FF', .55, 20); over(im, b)
    return finish(closer(im, 1 + .34 * ease(part(v, .45, 1)), .5, .74), .8, 140)

# ---- The people are solid, and stand in a painted room.
Z = 1  # How many times the usual size to paint.
WOOD, STEEL = '#6E3F28', '#5E7078'
DESK = [box(-11, 11, 2.2, 2.5, z, z + 1.5, WOOD) for z in (2.4, 3.9, 5.4, 6.9)]
NEAR = [box(-6, 7, 2.2, 2.5, z, z + 1.5, WOOD) for z in (2.4, 3.9, 5.4, 6.9)]  # For close to: longer planks upset the shadows.
FONT = '/usr/share/fonts/TTF/DejaVuSerif-Bold.ttf'

def solid(im, ms, paint, eye, look, fov, key, **k):
    """Puts solid things into a picture."""
    im = im.convert('RGBA'); im.alpha_composite(render(ms, Camera(eye, look, fov, W * Z, H * Z), paint, key=key, **k)); return im

def things(paint, table, pictures={}):
    """Paints plain objects by their colour, pictures by name, and leaves people to `paint`."""
    def go(m, r, n, p):
        if m in table: return paint(m, r, n, p)
        if m in pictures: return pictures[m].at(r), np.zeros(len(r)), np.zeros(len(r))
        return np.tile(hexed(m), (len(r), 1)), np.zeros(len(r)) + .3, np.zeros(len(r))
    return go

def office(n, dawn=0, shift=0):
    """The room behind the desk: a wall, a window with the night in it, and a lamp."""
    a = Art(W, H); a.rect(0, 0, W, H, a.lin('#16323C', '#122630', '#0A161C')); x = 40 + shift
    a.rect(x, 16, 150, 160, a.lin('#0A1030', '#1C2450', '#3A2A50') if not dawn else a.lin('#141C48', '#4A2C58', '#A8485A')); a.open(clip_path=a.clip(f'M{x} 16 h150 v160 h-150Z')); rain(a, n, 40, 26, '#A8C0E8', .5, 40); a.close()
    a.rect(x + 150, 0, 500, H, '#122630', opacity=.0); [a.rect(x, 22 + q * 20, 150, 8, '#0C1E28', opacity=.85) for q in range(8)]; a.rect(x, 16, 150, 160, 'none', 2, stroke='#061014', stroke_width=9); a.line(f'M{x + 75} 16 v160', '#061014', 4)
    a.rect(-10, 182, W + 20, 8, '#0A1A20'); [a.line(f'M{q} 190 V{H}', '#0E2028', 3) for q in range(20, W, 64)]
    return a

def trace(kind, now, w=340, h=250):
    """The machine's screen: a flat line, or a jump every time a key goes down."""
    from PIL import ImageDraw
    im = Image.new('RGB', (w, h), '#04120E'); d = ImageDraw.Draw(im); [d.line([(q, 0), (q, h)], '#0A2A20') for q in range(0, w, 34)]; [d.line([(0, q), (w, q)], '#0A2A20') for q in range(0, h, 34)]
    def y(q):
        at = h * .42
        for b in kind: s = q - (w - (now - b) * 17); at -= 92 * max(0, 1 - abs(s) / 9) - 46 * max(0, 1 - abs(s - 17) / 9) if now >= b else 0
        return at
    p = [(q, y(q)) for q in range(0, w, 2)]; d.line(p, '#1C8C5C', 15); d.line(p, '#7CFFB2', 6); return im

def sign():
    from PIL import ImageDraw, ImageFont
    im = Image.new('RGB', (420, 190), '#F0E4C4'); d = ImageDraw.Draw(im); d.rectangle((8, 8, 411, 181), outline='#8C1426', width=6); [d.text((210, y), t, '#B0142A', ImageFont.truetype(FONT, 58), 'mm') for y, t in ((62, 'OUT OF'), (128, 'ORDER'))]; return im

def machine(screen, hung=None, x=3.3, y=2.5, z=3.0):
    """The box that takes your pulse. `hung` is how far the sign on it swings to one side."""
    ms = [box(x, x + 3.1, y, y + 3.3, z - 1.9, z, STEEL, .04), box(x + .22, x + 2.3, y + 1.15, y + 2.95, z - .05, z + .06, '#1C2830')] + [box(x + 2.55, x + 2.85, y + q, y + q + .3, z, z + .12, c, .05) for q, c in ((2.5, '#C8283A'), (1.95, '#D8A83A'), (1.4, '#4A6470'))] + [box(x + .3 + q * .5, x + .6 + q * .5, y + .5, y + .78, z, z + .12, '#2A3840', .05) for q in range(5)]
    v = np.array([(x + .32, y + 2.85, z + .08), (x + 2.2, y + 2.85, z + .08), (x + 2.2, y + 1.25, z + .08), (x + .32, y + 1.25, z + .08)]); ms.append(Mesh(v, v, np.array([[0, 2, 1], [0, 3, 2]]), 'screen')); pic = {'screen': Picture(screen, v[0], v[1] - v[0], v[3] - v[0])}
    if hung is not None:
        hook = np.array([x + 1.25, y + 3.3, z + .2]); turn = lambda a, b: hook + (a * cos(hung) + b * sin(hung), a * sin(hung) - b * cos(hung), 0); o, right, low = turn(-1.0, 1.9), turn(1.0, 1.9), turn(-1.0, 2.8); v = np.array([o, right, right + low - o, low]); ms.append(Mesh(v, v, np.array([[0, 2, 1], [0, 3, 2]]), 'sign')); pic['sign'] = Picture(sign(), o, right - o, low - o)
        t, f = tube([turn(-.9, 1.92), hook, turn(.9, 1.92)], .02, 6); ms.append(Mesh(t, t, f, '#2A1810'))
        t, f = tube([hook + (0, -.05, -.25), hook + (0, .06, .06)], .05, 6); ms.append(Mesh(t, t, f, '#D8DCE4'))
    return ms, pic

def monitor(n, hung=None, beats=(), v=0):
    """The machine by itself, close to. The cable goes to you."""
    m, pic = machine(trace(beats, n), hung, x=-1.55, y=2.5, z=3.0); t, f = tube([(-1.5, 2.95, 2.4), (-2.3, 2.7, 3.0), (-3.0, 2.58, 4.2), (-3.4, 2.56, 6.0), (-3.2, 2.56, 8.5)], .06, 8); hit = min((n - b for b in beats if n >= b), default=99)
    im = solid(over(canvas(), office(n, shift=-10)), m + DESK + [Mesh(t, t, f, '#1A1420')], things(None, {}, pic), (-1.1, 5.1, 12.6 - .7 * v), (.05, 4.1, 2.8), 26, (-.6, .6, .7), light='#D8CCC4', line=1, rim_power=.55); return im if hit > 8 else lamp(im, 290, 150, 250, .42 * (1 - hit / 9), '#7CFFB2')

def lamp(im, x, y, r, o=.5, c='#FFC878'):
    a = Art(W, H); a.glow(x, y, r, c, o); return over(im, a)

# ---- 2. The cut.
def finger(n, v, t):
    q = ease(part(v, .22, .5)); press = ease(part(v, .55, .72)) * (1 - .5 * ease(part(v, .85, 1))); a = Art(W, H); a.rect(0, 0, W, H, a.lin('#10222A', '#1C2A2C', '#2C1C14')); a.glow(130, 60, 330, '#FFB45A', .42)
    for k in range(9): a.ell(60 + R(k) * 560, 40 + R(k, 1) * 180, 10 + 16 * R(k, 2), 10 + 16 * R(k, 2), '#FFC878', opacity=round(.05 + .07 * R(k, 3), 2))
    m, p, b = you({'L': dict(where=(.35, 3.95 + .05 * sin(n * .13), 7.4), palm=(.1, .1, -1), along=(.1, 1, -.12), curl=(12 + 10 * press, 20 + 16 * press, 12 + 8 * press), index=(2 + 5 * press, 8 + 9 * press, 5 + 9 * press), thumb=.8 + .8 * press)}, cut=.4 + .6 * q + .35 * press)
    tip = b.at('finger2-3.L'); tip = np.array([-tip[0], tip[1], 11.5 - tip[2]]); im = solid(over(canvas(), a), m, p, (.1, 6.3, 12.2), tip * .62 + np.array([.28, 5.2, 7.3]) * .38, 17 - 6.5 * ease(v), (-.75, .5, .5), line=1.15, light='#D6C4C0', shadows=4000)
    return finish(im, .5, 185)

# ---- 3. The pulse: the doctor, the machine, the sign.
AWAY = {'L': dict(where=(1.75, 1.7, 2.3)), 'R': dict(where=(-1.75, 1.7, 2.3))}
def pulse(n, v, t):
    if n >= 20: im = monitor(n, None if n < 36 else .13 * cos((n - 36) * .75) * math.exp(-(n - 36) * .13), (), (n - 20) / 32); return finish(im, .5, 190)
    d = doctor(AWAY, head=(9, 27, 0), look=(.03, -.02), shut=n in (9, 10)); ms, p, table = both(d); m, pic = machine(trace((), n))
    im = solid(over(canvas(), office(n)), ms + m + DESK, things(p, table, pic), (.7, 7.7, 15.2 - n * .03), (1.2, 5.85, 2.4), 30, (-.6, .6, .7), light='#D8CCC4', line=.8, rim_power=.55); return finish(lamp(im, 60, 230, 210, .34), .5, 190)

# ---- 4. The keyboard: handed over, and then in front of you.
def keys(n, v, t):
    if n >= 17: return finish(lamp(solid(over(canvas(), office(n)), DESK + keyboard(0, 2.5, 5.0), things(None, {}), (-1.0 + (n - 17) * .02, 6.6, 9.6), (.05, 2.5, 4.9), 29, (-.6, .7, .35), light='#D8CCC4', line=1, rim_power=.3), 120, 60, 330, .3), .5, 190)
    z = 5.1; grip = lambda x: dict(where=(x * 2.05, 3.08, z - 1.75), palm=(x * .25, 1, .1), along=(-x * .06, -.22, 1), curl=(26, 34, 20), pole=(x * 1.1, -.5, -.4))
    d = doctor({'L': grip(1), 'R': grip(-1)}, head=(7, 0, 0), lean=9, shut=n in (8, 9)); ms, p, table = both(d); m, pic = machine(trace((), n), 0, x=4.0)
    im = solid(over(canvas(), office(n, shift=-14)), ms + m + DESK + keyboard(0, 2.5, z), things(p, table, pic), (0, 9.3, 15.4 - n * .03), (.45, 5.3, 2.9), 35, (-.6, .6, .7), light='#D8CCC4', line=.8, rim_power=.55); return finish(lamp(im, 60, 230, 210, .34), .5, 190)

# ---- 5. A key goes down, and the line jumps.
TAPS = (9, 22)
CURL, EYE, DIP = ((34, 44, 24), (6, 12, 6)), ((-2.0, 5.8, 7.7), (.62, 2.85, 5.3)), .3
def tip(b, y0, z0):
    """Where the skin of the pointing finger is lowest: that is what touches the key."""
    q = b.v[b.groups['body'].ravel()]; q = q[np.linalg.norm(q - b.at('finger2-3.R', 1), axis=1) < .3]; q = q[q[:, 1] < q[:, 1].min() + .03].mean(0); return np.array([-q[0], q[1] + y0, z0 - q[2]])
def press(n, v, t):
    if 12 <= n < 19 or n >= 25: return finish(monitor(n, 0, TAPS, v), .6, 180)
    tap = TAPS[n > 12]; row, i = (2, 7) if n < 12 else (3, 5); down = ease(part(n, tap - 2, tap)) * (1 - .4 * ease(part(n, tap + 1, tap + 3))); K = next(k for k in layout(.2, 5.2) if k[:2] == (row, i)); y0, z0 = .2, 10.4
    # The hand goes wherever it has to for that finger to be on that key.
    goal = np.array([(K[3] + K[4]) / 2, 2.8 + .26 * (1 - down) - .1 * down, K[5]]); where = np.array([.9, 3.4, 7.0])
    for _ in range(4): y = you({'R': dict(where=where, palm=(-.1, 1, -DIP), along=(-.2, -DIP, -1), curl=CURL[0], index=CURL[1], close=0, thumb=1.4)}, z0=z0, y0=y0); gap = goal - tip(y[2], y0, z0); where = where + gap
    assert np.abs(gap).max() < .03, gap  # Out of reach, if so.
    ms, p, table = both(y); return finish(lamp(solid(over(canvas(), office(n)), ms + NEAR + keyboard(.2, 2.5, 5.2, down=(row, i, down)), things(p, table), *EYE, 27, (-.6, .7, .35), light='#D8CCC4', line=1, rim_power=.4, centre=(.5, 2.7, 5.5), reach=17, shadows=2600), 120, 60, 330, .3), .5, 190)

# ---- 6. Sixteen pairs of eyes.
SPOTS = [(320, 262, .5), (196, 236, .7), (446, 240, .72), (92, 252, .62), (556, 248, .66), (262, 190, .78), (386, 186, .8), (138, 176, .78), (506, 176, .8), (44, 182, .66), (598, 186, .66), (218, 128, .74), (430, 126, .74), (92, 112, .66), (552, 110, .66)]
def eyes(a, x, y, s, c, wide, look, kind):
    """One pair, this far open."""
    if wide <= .02: return
    for z in (-1, 1):
        if kind == 'one' and z < 0: continue
        ex = x + (z * 17 * s if kind != 'one' else 0); a.glow(ex, y, 30 * s, c, .5 * wide); h = 9 * s * wide; w = 13 * s
        if kind == 'round': d = f'M{ex - w * .7:.1f} {y} a{w * .7:.1f} {h:.1f} 0 1 0 {w * 1.4:.1f} 0 a{w * .7:.1f} {h:.1f} 0 1 0 {-w * 1.4:.1f} 0Z'
        elif kind == 'slit': d = f'M{ex - z * w:.1f} {y + 5 * s:.1f} L{ex + z * w:.1f} {y - 5 * s - h * .3:.1f} Q{ex:.1f} {y + h * 1.1:.1f} {ex - z * w:.1f} {y + 5 * s:.1f}Z'
        else: d = f'M{ex - z * w:.1f} {y + 3 * s:.1f} Q{ex:.1f} {y - h * 1.5:.1f} {ex + z * w:.1f} {y - 4 * s:.1f} Q{ex:.1f} {y + h * 1.1:.1f} {ex - z * w:.1f} {y + 3 * s:.1f}Z'
        a.path(d, c); a.path(d, '#FFFFFF', opacity=.45, transform=f'translate({ex * .4:.1f} {y * .4:.1f}) scale(.6)'); wide > .5 and a.ell(ex + look * 3 * s, y + (h * .12 if kind == 'slit' else 0), 2.4 * s, 7 * s * wide, '#0A0206', clip_path=a.clip(d))
KINDS = dict(rat='round', needle='round', bypass='one', defibrillator='round', nosferatype='round', donor='slit', systolic='slit', tourniquet='slit')
SHAPES = dict(scab='M-26 -16 L-24 -44 L0 -52 L24 -44 L26 -16Z M2 -50 Q34 -78 44 -40 Q24 -52 6 -44Z', rat='M-50 -38 a20 20 0 1 0 34 -14Z M50 -38 a20 20 0 1 1 -34 -14Z', needle='M-54 -20 H54 L30 -28 V-62 H-30 V-28Z', systolic='M-24 40 L-62 -26 L-30 10Z M24 40 L62 -26 L30 10Z', tourniquet='M-30 0 L0 -76 L30 0Z',
    plasma='M-46 14 Q-54 -44 0 -52 Q54 -44 46 14 L28 14 V-20 H-28 V14Z', twins='M-16 -30 a16 16 0 1 1 -22 -10Z M16 -30 a16 16 0 1 0 22 -10Z', haemoglobin='M-24 -30 a24 20 0 1 1 48 0Z', aorta='M-28 -28 L-36 -66 L-16 -48 L0 -76 L16 -48 L36 -66 L28 -28Z', leucocyte='M-24 -30 L-30 -58 L-12 -44 L0 -68 L12 -44 L30 -58 L24 -30Z', defibrillator='M-44 -40 H44 V34 H-44Z M-60 -10 h16 v26 h-16Z M44 -10 h16 v26 h-16Z', nosferatype='M-24 -10 L-66 -44 L-30 16Z M24 -10 L66 -44 L30 16Z', bruise='M-70 170 Q-80 40 -40 34 H40 Q80 40 70 170Z', bypass='M-30 -14 Q0 -58 30 -14Z')
def sixteen(n, v, t):
    a = Art(W, H); last = ease(part(v, .56, .7)); grow = ease(part(v, .1, .8)); a.rect(0, 0, W, H, '#030105'); a.ell(320, 250, 560, 230, a.rad(('#C8142E', .2 + .5 * grow), ('#6A0A1C', .14 + .26 * grow), ('#000000', 0))); last and a.ell(320, 70, 420, 200, a.rad(('#C8102A', .42 * last), ('#3A0412', .2 * last), ('#000000', 0)))
    order = sorted(range(15), key=lambda k: R(k, 3))
    for k, (x, y, s) in sorted(enumerate(SPOTS), key=lambda p: p[1][1]):  # The ones at the back first.
        at = .03 + .42 * (order.index(k) / 15) ** .8; o = ease(part(v, at, at + .06)); shut = n in (int(R(k, 6) * 20) + 12, int(R(k, 6) * 20) + 13); o *= .08 if shut else 1; slug = STAFF[k]; c = AURA[slug] if isinstance(AURA[slug], str) else '#FF3B4C'; sway = 2.4 * sin(t * 2 * pi + k * 1.7)
        a.open(transform=f'translate({x + sway:.0f} {y:.0f}) scale({s})', opacity=.96); ink = ('#040106', '#070209', '#0B030C')[min(2, int((y < 200) + (y < 150)))]
        a.path('M-58 170 Q-60 44 -20 30 Q-34 -34 0 -37 Q34 -34 20 30 Q60 44 58 170Z', ink); SHAPES.get(slug) and a.path(SHAPES[slug], ink); a.close(); eyes(a, x + sway, y, s * 1.12, c, o, (320 - x) / 320, KINDS.get(slug, 'almond'))
    im = over(canvas(), a)
    if last:
        b = Art(W, H); y = 52; b.path(f'M320 -60 Q{190 - 20 * last:.0f} -10 {170} 130 Q240 84 320 84 Q400 84 470 130 Q450 -10 320 -60Z', '#0A0206', opacity=.0); eyes(b, 320, y, 3.3, '#FF2A3C', last, 0, 'slit'); [b.line(f'M{320 + z * (46 + k * 14)} {y + 12} v{(20 + 34 * R(k, z + 3)) * part(v, .68, .95):.0f}', '#E0142C', 4) for z in (-1, 1) for k in range(3)]; over(im, b)
    return finish(closer(im, 1.14 - .14 * ease(v), .5, .5), .9, 130)

# ---- 7. The list.
SICK = ['Snick', 'Scabbard', 'Black-and-Blue Lou', 'Ratsputin', 'Jabberwock', 'The Count of Monte Cruor', 'Torniquemada', 'Plasmadeus', 'Thrombo &amp; Thrombina', 'Mother of All Globins', 'Aortaxerxes', 'Skipocrates', 'Leucrezia', 'Joltaire', 'Nosferatype', 'O Negative']
def roll(n, v, t):
    go = ease(part(v, .08, .55)); a = Art(W, H); a.rect(0, 0, W, H, a.lin('#2A1C14', '#140C0A')); [a.line(f'M0 {y} Q{W / 2} {y + 9 * sin(y)} {W} {y}', '#1C110C', 3) for y in range(12, H, 34)]; a.open(transform=f'rotate(-1.4 320 160) translate(0 {46 - 432 * go:.0f})')
    a.rect(124, -20, 412, 690, '#000000', 2, opacity=.55); a.rect(114, -30, 412, 690, a.lin('#E8D6AC', '#D8C090', '#C4A874'), 2); [a.ell(130 + R(k) * 380, R(k, 1) * 640, 14 + 34 * R(k, 2), 10 + 26 * R(k, 3), '#A8844C', opacity=.16) for k in range(12)]
    say = lambda x, y, s, z, c='#2A1810', k='start', f='DejaVu Serif', o=1: a.b.append(f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" text-anchor="{k}" font-family="{f}" font-style="{"italic" if f == "Z003" else "normal"}" opacity="{o}">{s}</text>')
    say(320, 22, 'BLOOD GIVEN, WINTER 1897', 20, k='middle'); a.line('M140 34 H500', '#5A3C24', 2)
    for k, name in enumerate(SICK): y = 62 + k * 30; say(140, y, f'{k + 1}.', 16); say(174, y, name, 17); say(500, y, 'one pint', 14, '#6A4A30', 'end'); a.line(f'M136 {y + 8} H504', '#B0925C', 1)
    y = 62 + 16 * 30 + 24; a.line(f'M136 {y - 30} H504', '#5A3C24', 2.5); say(140, y, 'All from:', 18); a.line(f'M232 {y + 6} H500', '#5A3C24', 1.4); [a.line(f'M{250 + k * 23} {y + 1} q{4 + 5 * R(k)} {-20 - 8 * R(k, 1)} {9 + 3 * R(k, 2)} {-3 + 5 * R(k, 3)} t9 -2', '#1C1430', 2.2, opacity=.8) for k in range(9)]
    pts = [(240 + (q % 2) * (232 + 18 * R(q)) + 12 * R(q, 1), y - 19 + q * 1.05 + 5 * R(q, 2)) for q in range(24)]; a.line(poly(pts), '#0E0A14', 6.5); [a.ell(268 + 206 * R(k, 5), y - 10 + 24 * R(k, 6), 2 + 3 * R(k, 7), 2 + 2 * R(k, 8), '#0E0A14') for k in range(9)]; a.line(f'M300 {y - 4} l58 5 M392 {y + 3} l44 -5', '#3A281C', 2.4)
    a.close(); a.path(f'M0 0H{W}V{H}H0Z', a.rad(('#FFE0A0', .10), ('#000000', .06), ('#020202', .86), cx=.5, cy=.5, r=.72)); return finish(closer(over(canvas(), a), 1 + .75 * ease(part(v, .5, 1)), .56, .53), .3, 215)

# ---- 8. Before sunrise.
def warning(n, v, t):
    talk = (abs(sin(n * .95)) * 9 + 2) * (.08 < v < .42 or .56 < v < .86); a = Art(W, H); a.rect(0, 0, W, H, a.lin('#122A34', '#0A161C')); a.rect(396, -10, 210, 260, a.lin('#141C48', '#4A2C58', '#B84C58')); a.glow(500, 262, 190, '#FF7A5A', .3 + .25 * v); a.open(clip_path=a.clip('M396 -10 h210 v260 h-210Z')); rain(a, n, 34, 24, '#A8C0E8', .4, 40); a.close(); a.path('M396 250 V214 l34 -10 18 -26 14 26 40 8 22 -20 26 22 56 -6 V250Z', '#0A0A18'); a.rect(396, -10, 210, 260, 'none', 0, stroke='#061014', stroke_width=11); a.line('M501 -10 V250 M396 110 H606', '#061014', 7)
    d = doctor({}, head=(3 + 2 * sin(n * .22), -10 + 5 * sin(n * .1), 2), jaw=talk, lean=12 + 5 * ease(v), look=(-.02, 0), shut=n in (15, 16), brows=.05 if v > .5 else 0); im = solid(over(canvas(), a), d[0], d[1], (.9, 7.5, 12.6 - .9 * ease(v)), (.62, 7.35, 1.8), 16.5, (-.75, .05, .75), rim_colour='#FF7A5A', light='#D8C8C4')
    T = d[2].M['head']; at = Camera((.9, 7.5, 12.6 - .9 * ease(v)), (.62, 7.35, 1.8), 16.5, W, globals()["H"]).see(np.array([(T @ (x * .33 - .1, 7.95, 1.55, 1))[:3] for x in (1, -1)]))
    g = Art(W, H); glint = part(v, .44, .56); 0 < glint < 1 and [g.glow(x, y, 26 * sin(glint * pi), '#FFFFFF', .9) for x, y, _ in at]; return finish(over(im, g), .5, 190)

SHOTS = [(outside, 38), (finger, 34), (pulse, 52), (keys, 32), (press, 32), (sixteen, 42), (roll, 44), (warning, 44)]
STARTS = [sum(k for _, k in SHOTS[:i]) for i in range(len(SHOTS) + 1)]

def frame(n):
    i = max(k for k in range(len(SHOTS)) if STARTS[k] <= n); shot, long = SHOTS[i]; m = n - STARTS[i]; return shot(m, m / (long - 1), m / FPS % 1).convert('RGB')

if __name__ == '__main__':
    with ProcessPoolExecutor(os.cpu_count() // 2 or 1) as pool:
        if '--sheet' in sys.argv:
            q = list(pool.map(frame, range(0, STARTS[-1], 4))); o = Image.new('RGB', (6 * 324, (len(q) + 5) // 6 * 164)); [o.paste(im.resize((320, 160), Image.LANCZOS), (k % 6 * 324, k // 6 * 164)) for k, im in enumerate(q)]; o.save(sys.argv[sys.argv.index('--sheet') + 1]); sys.exit()
        film = [Image.open(f'{sys.argv[sys.argv.index("--from") + 1]}/{n:03d}.png').convert('RGB') for n in range(STARTS[-1])] if '--from' in sys.argv else list(pool.map(frame, range(STARTS[-1]), chunksize=1)); pngs = list(pool.map(png, film, [48] * len(film), chunksize=4))
    frames, colours = letters(film)
    with open('src/opening_data.blood', 'w') as out:
        out.write('/// Written by tools/paint/opening.py. Do not edit.\nnamespace bl00dtype.films\n\n/// The frame each shot of the opening starts on.\n')
        out.write(f'pub const SHOTS: [u64; {len(SHOTS)}] = {STARTS[:-1]}\n\npriv fn opening_pictures() -> Vec<str> {{\n    [' + ', '.join(f'"{d}"' for d in pngs) + '].to_vec()\n}\n\npriv fn opening_letters() -> Reel {\n    Reel { frames: [' + ', '.join(f'("{a}", "{b}")' for a, b in frames) + '].to_vec(), colours: [' + ', '.join('0x%06x' % c for c in colours) + '] }\n}\n')
    print(len(film), 'frames,', os.path.getsize('src/opening_data.blood') // 1024, 'KB')
    if '--mp4' in sys.argv: subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=1280:640:flags=lanczos', '-pix_fmt', 'yuv420p', '-r', '30', sys.argv[sys.argv.index('--mp4') + 1]], input=b''.join(im.tobytes() for im in film), check=True)
