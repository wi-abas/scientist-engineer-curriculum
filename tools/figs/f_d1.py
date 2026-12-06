import math, random
from dg import *

F = {}
F['d1-5'] = raw('''
<polygon points="120,250 520,250 120,40" class="b"/>
<rect x="120" y="234" width="16" height="16" class="frame"/>
<text x="320" y="272" class="t h" text-anchor="middle">a = 4</text>
<text x="104" y="150" class="t h" text-anchor="end">b = 3</text>
<text x="335" y="135" class="t h">c = 5 (hypotenuse)</text>
<path d="M 470 250 A 50 50 0 0 0 476 226" class="al"/><text x="455" y="242" class="m" text-anchor="end">α</text>
<path d="M 120 82 A 42 42 0 0 0 155 58" class="al"/><text x="132" y="96" class="m">β</text>
<text x="560" y="80" class="t" text-anchor="end">a² + b² = c²</text>
<text x="560" y="100" class="t" text-anchor="end">16 + 9 = 25</text>
<text x="560" y="128" class="m" text-anchor="end">α + β + 90° = 180°</text>
''', 640, 285, 'A 3-4-5 right triangle: the two legs squared add up to the hypotenuse squared, and the three angles of any triangle sum to 180°.')

F['d1-13'] = [plot([(lambda x: 1 + 0.6 * math.sin(x) + 0.1 * x, 'f(t)', 'a')], 'The accumulated area A(x) from a to x. Push x a tiny bit to the right and the area grows by a thin strip of height f(x), so A′(x) = f(x): differentiation undoes integration.',
                    (0, 8), (0, 2.4), 't', 'f(t)', area=(lambda x: 1 + 0.6 * math.sin(x) + 0.1 * x, 1, 5.5), vlines=[(1, 'a'), (5.5, 'x')], notes=[(3.2, 0.5, 'A(x) = ∫ₐˣ f(t) dt', 'middle')]),
               flow(['f(x)', ('∫ (integrate)', 'accumulate'), 'F(x)', ('d/dx (differentiate)', 'rate of change'), 'f(x)'], 'Integration and differentiation are inverse operations: go round the loop and you land where you started.', hl=(0, 4))]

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
