"""Generate workspaceUpdate.svg (workspace/workspaceUpdate.md): the default update action next to a custom sequence
that updates a network, its coupling to a plot, and the plot, in that order.
"""
from docfig import box, label, line, text, write

b = []
rows = [(40, 'default', ['update all couplings', 'update all components'], 'plot shows the previous iteration'),
        (130, 'custom example', ['update network', 'update coupling', 'update plot'], 'plot shows this iteration')]
x0, w, gap, h = 130, 175, 30, 36
for y, name, steps, note in rows:
    b.append(label(x0 - 12, y + h/2 + 5, name, anchor='end'))
    for i, s in enumerate(steps):
        x = x0 + i*(w + gap)
        b.append(box(x, y, w, h))
        b.append(text(x + w/2, y + h/2 + 5, s, 14))
        if i:
            b.append(line((x - gap, y + h/2), (x - 2, y + h/2), arrow=True))
    b.append(label(x0, y + h + 22, note, anchor='start'))
write('workspaceUpdate.svg', x0 + 3*w + 2*gap + 10, 215, b)
