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
