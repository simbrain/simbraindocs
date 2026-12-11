"""Generate the wand figures: wandStroke.svg and wandShiftErase.svg (network/wand/index.md),
wandConnectFromSelection.svg (network/wand/connectFromSource.md), and wandConnectToNeighbors.svg
(network/wand/connectToNeighbors.md).

A stroke is a light gray band, with the wand cursor (an outlined circle) or a dashed arrow at its end. Red fill is activation, as in
neuronConventions.svg.
"""
import math
from docfig import write, trim, disc, label, text, path, f, GRAY

R = 10          # neuron radius
WAND = 20       # wand radius
SP = 40         # grid spacing
OFF = '#F2F2F2'
ON = '#DB7770'
BAND = '#E4E4E4'


def neuron(x, y, fill=OFF):
    return f'  <circle cx="{f(x)}" cy="{f(y)}" r="{R}" fill="{fill}"/>'


def band(d):
    return f'  <path d="{d}" stroke="{BAND}" stroke-width="{2*WAND}" stroke-linecap="round" stroke-linejoin="round"/>'


def cursor(x, y):
    return f'  <circle cx="{f(x)}" cy="{f(y)}" r="{WAND}"/>'


def synapse(p, q):
    """A new synapse from p to q, with its weight disc at q."""
    s, e = trim(p, q, R, R + 4)
    return [f'  <line x1="{f(s[0])}" y1="{f(s[1])}" x2="{f(e[0])}" y2="{f(e[1])}" stroke="#444" stroke-width="1"/>',
            disc(e[0], e[1], 4, '#C0392B')]


def seg(a, b, n=100):
    return [(a[0] + (b[0]-a[0])*t/n, a[1] + (b[1]-a[1])*t/n) for t in range(n + 1)]


def quad(a, c, b, n=100):
    ts = [i/n for i in range(n + 1)]
    return [((1-t)**2*a[0] + 2*(1-t)*t*c[0] + t*t*b[0], (1-t)**2*a[1] + 2*(1-t)*t*c[1] + t*t*b[1]) for t in ts]


def touched(pts, p):
    """Whether the stroke through pts passes over the neuron at p."""
    return min(math.hypot(p[0]-a, p[1]-b) for a, b in pts) <= WAND + 2


GRID = [(30 + SP*i, 30 + SP*j) for j in range(4) for i in range(8)]
PAINT_D = 'M70,150 L130,90 Q150,70 178,70 L270,70'
PAINT = seg((70, 150), (130, 90)) + quad((130, 90), (150, 70), (178, 70)) + seg((178, 70), (270, 70))

# Painting: the neurons a stroke passes over are activated
body = [band(PAINT_D)]
body += [neuron(*p, ON if touched(PAINT, p) else OFF) for p in GRID]
body.append(cursor(270, 70))
write('wandStroke.svg', 340, 180, body)

# Primary and secondary: a dashed arrow runs along each stroke to a label. The primary stroke activates the neurons
# it passes over, and the Shift stroke sets the ones it crosses back to zero
SHIFT = seg((30, 110), (270, 110))
body = [band(PAINT_D), band('M30,110 L270,110'),
        path('M70,150 L130,90 Q150,70 178,70 L300,70', GRAY, 1.2, arrow=True, dash='4 3'),
        path('M30,110 L300,110', GRAY, 1.2, arrow=True, dash='4 3')]
body += [neuron(*p, ON if touched(PAINT, p) and not touched(SHIFT, p) else OFF) for p in GRID if p[0] <= 270]
for y, name, note in [(70, 'Primary action', '(max activation)'), (110, 'Secondary action', '(Shift held, set to 0)')]:
    body += [text(308, y - 3, name, 14, anchor='start'), label(308, y + 13, note, anchor='start')]
write('wandShiftErase.svg', 470, 180, body)

# Connect from selection: a source neuron (red border) connects to each neuron the stroke touches
row = [(30 + SP*i, 30) for i in range(7)]
hit = row[2:6]
src = (150, 150)
body = [band(f'M{hit[0][0]},30 L{hit[-1][0]},30')]
for t in hit:
    body += synapse(src, t)
body += [neuron(*p) for p in row]
body += [neuron(*src), f'  <circle cx="{src[0]}" cy="{src[1]}" r="{R + 4}" stroke="#D32F2F" stroke-width="2"/>',
         cursor(hit[-1][0], 30)]
write('wandConnectFromSelection.svg', 300, 180, body)

# Connect to neighbors: the touched neuron connects to the neurons within the dashed neighbor radius
c = (150, 110)
NBR = 68
grid = [(30 + SP*i, 30 + SP*j) for j in range(5) for i in range(7)]
body = [f'  <circle cx="{c[0]}" cy="{c[1]}" r="{NBR}" stroke="#888" stroke-width="1.2" stroke-dasharray="5 4"/>']
for t in grid:
    if t != c and math.dist(t, c) <= NBR:
        body += synapse(c, t)
body += [neuron(*p) for p in grid]
body.append(cursor(*c))
write('wandConnectToNeighbors.svg', 300, 220, body)
