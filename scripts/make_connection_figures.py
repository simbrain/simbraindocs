"""Generate connectionStages.svg (network/connections/index.md), allToAll.svg, sparse.svg, fixedDegree.svg, and
distanceBased.svg (the strategy pages in network/connections), and synapseGroup.svg (network/synapsegroups.md).
"""
import math
from docfig import (GRAY, INK, box, collection, connect, disc, f, label, line, neuron, path, text, trim, write)

R = 14


def layer(n, y, cx, sp=46):
    return [(cx + (i - (n-1)/2)*sp, y) for i in range(n)]


def bipartite(srcs, tgts, pairs, color=INK, width=1.5):
    return [connect(srcs[i], tgts[j], R, color, width) for i, j in pairs]


def neurons(ps, r=R):
    return [s for x, y in ps for s in neuron(x, y, r)]


# Two stages: the strategy picks the pairs, the initializer sets their strengths (disc size)
def connectionStages():
    b = []
    pairs = [(0, 0), (0, 2), (1, 1), (2, 0), (2, 1), (1, 2)]
    sizes = [5, 2.5, 4, 2, 6, 3]
    for cx, stage in [(90, 0), (330, 1)]:
        src, tgt = layer(3, 140, cx), layer(3, 40, cx)
        for (i, j), r in zip(pairs, sizes):
            s, e = trim(src[i], tgt[j], R, R + (r if stage else 0))
            b.append(line(s, e, color=INK if stage else GRAY, width=1))
            if stage:
                b.append(disc(e[0], e[1], r))
        b += neurons(src + tgt)
    b.append(line((170, 90), (248, 90), arrow=True))
    b.append(label(90, 182, 'connection strategy'))
    b.append(label(90, 198, 'which pairs'))
    b.append(label(330, 182, 'weight initializer'))
    b.append(label(330, 198, 'how strong'))
    write('connectionStages.svg', 420, 208, b)


def allToAll():
    src, tgt = layer(3, 130, 110, 70), layer(3, 30, 110, 70)
    b = bipartite(src, tgt, [(i, j) for i in range(3) for j in range(3)])
    write('allToAll.svg', 220, 160, b + neurons(src + tgt))


# Two densities. The denser one keeps the sparser one's connections, as raising the density does
def sparse():
    b = []
    kept = [(0, 1), (1, 3), (2, 0), (3, 2)]
    added = [(0, 2), (1, 0), (2, 3), (3, 1)]
    for cx, d, new in [(95, '0.25', []), (305, '0.5', added)]:
        src, tgt = layer(4, 130, cx), layer(4, 30, cx)
        b += bipartite(src, tgt, kept)
        b += bipartite(src, tgt, new)
        b += neurons(src + tgt)
        b.append(label(cx, 175, f'density {d}'))
    write('sparse.svg', 400, 185, b)


# Fixed outdegree 2 (each source sends exactly two connections) and fixed indegree 3 (each target receives exactly
# three), to randomly chosen neurons
def fixedDegree():
    b = []
    src, tgt = layer(3, 130, 120, 64), layer(5, 30, 120, 46)
    b += bipartite(src, tgt, [(0, 0), (0, 3), (1, 1), (1, 4), (2, 2), (2, 3)])
    b += neurons(src + tgt)
    b.append(label(120, 175, 'outdegree 2'))
    src, tgt = layer(5, 130, 380, 46), layer(3, 30, 380, 80)
    b += bipartite(src, tgt, [(0, 0), (2, 0), (3, 0), (1, 1), (2, 1), (4, 1), (0, 2), (3, 2), (4, 2)])
    b += neurons(src + tgt)
    b.append(label(380, 175, 'indegree 3'))
    write('fixedDegree.svg', 500, 185, b)


# A sheet of neurons connected to itself. One neuron's outgoing connections fall off with distance; the inset shows
# the decay function used as connection probability
def distanceBased():
    b = []
    r, sp = 8, 34
    cols, rows = 7, 5
    pos = {(i, j): (24 + i*sp, 24 + j*sp) for i in range(cols) for j in range(rows)}
    c = (3, 2)
    targets = [(2, 2), (4, 2), (3, 1), (3, 3), (2, 1), (4, 3), (4, 1), (1, 3), (5, 3), (5, 1), (1, 1)]
    for t in targets:
        b.append(connect(pos[c], pos[t], r, width=1.2))
    for k, (x, y) in pos.items():
        b += neuron(x, y, r, width=3 if k == c else 1.5)
    # Inset: probability against distance
    ox, oy, w, h = 345, 150, 110, 100
    b.append(line((ox, oy), (ox + w, oy)))
    b.append(line((ox, oy), (ox, oy - h)))
    pts = ' '.join(f'{f(ox + d)},{f(oy - 0.9*h*math.exp(-(d/45)**2))}' for d in range(0, w + 1, 4))
    b.append(f'  <polyline points="{pts}"/>')
    b.append(label(ox + w/2, oy + 18, 'distance'))
    b.append(label(ox - 6, oy - h + 6, 'probability', anchor='end'))
    write('distanceBased.svg', 470, 180, b)


# A synapse group as Simbrain draws it, as one arrow with its interaction box, and with its synapses showing
def synapseGroup():
    b = []
    for cx, visible in [(110, False), (360, True)]:
        xs = [cx - 46, cx, cx + 46]
        tgt_lines, (tx0, ty0, tx1, ty1) = collection(xs, 40)
        src_lines, (sx0, sy0, sx1, sy1) = collection(xs, 190)
        if visible:
            for x in xs:
                for x2 in xs:
                    b.append(connect((x, 190), (x2, 40), 16, width=1))
        else:
            top = ty1 + 16
            b.append(path(f'M{cx},{sy0 - 2} C{cx - 28},{sy0 - 45} {cx},{top + 40} {cx},{top}', width=5))
            b.append(f'  <path d="M{cx - 9},{top} L{cx},{ty1 + 2} L{cx + 9},{top} z" fill="{INK}" stroke="none"/>')
        b.append(box(cx - 22, 104, 44, 22, rx=3, color=GRAY))
        if not visible:
            b.append(label(cx + 30, 120, 'interaction box', anchor='start'))
        b += tgt_lines + src_lines
        b.append(label(cx, 248, 'synapses showing' if visible else 'synapses hidden'))
    write('synapseGroup.svg', 470, 258, b)


connectionStages()
allToAll()
sparse()
fixedDegree()
distanceBased()
synapseGroup()
