"""People, from MakeHuman's public-domain (CC0) body: shaped, posed, lit and inked. Needs its data folder in $MAKEHUMAN."""
import functools, json, math, os
import numpy as np
from PIL import Image, ImageFilter

DATA = os.environ.get('MAKEHUMAN', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mh'))

@functools.lru_cache(1)
def base():
    v, groups, g = [], {}, None
    for row in open(f'{DATA}/3dobjs/base.obj'):
        p = row.split()
        if not p: continue
        if p[0] == 'v': v.append([float(q) for q in p[1:4]])
        elif p[0] == 'g': g = groups.setdefault(p[1], [])
        elif p[0] == 'f': g.append([int(q.split('/')[0]) - 1 for q in p[1:]])
    tri = lambda fs: np.array([t for f in fs for t in ([f[0], f[1], f[2]],) + (([f[0], f[2], f[3]],) if len(f) == 4 else ())])
    rig = json.load(open(f'{DATA}/rigs/default.mhskel')); w = json.load(open(f'{DATA}/rigs/default_weights.mhw'))['weights']
    v = np.array(v); names = list(rig['bones']); order = []
    def put(n):
        if n in order or n is None: return
        put(rig['bones'][n]['parent']); order.append(n)
    for n in names: put(n)
    W = np.zeros((len(v), len(order)), 'f4')
    for n, q in w.items():
        if n in order: 
            for i, x in q: W[i, order.index(n)] = x
    total = W.sum(1); W[total == 0, 0] = 1; W /= W.sum(1, keepdims=True)
    return v, {k: tri(f) for k, f in groups.items() if not k.startswith('joint')}, rig, order, W, total > 0

@functools.lru_cache(400)
def target(name):
    q = np.array([[float(x) for x in r.split()] for r in open(f'{DATA}/targets/{name}.target') if r.strip() and not r.startswith('#')]).reshape(-1, 4)
    return q[:, 0].astype(int), q[:, 1:]

def shape(morphs):
    v = base()[0].copy()
    for n, k in morphs.items(): i, d = target(n); v[i] += d * k
    return v

def rot(x=0, y=0, z=0):
    x, y, z = (math.radians(q) for q in (x, y, z)); cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
    return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])

def turn_to(a, b):
    """The shortest rotation from direction a to b."""
    a, b = a / np.linalg.norm(a), b / np.linalg.norm(b); v = np.cross(a, b); c = a @ b
    if c < -.9999: return rot(x=180)
    k = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]]); return np.eye(3) + k + k @ k / (1 + c)

def about(axis, g):
    x, y, z = axis; K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]]); return np.eye(3) + math.sin(g) * K + (1 - math.cos(g)) * K @ K

class Body:
    """`v` is where everything is, `rest` where it was before the pose: paint goes by `rest`."""
    def __init__(s, morphs):
        s.rest = shape(morphs); _, s.groups, rig, s.order, s.W, s.known = base(); s.J = {}
        joints = rig['joints']; at = lambda n: s.rest[joints[n]].mean(0)
        for n in s.order: b = rig['bones'][n]; s.J[n] = (at(b['head']), at(b['tail']))
        s.parent = {n: rig['bones'][n]['parent'] for n in s.order}; s.R = {}; s.v = s.rest; s.M = {}
    def bend(s, **k):
        """Turns bones by (x, y, z) degrees about the world's axes, as they lie at rest."""
        for n, q in k.items(): n = n.replace('_', '.').replace('.-', '-'); s.R[n] = (rot(*q) if not isinstance(q, np.ndarray) else q) @ s.R.get(n, np.eye(3))
        return s
    def solve(s):
        s.M = {}
        for n in s.order:
            h = s.J[n][0]; R = s.R.get(n, np.eye(3)); m = np.eye(4); m[:3, :3] = R; m[:3, 3] = h - R @ h; p = s.parent[n]; s.M[n] = (s.M[p] if p else np.eye(4)) @ m
        return s
    def at(s, n, end=0): return (s.M[n] @ np.append(s.J[n][end], 1))[:3]
    def reach(s, side, where, pole=(0, -1, -.3), palm=None, along=None):
        """Puts a wrist somewhere, the elbow towards `pole`; the hand then lies `along` a direction with its back to `palm`."""
        U, L, H = f'upperarm01.{side}', f'lowerarm01.{side}', f'wrist.{side}'; s.solve()
        a, b, c = s.at(U), s.at(L), s.at(H); w = np.array(where, float); l1, l2 = np.linalg.norm(b - a), np.linalg.norm(c - b); d = w - a; D = min(np.linalg.norm(d), (l1 + l2) * .999); d /= np.linalg.norm(d)
        x = (l1 * l1 - l2 * l2 + D * D) / (2 * D); h = math.sqrt(max(0, l1 * l1 - x * x)); q = np.array(pole, float); q -= d * (q @ d); q /= np.linalg.norm(q); elbow = a + d * x + q * h; wrist = a + d * D
        def world(n, R): P = s.M[s.parent[n]][:3, :3]; s.R[n] = P.T @ R @ P @ s.R.get(n, np.eye(3)); s.solve()
        world(U, turn_to(b - a, elbow - a)); world(L, turn_to(s.at(H) - s.at(L), wrist - s.at(L)))
        if along is not None:
            tip = f'finger3-1.{side}'; f = np.array(along, float); f /= np.linalg.norm(f); p = np.array(palm, float); p -= f * (p @ f); p /= np.linalg.norm(p); fore = s.at(H) - s.at(L); fore /= np.linalg.norm(fore)
            def lay():
                world(H, turn_to(s.at(tip) - s.at(H), f)); n = np.cross(s.at(f'finger2-1.{side}') - s.at(f'finger5-1.{side}'), f) * (1 if side == 'L' else -1); n /= np.linalg.norm(n); return math.atan2(np.cross(n, p) @ f, n @ p)
            # The forearm turns with the hand, as it does in life.
            ang = lay(); world(f'lowerarm02.{side}', about(fore, ang * .75 * np.sign(fore @ f or 1))); world(H, about(f, lay()))
        return s
    def flat(s, side):
        """The way out of the back of a hand, at rest."""
        n = np.cross(s.J[f'finger2-1.{side}'][0] - s.J[f'finger5-1.{side}'][0], s.J[f'finger3-1.{side}'][0] - s.J[f'wrist.{side}'][0]) * (1 if side == 'L' else -1); return n / np.linalg.norm(n)
    def curl(s, side, amount, fingers=(2, 3, 4, 5)):
        """Bends fingers towards the palm: one amount, or one for each joint. Each about its own hinge."""
        q = amount if isinstance(amount, (tuple, list)) else (amount, amount * 1.1, amount * .7); n = s.flat(side)
        for f in fingers:
            a, b = s.J[f'finger{f}-1.{side}']; hinge = np.cross(b - a, -n); hinge /= np.linalg.norm(hinge)
            for k in range(3): m = f'finger{f}-{k + 1}.{side}'; s.R[m] = about(hinge, math.radians(q[k])) @ s.R.get(m, np.eye(3))
        return s
    def relax(s, side, close=.6, thumb=1.0):
        """Fingers side by side instead of spread, and the thumb lying along the hand. Before any curling."""
        n = s.flat(side); mid = np.subtract(*s.J[f'finger3-1.{side}'][::-1])
        for f in (2, 4, 5):
            d = np.subtract(*s.J[f'finger{f}-1.{side}'][::-1]); g = math.atan2(np.cross(d, mid) @ n, (d - n * (d @ n)) @ mid); m = f'finger{f}-1.{side}'; s.R[m] = about(n, g * close) @ s.R.get(m, np.eye(3))
        a, b = s.J[f'finger1-2.{side}']; d = (b - a) / np.linalg.norm(b - a); to = mid / np.linalg.norm(mid); inward = np.cross(d, to); inward /= np.linalg.norm(inward)
        for k, g in ((1, 10), (2, 14), (3, 16)): m = f'finger1-{k}.{side}'; s.R[m] = about(inward, math.radians(g * thumb)) @ s.R.get(m, np.eye(3))
        return s
    def pose(s):
        s.solve(); M = np.stack([s.M[n] for n in s.order]); T = np.tensordot(s.W, M, (1, 0)); s.v = (T[:, :3, :3] @ s.rest[:, :, None])[:, :, 0] + T[:, :3, 3]; return s

def normals(v, t):
    n = np.zeros_like(v); f = np.cross(v[t[:, 1]] - v[t[:, 0]], v[t[:, 2]] - v[t[:, 0]])
    for k in range(3): np.add.at(n, t[:, k], f)
    return n / np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)

class Mesh:
    def __init__(s, v, rest, t, mat, puff=0.0, n=None):
        s.t = t; s.mat = mat; n = normals(v, t) if n is None else n; s.v = v + n * (puff(rest) if callable(puff) else puff)[..., None] if np.ndim(puff) or callable(puff) else v + n * puff; s.rest = rest; s.n = normals(s.v, t)

def finer(v, rest, n, t, times=1):
    """Every triangle in four, `times` over, bulging a little so that it stays round."""
    for _ in range(times):
        e = np.sort(np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]]), 1); u, at = np.unique(e, axis=0, return_inverse=True); at = at.reshape(3, -1) + len(v); a, b = u.T
        mid = (v[a] + v[b]) / 2; bulge = lambda i: n[i] * ((v[i] - mid) * n[i]).sum(1, keepdims=True); m = mid + (bulge(a) + bulge(b)) * .25; k = n[a] + n[b]; k /= np.maximum(np.linalg.norm(k, axis=1, keepdims=True), 1e-9)
        v, rest, n = np.r_[v, m], np.r_[rest, (rest[a] + rest[b]) / 2], np.r_[n, k]; x, y, z = t.T; p, q, w = at; t = np.concatenate([np.c_[x, p, w], np.c_[p, y, q], np.c_[w, q, z], np.c_[p, q, w]])
    return v, rest, n, t

def grown(body, where, mat, puff, times=2, group='body'):
    """Hair, or anything else that sits on the skin: `where` says how much of it each spot has, 0 to 1."""
    t = body.groups[group]; n = normals(body.v, t); w = where(body.rest); t = t[(w[t] > .02).any(1)]; v, rest, n, t = finer(body.v, body.rest, n, t, times); w = where(rest); t = t[(w[t] > .4).all(1)]
    return Mesh(v, rest, t, mat, lambda q: puff(q) * soft(where(q), .3, 1) - .012, n)

class Camera:
    def __init__(s, eye, look, fov, w, h, up=(0, 1, 0)):
        s.eye = np.array(eye, float); f = np.array(look, float) - s.eye; f /= np.linalg.norm(f); r = np.cross(f, up); r /= np.linalg.norm(r); s.R = np.stack([r, np.cross(r, f), -f]); s.w, s.h = w, h; s.k = h / 2 / math.tan(math.radians(fov) / 2)
    def see(s, v): q = (v - s.eye) @ s.R.T; z = -q[:, 2]; z = np.where(z < .05, .05, z); return np.stack([s.w / 2 + q[:, 0] * s.k / z, s.h / 2 - q[:, 1] * s.k / z, z], 1)
class Sun:
    """An orthographic view, for shadows."""
    def __init__(s, way, centre, size, px=1500): s.c = Camera(np.array(centre) + np.array(way) / np.linalg.norm(way) * 60, centre, 10, px, px, up=(0, 1, .01)); s.s = px / size; s.px = px
    def see(s, v): q = (v - s.c.eye) @ s.c.R.T; return np.stack([s.px / 2 + q[:, 0] * s.s, s.px / 2 - q[:, 1] * s.s, -q[:, 2]], 1)

def raster(p, t, w, h, deep=False):
    """The nearest triangle at every pixel and where in it: triangle number (or -1), two weights, depth. `deep` allows for perspective."""
    a, b, c = p[t[:, 0]], p[t[:, 1]], p[t[:, 2]]; lo = np.floor(np.minimum(np.minimum(a, b), c)[:, :2]).astype(int); hi = np.ceil(np.maximum(np.maximum(a, b), c)[:, :2]).astype(int)
    lo = np.maximum(lo, 0); hi = np.minimum(hi, [w - 1, h - 1]); size = (hi - lo + 1); ok = (size > 0).all(1); area = (b[:, 0] - a[:, 0]) * (c[:, 1] - a[:, 1]) - (b[:, 1] - a[:, 1]) * (c[:, 0] - a[:, 0]); ok &= np.abs(area) > 1e-9
    Z = np.full(w * h, np.inf); T = np.full(w * h, -1, int); U = np.zeros(w * h); V = np.zeros(w * h); big = size.max(1)
    for s0, s1 in ((0, 4), (4, 8), (8, 16), (16, 32), (32, 64), (64, 160), (160, 5000)):
        ids = np.flatnonzero(ok & (big > s0) & (big <= s1)); step = max(1, 400000 // (s1 * s1)) if s1 < 5000 else 1
        for k in range(0, len(ids), step):
            i = ids[k:k + step]; mx, my = size[i].max(0); gx = lo[i, 0, None, None] + np.arange(mx)[None, None, :]; gy = lo[i, 1, None, None] + np.arange(my)[None, :, None]; A, B, C, D = a[i], b[i], c[i], area[i]
            x, y = gx + .5, gy + .5; f = lambda q: q[:, None, None]
            u = ((f(C[:, 0]) - x) * (f(A[:, 1]) - y) - (f(C[:, 1]) - y) * (f(A[:, 0]) - x)) / f(D); v = ((f(A[:, 0]) - x) * (f(B[:, 1]) - y) - (f(A[:, 1]) - y) * (f(B[:, 0]) - x)) / f(D); o = 1 - u - v
            ins = (u >= -1e-6) & (v >= -1e-6) & (o >= -1e-6) & (gx < w) & (gy < h); z = o * f(A[:, 2]) + u * f(B[:, 2]) + v * f(C[:, 2]); n, r, q = np.nonzero(ins)
            if not len(n): continue
            if deep: za, zb, zc = A[n, 2], B[n, 2], C[n, 2]; real = 1 / np.maximum(o[n, r, q] / za + u[n, r, q] / zb + v[n, r, q] / zc, 1e-9); z[n, r, q] = real; u[n, r, q] *= real / zb; v[n, r, q] *= real / zc
            px = (gy[n, r, 0] * w + gx[n, 0, q]); zz = z[n, r, q]; order = np.lexsort((zz, px)); px = px[order]; first = np.r_[True, px[1:] != px[:-1]]; px = px[first]; pick = order[first]; near = zz[pick] < Z[px]; px, pick = px[near], pick[near]
            Z[px] = zz[pick]; T[px] = i[n[pick]]; U[px] = u[n[pick], r[pick], q[pick]]; V[px] = v[n[pick], r[pick], q[pick]]
    return T, U, V, Z

hexed = lambda c: np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], float) if isinstance(c, str) else np.array(c, float)
def soft(x, a, b): q = np.clip((x - a) / (b - a), 0, 1); return q * q * (3 - 2 * q)

def render(meshes, cam, paint, key=(-.5, .7, .8), rim=(.9, .35, -.7), rim_colour='#FF4A5C', rim_power=.9, fill=.0, ink='#12060C', line=1.0, ss=2, soft_edge=.05, dark='#2A1230', centre=None, reach=None, light='#FFFFFF', shadows=1500):
    """RGBA. `paint(mat, rest, normal, position)` gives colours, how shiny each spot is, and extra ink, by material."""
    w, h = cam.w * ss, cam.h * ss; big = Camera.__new__(Camera); big.__dict__ = dict(cam.__dict__); big.w, big.h, big.k = w, h, cam.k * ss
    off = np.cumsum([0] + [len(m.v) for m in meshes]); v = np.concatenate([m.v for m in meshes]); rest = np.concatenate([m.rest for m in meshes]); n = np.concatenate([m.n for m in meshes]); t = np.concatenate([m.t + o for m, o in zip(meshes, off)]); mat = np.concatenate([np.full(len(m.t), k) for k, m in enumerate(meshes)])
    T, U, V, Z = raster(big.see(v), t, w, h, True); on = np.flatnonzero(T >= 0); q = t[T[on]]; u, k = U[on, None], V[on, None]; o = 1 - u - k; mix = lambda x: x[q[:, 0]] * o + x[q[:, 1]] * u + x[q[:, 2]] * k
    P, R, N = mix(v), mix(rest), mix(n); N /= np.linalg.norm(N, axis=1, keepdims=True); eye = big.eye - P; eye /= np.linalg.norm(eye, axis=1, keepdims=True); back = (N * eye).sum(1) < 0; N[back] *= -1; M = mat[T[on]]
    key = np.array(key, float); key /= np.linalg.norm(key); lit = N @ key
    mid = v.mean(0) if centre is None else np.array(centre, float); sun = Sun(key, mid, reach or np.ptp(v, 0).max() * 1.3, shadows); sp = sun.see(v); sz = raster(sp, t, sun.px, sun.px)[3].reshape(sun.px, sun.px); pp = sun.see(P + N * .14); ix, iy = np.clip(pp[:, 0], 7, sun.px - 8).astype(int), np.clip(pp[:, 1], 7, sun.px - 8).astype(int)
    shade = np.mean([sz[iy + a, ix + b] < pp[:, 2] - .07 for a in (-6, -3, 0, 3, 6) for b in (-6, -3, 0, 3, 6)], 0); lit = np.minimum(lit, .75 - 1.3 * shade)
    colour, shine, extra = np.zeros((len(on), 3)), np.zeros(len(on)), np.zeros(len(on)); names = [m.mat for m in meshes]
    for i, name in enumerate(names):
        s = M == i
        if s.any(): c, g, e = paint(name, R[s], N[s], P[s]); colour[s], shine[s], extra[s] = c, g, e
    dark = hexed(dark) / 255; a = soft(lit, -.02 - soft_edge, .02 + soft_edge); b = soft(lit, .62 - soft_edge, .62 + soft_edge); deep = soft(lit, -.55, -.5)
    shadow = colour * (dark * .75 + .16) * (.72 + .28 * deep[:, None]); out = shadow + (colour - shadow) * a[:, None]; out = out + (np.minimum(255, colour * 1.12 + 12) - out) * (b * .8)[:, None]
    half = key + eye; half /= np.linalg.norm(half, axis=1, keepdims=True); spec = soft((N * half).sum(1), .955, .975) * shine * a; out = out + (255 - out) * np.clip(spec, 0, 1)[:, None]
    if rim_power: r = np.array(rim, float); r /= np.linalg.norm(r); edge = soft((1 - (N * eye).sum(1)) * np.clip(N @ r + .35, 0, 1), .52, .6) * rim_power; out = out + (hexed(rim_colour) - out) * edge[:, None] * .85
    out = out * hexed(light) / 255
    # Ink, wherever one thing stops and another starts, and in deep creases.
    img = np.zeros((h * w, 3)); img[on] = out; ids = np.full(h * w, -1); ids[on] = M; ids = ids.reshape(h, w); z = np.where(np.isinf(Z), 1e3, Z).reshape(h, w); NN = np.zeros((h * w, 3)); NN[on] = N; NN = NN.reshape(h, w, 3); E = np.zeros((h, w)); wide = 1.25 * line * ss
    unit = np.median(Z[on]) if len(on) else 1; thin = np.array([.4 if m.split(':')[-1] in ('brow', 'tash') else 1. for m in names] + [1.]); pen = thin[ids]
    for dy, dx in ((0, 1), (1, 0), (1, 1), (1, -1)):
        sh = lambda x: np.roll(x, (-dy, -dx), (0, 1)); jump = np.abs(z - sh(z)) > unit * .012; other = ids != sh(ids); crease = (NN * sh(NN)).sum(2) < .72; soft_pen = np.minimum(pen, sh(pen)); E = np.maximum(E, (jump | other) * soft_pen); E = np.maximum(E, crease * (ids >= 0) * .75 * soft_pen)
    E[[0, -1]] = 0; E[:, [0, -1]] = 0  # np.roll wraps round: no ink on the edge of the picture.
    e = Image.fromarray((E * 255).astype('uint8')); r = max(3, int(wide) * 2 + 1); e = np.asarray(e.filter(ImageFilter.MaxFilter(r)).filter(ImageFilter.GaussianBlur(ss * .45))).astype(float) / 255; x = np.zeros(h * w); x[on] = extra; e = np.maximum(e, np.asarray(Image.fromarray((x.reshape(h, w) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(ss * .4))) / 255.)
    img = img.reshape(h, w, 3); img = img + (hexed(ink) - img) * np.clip(e * 1.15, 0, 1)[..., None]; alpha = np.maximum(ids >= 0, e > .3).astype(float) * 255
    im = Image.fromarray(np.dstack([np.clip(img, 0, 255), alpha]).astype('uint8'), 'RGBA'); return im.resize((cam.w, cam.h), Image.LANCZOS)

def tube(points, r, n=10, closed=False):
    P = np.array(points, float); k = len(P); T = np.roll(P, -1, 0) - np.roll(P, 1, 0) if closed else np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1, keepdims=True); a = np.cross(T, [.3, .1, 1]); a /= np.linalg.norm(a, axis=1, keepdims=True); c = np.cross(T, a); th = np.linspace(0, 2 * np.pi, n, endpoint=False); r = np.broadcast_to(r, k)[:, None, None]
    v = (P[:, None] + r * (a[:, None] * np.cos(th)[None, :, None] + c[:, None] * np.sin(th)[None, :, None])).reshape(-1, 3); f = []
    for i in range(k if closed else k - 1):
        for j in range(n): p, q, s, t = i * n + j, i * n + (j + 1) % n, ((i + 1) % k) * n + j, ((i + 1) % k) * n + (j + 1) % n; f += [[p, q, t], [p, t, s]]
    return v, np.array(f)

def box(x0, x1, y0, y1, z0, z1, mat, taper=0, turn=None):
    v = np.array([(x, y, z) for y, k in ((y0, 0), (y1, taper)) for x, z in ((x0 + k, z0 + k), (x1 - k, z0 + k), (x1 - k, z1 - k), (x0 + k, z1 - k))], float); f = [t for a in ((0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)) for t in ([a[0], a[1], a[2]], [a[0], a[2], a[3]])]
    r = v[np.array(f)].reshape(-1, 3); m = r.mean(0); return Mesh((r - m) @ turn.T + m if turn is not None else r, r, np.arange(len(r)).reshape(-1, 3), mat)

def layout(cx, cz, w=4.4, d=1.6):
    """Every key: its row, its place in it, how many there are in it, its two sides, and how far back it is."""
    k = w * .96 / 14
    for row in range(5):
        x = cx - w * .48; q = [1] * 14 if row == 4 else [1.5, 1.5, 6.5, 1.5, 1.5, 1.5] if row == 0 else [1.2 + .25 * (3 - row)] + [1] * 11
        if 0 < row < 4: q.append(14 - sum(q))
        for i, u in enumerate(q): yield row, i, len(q), x, x + u * k, cz + d * .36 - row * d * .18; x += u * k

def keyboard(cx, y, cz, w=4.4, d=1.6, down=None):
    """`down` is (row, key, how far) for the key under a finger."""
    out = [box(cx - w / 2, cx + w / 2, y, y + .16, cz - d / 2, cz + d / 2, '#CFC6B4', .03)]
    for row, i, n, a, b, z in layout(cx, cz, w, d): s = .1 * down[2] if down and down[:2] == (row, i) else 0; out.append(box(a + .02, b - .02, y + .16 - s, y + .30 - s, z - d * .08, z + d * .08, '#EFE8D8' if 0 < i < n - 1 else '#B9AE9C', .03))
    return out

class Picture:
    """A flat picture on something solid: a screen, a sign. Given by three of its corners."""
    def __init__(s, im, o, x, y): s.a = np.asarray(im.convert('RGB')).astype(float); s.o, s.x, s.y = (np.array(q, float) for q in (o, x, y))
    def at(s, r): q = r - s.o; u = q @ s.x / (s.x @ s.x); v = q @ s.y / (s.y @ s.y); h, w = s.a.shape[:2]; return s.a[np.clip((v * h).astype(int), 0, h - 1), np.clip((u * w).astype(int), 0, w - 1)]

def nails(body, r):
    """Which spots are fingernails."""
    out = np.zeros(len(r), bool)
    for side in 'LR':
        n = np.cross(body.J[f'finger2-1.{side}'][0] - body.J[f'finger5-1.{side}'][0], body.J[f'finger3-1.{side}'][0] - body.J[f'wrist.{side}'][0]) * (1 if side == 'L' else -1); n /= np.linalg.norm(n)
        for f in (1, 2, 3, 4, 5):
            a, b = body.J[f'finger{f}-3.{side}']; d = b - a; long = np.linalg.norm(d); d /= long; up = n - d * (n @ d); up /= np.linalg.norm(up)
            if f == 1: up = np.cross(d, up) * (-.75 if side == 'L' else .75) + up * .6; up /= np.linalg.norm(up)
            q = r - (a + d * long * .66); across = np.cross(d, up); out |= (((q @ d) / (long * .36)) ** 2 + ((q @ across) / .062) ** 2 < 1) & (q @ up > .02) & (q @ up < .2)
    return out
