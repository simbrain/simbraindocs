"""Generate decisionTree.svg: a decision tree, as the Show trees panel describes it, next to the decision regions it
produces (network/subnetworks/classifier.md).
"""
import random
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "src/assets/images"
C = ['#0072B2', '#E69F00']; ALPHA = 0.3
TINT = ['#' + ''.join(f'{round(ALPHA*int(c[i:i+2],16) + (1-ALPHA)*255):02X}' for i in (1,3,5)) for c in C]
b = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 200" width="500" height="200" font-family="Helvetica, Arial, sans-serif" font-size="14" fill="none" stroke="#222" stroke-width="1.5">']
def split(x, y, text, w=118):
    b.append(f'  <rect x="{x-w/2}" y="{y-14}" width="{w}" height="28" rx="6" fill="#fff"/>')
    b.append(f'  <text x="{x}" y="{y+5}" text-anchor="middle" fill="#222" stroke="none">{text}</text>')
def leaf(x, y, c):
    b.append(f'  <rect x="{x-36}" y="{y-14}" width="72" height="28" rx="6" fill="{TINT[c]}" stroke="{C[c]}"/>')
    b.append(f'  <text x="{x}" y="{y+5}" text-anchor="middle" fill="#222" stroke="none">Class {c+1}</text>')
def edge(x1, y1, x2, y2, label, side):
    b.append(f'  <line x1="{x1}" y1="{y1+14}" x2="{x2}" y2="{y2-14}" stroke="#444" stroke-width="1"/>')
    mx, my = (x1+x2)/2, (y1+y2)/2 + 4
    dx = -10 if side == 'l' else 10
    anchor = 'end' if side == 'l' else 'start'
    b.append(f'  <text x="{mx+dx}" y="{my}" text-anchor="{anchor}" fill="#666" stroke="none" font-size="13">{label}</text>')
root, n2 = (140, 30), (210, 105)
l1, l2, l3 = (65, 105), (160, 180), (260, 180)
edge(*root, *l1, 'yes', 'l'); edge(*root, *n2, 'no', 'r')
edge(*n2, *l2, 'yes', 'l'); edge(*n2, *l3, 'no', 'r')
split(*root, 'input 1 ≤ 0.40'); split(*n2, 'input 2 ≤ 0.60')
leaf(*l1, 0); leaf(*l2, 1); leaf(*l3, 0)

# Decision regions of that tree: input 1 on x, input 2 on y (up)
x0, y0, S = 325, 15, 160
def cls(u, v): return 0 if u <= .4 else (1 if v <= .6 else 0)
px = lambda u: x0 + S*u; py = lambda v: y0 + S*(1-v)
b.append(f'  <rect x="{x0}" y="{y0}" width="{S}" height="{S}" fill="{TINT[0]}" stroke="none"/>')
b.append(f'  <rect x="{px(.4)}" y="{py(.6)}" width="{S*.6}" height="{S*.6}" fill="{TINT[1]}" stroke="none"/>')
b.append(f'  <rect x="{x0}" y="{y0}" width="{S}" height="{S}" stroke="#999" stroke-width="1"/>')
rnd = random.Random(5); pts = []
while len(pts) < 22:
    u, v = rnd.uniform(.05, .95), rnd.uniform(.05, .95)
    if abs(u-.4) < .05 or (u > .4 and abs(v-.6) < .05): continue
    if all((u-a)**2 + (v-c)**2 > .007 for a, c in pts): pts.append((u, v))
for u, v in pts:
    b.append(f'  <circle cx="{px(u):.1f}" cy="{py(v):.1f}" r="4.5" fill="{C[cls(u, v)]}" stroke="none"/>')
b.append(f'  <text x="{x0+S/2}" y="{y0+S+20}" text-anchor="middle" fill="#666" stroke="none" font-size="13">input 1</text>')
b.append(f'  <text x="{x0-8}" y="{y0+S/2}" text-anchor="middle" fill="#666" stroke="none" font-size="13" transform="rotate(-90 {x0-8} {y0+S/2})">input 2</text>')
b.append('</svg>')
open(OUT / 'decisionTree.svg', 'w').write('\n'.join(b) + '\n')
