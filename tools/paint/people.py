"""The cast, as people: a shape, a skin, hair, clothes and things to hold, for each. Paint goes by where a spot is on
the plain body, so it lands in the same place on everybody. The eyes there are at 7.28, the mouth at 6.61, the top at 8.49."""
import functools, subprocess
from PIL import ImageDraw, ImageFilter, ImageFont
from human import *

sin, cos, pi = math.sin, math.cos, math.pi
U = 'expression/units/caucasian/'
def body(sex='male', age='young', muscle='average', weight='average', race='caucasian', **more):
    m = {f'macrodetails/{race}-{sex}-{age}': 1, f'macrodetails/universal-{sex}-{age}-{muscle}muscle-{weight}weight': 1}; m.update({k.replace('__', '/').replace('_', '-'): v for k, v in more.items()}); return m
def pair(name, k): return {name.replace('*', 'l'): k, name.replace('*', 'r'): k}
SMILE = {U + 'mouth-corner-puller': 1}; GRIN = {U + 'mouth-corner-puller': 1, U + 'mouth-parling': .8}; SCOWL = {U + 'eyebrows-left-down': 1, U + 'eyebrows-right-down': 1, U + 'eye-left-slit': .4, U + 'eye-right-slit': .4}
SMIRK = {'mouth/mouth-angles-up': .6, U + 'eyebrows-left-down': .6, U + 'eyebrows-right-extern-up': 1, U + 'eye-left-slit': .4, U + 'eye-right-slit': .3}; FROWN = {U + 'mouth-depression': 1}; WIDE = {U + 'eye-left-opened-up': 1, U + 'eye-right-opened-up': 1, U + 'eyebrows-left-up': 1, U + 'eyebrows-right-up': 1}

# ---- Things to wear and hold. Points are (x, y, z), y up and z towards you.
def curve(*p, n=14):
    """A smooth line through these points."""
    p = np.array(p, float); q = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]]); out = []
    for k in range(1, len(q) - 2):
        a, b, c, d = q[k - 1:k + 3]
        for t in np.linspace(0, 1, n, endpoint=k == len(q) - 3): out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out)
def rope(pts, r0, r1=None, mat='hair', n=9, fat=0):
    """A lock of hair, a horn, a strap: from one thickness to another, fatter in the middle by `fat`."""
    c = curve(*pts); t = np.linspace(0, 1, len(c)); r = r0 + ((r0 if r1 is None else r1) - r0) * t + fat * np.sin(t * pi); v, f = tube(c, np.maximum(r, .003), n); return Mesh(v, v, f, mat)
def lathe(profile, at=(0, 0, 0), mat='#888888', n=40, turn=None, squash=(1, 1), wave=None):
    """Turned on a wheel: (radius, height) from bottom to top."""
    p = np.array(profile, float); th = np.linspace(0, 2 * pi, n, endpoint=False); r = p[:, None, 0] * (1 if wave is None else 1 + wave(th)[None]); v = np.stack([r * np.cos(th)[None] * squash[0], np.repeat(p[:, 1:2], n, 1), r * np.sin(th)[None] * squash[1]], 2).reshape(-1, 3); f = []
    for i in range(len(p) - 1):
        for j in range(n): a, b, c, d = i * n + j, i * n + (j + 1) % n, (i + 1) * n + j, (i + 1) * n + (j + 1) % n; f += [[a, c, d], [a, d, b]]
    w = v if turn is None else v @ turn.T; w = w + np.array(at); return Mesh(w, v, np.array(f), mat)
def ball(at, r, mat, turn=None, lump=None, n=18):
    r = np.broadcast_to(np.array(r, float), 3); th = np.linspace(0, 2 * pi, n * 2, endpoint=False); ph = np.linspace(.001, pi - .001, n); d = np.stack([np.sin(ph)[:, None] * np.cos(th), np.repeat(np.cos(ph)[:, None], n * 2, 1), np.sin(ph)[:, None] * np.sin(th)], 2).reshape(-1, 3); v = d * r * (1 if lump is None else (1 + lump(d))[:, None]); f = []
    for i in range(n - 1):
        for j in range(n * 2): a, b, c, e = i * n * 2 + j, i * n * 2 + (j + 1) % (n * 2), (i + 1) * n * 2 + j, (i + 1) * n * 2 + (j + 1) % (n * 2); f += [[a, b, e], [a, e, c]]
    w = v if turn is None else v @ turn.T; return Mesh(w + np.array(at), v, np.array(f), mat)
def ring(at, r, thick, mat, turn=None, n=44, squash=1.0):
    th = np.linspace(0, 2 * pi, n, endpoint=False); p = np.stack([r * np.cos(th), r * squash * np.sin(th), 0 * th], 1); v, f = tube(p if turn is None else p @ turn.T, thick, 8, True); v = v + np.array(at); return Mesh(v, v, f, mat)
def sheet(fn, mat, nu=26, nv=16):
    """Cloth: a place for every (u, v) from 0 to 1."""
    v = np.array([fn(u, w) for w in np.linspace(0, 1, nv) for u in np.linspace(0, 1, nu)], float); uv = np.array([(u, w, 0) for w in np.linspace(0, 1, nv) for u in np.linspace(0, 1, nu)]); f = [t for i in range(nv - 1) for j in range(nu - 1) for t in ([i * nu + j, i * nu + j + 1, (i + 1) * nu + j + 1], [i * nu + j, (i + 1) * nu + j + 1, (i + 1) * nu + j])]; return Mesh(v, uv, np.array(f), mat)

# How close together fingers lie round a thing, and how much each joint bends.
FINGERS = (1.25, (1.2, .7, .5))
# The colour of the fire behind each.
AURA = dict(clot='#FF2A3C', embolus='#8A4CFF', ivy='#2CE08A', nick='#FF4A5C', scab='#FF6A2A', bruise='#6A5CFF', rat='#3CFF9A', needle='#3CE8D0', systolic='#E0102C', tourniquet='#D0142A', plasma='#FFA62A', twins='#FF7A3C', haemoglobin='#FF6A1C', aorta='#FFC22E', bypass='#3CD8F0', leucocyte='#A45CFF', defibrillator='#FFE02A', nosferatype='#7A5CD8', donor='#FF1A2C', **{'b-neg': '#6A9CFF', 'o-pos': '#FF7A2A', 'a-neg': '#9CD0FF', 'ab-pos': '#FFE84A', 'b-pos': '#FF6A3C', 'ab-neg': '#8C7CFF', 'a-pos': '#E8CC8C'})

class Person:
    """Shaped, dressed and posed. `head` and `chest` put loose things where those have gone."""
    def __init__(s, look, t=0, pose=None):
        s.look, s.t, s.posed = look, t, pose is not None; s.b = b = Body(look['shape']); s.flat = base()[0]; s.ms = []; s.fires = []; s.grips = {}; e = b.rest[np.unique(b.groups['helper-l-eye'])]; s.eye = (e.min(0) + e.max(0)) / 2; h = b.rest[np.unique(b.groups['body'])]; s.scale = 1.0
        up = h[h[:, 1] > b.J['head'][0][1]]; s.top, s.wide = up[:, 1].max(), None; s.brow = s.eye[1]; w = h[np.abs(h[:, 1] - s.eye[1] - .35) < .15]; s.half = np.abs(w[:, 0]).max(); s.back, s.front = w[:, 2].min(), w[:, 2].max(); s.neck = b.J['neck01'][0]
        for side, x in (('L', 1), ('R', -1)):
            q = (look.get('hands') or {}).get(side) if pose is None else None
            if q and 'hold' in q: s.hold(side, x, **q)
            elif q: b.reach(side, q['where'], q.get('pole', (x * .9, -.9, -.5)), q.get('palm', (0, 0, -1)), q.get('along', (0, 1, 0))); b.relax(side, thumb=q.get('thumb', 1)); b.curl(side, q.get('curl', (18, 26, 16)), (3, 4, 5)); b.curl(side, q.get('index', q.get('curl', (18, 26, 16))), (2,))
            elif pose is None: b.bend(**{f'upperarm01_{side}': (0, 0, -x * 38)}); b.relax(side); b.curl(side, (14, 20, 12))
        turn = look.get('turn', (4, -14, 0)); w = 2.2 * sin(2 * pi * t); b.bend(head=(turn[0], turn[1] + w, turn[2] + w * .5), neck02=(0, turn[1] * .3, 0)); look.get('jaw') and b.bend(jaw=(look['jaw'], 0, 0)); pose and pose['move'](b)
        if pose: b.R['head'] = b.R['head'] * pose['head']
        b.pose()
    def hold(s, side, x, where, hold, lean=0, palm=None, along=None, pole=None, thumb=1.0):
        """Closes a hand round something this thick. `s.grips` then says where its middle is, and which way is up."""
        b = s.b; b.reach(side, where, pole or (x * .9, -.9, -.3), palm or (x, .1 + lean * x, .25), along or (-.3 * x, .12, 1)); b.relax(side, FINGERS[0]); before = dict(b.R)
        def closed(c):
            b.R = dict(before); b.curl(side, tuple(c * q for q in FINGERS[1])); b.solve(); a = b.at(f'finger2-1.{side}') - b.at(f'finger5-1.{side}'); a /= np.linalg.norm(a); q = np.array([b.at(f'finger{f}-{k}.{side}', e) for f in (2, 3, 4) for k, e in ((1, 0), (2, 0), (3, 0), (3, 1))]); m = q.mean(0); u = np.cross(a, (0, 0, 1.0)); u /= np.linalg.norm(u); v = np.cross(a, u); X = np.c_[(q - m) @ u, (q - m) @ v]; A = np.c_[2 * X, np.ones(len(X))]; g = np.linalg.lstsq(A, (X ** 2).sum(1), rcond=None)[0]; return m + u * g[0] + v * g[1], a * (1 if a[1] > 0 else -1), math.sqrt(max(0, g[2] + g[0] ** 2 + g[1] ** 2))
        lo, hi = 8., 88.
        for _ in range(12): c = (lo + hi) / 2; lo, hi = (c, hi) if closed(c)[2] > hold + .14 else (lo, c)
        at, up, _ = closed((lo + hi) / 2)
        # The thumb closes on the other side until it touches, and stays above the first finger.
        first = b.at(f'finger2-1.{side}'); away = lambda q: np.linalg.norm(np.cross(q - at, up)); aim = at + up * max(.12, (first - at) @ up + .2)
        for step in range(10):
            for k in (1, 2, 3):
                n = f'finger1-{k}.{side}'; a, tip = b.at(n), b.at(f'finger1-3.{side}', 1)
                if min(away(tip), away((tip + b.at(f'finger1-3.{side}')) / 2)) < hold + .17: break
                d, to = tip - a, aim - a; axis = np.cross(d, to); L = np.linalg.norm(axis)
                if L > 1e-6: P = b.M[b.parent[n]][:3, :3]; g = min(math.radians(4 * thumb), math.asin(min(1, L / np.linalg.norm(d) / np.linalg.norm(to)))); b.R[n] = P.T @ about(axis / L, g) @ P @ b.R.get(n, np.eye(3)); b.solve()
        s.grips[side] = (at, up)
    def held(s, side, *ms):
        """Things made round the origin, upright, put in the hand."""
        if side not in s.grips: return
        at, up = s.grips[side]; t = turn_to(np.array([0, 1.0, 0]), up)
        for m in ms: m.v = m.v @ t.T + at; m.n = normals(m.v, m.t); s.ms.append(m)
    def fix(s, bone, m):
        M = s.b.M[bone]; m.v = (np.c_[m.v, np.ones(len(m.v))] @ M.T)[:, :3]; m.n = normals(m.v, m.t); s.ms.append(m); return m
    def head(s, *ms): [s.fix('head', m) for m in ms]
    def chest(s, *ms): [s.fix('spine01', m) for m in ms]
    def hand(s, side, *ms): [s.fix(f'wrist.{side}', m) for m in ms]
    def grow(s, where, mat, puff, times=2):
        t = s.b.groups['body']; n = normals(s.b.v, t); w = where(s.flat); t = t[(w[t] > .02).any(1)]; v, r, n, t = finer(s.b.v, s.flat, n, t, times); w = where(r); t = t[(w[t] > .2).all(1)]; s.ms.append(Mesh(v, r, t, mat, lambda q: puff(q) * soft(where(q), .3, 1) - .012, n))
    def wear(s, group, mat, puff, where=None):
        t = s.b.groups[group]; v, r, n, t = finer(s.b.v, s.flat, normals(s.b.v, t), t)
        if where is not None: w = where(r); t = t[(w[t]).all(1)]
        s.ms.append(Mesh(v, r, t, mat, puff if callable(puff) else lambda q: np.zeros(len(q)) + puff, n))
    def build(s):
        g = s.b.groups; k = s.look; s.ms.insert(0, Mesh(s.b.v, s.flat, g['body'], 'skin'))
        for side in 'lr': s.ms.append(Mesh(s.b.v, s.flat, g[f'helper-{side}-eye'], 'eye'))
        for q in ('upper', 'lower'): s.ms.append(Mesh(s.b.v, s.flat, g[f'helper-{q}-teeth'], k.get('teeth', '#F6F0E6')))
        brow = k.get('brows'); brow and s.grow(lambda q: brows(q, *k.get('brow_shape', ())), 'brow', lambda q: .05 + .015 * np.sin(np.abs(q[:, 0]) * 55), 3); k['dress'](s); return s
    def paint(s, m, r, n, p):
        k = s.look; x, y, z = r.T
        if m.startswith('@'): a = PICTURES[m](s.t); h, w = a.shape[:2]; c = a[np.clip((y * h).astype(int), 0, h - 1), np.clip((x * w).astype(int), 0, w - 1)].astype(float); return c, np.zeros(len(r)) + .2, np.zeros(len(r))
        c = np.tile(hexed(m if m.startswith('#') else k.get('colours', {}).get(m, dict(skin=k['skin'], brow=k.get('brows') or '#201018', eye=k.get('white', '#F6F1EC')).get(m, '#888888'))), (len(r), 1)); g = np.zeros(len(r)) + (.3 if not m.startswith('#') else .8); e = np.zeros(len(r))
        if m == 'skin':
            f = y > 6; lip = k.get('lips'); warm = k.get('flush', '#D8405A'); a = (np.exp(-((np.abs(x) - .42) ** 2 + (y - 7.0) ** 2) / .03) * .3 + np.exp(-(x ** 2 + (y - 6.92) ** 2) / .02) * (z > 1.4) * .3) * f * k.get('blush', 1); c += (hexed(warm) - c) * a[:, None]
            if lip: q = (np.abs(x) < .29) & (np.abs(y - 6.608) < .098 * (1 - (np.abs(x) / .3) ** 2) ** .8) & (z > 1.3); c[q] = hexed(lip)
            c[(np.abs(x) < .3) & (np.abs(y - 6.65) < .19 - .4 * np.abs(x)) & (z < 1.475 - 1.3 * x * x) & (z > .4)] = hexed('#4A0C18'); lid = np.hypot((np.abs(x) - .308) / 1.5, y - 7.3); c = c * (1 - .28 * k.get('shadow', 1) * np.exp(-(lid / .13) ** 2))[:, None]
            nail = np.zeros(len(r), bool); far = np.abs(x) > 3; far.any() and nail.__setitem__(far, nails(FLAT, r[far])); c[nail] = hexed(k.get('nails', '#F0D0C8'))
        elif m == 'eye':
            d = np.hypot(np.abs(x) - .308 - np.sign(x) * k.get('gaze', (0, 0))[0], y - 7.284 - k.get('gaze', (0, 0))[1]); iris = hexed(k['iris']); c[d < .092] = iris * .8; c[d < .075] = np.minimum(255, iris * 1.15 + 20); pupil = np.abs(x - np.sign(x) * .308) < .014 if k.get('slit') else d < .036; c[pupil & (d < .08)] = hexed('#0C0610'); c[np.hypot(x - np.sign(x) * .308 + .03, y - 7.32) < .018] = 255; g += .5; e = np.maximum(e, np.abs(d - .092) < .008)
        elif m in ('hair', 'beard', 'brow'): c *= (1 - .16 * (np.sin(x * 40 + np.sin(y * 7) * 1.8 + z * 22) > .4))[:, None]; g += .25
        if m == 'void': return c, g * 0, e
        if m == 'top' and s.posed: low = y < .75; c[low] = hexed(k['legs']); belt = np.abs(y - .75) < .2; c[belt] = hexed('#241418'); c[belt & (np.abs(x) < .24) & (z > 0)] = hexed('#F0B83A'); e[:] = np.maximum(e, np.abs(np.abs(y - .75) - .2) < .02)
        f = k.get('paint'); 
        if f: f(m, x, y, z, c, e, s, p)
        return c, g, e
    def picture(s, w=512, h=512, look=None, eye=None, fov=None, **more):
        """From the chest up, unless told otherwise."""
        y = s.eye[1]; k = s.look; size = k.get('size', 5.0); cam = Camera(eye or (0, y - .1, 40), look or (k.get('aside', 0), y - size * .17 + k.get('rise', 0), 0), fov or math.degrees(2 * math.atan(size / 2 / 40)), w, h); o = dict(key=(-.6, .5, .75), rim_colour=k.get('rim', '#FF4A5C'), rim_power=.9, centre=(0, y - 1.5, 0), reach=9); o.update(k.get('light', {})); o.update(more); im = render(s.ms, cam, s.paint, **o)
        if s.fires: im = burning(im, [(cam.see((np.c_[p, np.ones(len(p))] @ s.b.M[b].T)[:, :3])[:, :2], c) for b, p, c in s.fires], w * .012 * 5 / size)
        glow = k.get('glow')
        if glow:
            at = np.array([(s.b.M['head'] @ np.append(s.eye * (x, 1, 1) + (0, 0, .2), 1))[:3] for x in (1, -1)]); im = lit(im, cam.see(at), glow, w * .02 * 5 / size * k.get('glare', 1))
        return im

FLAT = Body({})
def lit(im, spots, colour, r):
    """Eyes that shine."""
    a = np.asarray(im).astype(float); h, w = a.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]; c = hexed(colour)
    for x, y, *_ in spots: d = np.hypot((xx - x) / 1.5, yy - y) / r; q = (np.exp(-d * d) * .75 + np.exp(-d * .55) * .4)[..., None] * (a[..., 3:] > 40); a[..., :3] += (c - a[..., :3] * .25) * q
    return Image.fromarray(np.clip(a, 0, 255).astype('uint8'))
def burning(im, shapes, r):
    w, h = im.size; big = Image.new('RGBA', (w * 3, h * 3)); d = ImageDraw.Draw(big); [d.polygon([(x * 3, y * 3) for x, y in p], c) for p, c in shapes]; hot = big.resize((w, h), Image.LANCZOS); a = np.asarray(im).astype(float); solid = a[..., 3:] / 255
    for blur, o in ((r * 5, .9), (r * 1.6, .7)): g = np.asarray(hot.filter(ImageFilter.GaussianBlur(blur))).astype(float); a[..., :3] += g[..., :3] * (g[..., 3:] / 255) ** .6 * o * solid
    im = Image.fromarray(np.clip(a, 0, 255).astype('uint8')); im.alpha_composite(hot); return im
def brows(q, tilt=.16, thick=.05, y0=7.5):
    x, y, z = q.T; ax = np.abs(x); mid = y0 + tilt * (ax - .3) - .5 * (ax - .32) ** 2; w = thick * (1 - .7 * soft(ax, .3, .58)); return (1 - soft(np.abs(y - mid), w * .6, w * 1.3)) * (ax > .1) * (ax < .58) * (z > .8)
def scalp(front=8.0, side=.6, peak=0, wild=.04):
    """Where hair grows: how high it starts over the face, how far it comes down the side, and a widow's peak."""
    def f(q): x, y, z = q.T; line = front - side * soft(-z, -1.0, -.25) - side * 1.1 * soft(-z, -.35, .1) + .2 * np.minimum(np.abs(x), .5) - peak * np.exp(-(x / .2) ** 2) - wild * np.sin(x * 23); return soft(y, line, line + .17) * (y > 6.4) * (np.abs(x) < .95)
    return f
def shell(vol=.12, wave=.03, back=0): return lambda q: vol + wave * np.sin(q[:, 0] * 14 + q[:, 2] * 7) + back * soft(-q[:, 2], -.6, .3)
def coat(shirt, tie=None, deep=3.6, wide=.24, lapel=.4, edge=None):
    """Paints the front of a coat, open to `deep`, over a shirt."""
    def f(x, y, z, c, e):
        front = (z > .2) & (y > deep); v = np.abs(x) - (y - deep) * wide; c[front & (v < 0)] = hexed(shirt); tie and c.__setitem__(front & (np.abs(x) < .12 + .045 * (5.4 - y)) & (v < 0), hexed(tie)); np.maximum(e, front * (np.abs(v) < .025), out=e)
        if lapel: l = np.abs(v - lapel * soft(y, deep, deep + 1)) < (.018 if not edge else .05); l &= front & (y < 5.6); edge and c.__setitem__(l, hexed(edge)); edge or np.maximum(e, l, out=e)
        np.maximum(e, (z > .2) * (y <= deep) * (np.abs(x) < .02), out=e)
    return f
def fangs(s, long=.16, x=.12, r=.032): y, z = s.eye[1] - .67, s.eye[2]; s.head(*[rope([(k * x, y, z + .3), (k * x, y - long * .6, z + .32), (k * x * .97, y - long, z + .3)], r * 1.4, .004, '#FFFFFF', 8) for k in (1, -1)])
def glasses(s, mat, r=.25, lens=None, thick=.024, dz=.32):
    ex, ey, ez = s.eye; arms = [rope([(k * (ex + r), ey + .02, ez + dz - .05), (k * s.half, ey + .04, ez - .3), (k * s.half, ey, ez - .8)], .02, .02, mat, 6) for k in (1, -1)]; s.head(*[ring((k * (ex + .03), ey - .01, ez + dz), r, thick, mat, rot(y=k * 14)) for k in (1, -1)], rope([(-ex + r - .02, ey + .03, ez + dz + .02), (0, ey + .07, ez + dz + .06), (ex - r + .02, ey + .03, ez + dz + .02)], .02, .02, mat, 6), *arms)
    if lens: s.head(*[ball((k * (ex + .03), ey - .01, ez + dz), (r, r, .05), lens, rot(y=k * 14)) for k in (1, -1)])

def eased(v, at, to): return float(np.mean([np.interp(min(1, max(0, v + d)), at, to) for d in np.linspace(-.06, .06, 9) * min(1, 12 * v, 12 * (1 - v))]))
def ruffle(y, wide, high, z, mat='#FFFFFF', folds=9): return sheet(lambda u, v: ((u - .5) * wide * (.45 + .55 * v), y - v * high - .06 * abs(sin(u * folds)), z + .1 * v + .07 * v * sin(u * folds * 2) - .35 * (u - .5) ** 2), mat, 40, 6)
def curtain(s, length, flare=.25, wave=.05, open=.75, folds=16, mat='hair', lift=0, z=.42):
    """Long hair, hanging all the way round but for the face. `open` is how far the gap goes, 0 to pi."""
    e, h = s.eye, s.half
    def f(u, v): g = open + u * (2 * pi - 2 * open); a = min(1, v / .32); r = h * sin(a * pi / 2) ** .7 + .1 + flare * max(0, v - .3) + wave * sin(u * folds * pi) * v; top = s.top + .1 + lift; return (r * sin(g), top - (1 - cos(a * pi / 2)) * .95 - max(0, v - .32) / .68 * (length + .12 * sin(u * folds * 1.7)), z + r * 1.05 * cos(g) * (1 if cos(g) > 0 else 1.02))
    return sheet(f, mat, 90, 34)

def clouds(d): return .06 * np.sin(d[:, 0] * 7) * np.sin(d[:, 1] * 6 + 1) + .05 * np.sin(d[:, 2] * 9 + d[:, 0] * 4)
CAST = {}
def cast(slug, **k):
    def add(dress): CAST[slug] = dict(k, dress=dress); return dress
    return add

# ---- The Count.
def count_paint(m, x, y, z, c, e, s, p):
    if m == 'top': coat('#F4EEF2', deep=3.4, wide=.3, lapel=.3, edge='#8C1024')(x, y, z, c, e)
    if m == 'cape': c[z < 2] = hexed('#0C0408')
@cast('systolic', shape=body(weight='min', **{**SMIRK, 'chin__chin_prominent_incr': .5, 'nose__nose_hump_incr': .5, 'head__head_scale_vert_incr': .3}), skin='#D9CEDC', iris='#FF2A3C', glow='#FF2A3C', brows='#14080E', brow_shape=(.34, .055, 7.47), lips='#8C1830', colours=dict(hair='#17101C', top='#1A0A12', cape='#16060C'), slit=1, nails='#6A4A5C', shadow=1.8, blush=.2, paint=count_paint, turn=(5, -20, 4), size=5.3, hands={'L': dict(where=(1.7, 5.45, 2.1), hold=.2)})
def count(s):
    s.grow(scalp(8.16, .75, .34, 0), 'hair', lambda q: .09 + .07 * soft(-q[:, 2], -.9, 0), 2); s.wear('helper-tights', 'top', .08); fangs(s, .17); n = s.neck; x0 = 1.0
    # The collar stands up behind the head and falls to the shoulders.
    for mat, k in (('#0E0509', 0), ('#C8142C', -.05)): s.chest(sheet(lambda u, v: (lambda g, h: ((x0 + k + .75 * v ** .8) * sin(g) * (1 + .25 * v * abs(sin(g))), n[1] - .55 + h, .1 + k * -1 - .55 * cos(g) * (1 + .3 * v) + .75 * abs(sin(g)) ** 3 * (1 - v * .2)))((u - .5) * 4.3, v * (1.5 + 1.0 * abs(sin((u - .5) * 4.3)) ** 2)), mat, 40, 12))
    s.chest(ball((0, n[1] - .62, 1.35), (.17, .2, .1), '#FF2A44'), ring((0, n[1] - .62, 1.35), .19, .035, '#E8B84A')); s.chest(*[ruffle(n[1] - .8 - k * .26, .85 - k * .12, .36, 1.42 - k * .05, '#F6F0F4') for k in range(4)][::-1])
    s.held('L', lathe([(.27, -1.12), (.26, -1.09), (.04, -1.02), (.04, -.42), (.15, -.32)], mat='#E8F0F4', n=26), lathe([(.04, -.42), (.2, -.3), (.31, .0), (.33, .3)], mat='#C8102A', n=26), lathe([(.33, .3), (.3, .62), (.28, .62), (.31, .3), (0, .3)], mat='#F4F8FF', n=26))

# ---- Dr. Clot.
def clot_paint(m, x, y, z, c, e, s, p):
    if m == 'top': coat('#1C1420', '#C8142A', 3.6)(x, y, z, c, e)
    if m == 'skin': c *= (1 - .1 * (np.sin(x * 9) * np.sin(y * 8) * np.sin(z * 7) > .25))[:, None]
@cast('clot', shape=body(muscle='max', **{**GRIN, 'head__head_round': .6, 'chin__chin_width_incr': .4}), skin='#D22436', iris='#FFD0A0', brows='#6A0414', brow_shape=(.2, .07, 7.56), flush='#FF6A6A', lips='#8C0A1C', colours=dict(hair='#B8122A', top='#EEF0F4'), paint=clot_paint, turn=(3, 16, -5), nails='#F07A84')
def clot(s):
    s.wear('helper-tights', 'top', .09); e = s.eye; r = np.random.default_rng(4)
    for k in range(34): g, h = k * 2.4, .12 + .88 * (k / 34) ** .8; s.head(ball((s.half * .98 * cos(g) * math.sqrt(max(0, 1 - (h * .92) ** 2)), s.top - .98 + h * .98, .42 + .95 * sin(g) * math.sqrt(max(0, 1 - (h * .92) ** 2)) * (1 if sin(g) < 0 else .82)), .25 + .1 * r.random(), '#C4142C', n=10))
    s.head(*[sheet(lambda u, v: (k * (.06 + u * .52), e[1] + .15 - v * (.36 + .05 * sin(u * pi)) - .03 * u, e[2] + .36 - .22 * u ** 2), '#120A12', 10, 6) for k in (1, -1)], rope([(-.09, e[1] + .1, e[2] + .37), (0, e[1] + .13, e[2] + .4), (.09, e[1] + .1, e[2] + .37)], .025, .025, '#120A12'), *[rope([(k * .58, e[1] + .1, e[2] + .14), (k * s.half, e[1] + .1, e[2] - .4), (k * s.half, e[1] + .05, e[2] - .9)], .025, .025, '#120A12') for k in (1, -1)]); s.head(*[sheet(lambda u, v: (k * .3 + (u - .5) * .16 - v * .1, e[1] + .1 - v * .2, e[2] + .375 - .22 * ((abs(k * .3 + (u - .5) * .16 - v * .1) - .06) / .52) ** 2), '#5A5068', 4, 4) for k in (1, -1)])

# ---- Black-and-Blue Lou.
def lou_paint(m, x, y, z, c, e, s, p):
    if m != 'skin': return
    for bx, by, bz, r, col in ((-.36, 7.28, 1.3, .34, '#C8B83A'), (-.36, 7.24, 1.35, .2, '#2C1450'), (.5, 6.7, 1.2, .3, '#3C6AA8'), (1.1, 4.6, 1.2, .5, '#7A9A3A'), (-1.7, 4.4, .8, .55, '#28185C'), (.2, 3.4, 1.4, .5, '#28185C')): d = np.hypot(np.hypot(x - bx, y - by), z - bz) / r + .12 * np.sin(x * 19 + y * 13); q = 1 - soft(d, .7, 1.0); c += (hexed(col) - c) * (q * .75)[:, None]
@cast('bruise', shape=body(muscle='max', weight='max', **{**SCOWL, U + 'mouth-depression': .5, U + 'eye-right-closure': .55, 'chin__chin_width_incr': 1, 'head__head_square': .7, 'nose__nose_scale_horiz_incr': .8, 'neck__neck_scale_horiz_incr': .7}, **pair('ears/*-ear-shape-square', .6)), skin='#6A58B4', iris='#FFC83A', glow='#FFB02A', glare=.7, brows='#1C1038', brow_shape=(.4, .08, 7.46), lips='#3C2868', flush='#A83A7A', shadow=1.6, paint=lou_paint, turn=(10, 14, 6), size=6.6, rise=-.35, rim='#FF7A3C', hands={'L': dict(where=(1.7, 4.5, 3.3), palm=(-.7, 0, -.7), along=(-.2, .95, .2), curl=(70, 80, 50)), 'R': dict(where=(-2.15, 4.2, 2.8), palm=(.7, 0, -.7), along=(.2, .95, .2), curl=(70, 80, 50))})
def lou(s):
    s.grow(scalp(8.05, .5, 0, .0), 'hair', lambda q: .03 + 0 * q[:, 0]); y = s.eye[1] + .62
    s.head(sheet(lambda u, v: ((s.half + .06) * sin(u * 2 * pi), y - .16 + v * .34, .5 + 1.03 * cos(u * 2 * pi)), '#D8182E', 40, 4)); s.head(*[sheet(lambda u, v: (-s.half - u * 1.2, y + .12 - v * .32 - u * (k * .5) + .1 * sin(u * 7 + k), .1 - u * .4), '#B8101F', 14, 4) for k in (0, 1)])
    for side, x in (('L', 1), ('R', -1)): w = s.b.at(f'wrist.{side}'); f = s.b.at(f'finger3-1.{side}') - w; f /= np.linalg.norm(f); s.ms += [ball(w + f * .72 + (0, .05, .1), (.82, .92, .86), '#D8182E', lump=lambda d: .04 * np.sin(d[:, 1] * 6)), ball(w + f * .5 + (-x * .62, .12, .35), (.3, .5, .34), '#C01024', rot(z=x * 22)), lathe([(.5, -.45), (.56, -.2), (.54, .05)], w + f * .02, '#F0E8D8', 24)]
CAST['bruise']['colours'] = dict(hair='#2A1C50')

# ---- Plasmadeus.
def plasma_paint(m, x, y, z, c, e, s, p):
    if m == 'top': coat('#E8D48C', deep=2.6, wide=.3, lapel=.34, edge='#F0B83A')(x, y, z, c, e); [c.__setitem__((np.hypot(np.abs(x) - 1.02, y - q) < .09) & (z > .5), hexed('#FFD65A')) for q in (4.6, 4.0, 3.4, 2.8)]
@cast('plasma', shape=body(weight='min', **{**SMIRK, U + 'mouth-corner-puller': .7, 'nose__nose_point_up': .6, 'chin__chin_prominent_incr': .4, 'head__head_oval': .7}), skin='#F2D6C4', iris='#3CA8FF', glow='#7AD0FF', glare=.6, brows='#C8923A', brow_shape=(.3, .05, 7.55), lips='#D8506A', flush='#FF5A7A', blush=1.8, colours=dict(hair='#FFF0CC', top='#2438A8'), paint=plasma_paint, turn=(-4, -18, -6), size=5.2, rim='#FFC83A', hands={'R': dict(where=(-1.8, 5.05, 2.0), hold=.05, lean=.3)})
def plasmadeus(s):
    s.wear('helper-tights', 'top', .1); s.grow(scalp(8.02, .5, 0, .03), 'hair', lambda q: .2 + .16 * soft(q[:, 1], 7.9, 8.4) + .035 * np.sin(q[:, 0] * 26)); e = s.eye
    for k in (1, -1):
        for i in range(4): c = np.array([k * (s.half + .17), e[1] + .38 - i * .36, .45 + .04 * i]); s.head(lathe([(.02, -.33), (.16, -.31), (.2, 0), (.16, .31), (.02, .33)], c, 'hair', 20, rot(z=k * 78, y=k * 14), wave=lambda th: .06 * np.sin(th * 5)), ring(c + rot(z=k * 78, y=k * 14) @ np.array([0, .31, 0]) * -k * 0 + (k * .3, .04, .06), .1, .035, '#D8B878', rot(y=k * 74), 18))
    s.chest(*[ruffle(s.neck[1] - .3 - i * .3, 1.0 - .13 * i, .42, 1.3 + .02 * i) for i in range(4)][::-1])
    s.chest(*[lathe([(.02, .16), (.42, .1), (.5, 0), (.46, -.1)], (k * 1.75, s.neck[1] - .5, .15), '#F0B83A', 26, rot(z=-k * 24)) for k in (1, -1)], *[rope([(k * (1.45 + q * .11), s.neck[1] - .62 - q * .03, .55), (k * (1.5 + q * .12), s.neck[1] - 1.02 - q * .03, .62)], .045, .03, '#FFD65A', 6) for k in (1, -1) for q in range(6)])
    s.held('R', rope([(0, -.55, 0), (0, .4, 0), (0, 2.3, 0)], .05, .018, '#F8F0E0', 8), ball((0, -.6, 0), .12, '#8C4A2A'))

# ---- Skipocrates.
def skip_paint(m, x, y, z, c, e, s, p):
    if m == 'top': v = np.abs(x) - (y - 4.3) * .42; q = (z > .2) & (y > 4.3) & (v < 0); c[q] = hexed('#C8D8DC'); np.maximum(e, (np.abs(v) < .03) & (z > .2) & (y > 4.3), out=e)
    if m == 'mask': np.maximum(e, np.abs((y * 9) % 1 - .5) < .05, out=e); c *= (1 - .08 * ((y * 9) % 1 > .5))[:, None]
@cast('bypass', shape=body(weight='min', **{**SCOWL, 'head__head_rectangular': .5, 'nose__nose_hump_incr': .6}), skin='#D8C0B8', iris='#2AE0E8', glow='#4AF0FF', brows='#3A4A54', brow_shape=(.36, .055, 7.48), colours=dict(top='#1C8482', mask='#4AB8B4', cap='#1C7470', hair='#3A4A54'), shadow=1.7, paint=skip_paint, turn=(6, 20, -4), size=5.0, rim='#5AF0FF', hands={'R': dict(where=(-1.7, 5.15, 2.0), hold=.07, lean=.2)})
def skipocrates(s):
    s.wear('helper-tights', 'top', .1); s.grow(lambda q: soft(q[:, 1], 7.78 - .5 * soft(-q[:, 2], -.8, .1), 7.86 - .5 * soft(-q[:, 2], -.8, .1)), 'cap', lambda q: .1 + .05 * np.sin(q[:, 0] * 9 + q[:, 2] * 8)); s.grow(lambda q: (1 - soft(q[:, 1], 7.02 - .25 * np.abs(q[:, 0]), 7.06 - .25 * np.abs(q[:, 0]))) * soft(q[:, 1], 6.2, 6.26) * soft(q[:, 2], .55, .62), 'mask', lambda q: .07 + .05 * np.exp(-(q[:, 0] / .3) ** 2))
    e = s.eye; s.head(sheet(lambda u, v: ((s.half + .12) * sin(u * 2 * pi), e[1] + .74 + v * .13, .5 + 1.08 * cos(u * 2 * pi)), '#20303A', 40, 3)); c = (.12, e[1] + .98, 1.62); s.head(lathe([(.4, 0), (.42, .05), (.36, .08), (.09, .03), (.08, -.02)], c, '#DCE8F0', 34, rot(x=78)), ring((c[0], c[1], c[2] + .02), .41, .03, '#7A8C98', rot(x=-12))); s.head(*[rope([(k * .6, 6.98 + e[1] - 7.284, 1.15), (k * s.half, e[1] - .1, .7), (k * (s.half + .02), e[1] + .1, .4)], .02, .02, '#D8F0F0', 6) for k in (1, -1)])
    s.held('R', rope([(0, -.75, 0), (0, .62, 0)], .075, .065, '#8CA0AC'), sheet(lambda u, v: (.02 - .24 * v + (u - .5) * .26 * (1 - v ** 2), .6 + v * .95, 0), '#F4FAFF', 6, 10))

# ---- Mother of All Globins.
def mother_paint(m, x, y, z, c, e, s, p):
    if m == 'top': q = (z > .3) & (np.abs(x) < 1.0) & (y < 4.9); c[q] = hexed('#F6EAD8'); np.maximum(e, (z > .3) & (np.abs(np.abs(x) - 1.0) < .03) & (y < 4.9), out=e); np.maximum(e, (z > .3) & (np.abs(x) < 1.0) & (np.abs(y - 4.9) < .03), out=e)
@cast('haemoglobin', shape=body('female', weight='max', race='african', **{**SMILE, 'head__head_round': .5, U + 'eyebrows-left-extern-up': .6, U + 'eyebrows-right-extern-up': .6}), skin='#8E5232', iris='#FFA83A', glow='#FF9A2A', glare=.6, brows='#2A0C10', brow_shape=(.2, .045, 7.58), lips='#B81C34', flush='#D8384A', colours=dict(hair='#B8142A', top='#A81830'), paint=mother_paint, turn=(6, 14, 7), size=6.2, rise=-.1, rim='#FFA04A', hands={'R': dict(where=(-1.55, 4.0, 2.4), hold=.07, lean=.25)})
def mother(s):
    s.wear('helper-tights', 'top', .1); s.grow(scalp(7.98, .45, 0, .03), 'hair', shell(.13, .03)); e = s.eye
    # Four globins and a spare.
    for x, y, z, r in ((0, 1.55, .5, .72), (.98, 1.12, .35, .62), (-.98, 1.12, .35, .62), (1.32, .25, .1, .54), (-1.32, .25, .1, .54)): s.head(ball((x, e[1] + y, z), (r, r, r * .82), '#C8182E', lump=lambda d: -.34 * np.exp(-((d[:, 0] ** 2 + d[:, 1] ** 2) / .16)) * (d[:, 2] > 0) + .02 * np.sin(d[:, 1] * 9), n=22))
    s.head(*[ring((k * (s.half + .02), e[1] - .72, .42), .2, .045, '#FFC84A', rot(y=60)) for k in (1, -1)]); y = 3.55
    s.posed or s.ms.__iadd__([lathe([(.9, -1.3), (1.75, -.9), (2.0, -.1), (2.12, .0), (2.1, .1), (1.92, .08)], (.25, y, 3.2), '#4A4650', 50, squash=(1, .7)), lathe([(0, .0), (1.95, .0)], (.25, y + .02, 3.2), '#FF8A2A', 50, squash=(1, .7))] + [ball((.25 + 1.3 * sin(k * 2.1), y + .02, 3.2 + .8 * cos(k * 2.1)), (.2, .11, .18), c, n=10) for k, c in enumerate(('#FFC85A', '#E8482A', '#FFD88A', '#C8281A', '#FFB04A', '#7AB84A'))])
    s.held('R', rope([(0, 1.5, 0), (0, 0, 0), (0, -1.7, .1)], .07, .07, '#B0A8A0'))

# ---- Ivy Drip.
def ivy_paint(m, x, y, z, c, e, s, p):
    if m == 'top': q = (z > .2) & (np.abs(x) < .3 + .5 * soft(y, 4.6, 5.3)) & (y > 4.6); c[q] = hexed('#F0FAF2'); np.maximum(e, (z > .2) * (np.abs(x) < .018), out=e)
@cast('ivy', shape=body('female', weight='min', **{U + 'eye-left-slit': .5, U + 'eye-right-slit': .5, 'mouth__mouth_angles_up': .5, 'head__head_oval': .6, **pair('eyes/*-eye-scale-incr', .5)}), skin='#A8D8B0', iris='#2AE07A', glow='#5AFFA0', glare=.7, brows='#0C4A2C', brow_shape=(.24, .035, 7.55), lips='#2C8C5A', flush='#5AC88A', nails='#1C7A4A', colours=dict(hair='#128050', top='#D8F0DC'), paint=ivy_paint, turn=(6, -20, 8), size=5.2, rim='#7AFFB0')
def ivy(s):
    s.wear('helper-tights', 'top', .08); s.grow(scalp(8.0, .3, 0, .03), 'hair', shell(.13, .025)); e = s.eye; h = s.half
    s.head(curtain(s, 2.7, .5, .09, .82))
    s.head(*[rope([(.05, s.top + .02, 1.05), (.3, e[1] + .75, 1.6), (.72, e[1] + .3, 1.42), (.86, e[1] - .3, 1.15)], .16, .02, 'hair', 9, .05), rope([(-.02, s.top + .02, 1.05), (-.35, e[1] + .72, 1.58), (-.78, e[1] + .2, 1.35), (-.88, e[1] - .4, 1.1)], .16, .02, 'hair', 9, .05)])
    s.head(sheet(lambda u, v: ((u - .5) * (1.3 + .5 * v), s.top - .08 + v * .55 - .5 * (u - .5) ** 2 * 1.2, .95 - .5 * (u - .5) ** 2 - .12 * v), '#F6FFF8', 16, 5), sheet(lambda u, v: ((u - .5) * .3, s.top + .14 + (v - .5) * .1, .96), '#1CA05A', 3, 3), sheet(lambda u, v: ((u - .5) * .1, s.top + .14 + (v - .5) * .3, .97), '#1CA05A', 3, 3))
    for k in (1, -1):
        p = [(k * 1.0, s.neck[1] - .2, .9), (k * 1.6, s.neck[1] + .35, .7), (k * 1.45, e[1] - .2, .5), (k * 1.75, e[1] + .8, .4), (k * 1.5, e[1] + 1.35, .5)]; s.chest(rope(p, .06, .025, '#1C8C4A')); c = curve(*p)
        for i in range(8, len(c), 7): q = c[i]; o = 1 if i % 2 else -1; s.chest(ball(q + (o * .19, .08, .06), (.2, .1, .04), '#3CD87A', rot(z=o * 28), n=8))

# ---- Nosferatype.
def nos_paint(m, x, y, z, c, e, s, p):
    if m == 'top': np.maximum(e, (z > .2) * (np.abs(x) < .022), out=e); [c.__setitem__((np.hypot(x - .16, y - q) < .075) & (z > .4), hexed('#8C7A9C')) for q in (4.9, 4.4, 3.9, 3.4)]
    if m == 'skin': v = np.abs(np.sin(x * 11 + np.sin(y * 6) * 2)) < .06; c[(y > 7.85) & v] *= .8
@cast('nosferatype', shape=body(age='old', weight='min', muscle='min', **{**WIDE, 'nose__nose_hump_incr': 1, 'nose__nose_point_down': .7, 'head__head_scale_vert_incr': .8, 'cheek__l_cheek_volume_decr': .8, 'cheek__r_cheek_volume_decr': .8, U + 'eyebrows-left-up': 0, U + 'eyebrows-right-up': 0, U + 'eyebrows-left-down': .8, U + 'eyebrows-right-down': .8, **pair('ears/*-ear-shape-pointed', 1.7), **pair('ears/*-ear-scale-vert-incr', 2), **pair('ears/*-ear-scale-incr', 1), **pair('ears/*-ear-wing-incr', 1.2)}), skin='#B4AAC4', iris='#FFD83A', glow='#FFD02A', white='#FFF4B0', brows='#3A3048', brow_shape=(.3, .07, 7.5), lips='#6A4A6C', nails='#2C2038', flush='#8C6AA8', shadow=2.2, colours=dict(top='#17121F'), paint=nos_paint, turn=(10, 16, -7), size=5.6, slit=1, rim='#B48CFF', hands={'L': dict(where=(1.35, 4.1, 2.9), palm=(-.2, .1, 1), along=(-.35, .9, .25), curl=(4, 16, 10), thumb=.6), 'R': dict(where=(-1.6, 3.9, 2.7), palm=(.2, .1, 1), along=(.35, .9, .25), curl=(6, 18, 8), thumb=.6)})
def nosferatype(s):
    s.wear('helper-tights', 'top', .11); e = s.eye; s.head(*[rope([(k * .05, e[1] - .64, e[2] + .28), (k * .05, e[1] - .8, e[2] + .33), (k * .045, e[1] - .96, e[2] + .3)], .04, .004, '#FFFBEA', 8) for k in (1, -1)])
    s.chest(*[sheet(lambda u, v: (k * (.28 + .75 * u + .22 * v), s.neck[1] - .6 + .95 * v * (1 - .2 * u), 1.35 - 1.5 * u ** 1.3 - .05 * v), '#221A2E', 14, 8) for k in (1, -1)])
    for side in 'LR':
        for f in (1, 2, 3, 4, 5): a, b = s.b.at(f'finger{f}-3.{side}'), s.b.at(f'finger{f}-3.{side}', 1); d = (b - a) / np.linalg.norm(b - a); s.ms.append(rope([b - d * .06, b + d * .22, b + d * .46 - (0, 0, .06)], .055, .004, '#E8E0D0', 7))

# ---- Pictures that go on things: '@name' as a material.
PICTURES = {}
@functools.cache
def font(px): return ImageFont.truetype(subprocess.run(['fc-match', '-f', '%{file}', 'serif:bold'], capture_output=True, text=True).stdout, px)
def drawn(name, w, h, back):
    def add(f):
        @functools.cache
        def paint(t): im = Image.new('RGB', (w * 2, h * 2), back); f(ImageDraw.Draw(im), t); return np.asarray(im.resize((w, h), Image.LANCZOS))
        PICTURES[name] = paint; return f
    return add
def words(d, at, text, px, fill): d.text(at, text, fill, font(px), anchor='mm')

def hood(s, mat, inside='#0C0408', peak=.35, gape=.85, wide=1.0, tail=2.0):
    """A hood, open at the front, that spreads over the shoulders."""
    e, n, tall = s.eye, s.neck, s.top + peak
    def f(k): return lambda u, v: (lambda r, g: (r * wide * sin(g), tall - k - v * (tall - k - n[1] + 1.0), .36 + r * cos(g) * (1.12 if cos(g) > 0 else 1.0) - .25 * max(0, .15 - v) / .15))(float(np.interp(v, (0, .06, .2, .42, .62, .76, 1), (.02, .42, .86, 1.12, 1.12, 1.12, tail))) - k * .7, (lambda o: o + u * (2 * pi - 2 * o))(gape * float(np.interp(v, (0, .1, .2, .45, .66, .82, 1), (0, 0, .5, .95, .85, .35, .04)))))
    s.chest(*bigger(s, sheet(f(0), mat, 80, 44), sheet(f(.07), inside, 60, 30)))
def brim(s, crown, mat, band, r=1.75, r0=.92, dip=.1, y=.72):
    """A hat: `crown` is its outline above the brim."""
    at = (0, s.eye[1] + y, .42); t = rot(x=-6); s.head(lathe([(r0 - .1, -.02), (r, dip), (r + .02, dip + .05), (r0, .06)] + crown, at, mat, 48, t, (1, 1.12)), lathe([(r0 + .03, .05), (r0 + .015, .27)], at, band, 48, t, (1, 1.12)))
def bigger(s, *ms):
    """With a bigger head, a hood has to be bigger too."""
    if s.posed:
        for m in ms: o = np.array([0, s.neck[1] - .3, .3]); m.v = (m.v - o) * 1.34 + o
    return ms
def spikes(s, mat, count=26, long=.8, seed=1, low=.2):
    q = np.random.default_rng(seed); out = []
    for k in range(count):
        g, h = k * 2.4, low + (1 - low) * (k + .5) / count; w = math.sqrt(max(0, 1 - h * h)); d = np.array([w * cos(g), h, w * sin(g) * (1 if sin(g) < 0 else .55)]); a = np.array([d[0] * s.half * .85, s.top - .95 + h * .85, .42 + d[2] * .85]); L = long * (.75 + .5 * q.random()); out.append(rope([a, a + d * L * .5 + (0, .06, 0), a + d * L + (0, .1, 0)], .24, .004, mat, 8))
    s.head(*out)
def shade(o=.55, y0=8.6, y1=6.9): return lambda x, y, c: c.__imul__((1 - o * soft(y, y1, y0))[:, None])
def plate(at, r, mat, turn=None): return ball(at, r, mat, turn, n=20)

# ---- Embolthazar.
def wizard_paint(m, x, y, z, c, e, s, p):
    if m == 'top':
        q = np.random.default_rng(3)
        for _ in range(46): sx, sy = q.uniform(-3.2, 3.2), q.uniform(1.5, 5.4); a = np.arctan2(y - sy, x - sx); c[(np.hypot(x - sx, y - sy) < .11 * (1 + .55 * np.cos(a * 5))) & (z > -.2)] = hexed('#FFD65A')
    if m == 'hat': c[np.abs(y - .18) < .12] = hexed('#F0B83A')
@cast('embolus', shape=body(age='old', **{**SCOWL, 'nose__nose_hump_incr': .8, 'nose__nose_scale_vert_incr': .4}), skin='#A890D0', iris='#C89CFF', glow='#C89CFF', brows='#F6F2FF', brow_shape=(.3, .11, 7.5), flush='#8C4AB8', colours=dict(hair='#F0ECFA', beard='#F6F2FF', top='#4A2A9C', hat='#5A34B4'), shadow=1.7, paint=wizard_paint, turn=(7, 16, -4), size=6.4, rise=0.85, rim='#C89CFF', hands={'R': dict(where=(-1.95, 4.75, 2.1), hold=.09)})
def embolthazar(s):
    s.wear('helper-tights', 'top', .14); e = s.eye; brim(s, [(.86, .25), (.6, 1.0), (.3, 1.75), (.12, 2.2), (.02, 2.35)], 'hat', '#F0B83A', 1.7, .95, .02, .62); s.head(ball((0, e[1] + .82, 1.68), (.15, .19, .08), '#FF3A5C'))
    for k in range(-5, 6):
        x = k * .15; s.head(rope([(x * .95, e[1] - .72 - .05 * abs(k) * -.6, 1.62 - abs(k) * .075), (x * 1.5, e[1] - 1.35, 1.78 - abs(k) * .07), (x * 1.35 + .08 * sin(k), e[1] - 2.2, 1.8 - abs(k) * .05), (x * .6, e[1] - 3.2 + abs(k) * .16, 1.75)], .2, .02, 'beard', 9, .07))
    s.head(*[rope([(k * .02, e[1] - .52, 1.72), (k * .35, e[1] - .62, 1.68), (k * .72, e[1] - .98, 1.45), (k * .9, e[1] - 1.05, 1.35)], .1, .01, 'beard', 9, .05) for k in (1, -1)], *[rope([(k * s.half * .98, e[1] + .3, .7), (k * (s.half + .14), e[1] - .5, .8), (k * .85, e[1] - 1.5, 1.1)], .22, .05, 'hair', 9, .06) for k in (1, -1)])
    x, y, z = e; s.head(ring((x + .02, y - .01, z + .34), .26, .032, '#FFD65A', rot(y=12)), rope([(x + .28, y - .05, z + .3), (x + .5, y - .6, z + .1), (x + .42, y - 1.2, z + .35)], .015, .015, '#FFD65A', 6)); s.held('R', rope([(0, -4, 0), (0, 0, 0), (0, 1.5, 0)], .09, .08, '#6A3A1C'), ball((0, 1.82, 0), .36, '#C89CFF'), *[rope([(.07 * sin(g), 1.3, .07 * cos(g)), (.42 * sin(g), 1.6, .42 * cos(g)), (.36 * sin(g), 2.0, .36 * cos(g))], .05, .02, '#6A3A1C', 6) for g in (0, 2.1, 4.2)])

# ---- Scabbard. Rust, a slit, two eyes, and a plume.
def rust(x, y, z, seed=0): return np.sin(x * 5.1 + seed) * np.sin(y * 4.3 + seed * 2) * np.sin(z * 4.7 + 1) + .3 * np.sin(x * 17 + y * 13)
def scab_paint(m, x, y, z, c, e, s, p):
    if m in ('steel', 'helm'): q = rust(*(p.T if m == 'steel' else (x, y, z)), 2); c[q > .52] = hexed('#A8481E'); c[q > .66] = hexed('#6E2A12'); e[:] = np.maximum(e, np.abs(q - .52) < .035)
    if m == 'helm':
        ey = s.eye[1]; slit = (z > .7) & (np.abs(y - ey - .02) < .17) & (np.abs(x) < .84); bars = (z > .7) & (np.abs(y - ey + .72) < .3) & (np.abs((np.abs(x) * 5.6) % 1 - .5) < .2) & (np.abs(x) < .6); c[slit | bars] = hexed('#0A0406'); seam = (np.abs(y - ey - .4) < .018) | (np.abs(y - ey + .28) < .018) & (z > 0) | (np.abs(np.abs(x) - .9) < .02) & (z > 0); e[:] = np.maximum(e, seam & ~slit); rivet = (np.hypot((x * 3.4) % 1 - .5, (y - ey - .52) * 3.4) < .13) | (np.hypot((x * 3.4) % 1 - .5, (y - ey + 1.14) * 3.4) < .13); c[rivet & (z > 0)] = hexed('#D8DEEA')
@cast('scab', shape=body(muscle='max'), skin='#0A0406', iris='#FFB02A', white='#FF8A1A', glow='#FF8A1A', glare=1.3, colours=dict(steel='#8E98AC', helm='#A2ACC0', top='#2C2430'), paint=scab_paint, blush=0, turn=(4, 14, 0), size=6.9, rise=0.75, rim='#FF7A3C', hands={'L': dict(where=(.35, 3.55, 3.3), palm=(0, .3, 1), along=(-1, .15, .1), curl=(66, 76, 40), thumb=1.6), 'R': dict(where=(-.35, 3.25, 3.3), palm=(0, .3, 1), along=(1, .15, .1), curl=(66, 76, 40), thumb=1.6)})
def scabbard(s):
    s.wear('helper-tights', 'top', .07); e, n = s.eye, s.neck
    def helm(u, v):
        g = .0 + u * 2 * pi; y = float(np.interp(v, (0, .1, .3, .5, 1), (1.62, 1.5, 1.0, .3, -1.25))); r = float(np.interp(v, (0, .04, .1, .3, .5, 1), (.02, .4, .68, 1.06, 1.12, .92))); f = max(0, cos(g)); return (r * sin(g), e[1] + y, .4 + r * cos(g) * 1.12 + .2 * f ** 6 * v)
    h = sheet(helm, 'helm', 72, 48); h.rest = h.v.copy(); s.head(h)
    s.head(rope([(0, e[1] + .3, 1.76), (0, e[1] + 1.1, 1.52), (0, e[1] + 1.66, .5), (0, e[1] + 1.2, -.62)], .075, .075, '#D8A24A'), *[ball((k * 1.09, e[1] - .1, .45), (.1, .24, .24), '#D8A24A') for k in (1, -1)], rope([(-.86, e[1] + .22, 1.2), (0, e[1] + .26, 1.78), (.86, e[1] + .22, 1.2)], .05, .05, '#D8A24A', 8))
    for k in range(8): g = k / 7; s.head(rope([(.0, e[1] + 1.66 - .25 * g, .9 - .9 * g), (.1 + .05 * k, e[1] + 2.5 - .5 * g, .5 - .9 * g), (.5 + .12 * k, e[1] + 2.55 - 1.0 * g, -.2 - .7 * g), (.85 + .13 * k, e[1] + 1.75 - 1.5 * g - .1 * sin(6.283 * s.t + k * .4), -.6 - .6 * g)], .2, .015, ('#E8283C', '#C01428', '#FF5A5A')[k % 3], 8, .15))
    s.chest(lathe([(1.02, n[1] + .5), (1.12, n[1] + .28), (1.5, n[1] - .5), (1.86, n[1] - .75)], (0, 0, .25), 'steel', 40, squash=(1, .78)), plate((0, n[1] - 2.3, .3), (2.12, 2.3, 1.75), 'steel'))
    for side, x in (('L', 1), ('R', -1)):
        a, b, w = s.b.at(f'upperarm01.{side}'), s.b.at(f'lowerarm01.{side}'), s.b.at(f'wrist.{side}'); [s.ms.append(plate(a + (x * (.1 + .13 * k), .3 - .42 * k, .05), (.98 - .1 * k, .5, .92 - .06 * k), 'steel', rot(z=-x * (20 + 14 * k)))) for k in range(3)]; s.ms += [ball(b, (.56, .56, .56), 'steel'), rope([b, b * .5 + w * .5, w], .46, .42, 'steel', 14), ball(w + (s.b.at(f'finger3-1.{side}') - w) * .55, (.5, .42, .36), 'steel')]
    s.posed or s.ms.__iadd__([rope([(.0, 4.62, 3.75), (0, 3.4, 3.75), (0, -1, 3.75)], .12, .16, '#3A2030'), ball((0, 4.75, 3.75), .24, '#D8A24A'), rope([(-1.0, 2.75, 3.75), (0, 2.68, 3.8), (1.0, 2.75, 3.75)], .11, .11, '#D8A24A')])

# ---- Ratsputin.
def rat_paint(m, x, y, z, c, e, s, p):
    if m == 'skin': q = (y > 6.9) & (y < 7.02) & (np.abs(x) < .17) & (z > 1.58); c[q] = hexed('#E87A94'); f = np.sin(x * 60 + np.sin(y * 20) * 2) * np.sin(y * 34) > .72; c[f & (y > 6)] *= .82
    if m == 'eye': d = np.hypot(np.abs(x) - .308, y - 7.284); a = np.arctan2(y - 7.284, np.abs(x) - .308); c[(np.sin(a * 2 + d * 90 - s.t * 12.566) > .2) & (d < .1)] = hexed('#0A3A1C')
@cast('rat', shape=body(age='old', weight='min', **{**WIDE, U + 'eyebrows-left-up': 0, U + 'eyebrows-right-up': 0, U + 'eyebrows-left-down': .7, U + 'eyebrows-right-down': .7, 'nose__nose_scale_depth_incr': 1, 'nose__nose_point_up': .5, U + 'mouth-parling': .5}), skin='#A89CA6', iris='#3AF08A', glow='#3AF08A', glare=1.1, brows='#120A10', brow_shape=(.32, .08, 7.48), colours=dict(hair='#1E141C', beard='#1A1018', top='#1C1220'), nails='#5A4A50', shadow=2.2, flush='#8C5A74', paint=rat_paint, turn=(6, -15, 4), size=6.3, rise=0.05, rim='#5AFFA0', hands={'L': dict(where=(1.5, 4.3, 2.9), palm=(-.3, .1, 1), along=(-.3, 1, .1), curl=(10, 24, 14), thumb=.7)})
def ratsputin(s):
    s.wear('helper-tights', 'top', .13); e, h = s.eye, s.half; s.grow(scalp(8.1, .5, -.25, .03), 'hair', shell(.1, .03)); s.head(curtain(s, 2.2, .32, .1, .84, 22))
    for k in range(-5, 6): x = k * .15; s.head(rope([(x, e[1] - .84 + .07 * abs(k), 1.5 - abs(k) * .075), (x * 1.5, e[1] - 1.5, 1.6 - abs(k) * .06), (x * 1.1 + .1 * sin(k * 3), e[1] - 2.2, 1.6), (x * .5, e[1] - 3.0 + abs(k) * .13, 1.5)], .17, .01, 'beard', 8, .06))
    s.head(*[rope([(k * .06, e[1] - .47, 1.66), (k * .34, e[1] - .56, 1.58), (k * .62, e[1] - 1.0, 1.36)], .07, .01, 'beard', 8, .035) for k in (1, -1)])
    s.head(*[ball((k * (h + .22), e[1] + 1.22, .3), (.62, .66, .13), '#3A2C36', rot(y=-k * 14)) for k in (1, -1)], *[ball((k * (h + .22), e[1] + 1.2, .4), (.42, .46, .1), '#C85A7A', rot(y=-k * 14)) for k in (1, -1)])
    s.head(*[rope([(k * .16, e[1] - .4 - q * .035, 1.66), (k * .75, e[1] - .34 - q * .14, 1.75), (k * 1.4, e[1] - .3 - q * .26, 1.5)], .03, .012, '#F4F0F4', 5) for k in (1, -1) for q in (-1, 0, 1)], *[lathe([(.055, -.2), (.06, -.02), (.05, .06)], (k * .058, e[1] - .78, e[2] + .32), '#FFF6D8', 8, squash=(1, .5)) for k in (1, -1)]); cross = '#F0B83A'
    s.chest(rope([(-.95, s.neck[1] - .2, .9), (-.5, s.neck[1] - 1.4, 1.65), (0, s.neck[1] - 2.0, 1.8), (.5, s.neck[1] - 1.4, 1.65), (.95, s.neck[1] - .2, .9)], .04, .04, cross, 6), rope([(0, s.neck[1] - 1.9, 1.95), (0, s.neck[1] - 2.65, 1.95)], .075, .075, cross), rope([(-.27, s.neck[1] - 2.12, 1.95), (.27, s.neck[1] - 2.12, 1.95)], .075, .075, cross))

# ---- Jabberwock.
def bird_paint(m, x, y, z, c, e, s, p):
    if m == 'mask': q = np.abs(np.abs(x) - .02) < .012; e[:] = np.maximum(e, q * 1.0)
@cast('needle', shape=body(weight='min'), skin='#4A3A34', iris='#2AF0E0', glow='#3AFFF0', glare=1.5, colours=dict(hair='#120C10', mask='#5A3E30', top='#1A141C'), blush=0, turn=(6, 24, -3), size=5.7, rise=.35, rim='#5AF0FF', hands={'R': dict(where=(-1.75, 5.05, 2.4), hold=.2)})
def jabberwock(s):
    s.wear('helper-tights', 'top', .1); e, n = s.eye, s.neck; s.grow(lambda q: soft(q[:, 1], 6.1, 6.2), 'mask', lambda q: .06 + 0 * q[:, 0]); s.head(rope([(0, e[1] - .32, 1.15), (0, e[1] - .4, 1.8), (0, e[1] - .62, 2.5), (0, e[1] - 1.05, 3.1)], .46, .015, 'mask', 16)); s.head(*[ball((k * (.2 - .05 * q), e[1] - .28 - .1 * q, 1.85 + .3 * q), .035, '#E8B84A', n=8) for k in (1, -1) for q in range(4)])
    for k in (1, -1): s.head(ring((k * (e[0] + .06), e[1], 1.63), .27, .06, '#D8A24A', rot(y=k * 18)), ball((k * (e[0] + .06), e[1], 1.59), (.25, .25, .07), '#2AE8DC', rot(y=k * 18)))
    s.head(rope([(-s.half - .1, e[1] + .02, .5), (-.6, e[1] + .05, 1.42), (0, e[1] + .06, 1.6), (.6, e[1] + .05, 1.42), (s.half + .1, e[1] + .02, .5)], .06, .06, '#2A1A18')); brim(s, [(.88, .3), (.84, 1.2), (.9, 1.28), (.02, 1.32)], '#1E1822', '#C01C30', 2.0, .98, .1, .55); s.head(ring((0, e[1] + .8, 1.68), .15, .035, '#FFD65A', rot(z=45), 4))
    q = np.random.default_rng(2)
    for row in range(4):
        for k in range(17): g = -1.9 + k * .2375 + (row % 2) * .12; r = 1.05 + row * .36; y = n[1] - .02 - row * .34; a = np.array([r * 1.15 * sin(g), y, .2 + r * .85 * cos(g)]); d = np.array([sin(g) * .34, -.62, cos(g) * .28]); s.chest(rope([a, a + d * .6 + (0, .05, .08), a + d * 1.25], .15, .01, ('#17121C', '#241C2C', '#120E16')[(k + row) % 3], 7, .04))
    s.held('R', lathe([(.025, 1.75), (.025, 1.15), (.12, 1.05), (.2, .97)], mat='#E8F4F8', n=20), lathe([(.2, .97), (.2, -.1)], mat='#E0142C', n=20), lathe([(.2, -.1), (.2, -.62), (.36, -.62), (.36, -.7), (.05, -.7), (.05, -1.1), (.28, -1.1), (.28, -1.2), (.0, -1.2)], mat='#DCEAF0', n=20))

# ---- Torniquemada.
def inq_paint(m, x, y, z, c, e, s, p):
    if m == 'wrap': q = (y * 5.4 + np.sin(x * 2.4) * .8 + z * .4) % 1; e[:] = np.maximum(e, q < .09); c *= (1 - .22 * (q > .7))[:, None]
@cast('tourniquet', shape=body(age='old', weight='min', **SCOWL), skin='#6A5A5C', iris='#FF2A2A', glow='#FF2A2A', glare=1.2, colours=dict(wrap='#CFC0AC', top='#3A0A12', hood='#5A0E1A'), blush=0, shadow=2, paint=inq_paint, turn=(8, -12, 0), size=6.2, rise=0.3, rim='#FF3A3A', hands={'L': dict(where=(.8, 4.25, 3.2), palm=(-.2, 0, 1), along=(-.7, .7, .1), curl=(58, 66, 36), thumb=1.6), 'R': dict(where=(-.8, 3.95, 3.2), palm=(.2, 0, 1), along=(.7, .7, .1), curl=(58, 66, 36), thumb=1.6)})
def torniquemada(s):
    e, n = s.eye, s.neck; s.wear('helper-tights', 'top', .13); s.grow(lambda q: soft(q[:, 1], 6.0, 6.1) * (1 - np.exp(-((q[:, 1] - 7.29) / .15) ** 4) * (q[:, 2] > .9) * (np.abs(q[:, 0]) < .62)), 'wrap', lambda q: .06 + .02 * np.sin(q[:, 1] * 34 + np.sin(q[:, 0] * 2.4) * 5)); hood(s, 'hood', peak=.95, gape=.95)
    s.head(rope([(-.86, e[1] - .66, .7), (-.5, e[1] - .72, 1.45), (0, e[1] - .74, 1.72), (.5, e[1] - .72, 1.45), (.86, e[1] - .66, .7)], .1, .1, '#8C4A24'), ring((0, e[1] - .74, 1.84), .17, .04, '#FFC84A', rot(z=45), 4)); a, b = s.b.at('finger3-1.L'), s.b.at('finger3-1.R')
    s.posed or s.ms.__iadd__([rope([a + (1.2, -1.6, -.4), a + (.5, -.2, .1), a + (0, .1, .3), (a + b) / 2 + (0, .15, .4), b + (0, .05, .3), b + (-.6, -.3, .1), b + (-1.3, -1.6, -.4)], .13, .13, '#C8142C'), ball((a + b) / 2 + (0, .15, .42), (.2, .24, .2), '#FFC84A')]); s.chest(rope([(-.6, n[1] - .9, 1.55), (0, n[1] - 1.5, 1.8), (.6, n[1] - .9, 1.55)], .035, .035, '#F0B83A', 6))

# ---- Aortaxerxes.
def king_paint(m, x, y, z, c, e, s, p):
    if m == 'top':
        b = np.abs(y - 4.35) < .16; c[b | (np.abs(np.abs(x) - 2.6) < .12)] = hexed('#F0B83A'); d = np.hypot((np.arctan2(x, z + .4) * 5) % 1 - .5, (y - 4.35) * 2.4); c[b & (d < .28)] = hexed('#1C4AA8'); e[:] = np.maximum(e, (np.abs(np.abs(y - 4.35) - .16) < .018)); k = (y > 4.55) & (np.abs((y * 2.2 + np.abs((np.arctan2(x, z + .4) * 4) % 1 - .5)) % 1 - .5) < .05); c[k] = hexed('#C8902A')
@cast('aorta', shape=body(muscle='max', **{**SCOWL, 'nose__nose_hump_incr': .7, 'nose__nose_greek_incr': .5, 'chin__chin_width_incr': .5, 'head__head_rectangular': .5}), skin='#D8982E', iris='#FFF2C0', glow='#FFF0B0', glare=1.1, brows='#3A1408', brow_shape=(.3, .08, 7.48), lips='#8C3A1C', colours=dict(top='#7A1020', gold='#F0B83A', beard='#C8902A'), shadow=1.8, paint=king_paint, flush='#C8602A', turn=(-2, 12, 0), size=6.8, rise=0.95, rim='#FFD65A')
def aortaxerxes(s):
    e, n = s.eye, s.neck; s.wear('helper-tights', 'top', .1); s.grow(scalp(8.05, .4), '#3A1408', shell(.06, .0)); at = (0, e[1] + .56, .42)
    s.head(lathe([(.97, -.06), (1.03, 0), (1.06, .45), (1.0, .5), (.94, .42)], at, 'gold', 60, None, (1, 1.12), lambda th: .015 * np.sin(th * 20)), *[ball((x, e[1] + .8, .42 + 1.17 * math.sqrt(1 - (x / 1.05) ** 2)), (.13, .15, .08), c) for x, c in ((0, '#FF2A44'), (-.5, '#2AC87A'), (.5, '#2A7AFF'))])
    for x, l, b in ((-.62, 1.3, -.55), (-.28, 1.75, -.2), (.1, 1.95, .02), (.42, 1.6, .3), (.72, 1.2, .6)): t = np.array([x + b, e[1] + 1.0 + l, .5]); s.head(rope([(x, e[1] + .9, .55), (x + b * .15, e[1] + 1.0 + l * .5, .6), t], .21, .18, '#C8142C', 14), ring(t, .18, .05, '#F05A6A', rot(x=74, y=0)), ball(t, (.15, .04, .15), '#3A0410'))
    for r in range(8):
        for k in range(-3, 4): w = 1 - .06 * r; s.head(ring((k * .175 * w + (r % 2) * .05, e[1] - .98 - r * .21 + .035 * abs(k), 1.58 - .012 * k * k * 2 + .02 * r), .1, .045, 'beard' if (r + k) % 2 else 'gold', None, 14))
    s.head(*[ball((k * (s.half + .06), e[1] - .55, .45), (.1, .26, .1), 'gold') for k in (1, -1)]); s.chest(*[lathe([(.1, .3), (.8, .2), (1.0, -.05), (.9, -.25)], (k * 1.95, n[1] - .55, .1), 'gold', 34, rot(z=-k * 28), wave=lambda th: .04 * np.sin(th * 14)) for k in (1, -1)])

# ---- Leucrezia.
def queen_paint(m, x, y, z, c, e, s, p):
    if m == 'cell': q = (np.hypot(x - .3, y - .2) < .42) | (np.hypot(x + .3, y + .1) < .36); c[q & (z > 0)] = hexed('#7A4AC8')
    if m == 'top': e[:] = np.maximum(e, (z > .3) * (np.abs(np.abs(x) - .5 - .28 * np.maximum(0, y - 3.4)) < .02) * (y < 5.4)); c[(z > .3) & (np.abs(x) < .5 + .28 * np.maximum(0, y - 3.4)) & (y < 5.4)] = hexed('#B49CF0')
@cast('leucocyte', shape=body('female', weight='min', **{**SMIRK, 'head__head_oval': .7, 'nose__nose_scale_horiz_decr': .5, **pair('cheek/*-cheek-bones-incr', .6)}), skin='#EDE4FA', iris='#B45AFF', glow='#C87AFF', brows='#5A3A8C', brow_shape=(.36, .04, 7.53), lips='#D0184A', flush='#C87AE0', nails='#8C3AC8', colours=dict(hair='#CDBDF0', top='#5A2CB0', cell='#F4EEFF'), paint=queen_paint, turn=(-3, -17, 6), size=6.2, rise=0.65, rim='#D89CFF', hands={'L': dict(where=(1.55, 4.3, 2.9), palm=(-.4, .2, .9), along=(-.25, 1, .1), curl=(20, 30, 16), index=(6, 12, 8), thumb=.9)})
def leucrezia(s):
    s.wear('helper-tights', 'top', .08); e, n, h = s.eye, s.neck, s.half; s.grow(scalp(8.0, .35, .15, .01), 'hair', shell(.2, .03, .1))
    for k in (1, -1):
        c = curve((k * (h - .05), e[1] + .55, .6), (k * (h + .5), e[1] + .3, .75), (k * (h + .7), e[1] - .6, .85), (k * (h + .3), e[1] - 1.6, 1.2), (k * (h + .1), e[1] - 2.7, 1.5), n=3); s.head(*[ball(p, .29 - .008 * i, 'cell', rot(z=i * 70, y=k * 10), n=12) for i, p in enumerate(c)])
    s.head(lathe([(.62, 0), (.68, .03), (.76, .4), (.72, .42), (.66, .1)], (0, s.top + .0, .4), '#B48CF0', 48), *[lathe([(.17, 0), (.1, .45), (.01, .8)], (.7 * sin(g), s.top + .33, .4 + .7 * cos(g)), '#B48CF0', 10) for g in np.arange(7) * 2 * pi / 7], *[ball((.7 * sin(g), s.top + 1.2, .4 + .7 * cos(g)), .1, '#FFFFFF', n=10) for g in np.arange(7) * 2 * pi / 7], ball((0, s.top + .22, 1.14), (.1, .13, .06), '#FF2A5A'))
    s.chest(sheet(lambda u, v: (lambda g: ((.5 + v * .95) * sin(g), n[1] + .3 + .1 * v + .1 * sin(g * 17) * v, .28 + (.5 + v * .85) * cos(g)))((u - .5) * 2 * pi), '#FBF6FF', 180, 5))

# ---- Joltaire. A monitor for a head and somebody else's arms.
@drawn('@volt', 240, 200, '#04140E')
def volt(d, t):
    [d.line((0, y, 480, y), '#08261A', 2) for y in range(0, 400, 12)]; b = 1 - .12 * (sin(t * 12.566) > .6)
    for k in (1, -1): d.polygon([(240 + k * 40, 150), (240 + k * 190, 70), (240 + k * 170, 160), (240 + k * 90, 180)], (int(255 * b), int(226 * b), 60))
    p = [(40, 290)]; [p.append((40 + i * 25, 290 + (0 if i % 16 in (0, 1, 15) else (55 if i % 2 else -55) * (1 - abs(i - 8) / 12)))) for i in range(1, 17)]; d.line(p, '#0E7A4A', 26, 'curve'); d.line(p, '#7CFFC2', 12, 'curve')
@drawn('@clear', 240, 60, '#1C1014')
def clear(d, t): [d.rectangle((150 + k * 52, 30, 190 + k * 52, 90), '#FFD62A' if k < 1 + int(t * 6) else '#4A3A1A') for k in range(6)]; d.ellipse((40, 24, 112, 96), '#FF2A2A' if t < .5 else '#8C1414')
def volt_paint(m, x, y, z, c, e, s, p):
    if m == 'top': q = (z > .2) & (y < 5.2); e[:] = np.maximum(e, q * (np.abs(x) < .02)); k = ((x + y) * 1.6) % 1 < .5; b = (np.abs(y - 3.9) < .22); c[b & k] = hexed('#1C1418')
@cast('defibrillator', shape=body(muscle='max'), skin='#E0A884', iris='#FFE02A', colours=dict(top='#F0A81C', box='#C8881C'), paint=volt_paint, turn=(3, -13, 5), size=6.4, rise=.3, rim='#FFE85A', hands={'L': dict(where=(1.9, 4.5, 3.1), palm=(-.2, .1, .95), along=(-.45, .85, .2), curl=(70, 80, 44), thumb=1.7), 'R': dict(where=(-1.9, 4.5, 3.1), palm=(.2, .1, .95), along=(.45, .85, .2), curl=(70, 80, 44), thumb=1.7)})
def joltaire(s):
    s.wear('helper-tights', 'top', .1); e, n = s.eye, s.neck; s.ms = [m for m in s.ms if m.mat not in ('eye', '#F6F0E6')]; y0, y1, w = e[1] - 1.0, e[1] + 1.35, 1.25
    v = s.ms[0]; v.t = v.t[~(v.rest[v.t][:, :, 1].min(1) > 6.35)]
    def block(x0, x1, ya, yb, z0, z1, mat, r=.16):
        q = np.array([(sx, sy, sz) for sx in (x0, x1) for sy in (ya, yb) for sz in (z0, z1)], float); f = [[0, 1, 3], [0, 3, 2], [4, 6, 7], [4, 7, 5], [0, 4, 5], [0, 5, 1], [2, 3, 7], [2, 7, 6], [1, 5, 7], [1, 7, 3], [0, 2, 6], [0, 6, 4]]; t = np.array(f); vv = q[t].reshape(-1, 3); return Mesh(vv, vv, np.arange(36).reshape(12, 3), mat)
    flat = lambda x0, x1, ya, yb, z, m: sheet(lambda u, v: (x0 + u * (x1 - x0), yb + v * (ya - yb), z), m, 4, 4)
    s.head(block(-w, w, y0, y1, -.6, 1.3, 'box'), block(-w + .14, w - .14, y0 + .62, y1 - .14, 1.3, 1.36, '#241418'), flat(-w + .22, w - .22, y0 + .7, y1 - .22, 1.4, '@volt'), flat(-w + .2, w - .2, y0 + .1, y0 + .52, 1.36, '@clear'), rope([(-.5, y1, .3), (-.45, y1 + .38, .3), (.45, y1 + .38, .3), (.5, y1, .3)], .1, .1, '#3A2C30'), lathe([(.55, -.2), (.6, .1), (.5, .5)], (0, y0 - .5, .3), '#3A2C30', 30), *[block(k * w - .1, k * w + .1, y0 + .3, y1 - .4, -.2, .8, '#8C1A20') for k in (1, -1)])
    for side, x in (('L', 1), ('R', -1)): h = s.b.at(f'finger3-1.{side}'); s.ms += [block(h[0] - .52, h[0] + .52, h[1] - .1, h[1] + .16, h[2] - .2, h[2] + .45, '#8C1A20'), block(h[0] - .62, h[0] + .62, h[1] + .5, h[1] + .72, h[2] - .42, h[2] + .62, '#C8D4DC'), rope([h + (0, .1, .1), h + (0, .55, .1)], .2, .2, '#8C1A20'), rope([h + (0, -.3, .1), h + (x * .7, -1.2, -.2), (x * 1.5, 2.6, 1.6)], .08, .08, '#241418')]

# ---- O Negative. There is nobody in the hood.
@drawn('@bag', 300, 380, '#FBF1EA')
def bag(d, t):
    h = 420 + 8 * sin(6.283 * t); p = [(x, h + 9 * sin(x / 60 + 6.283 * t)) for x in range(0, 601, 20)]; d.polygon(p + [(600, 760), (0, 760)], '#C8102A'); d.line(p, '#FF5A6A', 10); d.polygon([(0, 640), (600, 600), (600, 760), (0, 760)], '#8C0A1C')
    d.rounded_rectangle((60, 70, 540, 400), 30, '#FFF9F0', '#2A0610', 9); words(d, (300, 225), 'O\u2212', 300, '#A80C20')
def donor_paint(m, x, y, z, c, e, s, p):
    gold, dark = hexed('#E8AE3A'), hexed('#4A0410')
    if m == 'hood':
        u = np.minimum(x, 1 - x); edge = .05 + .012 * (y < .6); band = (u < edge) & (y > .12); c[band] = dark; q = np.hypot((u - edge / 2) * 60, ((y * 26) % 1 - .5) * 1.6); c[band & (q < .55)] = gold; c[band & (q < .25)] = hexed('#FF3A4C'); e[:] = np.maximum(e, (np.abs(u - edge) < .004) & (y > .12)); hem = y > .955; c[hem] = gold; k = np.cos((x - .5) * 2 * pi * 15); c[(k < -.55) & ~band & ~hem & (y > .1)] *= .62; seam = np.abs(x - .5) < .004; e[:] = np.maximum(e, seam)
    if m == 'mantle':
        k = np.cos((x - .5) * 2 * pi * 13); c[k < -.45] *= .6; u = np.minimum(x, 1 - x); trim = u < .03; c[trim] = gold; e[:] = np.maximum(e, np.abs(u - .03) < .003); row = np.abs(y - .3) < .035; c[row] = dark; d = np.hypot((x * 44) % 1 - .5, (y - .3) * 13); c[row & (d < .33)] = gold; e[:] = np.maximum(e, np.abs(np.abs(y - .3) - .035) < .005)
    if m == 'halo': g = np.arctan2(y, x) * 24 / pi; n = (g % 1 < .16) | (np.abs(g % 1 - .58) < .05); c[n] *= .45
@cast('donor', shape=body(age='old', weight='min'), skin='#C8B4B8', iris='#FF1A2E', colours=dict(top='#5A0614', hood='#C01228', mantle='#98091E', halo='#FFC84A', void='#060104'), nails='#A80C20', blush=0, paint=donor_paint, turn=(6, 0, 0), size=6.9, rise=.5, rim='#FF5A3A', hands={'L': dict(where=(1.75, 3.75, 2.5), palm=(.1, -1, .25), along=(.5, .45, .75), curl=(16, 34, 24), thumb=.2), 'R': dict(where=(-1.75, 3.75, 2.5), palm=(-.1, -1, .25), along=(-.5, .45, .75), curl=(16, 34, 24), thumb=.2)})
def donor(s):
    s.wear('helper-tights', 'top', .1); e, n = s.eye, s.neck; s.ms = [m for m in s.ms if m.mat not in ('eye', '#F6F0E6')]; v = s.ms[0]; v.t = v.t[~(v.rest[v.t][:, :, 1].min(1) > 5.2)]; tall = s.top + .85
    def cowl(k):
        def f(u, v):
            o = eased(v, (0, .13, .24, .5, .74, .9, 1), (0, 0, .46, .72, .66, .3, .06)); g = o + u * (2 * pi - 2 * o); R = eased(v, (0, .05, .18, .4, .66, .82, 1), (.02, .46, 1.0, 1.42, 1.5, 1.52, 1.72)); fold = .05 * cos((u - .5) * 2 * pi * 15) * soft(np.float64(v), .2, .6) * (min(u, 1 - u) > .05); R += fold - k; return (R * sin(g), tall - k - v * (tall - n[1] + .45), .3 + R * cos(g) * (1.05 if cos(g) > 0 else .95))
        return f
    q = np.linspace(.12, 1, 24); lip = lambda side: [tuple(np.array(cowl(0)(side, w)) + (0, 0, .03)) for w in q]; s.chest(*bigger(s, sheet(cowl(0), 'hood', 150, 54), sheet(cowl(.1), 'void', 60, 30), ball((0, e[1] - .1, .3), (1.2, 1.7, .6), 'void'), *[rope(lip(side)[::3] + [lip(side)[-1]], .055, .055, '#FFC84A', 7) for side in (0, 1)]))
    def mantle(u, v): o = .16 + .32 * v; g = o + u * (2 * pi - 2 * o); R = eased(v, (0, .16, .4, 1), (1.05, 2.45, 2.95, 3.2)) + .07 * cos((u - .5) * 2 * pi * 13) * v ** .5; return (R * sin(g), n[1] - .1 - v * 4.6 + .25 * v * abs(sin(g)), .15 + R * .82 * cos(g))
    s.chest(sheet(mantle, 'mantle', 170, 40)); a = 2 * pi * s.t / 24; Y = e[1] + .28; at = (0, Y, -1.2)
    s.chest(ring(at, 2.36, .1, 'halo', None, 120), ring((0, Y, -1.15), 2.12, .045, '#E8203A', None, 90), ring((0, Y, -1.2), 2.56, .028, '#FFC84A', None, 90)); s.chest(*[rope([(2.44 * sin(a + k * pi / 12), Y + 2.44 * cos(a + k * pi / 12), -1.2), (L * sin(a + k * pi / 12), Y + L * cos(a + k * pi / 12), -1.2)], w, .004, '#FFD65A', 7) for k in range(24) for L, w in ((((3.15, .13) if k % 2 else (2.82, .085)),))])
    halo = s.ms[-27]; halo.rest = halo.v - np.array([0, Y, 0])
    for k in (1, -1):
        for i in range(7): x = 1.35 + i * .27; b0 = np.array([k * x, n[1] - 1.7, -.5]); b1 = np.array([k * (x + .3 + .1 * i), n[1] + (1.35, 1.0, 1.45, .75, 1.0, .35, .5)[i] - .05 * i, -.7]); s.chest(rope([b0, b0 * .5 + b1 * .5 + (-k * .1, 0, 0), b1], .2, .004, ('#D8142C', '#8C0A1C')[i % 2], 9, .03))
    b = np.array([0, 5.05, 2.75]); W, H = .72, 1.62; s.ms += [sheet(lambda u, v: b + np.array([(u - .5) * W * 2 * (.93 + .07 * sin(v * pi)), -v * H, .26 * sin(u * pi) ** .6 * sin(min(1, v + .1) * pi * .88) ** .5]), '@bag', 30, 26), ring(b + (0, .13, .05), .13, .035, '#FFC84A', None, 20), ball(b + (0, .42, .0), (.2, .24, .12), '#FFC84A'), ball(b + (0, .42, .1), (.11, .14, .08), '#E0142C'), rope([b + (.3, -H, .1), b + (.42, -H - .35, .1), b + (.95, -H + .1, -.1), b + (1.35, -H - .3, -.2)], .05, .05, '#D8142C', 8)]
    for side in 'LR':
        for f in (1, 2, 3, 4, 5): p0, p1 = s.b.at(f'finger{f}-3.{side}'), s.b.at(f'finger{f}-3.{side}', 1); d = (p1 - p0) / np.linalg.norm(p1 - p0); s.ms.append(rope([p1 - d * .08, p1 + d * .2, p1 + d * .42], .058, .004, '#B8102A', 7))
    pulse = 1 + .05 * sin(6.283 * s.t)
    for k in (1, -1):
        X = np.array([k * .46, e[1] - .02, 1.5]); almond = lambda w, h: np.array([X + (k * w * cos(g), h * sin(g) * abs(sin(g)) ** .7 + .26 * w * cos(g), 0) for g in np.linspace(0, 2 * pi, 40)]); fall = lambda w, L, y0=0: np.array([X + (k * -.02 + sx * w * (.75 + .25 * v) * (1 if v < .86 else (1 - v) / .14 * 1.0), y0 - .06 - v * L, .01) for sx, vs in ((-1, np.linspace(0, 1, 16)), (1, np.linspace(1, 0, 16))) for v in vs])
        L = 1.12 + .1 * sin(6.283 * s.t + k); s.fires += [('head', fall(.075, L), '#D8102A'), ('head', fall(.03, L * .8), '#FF5A6A'), ('head', almond(.36 * pulse, .17 * pulse), '#FF1A30'), ('head', almond(.17, .1), '#FFF4EE')]
        y = -L - .12 - .5 * ((s.t + (k > 0) * .5) % 1); s.fires.append(('head', np.array([X + (.055 * sin(g) * (1 - max(0, cos(g)) * .75), y + .1 * cos(g), .01) for g in np.linspace(0, 2 * pi, 24)]), '#FF2A3C'))

# ---- Snick. An envelope with somebody inside.
@drawn('@letter', 360, 250, '#F4E6C8')
def letter(d, t):
    ink = '#2A1018'; d.polygon([(0, 0), (720, 0), (360, 250)], '#E4CFA0'); d.line([(0, 0), (360, 250), (720, 0)], ink, 9); d.line([(0, 500), (250, 180)], '#C8B088', 5); d.line([(720, 500), (470, 180)], '#C8B088', 5)
    for k in (1, -1): d.polygon([(360 + k * 70, 250), (360 + k * 230, 170), (360 + k * 215, 262), (360 + k * 130, 290)], ink); x = 360 + k * 152; d.ellipse((x - 26, 214, x + 26, 266), '#FF2A3C'); d.ellipse((x - 9, 231, x + 9, 249), '#FFFFFF')
    d.chord((180, 230, 560, 470), 8, 172, ink); [d.polygon([(200 + i * 29, 366 + int(8 * sin(i / 11 * pi))), (229 + i * 29, 366 + int(8 * sin(i / 11 * pi))), (214 + i * 29, 400 + int(14 * sin(i / 11 * pi)))], '#FFFFFF') for i in range(11)]; d.ellipse((326, 200, 394, 268), '#C8102A'); d.ellipse((344, 218, 376, 250), '#F05A6A')
def snick_paint(m, x, y, z, c, e, s, p):
    if m == 'top': coat('#FFF8E8', '#C8102A', 3.6)(x, y, z, c, e); q = (np.abs(p[:, 0] * 1.4 + p[:, 1] * .2) % 1 < .06); c[q & (y < 5.6)] *= .9
@cast('nick', shape=body(weight='min'), skin='#EAD8C4', iris='#FF2A3C', colours=dict(top='#E4CFA0'), paint=snick_paint, turn=(4, 14, -9), size=5.7, rise=.15, rim='#FF4A5C', nails='#C8102A', hands={'R': dict(where=(-1.75, 4.85, 2.1), hold=.07, lean=.2), 'L': dict(where=(1.5, 4.0, 3.0), palm=(-.2, .2, 1), along=(-.5, .85, .1), curl=(14, 22, 14), thumb=.6)})
def snick(s):
    s.wear('helper-tights', 'top', .09); e = s.eye; s.ms = [m for m in s.ms if m.mat not in ('eye', '#F6F0E6')]; v = s.ms[0]; v.t = v.t[~(v.rest[v.t][:, :, 1].min(1) > 6.3)]; w, h = 1.62, 1.12; y = e[1] + .12
    s.head(sheet(lambda u, v: ((u - .5) * 2 * w, y + h - v * 2 * h, 1.1 + .1 * sin(u * pi)), '@letter', 20, 12), sheet(lambda u, v: ((u - .5) * 2 * w, y + h - v * 2 * h, .8 - .1 * sin(u * pi)), '#D8C294', 20, 12), *[rope([(x0 * w, y + y0 * h, .95), (x1 * w, y + y1 * h, .95)], .13, .13, '#E8D6AC', 8) for x0, y0, x1, y1 in ((-1, 1, 1, 1), (1, 1, 1, -1), (1, -1, -1, -1), (-1, -1, -1, 1))])
    s.held('R', rope([(0, -.65, 0), (0, .5, 0)], .08, .08, '#8C2A3A'), sheet(lambda u, v: ((u - .5) * .26 * (1 - v ** 3), .5 + v * 1.4, 0), '#EAF2F8', 5, 10))

# ---- Erasmus. Some of him has been rubbed out.
@cast('b-neg', shape=body(weight='min', **{**FROWN, U + 'eyebrows-left-inner-up': 1, U + 'eyebrows-right-inner-up': 1}), skin='#E6C2B4', iris='#3A7AFF', glow='#7AB4FF', glare=.5, brows='#A84A62', brow_shape=(-.1, .05, 7.56), colours=dict(hair='#F07A92', top='#2A3450'), paint=lambda m, x, y, z, c, e, s, p: m == 'top' and coat('#F4F0EA', '#4A6AC8', 3.9, .3)(x, y, z, c, e), turn=(6, 14, -7), size=5.1, rim='#7AB4FF', erased=1, hands={'R': dict(where=(-1.6, 4.85, 2.0), hold=.24, lean=.2)})
def erasmus(s):
    s.wear('helper-tights', 'top', .1); s.grow(scalp(7.98, .5, 0, .02), 'hair', lambda q: .2 + .1 * soft(q[:, 1], 7.9, 8.3) + .02 * np.sin(q[:, 0] * 12)); s.head(sheet(lambda u, v: ((s.half + .24) * sin(u * 2 * pi), s.eye[1] + .56 + v * .2, .45 + 1.2 * cos(u * 2 * pi)), '#2A5AE0', 40, 3)); glasses(s, '#E0A83A', .27)
    t = rot(y=45); s.held('R', *[lathe([(0, a), (.31, a), (.33, b), (0, b)], (0, 0, 0), c, 4, t, (1, .8)) for a, b, c in ((.45, 1.05, '#F07A92'), (.2, .45, '#F4F0EA'), (-.75, .2, '#2A5AE0'))])

# ---- Braggadocio.
def amb_paint(m, x, y, z, c, e, s, p):
    if m == 'top': coat('#1C2440', None, 4.4, .55, .42)(x, y, z, c, e); q = (np.abs(np.abs(x) - 1.18) < .15) & (y < 5.3) & (z > -.2) | (np.abs(y - 3.7) < .17) & (np.abs(x) > .3); c[q] = hexed('#F4FF9C')
@cast('o-pos', shape=body(muscle='max', race='african', **{**GRIN, U + 'eyebrows-right-extern-up': 1, 'chin__chin_width_incr': .8, 'chin__chin_cleft_incr': 1}), skin='#A8683A', iris='#FFB03A', brows='#C88A1C', brow_shape=(.3, .07, 7.6), lips='#A84A3A', colours=dict(hair='#F6B52A', top='#F0641C'), paint=amb_paint, turn=(-3, 17, 7), size=6.4, rise=0.6, rim='#5A9CFF', hands={'L': dict(where=(1.75, 4.75, 2.9), palm=(-.9, 0, .2), along=(-.1, .9, .5), curl=(74, 84, 46), thumb=-.9)})
def braggadocio(s):
    s.wear('helper-tights', 'top', .13); e, h = s.eye, s.half; s.grow(scalp(7.98, .75, 0, .01), 'hair', lambda q: .1 + .05 * np.sin(q[:, 0] * 18)); s.head(*[rope([(x * .62, e[1] + .82, 1.15 - .2 * x * x), (x * .8 + .05, e[1] + 1.32, 1.5), (x * .9 + .15, e[1] + 1.62, .95), (x + .1, e[1] + 1.3, .1)], .2, .05, 'hair', 9, .1) for x in np.linspace(-.9, .9, 15)])
    s.head(sheet(lambda u, v: ((u - .5) * 1.62, e[1] + .19 - v * .42 + .1 * v * (abs(u - .5) < .07), e[2] + .42 - 1.5 * (u - .5) ** 2), '#1A2A6A', 26, 6), sheet(lambda u, v: (.18 + u * .3 - v * .12, e[1] + .13 - v * .28, e[2] + .425 - 1.5 * ((.18 + u * .3 - v * .12) / 1.62) ** 2), '#FF9A5A', 5, 4), *[rope([(k * .78, e[1] + .06, e[2] + .06), (k * (h + .02), e[1] + .06, .7), (k * h, e[1], .2)], .04, .04, '#1A1420', 6) for k in (1, -1)])
    on = s.t % .5 < .25; s.head(lathe([(.42, 0), (.42, .1)], (.05, s.top + .8, .35), '#3A3444', 24), *[ball((.05 + k * .22, s.top + 1.02, .35), (.26, .24, .26), c) for k, c in ((-1, '#FF3A3A' if on else '#A81C24'), (1, '#1C4AC8' if on else '#4A9CFF'))]); s.chest(*[sheet(lambda u, v: (k * (.36 + .72 * u + .15 * v), s.neck[1] - .35 + .42 * v - .1 * u, 1.25 - 1.4 * u ** 1.4 + .12 * (1 - v)), '#D8501A', 12, 6) for k in (1, -1)])

# ---- Tremolo. Behind the door, with a torch.
def ghost_paint(m, x, y, z, c, e, s, p):
    if m == 'ball': d = np.hypot(x - .02, y); c[(z > 0) & (d < .1)] = hexed('#5A7CA8'); c[(z > 0) & (d < .05)] = hexed('#0C0610'); v = (np.abs(np.sin(np.arctan2(y, x) * 7 + d * 9)) < .09) & (d > .17); c[v] = hexed('#E0909C')
    if m == 'skin': d = np.hypot((np.abs(x) - .32) / 1.1, y - 7.28); c *= (1 - .55 * np.exp(-(d / .3) ** 4) * (z > .7))[:, None]; c *= (1 - .3 * np.exp(-((np.abs(x) - .62) ** 2 + (y - 6.85) ** 2) / .03) * (z > .4))[:, None]
@cast('a-neg', shape=body(weight='min', **{**WIDE, U + 'eyebrows-left-inner-up': 1, U + 'eyebrows-right-inner-up': 1, U + 'mouth-parling': 1.3, U + 'mouth-retraction': 1.4, U + 'mouth-open': .25, **pair('cheek/*-cheek-volume-decr', 1)}), skin='#D4DCE8', iris='#4A6A8C', brows='#4A5A74', jaw=3, paint=ghost_paint, brow_shape=(-.7, .045, 7.86), flush='#7A9CC8', colours=dict(top='#24344E', hood='#3A5478'), shadow=2, turn=(2, -10, 9), size=5.2, rise=.1, rim='#FFF0A0', light=dict(key=(.1, -.75, .65)), gaze=(.03, 0), hands={'L': dict(where=(1.15, 4.75, 2.1), hold=.17), 'R': dict(where=(-.75, 4.55, 2.6), palm=(.4, 0, .9), along=(.45, .9, 0), curl=(48, 60, 40), thumb=1.4)})
def tremolo(s):
    s.wear('helper-tights', 'top', .12); hood(s, 'hood', '#121A2A', .4, .95); s.held('L', lathe([(0, -.9), (.18, -.88), (.18, .4), (.32, .68), (.34, .86)], mat='#C8A03A', n=24), lathe([(0, .8), (.31, .85)], mat='#FFF8C8', n=24)); e = s.eye; s.ms = [m for m in s.ms if m.mat != 'eye']; s.head(*[ball((k * (e[0] + .03), e[1] + .02 + .012 * sin(s.t * 25 + k), 1.34), (.29, .3, .27), 'ball', n=26) for k in (1, -1)]); s.look = dict(s.look, colours=dict(s.look['colours'], ball='#FBFBF4')); s.head(*[ball((x, e[1] + y, 1.28 - .3 * abs(x)), (.05, .09, .04), '#8CD8FF', n=8) for x, y in ((-.62, .5), (.66, .28), (.5, .66))])

# ---- Epinephraim.
def adr_paint(m, x, y, z, c, e, s, p):
    if m == 'lens': d = np.hypot(x, y); a = np.arctan2(y, x); c[np.sin(d * 21 - a + s.t * 6.283) > .1] = hexed('#E8641C')
    if m == 'top': coat('#C8D8F0', None, 4.6, .3, 0)(x, y, z, c, e); b = (np.abs(x - 1.0 - .12 * np.sign(y - 4.35) + (y - 4.35) * .35) < .17) & (np.abs(y - 4.35) < .7) & (z > 0); c[b] = hexed('#FFE02A')
@cast('ab-pos', shape=body(weight='min', muscle='min', **{**GRIN, U + 'mouth-open': .5, U + 'mouth-parling': 1, 'mouth__mouth_scale_horiz_incr': 1, U + 'eyebrows-left-extern-up': 1, U + 'eyebrows-right-extern-up': 1}), jaw=9, skin='#F2C09A', iris='#FFB03A', brows='#C8501A', brow_shape=(.4, .07, 7.72), flush='#FF5A3A', blush=1.6, colours=dict(hair='#FF9A1C', top='#E6EEF8', lens='#FFF0B0'), paint=adr_paint, turn=(-4, 12, 14), size=5.6, rise=.3, rim='#FFE02A', hands={'L': dict(where=(1.65, 4.7, 2.7), palm=(-.2, .1, 1), along=(.1, 1, 0), curl=(6, 12, 8), thumb=.1), 'R': dict(where=(-1.65, 4.7, 2.7), palm=(.2, .1, 1), along=(-.1, 1, 0), curl=(6, 12, 8), thumb=.1)})
def epinephraim(s):
    s.wear('helper-tights', 'top', .1); s.grow(scalp(7.98, .5), 'hair', shell(.1)); spikes(s, 'hair', 34, 1.0, 4, .12); x, y, z = s.eye; s.head(sheet(lambda u, v: ((s.half + .1) * sin(u * 2 * pi), y + .6 + v * .16, .45 + 1.1 * cos(u * 2 * pi)), '#D81C34', 40, 3))
    for k in (1, -1): s.head(ring((k * (x + .06), y, z + .36), .32, .055, '#C8303A', rot(y=k * 12)), ball((k * (x + .06), y, z + .33), (.3, .3, .06), 'lens', rot(y=k * 12)))
    s.head(rope([(.08, y - .74, 1.42), (.14, y - .82, 1.72), (.2, y - 1.12, 1.78), (.24, y - 1.3, 1.7)], .12, .06, '#F05A7A', 10, .02))

# ---- Mortimer.
def brick_paint(m, x, y, z, c, e, s, p):
    if m in ('skin', 'brick'):
        px, py, pz = p.T if m == 'brick' else (x, y, z); row = np.floor(py * 3.6); a = (np.where(np.abs(px) > 1.02 if m == 'skin' else np.abs(pz) > 9, pz, px) * 1.9 + row * .5) % 1; b = (py * 3.6) % 1; q = np.sin(np.floor(px * 1.9 + row * .5) * 12.9 + row * 78.2) * .5 + .5; c *= (.84 + .3 * q)[:, None]; m1 = (a < .07) | (b < .12); keep = (py < 7.12) | (py > 7.45) | (np.abs(px) > .62) | (pz < .6) if m == 'skin' else True; c[m1 & keep] = hexed('#D8C4B0'); g = m1 & keep
        if m == 'skin': q = (np.abs(x) < .3) & (np.abs(y - 6.62) < .2) & (z < 1.475 - 1.3 * x * x) & (z > .4); c[q] = hexed('#FF9A2A')
@cast('b-pos', shape=body(muscle='max', weight='max', **{'head__head_square': 1, 'chin__chin_width_incr': 1, 'head__head_rectangular': .5, **SCOWL, U + 'mouth-parling': .6, 'nose__nose_scale_horiz_incr': .6}), skin='#B4482E', iris='#FFC83A', white='#FF9A2A', glow='#FFA02A', glare=1.1, teeth='#3A1C14', brows='#4A1C14', brow_shape=(.2, .1, 7.5), colours=dict(brick='#A83E28', top='#3A3440'), blush=0, shadow=1.2, paint=brick_paint, turn=(5, -13, 0), size=6.8, rise=.3, rim='#FFA04A', hands={'L': dict(where=(1.4, 3.6, 3.2), palm=(-.1, .3, 1), along=(-.9, .4, .1), curl=(74, 84, 46), thumb=1.6), 'R': dict(where=(-1.4, 3.9, 3.0), palm=(.1, .3, 1), along=(.9, .4, .1), curl=(6, 14, 8), thumb=.8)})
def mortimer(s):
    y = s.top; s.head(lathe([(1.12, -.18), (1.16, -.02), (.98, .02), (.92, .05)], (0, y, .42), '#4A4450', 4, rot(y=45), (1.2, 1.2)), lathe([(.75, 0), (.75, .75)], (0, y, .42), 'brick', 4, rot(y=45), (1, 1)), lathe([(.86, .72), (.9, .74), (.9, .9), (.6, .92), (.55, .6)], (0, y, .42), '#4A4450', 4, rot(y=45)), *[ball((.1 * sin(6.283 * s.t + k * 1.4) + .12 * k, y + 1.15 + k * .4, .4), .22 + .1 * k, '#B8AEB4', lump=clouds) for k in range(3)])
    s.wear('helper-tights', '#5A4A3A', .1, lambda q: (q[:, 1] < 4.3) & (np.abs(q[:, 0]) < 1.5) | (np.abs(np.abs(q[:, 0]) - 1.0) < .22) & (q[:, 1] < 5.6) & (np.abs(q[:, 0]) < 1.6))

# ---- Procrastina.
@drawn('@clock', 160, 160, '#FFF8E8')
def clock(d, t): [d.line((160 + 122 * sin(k * pi / 6), 160 - 122 * cos(k * pi / 6), 160 + 145 * sin(k * pi / 6), 160 - 145 * cos(k * pi / 6)), '#2A1C30', 9) for k in range(12)]; d.line((160, 160, 160 - 70, 160 - 40), '#2A1C30', 14); d.line((160, 160, 160 + 118 * sin(6.283 * t), 160 - 118 * cos(6.283 * t)), '#D8182E', 8); d.ellipse((146, 146, 174, 174), '#2A1C30')
@cast('ab-neg', shape=body('female', weight='min', **{U + 'eye-left-closure': .5, U + 'eye-right-closure': .5, U + 'eyebrows-left-inner-up': .8, U + 'eyebrows-right-inner-up': .8, 'mouth__mouth_angles_down': .6, U + 'mouth-part-later': .6, **pair('eyes/*-eye-bag-incr', 1)}), jaw=4, skin='#BCC4E8', iris='#5A8CFF', glow='#7A9CFF', glare=.35, brows='#2A3A74', brow_shape=(-.05, .04, 7.6), lips='#8C5A9C', flush='#7A6AC8', colours=dict(hair='#4664B8', top='#1E2A54'), shadow=2.4, paint=lambda m, x, y, z, c, e, s, p: m == 'top' and coat('#E8ECFA', None, 4.7, .5, 0)(x, y, z, c, e), turn=(8, 14, -14), size=5.6, rise=-.05, rim='#8CB4FF', hands={'L': dict(where=(1.5, 4.0, 2.0), hold=.33)})
def procrastina(s):
    s.wear('helper-tights', 'top', .09); s.grow(scalp(8.0, .3, 0, .02), 'hair', shell(.13, .02)); s.head(curtain(s, 2.4, .4, .12, .8, 20)); e, h = s.eye, s.half
    s.head(*[rope([(x * .1, s.top + .08, 1.0), (x * .5, e[1] + .82, 1.55), (x * .84, e[1] + .1, 1.36), (x * .9, e[1] - .9, 1.05)], .17, .02, 'hair', 9, .05) for x in (1, -1)]); s.head(sheet(lambda u, v: (lambda g: ((h + .2) * sin(g), e[1] + 1.02 - v * (.4 + .1 * abs(sin(u * 2 * pi))) + .1 * (1 - abs(2 * u - 1)), .42 + 1.24 * cos(g)))((u - .5) * 2.7), '#7A4AC8', 34, 6), *[rope([(x - .17, e[1] + .84, 1.68 - .1 * abs(x)), (x, e[1] + .77, 1.72 - .1 * abs(x)), (x + .17, e[1] + .84, 1.66 - .1 * abs(x))], .022, .022, '#F0E8FF', 6) for x in (-.36, .36)])
    s.held('L', lathe([(0, -.72), (.3, -.72), (.39, .62)], mat='#F6F2EA', n=26), lathe([(.43, .62), (.44, .7), (.37, .78), (0, .78)], mat='#3A2430', n=26), lathe([(.325, -.42), (.37, .2)], mat='#A8683A', n=26), *[rope([(.1 * k, .85, 0), (.1 * k + .1 * sin(6.283 * s.t + k), 1.2, 0), (.1 * k - .1 * sin(6.283 * s.t + k), 1.6, 0)], .03, .005, '#C8D4F0', 6) for k in (-1, 1)])
    c = np.array([-1.15, 3.75, 2.4]); s.ms += [sheet(lambda u, v: c + np.array([(u - .5) * 1.2 , (.5 - v) * 1.2, 0]), '@clock', 24, 24), ring(c, .62, .09, '#E0A83A'), rope([c + (0, .65, 0), (-.75, 5.3, 1.5), (-.4, 5.9, 1.0)], .035, .035, '#E0A83A', 6)]; m = s.ms[-3]; q = m.v[m.t].mean(1) - c; m.t = m.t[np.hypot(q[:, 0], q[:, 1]) < .6]

# ---- Beigemoth.
@drawn('@badge', 200, 110, '#FBF4E4')
def badge(d, t): d.rectangle((0, 0, 400, 60), '#C8142C'); words(d, (200, 135), 'NORMAL', 82, '#3A2A1C')
@cast('a-pos', shape=body(weight='max', age='old', **{'head__head_fat_incr': 1, 'head__head_square': .5, 'mouth__mouth_angles_down': .3, U + 'eye-left-slit': .4, U + 'eye-right-slit': .4}), skin='#C8AE82', iris='#6A5A34', glow='#FFF0B0', glare=.4, brows='#6A542E', brow_shape=(0, .07, 7.56), colours=dict(hair='#8C7040', top='#A08C62'), flush='#B87A5A', paint=lambda m, x, y, z, c, e, s, p: m == 'top' and coat('#F0E4C8', '#7A6640', 3.7, .24)(x, y, z, c, e), turn=(5, -12, 0), size=6.3, rise=.25, rim='#FFE8B0', hands={'L': dict(where=(.7, 2.95, 3.4), palm=(0, .4, 1), along=(-.95, .3, .1), curl=(24, 34, 20), thumb=1), 'R': dict(where=(-.7, 2.8, 3.2), palm=(0, .4, 1), along=(.95, .3, .1), curl=(24, 34, 20), thumb=1)})
def beigemoth(s):
    s.wear('helper-tights', 'top', .1); e, h, n = s.eye, s.half, s.neck; s.grow(lambda q: scalp(7.95, .5)(q) * (1 - soft(q[:, 1], 8.05, 8.2)), 'hair', shell(.07)); s.head(*[rope([(-.85 + k * .02, s.top - .4, .7 - k * .1), (-.3, s.top + .02 + .02 * k, .95 - k * .12), (.5, s.top - .04, .85 - k * .14), (.85, s.top - .45, .6)], .05, .02, 'hair', 6) for k in range(6)])
    s.head(*[rope([(k * (h - .1), e[1] + .75, .4), (k * (h + .45), e[1] + .85, .45), (k * (h + .8), e[1] + 1.25, .55), (k * (h + .75), e[1] + 1.8, .65)], .27, .015, '#F0E4C8', 12) for k in (1, -1)], lathe([(.3, -.22), (.36, .05), (.34, .16), (.0, .17)], (0, e[1] - .33, 1.68), '#D8B08A', 26, rot(x=84), (1.15, .85)), *[ball((k * .15, e[1] - .32, 1.86), (.07, .1, .04), '#4A2A1C', n=10) for k in (1, -1)], *[rope([(k * .42, e[1] - .85, 1.4), (k * .5, e[1] - .72, 1.6), (k * .48, e[1] - .45, 1.62)], .09, .008, '#FFFBEA', 9) for k in (1, -1)]); glasses(s, '#4A3A20', .3, None, .035, .38)
    s.chest(sheet(lambda u, v: (.75 + u * 1.05, n[1] - 1.35 - v * .58, 1.95 - .3 * u), '@badge', 8, 5))

# ---- Thrombo and Thrombina.
def doll_paint(m, x, y, z, c, e, s, p):
    if m == 'skin': d = np.hypot((np.abs(x) - .308) / 1.15, y - 7.28); c[(d < .25) & (z > .8)] = hexed('#2A1420'); w = (np.abs(y - 6.62 - .55 * x * x) < .02) & (np.abs(x) < .55) & (z > .8) | (np.abs((np.abs(x) * 8.5) % 1 - .5) < .1) & (np.abs(y - 6.62 - .55 * x * x) < .09) & (np.abs(x) < .56) & (z > .8); c[w] = hexed('#2A1018')
def doll(slug, hair, top, iris, sex, seed, turn):
    @cast(slug, shape=body(sex, weight='min', **{**WIDE, 'head__head_round': .8, **pair('eyes/*-eye-scale-incr', 1)}), skin='#E8D4CC', iris=iris, white=iris, glow=iris, glare=1.1, colours=dict(hair=hair, top=top), blush=2, paint=doll_paint, turn=turn, size=5.2, rim=hair)
    def dress(s): s.wear('helper-tights', 'top', .1); s.grow(scalp(8.0, .3), 'hair', shell(.12)); spikes(s, 'hair', 38, .85, seed, .05); n = s.neck; s.chest(sheet(lambda u, v: (lambda g: ((.5 + v * .75) * sin(g), n[1] + .02 - .22 * v + .06 * sin(g * 11) * v, .28 + (.5 + v * .65) * cos(g)))((u - .5) * 2 * pi), '#FBF2EA', 120, 5)); s.chest(*[ball((0, n[1] - 1.1 - .6 * k, 1.35), (.13, .13, .06), '#2A1420', n=10) for k in range(3)])
doll('thrombo', '#F0B02A', '#B8761C', '#FFD02A', 'male', 5, (4, 20, -10)); doll('thrombina', '#E8182E', '#A8102A', '#FF2A3C', 'female', 9, (4, -20, 10))

def rubbed(im):
    """Streaks of him missing, with crumbs."""
    a = np.asarray(im).copy(); h, w = a.shape[:2]; k = w / 512; y, x = np.mgrid[0:h, 0:w] / k; u, v = x + y * .42, y - x * .42; q = np.zeros((h, w), bool)
    for i in range(8): c = -60 + i * 44; l = 440 + 34 * ((i * 7) % 5) / 2; q |= (np.abs(v - c - 5 * np.sin(u / 17 + i)) < 13 + 3 * np.sin(u / 9)) & (u > l - 40 * (i % 2)) & (x > 296)
    a[q, 3] = 0; r = np.random.default_rng(3); d = Image.fromarray(a); p = ImageDraw.Draw(d)
    for _ in range(26): x, y, z = r.uniform(330, 500), r.uniform(120, 470), r.uniform(2, 6); p.ellipse([(x - z) * k, (y - z * .6) * k, (x + z) * k, (y + z * .6) * k], '#F07A92', '#2A1018')
    return d
def portrait(slug, t=0, px=512, **k):
    if slug == 'twins':
        out = Image.new('RGBA', (px, px)); a, b = (portrait(q, t, px, look=(x, 6.3 + .1 * sin(6.283 * t + g), 0), fov=math.degrees(2 * math.atan(3.0 / 40))) for q, x, g in (('thrombo', 1.32, 0), ('thrombina', -1.32, 3.14))); out.alpha_composite(a); out.alpha_composite(b); return out
    im = Person(CAST[slug], t).build().picture(px, px, **k); return rubbed(im) if CAST[slug].get('erased') else im

class Shown:
    """A portrait, asked for by size."""
    def __init__(s, slug, t): s.slug, s.t = slug, t
    def png(s, scale=1.0): return portrait(s.slug, s.t, round(512 * scale))
ALL = {k: (lambda t, k=k: Shown(k, t)) for k in ['clot', 'embolus', 'ivy', 'nick', 'scab', 'bruise', 'rat', 'needle', 'systolic', 'tourniquet', 'plasma', 'twins', 'haemoglobin', 'aorta', 'bypass', 'leucocyte', 'defibrillator', 'nosferatype', 'donor', 'b-neg', 'o-pos', 'a-neg', 'ab-pos', 'b-pos', 'ab-neg', 'a-pos']}
TYPES = list(ALL)[19:]
