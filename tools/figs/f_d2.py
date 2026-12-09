import math
from dg import *

F = {}
F['d2-1'] = scale([(1e-15, 'proton', '10⁻¹⁵ m'), (1e-10, 'atom', '10⁻¹⁰ m'), (1e-5, 'cell', '10⁻⁵ m'), (1.7, 'person', '≈ 2 m'),
                   (1.3e7, 'Earth', '10⁷ m'), (1.5e11, 'Earth–Sun', '10¹¹ m'), (1e21, 'Milky Way', '10²¹ m')],
                  'Lengths in physics span 36 powers of ten, which is why scientific notation and units matter. Each step along this axis is a factor of 10.', log=True, left='small', right='large')

F['d2-3'] = compare([('First law', 'inertia', ['No net force → velocity stays constant', 'A puck slides until friction stops it']),
                     ('Second law', 'F = ma', ['Net force causes acceleration', 'Same push, twice the mass → half the acceleration']),
                     ('Third law', 'action–reaction', ['Forces come in equal, opposite pairs', 'Act on different bodies, so they never cancel'])],
                    "Newton's three laws in one picture.")

F['d2-4'] = plot([(lambda t: math.sin(t) ** 2, 'potential energy', 'w', 1.6), (lambda t: math.cos(t) ** 2, 'kinetic energy', 'a', 3.1), (lambda t: 1, 'total', 'i', 5.5)],
                 'A swinging pendulum trades kinetic and potential energy back and forth, but (without friction) the total never changes. That is conservation of energy.',
                 (0, 2 * math.pi), (0, 1.2), 'time', 'energy (fraction of total)')

F['d2-5'] = compare([('Elastic', ['Momentum conserved', 'Kinetic energy conserved', 'Bodies bounce apart', 'Billiard balls (nearly)']),
                     ('Inelastic', ['Momentum conserved', 'Some KE becomes heat, sound, deformation', 'Bodies separate', 'Car crash with rebound']),
                     ('Perfectly inelastic', ['Momentum conserved', 'Maximum KE lost', 'Bodies stick together', 'Train cars coupling'])],
                    'Momentum is conserved in every collision; kinetic energy only in elastic ones.')

F['d2-6'] = grid(['position', 'velocity', 'inertia', 'cause of motion', "Newton's 2nd law", 'momentum', 'kinetic energy'], ['Linear', 'Rotational'],
                 [['x (m)', 'θ (rad)'], ['v', 'ω'], ['mass m', 'moment of inertia I'], ['force F', 'torque τ = r × F'], ['F = ma', 'τ = Iα'], ['p = mv', 'L = Iω'], ['½mv²', '½Iω²']],
                 'Every linear-motion quantity has a rotational twin. Learn one column and you get the other almost for free.')

F['d2-10'] = scale([(1e-5, 'bacterium swimming', 'Re ≈ 10⁻⁵'), (1e-2, 'blood in capillary', '10⁻²'), (2300, 'pipe flow turns turbulent', '≈ 2300'), (1e6, 'person swimming', '10⁶'), (1e8, 'ship hull', '10⁸')],
                   'The Reynolds number Re = ρvL/μ compares inertia with viscosity. Below about 2300 pipe flow is smooth (laminar); far above it, turbulent.', log=True, left='viscosity wins', right='inertia wins')

F['d2-11'] = layers([('Zeroth law', 'If A and C are each in equilibrium with B, they are in equilibrium with each other: temperature is well defined.'),
                     ('First law', 'Energy is conserved: ΔU = Q − W. You cannot get work for nothing.'),
                     ('Second law', 'Entropy of an isolated system never decreases. Heat flows hot → cold; no engine is 100% efficient.'),
                     ('Third law', 'Entropy approaches a minimum as T → 0 K. Absolute zero cannot be reached in finitely many steps.')],
                    'The four laws of thermodynamics.')

F['d2-13'] = raw('''
<circle cx="200" cy="140" r="24" class="a"/><text x="200" y="146" class="t h" text-anchor="middle">+</text>
<circle cx="440" cy="140" r="24" class="b"/><text x="440" y="146" class="t h" text-anchor="middle">−</text>
<path d="M224,140 L416,140" class="al" marker-end="AARROW"/>
<path d="M220,126 Q320,60 420,126" class="al" marker-end="AARROW"/>
<path d="M220,154 Q320,220 420,154" class="al" marker-end="AARROW"/>
<path d="M212,118 Q320,-10 428,118" class="al" marker-end="AARROW"/>
<path d="M212,162 Q320,290 428,162" class="al" marker-end="AARROW"/>
<path d="M176,140 L80,140" class="al" marker-end="AARROW"/><path d="M464,140 L560,140" class="al" marker-start="AARROW"/>
<path d="M183,123 L110,70" class="al" marker-end="AARROW"/><path d="M183,157 L110,210" class="al" marker-end="AARROW"/>
<path d="M530,70 L457,123" class="al" marker-end="AARROW"/><path d="M530,210 L457,157" class="al" marker-end="AARROW"/>
<text x="320" y="270" class="m" text-anchor="middle">F = k q₁q₂ / r²</text>
''', 640, 280, 'Field lines of a positive and a negative charge. Lines leave + and end on −; a positive test charge would be pushed along them. Lines are densest, and the field strongest, near the charges.')

F['d2-15'] = flow([('Magnet moves', 'or current changes'), ('Magnetic flux changes', 'Φ = B·A'), ('EMF induced', 'ε = −dΦ/dt (Faraday)'), ('Current flows', 'opposing the change (Lenz)')],
                  'Electromagnetic induction: the chain behind every generator, transformer and induction hob.')

F['d2-16'] = grid(["Gauss's law", "Gauss's law for B", "Faraday's law", 'Ampère–Maxwell law'], ['Equation', 'In words'],
                  [['∇·E = ρ/ε₀', 'Charges are sources of electric field'], ['∇·B = 0', 'There are no magnetic monopoles'],
                   ['∇×E = −∂B/∂t', 'A changing magnetic field makes a swirling E field'], ['∇×B = μ₀J + μ₀ε₀ ∂E/∂t', 'Currents and changing E fields make swirling B fields']],
                  "Maxwell's four equations. The last two feed each other, so a disturbance can travel on its own as a light wave at c = 1/√(μ₀ε₀).")

F['d2-17'] = scale([(1, 'radio', '≈ 1 m'), (1e-2, 'microwave', '1 cm'), (1e-5, 'infrared', '10 µm'), (5e-7, 'visible', '400–700 nm'),
                    (1e-8, 'ultraviolet', '10 nm'), (1e-10, 'X-ray', '0.1 nm'), (1e-12, 'gamma', '1 pm')],
                   'The electromagnetic spectrum by wavelength. It is all the same wave; shorter wavelength means higher frequency and more energetic photons (E = hc/λ).', log=True, left='short λ, high energy', right='long λ')

F['d2-20'] = compare([('Newtonian gravity', ['Gravity is a force between masses', 'Space and time are fixed, absolute', 'Works for everyday speeds and weak fields']),
                      ('General relativity', ['Mass–energy curves spacetime', 'Objects follow the straightest paths (geodesics)', 'Predicts black holes, gravitational waves, GPS clock corrections'])],
                     '"Spacetime tells matter how to move; matter tells spacetime how to curve." GR reduces to Newton when gravity is weak and speeds are low.')

F['d2-22'] = plot([], 'Energy levels of hydrogen, Eₙ = −13.6 eV / n². An electron dropping from n = 3 to n = 2 releases 1.89 eV, a red photon at 656 nm. The levels crowd together toward 0 eV, where the electron escapes.',
                  (0, 10), (-14.5, 1), '', 'energy (eV)', hlines=[(-13.6, 'n = 1:  −13.60 eV'), (-3.4, 'n = 2:  −3.40 eV'), (-1.51, ''), (-0.85, ''), (0, '')], xticks=[],
                  notes=[(0.3, -2.4, 'n = 3 → 2 emits a red photon (656 nm)', 'start')])

def _ba(A):
    Z = A / (2 + 0.0153 * A ** (2 / 3))
    B = 15.8 * A - 18.3 * A ** (2 / 3) - 0.714 * Z * Z / A ** (1 / 3) - 23.2 * (A - 2 * Z) ** 2 / A
    return B / A
F['d2-23'] = plot([(_ba, 'binding energy per nucleon', 'a', 150)], 'Binding energy per nucleon peaks near iron (A ≈ 56). Light nuclei release energy by fusing (moving right, uphill on this curve); heavy ones by splitting (moving left).',
                  (4, 240), (5, 9.5), 'mass number A', 'MeV per nucleon', pts=[(56, _ba(56), 'w', 'iron-56'), (235, _ba(235), 'm', 'uranium-235')], notes=[(20, 6.0, '← fusion releases energy'), (160, 6.6, 'fission releases energy →')])

F['d2-24'] = tree('Standard Model', [('Quarks', 'feel the strong force', ['up, down', 'charm, strange', 'top, bottom']), ('Leptons', 'no strong force', ['electron, e-neutrino', 'muon, µ-neutrino', 'tau, τ-neutrino']),
                                     ('Gauge bosons', 'carry forces', ['photon: electromagnetism', 'gluons: strong', 'W, Z: weak']), ('Higgs boson', 'gives mass', ['found at CERN, 2012'])],
                  'The particles of the Standard Model: 12 matter particles in three generations, plus the force carriers and the Higgs. Gravity is not included.')

F['d2-25'] = raw('''
<text x="110" y="20" class="t h" text-anchor="middle">Metal</text><text x="320" y="20" class="t h" text-anchor="middle">Semiconductor</text><text x="530" y="20" class="t h" text-anchor="middle">Insulator</text>
<rect x="50" y="40" width="120" height="70" rx="4" class="b"/><rect x="50" y="95" width="120" height="110" rx="4" class="a"/>
<text x="110" y="70" class="m" text-anchor="middle">conduction band</text><text x="110" y="160" class="m" text-anchor="middle">overlapping bands</text>
<rect x="260" y="40" width="120" height="60" rx="4" class="b"/><rect x="260" y="135" width="120" height="70" rx="4" class="a"/>
<text x="320" y="74" class="m" text-anchor="middle">conduction band</text><text x="320" y="174" class="m" text-anchor="middle">valence band</text>
<line x1="395" y1="100" x2="395" y2="135" class="ln" marker-start="ARROW" marker-end="ARROW"/><text x="402" y="122" class="m">≈ 1 eV</text>
<rect x="470" y="40" width="120" height="45" rx="4" class="b"/><rect x="470" y="150" width="120" height="55" rx="4" class="a"/>
<text x="530" y="67" class="m" text-anchor="middle">conduction band</text><text x="530" y="182" class="m" text-anchor="middle">valence band</text>
<line x1="605" y1="85" x2="605" y2="150" class="ln" marker-start="ARROW" marker-end="ARROW"/><text x="598" y="122" class="m" text-anchor="end">&gt; 4 eV</text>
<text x="18" y="130" class="m" transform="rotate(-90 18 130)" text-anchor="middle">electron energy</text>
''', 640, 215, 'Band diagrams. In a metal the bands overlap, so electrons move freely. A semiconductor has a small gap that heat, light or doping can bridge; an insulator\'s gap is too wide.')

F['d2-26'] = plot([(lambda v: 1e-9 * (math.exp(v / 0.026) - 1) * 1000, 'diode current', 'a', 0.5)],
                  'Current through a silicon p–n junction. In reverse (V below 0) almost nothing flows; forward current stays tiny until about 0.6 V, then rises exponentially. That one-way behaviour is what makes rectifiers and transistors possible.',
                  (-0.4, 0.8), (-2, 30), 'voltage across diode (V)', 'current (mA)', vlines=[(0.6, '≈ 0.6 V turn-on')])

F['d2-27'] = flow([('Solid', 'fixed positions'), ('Liquid', 'flows, fixed volume'), ('Gas', 'fills container'), ('Plasma', 'atoms ionised: free electrons and ions')],
                  'Adding energy moves matter through its states. Hot enough, electrons are stripped off and the gas becomes a plasma, which responds to electric and magnetic fields. Most visible matter in the universe (stars) is plasma.', hl=(3,))

F['d2-28'] = [flow([('Physical model', 'equations of motion'), ('Discretise', 'grid in space, steps in time'), ('Integrate', 'update state step by step'), ('Validate', 'conserved quantities, known cases'), ('Analyse', 'plots, statistics')],
                   'The workflow of almost every physics simulation.'),
              plot([(lambda t: math.exp(-t), 'exact e⁻ᵗ', 'a', 1.2), (lambda t: 0.5 ** int(t / 0.5) * (1 - 0.5 * ((t % 0.5) / 0.5)), 'Euler, step 0.5', 'w', 2.5)],
                   "Euler's method on dy/dt = −y with step 0.5 halves y every step, while the true solution falls by e^−0.5 ≈ 0.61. The error is small per step but accumulates; smaller steps or better methods (Runge–Kutta) fix it.",
                   (0, 4), (0, 1.05), 't', 'y', pts=[(k * 0.5, 0.5 ** k, 'w') for k in range(9)])]

F['d2-29'] = raw(''.join(
    f'<circle cx="{cx}" cy="95" r="62" class="b"/><circle cx="{cx}" cy="95" r="40" class="frame"/><circle cx="{cx}" cy="95" r="18" class="frame"/>'
    + ''.join(f'<circle cx="{cx + dx}" cy="{95 + dy}" r="4.5" class="wf"/>' for dx, dy in pts)
    + f'<text x="{cx}" y="182" class="t h" text-anchor="middle">{t1}</text><text x="{cx}" y="198" class="m" text-anchor="middle">{t2}</text>'
    for cx, pts, t1, t2 in [(80, [(-3, 2), (4, -3), (1, 5), (-4, -4), (3, 3)], 'accurate', 'and precise'),
                            (240, [(30, -28), (36, -22), (28, -20), (34, -30), (38, -26)], 'precise', 'not accurate'),
                            (400, [(-38, 10), (30, 34), (8, -42), (-20, -25), (40, -5)], 'accurate on average', 'not precise'),
                            (560, [(-40, -30), (-10, 40), (35, 10), (-30, 20), (45, -40)], 'neither', '')]),
                 640, 210, 'Accuracy is closeness to the true value (the centre); precision is how tightly repeated measurements cluster. Systematic error hurts accuracy; random error hurts precision.')

F['d2-30'] = scale([(0, 'Big Bang', '13.8 billion yr ago'), (1, 'Inflation', '10⁻³² s'), (2, 'Nuclei form', '3 minutes'), (3, 'CMB released', '380,000 yr'),
                    (4, 'First stars', '≈ 100 million yr'), (5, 'Sun forms', '9.2 billion yr'), (6, 'Today', '13.8 billion yr')],
                   'A brief history of the universe (not to scale). The cosmic microwave background we observe today is light released when atoms first formed and space became transparent.', left='', right='')


# ================================================================ extra figures (build-up lessons)
def add(k, *figs, first=None):
    """Append figures to lesson k; first= replaces/sets figs[0]."""
    cur = F.get(k, [])
    cur = cur if isinstance(cur, list) else [cur]
    if first is not None:
        cur = [first] + cur[1:]
    F[k] = cur + list(figs)


def axes(x0, y0, x1, y1, xl='', yl=''):
    """Plain L-shaped axes for raw figures: origin (x0,y0) bottom-left, to x1 right and y1 top."""
    s = f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" class="ln" marker-end="ARROW"/><line x1="{x0}" y1="{y0}" x2="{x0}" y2="{y1}" class="ln" marker-end="ARROW"/>'
    if xl: s += f'<text x="{x1}" y="{y0 + 18}" class="m" text-anchor="end">{xl}</text>'
    if yl: s += f'<text x="{x0 + 6}" y="{y1 + 4}" class="m">{yl}</text>'
    return s


def T(x, y, s, cls='m', an='middle'):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{an}">{s}</text>'


def L(x1, y1, x2, y2, cls='ln', end=''):
    m = f' marker-end="{end}"' if end else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}"{m}/>'


def poly(pts, cls='al', close=False):
    tag = 'polygon' if close else 'polyline'
    return f'<{tag} points="' + ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f'" class="{cls}"/>'


# ---- d2-1 units, dimensions, uncertainty
add('d2-1',
    plot([(lambda n: 1 / math.sqrt(n), '', 'a')],
         'Uncertainty of a mean shrinks as 1/√N. Four readings halve it, but you need 100 readings to cut it tenfold: each extra reading buys less than the one before.',
         (0, 100), (0, 1.05), 'number of readings N', 'uncertainty of the mean (× σ)',
         pts=[(1, 1, 'w'), (4, 0.5, 'w', 'N = 4: half'), (25, 0.2, 'w', 'N = 25: one fifth'), (100, 0.1, 'w', 'N = 100: one tenth')]),
    bars([('length ℓ (0.2%)', 0.2), ('period T, squared (2 × 0.5%)', 1.0), ('combined in quadrature', 1.02)],
         'Error budget for the pendulum measurement of g. Squaring T doubles its 0.5% error to 1.0%, which swamps the 0.2% from the length; combined, √(0.2² + 1.0²) ≈ 1.02%. Improve the timing, not the ruler.',
         unit='%', hl=(1,), maxv=1.2))

# ---- d2-2 kinematics
_ax, _ay, _s = 60, 215, 36
F['d2-2'] = raw(
    L(_ax, _ay, _ax + 3 * _s, _ay, 'al', 'AARROW') + L(_ax + 3 * _s, _ay, _ax + 3 * _s, _ay - 4 * _s, 'al', 'AARROW')
    + L(_ax, _ay, _ax + 3 * _s, _ay - 4 * _s, 'w', 'ARROW')
    + T(_ax + 1.5 * _s, _ay + 18, '3 km east') + T(_ax + 3 * _s + 8, _ay - 2 * _s, '4 km north', 'm', 'start')
    + T(_ax + 1.1 * _s, _ay - 2.4 * _s, '5 km', 't h', 'end') + T(_ax + 22, _ay - 7, '53°', 'm', 'start')
    + T(_ax + 1.6 * _s, 22, 'tip to tail: 3 + 4 = 5, not 7', 't h')
    + T(430, 22, 'components of the kick in Example 1', 't h')
    + L(300, 215, 300 + 173 * 1.25, 215, 'al', 'AARROW') + L(300 + 173 * 1.25, 215, 300 + 173 * 1.25, 215 - 100 * 1.25, 'al', 'AARROW')
    + L(300, 215, 300 + 173 * 1.25, 215 - 100 * 1.25, 'w', 'ARROW')
    + '<path d="M350,215 A50,50 0 0 0 343.3,190" class="ln"/>' + T(356, 207, '30°', 'm', 'start')
    + T(408, 233, 'horizontal: 20 cos 30° = 17.3 m/s') + T(300 + 173 * 1.25 + 8, 215 - 62, 'vertical:', 'm', 'start') + T(300 + 173 * 1.25 + 8, 215 - 48, '20 sin 30° = 10 m/s', 'm', 'start')
    + T(385, 140, '20 m/s', 't h', 'end'),
    640, 245, 'Vectors add tip to tail (left). Any vector can be split into perpendicular components (right): the kick of 20 m/s at 30° is 17.3 m/s sideways plus 10 m/s upward, and the two parts can be treated separately.')

def _vt():
    ox, oy, sx, sy = 70, 230, 120, 24  # t from 0..4 s, v from 0..8 m/s ; u=2, a=1.5
    u, a, t1 = 2, 1.5, 4
    X = lambda t: ox + t * sx; Y = lambda v: oy - v * sy
    s = axes(ox, oy, 600, 20, 'time t', 'velocity v')
    s += poly([(X(0), Y(0)), (X(t1), Y(0)), (X(t1), Y(u)), (X(0), Y(u))], 'a', True)
    s += poly([(X(0), Y(u)), (X(t1), Y(u)), (X(t1), Y(u + a * t1))], 'ar', True)
    s += L(X(0), Y(u), X(t1), Y(u + a * t1), 'al')
    s += T(X(2), Y(1) + 4, 'rectangle: u × t', 't h') + T(X(2.75), Y(3.8), 'triangle: ½ × t × at = ½at²', 't h')
    s += L(X(t1), Y(u), X(t1), Y(u + a * t1), 'dash') + T(X(t1) + 8, Y(5), 'at', 't', 'start')
    s += T(ox - 8, Y(u) + 4, 'u', 't', 'end') + T(ox - 8, Y(u + a * t1) + 4, 'v', 't', 'end') + L(ox, Y(u + a * t1), X(t1), Y(u + a * t1), 'gr')
    s += T(X(t1), oy + 16, 't') + T(X(0), oy + 16, '0')
    s += T(X(3.3), Y(7.2), 'slope = a', 'm', 'end')
    return raw(s, 640, 260, 'Constant acceleration on a velocity–time graph. The line rises from u to v = u + at; the displacement is the area under it, a rectangle ut plus a triangle ½at², which is where s = ut + ½at² comes from.')

def _traj(th):
    t = math.radians(th); return lambda x: x * math.tan(t) - 9.81 * x * x / (2 * 400 * math.cos(t) ** 2)
add('d2-2', _vt(),
    plot([(_traj(30), '30°', 'a', 24), (_traj(45), '45°', 'm', 28), (_traj(60), '60°', 'w', 9)],
         'Example 1 drawn to scale: a 20 m/s kick at 30° peaks at 5.1 m and lands 35.3 m away. The 60° kick (its complement) lands on the same spot after a higher, slower flight; 45° goes farthest, 40.8 m. Without air, every path is a parabola.',
         (0, 44), (0, 17), 'horizontal distance (m)', 'height (m)',
         pts=[(17.65, 5.1, 'a', 'peak 5.1 m'), (35.3, 0, 'w'), (40.8, 0, 'm')], notes=[(26, 15.6, '30° and 60° both land at 35.3 m')]))

# ---- d2-3 Newton's laws
def _horse():
    s = '<rect x="60" y="80" width="150" height="60" rx="8" class="b"/>' + T(135, 115, 'cart', 't h')
    s += '<rect x="390" y="80" width="150" height="60" rx="8" class="b"/>' + T(465, 115, 'horse', 't h')
    s += L(210, 110, 288, 110, 'al', 'AARROW') + T(250, 100, 'P (horse on cart)')
    s += L(60, 130, 18, 130, 'w', 'ARROW') + T(38, 120, 'friction')
    s += L(390, 110, 312, 110, 'al', 'AARROW') + T(350, 100, 'P (cart on horse)')
    s += L(500, 150, 620, 150, 'w', 'ARROW') + T(560, 166, 'ground on hooves')
    s += '<path d="M250,118 L250,190 L350,190 L350,118" class="dash" fill="none"/>'
    s += T(300, 207, 'third-law pair: equal size, opposite,', 'm') + T(300, 221, 'acting on different bodies', 'm')
    s += T(135, 40, 'cart: P beats friction → accelerates', 't') + T(465, 40, 'horse: ground push beats P → accelerates', 't')
    return raw(s, 640, 232, 'The horse and cart drawn as separate free bodies (vertical forces left out). The two forces P form a third-law pair, but one acts on the cart and one on the horse, so they never cancel. Each body accelerates because of the other forces on it.')

def _incline():
    th = math.radians(30); d = (math.cos(th), math.sin(th)); n = (math.sin(th), -math.cos(th))
    P = (120 + 0.45 * 360, 40 + 0.45 * 208); C = (P[0] + 21 * n[0], P[1] + 21 * n[1]); k = 1.2
    s = poly([(120, 40), (480, 248), (120, 248)], 'b', True)
    s += f'<rect x="-32" y="-20" width="64" height="40" rx="3" class="a" transform="translate({C[0]:.1f},{C[1]:.1f}) rotate(30)"/>'
    s += L(*C, C[0], C[1] + 98.1 * k, 'w', 'ARROW') + T(C[0] - 12, C[1] + 98.1 * k - 12, 'mg = 98 N', 't', 'end')
    s += L(*C, C[0] + 85 * k * n[0], C[1] + 85 * k * n[1], 'al', 'AARROW') + T(C[0] + 85 * k * n[0] + 8, C[1] + 85 * k * n[1] + 4, 'N = mg cos 30° = 85 N', 't', 'start')
    F0 = (C[0] - 34 * d[0], C[1] - 34 * d[1]); s += L(*F0, F0[0] - 17 * k * d[0], F0[1] - 17 * k * d[1], 'al', 'AARROW')
    s += T(F0[0] - 26, F0[1] - 14, 'friction μN = 17 N', 't', 'end')
    s += L(*C, C[0] + 49 * k * d[0], C[1] + 49 * k * d[1], 'dash') + T(C[0] + 49 * k * d[0] + 6, C[1] + 49 * k * d[1] + 14, 'mg sin 30° = 49 N down the slope', 'm', 'start')
    s += '<path d="M430,248 A50,50 0 0 0 436.7,223" class="ln"/>' + T(424, 241, '30°', 'm', 'end')
    return raw(s, 640, 262, 'Free-body diagram for Example 1 (10 kg block, 30° slope, μₖ = 0.2), arrows to scale. Across the slope N balances mg cos 30°; along it, 49 N of weight minus 17 N of friction leaves 32 N, so a = 32/10 = 3.2 m/s².')

add('d2-3', _horse(), _incline())

# ---- d2-4 energy
_U = lambda x: x ** 4 - 2 * x * x
add('d2-4',
    plot([(_U, '', 'a'), (lambda x: -0.5, '', 'w'), (lambda x: 0.5, '', 'm')],
         'Reading a potential-energy curve (the double well of Example 3). The force points downhill: valleys at x = ±1 are stable, the hilltop at x = 0 unstable. With E = −0.5 the particle rattles between turning points at x = 0.54 and 1.31 in one valley; with E = +0.5 it rolls over the top and visits both.',
         (-1.8, 1.8), (-1.3, 1.6), 'position x', 'energy',
         pts=[(-1, -1, 'a', 'stable'), (1, -1, 'a', 'stable'), (0, 0, 'w', 'unstable'), (0.541, -0.5, 'w'), (1.307, -0.5, 'w'), (-1.4916, 0.5, 'm'), (1.4916, 0.5, 'm')],
         notes=[(0.12, 1.3, 'U(x) = x⁴ − 2x²'), (1.42, -0.43, 'E = −0.5'), (-0.3, 0.58, 'E = +0.5')]))

# ---- d2-5 momentum
_lg = lambda r: math.log10(r)
add('d2-5',
    plot([(lambda t: 10 * math.sin(math.pi * t / 2) if 0 <= t <= 2 else 0, '', 'w'),
          (lambda t: math.sin(math.pi * t / 20) if 0 <= t <= 20 else 0, 'cushion: 20 ms', 'a', 14)],
         'Impulse is the area under the force–time curve. Both pulses give the same change of momentum (same area), but stretching the stop ten times longer cuts the peak force ten times. That is what airbags, helmets and bent knees do.',
         (-1, 24), (0, 11), 'time (ms)', 'force (× cushion peak)', notes=[(2.8, 8.6, 'hard surface: 2 ms')], area=(lambda t: math.sin(math.pi * t / 20) if 0 <= t <= 20 else 0, 0, 20)),
    plot([(lambda x: (10 ** x - 1) / (10 ** x + 1), 'incoming ball, v₁′/v₁', 'w', -1.2), (lambda x: 2 * 10 ** x / (10 ** x + 1), 'struck ball, v₂′/v₁', 'a', 1.2)],
         'Elastic collision with the second ball at rest: final velocities as a fraction of v₁, against the mass ratio. A light ball bounces back at −v₁ (ping-pong on bowling ball); equal masses swap velocities (Newton\'s cradle); a heavy ball knocks a light one forward at nearly 2v₁.',
         (-2, 2), (-1.1, 2.1), 'mass ratio m₁/m₂', 'velocity after ÷ v₁', xticks=[(-2, '0.01'), (-1, '0.1'), (0, '1'), (1, '10'), (2, '100')],
         pts=[(0, 0, 'w', 'equal masses: swap'), (0, 1, 'a'), (-2, -0.98, 'w'), (2, 1.98, 'a')]),
    plot([(lambda dv: math.exp(dv / 3), 'vₑ = 3 km/s', 'w', 8.2), (lambda dv: math.exp(dv / 4.5), 'vₑ = 4.5 km/s', 'a', 10.8)],
         'The rocket equation, m₀/m_f = e^(Δv/vₑ), on a log scale: each extra vₑ of speed multiplies the mass ratio by e ≈ 2.7. Reaching orbit (about 9 km/s) needs a ratio near 20 with 3 km/s exhaust, or 7.4 with 4.5 km/s: the rocket must be mostly fuel.',
         (0, 12), (1, 100), 'Δv (km/s)', 'mass ratio m₀ / m_f', logy=True, vlines=[(9, 'orbit ≈ 9 km/s')],
         pts=[(9, math.exp(3), 'w', '20'), (9, math.exp(2), 'a', '7.4')]))

# ---- d2-6 rotation
def _disc():
    cx, cy, R = 170, 130, 100
    s = f'<circle cx="{cx}" cy="{cy}" r="{R}" class="b"/><circle cx="{cx}" cy="{cy}" r="3" class="mf"/>'
    s += f'<path d="M{cx - 112},{cy + 40} A120,120 0 0 0 {cx - 40},{cy + 112}" class="ln" marker-end="ARROW"/>' + T(cx - 112, cy + 96, 'ω', 't h', 'end')
    for r, lab in ((45, 'r'), (90, '2r')):
        s += L(cx, cy, cx + r, cy, 'dash') + f'<circle cx="{cx + r}" cy="{cy}" r="4.5" class="af"/>'
        s += L(cx + r, cy, cx + r, cy - r * 0.8, 'al', 'AARROW') + T(cx + r - 6, cy - r * 0.8 + 10, 'v = ωr' if r == 45 else 'v = 2ωr', 'm', 'end')
        s += T(cx + r / 2 + (0 if r == 45 else 22), cy + 15, lab)
    s += T(470, 40, 'all points share θ, ω, α', 't h')
    s += T(470, 70, 'speed grows with distance:', 'm') + T(470, 86, 'v = rω,  aₜ = rα', 't')
    s += T(470, 120, 'kinetic energy of a piece:', 'm') + T(470, 136, '½ m r² ω²', 't')
    s += T(470, 170, 'so mass far from the axis', 'm') + T(470, 186, 'counts as r²: I = Σ m r²', 't')
    return raw(s, 640, 260, 'A rigid wheel turning at angular velocity ω. A point twice as far from the axis moves twice as fast, which is why the moment of inertia weighs each bit of mass by r².')

def _plank():
    x0, y0, s_ = 80, 120, 120  # 4 m plank, 120 px/m
    X = lambda m: x0 + m * s_
    s = f'<rect x="{x0}" y="{y0 - 8}" width="{4 * s_}" height="16" rx="3" class="b"/>'
    s += poly([(X(0) - 14, y0 + 40), (X(0) + 14, y0 + 40), (X(0), y0 + 8)], 'b', True) + poly([(X(4) - 14, y0 + 40), (X(4) + 14, y0 + 40), (X(4), y0 + 8)], 'b', True)
    s += L(X(0), y0 + 8 + 84, X(0), y0 + 10, 'al', 'AARROW') + T(X(0) - 8, y0 + 82, 'L = 540 N', 't h', 'end')
    s += L(X(4), y0 + 8 + 38, X(4), y0 + 10, 'al', 'AARROW') + T(X(4) + 8, y0 + 40, 'R = 245 N', 't h', 'start')
    s += L(X(1), y0 - 8 - 90, X(1), y0 - 10, 'w', 'ARROW') + T(X(1) + 6, y0 - 70, 'person 60g = 588 N', 't', 'start')
    s += L(X(2), y0 - 8 - 30, X(2), y0 - 10, 'w', 'ARROW') + T(X(2) + 6, y0 - 32, 'plank 20g = 196 N', 't', 'start')
    for m in range(5): s += L(X(m), y0 + 100, X(m), y0 + 106, 'ln') + T(X(m) + (12 if m == 0 else 0), y0 + 120, f'{m} m')
    s += T(320, y0 + 145, 'torques about the left support: 4R = 588 × 1 + 196 × 2  →  R = 245 N;  then L = 784 − 245 = 540 N', 'm')
    return raw(s, 640, 275, 'Example 2 to scale (arrow lengths ∝ force). Taking torques about the left support removes L from the equation. The support nearer the person carries more of the load.')

_g2h = 2 * 9.81
F['d2-6'] = _disc()
add('d2-6',
    bars([('sliding, no friction', round(math.sqrt(_g2h), 2)), ('solid ball, I = ⅖MR²', round(math.sqrt(_g2h / 1.4), 2)),
          ('solid cylinder, I = ½MR²', round(math.sqrt(_g2h / 1.5), 2)), ('ring, I = MR²', round(math.sqrt(_g2h / 2), 2))],
         'Speed at the bottom after rolling down a 1 m drop, from v² = 2gh / (1 + I/MR²). The ball wins because it puts only 2/7 of its energy into spinning; the ring puts in half. Mass and radius cancel.',
         unit=' m/s', hl=(0,), maxv=5),
    _plank())

# ---- d2-7 gravity and orbits
def _kepler():
    e, a = 0.6, 180; b = a * math.sqrt(1 - e * e); cx, cy = 320, 172; fx = cx + a * e
    def pos(M):
        E = M
        for _ in range(50): E = E - (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
        return cx + a * math.cos(E), cy - b * math.sin(E)
    s = f'<ellipse cx="{cx}" cy="{cy}" rx="{a}" ry="{b:.1f}" class="ln"/>'
    for M0, cls in ((-0.35, 'a'), (math.pi - 0.35, 'a')):
        pts = [(fx, cy)] + [pos(M0 + 0.7 * k / 30) for k in range(31)]
        s += poly(pts, cls, True)
    s += f'<circle cx="{fx:.1f}" cy="{cy}" r="9" class="wf"/>' + T(fx, cy + 26, 'Sun (focus)')
    s += T(cx + a + 8, cy - 40, 'near: fast,', 'm', 'start') + T(cx + a + 8, cy - 26, 'short wide wedge', 'm', 'start')
    s += T(cx - a - 8, cy - 40, 'far: slow,', 'm', 'end') + T(cx - a - 8, cy - 26, 'long thin wedge', 'm', 'end')
    s += T(cx, 16, 'equal times → equal areas', 't h')
    return raw(s, 640, 325, "Kepler's second law on an orbit of eccentricity 0.6. Both shaded wedges are swept in the same time and have the same area: near the Sun the planet covers a much longer arc. Angular momentum conservation is the reason.")

_GM = 3.986e14
add('d2-7',
    plot([(lambda x: 9.81 * x if x < 1 else 9.81 / x ** 2, '', 'a')],
         "Gravity's strength around the Earth. Outside, it falls as 1/r²: twice as far from the centre, a quarter as strong. At the Space Station (400 km up) it is still 8.7 m/s², about 90% of surface gravity. (Inside, for a uniform Earth, it falls linearly to zero at the centre.)",
         (0, 6), (0, 10.5), 'distance from Earth\'s centre (Earth radii)', 'g (m/s²)',
         pts=[(1, 9.81, 'w', 'surface 9.81'), (6771 / 6371, 9.81 * (6371 / 6771) ** 2, 'a', 'ISS 8.7'), (2, 9.81 / 4, 'w', '2 R: one quarter')],
         vlines=[1]),
    _kepler(),
    plot([(lambda r: math.sqrt(_GM / (r * 1e6)) / 1000, 'circular speed', 'a', 30), (lambda r: math.sqrt(2 * _GM / (r * 1e6)) / 1000, 'escape speed = √2 × circular', 'w', 26)],
         'Circular-orbit and escape speeds around the Earth. Low orbit needs 7.8 km/s and escape from the surface 11.2 km/s; farther out both fall as 1/√r. Geostationary orbit, at 42,164 km from the centre (Example 1), moves at only 3.1 km/s.',
         (0, 46), (0, 12), 'distance from Earth\'s centre (thousand km)', 'speed (km/s)',
         pts=[(6.571, 7.79, 'a', 'low orbit 7.8'), (6.371, 11.19, 'w', 'surface escape 11.2'), (42.164, 3.07, 'a', 'geostationary 3.1')], vlines=[(6.371, '')]))

# ---- d2-8 simple harmonic motion
def _spring():
    def coil(x0, x1, y):
        n = 12; pts = [(x0, y)]
        for i in range(1, n): pts.append((x0 + (x1 - x0) * i / n, y + (9 if i % 2 else -9)))
        return poly(pts + [(x1, y)], 'ln')
    s = ''
    for row, (xm, lab, fx) in enumerate(((330, 'equilibrium, x = 0: no force', 0), (410, 'stretched, x > 0: pulled back', -1), (260, 'compressed, x < 0: pushed out', 1))):
        y = 40 + row * 70
        s += f'<rect x="30" y="{y - 22}" width="10" height="44" class="b"/>' + coil(40, xm, y)
        s += f'<rect x="{xm}" y="{y - 18}" width="50" height="36" rx="4" class="a"/>' + T(xm + 25, y + 5, 'm', 't h')
        s += L(355, y - 26, 355, y + 26, 'dash')
        if fx: s += L(xm + 25, y + 26, xm + 25 + fx * 60, y + 26, 'w', 'ARROW')
        s += T(630, y + 4, lab.replace('<', '&lt;').replace('>', '&gt;'), 'm', 'end')
    s += T(355, 232, 'F = −kx always points back toward x = 0', 't h')
    return raw(s, 640, 245, 'A mass on a spring. The restoring force is proportional to the displacement and opposite to it, so the further the mass moves, the harder it is pulled back. That linear force law is all simple harmonic motion needs.')

def _K(k):
    a, b = 1.0, math.sqrt(1 - k * k)
    for _ in range(30): a, b = (a + b) / 2, math.sqrt(a * b)
    return math.pi / (2 * a)
_ptheta = lambda d: 2 / math.pi * _K(math.sin(math.radians(d) / 2))
add('d2-8', _spring(),
    plot([(_ptheta, 'exact period', 'a', 120), (lambda d: 1, 'small-angle formula', 'm', 135)],
         'Pendulum period relative to 2π√(ℓ/g) as the swing grows. Up to about 20° the error is under 1%; at 45° the period is 4% longer, and at 90° 18% longer, because sin θ falls below θ and the restoring force weakens.',
         (0, 150), (0.95, 1.8), 'amplitude (degrees)', 'period ÷ small-angle period',
         pts=[(20, _ptheta(20), 'a'), (45, _ptheta(45), 'a', '45°: +4%'), (90, _ptheta(90), 'w', '90°: +18%')]),
    plot([(lambda r, z=z: 1 / math.sqrt((1 - r * r) ** 2 + (2 * z * r) ** 2), f'Q = {q}', c, lx) for z, q, c, lx in ((0.5, 1, 'm', 1.6), (0.1, 5, 'a', 1.32), (0.025, 20, 'w', 0.83))] and [(lambda r, z=z: 1 / math.sqrt((1 - r * r) ** 2 + (2 * z * r) ** 2), '', c) for z, c in ((0.5, 'm'), (0.1, 'a'), (0.025, 'w'))],
         'Resonance: steady amplitude of a driven oscillator, relative to its response to a steady force, against driving frequency (the nearly flat grey curve is Q = 1). The peak height is about Q and its width about ω₀/Q, so a high-Q system responds hugely, but only near ω₀.',
         (0, 2), (0, 22), 'driving frequency ω / ω₀', 'amplitude (× static response)', vlines=[1], notes=[(1.04, 20, 'Q = 20'), (1.13, 5.4, 'Q = 5')]))

# ---- d2-9 waves
def _doppler():
    sx_, cy, u = 400, 140, 21
    s = ''
    for a in range(1, 7):
        s += f'<circle cx="{sx_ - 0.5 * u * a:.1f}" cy="{cy}" r="{u * a}" class="ln"/>'
    s += f'<circle cx="{sx_}" cy="{cy}" r="6" class="wf"/>' + L(sx_ + 8, cy, sx_ + 44, cy, 'w', 'ARROW')
    s += T(sx_ - 63, 292, 'source (dot) moving right at half the wave speed', 'm')
    s += T(600, 70, 'ahead:', 't h', 'middle') + T(600, 88, 'crests bunched,', 'm') + T(600, 102, 'higher pitch', 'm')
    s += T(80, 70, 'behind:', 't h') + T(80, 88, 'crests spread out,', 'm') + T(80, 102, 'lower pitch', 'm')
    return raw(s, 640, 300, 'The Doppler effect. Each circle is a crest emitted one period apart from where the source was then; the source moves right at half the wave speed. Ahead, the crests are squeezed together (higher frequency); behind, they are stretched apart (lower frequency).')

F['d2-9'] = plot([(lambda x: math.sin(2 * math.pi * x), '', 'a'), (lambda x: math.sin(2 * math.pi * (x - 0.15)), '', 'i')],
                 'A travelling wave y = A sin(kx − ωt) frozen at time t (solid) and a moment later (dashed): the whole pattern has slid to the right. The crests are one wavelength λ apart; in one period every crest moves forward one wavelength, so the speed is v = λ/T = fλ. The medium itself only moves up and down.',
                 (0, 2.5), (-1.4, 1.6), 'position x (in wavelengths)', 'displacement y', vlines=[(0.25, 'crest'), (1.25, 'next crest, one λ on')],
                 pts=[(0.25, 1, 'a'), (1.25, 1, 'a'), (0.4, 1, 'm')])
add('d2-9',
    plot([(lambda t: math.sin(2 * math.pi * 10 * t) + math.sin(2 * math.pi * 11 * t), '', 'a'), (lambda t: 2 * abs(math.cos(math.pi * t)), '', 'i'), (lambda t: -2 * abs(math.cos(math.pi * t)), '', 'i')],
         'Beats: a 10 Hz and an 11 Hz wave added together. They drift in and out of step, so the combined wave swells and fades once per second, at the beat frequency |f₁ − f₂| = 1 Hz.',
         (0, 2), (-2.3, 2.6), 'time (s)', 'combined displacement'),
    _doppler())

# ---- d2-10 fluids
def _venturi():
    s = poly([(30, 110), (230, 110), (290, 130), (420, 130), (480, 110), (610, 110)], 'ln') + poly([(30, 190), (230, 190), (290, 170), (420, 170), (480, 190), (610, 190)], 'ln')
    s += L(80, 150, 120, 150, 'al', 'AARROW') + L(80, 132, 120, 132, 'al', 'AARROW') + L(80, 168, 120, 168, 'al', 'AARROW') + T(130, 213, 'wide: 4 cm, v₁ = 2 m/s')
    s += L(300, 150, 410, 150, 'al', 'AARROW') + T(355, 213, 'narrow: 2 cm, v₂ = 8 m/s')
    for x, top in ((130, 30), (355, 75)):
        s += f'<rect x="{x - 8}" y="20" width="16" height="{(110 if x == 130 else 130) - 20}" class="b"/><rect x="{x - 8}" y="{top}" width="16" height="{(110 if x == 130 else 130) - top}" class="ar"/>'
    s += L(150, 30, 345, 30, 'dash') + L(365, 75, 395, 75, 'dash') + L(380, 30, 380, 75, 'ln') + T(388, 50, 'ΔP = ½ρ(v₂² − v₁²)', 't', 'start') + T(388, 66, '= 30 kPa lower', 'm', 'start')
    s += T(130, 245, 'A₁v₁ = A₂v₂: a quarter of the area, four times the speed', 'm', 'start')
    return raw(s, 640, 255, 'Example 1 as a Venturi meter. Continuity forces the water to speed up fourfold in the narrow section, and Bernoulli says faster flow means lower pressure: the liquid in the side tube over the throat stands lower. (Tube heights schematic.)')

add('d2-10',
    plot([(lambda f: 100 * f ** 4, 'flow ∝ r⁴', 'a', 0.5), (lambda f: 100 * f ** 2, 'area ∝ r²', 'm', 0.4)],
         "Poiseuille's law: at the same pressure difference, laminar flow scales as the fourth power of the radius. Narrowing an artery by 20% leaves only 41% of the flow, while its cross-sectional area is still 64%.",
         (0.3, 1), (0, 105), 'radius (fraction of original)', 'flow (% of original)', pts=[(0.8, 40.96, 'w'), (0.8, 64, 'm'), (1, 100, 'a')], vlines=[0.8], notes=[(0.81, 33, '41% of the flow'), (0.78, 70, '64% of the area', 'end')]),
    _venturi())

# ---- d2-11 thermodynamics
_hc = [(0, -20), (42, 0), (376, 0), (795, 100), (3055, 100), (3155, 150)]
def _heat(q):
    for (q0, t0), (q1, t1) in zip(_hc, _hc[1:]):
        if q0 <= q <= q1: return t0 + (t1 - t0) * (q - q0) / (q1 - q0)
F['d2-11'] = plot([(_heat, '', 'a')],
                  'Heating 1 kg of water from ice at −20 °C to steam. On the flat parts the heat goes into breaking bonds (Q = mL), not into raising the temperature: melting takes 334 kJ, and boiling 2260 kJ, more than five times the 419 kJ needed to warm the water from 0 to 100 °C.',
                  (0, 3200), (-30, 160), 'heat added (kJ)', 'temperature (°C)',
                  xticks=[(0, '0'), (500, '500'), (1000, '1000'), (1500, '1500'), (2000, '2000'), (2500, '2500'), (3000, '3000')],
                  notes=[(240, -18, 'melting: 334 kJ', 'middle'), (1925, 110, 'boiling: 2260 kJ', 'middle'), (620, 40, 'water warms: 419 kJ', 'start')])
_P1, _V1 = 100, 1.0
add('d2-11',
    plot([(lambda v: _P1 * _V1 / v, '', 'a'), (lambda v: _P1 * (_V1 / v) ** 1.4, '', 'w')],
         'Expanding an ideal gas from the same start (100 kPa, 1 L) to three times the volume. Along the adiabat no heat comes in, so the gas pays for its work from internal energy and cools; its pressure falls faster. The work done is the area under each curve (shaded for the isotherm, nRT ln 3 ≈ 110 J).',
         (0.8, 3.2), (0, 130), 'volume (L)', 'pressure (kPa)', area=(lambda v: _P1 * _V1 / v, 1, 3), pts=[(1, 100, 'm', 'start'), (3, 33.3, 'a'), (3, 21.5, 'w')], notes=[(2.2, 52, 'isothermal: PV = const'), (1.6, 22, 'adiabatic: PVᵞ = const')]),
    plot([(lambda th: 100 * (1 - 300 / th), '', 'a')],
         'The Carnot limit η = 1 − T_C/T_H with a 300 K cooling river. Steam at 800 K caps a power plant at 62.5% (real plants reach about 40%). Gains come only from a hotter source, which is why turbine temperatures are pushed as high as materials allow.',
         (300, 1600), (0, 100), 'hot-source temperature T_H (K)', 'maximum efficiency (%)', pts=[(800, 62.5, 'a', '800 K: 62.5%'), (800, 40, 'w', 'real plant ≈ 40%')], vlines=[800],
         xticks=[(300, '300'), (500, '500'), (800, '800'), (1000, '1000'), (1200, '1200'), (1400, '1400'), (1600, '1600')], notes=[(1000, 88, 'Carnot limit, cold sink at 300 K')]))

# ---- d2-12 statistical mechanics
from math import comb as _comb
F['d2-12'] = plot([(lambda k: 100 * _comb(100, int(round(k))) / 2 ** 100, '', 'a')],
                  'Share of the 2¹⁰⁰ microstates of 100 coins with each number of heads. "50 heads" alone has 10²⁹ microstates (8% of all), and 73% lie between 45 and 55 heads (shaded); "100 heads" has just one. With 10²⁰ particles the peak is so sharp that only the most probable macrostate is ever seen.',
                  (20, 80), (0, 9), 'number of heads out of 100', '% of all microstates', area=(lambda k: 100 * _comb(100, int(round(k))) / 2 ** 100, 44.5, 55.5),
                  pts=[(50, 7.96, 'w', '50 heads: 8%')], notes=[(66, 4, '45–55 heads: 73%', 'start')])
_rt = 8.314 * 310 / 1000
add('d2-12',
    plot([(lambda t: 1 / (math.exp(1 / t) + 1), 'excited fraction', 'a', 2.5), (lambda t: 0.5, 'equal filling', 'm', 3.4)],
         'A two-level system (gap Δ): fraction in the upper level, equal to ⟨E⟩/Δ, against temperature. Cold, everything sits in the ground state; hot, the levels approach equal filling but never invert. Example 2 (Δ = 0.05 eV at 300 K, k_BT/Δ = 0.52) gives 12.7%.',
         (0, 4), (0, 0.6), 'temperature k_BT / Δ', 'fraction excited', pts=[(0.518, 0.127, 'w', 'Example 2: 12.7%')]),
    plot([(lambda de: 100 / (1 + math.exp(de / _rt)), '', 'a')],
         'Boltzmann populations for a protein with an open state ΔE above its closed state, at 310 K (RT = 2.58 kJ/mol). Each extra RT of energy cost divides the open population by e: 5 kJ/mol leaves 12.6% open, 10 kJ/mol about 2%.',
         (0, 15), (0, 52), 'energy of open state above closed, ΔE (kJ/mol)', '% open', pts=[(0, 50, 'm', 'equal energies: 50%'), (5, 12.6, 'w', '5 kJ/mol: 12.6%'), (10, 2.0, 'w', '10 kJ/mol: 2%')]))

# ---- circuit-drawing helpers
def res(x1, y1, x2, y2, n=6, amp=7, frac=0.5):
    """Wire from (x1,y1) to (x2,y2) with a zigzag resistor occupying the middle `frac` of it."""
    dx, dy = x2 - x1, y2 - y1; ln = math.hypot(dx, dy); ux, uy = dx / ln, dy / ln; px, py = -uy, ux
    a = (1 - frac) / 2 * ln; b = a + frac * ln
    pts = [(x1, y1), (x1 + ux * a, y1 + uy * a)]
    for i in range(1, 2 * n):
        t = a + (b - a) * i / (2 * n); sgn = 1 if i % 2 else -1
        pts.append((x1 + ux * t + px * amp * sgn, y1 + uy * t + py * amp * sgn))
    pts += [(x1 + ux * b, y1 + uy * b), (x2, y2)]
    return poly(pts, 'ln')


def battery(x, y1, y2, lab=''):
    """Vertical battery between y1 (top, +) and y2."""
    m = (y1 + y2) / 2
    s = L(x, y1, x, m - 6) + L(x, m + 6, x, y2) + L(x - 16, m - 6, x + 16, m - 6, 'ln') + L(x - 8, m + 6, x + 8, m + 6, 'ln')
    s += f'<line x1="{x - 16}" y1="{m - 6}" x2="{x + 16}" y2="{m - 6}" class="ln" style="stroke-width:2.6"/>'
    s += T(x + 22, m - 10, '+', 'm', 'start')
    if lab: s += T(x - 22, m + 4, lab, 't h', 'end')
    return s



# ---- d2-13 electrostatics
def _faraday():
    s = ''
    for y in (40, 80, 120, 160, 200):
        if 60 < y < 180:
            s += L(20, y, 228, y, 'al', 'AARROW') + L(412, y, 620, y, 'al', 'AARROW')
        else:
            s += L(20, y, 620, y, 'al', 'AARROW')
    s += '<rect x="230" y="60" width="180" height="120" rx="6" class="b" style="stroke-width:3"/>'
    for y in (80, 120, 160):
        s += T(244, y + 5, '−', 't h') + T(396, y + 5, '+', 't h')
    s += T(320, 116, 'E = 0 inside', 't h') + T(320, 134, 'charges on the surface', 'm') + T(320, 148, 'cancel the outside field', 'm')
    s += T(320, 228, 'uniform external field →', 'm')
    return raw(s, 640, 236, 'A metal box in an outside field. Free electrons drift to the left face until their charge, with the + left behind on the right face, exactly cancels the field inside. Field lines end on the − charges and restart from the + charges: a Faraday cage.')

def _membrane():
    f = lambda x: -70 if x < 0 else (0 if x > 5 else -70 + 14 * x)
    return plot([(f, '', 'a')], 'Potential across a cell membrane. The −70 mV resting potential drops across only 5 nm of lipid, so the field, the slope of this graph (E = −dV/dx), is 0.070 V ÷ 5 × 10⁻⁹ m ≈ 1.4 × 10⁷ V/m: stronger than the field that triggers lightning.',
                (-10, 15), (-85, 15), 'position across the membrane (nm)', 'potential (mV)', vlines=[(0, ''), (5, '')],
                notes=[(-5, -60, 'inside the cell', 'middle'), (10, 5, 'outside', 'middle'), (2.5, 8, 'lipid', 'middle'), (5.6, -40, 'steep slope = strong field', 'start')])

add('d2-13', _faraday(), _membrane())

# ---- d2-14 circuits
def _drift():
    s = ''
    import random
    rnd = random.Random(4)
    for i in range(6):
        for j in range(3):
            s += f'<circle cx="{80 + i * 95}" cy="{50 + j * 60}" r="13" class="b"/>' + T(80 + i * 95, 55 + j * 60, '+', 'm')
    pts = [(40, 140)]; x, y = 40, 140
    for k in range(14):
        x += 22 + rnd.random() * 30; y = 90 + rnd.random() * 100; pts.append((x, y))
    s += poly(pts, 'w') + f'<circle cx="{pts[-1][0]:.1f}" cy="{pts[-1][1]:.1f}" r="5" class="wf"/>' + f'<circle cx="40" cy="140" r="5" class="wf"/>'
    s += L(40, 225, pts[-1][0], 225, 'al', 'AARROW') + T((40 + pts[-1][0]) / 2, 218, 'net drift: slow and steady, proportional to E', 'm')
    s += L(600, 20, 520, 20, 'ln', 'ARROW') + T(605, 24, 'field E', 'm', 'start')
    return raw(s, 640, 236, 'Why Ohm\'s law holds. The field pushes an electron (left to right here, since it is negative and the field points left), but it keeps bouncing off vibrating ions and losing its extra speed. The result is a slow average drift proportional to the field, so current is proportional to voltage, and the collisions turn energy into heat.')

def _ex1():
    s = battery(80, 60, 220, '12 V') + L(80, 60, 190, 60) + res(190, 60, 330, 60) + L(330, 60, 520, 60) + L(80, 220, 520, 220)
    s += res(400, 60, 400, 220) + res(520, 60, 520, 220)
    s += f'<circle cx="400" cy="60" r="4" class="mf"/><circle cx="400" cy="220" r="4" class="mf"/>'
    s += T(260, 44, '100 Ω: 6 V', 't h') + T(388, 145, '200 Ω', 't', 'end') + T(534, 145, '200 Ω', 't', 'start')
    s += L(120, 76, 170, 76, 'al', 'AARROW') + T(145, 94, '60 mA', 'm')
    s += L(412, 68, 412, 94, 'al', 'AARROW') + T(418, 86, '30 mA', 'm', 'start') + L(532, 68, 532, 94, 'al', 'AARROW') + T(538, 86, '30 mA', 'm', 'start')
    s += T(460, 250, 'parallel pair = 100 Ω, so it takes 6 V', 'm')
    s += T(260, 250, 'total 200 Ω → I = 12 / 200 = 60 mA', 'm')
    return raw(s, 640, 262, 'Example 1 as a circuit. The two 200 Ω branches in parallel act as 100 Ω, so the 12 V splits evenly: 6 V across the series resistor and 6 V across the pair. At the junction 60 mA splits into 30 + 30 mA (Kirchhoff\'s current law).')

F['d2-14'] = _drift()
add('d2-14',
    plot([(lambda lf: 1 / math.sqrt(1 + (10 ** lf / 1591.5) ** 2), '', 'a')],
         'Response of the RC low-pass filter in Example 3 (R = 1 kΩ, C = 100 nF). Below the cutoff f_c = 1/(2πRC) = 1.59 kHz signals pass almost untouched; at f_c the amplitude is 1/√2 (−3 dB); far above it falls tenfold per decade of frequency.',
         (1, 6), (0, 1.1), 'frequency', 'output / input amplitude', xticks=[(1, '10 Hz'), (2, '100 Hz'), (3, '1 kHz'), (4, '10 kHz'), (5, '100 kHz'), (6, '1 MHz')],
         pts=[(math.log10(1591.5), 0.707, 'w', 'f_c = 1.59 kHz: 0.71')], vlines=[math.log10(1591.5)]),
    _ex1())

# ---- d2-15 magnetism and induction
def _cyclo():
    s = ''
    cx, cy, r = 300, 140, 95
    for i in range(11):
        for j in range(5):
            if math.hypot(40 + i * 56 - cx, 26 + j * 56 - cy) > r + 16: s += T(40 + i * 56, 30 + j * 56, '×', 'm')
    s += f'<circle cx="{cx}" cy="{cy}" r="{r}" class="al"/>'
    s += f'<circle cx="{cx}" cy="{cy - r}" r="7" class="wf"/>' + T(cx + 12, cy - r - 8, 'proton', 'm', 'start')
    s += L(cx - 6, cy - r, cx - 70, cy - r, 'w', 'ARROW') + T(cx - 74, cy - r - 8, 'v', 't h', 'end')
    s += L(cx, cy - r + 8, cx, cy - r + 58, 'al', 'AARROW') + T(cx + 8, cy - r + 44, 'F = qv × B', 't', 'start')
    s += L(cx, cy, cx + r * 0.707, cy + r * 0.707, 'dash') + T(cx + 34, cy + 44, 'r = mv/qB', 't', 'start')
    s += f'<circle cx="{cx}" cy="{cy}" r="3" class="mf"/>'
    s += T(560, 268, 'B into the page (×)', 'm')
    return raw(s, 640, 280, 'A proton in a uniform field pointing into the page. The magnetic force is always at right angles to the velocity, so it bends the path into a circle without changing the speed. For Example 2 (10⁶ m/s, 0.5 T) the radius is 2.1 cm and one lap takes 0.13 µs, whatever the speed.')

add('d2-15', _cyclo(),
    plot([(lambda t: 62.8 * math.sin(2 * math.pi * 50 * t / 1000), 'EMF', 'a', 25), (lambda t: 62.8 * math.cos(2 * math.pi * 50 * t / 1000), 'flux through coil (scaled)', 'i', 10)],
         'The generator of Example 1 (100 turns, 0.01 m², 0.2 T, 50 Hz). The flux through the coil varies as cos ωt; the EMF is minus its rate of change, so it peaks (62.8 V) when the flux passes through zero, where it changes fastest, and is zero when the flux is at its maximum.',
         (0, 40), (-80, 85), 'time (ms)', 'EMF (V)', pts=[(5, 62.8, 'a', 'peak NBAω = 62.8 V')]))

# ---- d2-16 Maxwell's equations
def _maxpanels():
    s = ''
    def head(x, t1, t2):
        return T(x, 18, t1, 't h') + T(x, 34, t2, 'm')
    # 1 Gauss E
    x = 80; s += head(x, 'Gauss (E)', 'lines start on charges')
    s += f'<circle cx="{x}" cy="120" r="12" class="a"/>' + T(x, 125, '+', 't h')
    for k in range(8):
        a = k * math.pi / 4; s += L(x + 16 * math.cos(a), 120 + 16 * math.sin(a), x + 58 * math.cos(a), 120 + 58 * math.sin(a), 'al', 'AARROW')
    # 2 Gauss B
    x = 240; s += head(x, 'Gauss (B)', 'lines always close')
    s += f'<rect x="{x - 30}" y="112" width="60" height="16" class="b"/>' + T(x - 20, 124, 'N', 'm') + T(x + 20, 124, 'S', 'm')
    for h in (30, 52):
        s += f'<path d="M{x - 30},120 C{x - 30 - h},{120 - h * 1.6} {x + 30 + h},{120 - h * 1.6} {x + 30},120" class="al" fill="none"/>'
        s += f'<path d="M{x - 30},120 C{x - 30 - h},{120 + h * 1.6} {x + 30 + h},{120 + h * 1.6} {x + 30},120" class="al" fill="none"/>'
    # 3 Faraday
    x = 400; s += head(x, 'Faraday', 'changing B → swirling E')
    s += L(x, 175, x, 70, 'w', 'ARROW') + T(x + 8, 76, 'dB/dt', 'm', 'start')
    s += f'<ellipse cx="{x}" cy="125" rx="50" ry="16" class="al"/>' + L(x + 8, 141, x - 8, 141, 'al', 'AARROW') + T(x + 54, 112, 'E', 't h', 'start')
    # 4 Ampere-Maxwell
    x = 560; s += head(x, 'Ampère–Maxwell', 'current or dE/dt → swirling B')
    s += L(x, 175, x, 70, 'w', 'ARROW') + T(x + 8, 76, 'I or dE/dt', 'm', 'start')
    s += f'<ellipse cx="{x}" cy="125" rx="50" ry="16" class="al"/>' + L(x - 8, 141, x + 8, 141, 'al', 'AARROW') + T(x + 54, 112, 'B', 't h', 'start')
    return raw(s, 640, 200, "Maxwell's four equations as pictures. Electric field lines begin and end on charges; magnetic field lines never end; a changing magnetic field is circled by an electric field, and a current or a changing electric field is circled by a magnetic field. The last two feeding each other is what makes light.")

def _dispcur():
    s = L(20, 130, 250, 130, 'ln') + L(390, 130, 620, 130, 'ln')
    s += '<rect x="250" y="60" width="10" height="140" class="b"/><rect x="380" y="60" width="10" height="140" class="b"/>'
    for y in (80, 105, 130, 155, 180): s += L(264, y, 376, y, 'al', 'AARROW')
    s += T(320, 50, 'E growing as charge piles up', 'm')
    s += L(60, 122, 110, 122, 'w', 'ARROW') + T(85, 112, 'I', 't h')
    s += '<ellipse cx="170" cy="130" rx="14" ry="48" class="id"/>' + T(150, 196, 'loop', 'm', 'end')
    s += '<line x1="170" y1="82" x2="170" y2="178" class="w"/>' + T(160, 60, 'flat surface:', 'm', 'end') + T(160, 74, 'current I crosses', 'm', 'end')
    s += '<path d="M170,82 C330,40 360,90 330,130 C360,170 330,220 170,178" class="ln" style="stroke-dasharray:6 4"/>'
    s += T(330, 236, 'bag between the plates: no current crosses,', 'm') + T(330, 250, 'but the changing E flux counts as a current ε₀ dΦ_E/dt = I', 'm')
    return raw(s, 640, 262, 'Why Maxwell needed the displacement current. A loop round the wire bounds two surfaces: a flat one the current pierces, and a bag passing between the capacitor plates that no current crosses. Ampère\'s law must give the same answer for both, so the growing electric field between the plates must count as a current.')

def _emwave():
    x0, x1, y0 = 40, 600, 130
    s = L(x0, y0, x1 + 20, y0, 'ln', 'ARROW') + T(x1 + 10, 66, 'direction of travel →', 'm', 'end')
    E = [(x0 + t, y0 - 70 * math.sin(2 * math.pi * t / 280)) for t in range(0, x1 - x0 + 1, 4)]
    B = [(x0 + t + 0.45 * 40 * math.sin(2 * math.pi * t / 280), y0 + 0.45 * 40 * math.sin(2 * math.pi * t / 280) * 0.9) for t in range(0, x1 - x0 + 1, 4)]
    s += poly(E, 'al') + poly(B, 'w')
    for t in range(0, x1 - x0 + 1, 35):
        s += L(x0 + t, y0, x0 + t, y0 - 70 * math.sin(2 * math.pi * t / 280), 'gr')
    s += T(x0 + 70, 46, 'E (vertical)', 't h') + T(x0 + 210, 176, 'B (horizontal, drawn in perspective)', 'm', 'start')
    s += T(x0 + 420, 30, 'one wavelength λ', 'm') + L(x0 + 350, 38, x0 + 490, 38, 'ln', 'ARROW') + L(x0 + 490, 38, x0 + 350, 38, 'ln', 'ARROW')
    return raw(s, 640, 200, 'An electromagnetic wave. The electric and magnetic fields oscillate in step, at right angles to each other and to the direction of travel, with E = cB. Each changing field regenerates the other, so the wave needs no medium and moves at c = 1/√(μ₀ε₀).')

F['d2-16'] = _maxpanels()
add('d2-16', _dispcur(), _emwave())
