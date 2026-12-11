"""Generate networkModels.svg (network/index.md): the kinds of network model, which share one interface.

Adapted from the network model figure in the Simbrain 4 paper. Cards follow the order of the page's sections.
"""
from docfig import write, box, line, label, text, neuron, f, GRAY

CW, CH, GAP, X0, Y0 = 106, 100, 12, 11, 10
CY = 80  # icon center


def cell(x, y, w, h, rx=0):
    return box(x, y, w, h, rx=rx, fill='#E6E6E6', width=1.2)


def free(cx):
    return [line((cx, 70), (cx, 86))] + neuron(cx, 62, 8) + neuron(cx, 94, 8)


def collection(cx):
    s = [box(cx-32, CY-12, 64, 24, rx=12)]
    return s + [f'  <circle cx="{f(cx+dx)}" cy="{CY}" r="4.5" fill="#fff"/>' for dx in (-18, -6, 6, 18)]


def arrays(cx):
    y0 = CY - 14
    s = [line((cx-22, CY), (cx-14, CY)), line((cx+14, CY), (cx+22, CY))]
    for x in (cx-32, cx+22):
        s.append(cell(x, y0, 10, 28))
        s += [line((x, y0+k*28/3), (x+10, y0+k*28/3), width=1.2) for k in (1, 2)]
    s.append(box(cx-14, y0, 28, 28, rx=0))
    for k in (1, 2):
        s.append(line((cx-14+k*28/3, y0), (cx-14+k*28/3, y0+28), width=1.2))
        s.append(line((cx-14, y0+k*28/3), (cx+14, y0+k*28/3), width=1.2))
    return s


def tensors(cx):
    return [box(cx-24+6*k, CY-14-6*k+6, 36, 24, rx=0) for k in (2, 1, 0)]


def subnet(cx):
    s = [box(cx-32, CY-23, 64, 46, color=GRAY)]
    return s + [cell(cx-24, CY-16+12*k, 48, 9, rx=3) for k in range(3)]


cards = [(['Free neurons'], free), (['Collections'], collection), (['Arrays and', 'matrices'], arrays),
         (['Tensor layers'], tensors), (['Subnetworks'], subnet)]
IX0, IX1, IY = 110, 490, 150

body = []
for i, (names, icon) in enumerate(cards):
    cx = X0 + CW/2 + i*(CW + GAP)
    body.append(line((cx, Y0 + CH), (min(max(cx, IX0 + 20), IX1 - 20), IY), color=GRAY))
    body.append(box(X0 + i*(CW + GAP), Y0, CW, CH))
    ys = [36] if len(names) == 1 else [30, 47]
    body += [text(cx, y, n, 14) for n, y in zip(names, ys)]
    body += icon(cx)
body.append(box(IX0, IY, IX1 - IX0, 56))
body.append(text(300, IY + 24, 'Network model'))
body.append(label(300, IY + 44, 'select, edit, connect, randomize, copy, save'))
write('networkModels.svg', 600, 216, body)
