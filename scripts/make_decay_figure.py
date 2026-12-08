"""Generate decayFunctions.svg: the Step, Linear, Exponential, and Gaussian decay functions (utilities/decayFunctions.md).
"""
import math
from pathlib import Path
OUT = Path(__file__).resolve().parent.parent / "src/assets/images"
peak, disp = 5.0, 3.0
fns = {
    'Step': lambda d: 1.0 if abs(d-peak) <= disp else 0.0,
    'Linear': lambda d: max(0.0, 1 - abs(d-peak)/disp),
    'Exponential': lambda d: 0.0 if abs(d-peak) >= disp else math.exp(-5/disp*abs(d-peak)),
    'Gaussian': lambda d: math.exp(-.5*((d-peak)/(disp/2))**2),
}
W, H, gap, top = 140, 70, 24, 10
out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {4*W+3*gap+20} {top+H+34}" width="{4*W+3*gap+20}" height="{top+H+34}" font-family="Helvetica, Arial, sans-serif" font-size="14" fill="none" stroke="#222" stroke-width="1.5">']
for i, (name, f) in enumerate(fns.items()):
    x0 = 10 + i*(W+gap); y0 = top + H
    out.append(f'  <line x1="{x0}" y1="{y0}" x2="{x0+W}" y2="{y0}" stroke="#999" stroke-width="1"/>')
    pts = []
    n = 400
    for k in range(n+1):
        d = 10*k/n; v = f(d)
        if name == 'Step' and k > 0:
            pv = f(10*(k-1)/n)
            if pv != v:
                pts.append((x0 + W*d/10, y0 - H*pv))
        pts.append((x0 + W*d/10, y0 - H*v))
    out.append('  <polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + '"/>')
    out.append(f'  <text x="{x0+W/2}" y="{y0+24}" text-anchor="middle" fill="#222" stroke="none">{name}</text>')
out.append('</svg>')
open(OUT / 'decayFunctions.svg', 'w').write('\n'.join(out) + '\n')
