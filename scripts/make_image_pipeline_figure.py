"""Generate imageWorldPipelineDiagram.svg: one image forking into the pipelines of the Image pipelines simulation
(worlds/imageworld.md).
"""
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "src/assets/images"

rows = [("Unfiltered", []), ("Edges", ["Resize", "Grayscale", "Edge detection"]),
        ("Vertical lines", ["Resize", "Gabor filter"]), ("Threshold", ["Resize", "Threshold"])]
W, BH, GAP, X0, TRUNK = 130, 36, 24, 160, 130
ys = [40 + 62 * i for i in range(len(rows))]
NAMEX = X0 + 3 * (W + GAP) + 6
H = ys[-1] + 40
o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {NAMEX + 110} {H}" width="{NAMEX + 110}" height="{H}" font-family="Helvetica, Arial, sans-serif" font-size="15" fill="none" stroke="#222" stroke-width="1.5">',
     '  <defs>\n    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">\n      <path d="M0,0 L10,5 L0,10 z" fill="#222" stroke="none"/>\n    </marker>\n  </defs>']
cy = (ys[0] + ys[-1]) / 2
o.append(f'  <rect x="10" y="{cy - 25}" width="90" height="50" rx="6"/>')
o.append(f'  <text x="55" y="{cy + 5}" text-anchor="middle" fill="#222" stroke="none">Image</text>')
o.append(f'  <line x1="100" y1="{cy}" x2="{TRUNK}" y2="{cy}"/>')
o.append(f'  <line x1="{TRUNK}" y1="{ys[0]}" x2="{TRUNK}" y2="{ys[-1]}"/>')
for (name, stages), y in zip(rows, ys):
    x = TRUNK
    for i, s in enumerate(stages):
        bx = X0 + i * (W + GAP)
        o.append(f'  <line x1="{x}" y1="{y}" x2="{bx - 2}" y2="{y}" marker-end="url(#arrow)"/>')
        o.append(f'  <rect x="{bx}" y="{y - BH / 2}" width="{W}" height="{BH}" rx="6"/>')
        o.append(f'  <text x="{bx + W / 2}" y="{y + 5}" text-anchor="middle" fill="#222" stroke="none">{s}</text>')
        x = bx + W
    o.append(f'  <line x1="{x}" y1="{y}" x2="{NAMEX - 8}" y2="{y}" marker-end="url(#arrow)"/>')
    o.append(f'  <text x="{NAMEX}" y="{y + 5}" fill="#222" stroke="none">{name}</text>')
o.append('</svg>')
open(OUT / 'imageWorldPipelineDiagram.svg', 'w').write('\n'.join(o) + '\n')
