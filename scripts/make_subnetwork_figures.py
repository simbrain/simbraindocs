"""Generate srn.svg, bpttUnrolled.svg, and hopfield.svg (network/subnetworks), and wta.svg and softmax.svg
(network/arraysMatrices).
"""
import math
from docfig import GRAY, INK, box, connect, f, label, line, neuron, path, text, trim, write

R = 13


def layer(n, y, cx, sp=40):
    return [(cx + (i - (n-1)/2)*sp, y) for i in range(n)]


def full(a, b, arrow=False, color='#444', width=1):
    out = []
    for p in a:
        for q in b:
            if arrow:
                out.append(connect(p, q, R, color, width))
            else:
                s, e = trim(p, q, R, R)
                out.append(line(s, e, color, width))
    return out


def neurons(ps, r=R):
    return [s for x, y in ps for s in neuron(x, y, r)]


# SRN: input, hidden, output bottom to top, with a context layer beside the input. The hidden layer is copied into
# the context layer (dashed), which feeds back into the hidden layer on the next step
def srn():
    b = []
    inp, ctx = layer(3, 210, 80), layer(3, 210, 250)
    hid, out = layer(3, 120, 165), layer(3, 30, 165)
    b += full(inp, hid) + full(ctx, hid) + full(hid, out)
    b.append(path(f'M{hid[-1][0] + R + 4},{hid[-1][1]} C{ctx[-1][0] + 70},{hid[-1][1]} {ctx[-1][0] + 60},{ctx[-1][1]} '
                  f'{ctx[-1][0] + R + 4},{ctx[-1][1]}', color=GRAY, width=1.2, arrow=True, dash='4 3'))
    b += neurons(inp + ctx + hid + out)
    for x, y, s in [(80, 250, 'input'), (250, 250, 'context'), (250, 34, 'output')]:
        b.append(label(x, y, s))
    b.append(label(45, 124, 'hidden', anchor='end'))
    b.append(label(342, 168, 'copy', anchor='start'))
    write('srn.svg', 390, 262, b)


# BPTT unrolled: one column per time step, left to right, each an input, hidden, and output layer. The hidden layer
# feeds the next step's hidden layer, and the error flows back the other way (gray)
def bpttUnrolled():
    b = []
    w, h = 70, 30
    cols = [(70, 't−2'), (210, 't−1'), (350, 't')]
    ys = {'output': 30, 'hidden': 110, 'input': 190}
    for cx, name in cols:
        for k, y in ys.items():
            b.append(box(cx - w/2, y, w, h, rx=4))
            b.append(text(cx, y + h/2 + 5, k, 13))
        b.append(line((cx, ys['input'] - 1), (cx, ys['hidden'] + h + 2), arrow=True))
        b.append(line((cx, ys['hidden'] - 1), (cx, ys['output'] + h + 2), arrow=True))
        b.append(label(cx, 248, name))
    for (a, _), (c, _) in zip(cols, cols[1:]):
        y = ys['hidden'] + h/2
        b.append(line((a + w/2, y - 5), (c - w/2 - 2, y - 5), arrow=True))
        b.append(line((c - w/2, y + 6), (a + w/2 + 2, y + 6), color=GRAY, width=1.2, arrow=True))
    b.append(label(140, ys['hidden'] + h + 22, 'error'))
    write('bpttUnrolled.svg', 420, 260, b)


# Hopfield: every neuron connected to every other by symmetric weights, none to itself
def hopfield():
    n, cx, cy, rad = 6, 110, 105, 80
    ps = [(cx + rad*math.sin(2*math.pi*i/n), cy - rad*math.cos(2*math.pi*i/n)) for i in range(n)]
    b = []
    for i in range(n):
        for j in range(i + 1, n):
            s, e = trim(ps[i], ps[j], R + 2, R + 2)
            b.append(line(s, e, '#444', 1))
    b += neurons(ps, R + 2)
    write('hopfield.svg', 220, 210, b)


W, GAP, BASE, SCALE = 34, 8, 85, 70


def num(v):
    return '0' if abs(v) < 0.005 else f'{v:.2f}'.rstrip('0').rstrip('.')


def bars(x0, values, heights=None):
    """Bars over a row of neurons showing the same values; heights, when given, are the bar heights as fractions."""
    heights = heights or values
    out = [line((x0 - 4, BASE), (x0 + panel_width(len(values)) + 4, BASE), width=1)]
    for i, (v, hgt) in enumerate(zip(values, heights)):
        x = x0 + i*(W + GAP)
        out.append(f'  <rect x="{f(x)}" y="{f(BASE - hgt*SCALE)}" width="{W}" height="{f(max(hgt*SCALE, 0.01))}" '
                   f'fill="#555" stroke="none"/>')
        out += neuron(x + W/2, BASE + 24, 16)
        out.append(text(x + W/2, BASE + 28, num(v), 11))
    return out


def panel_width(n):
    return n*(W + GAP) - GAP


# Winner take all: the unit with the highest net input is set to the win value, the rest to the lose value
def wta():
    pw = panel_width(4)
    b = bars(20, [0.3, 0.8, 0.55, 0.2])
    b.append(line((20 + pw + 14, BASE - 35), (20 + pw + 50, BASE - 35), arrow=True))
    b += bars(20 + pw + 66, [0, 1, 0, 0])
    b.append(label(20 + pw/2, BASE + 64, 'net input'))
    b.append(label(20 + pw + 66 + pw/2, BASE + 64, 'activation'))
    write('wta.svg', 2*pw + 106, BASE + 74, b)


# Softmax of the same logits at three temperatures: low sharpens the distribution, high flattens it
def softmax():
    logits = [1.0, 3.0, 2.0, 0.5]
    pw = panel_width(4)
    b = bars(20, logits, [v/3 for v in logits])
    b.append(label(20 + pw/2, BASE + 64, 'logits'))
    x = 20 + pw + 50
    b.append(line((20 + pw + 12, BASE - 35), (x - 10, BASE - 35), arrow=True))
    for t in (0.5, 1, 3):
        e = [math.exp((v - max(logits))/t) for v in logits]
        b += bars(x, [v/sum(e) for v in e])
        b.append(label(x + pw/2, BASE + 64, f'T = {t}'))
        x += pw + 30
    write('softmax.svg', x - 10, BASE + 74, b)


srn()
bpttUnrolled()
hopfield()
wta()
softmax()
