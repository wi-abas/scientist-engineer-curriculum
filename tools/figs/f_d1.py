import math, random
from dg import *

F = {}


# ---------------------------------------------------------------- local helpers
import dg as _dg


def _fmt2(v):
    if v == int(v) and 1000 <= abs(v) < 1e6:
        return f'{int(v):,}'.replace(',', ' ') if abs(v) >= 10000 else str(int(v))
    return _dg._fmt_orig(v)


_dg._fmt_orig = getattr(_dg, '_fmt_orig', _dg._fmt)


def plot(*a, **k):
    """dg.plot with whole-number tick labels written out (1000, 25 000) instead of 1e3."""
    old = _dg._fmt; _dg._fmt = _fmt2
    try:
        return _dg.plot(*a, **k)
    finally:
        _dg._fmt = old

def _map(xr, yr, H=300, W=640, L=52, R=18, T=14, B=40):
    """Same coordinate mapping that dg.plot uses, for drawing overlays on a plot."""
    sx = lambda x: L + (x - xr[0]) / (xr[1] - xr[0]) * (W - L - R)
    sy = lambda y: T + (1 - (y - yr[0]) / (yr[1] - yr[0])) * (H - T - B)
    return sx, sy


def over(fig, body):
    """Insert extra SVG (using the dg classes) into a figure produced by plot()."""
    i = fig.rindex('</svg>')
    return fig[:i] + body + fig[i:]


def _mid(fig):
    import re as _re
    return _re.search(r'marker id="(ah\d+)"', fig)


def pl(pts, cls='al', extra=''):
    return '<polyline points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" class="{cls}" {extra}/>'


def txt(x, y, s, cls='m', an='middle'):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{an}">{esc(s)}</text>'


def ln(x1, y1, x2, y2, cls='ln', arrow=None):
    m = '' if not arrow else f' marker-end="{arrow}"'
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}"{m}/>'


def dot(x, y, cls='af', r=4):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="{cls}"/>'


def rect(x, y, w, h, cls='b', rx=0):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" class="{cls}"/>'


def curve(sx, sy, fxy, t0, t1, cls='al', n=200, extra=''):
    """Parametric curve t -> (x, y) in data coordinates, drawn with the mapping sx, sy."""
    return pl([(sx(fxy(t0 + (t1 - t0) * k / n)[0]), sy(fxy(t0 + (t1 - t0) * k / n)[1])) for k in range(n + 1)], cls, extra)


def eqmap(ox, oy, s):
    """Equal-scale mapping for raw drawings: data (0,0) at pixel (ox, oy), s px per unit, y up."""
    return (lambda x: ox + x * s), (lambda y: oy - y * s)


def arc(cx, cy, r, a0, a1, cls='ln', n=40):
    """Arc in pixel space centred (cx, cy), angles in degrees measured anticlockwise (y up)."""
    return pl([(cx + r * math.cos(math.radians(a0 + (a1 - a0) * k / n)), cy - r * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)], cls)


def polar(cx, cy, r, a):
    return cx + r * math.cos(math.radians(a)), cy - r * math.sin(math.radians(a))


def poly(pts, cls='b', extra=''):
    return '<polygon points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" class="{cls}" {extra}/>'


def axes(sx, sy, xr, yr, xl='', yl='', ox=0, oy=0, arrow='ARROW'):
    """Plain x/y axes through (ox, oy) with arrowheads, for raw() drawings."""
    s = ln(sx(xr[0]), sy(oy), sx(xr[1]), sy(oy), 'ln', arrow) + ln(sx(ox), sy(yr[0]), sx(ox), sy(yr[1]), 'ln', arrow)
    if xl: s += txt(sx(xr[1]) - 2, sy(oy) + 16, xl, 'm', 'end')
    if yl: s += txt(sx(ox) + 8, sy(yr[1]) + 10, yl, 'm', 'start')
    return s


F['d1-14'] = plot([(lambda x, c=c: math.sqrt((c - x * x) / 2) if c - x * x >= 0 else None, f'f = {c}', 'a') for c in (1, 2, 4, 8)] +
                  [(lambda x, c=c: -math.sqrt((c - x * x) / 2) if c - x * x >= 0 else None, '', 'a') for c in (1, 2, 4, 8)],
                  'Contour map of f(x, y) = x² + 2y². Each curve joins points at the same height. The gradient ∇f = (2x, 4y) always points straight across the contours, uphill, and is longest where they crowd together.',
                  (-3.2, 3.2), (-2.2, 2.2), 'x', 'y', pts=[(0, 0, 'w', 'minimum')], H=320)

F['d1-16'] = flow([('Sketch the region', 'find its boundaries'), ('Pick an order', 'dy then dx, or dx then dy'), ('Inner integral', 'treat the outer variable as a constant'), ('Outer integral', 'integrate the result across the range')],
                  'Recipe for a double integral: the hard part is the limits, which come from the picture of the region, not the integrand.')

F['d1-17'] = compare([('Gradient ∇f', 'scalar → vector', ['Direction of steepest increase', 'Length = slope in that direction', 'Example: heat flows down −∇T']),
                      ('Divergence ∇·F', 'vector → scalar', ['How much a field spreads out from a point', 'Positive = source, negative = sink', 'Divergence theorem: total outflow through a surface']),
                      ('Curl ∇×F', 'vector → vector', ['How much a field swirls around a point', 'Axis of the spin, by the right-hand rule', "Stokes' theorem: circulation round a loop"])],
                     'The three derivative operations of vector calculus, what goes in, what comes out and what each one measures.')

F['d1-19'] = grid(['row 1 of A = (1, 2)', 'row 2 of A = (3, 4)'], ['col 1 of B = (5, 7)', 'col 2 of B = (6, 8)'],
                  [['1·5 + 2·7 = 19', '1·6 + 2·8 = 22'], ['3·5 + 4·7 = 43', '3·6 + 4·8 = 50']],
                  'Each entry of AB is a row of A dotted with a column of B. For A = [[1,2],[3,4]] and B = [[5,6],[7,8]], entry (2,1) is row 2 · column 1 = 43.', hl={(1, 0)})

F['d1-21'] = flow([('Vectors', 'arrows, lists of numbers, even functions'), ('Span', 'everything you can build by adding and scaling them'), ('Linear independence', 'none of them is redundant'),
                   ('Basis', 'an independent set that spans the space'), ('Dimension', 'the number of vectors in any basis')],
                  'The chain of definitions in linear algebra, each built on the one before.', hl=(3,))

F['d1-22'] = flow([('Vᵀ: rotate', 'line up the input with the special directions'), ('Σ: stretch', 'scale each direction by a singular value σᵢ ≥ 0'), ('U: rotate', 'turn the result into the output directions')],
                  'Every matrix factors as A = U Σ Vᵀ: a rotation, a stretch along perpendicular axes, then another rotation. Keeping only the largest σᵢ gives the best low-rank approximation.', hl=(1,))

F['d1-23'] = compare([('Complement', ['P(not A) = 1 − P(A)', 'Useful for "at least one" questions']),
                      ('Addition', ['P(A or B) = P(A) + P(B) − P(A and B)', 'Subtract the overlap so you don\'t count it twice']),
                      ('Multiplication', ['P(A and B) = P(A) · P(B | A)', 'Becomes P(A)·P(B) only if independent']),
                      ('Conditional', ['P(A | B) = P(A and B) / P(B)', 'Shrinks the world to the cases where B happened'])],
                     'Four rules that solve most probability problems.')

_ln = lambda x: math.exp(-(math.log(x) - 0.7) ** 2 / (2 * 0.45 ** 2)) / (x * 0.45 * math.sqrt(2 * math.pi)) if x > 0 else 0
F['d1-26'] = [plot([(_ln, '', 'a')], 'A right-skewed distribution (like incomes or reaction times). The long right tail drags the mean above the median, which is why the median is the better "typical value" for skewed data.',
                   (0, 7), (0, 0.42), 'value', 'density', vlines=[(math.exp(0.7 - 0.45 ** 2), 'mode'), (math.exp(0.7), 'median'), (math.exp(0.7 + 0.45 ** 2 / 2), 'mean')], area=(_ln, 0.01, 7)),
              compare([('Descriptive statistics', ['Summarise the data you have', 'Mean, median, spread, plots', 'No uncertainty about the sample itself']),
                       ('Inferential statistics', ['Reason from a sample to the population', 'Confidence intervals, hypothesis tests', 'Always comes with uncertainty'])], 'The two jobs of statistics.')]

_n = lambda x: math.exp(-x * x / 2) / math.sqrt(2 * math.pi)
F['d1-27'] = [plot([(_n, 'null distribution', 'a', 0)], 'Under the null hypothesis the test statistic follows this curve. Results beyond ±1.96 (the shaded tails hold 5% in total) are unusual enough to reject the null at α = 0.05.',
                   (-4, 4), (0, 0.45), 'test statistic z', 'density', area=(_n, 1.96, 4), vlines=[(-1.96, '−1.96'), (1.96, '+1.96')], notes=[(2.9, 0.07, '2.5%', 'middle'), (-2.9, 0.07, '2.5%', 'middle')]),
              grid(['Reject H₀', 'Do not reject H₀'], ['H₀ is true', 'H₀ is false'], [['Type I error (false positive), rate α', 'Correct (power = 1 − β)'], ['Correct', 'Type II error (false negative), rate β']],
                   'The four possible outcomes of a test. You control α directly; you reduce β by collecting more data.', hl={(0, 0), (1, 1)})]

F['d1-29'] = grid(['T, T', 'T, F', 'F, T', 'F, F'], ['p AND q', 'p OR q', 'p → q', 'NOT p'],
                  [['T', 'T', 'T', 'F'], ['F', 'T', 'F', 'F'], ['F', 'T', 'T', 'T'], ['F', 'F', 'T', 'T']],
                  'Truth table for the basic connectives (rows give the values of p, q). Note that "p → q" is false only when a true premise leads to a false conclusion.', hl={(1, 2)}, corner='p, q')

F['d1-30'] = grid(['Order matters', "Order doesn't matter"], ['Repetition allowed', 'No repetition'],
                  [['nᵏ  (PIN codes)', 'n! / (n−k)!  (race podiums)'], ['C(n+k−1, k)  (scoops of ice cream)', 'C(n, k) = n! / (k!(n−k)!)  (lottery tickets)']],
                  'Choosing k items from n: two yes/no questions decide which counting formula applies.')

F['d1-31'] = flow(['gcd(252, 105)', ('252 = 2·105 + 42', 'keep the remainder'), ('105 = 2·42 + 21', ''), ('42 = 2·21 + 0', 'remainder 0: stop'), ('gcd = 21', 'the last non-zero remainder')],
                  "Euclid's algorithm: replace (a, b) by (b, a mod b) until the remainder is zero. It takes only a handful of steps even for huge numbers.", hl=(4,))

F['d1-33'] = [compare([('Heat equation', 'uₜ = α uₓₓ', ['Parabolic', 'Smooths things out over time', 'Diffusion, heat, option pricing']),
                       ('Wave equation', 'uₜₜ = c² uₓₓ', ['Hyperbolic', 'Shapes travel without smoothing', 'Sound, strings, light']),
                       ('Laplace equation', 'uₓₓ + u_yy = 0', ['Elliptic', 'Steady state: no time at all', 'Electrostatics, steady heat flow'])],
                      'The three classic second-order PDEs and the behaviour each one describes.'),
              plot([(lambda x, t=t: math.exp(-x * x / (4 * t)) / math.sqrt(4 * math.pi * t), f't = {t}', c) for t, c in ((0.05, 'w'), (0.3, 'a'), (1.5, 'm'))],
                   'Heat equation in action: a spike of heat spreads and flattens. The area under each curve (total heat) stays the same.', (-5, 5), (0, 1.3), 'position x', 'temperature u')]

F['d1-34'] = plot([(lambda x: 10 ** x, 'truncation ∝ h', 'm', -3), (lambda x: 1e-16 / 10 ** x, 'round-off ∝ ε/h', 'w', -12), (lambda x: 10 ** x + 1e-16 / 10 ** x, 'total error', 'a', -6)],
                  'Error of a finite-difference derivative versus step size h. Shrinking h cuts truncation error but magnifies floating-point round-off; the best h (about 10⁻⁸ here) sits at the bottom of the V.',
                  (-14, 0), (1e-12, 10), 'log₁₀ of step size h', 'error (log scale)', logy=True, vlines=[(-8, 'best h')])

F['d1-35'] = plot([(lambda x: 0.5 * x * x, 'convex', 'a', -2.9), (lambda x: 0.15 * x ** 4 - 1.2 * x * x + 0.5 * x + 3, 'non-convex', 'w', 0.2)],
                  'A convex function has one valley, so any downhill method finds the global minimum. A non-convex one has several, and gradient descent can get stuck in the shallower local minimum.',
                  (-3.3, 3.3), (-1, 6), 'x', 'f(x)', pts=[(0, 0, 'a', 'convex: only min'), (1.89, 1.57, 'w', 'local min'), (-2.1, -0.42, 'w', 'global min of non-convex')])

F['d1-36'] = plot([(lambda p: -p * math.log2(p) - (1 - p) * math.log2(1 - p) if 0 < p < 1 else 0, 'H(p)', 'a')],
                  'Entropy of a coin that lands heads with probability p. A fair coin (p = 0.5) is the most uncertain, at exactly 1 bit; a rigged coin tells you less with each flip.',
                  (0, 1), (0, 1.1), 'probability of heads p', 'entropy (bits)', pts=[(0.5, 1, 'a', '1 bit'), (0.9, 0.469, 'm', 'p = 0.9: 0.47 bits')])

F['d1-38'] = flow([('Differential equation in t', 'hard: derivatives'), ('Laplace transform', 'd/dt becomes multiply by s'), ('Algebra in s', 'easy: solve for Y(s)'), ('Inverse transform', 'look up in a table'), ('Solution y(t)', '')],
                  'The Laplace transform turns calculus into algebra, then you translate back.', hl=(2,))

F['d1-39'] = flow([('Scalar', 'rank 0 · one number · temperature'), ('Vector', 'rank 1 · one index · velocity vᵢ'), ('Matrix', 'rank 2 · two indices · stress σᵢⱼ'), ('Higher tensor', 'rank 3+ · e.g. image batch [N, C, H, W]')],
                  'Tensors generalise numbers, vectors and matrices by the number of indices needed to pick out one component.')

F['d1-40'] = compare([('Riemann integral', ['Slice the x-axis into small intervals', 'Add up height × width', 'Fails for wildly discontinuous functions']),
                      ('Lebesgue integral', ['Slice the y-axis into value ranges', 'Ask how much x lies in each range (its measure)', 'Handles far more functions; limits behave well'])],
                     'Two ways to compute area: Riemann sorts by position, Lebesgue sorts by value, like counting money by piling coins of each denomination.')

F['d1-41'] = flow([('Complex differentiable', 'holomorphic on a region'), ('Cauchy–Riemann equations', 'uₓ = v_y, u_y = −vₓ'), ("Cauchy's theorem", 'loop integrals vanish'),
                   ('Infinitely differentiable', 'equal to its own power series'), ('Residue theorem', 'integrals = 2πi × sum of residues')],
                  'In complex analysis one derivative buys you everything: each step follows from the one above.', hl=(0, 4))

random.seed(3)
_paths = []
for _ in range(4):
    w = [0.0]
    for _ in range(200): w.append(w[-1] + random.gauss(0, 1) * math.sqrt(0.05))
    _paths.append(w)
F['d1-42'] = plot([(lambda x, p=p: p[min(200, int(x / 0.05))], '', c) for p, c in zip(_paths, 'aawm')] + [(lambda x: 2 * math.sqrt(x), '+2√t', 'i'), (lambda x: -2 * math.sqrt(x), '−2√t', 'i')],
                  'Four sample paths of Brownian motion. Each is random, but the spread grows like √t: about 95% of paths stay inside ±2√t.', (0, 10), (-8, 8), 'time t', 'W(t)')

F['d1-43'] = compare([('Finite-dimensional', ['vector v', 'dot product u·v', 'matrix A', 'eigenvector Av = λv', 'minimise f(x)']),
                      ('Function space', ['function f(x)', 'inner product ∫ f g dx', 'operator such as d²/dx²', 'eigenfunction: sin(nx) for d²/dx²', 'minimise a functional J[y]'])],
                     'Functional analysis: functions behave like vectors in infinite dimensions, so linear-algebra ideas carry over, line for line.')


# ================================================================ added figures (one block per lesson)
# ---- d1-1
def _strip(y, n, shade, lab, sub=''):
    x0, w = 170, 430; s = ''
    for k in range(n):
        cls = shade.get(k, 'b')
        st = ' style="opacity:.55"' if cls in ('af', 'wf') else ''
        s += f'<rect x="{x0 + k * w / n:.1f}" y="{y}" width="{w / n:.1f}" height="30" class="{cls}"{st}/>'
        s += f'<rect x="{x0 + k * w / n:.1f}" y="{y}" width="{w / n:.1f}" height="30" class="frame"/>'
    s += txt(x0 - 12, y + 20, lab, 't h', 'end')
    if sub: s += txt(x0 - 12, y + 36, sub, 'm', 'end')
    return s


F['d1-1'] = [raw(_strip(14, 4, {0: 'af'}, '1/4') + _strip(64, 6, {0: 'wf'}, '1/6') +
                 _strip(124, 12, {0: 'af', 1: 'af', 2: 'af', 3: 'wf', 4: 'wf'}, '3/12 + 2/12', '= 5/12') +
                 ln(277.5, 8, 277.5, 160, 'dash') + ln(241.7, 58, 241.7, 160, 'dash') +
                 txt(285, 176, 'a quarter = 3 twelfths', 'm', 'start') + txt(234, 192, 'a sixth = 2 twelfths', 'm', 'end'),
                 640, 200, 'Adding 1/4 + 1/6: quarters and sixths are different-sized pieces, so cut both into twelfths first. A quarter is 3 twelfths, a sixth is 2, so the sum is 5/12.')]


def _dil():
    k = 0.85; x0 = 120; s = ''
    for y, tot, lab in ((24, 350, 'before'), (94, 525, 'after')):
        s += rect(x0, y, 42 * k, 34, 'af') + rect(x0 + 42 * k, y, (tot - 42) * k, 34, 'a')
        s += txt(x0 - 10, y + 15, lab, 't h', 'end') + txt(x0 - 10, y + 30, f'{tot} g', 'm', 'end')
        s += txt(x0 + 42 * k + (tot - 42) * k / 2, y + 22, f'water {tot - 42} g', 't')
        s += txt(x0, y - 6, 'salt 42 g (' + ('12%' if tot == 350 else '8%') + ')', 'm', 'start')
    s += ln(x0 + 350 * k, 14, x0 + 350 * k, 136, 'dash')
    s += txt(x0 + 350 * k + 175 * k / 2, 150, '+175 g water added', 'm')
    return s


F['d1-1'].append(raw(_dil(), 640, 160, 'Diluting 350 g of 12% solution to 8%. The 42 g of salt never changes; only the total grows, so the new total must be 42 / 0.08 = 525 g, i.e. 175 g of extra water.'))
# ---- d1-2
F['d1-2'] = [flow(['3(x−4) + 5 = 20', ('3(x−4) = 15', 'subtract 5 from both sides'), ('x − 4 = 5', 'divide both sides by 3'), ('x = 9', 'add 4 to both sides')],
                  'Solving by undoing: each step does the same thing to both sides, peeling off the last operation applied to x first.', hl=(3,)),
             plot([(lambda x: (12 - 2 * x) / 3, '2x + 3y = 12', 'a', 5.6), (lambda x: x - 1, 'x − y = 1', 'w', 5.6)],
                  'Each equation is a line of solutions; the system’s solution is the one point on both lines, (3, 2). Parallel lines would never meet (no solution); identical lines meet everywhere.',
                  (-1, 7), (-2, 6), 'x', 'y', pts=[(3, 2, 'a')], notes=[(3.25, 1.2, 'solution (3, 2)')]),
             plot([(lambda t: -4.9 * t * t + 14.7 * t + 2 if t >= 0 else None, 'h(t)', 'a', 2.2), (lambda t: -4.9 * t * t + 14.7 * t + 2 if t <= 0 else None, '', 'm')],
                  'The ball’s height h(t) = −4.9t² + 14.7t + 2. The quadratic formula finds both places the parabola crosses h = 0; only t ≈ 3.13 s is after the throw.',
                  (-0.6, 3.6), (-4, 15), 'time t (s)', 'height h (m)', pts=[(3.13, 0, 'a'), (-0.13, 0, 'm'), (1.5, 13.025, 'm', 'top: 13.0 m at t = 1.5 s'), (0, 2, 'm')],
                  notes=[(-0.1, -2.6, 't ≈ −0.13 s (discard)', 'start'), (3.08, -1.8, 'lands: t ≈ 3.13 s', 'end'), (0.1, 0.7, 'thrown from 2 m', 'start')])]

# ---- d1-3
_sx, _sy = _map((-3, 3), (-1.3, 1.3))
F['d1-3'] = [plot([(lambda x: x * x + 1, '', 'a')],
                  'f(x) = x² + 1. Inputs 3 and −3 both give 10 (allowed: two inputs, one output). No input gives less than 1, so the range is y ≥ 1.',
                  (-4, 4), (0, 17), 'input x', 'output f(x)', pts=[(-3, 10, 'a', 'f(−3) = 10'), (3, 10, 'a'), (0, 1, 'w', 'f(0) = 1')], hlines=[(1, 'range starts at y = 1'), 10],
                  notes=[(2.85, 11, 'f(3) = 10', 'end'), (2.2, 14.5, 'f(x) = x² + 1', 'end')]),
             over(plot([], 'Vertical line test on the unit circle: the line x = 0 meets it at y = 1 and y = −1, so the whole circle is not a function. The top half alone is.',
                       (-3, 3), (-1.3, 1.3), 'x', 'y', vlines=[0], pts=[(0, 1, 'w'), (0, -1, 'w')],
                       notes=[(0.1, 1.1, '(0, 1)'), (0.1, -1.18, '(0, −1)'), (1.1, 0.6, 'top half y = √(1 − x²)'), (1.1, -0.6, 'bottom half'), (-0.1, 0.2, 'line x = 0', 'end')]),
                  curve(_sx, _sy, lambda t: (math.cos(t), math.sin(t)), 0, math.pi) + curve(_sx, _sy, lambda t: (math.cos(t), math.sin(t)), math.pi, 2 * math.pi, 'ln')),
             plot([(lambda x: x * x, '', 'm'), (lambda x: -2 * (x + 1) ** 2 + 3, '', 'a')],
                  'Building y = −2(x+1)² + 3 from y = x²: shift left 1, stretch by 2 and flip, lift by 3. The vertex travels from (0, 0) to (−1, 3), and x = 0 lands 2 below the top, at y = 1.',
                  (-4, 3), (-4, 6), 'x', 'y', pts=[(0, 0, 'm'), (-1, 3, 'a', 'vertex (−1, 3)'), (0, 1, 'a')],
                  notes=[(0.15, 1.4, '(0, 1)'), (-0.15, -0.7, '(0, 0)', 'end'), (2.9, 2.6, 'y = x²', 'end'), (-2.5, -1.5, 'y = −2(x+1)² + 3', 'end')]),
             plot([(lambda x: 2 * x + 3, '', 'a'), (lambda x: (x - 3) / 2, '', 'w'), (lambda x: x, '', 'i')],
                  'A function and its inverse are mirror images in the line y = x: (1, 5) is on f, so (5, 1) is on f⁻¹.',
                  (-4, 9.5), (-3, 9), 'x', 'y', H=560, pts=[(1, 5, 'a'), (5, 1, 'w')],
                  notes=[(1.3, 4.6, '(1, 5)'), (5.1, 1.5, '(5, 1)', 'end'), (2.3, 8.2, 'f(x) = 2x + 3', 'end'), (9.3, 3.7, 'f⁻¹(x) = (x − 3)/2', 'end'), (8.4, 7.4, 'y = x', 'start')])]
F['d1-3'] = [F['d1-3'][i] for i in (0, 1, 3, 2)]  # match marker order in the lesson

# ---- d1-4
def _d14_dist():
    sx, sy = eqmap(70, 236, 32); s = ''
    for i in range(0, 9): s += ln(sx(i), sy(0), sx(i), sy(6.6), 'gr')
    for j in range(0, 7): s += ln(sx(0), sy(j), sx(8.4), sy(j), 'gr')
    s += axes(sx, sy, (0, 8.4), (0, 6.6), 'x', 'y')
    s += poly([(sx(1), sy(2)), (sx(4), sy(2)), (sx(4), sy(6))], 'ar')
    s += ln(sx(1), sy(2), sx(4), sy(2), 'w') + ln(sx(4), sy(2), sx(4), sy(6), 'w') + ln(sx(1), sy(2), sx(4), sy(6), 'al')
    s += rect(sx(4) - 10, sy(2) - 10, 10, 10, 'frame')
    s += dot(sx(1), sy(2)) + dot(sx(4), sy(6)) + dot(sx(2.5), sy(4), 'mf')
    s += txt(sx(1) - 6, sy(2) + 16, '(1, 2)', 't', 'middle') + txt(sx(4) + 8, sy(6) + 4, '(4, 6)', 't', 'start')
    s += txt(sx(2.5), sy(2) + 16, 'Δx = 3', 'm') + txt(sx(4) + 8, sy(4) + 4, 'Δy = 4', 'm', 'start')
    s += txt(sx(2.5) - 10, sy(4) - 6, 'd = 5', 't h', 'end') + txt(sx(2.5) + 4, sy(4) + 22, 'M (2.5, 4)', 'm', 'start')
    s += txt(400, 70, 'd = √(Δx² + Δy²)', 't h', 'start') + txt(400, 94, '= √(3² + 4²) = √25 = 5', 't', 'start')
    s += txt(400, 140, 'midpoint = average of the ends', 'm', 'start') + txt(400, 160, 'M = ((1+4)/2, (2+6)/2) = (2.5, 4)', 'm', 'start')
    return s


def _d14_conics():
    s = ''
    # parabola x² = 12y, focus (0,3), directrix y = −3, point (6,3)
    sx, sy = eqmap(110, 150, 11)
    s += ln(sx(-8.5), sy(0), sx(8.5), sy(0), 'gr') + ln(sx(0), sy(-4), sx(0), sy(8.5), 'gr')
    s += curve(sx, sy, lambda t: (t, t * t / 12), -9.5, 9.5)
    s += ln(sx(-8.5), sy(-3), sx(8.5), sy(-3), 'dash') + txt(sx(-8.5), sy(-3) + 14, 'directrix y = −3', 'm', 'start')
    s += ln(sx(6), sy(3), sx(0), sy(3), 'w') + ln(sx(6), sy(3), sx(6), sy(-3), 'w')
    s += dot(sx(0), sy(3), 'mf') + dot(sx(6), sy(3)) + txt(sx(0) - 5, sy(3) - 6, 'focus', 'm', 'end')
    s += txt(sx(3), sy(3) - 6, '6', 'm') + txt(sx(6) + 5, sy(0) + 4, '6', 'm', 'start') + txt(sx(6) + 8, sy(3) + 14, '(6, 3)', 'm', 'start')
    s += txt(110, 222, 'Parabola x² = 12y', 't h') + txt(110, 238, 'equal distance to focus and line', 'm')
    # ellipse a=3, b=2
    sx, sy = eqmap(325, 120, 29); c = math.sqrt(5); P = (3 * math.cos(1), 2 * math.sin(1))
    s += curve(sx, sy, lambda t: (3 * math.cos(t), 2 * math.sin(t)), 0, 2 * math.pi)
    s += ln(sx(-c), sy(0), sx(P[0]), sy(P[1]), 'w') + ln(sx(c), sy(0), sx(P[0]), sy(P[1]), 'w')
    s += dot(sx(-c), sy(0), 'mf') + dot(sx(c), sy(0), 'mf') + dot(sx(P[0]), sy(P[1]))
    s += txt(sx(-c), sy(0) + 16, 'F₁', 'm') + txt(sx(c), sy(0) + 16, 'F₂', 'm')
    s += txt(325, 222, 'Ellipse x²/9 + y²/4 = 1', 't h') + txt(325, 238, 'PF₁ + PF₂ = 6 for every point', 'm')
    # hyperbola a=1.5, b=1.2
    sx, sy = eqmap(535, 120, 22); a, b = 1.5, 1.2; c = math.sqrt(a * a + b * b); P = (a * math.cosh(0.9), b * math.sinh(0.9))
    s += curve(sx, sy, lambda t: (a * math.cosh(t), b * math.sinh(t)), -1.65, 1.65) + curve(sx, sy, lambda t: (-a * math.cosh(t), b * math.sinh(t)), -1.65, 1.65)
    s += ln(sx(-c), sy(0), sx(P[0]), sy(P[1]), 'w') + ln(sx(c), sy(0), sx(P[0]), sy(P[1]), 'w')
    s += dot(sx(-c), sy(0), 'mf') + dot(sx(c), sy(0), 'mf') + dot(sx(P[0]), sy(P[1]))
    s += txt(sx(-c) - 6, sy(0) - 8, 'F₁', 'm', 'end') + txt(sx(c) + 6, sy(0) + 16, 'F₂', 'm', 'start')
    s += txt(535, 222, 'Hyperbola', 't h') + txt(535, 238, '|PF₁ − PF₂| = 3 for every point', 'm')
    return s


def _d14_ex():
    s = ''
    sx, sy = eqmap(160, 140, 17)
    s += ln(sx(-6.5), sy(0), sx(6.5), sy(0), 'gr') + ln(sx(0), sy(-6.5), sx(0), sy(6.5), 'gr')
    s += curve(sx, sy, lambda t: (5 * math.cos(t), 5 * math.sin(t)), 0, 2 * math.pi, 'ln')
    s += ln(sx(0), sy(0), sx(3), sy(4), 'dash') + ln(sx(-1), sy(7), sx(8.33 - 0.5), sy(-0.0 + 0.375), 'al')
    s += dot(sx(3), sy(4)) + txt(sx(3) + 8, sy(4) - 8, '(3, 4)', 't', 'start') + txt(sx(1.2), sy(2.6), 'r = 5', 'm', 'end')
    s += txt(sx(4.5), sy(6.2), '3x + 4y = 25', 'lbl la', 'start')
    s += txt(160, 268, 'Tangent at (3, 4): perpendicular to the', 'm') + txt(160, 284, 'radius, at distance exactly 5 from O', 'm')
    sx, sy = eqmap(480, 140, 24); r = math.sqrt(13)
    s += ln(sx(-4.6), sy(0), sx(4.6), sy(0), 'gr') + ln(sx(0), sy(-4.6), sx(0), sy(4.6), 'gr')
    s += curve(sx, sy, lambda t: (r * math.cos(t), r * math.sin(t)), 0, 2 * math.pi, 'ln')
    s += ln(sx(-4.5), sy(-3.5), sx(3.4), sy(4.4), 'al')
    s += dot(sx(2), sy(3)) + dot(sx(-3), sy(-2)) + txt(sx(2) - 8, sy(3) - 6, '(2, 3)', 't', 'end') + txt(sx(-3) - 6, sy(-2) - 8, '(−3, −2)', 't', 'end')
    s += txt(sx(3.3), sy(4.4) + 4, 'y = x + 1', 'lbl la', 'end') + txt(sx(2.6), sy(-3.2), 'x² + y² = 13', 'm', 'start')
    s += txt(480, 268, 'Substituting the line gives (x+3)(x−2) = 0:', 'm') + txt(480, 284, 'two roots, two crossing points', 'm')
    return s


F['d1-4'] = [raw(_d14_dist(), 640, 250, 'The distance formula is Pythagoras: the horizontal gap Δx and vertical gap Δy are the legs of a right triangle whose hypotenuse is the straight-line distance. The midpoint averages the coordinates.'),
             raw(_d14_conics(), 640, 248, 'Each conic is a distance condition. Parabola: (6, 3) is 6 from the focus and 6 from the directrix. Ellipse: the two focal distances add to a constant. Hyperbola: they differ by a constant.'),
             raw(_d14_ex(), 640, 292, 'Worked examples 1 and 2. A tangent touches once and sits at distance r from the centre; a line closer than r cuts the circle twice.')]

# ---- d1-5
def _d15_par():
    A, B, C = (210, 50), (80, 220), (430, 220); s = ''; ab = math.degrees(math.atan2(-(B[1] - A[1]), B[0] - A[0])) % 360; ac = math.degrees(math.atan2(-(C[1] - A[1]), C[0] - A[0])) % 360
    s += poly([A, B, C], 'b') + ln(40, 50, 600, 50, 'id')
    s += arc(*B, 34, 0, ab - 180, 'al') + arc(*C, 34, ac - 180, 180, 'w') + arc(*A, 26, ab, ac, 'ln')
    s += arc(*A, 34, 180, ab, 'al') + arc(*A, 34, ac, 360, 'w')
    s += txt(B[0] + 44, B[1] - 10, 'B', 'lbl la') + txt(C[0] - 46, C[1] - 10, 'C', 'lbl lw')
    s += txt(A[0] - 50, A[1] + 22, 'B', 'lbl la') + txt(A[0] + 52, A[1] + 22, 'C', 'lbl lw') + txt(A[0], A[1] + 44, 'A', 't h')
    s += txt(B[0] - 8, B[1] + 6, 'B', 't h', 'end') + txt(C[0] + 8, C[1] + 6, 'C', 't h', 'start') + txt(A[0], A[1] - 10, 'A', 't h')
    s += txt(600, 42, 'line through A parallel to BC', 'm', 'end')
    s += txt(470, 120, 'alternate angles are equal,', 'm', 'start') + txt(470, 136, 'so B + A + C fill a', 'm', 'start') + txt(470, 152, 'straight line: 180°', 'm', 'start')
    return s


def _d15_pyth():
    o, k = (40, 250), 30; s = ''
    P = lambda x, y: (o[0] + x * k, o[1] - y * k)
    s += poly([P(0, 0), P(7, 0), P(7, 7), P(0, 7)], 'b')
    s += poly([P(3, 0), P(7, 3), P(4, 7), P(0, 4)], 'b')
    for tri in ([P(0, 0), P(3, 0), P(0, 4)], [P(7, 0), P(7, 3), P(3, 0)], [P(7, 7), P(4, 7), P(7, 3)], [P(0, 7), P(0, 4), P(4, 7)]):
        s += poly(tri, 'ar')
    s += txt(*P(1.5, -0.55), 'a', 'm') + txt(*P(5, -0.55), 'b', 'm') + txt(P(0, 2)[0] - 8, P(0, 2)[1] + 4, 'b', 'm', 'end') + txt(P(0, 5.5)[0] - 8, P(0, 5.5)[1] + 4, 'a', 'm', 'end')
    s += txt(*P(5.3, 1.3), 'c', 'm') + txt(P(3.5, 3.5)[0], P(3.5, 3.5)[1] + 5, 'c²', 't h')
    x = 320
    s += txt(x, 70, 'Big square, side a + b:', 't h', 'start')
    s += txt(x, 96, 'area = (a + b)² = a² + 2ab + b²', 't', 'start')
    s += txt(x, 130, 'Same square, counted by pieces:', 't h', 'start')
    s += txt(x, 156, '4 triangles: 4 · ½ab = 2ab', 't', 'start') + txt(x, 178, 'tilted square: c²', 't', 'start')
    s += txt(x, 214, 'so a² + 2ab + b² = 2ab + c²', 't', 'start') + txt(x, 238, 'and a² + b² = c²', 't h', 'start')
    return s


def _d15_circ():
    s = ''; cx, cy, r = 160, 130, 95; O = (cx, cy)
    A, B, P = polar(cx, cy, r, 205), polar(cx, cy, r, 335), polar(cx, cy, r, 100)
    s += f'<circle cx="{cx}" cy="{cy}" r="{r}" class="ln"/>'
    s += ln(*O, *A, 'al') + ln(*O, *B, 'al') + ln(*P, *A, 'w') + ln(*P, *B, 'w')
    s += arc(*O, 24, 205, 335, 'al')
    aPA = math.degrees(math.atan2(-(A[1] - P[1]), A[0] - P[0])); aPB = math.degrees(math.atan2(-(B[1] - P[1]), B[0] - P[0]))
    s += arc(*P, 30, aPA, aPB, 'w')
    s += dot(*O, 'mf') + dot(*A) + dot(*B) + dot(*P, 'wf')
    s += txt(cx + 4, cy + 44, '130°', 'lbl la') + txt(P[0] + 2, P[1] + 46, '65°', 'lbl lw')
    s += txt(O[0] + 10, O[1] - 6, 'O', 't h', 'start') + txt(A[0] - 6, A[1] + 14, 'A', 't h', 'end') + txt(B[0] + 6, B[1] + 14, 'B', 't h', 'start') + txt(P[0], P[1] - 8, 'P', 't h')
    s += txt(cx, 252, 'centre angle = 2 × circumference angle', 'm')
    cx, cy = 480, 160; A, B, P = (cx - r, cy), (cx + r, cy), polar(cx, cy, r, 62)
    s += arc(cx, cy, r, 0, 180) + ln(*A, *B, 'al') + ln(*A, *P, 'w') + ln(*B, *P, 'w') + dot(cx, cy, 'mf') + dot(*A) + dot(*B) + dot(*P, 'wf')
    ua = (A[0] - P[0], A[1] - P[1]); ub = (B[0] - P[0], B[1] - P[1]); na = math.hypot(*ua); nb = math.hypot(*ub)
    q = 12; c1 = (P[0] + ua[0] / na * q, P[1] + ua[1] / na * q); c2 = (P[0] + ub[0] / nb * q, P[1] + ub[1] / nb * q)
    s += pl([c1, (c1[0] + ub[0] / nb * q, c1[1] + ub[1] / nb * q), c2], 'ln')
    s += txt(A[0] - 6, A[1] + 4, 'A', 't h', 'end') + txt(B[0] + 6, B[1] + 4, 'B', 't h', 'start') + txt(P[0] + 6, P[1] - 6, 'P', 't h', 'start')
    s += txt(cx, cy + 18, 'diameter: centre angle 180°', 'm') + txt(cx, 252, 'angle in a semicircle = 90°', 'm')
    return s


def _d15_shadow():
    k = 17; g = 210; s = ''
    s += ln(20, g, 620, g, 'ln')
    # tree: height 12, shadow 16
    tx = 60; s += poly([(tx, g), (tx, g - 12 * k), (tx + 16 * k, g)], 'ar') + ln(tx, g, tx, g - 12 * k, 'al') + ln(tx, g - 12 * k, tx + 16 * k, g, 'dash')
    s += txt(tx - 6, g - 6 * k, 'h = 12 m', 't h', 'end') + txt(tx + 8 * k, g + 16, 'shadow 16 m', 'm')
    px = 420; s += poly([(px, g), (px, g - 1.8 * k), (px + 2.4 * k, g)], 'ar') + ln(px, g, px, g - 1.8 * k, 'al') + ln(px - 1.8 * k * 16 / 12 * 2, g - 1.8 * k * 3, px + 2.4 * k, g, 'dash')
    s += txt(px - 6, g - 10, '1.8 m', 't h', 'end') + txt(px + 1.2 * k, g + 16, '2.4 m', 'm')
    s += txt(450, 60, 'parallel sun rays → same angle', 'm', 'start') + txt(450, 80, 'h / 16 = 1.8 / 2.4 = 0.75', 't', 'start')
    return s


F['d1-5'] = [raw(_d15_par(), 640, 240, 'Why the angles of a triangle add to 180°: draw the line through A parallel to BC. The alternate angles beside A equal the angles at B and C, and the three together lie along a straight line.'),
             raw(_d15_pyth(), 640, 280, 'Pythagoras by area (drawn with a = 3, b = 4, c = 5): four copies of the triangle in a square of side a + b leave a tilted square of area c² in the middle.'),
             raw(_d15_circ(), 640, 262, 'Left: the angle AOB at the centre is twice the angle APB at the circumference standing on the same arc. Right: when AB is a diameter the centre angle is 180°, so the angle at P is 90°.'),
             raw(_d15_shadow(), 640, 232, 'The shadow trick, drawn to scale: the person and the tree make similar right triangles with the parallel sun rays, so the tree’s height is 16 × 0.75 = 12 m.')]

# ---- d1-6
def _d16_sim():
    g = 250; x0 = 40; t = math.tan(math.radians(38)); s = ''
    big = 300; small = 30
    s += poly([(x0, g), (x0 + big, g), (x0 + big, g - big * t)], 'ar') + poly([(x0, g), (x0 + big, g), (x0 + big, g - big * t)], 'frame')
    s += poly([(x0, g), (x0 + small, g), (x0 + small, g - small * t)], 'b')
    s += ln(x0 + small, g, x0 + small, g - small * t, 'w') + ln(x0 + big, g, x0 + big, g - big * t, 'al')
    s += arc(x0, g, 48, 0, 38, 'ln') + txt(x0 + 56, g - 12, '38°', 'm', 'start')
    s += txt(x0 + small / 2, g + 16, 'base 5', 'm', 'start') + txt(x0 + small + 2, g - small * t - 8, '3.9', 'lbl lw', 'start')
    s += txt(x0 + big / 2, g + 16, 'base 50', 'm') + txt(x0 + big + 6, g - big * t / 2 + 4, '39', 'lbl la', 'start')
    s += txt(500, 60, 'same angle, any size:', 'm', 'start') + txt(500, 82, '3.9 / 5 = 39 / 50', 't', 'start') + txt(500, 104, '= tan 38° ≈ 0.78', 't h', 'start')
    return s


def _d16_special():
    s = ''; k = 120
    A = (50, 220); s += poly([A, (A[0] + k, A[1]), (A[0] + k, A[1] - k)], 'a')
    s += rect(A[0] + k - 10, A[1] - 10, 10, 10, 'frame')
    s += txt(A[0] + k / 2, A[1] + 16, '1', 't h') + txt(A[0] + k + 8, A[1] - k / 2, '1', 't h', 'start') + txt(A[0] + k / 2 - 12, A[1] - k / 2 - 6, '√2', 't h', 'end')
    s += arc(*A, 30, 0, 45) + txt(A[0] + 36, A[1] - 8, '45°', 'm', 'start') + txt(A[0] + k / 2 + 10, 262, 'half a square', 'm')
    # 30-60-90: equilateral side 2 cut in half, unit 90 px
    u = 90; B = (300, 220); top = (B[0] + u, B[1] - u * math.sqrt(3))
    s += poly([B, (B[0] + 2 * u, B[1]), top], 'b') + poly([B, (B[0] + u, B[1]), top], 'a')
    s += ln(B[0] + u, B[1], top[0], top[1], 'al') + rect(B[0] + u - 10, B[1] - 10, 10, 10, 'frame')
    s += txt(B[0] + u / 2, B[1] + 16, '1', 't h') + txt(B[0] + u - 6, B[1] - u * 0.85, '√3', 't h', 'end') + txt(B[0] + u / 2 - 14, B[1] - u * 0.9, '2', 't h', 'end')
    s += arc(*B, 28, 0, 60) + txt(B[0] + 30, B[1] - 8, '60°', 'm', 'start') + arc(*top, 30, 240, 270) + txt(top[0] - 6, top[1] + 44, '30°', 'm', 'end')
    s += txt(B[0] + 1.5 * u + 10, B[1] - 60, 'side 2', 'm', 'start') + txt(B[0] + u, 262, 'half an equilateral triangle', 'm')
    s += txt(500, 120, 'sin 30° = 1/2', 't', 'start') + txt(500, 142, 'cos 30° = √3/2', 't', 'start') + txt(500, 172, 'sin 45° = 1/√2', 't', 'start')
    return s


def _d16_chord():
    sx, sy = eqmap(170, 140, 110); a, b = math.radians(110), math.radians(30); s = ''
    s += f'<circle cx="170" cy="140" r="110" class="ln"/>' + ln(40, 140, 300, 140, 'gr') + ln(170, 20, 170, 260, 'gr')
    P = (sx(math.cos(a)), sy(math.sin(a))); Q = (sx(math.cos(b)), sy(math.sin(b)))
    s += ln(170, 140, *P, 'al') + ln(170, 140, *Q, 'al') + ln(*P, *Q, 'w')
    s += arc(170, 140, 30, 30, 110, 'al') + txt(186, 112, 'a − b', 'lbl la', 'start')
    s += arc(170, 140, 60, 0, 30, 'ln') + txt(236, 128, 'b', 'm', 'start')
    s += dot(*P) + dot(*Q) + txt(P[0] - 8, P[1] - 6, 'P = (cos a, sin a)', 't', 'end') + txt(Q[0] + 8, Q[1] - 4, 'Q = (cos b, sin b)', 't', 'start')
    s += txt((P[0] + Q[0]) / 2 + 6, (P[1] + Q[1]) / 2 - 8, 'PQ', 'lbl lw', 'start')
    x = 360
    s += txt(x, 190, 'PQ² by coordinates:', 'm', 'start') + txt(x, 208, '2 − 2(cos a cos b + sin a sin b)', 't', 'start')
    s += txt(x, 234, 'PQ² by the law of cosines:', 'm', 'start') + txt(x, 252, '2 − 2 cos(a − b)', 't', 'start')
    return s


def _d16_tower():
    k = 3.6; g = 230; x0 = 40; h = 20 * (math.sqrt(3) + 1); s = ''
    base = x0 + (h + 40) * k; top = (base, g - h * k)
    s += ln(20, g, 620, g, 'ln') + ln(base, g, *top, 'al') + rect(base - 8, g - 8, 8, 8, 'frame')
    s += ln(x0, g, *top, 'dash') + ln(x0 + 40 * k, g, *top, 'dash')
    s += arc(x0, g, 50, 0, 30) + txt(x0 + 56, g - 8, '30°', 'm', 'start') + arc(x0 + 40 * k, g, 40, 0, 45) + txt(x0 + 40 * k + 44, g - 10, '45°', 'm', 'start')
    s += dot(x0, g, 'mf') + dot(x0 + 40 * k, g, 'mf')
    s += txt(x0 + 20 * k, g + 16, '40 m', 'm') + txt(x0 + 40 * k + h * k / 2, g + 16, 'd = h (because tan 45° = 1)', 'm')
    s += txt(base + 8, g - h * k / 2, 'h ≈ 54.6 m', 'lbl la', 'start')
    s += txt(40, 40, 'tan 30° = h / (h + 40)', 't', 'start') + txt(40, 60, '⇒ h = 40 / (√3 − 1) ≈ 54.6 m', 't', 'start')
    return s


F['d1-6'] = [raw(_d16_sim(), 640, 268, 'Two right triangles with the same 38° angle. The big one is the small one scaled by 10, so height ÷ base is the same, 0.78, for both. That ratio belongs to the angle: it is tan 38°.'),
             raw(_d16_special(), 640, 270, 'The two triangles behind the exact values. Half a square gives the 45° ratios; half of an equilateral triangle of side 2 gives the 30° and 60° ratios.'),
             raw(_d16_chord(), 640, 262, 'Deriving cos(a − b): compute the chord PQ between two points on the unit circle by the distance formula and by the law of cosines, then set the two equal.'),
             raw(_d16_tower(), 640, 250, 'Worked example 1, to scale: two angle measurements 40 m apart pin down the height without reaching the base.')]

# ---- d1-7
F['d1-7'] = [plot([(lambda x: 100 + 10 * x, 'linear: +10 per step', 'm', 22), (lambda x: 100 * 1.1 ** x, 'exponential: ×1.1 per step', 'a', 21)],
                  'Start at 100 and add 10 per step, or multiply by 1.1 per step. They agree at first, but the exponential adds 10% of an ever-larger amount and soon leaves the straight line far behind.',
                  (0, 30), (0, 1800), 'step x', 'quantity', pts=[(10, 200, 'm'), (10, 259.4, 'a'), (25, 1083.5, 'a'), (25, 350, 'm')], yticks=[0, 500, 1000, 1500], notes=[(10.5, 420, '259 vs 200 after 10 steps', 'end'), (24.5, 1200, '1083 vs 350 after 25', 'end')]),
             plot([(lambda x: (1 + 10 ** -x) ** (10 ** x), '', 'a')],
                  'Compounding 100% interest n times a year gives (1 + 1/n)ⁿ. More payments help less and less, and the value creeps up to the limit e ≈ 2.71828.',
                  (0, 6), (1.9, 2.8), 'payments per year n (log scale)', '(1 + 1/n)ⁿ', hlines=[(math.e, 'e ≈ 2.71828')],
                  xticks=[(0, '1'), (1, '10'), (2, '100'), (3, '1000'), (4, '10⁴'), (5, '10⁵'), (6, '10⁶')],
                  pts=[(0, 2, 'a', 'yearly: 2'), (math.log10(12), 2.613, 'a', 'monthly: 2.613'), (math.log10(365), 2.7146, 'a')], notes=[(2.6, 2.58, 'daily: 2.7146', 'start')]),
             plot([(lambda t: 100 * math.exp(-math.log(2) / 5730 * t), '', 'a')],
                  'Carbon-14 decay: half remains after 5730 years and a quarter after 11 460. A bone with 30% left sits just before the second half-life, at about 9950 years.',
                  (0, 25000), (0, 105), 'age (years)', 'C-14 remaining (%)', pts=[(5730, 50, 'm', '50% at 5730 y'), (11460, 25, 'm', '25% at 11 460 y'), (9950, 30, 'w')],
                  notes=[(10300, 40, '30% at ≈ 9950 y', 'start')], vlines=[9950], xticks=[(0, '0'), (5000, '5000'), (10000, '10 000'), (15000, '15 000'), (20000, '20 000'), (25000, '25 000')]),
             plot([(lambda t: 0.125 * math.exp(math.log(2) * t), '', 'a')],
                  'The culture from worked example 2 on a semi-log plot (log scale on the vertical axis). Exponential growth becomes a straight line: every hour climbs the same distance, a factor of 2.',
                  (0, 8), (0.1, 40), 'time t (h)', 'cells, thousands (log scale)', logy=True, pts=[(2, 0.5, 'w'), (5, 4, 'w')], notes=[(2.15, 0.33, '500 at t = 2 h'), (5.15, 2.7, '4000 at t = 5 h'), (6.3, 25, 'N(t) = 125 · 2ᵗ', 'end')],
                  yticks=[0.1, 1, 10])]
F['d1-7'] = [F['d1-7'][i] for i in (0, 1, 3, 2)]

# ---- d1-8
def _cplane(ox, oy, s, ext, lab=True):
    sx, sy = eqmap(ox, oy, s); b = ''
    for k in range(-ext, ext + 1):
        b += ln(sx(k), sy(-ext), sx(k), sy(ext), 'gr') + ln(sx(-ext), sy(k), sx(ext), sy(k), 'gr')
    b += ln(sx(-ext), sy(0), sx(ext), sy(0), 'ln') + ln(sx(0), sy(-ext), sx(0), sy(ext), 'ln')
    if lab: b += txt(sx(ext) - 2, sy(0) + 14, 'Re', 'm', 'end') + txt(sx(0) + 6, sy(ext) + 12, 'Im', 'm', 'start')
    return sx, sy, b


def _d18_add():
    sx, sy, s = _cplane(200, 145, 26, 5)
    s += ln(sx(0), sy(0), sx(2), sy(3), 'al', 'AARROW') + ln(sx(0), sy(0), sx(1), sy(-4), 'w', 'AARROW')
    s += ln(sx(2), sy(3), sx(3), sy(-1), 'dash') + ln(sx(1), sy(-4), sx(3), sy(-1), 'dash')
    s += ln(sx(0), sy(0), sx(3), sy(-1), 'id', 'ARROW')
    s += txt(sx(2) + 6, sy(3) - 4, '2 + 3i', 'lbl la', 'start') + txt(sx(1) + 6, sy(-4) + 4, '1 − 4i', 'lbl lw', 'start') + txt(sx(3) + 8, sy(-1) + 4, 'sum 3 − i', 't h', 'start')
    s += txt(380, 70, 'Plot a + bi at the point (a, b).', 't', 'start') + txt(380, 92, 'Adding complex numbers adds', 'm', 'start') + txt(380, 108, 'the arrows head to tail,', 'm', 'start') + txt(380, 124, 'like vectors.', 'm', 'start')
    s += txt(380, 160, 'Modulus |z| = arrow length', 'm', 'start') + txt(380, 176, 'Argument = angle from the', 'm', 'start') + txt(380, 192, 'positive real axis', 'm', 'start')
    return s


def _d18_rot():
    sx, sy, s = _cplane(200, 145, 26, 5)
    P = [(3, 2), (-2, 3), (-3, -2), (2, -3)]; L = ['z = 3 + 2i', 'iz = −2 + 3i', 'i²z = −3 − 2i', 'i³z = 2 − 3i']
    for k, (x, y) in enumerate(P):
        s += ln(sx(0), sy(0), sx(x), sy(y), 'al' if k == 0 else 'ln', 'AARROW' if k == 0 else 'ARROW')
        an = 'start' if x > 0 else 'end'
        s += txt(sx(x) + (8 if x > 0 else -8), sy(y) + (-6 if y > 0 else 14), L[k], 't' if k else 't h', an)
    for k in range(3):
        a0 = math.degrees(math.atan2(P[k][1], P[k][0])); s += arc(sx(0), sy(0), 50 + 0 * k, a0 + 6, a0 + 84, 'w')
    s += txt(400, 70, 'Multiplying by i turns every', 't', 'start') + txt(400, 90, 'arrow a quarter turn (90°)', 't', 'start') + txt(400, 110, 'anticlockwise, same length.', 't', 'start')
    s += txt(400, 146, 'Two quarter turns = half turn', 'm', 'start') + txt(400, 162, '= multiplying by −1, so i² = −1.', 'm', 'start')
    return s


def _d18_roots():
    sx, sy, s = _cplane(200, 135, 40, 3)
    s += f'<circle cx="{sx(0)}" cy="{sy(0)}" r="{2 * 40}" class="dash" style="fill:none"/>'
    s += ln(sx(0), sy(0), sx(0), sy(2.95), 'id', 'ARROW') + txt(sx(0) + 10, sy(2.35), '8i is this way (90°)', 'm', 'start')
    R = [(math.sqrt(3), 1, '√3 + i  (30°)'), (-math.sqrt(3), 1, '−√3 + i  (150°)'), (0, -2, '−2i  (270°)')]
    for x, y, l in R:
        s += ln(sx(0), sy(0), sx(x), sy(y), 'al', 'AARROW') + dot(sx(x), sy(y))
        s += txt(sx(x) + (8 if x >= 0 else -8), sy(y) + (-6 if y > 0 else 16), l, 't', 'start' if x >= 0 else 'end')
    s += txt(400, 190, 'radius ∛8 = 2, angles 120° apart', 'm', 'start') + txt(400, 206, '(90° + 360°k) / 3 for k = 0, 1, 2', 'm', 'start')
    return s


F['d1-8'] = [raw(_d18_add(), 640, 290, 'The complex plane: 2 + 3i and 1 − 4i as arrows. Their sum 3 − i is the diagonal of the parallelogram they span.'),
             raw(_d18_rot(), 640, 290, 'Multiplying 3 + 2i by i again and again: each step rotates the arrow by 90° and keeps its length. Four quarter turns bring it home, since i⁴ = 1.'),
             raw(_d18_roots(), 640, 270, 'The three cube roots of 8i (worked example 3) sit on the circle of radius 2, equally spaced 120° apart. Cubing each one triples its angle to land on 90°, pointing at 8i.')]

# ---- d1-9
def _d19_gauss():
    n = 6; k = 26; x0, y0 = 100, 30; s = ''
    for i in range(1, n + 1):
        for j in range(n + 1):
            cls = 'a' if j < i else 'b'
            s += rect(x0 + j * k, y0 + (i - 1) * k, k, k, cls)
    s += txt(x0 - 8, y0 + 3.5 * k, 'n = 6 rows', 'm', 'end')
    s += txt(x0 + 3.5 * k, y0 + n * k + 18, 'n + 1 = 7 columns', 'm')
    s += txt(x0 + 1.6 * k, y0 + 5.6 * k, '1+2+…+6', 'lbl la') + txt(x0 + 5.4 * k, y0 + 0.65 * k, '6+5+…+1', 'm')
    x = 330
    s += txt(x, 60, 'Two copies of the staircase', 't', 'start') + txt(x, 80, '1 + 2 + … + 6 fill a 6 × 7 rectangle:', 't', 'start')
    s += txt(x, 112, '2S = 6 × 7 = 42, so S = 21', 't h', 'start')
    s += txt(x, 146, 'In general 2S = n(a₁ + aₙ):', 'm', 'start') + txt(x, 164, 'n terms times the first plus the last.', 'm', 'start')
    s += txt(x, 188, 'Gauss: 1 + … + 100 = 50 × 101 = 5050', 'm', 'start')
    return s


def _d19_pizza():
    x0, y0, W, H = 40, 14, 300, 220; s = ''; x, y, w, h = x0, y0, W, H; v = 0.5
    for k in range(8):
        if k % 2 == 0:
            s += rect(x, y, w / 2, h, 'a' if k % 4 == 0 else 'ar'); lab = (x + w / 4, y + h / 2); w /= 2; x += w
        else:
            s += rect(x, y, w, h / 2, 'a' if k % 4 == 1 else 'ar') if False else rect(x, y, w, h / 2, 'ar' if k % 4 == 1 else 'a'); lab = (x + w / 2, y + h / 4); h /= 2; y += h
        if k < 5: s += txt(lab[0], lab[1] + 5, f'1/{2 ** (k + 1)}', 't h' if k < 3 else 'm')
    s += rect(x0, y0, W, H, 'frame')
    s += txt(380, 50, 'Each piece is half of what is left.', 't', 'start')
    s += txt(380, 80, 'partial sums:', 'm', 'start')
    for i, (N, S) in enumerate([(1, '0.5'), (2, '0.75'), (3, '0.875'), (4, '0.9375'), (10, '0.99902')]):
        s += txt(380, 100 + 18 * i, f'S{"₁₂₃₄"[i] if i < 4 else "₁₀"} = {S}', 't', 'start')
    s += txt(380, 206, 'The pieces never overflow the', 'm', 'start') + txt(380, 222, 'square: the sum converges to 1.', 'm', 'start')
    return s


def _hs(N, p):
    return sum(1 / k ** p for k in range(1, int(N) + 1))


F['d1-9'] = [raw(_d19_gauss(), 640, 220, 'Gauss’s trick as a picture: the staircase 1 + 2 + … + 6 and a copy turned upside down fit together into a 6 × 7 rectangle, so the sum is half of 42.'),
             raw(_d19_pizza(), 640, 245, 'The pizza series ½ + ¼ + ⅛ + … drawn as pieces of a unit square. However many pieces you add, they stay inside the square, and the gap left over halves at every step.'),
             plot([(lambda N: _hs(N, 1), 'harmonic: 1 + ½ + ⅓ + …', 'w', 24), (lambda N: _hs(N, 2), '1 + ¼ + ⅑ + …', 'a', 12)],
                  'Partial sums of two series whose terms both shrink to zero. The harmonic sum keeps creeping upward without limit (about ln N); the sum of 1/n² levels off at π²/6 ≈ 1.645.',
                  (1, 40), (0, 4.6), 'number of terms N', 'partial sum', hlines=[(math.pi ** 2 / 6, 'π²/6 ≈ 1.645')], pts=[(40, _hs(40, 1), 'w')], notes=[(39.5, 3.75, 'still growing', 'end')]),
             plot([(math.sin, 'sin x', 'i', -3.9), (lambda x: x, 'x', 'm', 1.6), (lambda x: x - x ** 3 / 6, 'x − x³/6', 'w', 2.9), (lambda x: x - x ** 3 / 6 + x ** 5 / 120, '+ x⁵/120', 'a', 3.95)],
                  'Taylor polynomials of sin x. Each extra term hugs the curve over a wider range; near 0 even the first term, sin x ≈ x, is excellent. At x = 0.5 three terms give 0.479427 against the true 0.4794255.',
                  (-4.5, 4.5), (-2, 2), 'x', 'y', pts=[(0.5, math.sin(0.5), 'a')], vlines=[math.pi, -math.pi])]

# ---- d1-10
def _d110_squeeze():
    sx, sy = eqmap(60, 250, 220); x = 0.75; s = ''
    s += arc(60, 250, 220, 0, 90, 'ln') + ln(40, 250, 300, 250, 'ln') + ln(60, 270, 60, 20, 'ln')
    C, S, T = (sx(math.cos(x)), sy(math.sin(x))), (sx(1), sy(0)), (sx(1), sy(math.tan(x)))
    s += poly([(60, 250), S, T], 'ar') + poly([(60, 250), S, T], 'frame')
    s += '<path d="M60,250 L' + f'{S[0]:.1f},{S[1]:.1f} ' + ' '.join(f'L{sx(math.cos(t * x / 30)):.1f},{sy(math.sin(t * x / 30)):.1f}' for t in range(31)) + ' Z" class="a"/>'
    s += poly([(60, 250), S, C], 'b')
    s += ln(60, 250, *T, 'ln') + ln(*S, *T, 'al') + ln(C[0], C[1], C[0], 250, 'dash')
    s += arc(60, 250, 40, 0, math.degrees(x), 'ln') + txt(106, 238, 'x', 'm', 'start')
    s += txt(S[0] + 8, (S[1] + T[1]) / 2, 'tan x', 'lbl la', 'start') + txt(C[0] - 6, 200, 'sin x', 'm', 'end')
    s += txt(S[0], 266, '1', 'm')
    xx = 360
    s += rect(xx, 50, 14, 14, 'b') + txt(xx + 22, 62, 'small triangle: ½ sin x', 't', 'start')
    s += rect(xx, 80, 14, 14, 'a') + txt(xx + 22, 92, 'sector: ½ x', 't', 'start')
    s += rect(xx, 110, 14, 14, 'ar') + txt(xx + 22, 122, 'big triangle: ½ tan x', 't', 'start')
    s += txt(xx, 160, 'nested, so sin x ≤ x ≤ tan x', 't h', 'start') + txt(xx, 184, 'and cos x ≤ (sin x)/x ≤ 1', 't', 'start')
    return s


def _d110_breaks():
    s = ''
    for i, (title, sub) in enumerate([('hole', '(x² − 4)/(x − 2) at x = 2'), ('jump', '|x|/x at x = 0'), ('blow-up', '1/x at x = 0')]):
        cx = 110 + i * 210; sx, sy = eqmap(cx, 110, 30)
        s += ln(sx(-3), sy(0), sx(3), sy(0), 'gr') + ln(sx(0), sy(-3), sx(0), sy(3), 'gr')
        if i == 0:
            sx, sy = eqmap(cx - 60, 170, 30)
            s += ln(sx(-1), sy(1), sx(3.6), sy(5.6), 'al') + hole(sx(2), sy(4))
            s += txt(sx(2) + 8, sy(4) + 14, '(2, 4) missing', 'm', 'start')
        elif i == 1:
            s += ln(sx(-3), sy(-1), sx(0), sy(-1), 'al') + ln(sx(0), sy(1), sx(3), sy(1), 'al')
            s += hole(sx(0), sy(-1)) + hole(sx(0), sy(1))
            s += txt(sx(1.5), sy(1) - 8, '+1', 'm') + txt(sx(-1.5), sy(-1) + 16, '−1', 'm')
        else:
            s += pl([(sx(t), sy(1 / t)) for t in [0.34 + k * 0.03 for k in range(90)]]) + pl([(sx(-t), sy(-1 / t)) for t in [0.34 + k * 0.03 for k in range(90)]])
        s += txt(cx, 225, title, 't h') + txt(cx, 242, sub, 'm')
    return s


def hole(x, y, r=4.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="b"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" class="al"/>'


_m = _map((-10, 10), (-0.4, 1.2))
F['d1-10'] = [over(plot([(lambda x: math.sin(x) / x if x != 0 else None, '', 'a')],
                        'y = (sin x)/x is undefined at x = 0 (it is 0/0), yet the curve on both sides heads straight for 1. That target value is the limit: lim (sin x)/x = 1 as x → 0.',
                        (-10, 10), (-0.4, 1.2), 'x (radians)', '(sin x)/x', hlines=[(1, 'limit 1')], notes=[(0.5, 1.07, 'hole at x = 0', 'start')]),
                   hole(_m[0](0), _m[1](1))),
              raw(_d110_squeeze(), 640, 275, 'The squeeze: for a small angle x the small triangle, the sector and the big triangle are nested, so their areas give sin x ≤ x ≤ tan x. Dividing traps (sin x)/x between cos x and 1.'),
              raw(_d110_breaks(), 640, 250, 'The three ways continuity can fail: a hole (the limit exists but the point is missing), a jump (the one-sided limits disagree) and a blow-up (the function runs off to infinity).'),
              plot([(lambda x: x ** 3 + x - 1, 'f(x) = x³ + x − 1', 'a', 0.25)],
                   'Bisection on x³ + x − 1 (worked example 3). f(0) < 0 < f(1), so a root lies between. Each midpoint test keeps the half where the sign changes: [0.5, 1], then [0.5, 0.75], then [0.625, 0.75], closing in on 0.6823.',
                   (0, 1), (-1.1, 1.1), 'x', 'f(x)', pts=[(0, -1, 'w'), (1, 1, 'a'), (0.5, -0.375, 'w'), (0.75, 0.172, 'a'), (0.625, -0.131, 'w'), (0.6823, 0, 'a')],
                   notes=[(0.52, -0.52, 'f(0.5) = −0.375', 'start'), (0.65, -0.25, 'f(0.625) = −0.131', 'start'), (0.73, 0.32, 'f(0.75) = +0.172', 'end'), (0.69, 0.08, 'root ≈ 0.6823', 'end')])]

# ---- d1-11
F['d1-11'] = [over(plot([(lambda t: 5 * t * t, '', 'a'), (lambda t: 20 + 25 * (t - 2), '', 'w'), (lambda t: 20 + 22.5 * (t - 2), '', 'm'), (lambda t: 20 + 20 * (t - 2), '', 'i')],
                        'The stone’s fall s = 5t². Secant lines from t = 2 to t = 2 + h have slopes 25 (h = 1) and 22.5 (h = 0.5); as h shrinks they swing toward the tangent, whose slope 20 m/s is the speed at t = 2.',
                        (0, 3.3), (0, 55), 'time t (s)', 'distance fallen s (m)', pts=[(2, 20, 'a'), (3, 45, 'w'), (2.5, 31.25, 'm')],
                        notes=[(1.95, 24, '(2, 20)', 'end')]),
                   txt(70, 36, 's = 5t²', 'lbl la', 'start') + txt(70, 54, 'secant h = 1: slope 25', 'lbl lw', 'start') + txt(70, 72, 'secant h = 0.5: slope 22.5', 'lbl lm', 'start') + txt(70, 90, 'dashed tangent: slope 20', 'lbl li', 'start')),
              raw(rect(60, 40, 260, 160, 'b') + rect(320, 40, 40, 160, 'a') + rect(60, 200, 260, 30, 'a') + rect(320, 200, 40, 30, 'ar') +
                  txt(190, 125, 'f · g', 't h') + txt(340, 125, 'g·Δf', 'm') + txt(190, 220, 'f·Δg', 'm') + txt(340, 220, 'tiny', 'm') +
                  txt(190, 30, 'f', 't h') + txt(340, 30, 'Δf', 'm') + txt(50, 125, 'g', 't h', 'end') + txt(50, 220, 'Δg', 'm', 'end') +
                  txt(390, 90, 'growth in area =', 't', 'start') + txt(390, 112, 'g·Δf + f·Δg + Δf·Δg', 't h', 'start') +
                  txt(390, 146, 'divide by Δx and shrink:', 'm', 'start') + txt(390, 166, 'the corner (small × small) vanishes,', 'm', 'start') + txt(390, 190, '(fg)′ = f′g + fg′', 't h', 'start'),
                  640, 245, 'The product rule as a growing rectangle with sides f and g. Its area grows by two strips, g·Δf and f·Δg, plus a corner Δf·Δg so small it drops out in the limit.'),
              over(plot([(lambda x: x * x - 2, 'y = x² − 2', 'a', 1.75)],
                        'Newton’s method for √2: from x₀ = 1 follow the tangent down to the axis to get x₁ = 1.5, then x₂ ≈ 1.41667, already close to √2 = 1.41421.',
                        (0.8, 2.1), (-1.3, 2.5), 'x', 'f(x) = x² − 2', pts=[(1, -1, 'w'), (1.5, 0.25, 'w'), (1.5, 0, 'm'), (1.41667, 0, 'm')],
                        notes=[(1.0, -1.18, 'x₀ = 1', 'middle'), (1.52, -0.18, 'x₁ = 1.5', 'start'), (1.40, 0.12, 'x₂', 'end')]),
                   (lambda sx, sy: ln(sx(0.8), sy(-1 + 2 * (0.8 - 1)), sx(1.6), sy(-1 + 2 * 0.6), 'w') + ln(sx(1.5), sy(0), sx(1.5), sy(0.25), 'dash') +
                    ln(sx(1.3), sy(0.25 + 3 * (1.3 - 1.5)), sx(1.7), sy(0.25 + 3 * 0.2), 'w'))(*_map((0.8, 2.1), (-1.3, 2.5)))),
              plot([(lambda x: x * (30 - 2 * x) ** 2, 'V(x) = x(30 − 2x)²', 'a', 9.5)],
                   'The open box (worked example 2). Volume is zero at both ends, x = 0 and x = 15, and peaks where V′ = 0: x = 5 cm gives 2000 cm³.',
                   (0, 15), (0, 2300), 'corner cut x (cm)', 'volume V (cm³)', pts=[(5, 2000, 'a', 'max: x = 5, V = 2000'), (4, 1936, 'm'), (6, 1944, 'm')], vlines=[5],
                   yticks=[0, 500, 1000, 1500, 2000])]

# ---- d1-12
def _stairs(sx, sy, f, a, b, n, right, cls, extra=''):
    w = (b - a) / n; s = ''
    for i in range(n):
        x0 = a + i * w; h = f(x0 + w if right else x0)
        s += f'<rect x="{sx(x0):.1f}" y="{sy(h):.1f}" width="{sx(x0 + w) - sx(x0):.1f}" height="{sy(0) - sy(h):.1f}" class="{cls}" {extra}/>'
    return s


_m = _map((0, 3.2), (0, 10.5))
F['d1-12'] = [over(plot([(lambda t: t * t, 'v = t²', 'a', 2.75)],
                        'Speed v = t² over 3 seconds, cut into 1-second pieces. Using each piece’s end speed (outlined) overestimates the distance at 14 m; using its start speed (shaded) underestimates it at 5 m. The true area, 9 m, lies between.',
                        (0, 3.2), (0, 10.5), 'time t (s)', 'speed v (m/s)', notes=[(2.5, 7.2, '9 m', 'middle'), (0.35, 9.4, 'end speeds: 1 + 4 + 9 = 14', 'start'), (0.35, 8.4, 'start speeds: 0 + 1 + 4 = 5', 'start')]).replace('<polyline', _stairs(*_m, lambda t: t * t, 0, 3, 3, False, 'ar') + '<polyline', 1),
                   _stairs(*_m, lambda t: t * t, 0, 3, 3, True, 'w')),
              plot([(lambda t: 3 * t * t - 12 * t + 9, 'v(t) = 3t² − 12t + 9', 'a', 3.3)],
                   'Worked example 1: the velocity is positive until t = 1 and negative from 1 to 3. The two shaded areas are 4 m forward and 4 m back, so the displacement is 0 but the distance travelled is 8 m.',
                   (0, 3.5), (-4, 10), 'time t (s)', 'velocity v (m/s)', area=(lambda t: 3 * t * t - 12 * t + 9, 0, 3),
                   notes=[(0.35, 1.3, '+4 m', 'middle'), (2, -1.6, '−4 m', 'middle')], pts=[(1, 0, 'm'), (3, 0, 'm')]),
              ]


def _d112_sphere():
    sx, sy = eqmap(200, 140, 100); s = ''
    s += ln(60, 140, 340, 140, 'ln', 'ARROW') + txt(342, 156, 'x', 'm', 'end')
    s += curve(sx, sy, lambda t: (math.cos(t), math.sin(t)), 0, math.pi, 'al') + curve(sx, sy, lambda t: (math.cos(t), -math.sin(t)), 0, math.pi, 'ln', extra='style="stroke-dasharray:4 4"')
    x0 = 0.45; y0 = math.sqrt(1 - x0 * x0); dx = 0.08
    for xx in (x0, x0 + dx):
        s += f'<ellipse cx="{sx(xx):.1f}" cy="140" rx="{0.28 * y0 * 100:.1f}" ry="{y0 * 100:.1f}" class="ar"/>'
    s += f'<ellipse cx="{sx(x0 + dx):.1f}" cy="140" rx="{0.28 * y0 * 100:.1f}" ry="{y0 * 100:.1f}" class="al" style="fill:none"/>'
    s += ln(sx(x0 + dx), 140, sx(x0 + dx), sy(y0), 'w') + txt(sx(x0 + dx) + 6, 100, 'radius √(r² − x²)', 'lbl lw', 'start')
    s += txt(sx(-1), 158, '−r', 'm') + txt(sx(1), 158, 'r', 'm') + txt(sx(-0.5), sy(0.95), 'y = √(r² − x²)', 'lbl la', 'end')
    s += txt(400, 70, 'each slice is a disc:', 'm', 'start') + txt(400, 92, 'volume ≈ π(r² − x²) dx', 't', 'start')
    s += txt(400, 130, 'add the discs from −r to r:', 'm', 'start') + txt(400, 152, 'V = ∫ π(r² − x²) dx = (4/3)πr³', 't h', 'start')
    return s


F['d1-12'].append(raw(_d112_sphere(), 640, 270, 'Worked example 3: spin the semicircle about the x-axis and slice the sphere into thin discs. Adding up their volumes is the integral that gives (4/3)πr³.'))

# ---- d1-13
_f13 = lambda x: 1 + 0.6 * math.sin(x) + 0.1 * x
_m = _map((0, 8), (0, 2.4))
F['d1-13'] = [over(plot([(_f13, 'f(t)', 'a')], 'The accumulated area A(x) from a to x. Push x a tiny bit to the right, by h, and the area grows by a thin strip (red) of height about f(x), so A′(x) = f(x): differentiation undoes integration.',
                        (0, 8), (0, 2.4), 't', 'f(t)', area=(_f13, 1, 5.5), vlines=[(1, 'a'), (5.5, 'x')], notes=[(3.2, 0.5, 'A(x) = ∫ₐˣ f(t) dt', 'middle')]),
                   poly([(_m[0](5.5), _m[1](0))] + [(_m[0](5.5 + 0.4 * k / 10), _m[1](_f13(5.5 + 0.4 * k / 10))) for k in range(11)] + [(_m[0](5.9), _m[1](0))], 'wf', 'style="opacity:.55"') +
                   txt(_m[0](5.7), _m[1](0) - 6, 'h', 'm')),
              plot([(lambda t: 1 / t, 'y = 1/t', 'a', 7.2)],
                   'The logarithm as an area: the area under 1/t from 1 to 2 is ln 2 ≈ 0.693, and from 2 to 6 it is ln 3 ≈ 1.099, the same as from 1 to 3. Together they make the area from 1 to 6, so ln 6 = ln 2 + ln 3.',
                   (0, 7.5), (0, 1.6), 't', '1/t', area=(lambda t: 1 / t, 1, 6), vlines=[1, 2, 6],
                   notes=[(1.5, 0.25, 'ln 2', 'middle'), (3.9, 0.08, 'ln 3 (area from 2 to 6)', 'middle'), (1.05, 1.45, '1', 'start'), (2.05, 1.45, 'a = 2', 'start'), (6.05, 1.45, 'ab = 6', 'start')]),
              plot([(lambda t: 20 * math.exp(-0.1 * t), 'r(t) = 20e^(−0.1t)', 'a', 22)],
                   'Worked example 2: water flowing in at a falling rate. The shaded area over the first 10 minutes is 200(1 − e⁻¹) ≈ 126.4 L; the whole area out to infinity is finite, 200 L.',
                   (0, 40), (0, 22), 'time t (min)', 'flow rate (L/min)', area=(lambda t: 20 * math.exp(-0.1 * t), 0, 10), vlines=[(10, 't = 10')],
                   notes=[(5, 6, '≈ 126.4 L', 'middle'), (24, 5, 'the tail adds the other 73.6 L', 'middle')])]
# END
