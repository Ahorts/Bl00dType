"""Everybody from head to foot, with arms and legs that can be posed. The head and shoulders are the portrait."""
import math
from PIL import Image
from faces import ALL
from kit import Art, INK

W, H = 900, 1000
CX, NECK, HIP, FOOT = 450, 330, 610, 960
# Coat, its dark side, trousers, hands, and whether they wear a robe to the floor.
LOOK = dict(scab=('#7A8090', '#2A2E3C', '#4A5060', '#8A90A0', 0), bruise=('#4A3488', '#1C1240', '#D8182E', '#E0202E', 0), rat=('#3A3850', '#14121E', '#8C1C3C', '#A89098', 0), needle=('#1C2230', '#080C14', '#12161F', '#3A2A20', 1),
    systolic=('#3A0A18', '#100206', '#14060A', '#E8DCE4', 0), tourniquet=('#5A1424', '#1C040A', '#2C0812', '#C8B090', 1), plasma=('#2C3C9C', '#0C1034', '#F0E8D8', '#F0D8C8', 0), twins=('#D89A24', '#6A3A0C', '#3A2A20', '#E8E0E8', 0),
    haemoglobin=('#8C1426', '#2A060C', '#F4E8D8', '#8C5434', 1), aorta=('#D8A02C', '#5A3408', '#7A1024', '#B87A34', 1), bypass=('#1C7A78', '#083034', '#0C3C44', '#E8ECF4', 0), leucocyte=('#6A2CC0', '#1C0840', '#4A1C90', '#E8DCFF', 1),
    defibrillator=('#E0A81C', '#6A4408', '#3A4256', '#C8182E', 0), nosferatype=('#2C2440', '#080410', '#120C1E', '#A8A0C0', 1), donor=('#A3122A', '#2A0208', '#4A0410', '#1A0206', 1), nick=('#F4E8D0', '#A89888', '#3A2C34', '#FFFFFF', 0))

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

def limb(a, x, y, joints, w, colour, dark, sleeve=1.0):
    (ex, ey), (hx, hy) = joints
    d = f'M{x:.0f} {y:.0f} L{x + ex:.0f} {y + ey:.0f} L{x + hx:.0f} {y + hy:.0f}'
    a.line(d, INK, w + 14); a.line(d, dark, w); a.line(f'M{x - 5:.0f} {y:.0f} L{x + ex - 5:.0f} {y + ey:.0f} L{x + hx - 4:.0f} {y + hy:.0f}', colour, w * .55)

def hand(a, slug, x, y, c, side):
    if slug == 'bruise':
        a.ell(x, y, 62, 56, a.rad('#FF7A6A', '#D8182E', '#5A0412', cx=.35, cy=.3, r=.85), stroke=INK, stroke_width=9); a.ell(x - 20, y - 22, 16, 9, '#FFD0C8', opacity=.8); return
    if slug == 'defibrillator':
        a.rect(x - 46, y - 34, 92, 68, a.lin('#FF5A5A', '#8C0A1C'), 14, stroke=INK, stroke_width=9); a.rect(x - 34, y + 20, 68, 16, '#E8ECF4', 4, stroke=INK, stroke_width=5); return
    claws = slug in ('nosferatype', 'rat', 'donor', 'needle')
    a.ell(x, y, 23, 25, c, stroke=INK, stroke_width=8)
    if claws: [a.path(f'M{x + q * 9 - 6:.0f} {y + 12:.0f} L{x + q * 15:.0f} {y + 62 - abs(q) * 8:.0f} L{x + q * 9 + 6:.0f} {y + 12:.0f}Z', '#F0E8DC' if slug != 'donor' else '#E0142C', stroke=INK, stroke_width=5) for q in (-1.5, -.5, .5, 1.5)]

def person(slug, pose, t, wind=0.0):
    """One figure, 900 by 1000. `wind` blows coats and capes to one side."""
    c, d, legs, skin, robe = LOOK[slug]; pose = POSES[pose] if isinstance(pose, str) else pose
    a = Art(W, H, t); s = math.sin(t * 6.283); sway = s * 14 + wind * 120
    # Behind: capes and coat tails.
    if slug in ('systolic', 'needle', 'nosferatype', 'scab', 'leucocyte', 'donor', 'aorta'):
        cape, inner = dict(systolic=('#14040A', '#C8142A'), needle=('#10141C', '#1C5C5C'), nosferatype=('#0C0814', '#2C2048'), scab=('#8C1420', '#C8282C'), leucocyte=('#2C0E60', '#A45CFF'), donor=('#4A0410', '#C8142A'), aorta=('#5A0A1C', '#C81A34'))[slug]
        wide = 1.25 if slug in ('systolic', 'donor', 'nosferatype') else 1
        a.out(f'M{CX - 110} {NECK - 20} Q{CX - 290 * wide + sway:.0f} 600 {CX - 300 * wide + sway * 2.2:.0f} {FOOT - 20} ' + ' '.join(f'L{CX + (-300 + k * 100 + 50) * wide + sway * 2.2:.0f} {FOOT - 70 + (k % 2) * 20} L{CX + (-300 + k * 100 + 100) * wide + sway * 2.2:.0f} {FOOT - 12}' for k in range(6)) + f' Q{CX + 290 * wide + sway:.0f} 600 {CX + 110} {NECK - 20}Z', a.lin(inner, cape, cape), 9)
    hips = ((CX - 48, HIP), (CX + 48, HIP)); shoulders = ((CX - 118, NECK + 30), (CX + 118, NECK + 30))
    if not robe:
        for (x, y), j in zip(hips, pose[2:]):
            limb(a, x, y, j, 62, legs, d); fx, fy = x + j[1][0], y + j[1][1]; k = -1 if x < CX else 1; a.out(f'M{fx - 34:.0f} {fy - 26:.0f} H{fx + 34:.0f} L{fx + 40 + k * 24:.0f} {fy + 18:.0f} H{fx - 40 + k * 24:.0f}Z', a.lin('#3A3440', '#0A080E'), 8)
    if robe:
        a.out(f'M{CX - 128} {NECK} Q{CX - 90} 520 {CX - 190 + sway:.0f} {FOOT} Q{CX - 60 + sway:.0f} {FOOT - 24 + 8 * s:.0f} {CX + sway:.0f} {FOOT} Q{CX + 80 + sway:.0f} {FOOT + 16 - 8 * s:.0f} {CX + 190 + sway:.0f} {FOOT} Q{CX + 90} 520 {CX + 128} {NECK}Z', a.lin(d, c, d), 9)
        a.path(f'M{CX + 10} {NECK} Q{CX + 30} 600 {CX + 20 + sway:.0f} {FOOT} H{CX + 184 + sway:.0f} Q{CX + 88} 520 {CX + 124} {NECK}Z', '#000000', opacity=.28); [a.line(f'M{CX + q * 34} 600 Q{CX + q * 44} 780 {CX + q * 56 + sway:.0f} {FOOT - 14}', INK, 6, opacity=.5) for q in (-2, -1, 1, 2)]
    else:
        a.out(f'M{CX - 130} {NECK} L{CX - 92} {HIP + 26} H{CX + 92} L{CX + 130} {NECK}Z', a.lin(d, c, d), 9); a.path(f'M{CX + 8} {NECK} V{HIP + 24} H{CX + 90} L{CX + 126} {NECK}Z', '#000000', opacity=.28); a.rect(CX - 94, HIP - 4, 188, 30, '#2A1C14', 4, stroke=INK, stroke_width=7); a.rect(CX - 20, HIP - 10, 40, 42, '#E8B83C', 5, stroke=INK, stroke_width=6)
        if slug in ('plasma', 'bypass'):
            for k in (-1, 1): a.out(f'M{CX + k * 92} {HIP - 40} L{CX + k * 60} {HIP + 20} L{CX + k * 100 + sway * 1.6:.0f} {HIP + 230} L{CX + k * 176 + sway * 1.6:.0f} {HIP + 190}Z', a.lin(c, d), 8)
    if slug == 'haemoglobin': a.out(f'M{CX - 80} 430 H{CX + 80} L{CX + 120} 840 H{CX - 120}Z', a.lin('#FFF6E8', '#C8B098'), 8); a.path(f'M{CX} 640 q-44 -52 -22 -68 q18 -10 22 12 q4 -22 22 -12 q22 16 -22 68Z', '#D8182E', stroke=INK, stroke_width=6)
    if slug == 'tourniquet':
        for q in range(5): y = 440 + q * 96; a.line(f'M{CX - 120 - q * 10} {y} Q{CX} {y + 60} {CX + 120 + q * 10} {y - 14}', INK, 34); a.line(f'M{CX - 120 - q * 10} {y} Q{CX} {y + 60} {CX + 120 + q * 10} {y - 14}', '#C8142A', 22)
    if slug == 'aorta': a.out(f'M{CX - 60} 420 H{CX + 60} L{CX + 80} 900 L{CX} 936 L{CX - 80} 900Z', a.lin('#C81A34', '#5A0814'), 8); [a.ell(CX, 480 + q * 84, 24, 24, '#FFD65A', stroke=INK, stroke_width=6) for q in range(5)]
    if slug == 'defibrillator': a.path(f'M{CX + 14} 420 L{CX - 50} 520 H{CX - 6} L{CX - 24} 596 L{CX + 52} 486 H{CX + 6}Z', '#FFF06A', stroke=INK, stroke_width=8)
    for (x, y), j, side in zip(shoulders, pose[:2], (-1, 1)):
        limb(a, x, y, j, 54 if slug != 'bruise' else 78, c, d); hand(a, slug, x + j[1][0], y + j[1][1], skin, side)
    out = a.png(1); out.alpha_composite(ALL[slug](t).png(.68), (CX - 174, 0)); return out

def tiny(t, pose='stand', run=0.0):
    """Snick is all envelope, and thin legs."""
    a = Art(W, H, t); s = math.sin(run * 6.283) * 60
    for k in (-1, 1): d = f'M{CX + k * 70} 640 L{CX + k * 80 + k * s:.0f} 780 L{CX + k * 90 - s:.0f} 930'; a.line(d, INK, 30); a.line(d, '#F4E8D0', 14); a.ell(CX + k * 90 - s + k * 16, 938, 48, 22, '#C8142A', stroke=INK, stroke_width=9)
    p = POSES[pose]
    for k, j in zip((-1, 1), p[:2]): x, y = CX + k * 190, 470; d = f'M{x} {y} L{x + j[0][0]:.0f} {y + j[0][1]:.0f} L{x + j[1][0]:.0f} {y + j[1][1]:.0f}'; a.line(d, INK, 28); a.line(d, '#F4E8D0', 13); a.ell(x + j[1][0], y + j[1][1], 30, 30, '#FFFFFF', stroke=INK, stroke_width=9)
    out = a.png(1); out.alpha_composite(ALL['nick'](t).png(1.1), (CX - 281, 130)); return out

def pair(t, one='stand', two='stand', gap=230):
    """The twins, each with a body of their own."""
    from PIL import ImageOps
    out = Image.new('RGBA', (W + gap * 2, H)); face = ALL['twins'](t).png(1.1); half = face.width // 2
    for k, pose, coat in ((-1, one, ('#D89A24', '#5A340C')), (1, two, ('#C8182E', '#4A0410'))):
        LOOK['twins'] = (coat[0], coat[1], '#2A2028', '#F0E8F0', 0); a = Art(W, H, t); c, d, legs, skin, _ = LOOK['twins']; p = POSES[pose] if isinstance(pose, str) else pose
        for x, j in zip((CX - 48, CX + 48), p[2:]): limb(a, x, HIP, j, 56, legs, '#0E0A10'); a.ell(x + j[1][0], HIP + j[1][1], 44, 22, '#1A141C', stroke=INK, stroke_width=8)
        a.out(f'M{CX - 110} {NECK} L{CX - 84} {HIP + 30} H{CX + 84} L{CX + 110} {NECK}Z', a.lin(d, c, d), 9)
        for x, j in zip((CX - 100, CX + 100), p[:2]): limb(a, x, NECK + 40, j, 48, c, d); a.ell(x + j[1][0], NECK + 40 + j[1][1], 24, 24, skin, stroke=INK, stroke_width=8)
        body = a.png(1); head = face.crop((0, 0, half, face.height)) if k < 0 else face.crop((half, 0, face.width, face.height)); body.alpha_composite(head, (CX - half // 2 + (20 if k < 0 else -20) - 10, NECK + 40 - int(face.height * .86)))
        out.alpha_composite(body, (gap + k * gap, 0))
    return out
