from dg import *

F = {}

def _path_fig():
    phases = [('First', [(1, 'Maths foundations'), (2, 'Programming + discrete maths')]),
              ('Early', [(3, 'Calculus + linear algebra'), (4, 'Classical physics'), (5, 'Chemistry')]),
              ('Intermediate', [(6, 'Probability + statistics'), (7, 'Cell biology'), (8, 'Software engineering'), (9, 'Machine learning')]),
              ('Advanced', [(10, 'Advanced physics + chemistry'), (11, 'Body + medicine'), (12, 'Bioinformatics'), (13, 'Engineering'), (14, 'Frontier AI')]),
              ('Long-term', [(15, 'Interdisciplinary frontiers'), (16, 'Research + your own project')])]
    x0, xmax, ph, gap = 118, 632, 30, 8
    body = ''; y = 8
    for pi, (name, stages) in enumerate(phases):
        rows = [[]]; x = x0
        for n, t in stages:
            w = len(f'{n}  {t}') * 6.9 + 26
            if x + w > xmax and rows[-1]:
                rows.append([]); x = x0
            rows[-1].append((x, w, n, t)); x += w + gap
        h = len(rows) * (ph + gap) - gap
        body += f'<rect x="4" y="{y}" width="{xmax - 0}" height="{h + 16}" rx="8" class="{"a" if pi % 2 == 0 else "b"}" style="fill-opacity:.55"/>'
        body += f'<text x="16" y="{y + 8 + h / 2 + 4.5:.1f}" class="t h">{esc(name)}</text>'
        for r, row in enumerate(rows):
            yy = y + 8 + r * (ph + gap)
            for x, w, n, t in row:
                body += f'<rect x="{x:.1f}" y="{yy}" width="{w:.1f}" height="{ph}" rx="{ph / 2}" class="b"/>'
                body += f'<text x="{x + 13:.1f}" y="{yy + 19.5}" class="t"><tspan class="h" style="fill:var(--accent)">{n}</tspan>  {esc(t)}</text>'
        y += h + 16
        if pi < len(phases) - 1:
            body += f'<line x1="60" y1="{y + 1}" x2="60" y2="{y + 15}" class="ln" marker-end="ARROW"/>'
            y += 18
    return raw(body, 640, y + 4, 'The study path: 16 stages in five phases, about 610 hours of study in total. Each stage only relies on the ones before it. Your next lesson is always one click away under "Continue the path" on the home page.')

F['d0-1'] = _path_fig()
F['d0-2'] = layers([('4 · Create', 'use it to build something new'), ('3 · Implement', 'reproduce it in code or an experiment'), ('2 · Calculate', 'solve problems on your own, including unfamiliar ones'), ('1 · Understand', 'explain it from memory, without notes')],
                   'The four levels for every subject. Most people stop at level 1; practice problems take you to 2, and projects to 3 and 4.', side='deeper mastery')
