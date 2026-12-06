"""Static SVG diagram generator. Every function returns a <figure class="dg"> string.
Colours come from CSS classes defined in index.html, so figures follow light/dark theme."""
import html as _h, math

_id = [0]
CW = 6.9   # approx px per char at 13px
CWs = 6.2  # at 11.5px


def esc(s):
    return _h.escape(str(s), quote=True)


def wrap(s, maxch):
    out, cur = [], ''
    for w in str(s).split():
        if cur and len(cur) + 1 + len(w) > maxch:
            out.append(cur); cur = w
        else:
            cur = (cur + ' ' + w).strip()
    if cur:
        out.append(cur)
    return out or ['']


def _defs():
    _id[0] += 1
    i = f'ah{_id[0]}'
    return i, (f'<defs><marker id="{i}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
               f'<path d="M0,0 L10,5 L0,10 z" class="mf"/></marker>'
               f'<marker id="{i}a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
               f'<path d="M0,0 L10,5 L0,10 z" class="af"/></marker></defs>')


def _svg(W, H, body, cap, alt):
    return (f'<figure class="dg"><svg viewBox="0 0 {W:.0f} {H:.0f}" role="img" aria-label="{esc(alt or cap)}">'
            f'{body}</svg><figcaption>{esc(cap)}</figcaption></figure>')


def text_block(x, y, lines, cls='t', anchor='middle', lh=16):
    return ''.join(f'<text x="{x:.1f}" y="{y + i * lh:.1f}" class="{cls}" text-anchor="{anchor}">{esc(l)}</text>'
                   for i, l in enumerate(lines))


def box(x, y, w, h, head, sub=None, hl=False, r=7):
    """Box with bold head and optional muted sub text, centred."""
    hc = max(6, int((w - 14) / CW)); sc = max(6, int((w - 14) / CWs))
    hl_ = wrap(head, hc); sl = wrap(sub, sc) if sub else []
    th = len(hl_) * 16 + len(sl) * 14
    ty = y + (h - th) / 2 + 12
    s = f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" class="{"a" if hl else "b"}"/>'
    s += text_block(x + w / 2, ty, hl_, 't h')
    s += text_block(x + w / 2, ty + len(hl_) * 16, sl, 'm', lh=14)
    return s


def box_h(w, head, sub=None):
    hc = max(6, int((w - 14) / CW)); sc = max(6, int((w - 14) / CWs))
    return len(wrap(head, hc)) * 16 + (len(wrap(sub, sc)) * 14 if sub else 0) + 20


def _split(st):
    return (st, None) if isinstance(st, str) else (st[0], st[1])


def arrow(x1, y1, x2, y2, mid, acc=False):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{"al" if acc else "ln"}" marker-end="url(#{mid}{"a" if acc else ""})"/>'


# ---------------------------------------------------------------- flow
def flow(steps, cap, hl=(), alt=None, vertical=None):
    """Sequence of steps. steps: str or (head, sub). hl: indices to highlight."""
    mid, d = _defs()
    n = len(steps); W = 640
    vertical = (n > 4) if vertical is None else vertical
    body = d
    if not vertical:
        gap = 30; bw = (W - 20 - gap * (n - 1)) / n
        bh = max(box_h(bw, *_split(s)) for s in steps)
        for i, s in enumerate(steps):
            x = 10 + i * (bw + gap)
            body += box(x, 10, bw, bh, *_split(s), hl=i in hl)
            if i < n - 1:
                body += arrow(x + bw + 3, 10 + bh / 2, x + bw + gap - 3, 10 + bh / 2, mid)
        return _svg(W, bh + 20, body, cap, alt)
    y = 8; bw = 540; x = 70
    for i, s in enumerate(steps):
        h, sub = _split(s); bh = box_h(bw, h, sub)
        body += f'<circle cx="38" cy="{y + bh / 2:.1f}" r="14" class="{"a" if i in hl else "b"}"/>'
        body += f'<text x="38" y="{y + bh / 2 + 4.5:.1f}" class="t h" text-anchor="middle">{i + 1}</text>'
        body += box(x, y, bw, bh, h, sub, hl=i in hl)
        y += bh
        if i < n - 1:
            body += arrow(x + bw / 2, y + 2, x + bw / 2, y + 20, mid)
            y += 22
    return _svg(W, y + 8, body, cap, alt)


# ---------------------------------------------------------------- cycle
def cycle(steps, cap, center=None, alt=None):
    mid, d = _defs()
    n = len(steps); W = 640
    bw = 150 if n <= 6 else 128
    rx, ry = (W - bw) / 2 - 14, 120 + 8 * max(0, n - 4)
    cx, cy = W / 2, ry + 40
    H = cy + ry + 42
    body = d
    pos = [(cx + rx * math.sin(2 * math.pi * i / n), cy - ry * math.cos(2 * math.pi * i / n)) for i in range(n)]
    hs = [box_h(bw, *_split(s)) for s in steps]
    # arcs along the ellipse
    for i in range(n):
        a0 = 2 * math.pi * i / n; a1 = 2 * math.pi * (i + 1) / n
        pts = []
        for k in range(41):
            a = a0 + (a1 - a0) * k / 40
            px, py = cx + rx * math.sin(a), cy - ry * math.cos(a)
            pts.append((px, py))
        def inside(p, j):
            qx, qy = pos[j]; return abs(p[0] - qx) < bw / 2 + 6 and abs(p[1] - qy) < hs[j] / 2 + 6
        pts = [p for p in pts if not inside(p, i) and not inside(p, (i + 1) % n)]
        if len(pts) >= 2:
            body += '<polyline points="' + ' '.join(f'{p[0]:.1f},{p[1]:.1f}' for p in pts) + f'" class="al" marker-end="url(#{mid}a)"/>'
    for i, s in enumerate(steps):
        px, py = pos[i]
        body += box(px - bw / 2, py - hs[i] / 2, bw, hs[i], *_split(s))
    if center:
        cl = wrap(center, 22)
        body += text_block(cx, cy - (len(cl) - 1) * 8 + 4, cl, 't h')
    top = min(py - hs[i] / 2 for i, (px, py) in enumerate(pos))
    bot = max(py + hs[i] / 2 for i, (px, py) in enumerate(pos))
    return _svg(W, H, body, cap, alt).replace(f'viewBox="0 0 {W:.0f} {H:.0f}"', f'viewBox="0 {top - 8:.0f} {W:.0f} {bot - top + 16:.0f}"')


# ---------------------------------------------------------------- tree
def tree(root, kids, cap, alt=None):
    """root str; kids: list of str or (str, [leaf strings]) or (str, sub, [leaves])."""
    mid, d = _defs(); W = 640
    n = len(kids); colw = (W - 10) / n; bw = colw - 12
    body = d
    rw = min(320, max(160, len(root) * CW + 30)); rh = box_h(rw, root)
    body += box(W / 2 - rw / 2, 6, rw, rh, root, hl=True)
    y1 = rh + 44
    norm = []
    for k in kids:
        if isinstance(k, str): norm.append((k, None, []))
        elif len(k) == 2: norm.append((k[0], None, k[1]) if isinstance(k[1], list) else (k[0], k[1], []))
        else: norm.append(k)
    kh = max(box_h(bw, h, s) for h, s, _ in norm)
    busy = 6 + rh + 20
    body += f'<line x1="{W / 2}" y1="{6 + rh}" x2="{W / 2}" y2="{busy}" class="ln"/>'
    xs = [5 + colw * i + colw / 2 for i in range(n)]
    if n > 1:
        body += f'<line x1="{xs[0]:.1f}" y1="{busy}" x2="{xs[-1]:.1f}" y2="{busy}" class="ln"/>'
    ymax = y1 + kh
    for i, (h, s, leaves) in enumerate(norm):
        x = xs[i]
        body += arrow(x, busy, x, y1 - 2, mid)
        body += box(x - bw / 2, y1, bw, kh, h, s)
        y = y1 + kh + 10
        lc = max(6, int((bw - 16) / CWs))
        for lf in leaves:
            ll = wrap(lf, lc); lh = len(ll) * 14 + 10
            body += f'<rect x="{x - bw / 2 + 6:.1f}" y="{y:.1f}" width="{bw - 12:.1f}" height="{lh}" rx="5" class="b"/>'
            body += text_block(x, y + 16, ll, 'm', lh=14)
            y += lh + 6
        ymax = max(ymax, y)
    return _svg(W, ymax + 6, body, cap, alt)


# ---------------------------------------------------------------- compare
def compare(cols, cap, alt=None, hl=()):
    """cols: list of (heading, [items]) or (heading, sub, [items])."""
    W = 640; n = len(cols); gap = 12; cw = (W - 10 - gap * (n - 1)) / n
    body = ''
    norm = [(c[0], None, c[1]) if len(c) == 2 else c for c in cols]
    hh = max(box_h(cw, h, s) for h, s, _ in norm)
    ic = max(8, int((cw - 26) / CWs))
    heights = []
    for h, s, items in norm:
        y = 0
        for it in items: y += len(wrap(it, ic)) * 14 + 8
        heights.append(y)
    ch = hh + max(heights) + 14
    for i, (h, s, items) in enumerate(norm):
        x = 5 + i * (cw + gap)
        body += f'<rect x="{x:.1f}" y="5" width="{cw:.1f}" height="{ch:.1f}" rx="8" class="b"/>'
        body += box(x, 5, cw, hh, h, s, hl=(i in hl) or not hl)
        y = 5 + hh + 18
        for it in items:
            ll = wrap(it, ic)
            body += f'<circle cx="{x + 12:.1f}" cy="{y - 4:.1f}" r="2.6" class="af"/>'
            body += text_block(x + 20, y, ll, 'm', anchor='start', lh=14)
            y += len(ll) * 14 + 8
    return _svg(W, ch + 10, body, cap, alt)


# ---------------------------------------------------------------- layers
def layers(items, cap, alt=None, side=None):
    """Stack of bands top->bottom. items: str or (name, desc). side: optional label for an arrow along the stack."""
    mid, d = _defs(); W = 640; x0 = 10 + (40 if side else 0); bw = W - x0 - 10
    body = d; y = 6
    for i, it in enumerate(items):
        h, s = _split(it)
        nl = wrap(h, 26); sl = wrap(s, int((bw - 210) / CWs)) if s else []
        bh = max(len(nl) * 16, len(sl) * 14) + 20
        body += f'<rect x="{x0}" y="{y:.1f}" width="{bw}" height="{bh:.1f}" rx="6" class="{"a" if i % 2 == 0 else "b"}"/>'
        body += text_block(x0 + 14, y + bh / 2 - (len(nl) - 1) * 8 + 4.5, nl, 't h', anchor='start')
        body += text_block(x0 + 200, y + bh / 2 - (len(sl) - 1) * 7 + 4, sl, 'm', anchor='start', lh=14)
        y += bh + 4
    if side:
        body += arrow(24, y - 8, 24, 10, mid)
        body += f'<text transform="translate(18,{(y) / 2:.1f}) rotate(-90)" class="m" text-anchor="middle">{esc(side)}</text>'
    return _svg(W, y + 4, body, cap, alt)


# ---------------------------------------------------------------- hub
def hub(center, spokes, cap, alt=None):
    W = 640; n = len(spokes); bw = 150
    rx, ry = 225, 115 + 10 * max(0, n - 6)
    cx, cy = W / 2, ry + 36
    hs = [box_h(bw, *_split(s)) for s in spokes]
    body = ''
    pos = [(cx + rx * math.sin(2 * math.pi * i / n + (math.pi / n if n % 2 == 0 and n != 4 else 0)),
            cy - ry * math.cos(2 * math.pi * i / n + (math.pi / n if n % 2 == 0 and n != 4 else 0))) for i in range(n)]
    for (px, py) in pos:
        body += f'<line x1="{cx}" y1="{cy}" x2="{px:.1f}" y2="{py:.1f}" class="ln"/>'
    cwid = min(200, max(120, len(center) * CW + 30)); chh = box_h(cwid, center)
    body += box(cx - cwid / 2, cy - chh / 2, cwid, chh, center, hl=True, r=chh / 2 if chh < 40 else 12)
    for i, s in enumerate(spokes):
        px, py = pos[i]
        body += box(px - bw / 2, py - hs[i] / 2, bw, hs[i], *_split(s))
    top = min(py - hs[i] / 2 for i, (px, py) in enumerate(pos)); bot = max(py + hs[i] / 2 for i, (px, py) in enumerate(pos))
    return _svg(W, 10, body, cap, alt).replace('viewBox="0 0 640 10"', f'viewBox="0 {top - 6:.0f} 640 {bot - top + 12:.0f}"')


# ---------------------------------------------------------------- timeline / scale
def scale(marks, cap, alt=None, left='', right='', log=False):
    """Horizontal axis with labelled marks. marks: (pos 0..1 or value, label, note)."""
    W = 640; x0, x1 = 30, 610; y = 90; xin = 60
    body = f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" class="ln" style="stroke-width:2"/>'
    vals = [m[0] for m in marks]
    lo, hi = min(vals), max(vals)
    if log:
        lo, hi = math.log10(lo), math.log10(hi)
    for i, m in enumerate(marks):
        v = math.log10(m[0]) if log else m[0]
        x = x0 + xin + (v - lo) / ((hi - lo) or 1) * (x1 - x0 - 2 * xin)
        up = i % 2 == 0
        body += f'<circle cx="{x:.1f}" cy="{y}" r="5" class="af"/>'
        body += f'<line x1="{x:.1f}" y1="{y + (-8 if up else 8)}" x2="{x:.1f}" y2="{y + (-26 if up else 26)}" class="gr"/>'
        ll = wrap(m[1], 18); nl = wrap(m[2], 20) if len(m) > 2 and m[2] else []
        if up:
            yy = y - 32 - (len(ll) - 1) * 15 - len(nl) * 13
            body += text_block(x, yy, ll, 't h', lh=15) + text_block(x, yy + len(ll) * 15, nl, 'm', lh=13)
        else:
            body += text_block(x, y + 42, ll, 't h', lh=15) + text_block(x, y + 42 + len(ll) * 15, nl, 'm', lh=13)
    if left: body += f'<text x="{x0}" y="{y + 92}" class="m" text-anchor="start">← {esc(left)}</text>'
    if right: body += f'<text x="{x1}" y="{y + 92}" class="m" text-anchor="end">{esc(right)} →</text>'
    return _svg(W, 10, body, cap, alt).replace('viewBox="0 0 640 10"', 'viewBox="0 -10 640 200"')


# ---------------------------------------------------------------- grid / table
def grid(rows, cols, cells, cap, alt=None, hl=(), corner=''):
    """Matrix of cells with row and column headers. hl: set of (r,c) to highlight."""
    W = 640; nr, nc = len(rows), len(cols)
    rw = min(180, max(70, max(len(r) for r in rows) * CW + 20)) if rows else 0
    cw = (W - 10 - rw) / nc
    hh = max(box_h(cw, c) for c in cols)
    ch = max(box_h(cw, cells[i][j]) for i in range(nr) for j in range(nc))
    ch = max(ch, max(box_h(rw - 4, r) for r in rows) if rows else 0)
    body = ''
    if corner: body += text_block(5 + rw / 2, 5 + hh / 2 + 4, [corner], 'm')
    for j, c in enumerate(cols):
        body += box(5 + rw + j * cw + 2, 5, cw - 4, hh - 4, c, hl=True)
    for i, r in enumerate(rows):
        y = 5 + hh + i * ch
        body += f'<text x="{5 + rw - 10}" y="{y + ch / 2 + 4:.1f}" class="t h" text-anchor="end">{esc(r)}</text>'
        for j in range(nc):
            body += box(5 + rw + j * cw + 2, y + 2, cw - 4, ch - 4, cells[i][j], hl=(i, j) in hl)
    return _svg(W, 10 + hh + nr * ch, body, cap, alt)


# ---------------------------------------------------------------- plot
def _ticks(lo, hi, n=5):
    span = hi - lo; raw = span / n; mag = 10 ** math.floor(math.log10(raw)); st = mag
    for m in (1, 2, 2.5, 5, 10):
        if raw <= m * mag: st = m * mag; break
    t = math.ceil(lo / st) * st; out = []
    while t <= hi + 1e-9:
        out.append(round(t, 10)); t += st
    return out


def _fmt(v):
    if abs(v) >= 1000 or (abs(v) < 0.01 and v != 0): return f'{v:.0e}'.replace('e+0', 'e').replace('e-0', 'e-')
    return f'{v:g}'


def plot(series, cap, xr, yr, xl='', yl='', pts=(), vlines=(), hlines=(), notes=(), alt=None, H=300, logy=False, area=None, xticks=None, yticks=None, rings=()):
    """series: list of (fn, label, cls) cls in a|w|m|i (accent, warn, muted, ink-dashed). pts: (x,y,cls). notes: (x,y,text,anchor)."""
    W = 640; L, R, T, B = 52, 18, 14, 40
    fy = (lambda v: math.log10(v)) if logy else (lambda v: v)
    ylo, yhi = fy(yr[0]), fy(yr[1])
    sx = lambda x: L + (x - xr[0]) / (xr[1] - xr[0]) * (W - L - R)
    sy = lambda y: T + (1 - (fy(y) - ylo) / (yhi - ylo)) * (H - T - B)
    body = ''
    xt = xticks if xticks is not None else _ticks(*xr)
    yt = yticks if yticks is not None else ([10 ** k for k in range(math.ceil(ylo), math.floor(yhi) + 1, 1 if yhi - ylo <= 7 else 2)] if logy else _ticks(*yr))
    for x in xt:
        x, xlab = x if isinstance(x, tuple) else (x, _fmt(x))
        body += f'<line x1="{sx(x):.1f}" y1="{T}" x2="{sx(x):.1f}" y2="{H - B}" class="gr"/><text x="{sx(x):.1f}" y="{H - B + 15}" class="m" text-anchor="middle">{xlab}</text>'
    for y in yt:
        body += f'<line x1="{L}" y1="{sy(y):.1f}" x2="{W - R}" y2="{sy(y):.1f}" class="gr"/><text x="{L - 6}" y="{sy(y) + 4:.1f}" class="m" text-anchor="end">{_fmt(y)}</text>'
    if xr[0] < 0 < xr[1]: body += f'<line x1="{sx(0):.1f}" y1="{T}" x2="{sx(0):.1f}" y2="{H - B}" class="ln"/>'
    if not logy and yr[0] < 0 < yr[1]: body += f'<line x1="{L}" y1="{sy(0):.1f}" x2="{W - R}" y2="{sy(0):.1f}" class="ln"/>'
    body += f'<rect x="{L}" y="{T}" width="{W - L - R}" height="{H - T - B}" class="frame"/>'
    if xl: body += f'<text x="{(L + W - R) / 2}" y="{H - 6}" class="m" text-anchor="middle">{esc(xl)}</text>'
    if yl: body += f'<text transform="translate(13,{(T + H - B) / 2}) rotate(-90)" class="m" text-anchor="middle">{esc(yl)}</text>'
    for v in vlines:
        x, lab = (v, '') if not isinstance(v, tuple) else v
        body += f'<line x1="{sx(x):.1f}" y1="{T}" x2="{sx(x):.1f}" y2="{H - B}" class="dash"/>'
        if lab: body += f'<text x="{sx(x) + 4:.1f}" y="{T + 13}" class="m">{esc(lab)}</text>'
    for v in hlines:
        y, lab = (v, '') if not isinstance(v, tuple) else v
        body += f'<line x1="{L}" y1="{sy(y):.1f}" x2="{W - R}" y2="{sy(y):.1f}" class="dash"/>'
        if lab: body += f'<text x="{W - R - 4}" y="{sy(y) - 5:.1f}" class="m" text-anchor="end">{esc(lab)}</text>'
    clsmap = {'a': 'al', 'w': 'w', 'm': 'ln', 'i': 'id'}
    if area:
        f, a, b = area; xs = [a + (b - a) * k / 120 for k in range(121)]
        pp = [f'{sx(a):.1f},{sy(max(yr[0], 0) if not logy else yr[0]):.1f}'] + [f'{sx(x):.1f},{sy(min(max(f(x), yr[0]), yr[1])):.1f}' for x in xs] + [f'{sx(b):.1f},{sy(max(yr[0], 0) if not logy else yr[0]):.1f}']
        body += f'<polygon points="{" ".join(pp)}" class="ar"/>'
    _id[0] += 1; cid = f'cp{_id[0]}'
    body += f'<clipPath id="{cid}"><rect x="{L}" y="{T - 2}" width="{W - L - R}" height="{H - T - B + 4}"/></clipPath>'
    for si, ser in enumerate(series):
        f, lab, cls = ser[:3]; lx = ser[3] if len(ser) > 3 else None
        segs, cur = [], []
        for k in range(401):
            x = xr[0] + (xr[1] - xr[0]) * k / 400
            try:
                y = f(x)
                ok = y is not None and math.isfinite(y) and (y > 0 or not logy) and yr[0] - (yr[1] - yr[0]) * 0.02 <= y <= yr[1] + (yr[1] - yr[0]) * 0.02
            except (ValueError, ZeroDivisionError, OverflowError):
                ok = False
            if ok: cur.append((sx(x), sy(y)))
            elif cur: segs.append(cur); cur = []
        if cur: segs.append(cur)
        for sg in segs:
            if len(sg) > 1:
                body += '<polyline points="' + ' '.join(f'{a:.1f},{b:.1f}' for a, b in sg) + f'" class="{clsmap[cls]}" clip-path="url(#{cid})"/>'
        if lab and lx is not None:
            body += f'<text x="{sx(lx):.1f}" y="{sy(min(max(f(lx), yr[0]), yr[1])) - 9:.1f}" class="lbl l{cls}" text-anchor="middle">{esc(lab)}</text>'
        elif lab and segs:
            # label near the point 85% along the longest segment
            sg = max(segs, key=len); px, py = sg[int(len(sg) * 0.86)]
            body += f'<text x="{px + 4:.1f}" y="{py - 7:.1f}" class="lbl l{cls}" text-anchor="end">{esc(lab)}</text>'
    for p in pts:
        x, y, c = p[0], p[1], (p[2] if len(p) > 2 else 'a')
        body += f'<circle cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="4" class="{"af" if c == "a" else "wf" if c == "w" else "mf"}"/>'
        if len(p) > 3:
            rt = sx(x) > W - 140
            body += f'<text x="{sx(x) + (-7 if rt else 7):.1f}" y="{sy(y) - 7:.1f}" class="m" text-anchor="{"end" if rt else "start"}">{esc(p[3])}</text>'
    for x, y in rings:
        body += f'<circle cx="{sx(x):.1f}" cy="{sy(y):.1f}" r="9" class="id" style="stroke-dasharray:none"/>'
    for n_ in notes:
        x, y, t = n_[0], n_[1], n_[2]; an = n_[3] if len(n_) > 3 else 'start'
        body += f'<text x="{sx(x):.1f}" y="{sy(y):.1f}" class="t" text-anchor="{an}">{esc(t)}</text>'
    return _svg(W, H, body, cap, alt)


def bars(items, cap, alt=None, unit='', hl=(), maxv=None):
    """Horizontal bars: (label, value[, note])."""
    W = 640; lw = min(220, max(80, max(len(i[0]) for i in items) * CW + 14)); bh = 26
    mx = maxv or max(i[1] for i in items); body = ''
    for k, it in enumerate(items):
        y = 6 + k * (bh + 8); w = (W - lw - 90) * it[1] / mx
        body += f'<text x="{lw - 8}" y="{y + bh / 2 + 4.5}" class="t" text-anchor="end">{esc(it[0])}</text>'
        body += f'<rect x="{lw}" y="{y}" width="{max(w, 1.5):.1f}" height="{bh}" rx="3" class="{"barw" if k in hl else "bar"}"/>'
        lab = f'{it[1]:g}{unit}' + (f'  {it[2]}' if len(it) > 2 else '')
        body += f'<text x="{lw + w + 6:.1f}" y="{y + bh / 2 + 4.5}" class="m">{esc(lab)}</text>'
    return _svg(W, 6 + len(items) * (bh + 8), body, cap, alt)


def raw(svg_body, W, H, cap, alt=None):
    """Hand-drawn figure: body uses the same classes (b a t m h ln al w af wf mf gr dash ar frame)."""
    mid, d = _defs()
    return _svg(W, H, d + svg_body.replace('AARROW', f'url(#{mid}a)').replace('ARROW', f'url(#{mid})'), cap, alt)
