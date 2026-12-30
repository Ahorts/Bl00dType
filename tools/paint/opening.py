"""The film before the first visit: a paper cut, a keyboard, and what it wakes up. Seven shots, one function each.
Usage: python tools/paint/opening.py, from the project's folder. Writes src/opening_data.blood.
With --sheet FILE it only paints every fourth frame onto one picture; with --mp4 FILE it also makes a video (needs ffmpeg)."""
import math, os, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image, ImageChops, ImageFilter
from faces import AURA
from films import FPS, H, W, R, bolt, canvas, ease, letters, over, part, png, poly
from kit import Art, INK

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
    q = part(v, .15, 1); y = 344 - 38 * q; k = 1.25 - .55 * q; bob = 1.6 * sin(n * 1.1); a.open(transform=f'translate({330 - 8 * q:.1f} {y + bob:.1f}) scale({k:.3f})'); step = 6 * sin(n * 1.1)
    a.line(f'M-4 -14 L{-5 + step:.1f} 3 M4 -14 L{5 - step:.1f} 3', '#040208', 6); a.path('M-11 -48 Q0 -56 11 -48 L15 -10 H-15Z', '#07040C'); a.ell(0, -57, 7, 8, '#07040C'); a.line('M10 -44 L12 -80', '#040208', 2.4); a.path('M-26 -72 Q12 -112 48 -72 Q40 -78 30 -72 Q22 -79 12 -72 Q2 -79 -8 -72 Q-17 -79 -26 -72Z', '#0A0610'); a.line('M-26 -72 Q12 -112 48 -72', '#FF9A6A', 1.4, opacity=.7); a.line('M15 -10 L11 -48', '#FF9A6A', 1.2, opacity=.6)
    a.close(); a.close()
    im = over(canvas(), a); b = Art(W, H); g = down * 1.5
    for x, z in ((36, 1), (W - 36, -1)): b.rect(x - 20, 178 + g, 40, 260, '#050308'); b.path(f'M{x - 28} {180 + g} h56 l-12 -16 h-32Z', '#050308'); b.ell(x, 156 + g, 11, 11, '#050308'); [b.line(f'M{x + z * (30 + q * 16)} {330 + g} V{214 + g + q * 7}', '#050308', 4) for q in range(5)]; b.line(f'M{x} {240 + g} L{x + z * 100} {264 + g}', '#050308', 5)
    b.path(f'M-10 {60 + g * .8:.0f} Q50 {54 + g * .8:.0f} 96 {20 + g * .8:.0f} M30 {56 + g * .8:.0f} Q60 {76 + g * .8:.0f} 120 {70 + g * .8:.0f} M60 {44 + g * .8:.0f} Q70 {20 + g * .8:.0f} 66 {-10 + g * .8:.0f}', 'none', stroke='#050308', stroke_width=6, stroke_linecap='round')
    rain(b, n, 90, 34, '#A8B8E8', .5); rain(b, n, 26, 70, '#D8E0FF', .55, 20); over(im, b)
    return finish(closer(im, 1 + .34 * ease(part(v, .45, 1)), .5, .74), .8, 140)

# ---- 2. The form.
def finger(a, x, y, turn, s=1.0, bleeding=0.0):
    """A pointing hand from the right, with the first cut already under a plaster."""
    a.open(transform=f'translate({x:.0f} {y:.0f}) rotate({turn:.0f}) scale({s})'); skin = a.lin('#FFD8BC', '#E0A084', '#8C4A44'); a.path('M150 -48 H420 V84 H176 Q120 80 118 40 Q112 -30 150 -48Z', a.lin('#2A3654', '#121828'), stroke=INK, stroke_width=6)
    a.out('M4 -2 Q-4 -20 16 -24 L112 -34 Q158 -42 176 -10 L178 62 Q150 82 112 66 Q92 60 96 44 Q80 40 86 26 Q74 20 82 6 L18 14 Q4 14 4 -2Z', skin, 6); a.line('M96 44 Q118 48 130 40 M86 26 Q112 30 126 22 M82 6 Q104 8 118 0', INK, 4); a.path('M4 -4 Q0 -18 16 -20 L30 -21 Q22 -10 30 -2 L14 4Z', '#FFE8DC', stroke='#8C4A44', stroke_width=2)
    a.path('M50 -29 L78 -32 L82 8 L54 11Z', '#F0B878', stroke=INK, stroke_width=4); a.rect(58, -20, 16, 20, '#FFE4C0', 2); bleeding and a.path(f'M4 2 L30 {-8} L28 -3 Z', '#E0142C') ; a.close()

def paper(a, ticked=0.0):
    """The admission form, on a desk, under a lamp."""
    a.rect(0, 0, W, H, a.lin('#3A1C14', '#1C0A0A', a=20)); [a.line(f'M-10 {y} Q300 {y + 14 * sin(y)} 660 {y - 8}', '#10060A', 3, opacity=.6) for y in range(12, H, 30)]
    a.open(transform='rotate(-5 300 170)'); a.rect(136, 14, 330, 420, '#000000', 3, opacity=.5); a.rect(124, 2, 330, 420, a.lin('#E8D8BC', '#C4A888'), 2); a.rect(142, 18, 294, 30, '#8C1428', 2); a.text(289, 40, 'ADMISSION FORM', 20, '#FFF0E0')
    for k, (what, w) in enumerate((('Name', 190), ('Reason for visit', 116))): a.b.append(f'<text x="146" y="{76 + k * 28}" font-size="14" fill="#3A2028" font-family="DejaVu Serif">{what}</text>'); a.line(f'M{434 - w} {78 + k * 28} h{w}', '#8C7060', 1.5)
    for k, what in enumerate(('Paper cut', 'Something worse', 'Both')): y = 138 + k * 40; a.rect(150, y, 22, 22, '#FFFDF6', 2, stroke='#3A2028', stroke_width=3); a.b.append(f'<text x="186" y="{y + 18}" font-size="19" fill="#3A2028" font-family="DejaVu Serif" font-weight="bold">{what}</text>')
    if ticked:
        x, y = 161, 229; r = 21 * min(1, ticked * 2.2); a.path(poly([(x + r * (1.0 if q % 2 else .62 + .3 * R(q)) * cos(q * pi / 9), y + r * (1.0 if q % 2 else .62 + .3 * R(q, 1)) * sin(q * pi / 9)) for q in range(18)]) + 'Z', '#D0142A', stroke='#D0142A', stroke_width=6, stroke_linejoin='round'); a.ell(x - 5, y - 6, 5, 3, '#FF9AA0', opacity=.9)
        [a.ell(x + (30 + 26 * R(q)) * ticked ** .5 * cos(q * .9), y + (30 + 26 * R(q)) * ticked ** .5 * sin(q * .9), 2 + 3 * R(q, 2), 2 + 3 * R(q, 2), '#D0142A') for q in range(8)]
    a.close(); a.ell(200, 90, 420, 300, a.rad(('#FFD890', .2), ('#FFB04A', .06), ('#000000', 0))); a.path(f'M0 0H{W}V{H}H0Z', a.rad(('#000000', 0), ('#000000', .1), ('#04010A', .82), cx=.36, cy=.42, r=.72))

def form(n, v, t):
    a = Art(W, H)
    if v < .36: paper(a); q = ease(part(v, .02, .16)); w = part(v, .2, .36) ** 2; finger(a, 660 - 212 * q + 10 * w, 60 + 150 * w, -4, 1.0); return finish(closer(over(canvas(), a), 1.0 + .5 * v, .7, .5), .3, 215)
    if v < .43:
        k = part(v, .36, .43); a.rect(0, 0, W, H, '#070104'); g = 1 + 5 * (1 - k); a.path(f'M-10 236 L320 {168 - 4 * g:.0f} L650 82 L320 {168 + 4 * g:.0f}Z', '#FFFFFF'); a.path(f'M-10 244 L320 {176 + 3 * g:.0f} L650 90 L320 {176 - 2 * g:.0f}Z', '#E0142C'); [a.ell(320 + (R(q) - .5) * 520 * (.4 + k), 170 - (R(q) - .5) * 130 + (R(q, 1) - .6) * 130 * k, 3 + 8 * R(q, 2), 3 + 8 * R(q, 2), '#E0142C') for q in range(24)]; return finish(over(canvas(), a), .5, 150)
    if v < .72:
        # The drop takes its time.
        q = part(v, .43, .72); a.rect(0, 0, W, H, a.rad('#6A1020', '#2A0610', '#080106', r=.75)); [a.line(f'M{R(k) * W:.0f} {(R(k, 1) * 460 - n * 34) % 460 - 80:.0f} v{40 + 70 * R(k, 2):.0f}', '#FF8A7A', 2 + 2 * R(k, 3), opacity=.22) for k in range(26)]
        y = 156 + 12 * sin(q * 3); s = 1 + .5 * q; wob = 5 * sin(n * .9); a.glow(320, y + 10, 190, '#FF2A3C', .5); a.open(transform=f'translate(320 {y:.0f}) scale({s:.2f})')
        a.path(f'M0 -92 Q{14 + wob:.0f} -40 44 0 Q66 40 36 66 Q0 90 -36 66 Q-66 40 -44 0 Q{-14 + wob:.0f} -40 0 -92Z', a.lin('#FF5A5A', '#D0102A', '#5A0414')); a.path('M20 -20 Q58 40 28 62 Q56 26 20 -20Z', '#FF9A8A', opacity=.5)
        a.path('M-32 12 Q-38 40 -18 56 Q-28 34 -20 6Z', '#FFFFFF', opacity=.9); a.ell(-22, -8, 5, 8, '#FFFFFF', opacity=.9); a.open(opacity=.55, transform='translate(8 34) scale(.2)'); a.path('M-90 60 V-20 H-40 V-90 L0 -130 L40 -90 V-20 H90 V60Z', '#2A0210'); [a.rect(x, y2, 14, 20, '#FFD890') for x in (-74, -46, 34, 62) for y2 in (0, 30)]; a.rect(-6, -84, 12, 40, '#FFF0F0'); a.rect(-20, -70, 40, 12, '#FFF0F0'); a.close(); a.close(); return finish(over(canvas(), a), .55, 170)
    q = part(v, .72, 1); paper(a, max(.01, part(q, .12, .8))); return finish(closer(over(canvas(), a), 1.9 - .22 * ease(q), .3, .66), .3, 215)

# ---- 3. The doctor.
def keys(a, x, y, w, down=(), hot='#FF3B4C', name=''):
    """A keyboard on a table, seen from in front. `down` maps a key to how lit it is."""
    h = w * .34; top = w * .41; low = w * .5; a.out(f'M{x - top:.0f} {y - h / 2:.0f} H{x + top:.0f} L{x + low:.0f} {y + h / 2:.0f} V{y + h / 2 + w * .05:.0f} H{x - low:.0f} V{y + h / 2:.0f}Z', a.lin('#D8CCB8', '#8C8074', '#3A3038'), max(3, w * .012)); f = lambda u, r: (x + (u - .5) * 2 * (top + (low - top) * r) * .94, y - h / 2 + h * (.09 + .82 * r))
    for r in range(4):
        count = (12, 11, 10, 5)[r]
        for k in range(count):
            u, g = k / count, 1 / count
            if r == 3: u, g = ((0, .16), (.17, .1), (.28, .44), (.73, .1), (.84, .16))[k]
            r0, r1 = r / 4 + .02, r / 4 + .225; lit = down.get((r, k), 0) if down else 0; sink = .03 * bool(lit); p = [f(u + .008, r0 + sink), f(u + g - .008, r0 + sink), f(u + g - .006, r1 + sink), f(u + .006, r1 + sink)]
            a.path(poly(p) + 'Z', '#2A2228' if not lit else hot, stroke='#140C12', stroke_width=max(1, w * .004)); m = [f(u + .014, r0 + .012 + sink), f(u + g - .014, r0 + .012 + sink), f(u + g - .014, r1 - .045 + sink), f(u + .014, r1 - .045 + sink)]; a.path(poly(m) + 'Z', a.lin('#FFF0E0', '#C8B8A8') if not lit else '#FFE8E0')
            if lit: cx, cy = f(u + g / 2, (r0 + r1) / 2); a.glow(cx, cy, w * .13, hot, .85 * lit)

def doctor(n, v, t):
    a = Art(W, H); a.rect(0, 0, W, H, a.lin('#0C1C24', '#102A30', '#0A1016')); a.rect(40, 24, 150, 150, '#1C2C4A', 2, stroke='#060A10', stroke_width=8)
    for k in range(12): x, y = 48 + R(k) * 134, (R(k, 1) * 150 + n * 13) % 150 + 24; a.line(f'M{x:.0f} {y:.0f} v{min(16, 172 - y):.0f}', '#6A84B8', 2, opacity=.6)
    [a.rect(36, 30 + k * 18, 158, 8, '#0C161C') for k in range(9)]; a.line('M56 24 V176 M174 24 V176', '#0C161C', 2)
    # The machine that takes your pulse.
    a.out('M470 96 H604 V256 H470Z', a.lin('#5A6A6E', '#2A3438'), 6); a.rect(484, 110, 106, 66, '#04100C', 4, stroke=INK, stroke_width=5); a.line('M486 144 H530 L536 128 L544 162 L550 144 H560', '#2A6A48', 3); a.line('M588 112 L556 138 L572 146 L540 174 M556 138 L534 122 M572 146 L590 160', '#B8D0D0', 2.5); [a.ell(494 + k * 22, 194, 6, 6, '#C8303C' if k == 1 and n % 6 < 3 else '#1C2428', stroke=INK, stroke_width=3) for k in range(5)]; a.path('M604 236 q30 10 26 60', 'none', stroke='#10181C', stroke_width=7)
    a.open(transform='rotate(-7 536 220)'); a.rect(482, 204, 110, 34, '#FFF4DC', 1, stroke=INK, stroke_width=3); a.text(537, 219, 'OUT OF ORDER', 11, '#A81428'); a.text(537, 232, 'since spring', 9, '#3A2028'); a.close()
    if n % 13 in (3, 4, 5): [a.line(f'M556 138 l{(R(n, k) - .5) * 60:.0f} {(R(n, k + 5) - .7) * 50:.0f}', '#FFF0A8', 2.5) for k in range(6)]; a.glow(556, 138, 46, '#FFE07A', .8)
    lean = 14 * ease(part(v, .36, .62)); by = 4 * sin(t * 2 * pi) * .4 + lean; a.open(transform=f'translate(0 {by:.1f})')
    # Dr. B. Lood. The glasses never let you see in.
    a.out('M176 320 Q172 208 250 190 L286 178 H354 L390 190 Q468 208 464 320Z', a.lin('#E8E4E0', '#A8A4B0', '#5A5668'), 7); a.path('M330 178 L390 190 Q468 208 464 320 H356Z', '#0A1420', opacity=.34); a.out('M286 178 L320 236 L354 178 L340 160 H300Z', '#3A4A5A', 5); a.out('M312 196 L320 190 L328 196 L334 268 L320 286 L306 268Z', a.lin('#D8182E', '#5A0412'), 4); a.line('M250 190 L306 268 M390 190 L334 268', INK, 5)
    a.line('M282 184 Q270 250 296 270 M358 184 Q376 236 366 262', '#1C2430', 7); a.ell(366, 268, 11, 11, '#A8B4C0', stroke=INK, stroke_width=5); a.out('M296 146 L294 182 Q320 202 346 182 L344 146Z', '#C89480', 5); a.path('M296 160 Q320 182 344 160 V182 Q320 200 296 182Z', '#3A0716', opacity=.5)
    a.out('M264 96 Q262 36 320 34 Q378 36 376 96 Q376 146 348 164 Q320 178 292 164 Q264 146 264 96Z', a.lin('#F0C8AC', '#C08870'), 6); a.path('M328 34 Q378 36 376 96 Q376 146 348 164 Q334 172 326 172 Q350 110 328 34Z', '#2A0A1C', opacity=.42)
    a.out('M258 92 Q248 40 284 26 Q292 6 318 16 Q338 -2 356 20 Q390 26 382 92 Q376 66 360 58 Q352 70 336 56 Q316 70 298 54 Q276 62 258 92Z', a.lin('#D8D4DC', '#7A7488'), 6); a.line('M286 40 Q296 26 312 32 M330 28 Q346 24 356 38', '#5A5468', 3)
    shine = '#F4FCFF' if v > .1 else '#C8DCE4'
    for x in (294, 346): a.ell(x, 102, 21, 19, a.lin(shine, '#8CB4C4'), stroke=INK, stroke_width=6); q = (v * 2.2 - .2) * 60 - 20; a.open(clip_path=a.clip(f'M{x - 19} 102 a19 17 0 1 0 38 0 a19 17 0 1 0 -38 0Z')); a.path(f'M{x - 26 + q:.0f} 124 l16 -44 h9 l-16 44Z', '#FFFFFF'); a.close()
    a.line('M315 100 Q320 94 325 100 M273 98 L264 92 M367 98 L376 92', INK, 5); a.line('M318 112 L312 128 L322 130', '#7A3C34', 3.5); a.path('M292 142 Q306 128 320 138 Q334 128 348 142 Q334 146 320 144 Q306 146 292 142Z', '#A8A2B0', stroke=INK, stroke_width=4); say = v > .5 and n % 4 < 2; a.path(f'M306 150 Q320 {158 + 7 * say} 334 150 Q320 {153 - 2 * say} 306 150Z', '#3A0410', stroke=INK, stroke_width=3)
    a.rect(382, 236, 44, 15, '#FFF8E8', 2, stroke=INK, stroke_width=3); a.text(404, 247, 'B. LOOD', 8.5, '#A81428'); a.close()
    # The desk, the lamp, and what is pushed over it.
    a.rect(-10, 258, W + 20, 70, a.lin('#5A2C1C', '#2A100E')); a.line(f'M-10 258 H{W + 10}', '#A85A34', 3); a.path('M96 262 h56 l-8 -10 h-40Z', '#1C2A24', stroke=INK, stroke_width=4); a.line('M124 252 L112 196 L148 156', '#2C4438', 8); a.out('M126 152 L160 138 L196 176 Q168 196 138 188Z', a.lin('#2C8C5A', '#0C3C24'), 5); a.path('M142 188 L192 178 L330 270 L120 290Z', a.lin(('#FFF0B8', .5), ('#FFD070', .04))); a.glow(166, 184, 52, '#FFE8A0', .8)
    q = ease(part(v, .4, .82)); x, y, w = 320, 262 + 26 * q, 150 + 330 * q; im = over(canvas(), a); b = Art(W, H); b.ell(x, y + w * .19, w * .54, 12 + 6 * q, '#000000', opacity=.5); keys(b, x, y, w)
    for z in (-1, 1): hx, hy = x + z * w * .47, y - w * .1; b.line(f'M{x + z * 118:.0f} {250 + lean:.0f} Q{hx + z * 26:.0f} {hy - 46 + 10 * q:.0f} {hx + z * 8:.0f} {hy - 8:.0f}', INK, 44); b.line(f'M{x + z * 118:.0f} {250 + lean:.0f} Q{hx + z * 26:.0f} {hy - 46 + 10 * q:.0f} {hx + z * 8:.0f} {hy - 8:.0f}', '#C8C4CC' if z < 0 else '#8C8898', 33); [b.line(f'M{hx + z * 8:.0f} {hy - 6 + k * 7:.0f} l{-z * 22:.0f} {5 + k * 2}', INK, 13) or b.line(f'M{hx + z * 8:.0f} {hy - 6 + k * 7:.0f} l{-z * 22:.0f} {5 + k * 2}', '#E8B49A' if z < 0 else '#B8806C', 8) for k in range(4)]
    b.path(f'M0 0H{W}V{H}H0Z', b.rad(('#FFC870', .12), ('#000000', .02), ('#020408', .7), cx=.4, cy=.5, r=.75)); over(im, b); return finish(closer(im, 1.04 + .12 * ease(v), .5, .56), .6, 185)

# ---- 4. The first beat, and where it goes.
TYPED = [(2, (1, 3)), (5, (0, 7)), (8, (2, 5)), (10, (1, 8)), (12, (0, 2)), (14, (2, 2)), (15, (1, 6)), (16, (3, 2))]
def beat(x):
    for at, wide, high in ((-.16, .05, .12), (-.045, .014, -.14), (0, .02, 1), (.045, .016, -.32), (.24, .07, .2)):
        if abs(x - at) < wide * 2.6: x0 = (x - at) / wide; return high * math.exp(-x0 * x0)
    return 0
def typing(n, v, t):
    lit = {k: max(0, 1 - (n - at) / 4) for at, k in TYPED if 0 <= n - at < 4}; hot = ease(part(v, .1, 1)); a = Art(W, H); a.rect(0, 0, W, H, a.lin('#05030A', '#1C0610', '#3A0814')); a.ell(320, 150, 520, 190, a.rad(('#FF2A3C', .16 + .4 * hot), ('#8C0A20', .1), ('#000000', 0)))
    head = -20 + 700 * part(v, .05, .9); pts = [(x, 92 - 74 * sum(beat((x - 60 - at * 42) / 120) for at, _ in TYPED[::2])) for x in range(-10, int(head), 3)]
    if len(pts) > 2: d = poly(pts); c = '#7CFFB2' if v < .62 else '#FF4A5A'; a.line(d, c, 13, opacity=.2); a.line(d, c, 4.5); a.glow(pts[-1][0], pts[-1][1], 26, '#FFFFFF', .9)
    im = over(canvas(), a); b = Art(W, H); b.path('M320 180 C316 150 356 142 350 110 C346 84 380 70 386 -10', 'none', stroke='#0A060C', stroke_width=13); b.path('M320 180 C316 150 356 142 350 110 C346 84 380 70 386 -10', 'none', stroke='#3A2A34' if v < .85 else '#FF3B4C', stroke_width=6); keys(b, 320, 226, 600, lit)
    # Two hands, dark against the light they make.
    for z, base in ((-1, 176), (1, 464)):
        for k in range(4):
            fx = base + (k - 1.5) * 42; busy = any(0 <= n - at < 3 and abs((320 + ((key[1] + .5) / (12, 11, 10, 5)[key[0]] - .5) * 540) - fx) < 24 for at, key in TYPED); tip = 212 - (14 if k in (1, 2) else 4) + (10 if busy else -7 + 3 * sin(n * .9 + k + z)); d = f'M{base + (k - 1.5) * 26:.0f} 352 Q{fx + (k - 1.5) * 8:.0f} {tip + 60:.0f} {fx:.0f} {tip + 12:.0f}'; b.line(d, INK, 36); b.line(d, b.lin('#B86A5C', '#4A1C24'), 27); b.line(f'M{fx - 9:.0f} {tip + 44:.0f} Q{fx - 11:.0f} {tip + 22:.0f} {fx - 6:.0f} {tip + 8:.0f}', '#FF9A8A', 4, opacity=.35 + .5 * hot); b.path(f'M{fx - 8:.0f} {tip + 10:.0f} q8 -14 16 0 l-1 9 q-7 4 -14 0Z', '#F0B8A4', opacity=.85)
    return finish(closer(over(im, b), 1 + .1 * ease(v), .5, .6), .85, 160)

def floor(a, y, kind, near, n, seed):
    """One storey, cut open. Something in it notices."""
    wall = dict(ward='#22405A', lab='#1C4A40', chapel='#3A2456', stage='#5A2A1C', earth='#1C1014')[kind]; warm = ease(near); a.rect(0, y, W, 168, a.lin(wall, '#0C0A16')); a.rect(0, y, W, 168, '#C8142A', opacity=round(.42 * warm, 2))
    if kind == 'ward':
        for x in (60, 190, 430, 550): a.rect(x - 44, y + 116, 96, 12, '#C8D4DC', 3, stroke=INK, stroke_width=3); a.rect(x - 48, y + 92, 7, 62, '#5A6A78'); a.rect(x + 48, y + 104, 6, 50, '#5A6A78'); a.path(f'M{x - 26} {y + 116} Q{x} {y + 92 - 12 * warm:.0f} {x + 46} {y + 114} V{y + 118}H{x - 26}Z', '#8CA0B4', stroke=INK, stroke_width=3); a.ell(x - 32, y + 106 - 14 * warm, 10, 10, '#0A0610'); warm > .5 and [a.ell(x - 35 + q * 7, y + 104 - 14 * warm, 2, 2.6, '#FF5A4A') for q in (0, 1)]
    if kind == 'lab':
        for x in (46, 132, 440, 526): a.rect(x, y + 62, 72, 60, '#061410', 3, stroke='#8CA8A0', stroke_width=3); warm > .3 and [a.ell(x + 26 + q * 18, y + 100, 5, 6 * min(1, warm * 1.4), '#FF3B4C') for q in (0, 1)]; [a.line(f'M{x + q * 12} {y + 62} v60', '#8CA8A0', 2.4) for q in range(1, 6)]
        a.rect(20, y + 124, 210, 8, '#5A7A74'); a.rect(420, y + 124, 200, 8, '#5A7A74'); [a.path(f'M{x} {y + 34} h18 l-4 0 v12 l10 18 h-30 l10 -18 v-12Z', c, opacity=.8) for x, c in ((60, '#7CFFB2'), (112, '#FFB547'), (500, '#C85AFF'), (556, '#7CFFB2'))]
    if kind == 'chapel':
        for x in (86, 200, 440, 554): a.path(f'M{x - 30} {y + 128} V{y + 58} Q{x} {y + 8} {x + 30} {y + 58} V{y + 128}Z', a.lin('#FFB547', '#E0303C', '#5A2CC8'), stroke=INK, stroke_width=6, opacity=round(.5 + .5 * warm, 2)); a.line(f'M{x} {y + 34} V{y + 128} M{x - 30} {y + 84} H{x + 30}', INK, 5)
        a.path(f'M296 {y + 156} V{y + 96} Q246 {y + 60 - 10 * warm:.0f} 240 {y + 156}Z', '#0A0410'); a.ell(268, y + 78 - 8 * warm, 13, 15, '#0A0410'); warm > .4 and [a.ell(264 + q * 9, y + 77 - 8 * warm, 2.4, 3, '#FFD04A') for q in (0, 1)]
    if kind == 'stage':
        for x in range(0, W, 34): a.path(f'M{x} {y} q17 90 0 156 h34 q-17 -70 0 -156Z', a.lin('#A81428', '#4A0614'), stroke='#2A040C', stroke_width=3)
        for x in (120, 178, 462, 520): a.line(f'M{x} {y + 156} V{y + 58} M{x - 12} {y + 58} h24', '#C9D0DC', 4); a.rect(x - 18, y + 62 + 3 * sin(n + x), 13, 22, '#FF4A5A', 4, stroke=INK, stroke_width=2)
    if kind == 'earth':
        for k in range(26): a.ell(R(k, seed) * W, y + R(k, seed + 1) * 168, 12 + 24 * R(k, seed + 2), 7 + 10 * R(k, seed + 3), '#30202A', opacity=.8)
        for k in range(4): x = (70, 200, 450, 580)[k]; a.path(f'M{x - 20} {y + 70 + k * 9} q10 -9 22 0 q12 -9 22 0 q-9 9 -22 7 q-12 2 -22 -7Z', '#C8B8A8', opacity=.7)
    a.rect(0, y + 154, W, 16, a.lin('#4A3A44', '#1C1218')); a.line(f'M0 {y + 154} H{W}', '#8C6A74', 2)

def descent(n, v, t):
    kinds = ('ward', 'lab', 'chapel', 'stage', 'earth', 'earth'); go = part(v, 0, 1) ** 1.35; head = 60 + 860 * go; cam = max(0, head - 150); a = Art(W, H); a.open(transform=f'translate(0 {-cam:.0f})')
    for k, kind in enumerate(kinds): y = k * 170; -200 < y - cam < H + 20 and floor(a, y, kind, part(1 - abs(head - y - 90) / 150, 0, .7), n, k * 7)
    pipe = [(320, -40)] + [(320 + (34 if k % 2 else -34) * (k > 0), k * 170 + d) for k in range(6) for d in (-10, 160)] + [(320, 1200)]; pipe = [(x, y) for x, y in pipe if y > -41]; d = poly(pipe); a.line(d, INK, 24); a.line(d, a.lin('#8C8088', '#4A4048', a=0) if False else '#5A5058', 16); a.line(d, '#A89CA4', 4, transform='translate(-4 0)', opacity=.6)
    along = []; [along.extend((x0 + (x1 - x0) * q / 20, y0 + (y1 - y0) * q / 20) for q in range(20)) for (x0, y0), (x1, y1) in zip(pipe, pipe[1:])]; tail = [p for p in along if head - 230 < p[1] <= head]
    if len(tail) > 2: a.line(poly(tail), '#FF2A3C', 22, opacity=.4); a.line(poly(tail), '#FF4A5A', 12); a.line(poly(tail[-len(tail) // 2:]), '#FFE8E0', 6); x, y = tail[-1]; a.glow(x, y, 120, '#FF3B4C', .75); a.ell(x, y, 15, 17, '#FFF4F0')
    a.close(); im = over(canvas(), a); quick = go * 9
    if quick > 2: g = np.asarray(im.convert('RGB')).astype(float); g = sum(np.roll(g, -int(k * quick * .55), 0) for k in range(4)) / 4; im = Image.fromarray(g.astype('uint8'))
    return finish(im, .8, 160)

# ---- 5. The lock.
def bank(n, v, t):
    click = v >= .42; q = ease(part(v, .5, .95)); shake = 3 * sin(n * 2.6) * (part(v, .16, .4) > 0 and not click); a = Art(W, H); a.rect(0, 0, W, H, a.lin('#0A1C2C', '#123048', '#081018')); [a.rect(x, 0, 78, 262, '#0C2234', stroke='#061018', stroke_width=3) for x in range(-20, W, 80)]
    a.path(f'M0 262 H{W} V{H} H0Z', a.lin('#16303E', '#050A10')); [a.line(f'M{320 + k * 60} 262 L{320 + k * 150} {H}', '#081620', 3) for k in range(-6, 7)]
    for z in (-1, 1):
        a.line(f'M{320 + z * 150} 44 H{320 + z * 330}', '#7A94A4', 5)
        for k in range(4): x = 320 + z * (172 + k * 40); s = 3 * sin(n * .35 + k * 1.3 + z); a.line(f'M{x} 44 v14', '#A8C0CC', 3); a.path(f'M{x - 14 + s:.0f} 58 h28 q5 0 5 6 v38 q0 14 -14 16 h-10 q-14 -2 -14 -16 v-38 q0 -6 5 -6Z', a.lin('#F07A84', '#A8142A'), stroke=INK, stroke_width=4); a.rect(x - 9 + s, 70, 18, 16, '#FFF4EC', 1); a.text(x + s, 83, ('A', 'B', 'AB', 'O')[k], 11, '#A8142A'); a.line(f'M{x + s:.0f} 118 v12', '#C8303C', 3)
    a.rect(204, 14, 232, 254, '#050A10', 8); a.rect(196, 8, 248, 262, 'none', 10, stroke='#5A7484', stroke_width=12)
    if q: a.rect(206, 16, 228, 252, a.rad('#FFF0E0', '#FF5A4A', '#C8102A', '#3A0210', r=.8))
    im = over(canvas(), a); b = Art(W, H); wide = 228 * (1 - .46 * q); skew = 24 * q; x1 = 206 + wide
    door = f'M206 16 L{x1:.0f} {16 - skew * .5:.0f} V{268 + skew:.0f} L206 268Z'; b.path(door, b.lin('#C8D8E0', '#7A94A4', '#3A505E', a=20), stroke=INK, stroke_width=7); f = wide / 228
    b.path(f'M{206 + 18 * f:.0f} 34 L{x1 - 16 * f:.0f} {34 - skew * .4:.0f} V{250 + skew * .9:.0f} L{206 + 18 * f:.0f} 250Z', 'none', stroke='#4A6474', stroke_width=5); mx = 206 + 104 * f; b.path(f'M{mx - 46 * f:.0f} 58 h{92 * f:.0f} v34 h{-92 * f:.0f}Z', '#BCC8CC', stroke=INK, stroke_width=4); b.text(mx, 74, 'BLOOD BANK', 11 * f, '#8C0A20'); b.text(mx, 87, 'withdrawals only', 8.4 * f, '#2A3A44')
    [b.ell(206 + R(k) * wide, 20 + R(k, 1) * 26, 8 + 16 * R(k, 2), 5 + 6 * R(k, 3), '#F0FAFF', opacity=.5) for k in range(18)]; [b.path(f'M{210 + k * 24 * f:.0f} 20 l{4 * f:.1f} {16 + 20 * R(k):.0f} l{4 * f:.1f} {-16 - 20 * R(k):.0f}Z', '#E8F6FF', opacity=.75) for k in range(9)]
    b.rect(x1 - 30 * f, 120, 13 * f, 76, '#2A3C48', 5, stroke=INK, stroke_width=4)
    # The pulse gets here down the pipe over the door.
    hot = part(v, .02, .3); b.line('M320 -10 V10', '#5A5058', 14); hot and b.glow(320, 8, 60 * hot, '#FF3B4C', .8 * (1 - part(v, .4, .6)))
    lx, ly = x1 - 24 * f, 168; fall = part(v, .5, .74) ** 2; ly += 128 * fall; b.open(transform=f'translate({lx + shake - 26 * fall:.0f} {min(ly, 284):.0f}) rotate({-64 * fall + shake:.0f})'); up = 13 * click; b.path(f'M-15 2 V{-16 - up} Q-15 {-38 - up} 0 {-38 - up} Q15 {-38 - up} 15 {-16 - up} V{2 if not click else -10}', 'none', stroke=INK, stroke_width=15); b.path(f'M-15 2 V{-16 - up} Q-15 {-38 - up} 0 {-38 - up} Q15 {-38 - up} 15 {-16 - up} V{2 if not click else -10}', 'none', stroke='#DCE4EA', stroke_width=8)
    b.rect(-25, 0, 50, 42, b.lin('#FFD65A', '#B8741C') if hot < .6 else b.lin('#FF9A5A', '#D0142A'), 6, stroke=INK, stroke_width=6); b.path('M0 12 a6 6 0 0 1 4 11 l3 11 h-14 l3 -11 a6 6 0 0 1 4 -11Z', INK); hot > .3 and not click and b.glow(0, 20, 70, '#FF3B4C', .7 * hot); b.close()
    if click and v < .54: k = part(v, .42, .54); [b.line(f'M{lx + 34 * cos(g) * (1 + k):.0f} {168 + 34 * sin(g) * (1 + k):.0f} L{lx + 66 * cos(g) * (1 + k):.0f} {168 + 66 * sin(g) * (1 + k):.0f}', '#FFF4D8', 5 * (1 - k) + 1) for g in (r * pi / 5 for r in range(10))]
    if q:
        for k in range(7): g = -.42 + k * .14; b.path(f'M{x1:.0f} 140 L{x1 + 520 * cos(g):.0f} {140 + 520 * sin(g) - 20:.0f} L{x1 + 520 * cos(g):.0f} {140 + 520 * sin(g) + 20:.0f}Z', '#FF5A4A', opacity=round(.13 * q * (.6 + .4 * sin(n * .7 + k)), 3))
        for k in range(16): x = x1 - 90 + R(k) * 330 + n * 2; b.ell(x, 270 + 18 * R(k, 1), 40 + 50 * R(k, 2), 10 + 10 * R(k, 3), '#FF9AA0' if k % 2 else '#F0D8E0', opacity=round(.2 * q, 2))
        # Somebody takes hold of the door.
        g = ease(part(v, .7, .88))
        for k in range(4 if g else 0):
            y = 108 + k * 19; long = (30, 40, 38, 27)[k] * g; b.path(f'M{x1 - long + 4:.0f} {y - 6} L{x1 - long - 17 * g:.0f} {y + 5} L{x1 - long + 4:.0f} {y + 6}Z', '#F0E0D8', stroke=INK, stroke_width=3)
            for c, w, o in ((INK, 19, 1), ('#24101C', 13, 1), ('#FF4A5A', 2, .8)): b.line(f'M{x1 + 1:.0f} {y - (5 if w == 2 else 0)} H{x1 - long + 6:.0f}', c, w, opacity=o)
    return finish(closer(over(im, b), 1 + .32 * ease(part(v, 0, .42)) - .24 * ease(part(v, .5, .8)), .6, .55), .75, 175)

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
NAMES = ['Snick', 'Scabbard', 'Black-and-Blue Lou', 'Ratsputin', 'Jabberwock', 'The Count of Monte Cruor', 'Torniquemada', 'Plasmadeus', 'Thrombo &amp; Thrombina', 'Mother of All Globins', 'Aortaxerxes', 'Skipocrates', 'Leucrezia', 'Joltaire', 'Nosferatype', 'O Negative']
def roll(n, v, t):
    a = Art(W, H); a.rect(0, 0, W, H, a.lin('#1C2A2C', '#0C1416')); [a.line(f'M0 {y} H{W}', '#0A1214', 3) for y in range(20, H, 52)]; go = ease(part(v, 0, .5)); y0 = 60 - 494 * go; a.open(transform=f'rotate(1.6 320 160) translate(0 {y0:.0f})'); a.rect(128, -24, 400, 690, '#000000', 2, opacity=.5); a.rect(118, -34, 400, 690, a.lin('#E4D2B0', '#C8AC84'), 2); a.text(318, 4, 'STAFF', 26, '#8C1428'); a.line('M140 18 H496', '#8C1428', 3)
    for k, name in enumerate(NAMES): y = 52 + k * 32; a.b.append(f'<text x="152" y="{y}" font-size="19" fill="#2A1820" font-family="DejaVu Serif">{k + 1}.</text><text x="196" y="{y}" font-size="19" fill="#2A1820" font-family="DejaVu Serif">{name}</text>'); a.line(f'M148 {y + 9} H488', '#C8AC8C', 1)
    y = 52 + 16 * 32; a.b.append(f'<text x="152" y="{y}" font-size="19" fill="#2A1820" font-family="DejaVu Serif">17.</text>'); m = part(v, .5, .74); pts = [(200 + (q % 2) * (170 + 40 * R(q)) + 14 * R(q, 1), y - 18 + q * 1.15 + 5 * R(q, 2)) for q in range(int(20 * m) + 1)]
    len(pts) > 1 and a.line(poly(pts), '#14060A', 5.5); a.text(286, y, 'D r .', 19, '#2A1820', opacity=.0)
    torn = ease(part(v, .7, .84))
    if torn: a.path(f'M{300 - 62 * torn:.0f} {y - 6} L{270} {y - 6 - 12 * torn:.0f} L{296} {y - 6 - 7 * torn:.0f} L{318} {y - 6 - 15 * torn:.0f} L{300 + 66 * torn:.0f} {y - 8} L{332} {y - 4 + 9 * torn:.0f} L{304} {y - 6 + 7 * torn:.0f} L{276} {y - 6 + 13 * torn:.0f}Z', '#FF2A3C', stroke='#FFF8EC', stroke_width=2.5); a.glow(302, y - 6, 90 * torn, '#FF2A3C', .55 * torn)
    a.close(); a.path(f'M0 0H{W}V{H}H0Z', a.rad(('#FFE0A0', .06), ('#000000', .08), ('#020406', .88), cx=.48, cy=.5, r=.72)); return finish(closer(over(canvas(), a), 1 + 1.1 * ease(part(v, .5, 1)), .48, .5), .4, 205)

SHOTS = [(outside, 38), (form, 40), (doctor, 38), (typing, 20), (descent, 24), (bank, 34), (sixteen, 40), (roll, 34)]
STARTS = [sum(k for _, k in SHOTS[:i]) for i in range(len(SHOTS) + 1)]

def frame(n):
    i = max(k for k in range(len(SHOTS)) if STARTS[k] <= n); shot, long = SHOTS[i]; m = n - STARTS[i]; return shot(m, m / (long - 1), m / FPS % 1).convert('RGB')

if __name__ == '__main__':
    with ProcessPoolExecutor(os.cpu_count() // 2 or 1) as pool:
        if '--sheet' in sys.argv:
            q = list(pool.map(frame, range(0, STARTS[-1], 4))); o = Image.new('RGB', (6 * 324, (len(q) + 5) // 6 * 164)); [o.paste(im.resize((320, 160), Image.LANCZOS), (k % 6 * 324, k // 6 * 164)) for k, im in enumerate(q)]; o.save(sys.argv[sys.argv.index('--sheet') + 1]); sys.exit()
        film = list(pool.map(frame, range(STARTS[-1]), chunksize=4)); pngs = list(pool.map(png, film, [48] * len(film), chunksize=4))
    frames, colours = letters(film)
    with open('src/opening_data.blood', 'w') as out:
        out.write('/// Written by tools/paint/opening.py. Do not edit.\nnamespace bl00dtype.films\n\n/// The frame each shot of the opening starts on.\n')
        out.write(f'pub const SHOTS: [u64; {len(SHOTS)}] = {STARTS[:-1]}\n\npriv fn opening_pictures() -> Vec<str> {{\n    [' + ', '.join(f'"{d}"' for d in pngs) + '].to_vec()\n}\n\npriv fn opening_letters() -> Reel {\n    Reel { frames: [' + ', '.join(f'("{a}", "{b}")' for a, b in frames) + '].to_vec(), colours: [' + ', '.join('0x%06x' % c for c in colours) + '] }\n}\n')
    print(len(film), 'frames,', os.path.getsize('src/opening_data.blood') // 1024, 'KB')
    if '--mp4' in sys.argv: subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-', '-vf', 'scale=1280:640:flags=lanczos', '-pix_fmt', 'yuv420p', '-r', '30', sys.argv[sys.argv.index('--mp4') + 1]], input=b''.join(im.tobytes() for im in film), check=True)
