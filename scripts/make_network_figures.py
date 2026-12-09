"""Generate feedForward.svg (network/subnetworks/feedForward.md), synapseConventions.svg (network/synapses/index.md),
neuronConventions.svg (network/neurons/index.md),
polarity.svg (the polarity section of network/neurons/index.md),
and oneToOneVertical/Horizontal/Bidirectional.svg (network/connections/oneToOne.md).
"""
import math
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "src/assets/images"
HEAD = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Helvetica, Arial, sans-serif" font-size="15" fill="none" stroke="#222" stroke-width="1.5">'
MARK = '''  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#222" stroke="none"/>
    </marker>
  </defs>'''

def edge(p, q, r1, r2, gap=0):
    dx, dy = q[0]-p[0], q[1]-p[1]; d = math.hypot(dx, dy); ux, uy = dx/d, dy/d
    return (p[0]+ux*r1, p[1]+uy*r1), (q[0]-ux*(r2+gap), q[1]-uy*(r2+gap))

def write(name, w, h, body, marker=False):
    s = [HEAD.format(w=w, h=h)] + ([MARK] if marker else []) + body + ['</svg>']
    open(OUT / name, 'w').write('\n'.join(s) + '\n')

def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')

# Feedforward: free neurons, input at bottom, hidden layer larger than both
R = 14; sp = 44; cx = 140
layers = [(3, 200, 'Input'), (4, 120, 'Hidden'), (2, 40, 'Output')]
pos = [[(cx + (i - (n-1)/2)*sp, y) for i in range(n)] for n, y, _ in layers]
body = []
for a, b in zip(pos, pos[1:]):
    for p in a:
        for q in b:
            s, e = edge(p, q, R, R)
            body.append(f'  <line x1="{f(s[0])}" y1="{f(s[1])}" x2="{f(e[0])}" y2="{f(e[1])}" stroke="#444" stroke-width="1"/>')
for row in pos:
    for x, y in row:
        body.append(f'  <circle cx="{f(x)}" cy="{y}" r="{R}" fill="#fff"/>')
for (n, y, label) in layers:
    body.append(f'  <text x="245" y="{y+5}" fill="#666" stroke="none" font-size="14">{label}</text>')
write('feedForward.svg', 320, 225, body)

# Synapses: source below target, disc size shows strength, color shows sign
R = 20; ty, sy = 35, 120; body = []
for x, r, color, label in [(50, 10, '#C0392B', '0.8'), (150, 6.5, '#2C6FB5', '−0.3'), (250, 5, '#BFBFBF', '0')]:
    body.append(f'  <line x1="{x}" y1="{sy-R}" x2="{x}" y2="{ty+R}" stroke="#444" stroke-width="1"/>')
    body.append(f'  <circle cx="{x}" cy="{ty+R}" r="{r}" fill="{color}" stroke="none"/>')
    body.append(f'  <circle cx="{x}" cy="{ty}" r="{R}" fill="#fff"/>')
    body.append(f'  <circle cx="{x}" cy="{sy}" r="{R}" fill="#fff"/>')
    body.append(f'  <text x="{x+r+5:g}" y="{ty+R+15}" fill="#666" stroke="none" font-size="13">{label}</text>')
write('synapseConventions.svg', 300, 150, body)

# Neurons: fill shows activation (light-theme colors, blended from the neutral gray as Simbrain does); border width
# shows clamping, border color polarity, and a square an activity generator
R = 20; body = []
for x, color, label in [(55, '#DB7770', '0.8'), (165, '#A1BADB', '−0.5'), (275, '#F2F2F2', '0')]:
    body.append(f'  <circle cx="{x}" cy="35" r="{R}" fill="{color}"/>')
    body.append(f'  <text x="{x}" y="40" text-anchor="middle" fill="#222" stroke="none" font-size="14">{label}</text>')
body.append(f'  <circle cx="55" cy="115" r="{R}" fill="#F2F2F2" stroke-width="3.5"/>')
body.append(f'  <circle cx="165" cy="115" r="{R}" fill="#F2F2F2" stroke="#D5584F" stroke-width="2.5"/>')
body.append(f'  <rect x="{275-R}" y="{115-R}" width="{2*R}" height="{2*R}" fill="#F2F2F2"/>')
for x in (55, 165, 275):
    body.append(f'  <text x="{x}" y="120" text-anchor="middle" fill="#222" stroke="none" font-size="14">0</text>')
for x, label in [(55, 'clamped'), (165, 'excitatory'), (275, 'activity generator')]:
    body.append(f'  <text x="{x}" y="157" text-anchor="middle" fill="#666" stroke="none" font-size="13">{label}</text>')
write('neuronConventions.svg', 340, 170, body)

# One to one
R = 16
def pairs(name, srcs, tgts, w, h, both=False):
    body = []
    for p, q in zip(srcs, tgts):
        s, e = edge(p, q, R, R, 2)
        if both:
            s, _ = edge(q, p, R, R, 2); s, e = _, e
        extra = ' marker-start="url(#arrow)"' if both else ''
        body.append(f'  <line x1="{f(s[0])}" y1="{f(s[1])}" x2="{f(e[0])}" y2="{f(e[1])}" marker-end="url(#arrow)"{extra}/>')
    for x, y in srcs + tgts:
        body.append(f'  <circle cx="{x}" cy="{y}" r="{R}"/>')
    write(name, w, h, body, marker=True)

xs = [40, 110, 180]
pairs('oneToOneVertical.svg', [(x, 120) for x in xs], [(x, 30) for x in xs], 220, 150)
ys = [30, 80, 130]
pairs('oneToOneHorizontal.svg', [(30, y) for y in ys], [(150, y) for y in ys], 180, 160)
pairs('oneToOneBidirectional.svg', [(30, y) for y in ys], [(150, y) for y in ys], 180, 160, both=True)

# Polarity: border color of the source (Simbrain's hot and cool node colors) and the sign of its outgoing weights
R = 16; body = []
for cx, border, discs, name in [(60, '#D5584F', ['#C0392B', '#C0392B'], 'excitatory'),
                                (190, '#5082C4', ['#2C6FB5', '#2C6FB5'], 'inhibitory'),
                                (320, '#222', ['#C0392B', '#2C6FB5'], 'none')]:
    src = (cx, 125)
    for (tx, d) in zip((cx - 30, cx + 30), discs):
        s_, e = edge(src, (tx, 35), R, R + 5)
        body.append(f'  <line x1="{f(s_[0])}" y1="{f(s_[1])}" x2="{f(e[0])}" y2="{f(e[1])}" stroke="#444" stroke-width="1"/>')
        body.append(f'  <circle cx="{f(e[0])}" cy="{f(e[1])}" r="5" fill="{d}" stroke="none"/>')
        body.append(f'  <circle cx="{tx}" cy="35" r="{R}" fill="#fff"/>')
    width = '' if border == '#222' else ' stroke-width="2.5"'
    body.append(f'  <circle cx="{cx}" cy="125" r="{R}" fill="#fff" stroke="{border}"{width}/>')
    body.append(f'  <text x="{cx}" y="172" text-anchor="middle" fill="#666" stroke="none" font-size="13">{name}</text>')
write('polarity.svg', 380, 182, body)
