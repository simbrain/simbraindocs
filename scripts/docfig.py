"""Shared drawing helpers for the schematic SVG figures in src/assets/images.

Style: dark gray strokes on white, sans-serif labels, gray secondary labels, no color unless it encodes something.
Network figures follow Simbrain's canvas: activity flows bottom to top, neurons are circles, and weight discs sit at
the target end of a synapse.
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "src/assets/images"
INK = '#222'
GRAY = '#888'
LABEL = '#666'
HEAD = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        'font-family="Helvetica, Arial, sans-serif" font-size="15" fill="none" stroke="#222" stroke-width="1.5">')
MARK = '''  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#222" stroke="none"/>
    </marker>
    <marker id="garrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#888" stroke="none"/>
    </marker>
  </defs>'''


def f(v):
    """Format a coordinate compactly."""
    return f'{v:.1f}'.rstrip('0').rstrip('.')


def write(name, w, h, body):
    """Write body (a list of SVG lines) to src/assets/images/name."""
    (OUT / name).write_text('\n'.join([HEAD.format(w=f(w), h=f(h)), MARK] + body + ['</svg>']) + '\n')


def trim(p, q, r1, r2):
    """The segment from p to q shortened by r1 at p and r2 at q, as between two circles."""
    dx, dy = q[0]-p[0], q[1]-p[1]
    d = math.hypot(dx, dy)
    ux, uy = dx/d, dy/d
    return (p[0]+ux*r1, p[1]+uy*r1), (q[0]-ux*r2, q[1]-uy*r2)


def line(p, q, color=INK, width=1.5, arrow=False, both=False, dash=None):
    """A straight line, optionally with an arrowhead at q (and at p when both)."""
    m = 'garrow' if color != INK else 'arrow'
    s = f'  <line x1="{f(p[0])}" y1="{f(p[1])}" x2="{f(q[0])}" y2="{f(q[1])}"'
    if color != INK:
        s += f' stroke="{color}"'
    if width != 1.5:
        s += f' stroke-width="{width}"'
    if dash:
        s += f' stroke-dasharray="{dash}"'
    if arrow:
        s += f' marker-end="url(#{m})"'
    if both:
        s += f' marker-start="url(#{m})"'
    return s + '/>'


def connect(p, q, r=16, color=INK, width=1.5, arrow=True, gap=2):
    """An arrow from the circle at p to the circle at q, both of radius r."""
    s, e = trim(p, q, r, r + (gap if arrow else 0))
    return line(s, e, color, width, arrow)


def neuron(x, y, r=16, text_=None, fill='#fff', width=1.5, color=INK):
    """A neuron: a circle, optionally with a value inside."""
    s = [f'  <circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}"'
         + (f' stroke="{color}"' if color != INK else '') + (f' stroke-width="{width}"' if width != 1.5 else '') + '/>']
    if text_ is not None:
        s.append(text(x, y + 5, text_, 14))
    return s


def disc(x, y, r=4, fill=INK):
    """A weight disc, drawn at the target end of a synapse."""
    return f'  <circle cx="{f(x)}" cy="{f(y)}" r="{f(r)}" fill="{fill}" stroke="none"/>'


def text(x, y, s, size=15, color=INK, anchor='middle'):
    return (f'  <text x="{f(x)}" y="{f(y)}" text-anchor="{anchor}" fill="{color}" stroke="none" '
            f'font-size="{size}">{s}</text>')


def label(x, y, s, anchor='middle', size=13):
    """A secondary gray label."""
    return text(x, y, s, size, LABEL, anchor)


def box(x, y, w, h, rx=6, fill='#fff', color=INK, width=1.5, dash=None):
    s = f'  <rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}"'
    if color != INK:
        s += f' stroke="{color}"'
    if width != 1.5:
        s += f' stroke-width="{width}"'
    if dash:
        s += f' stroke-dasharray="{dash}"'
    return s + '/>'


def collection(xs, y, r=16, pad=10):
    """A neuron collection: neurons at xs on row y inside a rounded outline. Returns the lines and the outline's
    bounds (x0, y0, x1, y1)."""
    x0, x1 = min(xs) - r - pad, max(xs) + r + pad
    y0, y1 = y - r - pad, y + r + pad
    s = [box(x0, y0, x1 - x0, y1 - y0, rx=12, color=GRAY)]
    for x in xs:
        s += neuron(x, y, r)
    return s, (x0, y0, x1, y1)


def path(d, color=INK, width=1.5, arrow=False, dash=None):
    m = 'garrow' if color != INK else 'arrow'
    s = f'  <path d="{d}"'
    if color != INK:
        s += f' stroke="{color}"'
    if width != 1.5:
        s += f' stroke-width="{width}"'
    if dash:
        s += f' stroke-dasharray="{dash}"'
    if arrow:
        s += f' marker-end="url(#{m})"'
    return s + '/>'
