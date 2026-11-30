"""Arte vetorial do site (gerada aqui, nítida em qualquer tela)."""
import random, math

def r1(x):
    return f'{x:.1f}'.rstrip('0').rstrip('.')

def pinheiro(x, base, h, w, rng):
    """Pinheiro em 3 camadas, com leve assimetria."""
    pts = []
    tiers = 3
    top = base - h
    trunk = h * 0.08
    lvl = [top + (h - trunk) * f for f in (0, 0.38, 0.68, 1.0)]
    left, right = [], []
    for i in range(tiers):
        y0, y1 = lvl[i], lvl[i + 1]
        ww = w * (0.45 + 0.55 * (i + 1) / tiers) * (0.9 + 0.2 * rng.random())
        inner = ww * 0.42
        left += [(x - inner * (0.5 if i else 0.05), y0 + (h * 0.04 if i else 0)), (x - ww / 2, y1)]
        right += [(x + inner * (0.5 if i else 0.05), y0 + (h * 0.04 if i else 0)), (x + ww / 2 * (0.95 + 0.1 * rng.random()), y1)]
    tw = w * 0.07
    poly = [(x, top)] + [p for p in right] + [(x + tw, lvl[-1]), (x + tw, base + 2), (x - tw, base + 2), (x - tw, lvl[-1])] + left[::-1]
    return 'M' + ' L'.join(f'{r1(a)},{r1(b)}' for a, b in poly) + 'Z'

def fileira(x0, x1, base, hmin, hmax, wmul, n, seed, ondula=0):
    rng = random.Random(seed)
    d = []
    for i in range(n):
        x = x0 + (x1 - x0) * (i + rng.random() * 0.8) / n
        h = hmin + (hmax - hmin) * rng.random()
        b = base + ondula * math.sin(x / 140 + seed) + rng.random() * 8
        d.append(pinheiro(x, b, h, h * wmul, rng))
    return ' '.join(d)

def arvore_seca(x, base, h, esp, seed):
    """Árvore seca: galhos como traços que afinam."""
    rng = random.Random(seed)
    out = []
    def galho(x0, y0, ang, comp, w, n):
        x1 = x0 + math.cos(ang) * comp
        y1 = y0 - math.sin(ang) * comp
        cx = (x0 + x1) / 2 + (rng.random() - .5) * comp * .25
        cy = (y0 + y1) / 2 + (rng.random() - .5) * comp * .2
        out.append(f'<path d="M{r1(x0)},{r1(y0)} Q{r1(cx)},{r1(cy)} {r1(x1)},{r1(y1)}" stroke-width="{r1(w)}"/>')
        if n <= 0 or w < 1.2:
            return
        for k in range(2 if n > 1 else rng.choice([1, 2, 3])):
            na = ang + (rng.random() - .5) * 1.3 + (0.35 if k else -0.35)
            galho(x1, y1, na, comp * (0.62 + rng.random() * .15), w * 0.62, n - 1)
    galho(x, base, math.pi / 2 + (rng.random() - .5) * .15, h * 0.42, esp, 5)
    return '<g fill="none" stroke-linecap="round">' + ''.join(out) + '</g>'

def estrelas(w, h, n, seed, ymax=0.62):
    rng = random.Random(seed)
    return ''.join(f'<circle cx="{r1(rng.random()*w)}" cy="{r1(rng.random()*h*ymax)}" r="{r1(0.6+rng.random()*1.4)}" opacity="{r1(.3+rng.random()*.6)}"/>' for _ in range(n))

def grama(x0, x1, base, n, seed, alt=18):
    rng = random.Random(seed)
    d = []
    for i in range(n):
        x = x0 + (x1 - x0) * rng.random()
        b = base + rng.random() * 6
        for k in range(3):
            dx = (k - 1) * 4 + (rng.random() - .5) * 3
            hh = alt * (0.6 + rng.random() * .7)
            d.append(f'M{r1(x)},{r1(b)} Q{r1(x+dx*.4)},{r1(b-hh*.6)} {r1(x+dx)},{r1(b-hh)}')
    return ' '.join(d)

def cerca(xs, base, alt, incl_seed):
    rng = random.Random(incl_seed)
    postes, prev = [], None
    fios = []
    for x in xs:
        tilt = (rng.random() - .5) * 10
        b = base + rng.random() * 6
        postes.append(f'<path d="M{r1(x-4)},{r1(b)} L{r1(x-3+tilt)},{r1(b-alt)} L{r1(x+5+tilt)},{r1(b-alt-3)} L{r1(x+5)},{r1(b)}Z"/>')
        if prev:
            px, pb, pt = prev
            fios.append(f'M{r1(px+pt)},{r1(pb-alt*.72)} Q{r1((px+x)/2)},{r1(pb-alt*.6)} {r1(x+tilt)},{r1(b-alt*.72)}')
            fios.append(f'M{r1(px+pt*.5)},{r1(pb-alt*.38)} Q{r1((px+x)/2)},{r1(pb-alt*.28)} {r1(x+tilt*.5)},{r1(b-alt*.38)}')
        prev = (x, b, tilt)
    return ''.join(postes), ' '.join(fios)

def codigo_barras(seed, n=46, w=230, h=54):
    rng = random.Random(seed)
    x, bars = 0, []
    while x < w:
        bw = rng.choice([1, 1, 2, 2, 3, 4])
        if rng.random() > .38:
            bars.append(f'<rect x="{x}" y="0" width="{bw}" height="{h}"/>')
        x += bw + rng.choice([1, 2, 2, 3])
    return f'<svg class="barras" viewBox="0 0 {w} {h}" aria-hidden="true">' + ''.join(bars) + '</svg>'
