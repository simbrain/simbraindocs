"""Generate updateScalar.svg, updateArray.svg, and updateOrder.svg (network/updateLogic.md).

The first two follow the update figure in the Simbrain 4 paper: PSRs are summed into an input buffer, which couplings
also write to, and an update rule turns the buffer into a new activation. Dark boxes are the swappable rules, each with an
arrow to the part it changes.
"""
import math
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "src/assets/images"
HEAD = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Helvetica, Arial, sans-serif" font-size="15" fill="none" stroke="#222" stroke-width="1.5">'
MARK = '''  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="#222" stroke="none"/>
    </marker>
    <marker id="garrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M0,0 L10,5 L0,10 z" fill="#888" stroke="none"/>
    </marker>
  </defs>'''


def f(v): return f'{v:.1f}'.rstrip('0').rstrip('.')


def write(name, w, h, body):
    open(OUT / name, 'w').write('\n'.join([HEAD.format(w=w, h=h), MARK] + body + ['</svg>']) + '\n')


def edge(p, q, r1, r2):
    dx, dy = q[0]-p[0], q[1]-p[1]; d = math.hypot(dx, dy); ux, uy = dx/d, dy/d
    return (p[0]+ux*r1, p[1]+uy*r1), (q[0]-ux*r2, q[1]-uy*r2)


def line(p, q, gray=False):
    m = 'garrow' if gray else 'arrow'
    extra = ' stroke="#888" stroke-width="1"' if gray else ''
    return f'  <line x1="{f(p[0])}" y1="{f(p[1])}" x2="{f(q[0])}" y2="{f(q[1])}"{extra} marker-end="url(#{m})"/>'


def text(x, y, s, size=15, color='#222'):
    return f'  <text x="{f(x)}" y="{f(y)}" text-anchor="middle" fill="{color}" stroke="none" font-size="{size}">{s}</text>'


def label(x, y, s):
    return text(x, y, s, 13, '#666')


def rule(x, y, y_tip, s):
    """A rule object: a dark box centered at (x, y) with an arrow to the part it acts on, above or below it."""
    w, h = 6.5*len(s) + 14, 22
    up = y > y_tip
    start = y - h/2 if up else y + h/2
    return [f'  <rect x="{f(x - w/2)}" y="{f(y - h/2)}" width="{w}" height="{h}" rx="4" fill="#222" stroke="none"/>',
            text(x, y + 4.5, s, 12, '#fff'),
            line((x, start), (x, y_tip + (2 if up else -2)))]


def updateScalar():
    b = []
    srcs = [(40, 60), (40, 125), (40, 190)]
    psrs = [(270, 105), (270, 125), (270, 145)]
    for i, (p, q) in enumerate(zip(srcs, psrs)):
        s, e = edge(p, q, 20, 9)
        b.append(line(s, e))
        t = 0.45
        wx, wy = p[0] + t*(q[0]-p[0]), p[1] + t*(q[1]-p[1])
        b.append(f'  <circle cx="{f(wx)}" cy="{f(wy)}" r="10" fill="#fff"/>')
        b.append(text(wx, wy + 4, 'w', 12))
        if i == 2:
            b += rule(wx, 240, wy + 10, 'learning rule')
    for x, y in srcs:
        b.append(f'  <circle cx="{x}" cy="{y}" r="20" fill="#fff"/>')
        b.append(text(x, y + 5, 'a'))
    for x, y in psrs:
        b.append(f'  <circle cx="{x}" cy="{y}" r="7"/>')
    b.append(label(270, 85, 'PSRs'))
    b += rule(270, 240, 152, 'spike responder')
    b.append(line((280, 125), (318, 125)))
    b.append('  <rect x="320" y="111" width="28" height="28" rx="4"/>')
    b.append(text(334, 130, '+'))
    b.append(line((348, 125), (388, 125)))
    b.append('  <rect x="390" y="95" width="110" height="60" rx="6"/>')
    b.append(text(445, 121, 'input'))
    b.append(text(445, 139, 'buffer'))
    b.append(label(445, 40, 'coupling'))
    b.append(line((445, 48), (445, 93)))
    b.append(line((500, 125), (553, 125)))
    b.append('  <circle cx="580" cy="125" r="25" fill="#fff"/>')
    b.append(text(580, 130, 'a'))
    b += rule(580, 240, 150, 'update rule')
    write('updateScalar.svg', 640, 255, b)


def column(x, y, w, h, n=4):
    s = [f'  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#fff"/>']
    for i in range(1, n):
        yy = y + i*h/n
        s.append(f'  <line x1="{x}" y1="{f(yy)}" x2="{x+w}" y2="{f(yy)}" stroke="#999" stroke-width="1"/>')
    return s


def grid(x, y, w, h, n=4):
    s = column(x, y, w, h, n)
    for i in range(1, n):
        xx = x + i*w/n
        s.append(f'  <line x1="{f(xx)}" y1="{y}" x2="{f(xx)}" y2="{y+h}" stroke="#999" stroke-width="1"/>')
    return s


def updateArray():
    b = []
    H = 72; cw = 26; gw = 72
    xs = {'A': 20, 'W': 92, 'P': 210, 'S': 328}
    rows = [60, 175]
    for y in rows:
        b += column(xs['A'], y, cw, H)
        b += grid(xs['W'], y, gw, H)
        b += grid(xs['P'], y, gw, H)
        b += column(xs['S'], y, cw, H)
        m = y + H/2
        b.append(line((xs['A'] + cw, m), (xs['W'] - 2, m)))
        b.append(line((xs['W'] + gw, m), (xs['P'] - 2, m)))
        b.append(line((xs['P'] + gw, m), (xs['S'] - 2, m)))
    plus = (420, 153)
    for y in rows:
        m = y + H/2
        b.append(f'  <path d="M{xs["S"]+cw},{f(m)} C{plus[0]-30},{f(m)} {plus[0]-40},{plus[1]} {plus[0]-16},{plus[1]}" marker-end="url(#arrow)"/>')
    b.append(f'  <rect x="{plus[0]-14}" y="{plus[1]-14}" width="28" height="28" rx="4"/>')
    b.append(text(plus[0], plus[1] + 5, '+'))
    bx, ox = 480, 560
    by = plus[1] - H/2
    b.append(line((plus[0] + 14, plus[1]), (bx - 2, plus[1])))
    b += column(bx, by, cw, H)
    b.append(line((bx + cw, plus[1]), (ox - 2, plus[1])))
    b += column(ox, by, cw, H)
    b.append(label(bx + cw/2, by - 52, 'coupling'))
    b.append(line((bx + cw/2, by - 44), (bx + cw/2, by - 2)))
    b += rule(xs['W'] + gw/2, 22, 58, 'learning rule')
    b += rule(xs['P'] + gw/2, 22, 58, 'spike responder')
    b += rule(ox + cw/2, 22, by - 2, 'update rule')
    ly = rows[1] + H + 22
    for x, s in [(xs['A'] + cw/2, 'input'), (xs['W'] + gw/2, 'weights'), (xs['P'] + gw/2, 'PSRs'),
                 (xs['S'] + cw/2, 'sums'), (bx + cw/2, 'buffer'), (ox + cw/2, 'output')]:
        b.append(label(x, ly, s))
    write('updateArray.svg', 630, ly + 12, b)


def updateOrder():
    """A three-neuron chain, bottom to top, at the start and after one iteration under two update orders. The bottom
    neuron is clamped (thick border). Small squares number the updates, and a curved arrow runs from the first update
    to the second."""
    b = []
    R = 18; ys = [215, 145, 75]; sq = 18
    cols = [(50, [1, 0, 0], None), (170, [1, 1, 1], [None, 1, 2]), (300, [1, 1, 0], [None, 2, 1])]
    b.append(text(50, 28, 'start', 14, '#666'))
    b.append(text(250, 28, 'after one iteration', 14, '#666'))
    for x, vals, steps in cols:
        for p, q in zip(ys, ys[1:]):
            b.append(line((x, p - R), (x, q + R + 2)))
        for i, (y, v) in enumerate(zip(ys, vals)):
            sw = ' stroke-width="3.5"' if i == 0 else ''
            b.append(f'  <circle cx="{x}" cy="{y}" r="{R}" fill="#fff"{sw}/>')
            b.append(text(x, y + 5, v))
        if not steps:
            continue
        sx = x + R + 12
        for y, s in zip(ys, steps):
            if s:
                b.append(f'  <rect x="{sx}" y="{y - sq/2}" width="{sq}" height="{sq}" stroke="#888" stroke-width="1"/>')
                b.append(text(sx + sq/2, y + 4, s, 12, '#666'))
        y1, y2 = (ys[steps.index(1)], ys[steps.index(2)])
        d = 1 if y2 > y1 else -1
        a = (sx + sq + 2, y1 + d*4); e = (sx + sq + 3, y2 - d*4); cx = sx + sq + 26
        b.append(f'  <path d="M{f(a[0])},{f(a[1])} C{cx},{f(a[1])} {cx},{f(e[1])} {f(e[0])},{f(e[1])}" stroke="#888" stroke-width="1" marker-end="url(#garrow)"/>')
    write('updateOrder.svg', 380, 240, b)


updateScalar()
updateArray()
updateOrder()
