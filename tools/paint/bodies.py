"""Everybody from head to foot, in any pose: the people of people.py with legs, robes and capes."""
import functools
from PIL import Image
from people import *

W, H = 900, 1000
FOOT, PX = 960, 46  # Where the soles are, and how many dots to a unit.
# Trousers, and whether they wear a robe to the floor (its colour), and a cape (outside, inside).
LOOK = dict(scab=('#7E889C', None, ('#8C1420', '#C8282C')), bruise=('#D8182E', None, None), rat=('#3A1828', None, None), needle=('#12161F', '#1A141C', ('#10141C', '#1C5C5C')), systolic=('#14060A', None, ('#14040A', '#C8142A')), tourniquet=('#2C0812', '#3A0A12', None), plasma=('#F0E8D8', None, ('#2438A8', '#F0B83A')), thrombo=('#3A2A20', None, None), thrombina=('#2A1A20', None, None), haemoglobin=('#8C1426', '#A81830', None), aorta=('#7A1024', '#7A1020', ('#5A0A1C', '#C81A34')), bypass=('#0C3C44', None, ('#1C8482', '#083034')), leucocyte=('#4A1C90', '#5A2CB0', ('#2C0E60', '#A45CFF')), defibrillator=('#3A4256', None, None), nosferatype=('#120C1E', '#17121F', ('#0C0814', '#2C2048')), donor=('#4A0410', '#8C0C1E', ('#4A0410', '#C8142A')), nick=('#3A2C34', None, None))

# Each hand and foot from its shoulder or hip: elbow, hand; knee, foot. The left side of the picture first.
POSES = dict(
    stand=(((-60, 110), (-40, 220)), ((60, 110), (40, 220)), ((-20, 170), (-40, 350)), ((20, 170), (40, 350))),
    rise=(((-120, -20), (-190, -150)), ((120, -20), (190, -150)), ((-30, 170), (-60, 350)), ((30, 170), (60, 350))),
    sign=(((-70, 100), (100, 60)), ((70, 100), (-100, 60)), ((-30, 170), (-60, 350)), ((30, 170), (60, 350))),
    point=(((-60, 110), (-30, 220)), ((130, 10), (270, -30)), ((-60, 160), (-110, 350)), ((60, 160), (70, 350))),
    throw=(((-150, -30), (-280, -60)), ((130, 60), (240, -40)), ((-90, 140), (-150, 350)), ((70, 150), (130, 350))),
    guard=(((-80, 100), (-20, -10)), ((80, 100), (20, -10)), ((-70, 150), (-90, 350)), ((70, 150), (90, 350))),
    kick_l=(((-90, 70), (60, 60)), ((90, 70), (-60, 60)), ((-150, 70), (-300, 60)), ((110, 90), (40, 230))),
    kick_r=(((-90, 70), (60, 60)), ((90, 70), (-60, 60)), ((-110, 90), (-40, 230)), ((150, 70), (300, 60))),
    land=(((-120, 80), (-150, 230)), ((130, -40), (170, -170)), ((-150, 60), (-170, 230)), ((130, 90), (240, 230))),
    lean=(((-130, 0), (-40, -120)), ((110, 90), (30, 170)), ((-80, 160), (-130, 350)), ((30, 160), (110, 350))))

def mix(p, q, v): return tuple(tuple((a[0] + (b[0] - a[0]) * v, a[1] + (b[1] - a[1]) * v) for a, b in zip(m, n)) for m, n in zip(p, q))

def step(b, side, hip, knee, foot):
    """Puts an ankle somewhere and bends the knee forwards."""
    U, L = f'upperleg01.{side}', f'lowerleg01.{side}'; b.solve(); a, k, f = b.at(U), b.at(L), b.at(f'foot.{side}'); l1, l2 = np.linalg.norm(k - a), np.linalg.norm(f - k); d = foot - a; D = min(np.linalg.norm(d), (l1 + l2) * .998); d /= np.linalg.norm(d)
    x = (l1 * l1 - l2 * l2 + D * D) / (2 * D); q = knee - d * (knee @ d); q /= np.linalg.norm(q); K = a + d * x + q * math.sqrt(max(0, l1 * l1 - x * x)); F = a + d * D
    for n, was, to in ((U, lambda: k - a, K - a), (L, lambda: b.at(f'foot.{side}') - b.at(L), F - K)): R = turn_to(was(), to); P = b.M[b.parent[n]][:3, :3]; b.R[n] = P.T @ R @ P @ b.R.get(n, np.eye(3)); b.solve()
    n = f'foot.{side}'; P = b.M[b.parent[n]][:3, :3]; back = P.T; flat = .75 if abs(foot[1] + 7.4) < 1.2 else .2; axis = np.array([back[2, 1] - back[1, 2], back[0, 2] - back[2, 0], back[1, 0] - back[0, 1]]); L2 = np.linalg.norm(axis)
    if L2 > 1e-6: b.R[n] = about(axis / L2, flat * math.asin(min(1, L2 / 2)) ) @ b.R.get(n, np.eye(3)); b.solve()

def moves(slug, pose):
    def go(b):
        b.solve()
        for side, x, arm, leg in (('R', -1, pose[0], pose[2]), ('L', 1, pose[1], pose[3])):
            (ex, ey), (hx, hy) = arm; a = b.at(f'upperarm01.{side}'); to = a + np.array([hx * .0195, -hy * .0195, 0]); front = 2.3 if abs(to[0]) < 1.9 and to[1] < 5.6 else .7; to[2] = front; bend = np.array([ex - hx * .5, -(ey - hy * .5), 0]) / 60; along = to - a - np.array([ex, -ey, 0]) * .0195; along[2] = max(along[2], .2)
            b.reach(side, to, tuple(bend + (x * .3, -.35, -.5)), (x * .35, .25, 1) if hy < 120 else (x, .1, .3), tuple(along)); b.relax(side, 1.0)
            b.curl(side, dict(bruise=(80, 90, 50), defibrillator=(78, 88, 48), scab=(74, 84, 46), nosferatype=(8, 22, 14), donor=(10, 26, 16), rat=(10, 24, 16)).get(slug, (20, 30, 16)))
            (kx, ky), (fx, fy) = leg; h = b.at(f'upperleg01.{side}'); step(b, side, h, np.array([(kx - fx * .5) / 60, 0, 1.0]), h + np.array([fx * .0225 * (.35 if LOOK[slug][1] else .84 if slug == 'rat' else 1), -fy * .0225, .1]))
    return go

def folds(s, mat, top, low, r0, r1, sway, n=11, lift=0):
    """A skirt or a robe, from the waist to the floor."""
    def f(u, v): g = u * 2 * pi; R = r0 + (r1 - r0) * v ** .8 + .11 * cos(g * n) * v ** .6; return (R * sin(g) + sway * v ** 1.6 + .06 * sin(6.283 * s.t + g) * v, top + (low - top) * v + .1 * cos(g * 3 + 6.283 * s.t) * v + lift * v, .1 + R * .85 * cos(g))
    return sheet(f, mat, 120, 26)
def cape(s, out, inside, sway):
    n = s.neck; low = -7.4
    def f(k): return lambda u, v: (lambda g: ((1.1 + 1.5 * min(1, v * 5) + 1.3 * v + .16 * cos(u * 2 * pi * 6) * v) * sin(g) * (1 - k) + sway * v ** 1.5, n[1] - .1 - v * (n[1] - low) + .25 * cos(u * 2 * pi * 3 + 6.283 * s.t) * v, -.35 - (.75 + 1.0 * v) * cos(g) + k * 2 - .1 * abs(sway) * v))((u - .5) * 2.9)
    return [sheet(f(0), out, 70, 24), sheet(f(.03), inside, 70, 24)]

@functools.lru_cache(400)
def drawn_person(slug, pose, t, wind):
    legs, robe, capes = LOOK[slug]; look = dict(CAST[slug], legs=legs, turn=tuple(q * .6 for q in CAST[slug].get('turn', (4, -14, 0)))); s = Person(look, t, dict(move=moves(slug, pose), head=1.32 if slug not in ('nick', 'defibrillator') else 1.15)); s.build(); sway = .3 * sin(6.283 * t) + wind * 2.6
    if slug == 'bruise': s.wear('helper-tights', '#D8182E', .13, lambda q: (q[:, 1] < 1.2) & (q[:, 1] > -2.4)); s.wear('helper-tights', '#F0E8D8', .16, lambda q: np.abs(q[:, 1] - 1.0) < .26)
    s.wear('helper-tights', '#8E98AC' if slug == 'scab' else '#C8142A' if slug in ('bruise', 'nick') else '#1E161C', .17, lambda q: (q[:, 1] < -5.7) & (np.abs(q[:, 0]) > .3))
    if slug == 'scab': s.ms += [ball(s.b.at(f'lowerleg01.{q}') + (0, .1, .25), (.62, .66, .55), 'steel') for q in 'LR'] + [folds(s, 'steel', 1.5, -.9, 1.5, 1.9, 0, 7)]
    foot = min(s.b.at('foot.L')[1], s.b.at('foot.R')[1]) - .5
    if robe: s.ms.append(folds(s, robe, 2.2, max(foot, -7.9), 1.85 if slug in ('donor', 'nosferatype', 'leucocyte') else 1.6, 3.2, sway * .8))
    if slug == 'haemoglobin': s.ms.append(sheet(lambda u, v: ((u - .5) * (2.0 + .9 * v), 3.2 - v * 7.6, 1.6 + 1.5 * v ** .7 - 1.2 * (u - .5) ** 2), '#F6EAD8', 16, 16))
    if slug == 'aorta': s.ms.append(sheet(lambda u, v: ((u - .5) * (1.1 + .5 * v), 2.6 - v * 9.6, 1.55 + 1.5 * v ** .7), '#F0B83A', 8, 18))
    if slug == 'tourniquet': s.ms += [rope([(-1.6 - .3 * k, 2.6 - k * 2.0, .9), (0, 1.9 - k * 2.0, 1.85 + .33 * k), (1.6 + .3 * k, 2.8 - k * 2.0, .9)], .16, .16, '#C8142C') for k in range(5)]
    if capes: s.ms += cape(s, *capes, sway)
    y = -8.0 + (H / 2 - 40) / PX; k = look.pop('glow', None); im = s.picture(W // 2, H // 2, look=(0, y, 0), eye=(0, y, 60), fov=math.degrees(2 * math.atan(H / PX / 2 / 60)), centre=(0, 0, 0), reach=12)
    if k: cam = Camera((0, y, 60), (0, y, 0), math.degrees(2 * math.atan(H / PX / 2 / 60)), W // 2, H // 2); at = np.array([(s.b.M['head'] @ np.append(s.eye * (x, 1, 1) + (0, 0, .2), 1))[:3] for x in (1, -1)]); im = lit(im, cam.see(at), k, 7 * min(1, look.get('glare', 1)) * (.6 if slug == 'aorta' else 1))
    return im.resize((W, H), Image.LANCZOS)

def person(slug, pose, t, wind=0.0):
    """One figure, 900 by 1000. `wind` blows coats and capes to one side."""
    pose = POSES[pose] if isinstance(pose, str) else pose; return drawn_person(slug, tuple(tuple((round(float(x)), round(float(y))) for x, y in q) for q in pose), round(t, 3), round(float(wind), 2)).copy()

def tiny(t, pose='stand', run=0.0):
    """Snick. `run` moves the legs."""
    q = math.sin(run * 6.283) * 70; p = POSES[pose]; return person('nick', (*p[:2], ((p[2][0][0] - q * .5, 160), (p[2][1][0] - q, 335)), ((p[3][0][0] - q * .5, 160), (p[3][1][0] + q, 335))) if run else p, t)

def pair(t, one='stand', two='stand', gap=230):
    """The twins."""
    out = Image.new('RGBA', (W + gap * 2, H)); out.alpha_composite(person('thrombo', one, t), (0, 0)); out.alpha_composite(person('thrombina', two, t), (gap * 2, 0)); return out
