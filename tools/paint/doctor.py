"""Dr. B. Lood, and you. You are only ever seen from behind your own eyes."""
from human import *

OLD = {'macrodetails/caucasian-male-old': 1, 'macrodetails/universal-male-old-averagemuscle-averageweight': 1}
YOU = {'macrodetails/caucasian-male-young': 1, 'macrodetails/universal-male-young-averagemuscle-averageweight': 1}
FRAME = '#2A2430'
EYE = (.29325, 7.8544)

def hair(q):
    x, y, z = q.T; line = 8.42 + .12 * np.cos(x * 5) - .55 * soft(-z, -.75, -.2) - .05 * np.sin(x * 23); return soft(y, line, line + .1) * (y > 7.3)
def tash(q):
    x, y, z = q.T; ax = np.abs(x); mid = 7.315 - .10 * ax - .55 * ax ** 2; thick = .075 * (1 - soft(ax, .2, .46)) + .02; return (1 - soft(np.abs(y - mid), thick * .7, thick * 1.25)) * (ax < .46) * (z > .9) * ~((ax < .2) & (z > 1.47) & (y > 7.31))
def brow(q):
    x, y, z = q.T; ax = np.abs(x); mid = 8.05 + .16 * ax - .5 * (ax - .28) ** 2; thick = .05 * (1 - .6 * soft(ax, .3, .52)); return (1 - soft(np.abs(y - mid), thick * .6, thick * 1.3)) * (ax > .09) * (ax < .54) * (z > .8)

def doctor(hands={}, head=(8, 0, 0), jaw=0, look=(0, 0), shut=0, lean=0, brows=0):
    """`hands` says where each goes: wrist, palm, along, curl, elbow."""
    b = Body(OLD); lean and b.bend(spine04=(lean * .5, 0, 0), spine02=(lean * .5, 0, 0))
    for side, x in (('L', 1), ('R', -1)):
        h = dict(where=(x * 1.9, 2.9, 3.6), palm=(0, 1, .1), along=(-x * .3, -.1, 1), curl=(18, 26, 16), pole=(x * .9, -.8, -.4)); h.update(hands.get(side, {})); b.reach(side, h['where'], h['pole'], h['palm'], h['along']); b.relax(side, thumb=h.get('thumb', 1)); b.curl(side, h['curl'], (3, 4, 5)); b.curl(side, h.get('index', h['curl']), (2,))
    b.bend(head=(head[0] - lean, head[1], head[2])); jaw and b.bend(jaw=(jaw, 0, 0)); b.pose(); g = b.groups; nail = lambda r: nails(b, r)
    def paint(m, r, n, p):
        x, y, z = r.T; s = np.zeros(len(r)); e = np.zeros(len(r))
        if m == 'body':
            c = np.tile(hexed('#E3A98C'), (len(r), 1)); f = y > 7.2; blush = np.exp(-((np.abs(x) - .38) ** 2 + (y - 7.62) ** 2) / .025) * f * .35 + np.exp(-(x ** 2 + (y - 7.5) ** 2) / .02) * (z > 1.3) * .4; c += (hexed('#C8604C') - c) * blush[:, None]
            c[(np.abs(y - 7.21 - .03 * np.cos(x * 7)) < .045) & (np.abs(x) < .24) & (z > 1.1)] = hexed('#B4685C'); c[(np.abs(y - 7.2) < .16) & (np.abs(x) < .3) & (z < 1.28) & (z > .3)] = hexed('#3A0C14'); s += .25
            far = np.abs(x) > 3; k = np.zeros(len(r), bool); k[far] = nail(r[far]); c[k] = hexed('#F2CDBA')
        elif m in ('hair', 'tash', 'brow'): c = np.tile(hexed('#D9DCE4'), (len(r), 1)); c *= (1 - .13 * (np.sin(x * 46 + np.sin(y * 9) * 1.6 + z * 20) > .45))[:, None]; s += .3
        elif m == 'eye':
            c = np.tile(hexed('#F6F1EC'), (len(r), 1)); d = np.hypot(np.abs(x) - EYE[0] - np.sign(x) * look[0], y - EYE[1] - look[1]); c[d < .08] = hexed('#4E7FA0'); c[d < .038] = hexed('#0C0A14'); s += 1
            if shut: c[:] = hexed('#D09478'); e = np.maximum(e, np.abs(y - EYE[1] + .05) < .014)
        elif m == 'coat':
            c = np.tile(hexed('#ECEEF4'), (len(r), 1)); v = np.abs(x) - (y - 4.6) * .23; front = (z > .2) & (y > 4.6); c[front & (v < 0)] = hexed('#5C7FA6'); c[front & (np.abs(x) < .13 + .05 * (6.4 - y)) & (v < 0)] = hexed('#C21F32')
            e = np.maximum(e, front * (np.abs(v) < .025)); e = np.maximum(e, front * (np.abs(v - .38 * soft(y, 4.6, 5.6)) < .018) * (y < 6.6)); e = np.maximum(e, (z > .2) * (y <= 4.6) * (np.abs(x) < .02))
        else: c = np.tile(hexed(m), (len(r), 1)); s += .9
        return c, s, e
    H = b.M['head']; on = lambda v: (np.c_[v, np.ones(len(v))] @ H.T)[:, :3]; ms = [Mesh(b.v, b.rest, g['body'], 'body')] + [Mesh(b.v, b.rest, g[k], 'eye') for k in ('helper-l-eye', 'helper-r-eye')] + [Mesh(b.v, b.rest, g[k], '#F4EEE4') for k in ('helper-upper-teeth', 'helper-lower-teeth')]
    ms += [grown(b, hair, 'hair', lambda q: .16 + .05 * np.sin(q[:, 0] * 13 + q[:, 2] * 7) + .03 * np.sin(q[:, 0] * 31 + q[:, 1] * 8)), grown(b, tash, 'tash', lambda q: .12 + .02 * np.sin(np.abs(q[:, 0]) * 50 + q[:, 1] * 20), 3), grown(b, brow, 'brow', lambda q: .07 + .02 * np.sin(np.abs(q[:, 0]) * 55 + q[:, 1] * 30), 3)]
    if brows: ms[-1].v += np.array(H[:3, 1]) * brows
    v, r, n, t = finer(b.v, b.rest, normals(b.v, g['helper-tights']), g['helper-tights']); ms.append(Mesh(v, r, t, 'coat', lambda q: .07 + .10 * soft(np.abs(q[:, 0]), 1.4, 3), n)); th = np.linspace(0, 2 * np.pi, 40, endpoint=False)
    for x in (1, -1):
        v, f = tube([(x * .33 + .27 * np.cos(a), 7.84 + .25 * np.sin(a), 1.52 - .10 * abs(np.cos(a))) for a in th], .022, 8, True); ms.append(Mesh(on(v), v, f, FRAME)); v, f = tube([(x * .6, 7.88, 1.45), (x * .76, 7.9, .9), (x * .8, 7.88, .45)], .02, 8); ms.append(Mesh(on(v), v, f, FRAME))
    v, f = tube([(-.07, 7.88, 1.55), (0, 7.92, 1.57), (.07, 7.88, 1.55)], .02, 8); ms.append(Mesh(on(v), v, f, FRAME)); return ms, paint, b

def you(hands, z0=11.5, cut=0, y0=0):
    """Two arms in a very old black coat, reaching in from this side of the desk. `cut` opens the one on your finger."""
    away = lambda p: np.array([-p[0], p[1] - y0, z0 - p[2]], float); turn = lambda d: np.array([-d[0], d[1], -d[2]], float); b = Body(YOU)
    for side, h in hands.items():
        x = 1 if side == 'L' else -1; b.reach(side, away(h['where']), turn(h.get('pole', (-x * .9, -.8, .4))), turn(h['palm']), turn(h['along'])); b.relax(side, h.get('close', .6), thumb=h.get('thumb', 1)); c = h.get('curl', (18, 26, 16)); b.curl(side, c, (3, 4, 5)); b.curl(side, h.get('index', c), (2,))
    b.pose(); g = b.groups; world = lambda v: np.c_[-v[:, 0], v[:, 1] + y0, z0 - v[:, 2]]; arm = lambda t: t[(np.abs(b.rest[t][:, :, 0]) > 1.9).all(1) & np.isin(np.sign(b.rest[t][:, 0, 0]), [1 if s == 'L' else -1 for s in hands])]
    a, z = b.J['finger2-3.L']; d = (z - a) / np.linalg.norm(z - a); up = np.cross(b.J['finger2-1.L'][0] - b.J['finger5-1.L'][0], b.J['finger3-1.L'][0] - b.J['wrist.L'][0]); up -= d * (up @ d); up /= np.linalg.norm(up); across = np.cross(d, up); mid = a + d * np.linalg.norm(z - a) * .56
    def paint(m, r, n, p):
        s = np.zeros(len(r)); e = np.zeros(len(r)); c = np.tile(hexed(dict(body='#D8C6CC', coat='#262030', cuff='#F2F0F4').get(m, m if m.startswith('#') else '#888888')), (len(r), 1))
        if m == 'body':
            s += .3; c[nails(b, r)] = hexed('#B9A4B4')
            if cut: q = r - mid; u, w = q @ d, q @ across; gap = np.abs(u - w * .8) - .034 * cut * np.sqrt(np.clip(1 - (w / .072) ** 2, 0, 1)); hit = (q @ up < 0) & (np.abs(w) < .085) & (np.abs(q @ up) < .3); c[hit & (gap < .012)] = hexed('#8E6C7C'); c[hit & (gap < 0)] = hexed('#2A1420')
        return c, s, e
    hand = arm(g['body']); v, r, n, t = finer(b.v, b.rest, normals(b.v, hand), hand, 2); ms = [Mesh(world(v), r, t[:, ::-1] * 1, 'body')]; n = normals(b.v, g['helper-tights']); v, r, n, t = finer(b.v, b.rest, n, g['helper-tights']); down = np.where(r[:, :1] > 0, *((lambda d: d / np.linalg.norm(d))(b.at(f'wrist.{q}') - b.at(f'lowerarm01.{q}')) for q in 'LR')); keep = lambda far: t[(np.abs(r[t][:, :, 0]) < far).any(1) & (np.abs(r[t][:, :, 0]) > 1.7).all(1) & np.isin(np.sign(r[t][:, 0, 0]), [1 if s == 'L' else -1 for s in hands])]
    for far, mat, puff in ((9, 'cuff', .05), (4.5, 'coat', .13)): ms.append(Mesh(world(v + n * puff - down * np.maximum(0, np.abs(r[:, :1]) - far)), r, keep(far), mat))
    return ms, paint, b

def both(*people):
    """One set of meshes and one painter for several people, however they name their clothes."""
    ms, table = [], {}
    for k, (m, paint, _) in enumerate(people):
        for q in m: name = q.mat if q.mat.startswith('#') else f'{k}:{q.mat}'; table[name] = (paint, q.mat); q.mat = name; ms.append(q)
    def paint(m, r, n, p): f, real = table[m]; return f(real, r, n, p)
    return ms, paint, table
