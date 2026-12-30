"""Paints what the README shows: the cover, the headings and the badge. Writes docs/art.
Usage: python tools/paint/shopfront.py, from the project's folder. Needs Pillow and fontconfig."""
import math, os, re, subprocess
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw, ImageFont
from films import R

OUT = 'docs/art/'
MONO = subprocess.run(['fc-match', '-f', '%{file}', 'monospace:bold'], capture_output=True, text=True).stdout
LETTERS = dict(B=['#####.', '##..##', '#####.', '##..##', '#####.'], L=['##....'] * 4 + ['######'], O=['.####.', '##..##', '##..##', '##..##', '.####.'], D=['####..', '##.##.', '##..##', '##.##.', '####..'],
               T=['######'] + ['..##..'] * 4, Y=['##..##', '##..##', '.####.', '..##..', '..##..'], P=['#####.', '##..##', '#####.', '##....', '##....'], E=['######', '##....', '####..', '##....', '######'])
LETTERS['0'] = LETTERS['O']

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

# Said over the hospital's loudspeaker in the game (src/tannoy.blood).
SAID = ['The lift is out of order. So is the man inside it.', 'Type O is in short supply. So are types Q, W, E, R and T.', 'Your call is important to us. You are ninth in the vein.']
TURN = 34
def cover(n, frames=TURN * len(SAID)):
    """The name, a pulse, and the loudspeaker typing itself out."""
    im = Image.new('RGB', (1280, 480), (8, 3, 6)); d = ImageDraw.Draw(im); s = 18; title(d, (1280 - 61 * s) // 2, 56, s, n % TURN, TURN)
    pts = [(x, 352 - 56 * beat(x / 320 - n * 2 / TURN)) for x in range(0, 1281)]
    for w, c in ((9, (20, 70, 44)), (4, (124, 255, 178))): d.line(pts, fill=c, width=w, joint='curve')
    words = SAID[n // TURN]; font = ImageFont.truetype(MONO, 27); part = words[:(n % TURN + 1) * 4]; x = (1280 - font.getlength(words)) / 2
    d.text((x, 432), part, font=font, fill=(232, 220, 220), anchor='ls')
    if len(part) < len(words) or n % 8 < 4: q = x + font.getlength(part) + 3; d.rectangle([q, 410, q + 14, 437], fill=(255, 59, 70))
    return im

def badge(name, left, right, colour):
    """Two halves of a label."""
    wl, wr = 14 + 7.3 * len(left), 16 + 7.6 * len(right); w = wl + wr
    open(f'{OUT}badge-{name}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w:.0f}" height="26" role="img" aria-label="{left} {right}"><rect width="{w:.0f}" height="26" rx="5" fill="#1A0A10"/><path d="M{wl:.0f} 0H{w - 5:.0f}a5 5 0 0 1 5 5v16a5 5 0 0 1-5 5H{wl:.0f}Z" fill="{colour}"/>'
        f'<g font-family="DejaVu Sans Mono,Menlo,Consolas,monospace" font-size="12" text-anchor="middle"><text x="{wl / 2:.0f}" y="17" fill="#F4C8D0">{left}</text><text x="{wl + wr / 2:.0f}" y="17" fill="#fff" font-weight="bold">{right}</text></g></svg>\n')

def letters():
    """The block letters the game itself writes with."""
    rows = re.findall(r'"([^"]+)" => \[((?:"[# ]+",? ?){5})\]', open('src/letters.blood').read()); return {k: re.findall(r'"([# ]+)"', v) for k, v in rows}

def heading(name, words):
    """A heading in blood, with a pulse running out of its last letter. It keeps still for those who ask for that."""
    font = letters() | {'W': ['##  ##', '##  ##', '######', '######', ' #  # ']}; cell, high, x, blocks = 5, 7, 2, ''
    for c in words:
        if c == ' ': x += 4 * cell; continue
        for r, row in enumerate(font[c]):
            for run in re.finditer('#+', row): blocks += f'<rect x="{x + run.start() * cell}" y="{10 + r * high}" width="{(run.end() - run.start()) * cell}" height="{high + .4}" fill="#{("FF3440", "F42A36", "E4202C", "D01824", "BA101C")[r]}"/>'
        for q, on in enumerate(font[c][-1]):
            if on == '#' and R(x + q) > .62: blocks += f'<rect x="{x + q * cell}" y="{10 + 5 * high}" width="{cell}" height="{4 + 9 * R(x, q):.0f}" fill="#A00C18"/>'
        x += 7 * cell
    start = x + 4; pts = ' '.join(f'{q},{38 - 27 * beat((q - start) / 170):.1f}' for q in range(start, 901, 2)); long = int((900 - start) * 1.75)
    open(f'{OUT}head-{name}.svg', 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 60" width="900" height="60" role="img" aria-label="{words.capitalize()}"><style>@keyframes d{{0%{{stroke-dashoffset:{long}}}75%,100%{{stroke-dashoffset:0}}}}@keyframes b{{0%,24%,100%{{opacity:1}}8%{{opacity:.72}}16%{{opacity:1}}}}.l{{stroke-dasharray:{long};animation:d 4s linear infinite}}.t{{animation:b 2s infinite}}@media (prefers-reduced-motion:reduce){{.l,.t{{animation:none;stroke-dasharray:none}}}}</style>'
        f'<g class="t" shape-rendering="crispEdges">{blocks}</g><polyline points="{pts}" fill="none" stroke="#E0142C" stroke-opacity=".22" stroke-width="2.5"/><polyline class="l" points="{pts}" fill="none" stroke="#F0243A" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/></svg>\n')

def film(name, ims, ms=100, quality=62, hold=0):
    times = [ms] * len(ims); times[-1] += hold; ims[0].save(OUT + name, save_all=True, append_images=ims[1:], duration=times, loop=0, quality=quality, method=4)

HEADINGS = [('trailer', 'NOW BLEEDING'), ('treatments', 'TREATMENTS'), ('band', 'THE BAND'), ('requirements', 'WHAT TO BRING'), ('admitted', 'GET ADMITTED')]
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    badge('blood', 'written in', 'Blood', '#8C0A20')
    for h in HEADINGS: heading(*h)
    with ProcessPoolExecutor(8) as p:
        covers = list(p.map(cover, range(TURN * len(SAID)))); film('cover.webp', covers, 110, 70); covers[TURN - 4].save(OUT + 'social.png', optimize=True)
