"""Generate svmKernelDegree.svg, knn.svg, and logisticRegression.svg for network/subnetworks/classifier.md, in the style of
Simbrain's decision-region plot: class colors, shaded regions, filled training points, hollow test points.
"""
import math, random
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "src/assets/images"
C = ['#0072B2', '#E69F00']   # classifierColor(0), classifierColor(1)
ALPHA = 0.3
# Class colors blended over white at ALPHA, so adjacent cells do not leave seams
TINT = ['#' + ''.join(f'{round(ALPHA*int(c[i:i+2],16) + (1-ALPHA)*255):02X}' for i in (1,3,5)) for c in C]
HEAD = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="Helvetica, Arial, sans-serif" font-size="14" fill="none" stroke="#222" stroke-width="1.5">'
def save(name, w, h, body):
    open(OUT / name, 'w').write('\n'.join([HEAD.format(w=w, h=h)] + body + ['</svg>']) + '\n')
def dot(x, y, c, hollow=False):
    if hollow:
        return f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="#fff" stroke="{C[c]}" stroke-width="2"/>'
    return f'  <circle cx="{x:.1f}" cy="{y:.1f}" r="4.5" fill="{C[c]}" stroke="none"/>'
def grid_regions(x0, y0, S, classify, cell=3):
    """Run-length encoded rects per row, as Simbrain shades a sampled grid."""
    out = [f'  <g stroke="none">']; n = S // cell
    for j in range(n):
        row = [classify((i + .5) * cell, (j + .5) * cell) for i in range(n)]
        i = 0
        while i < n:
            k = i
            while k < n and row[k] == row[i]: k += 1
            out.append(f'  <rect x="{x0+i*cell}" y="{y0+j*cell}" width="{(k-i)*cell + 0.6}" height="{cell + 0.6}" fill="{TINT[row[i]]}"/>')
            i = k
    return out + ['  </g>']
def frame(x0, y0, S):
    return f'  <rect x="{x0}" y="{y0}" width="{S}" height="{S}" stroke="#999" stroke-width="1"/>'

S = 160
# SVM, kernel degree 1 and 2
rnd = random.Random(3)
def cluster(cx, cy, sd, n):
    return [(min(S-8, max(8, rnd.gauss(cx, sd))), min(S-8, max(8, rnd.gauss(cy, sd)))) for _ in range(n)]
body = []
# degree 1: boundary x + y = 160
lin = lambda x, y: 0 if x + y < S else 1
pts1 = [(p, 0) for p in cluster(50, 55, 18, 8)] + [(p, 1) for p in cluster(112, 108, 18, 8)]
pts1 = [(p, c) for p, c in pts1 if lin(*p) == c and abs(p[0] + p[1] - S) > 18]
test1 = [((70, 62), 0), ((100, 120), 1)]
# degree 2: ellipse boundary, class 0 inside
ell = lambda x, y: 0 if ((x-80)/48)**2 + ((y-80)/36)**2 < 1 else 1
inner = [(p, 0) for p in cluster(80, 80, 14, 9)]
outer = []
for k in range(14):
    a = 2*math.pi*k/14 + rnd.uniform(-.2, .2); r = rnd.uniform(1.3, 1.6)
    outer.append(((80 + 48*r*math.cos(a)*0.95, 80 + 36*r*math.sin(a)*1.1), 1))
outer = [((min(S-8, max(8, x)), min(S-8, max(8, y))), c) for (x, y), c in outer]
pts2 = [(p, c) for p, c in inner + outer if ell(*p) == c]
test2 = [((92, 70), 0), ((140, 40), 1)]
def lin_shape(x0, y0):
    return [f'  <rect x="{x0}" y="{y0}" width="{S}" height="{S}" fill="{TINT[1]}" stroke="none"/>',
            f'  <polygon points="{x0},{y0} {x0+S},{y0} {x0},{y0+S}" fill="{TINT[0]}" stroke="none"/>']
def ell_shape(x0, y0):
    return [f'  <rect x="{x0}" y="{y0}" width="{S}" height="{S}" fill="{TINT[1]}" stroke="none"/>',
            f'  <ellipse cx="{x0+80}" cy="{y0+80}" rx="48" ry="36" fill="{TINT[0]}" stroke="none"/>']
panels = [(10, lin_shape, pts1, test1, 'Degree 1'), (10 + S + 30, ell_shape, pts2, test2, 'Degree 2')]
for x0, f, pts, tests, label in panels:
    body += f(x0, 10)
    body.append(frame(x0, 10, S))
    body += [dot(x0 + x, 10 + y, c) for (x, y), c in pts]
    body += [dot(x0 + x, 10 + y, c, True) for (x, y), c in tests]
    body.append(f'  <text x="{x0 + S/2}" y="{10 + S + 22}" text-anchor="middle" fill="#666" stroke="none">{label}</text>')
save('svmKernelDegree.svg', 2*S + 50, S + 42, body)

# KNN, K = 3
rnd = random.Random(11)
train = [(p, 0) for p in cluster(60, 65, 32, 13)] + [(p, 1) for p in cluster(105, 100, 32, 13)]
def knn(x, y, k=3):
    near = sorted(train, key=lambda t: math.dist(t[0], (x, y)))[:k]
    return 1 if sum(c for _, c in near) * 2 > k else 0
cands = []
for qx in range(50, 111, 2):
    for qy in range(50, 111, 2):
        nb = sorted(train, key=lambda t: math.dist(t[0], (qx, qy)))[:3]
        if sorted(c for _, c in nb) in ([0, 0, 1], [0, 1, 1]) and all(math.dist(t[0], (qx, qy)) > 9 for t in train):
            cands.append((math.dist((qx, qy), (80, 80)) + math.dist(nb[-1][0], (qx, qy)), (qx, qy)))
q = min(cands)[1]
near = sorted(train, key=lambda t: math.dist(t[0], q))[:3]
rad = math.dist(near[-1][0], q) + 7
body = grid_regions(10, 10, S, knn, cell=2)
body.append(frame(10, 10, S))
body += [dot(10 + x, 10 + y, c) for (x, y), c in train]
body.append(f'  <circle cx="{10+q[0]}" cy="{10+q[1]}" r="{rad:.1f}" stroke="#444" stroke-width="1" stroke-dasharray="4 3"/>')
body.append(dot(10 + q[0], 10 + q[1], knn(*q), True))
save('knn.svg', S + 20, S + 20, body)

# Logistic regression: class 0 (fail) at 0, class 1 (pass) at 1
body = []
x0, y0, W, H = 40, 150, 220, 120
body.append(f'  <line x1="{x0}" y1="{y0}" x2="{x0+W}" y2="{y0}" stroke="#999" stroke-width="1"/>')
body.append(f'  <line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y0-H}" stroke="#999" stroke-width="1"/>')
pts = [f'{x0+W*t:.1f},{y0-H/(1+math.exp(-(t-0.5)*12)):.1f}' for t in (k/200 for k in range(201))]
body.append('  <polyline points="' + ' '.join(pts) + '"/>')
for t in [0.05, 0.12, 0.2, 0.27, 0.33, 0.4, 0.47, 0.58]: body.append(dot(x0 + W*t, y0, 0))
for t in [0.38, 0.52, 0.6, 0.66, 0.72, 0.8, 0.88, 0.95]: body.append(dot(x0 + W*t, y0 - H, 1))
body.append(f'  <text x="{x0+W/2}" y="{y0+24}" text-anchor="middle" fill="#666" stroke="none">Hours studied</text>')
body.append(f'  <text x="{x0-8}" y="{y0+5}" text-anchor="end" fill="#666" stroke="none">0</text>')
body.append(f'  <text x="{x0-8}" y="{y0-H+5}" text-anchor="end" fill="#666" stroke="none">1</text>')
save('logisticRegression.svg', 280, 185, body)
