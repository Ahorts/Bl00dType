"""Paints what the README shows: the cover, the badges, the heart line, the cast and the clips. Writes docs/art.
Usage: python tools/paint/shopfront.py, from the project's folder. Needs Pillow and rsvg-convert."""
import math, os, re
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw
import bloods  # Adds the people behind the blood types.
from bodies import person, tiny
from faces import ALL, AURA
from films import FRAMES, R, frame, put
from kit import Art
from presence import presence

OUT = 'docs/art/'
BOSSES = ['nick', 'scab', 'bruise', 'rat', 'needle', 'systolic', 'tourniquet', 'plasma', 'twins', 'haemoglobin', 'aorta', 'bypass', 'leucocyte', 'defibrillator', 'nosferatype', 'donor']
LETTERS = dict(B=['#####.', '##..##', '#####.', '##..##', '#####.'], L=['##....'] * 4 + ['######'], O=['.####.', '##..##', '##..##', '##..##', '.####.'], D=['####..', '##.##.', '##..##', '##.##.', '####..'],
               T=['######'] + ['..##..'] * 4, Y=['##..##', '##..##', '.####.', '..##..', '..##..'], P=['#####.', '##..##', '#####.', '##....', '##....'], E=['######', '##....', '####..', '##....', '######'])
LETTERS['0'] = LETTERS['O']

def fact(path, key): return re.search(rf'^{key} (.+)$', open(path).read(), re.M)[1]

def beat(x):
    """The heart line, one beat to a unit."""
    x %= 1
    for at, wide, high in ((.18, .05, .12), (.31, .014, -.14), (.35, .02, 1), (.395, .016, -.3), (.62, .07, .2)):
        if abs(x - at) < wide * 2.5: return high * math.exp(-((x - at) / wide) ** 2)
    return 0

def title(d, x0, y0, s, n, frames):
    """The name in blocks, bleeding."""
    x = x0
    for k, c in enumerate('BL00DTYPE'):
        for r, row in enumerate(LETTERS[c]):
            for q, on in enumerate(row):
                if on == '#': f = r / 5; d.rectangle([x + q * s, y0 + r * 21, x + q * s + s - 1, y0 + r * 21 + 20], fill=(int(255 - 70 * f), int(44 - 34 * f), int(52 - 30 * f)))
        for q, on in enumerate(LETTERS[c][-1]):
            if on == '#' and R(k * 7 + q) > .35:
                long = s * (1 + 3.4 * R(k, q + 3)) * (.75 + .25 * math.sin(2 * math.pi * (n / frames + R(k, q)))); d.rectangle([x + q * s, y0 + 105, x + q * s + s - 1, y0 + 105 + long], fill=(176, 8, 30))
                fall = (n / frames + R(k, q + 9)) % 1
                if R(k, q + 5) > .6: y = y0 + 105 + long + fall * 110; d.rectangle([x + q * s + 2, y, x + q * s + s - 3, y + s], fill=(200, 14, 36))
        x += 7 * s

CROWD = [('rat', 'guard', 66, 250), ('needle', 'throw', 186, 310), ('bruise', 'guard', 304, 300), ('aorta', 'stand', 1118, 330), ('systolic', 'lean', 862, 330), ('leucocyte', 'stand', 984, 300), ('scab', 'stand', 424, 330),
         ('bypass', 'point', 1218, 270), ('nosferatype', 'rise', 758, 350), ('defibrillator', 'rise', 538, 320), ('donor', 'rise', 648, 372)]
def cover(n, frames=20):
    t = n / frames; im = Image.new('RGBA', (1280, 640)); a = Art(1280, 640, t)
    a.rect(0, 0, 1280, 640, a.lin('#0C0308', '#2A0612', '#7A0A20', '#C81C34')); a.ell(640, 372, 236, 236, a.rad('#FFF0E0', '#FFB0A0', '#E0304A')); a.glow(640, 372, 380, '#FF3B4C', .5)
    for x in range(-10, 1290, 44): h = 60 + 120 * R(x); a.rect(x, 560 - h, 45, h + 90, '#1C040C'); [a.rect(x + 8 + q * 14, 570 - h + r * 20, 6, 9, '#FF9A5A', opacity=.75) for q in range(2) for r in range(int(h // 24)) if R(x + q, r) > .6]
    im.alpha_composite(a.png(1))
    for slug, pose, x, high in CROWD: put(im, person(slug, pose, t), high, x, 566)
    put(im, tiny(t, 'stand'), 120, 366, 572)
    d = ImageDraw.Draw(im); s = 15; title(d, (1280 - 61 * s) // 2, 26, s, n, frames)
    d.rectangle([0, 562, 1280, 640], fill=(10, 4, 8)); pts = [(x, 606 - 34 * beat(x / 128 - n / frames)) for x in range(0, 1281, 1)]
    for w, c in ((9, (20, 70, 44)), (4, (124, 255, 178))): d.line(pts, fill=c, width=w, joint='curve')
    return im.convert('RGB')

def poster(slug):
    """One face for the line-up, with their name and speed."""
    path = f'bosses/{slug}.boss'; a = ALL[slug](.2); face = presence(a.png(1).convert('RGBA'), AURA[slug], .2, seed=sum(map(ord, slug)) % 40); im = Image.new('RGBA', (300, 356), (16, 6, 12, 255)); b = Art(300, 356)
    b.rect(0, 0, 300, 356, b.lin('#2A0A18', '#0E0408')); im.alpha_composite(b.png(1)); im.alpha_composite(face.resize((292, 292), Image.LANCZOS), (4, 0)); c = Art(300, 356); c.rect(0, 286, 300, 70, '#0E0408'); c.rect(0, 284, 300, 4, AURA[slug])
    name = fact(path, '@name').replace('&', '&amp;'); c.text(150, 315, name, min(24, 480 // len(name)), '#FFF1F1'); c.text(150, 342, fact(path, '@bpm') + ' BPM', 19, AURA[slug]); im.alpha_composite(c.png(1)); return im.convert('RGB')

def badge(name, left, right, colour, beats=False):
    """Two halves of a label. One of them has a pulse."""
    wl, wr = 14 + 7.3 * len(left), 16 + 7.6 * len(right); w = wl + wr
    move = '<style>@keyframes b{0%,100%{opacity:1}50%{opacity:.55}}.b{animation:b 1.2s ease-in-out infinite}@media (prefers-reduced-motion:reduce){.b{animation:none}}</style>' if beats else ''
    open(f'{OUT}badge-{name}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="26" role="img" aria-label="{left}: {right}">{move}<rect width="{w:.0f}" height="26" rx="5" fill="#1A0A10"/><path d="M{wl:.0f} 0H{w - 5:.0f}a5 5 0 0 1 5 5v16a5 5 0 0 1-5 5H{wl:.0f}Z" fill="{colour}" class="b"/>'
        f'<g font-family="DejaVu Sans Mono,Menlo,Consolas,monospace" font-size="12" text-anchor="middle"><text x="{wl / 2:.0f}" y="17" fill="#F4C8D0">{left}</text><text x="{wl + wr / 2:.0f}" y="17" fill="#fff" font-weight="bold">{right}</text></g></svg>\n')

def pulse():
    """A heart line to put between sections. It draws itself, and stays still for those who ask for that."""
    pts = ' '.join(f'{x},{24 - 18 * beat(x / 150):.1f}' for x in range(0, 901, 2))
    open(f'{OUT}pulse.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 40" width="900" height="40" role="img" aria-label="A heartbeat"><style>@keyframes d{{0%{{stroke-dashoffset:1400}}70%,100%{{stroke-dashoffset:0}}}}.l{{stroke-dasharray:1400;animation:d 5s linear infinite}}@media (prefers-reduced-motion:reduce){{.l{{animation:none;stroke-dasharray:none}}}}</style>'
        f'<polyline points="{pts}" fill="none" stroke="#E0142C" stroke-opacity=".25" stroke-width="2"/><polyline class="l" points="{pts}" fill="none" stroke="#E0142C" stroke-width="2.5" stroke-linejoin="round"/></svg>\n')

def film(name, ims, ms=100, quality=62, hold=0):
    times = [ms] * len(ims); times[-1] += hold; ims[0].save(OUT + name, save_all=True, append_images=ims[1:], duration=times, loop=0, quality=quality, method=4)

CLIPS = ['donor', 'nosferatype', 'nick', 'bypass', 'aorta', 'rat']
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for b in (('pulse', 'pulse', 'rising', '#C8142C', True), ('verdict', 'side effects', 'several', '#8A2CB8'), ('doctor', 'approved by', '0 doctors', '#B8541C'), ('bosses', 'bosses', '16, all rude', '#0C7A6A'), ('blood', 'written in', 'Blood', '#8C0A20'), ('bpm', 'BPM', 'is just WPM, but worse', '#2C5CB8')): badge(*b)
    pulse()
    with ProcessPoolExecutor(8) as p:
        covers = p.map(cover, range(20)); faces = p.map(poster, BOSSES); clips = p.map(frame, [(s, n) for s in CLIPS for n in range(FRAMES)], chunksize=5)
        covers = list(covers); film('cover.webp', covers, 100, 70); covers[0].save(OUT + 'social.png', optimize=True)
        wall = Image.new('RGB', (4 * 308 + 8, 4 * 364 + 8), (6, 2, 5))
        for i, f in enumerate(faces): wall.paste(f, (8 + i % 4 * 308, 8 + i // 4 * 364))
        wall.save(OUT + 'cast.webp', quality=86, method=6); clips = list(clips)
        for i, s in enumerate(CLIPS): film(f'film-{s}.webp', clips[i * FRAMES:(i + 1) * FRAMES], hold=900)
