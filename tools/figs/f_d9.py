import math
from dg import *

F = {}
F['d9-1'] = cycle([('Real system', ''), ('Idealise', 'assumptions, free-body diagram'), ('Equations', 'physics laws'), ('Solve', 'by hand or numerically'), ('Check', 'units, limits, experiment')],
                  'The engineering modelling loop. A model is good enough when its predictions match reality within the accuracy you need.', center='good enough?')
F['d9-2'] = flow([('Define the problem', 'requirements, constraints'), ('Generate concepts', 'many options'), ('Evaluate and select', 'decision matrix'), ('Detailed design', 'calculations, CAD'), ('Prototype and test', ''), ('Iterate', 'feed back what you learn')],
                 'The engineering design process. Most of the value is in steps 1–3: solving the right problem with a well-chosen concept.')
F['d9-3'] = compare([('Front view', ['Height and width', 'Usually the most descriptive view']), ('Top view', ['Width and depth', 'Placed above or below the front view']), ('Side view', ['Height and depth', 'Placed beside the front view'])],
                    'Orthographic projection: three 2-D views that together fix every dimension of a 3-D part. CAD models generate these drawings automatically.')
F['d9-4'] = hub('Mechanical engineering', ['Statics and dynamics', 'Strength of materials', 'Thermodynamics', 'Fluid mechanics', 'Heat transfer', 'Machine design'],
                'The core subjects of mechanical engineering; every machine draws on several of them at once.')
F['d9-5'] = raw('''
<line x1="80" y1="150" x2="560" y2="150" class="ln" style="stroke-width:8;stroke:var(--line)"/>
<polygon points="80,156 66,184 94,184" class="b"/><circle cx="560" cy="168" r="12" class="b"/>
<line x1="240" y1="40" x2="240" y2="142" class="w" marker-end="ARROW"/><text x="248" y="60" class="t h">F = 600 N</text>
<line x1="80" y1="240" x2="80" y2="192" class="al" marker-end="AARROW"/><text x="88" y="232" class="t h">R_A = 400 N</text>
<line x1="560" y1="240" x2="560" y2="184" class="al" marker-end="AARROW"/><text x="552" y="232" class="t h" text-anchor="end">R_B = 200 N</text>
<text x="160" y="140" class="m" text-anchor="middle">2 m</text><text x="400" y="140" class="m" text-anchor="middle">4 m</text>
''', 640, 250, 'A free-body diagram of a 6 m beam. Equilibrium: ΣF = 0 gives R_A + R_B = 600 N; taking moments about A gives R_B × 6 = 600 × 2, so R_B = 200 N and R_A = 400 N.')
F['d9-6'] = plot([(lambda e: 200 * e if e < 1.25 else (250 + 80 * (1 - math.exp(-(e - 1.25) / 3)) if e < 14 else 250 + 80 * (1 - math.exp(-(12.75) / 3)) - 6 * (e - 14) ** 2), '', 'a')],
                 'Stress–strain curve for a ductile steel. The straight start is elastic (slope = Young\'s modulus, E ≈ 200 GPa): unload and it springs back. Past the yield point it deforms permanently, hardens to the ultimate strength, then necks and breaks.',
                 (0, 20), (0, 380), 'strain (×10⁻³)', 'stress (MPa)', pts=[(1.25, 250, 'w', 'yield'), (14, 330, 'w', 'ultimate strength')])
F['d9-7'] = compare([('Axial', 'σ = F / A', ['Rods, columns', 'Uniform across the section']), ('Bending', 'σ = M y / I', ['Beams', 'Zero at the neutral axis, highest at the surface']), ('Torsion', 'τ = T r / J', ['Shafts', 'Zero at the centre, highest at the surface'])],
                    'The three basic load cases and their stress formulas. A, I and J measure how much material resists each one and where it sits.')
F['d9-8'] = compare([('Gears', ['Change speed and torque', 'Ratio = teeth out / teeth in']), ('Bearings', ['Support rotating shafts', 'Ball, roller, plain']), ('Linkages', ['Convert motion type', 'Four-bar, slider-crank']), ('Fasteners', ['Join parts', 'Bolts, rivets, welds'])],
                    'Machine elements: the standard parts from which mechanisms are built.')
F['d9-9'] = plot([(lambda tc: (1 - (tc + 273) / 873) * 100, 'Carnot limit, hot side 600 °C', 'a', 200)],
                 'No heat engine can beat the Carnot efficiency 1 − T_cold / T_hot (in kelvin). With steam at 600 °C and cooling water at 25 °C the limit is 66%; real power plants reach about 40–45%.',
                 (0, 500), (0, 100), 'cold-side temperature (°C)', 'maximum efficiency (%)', pts=[(25, 65.9, 'w', '25 °C: 66%')])
F['d9-10'] = compare([('Conduction', 'through solids', ['q = −k A dT/dx', 'Metals conduct well, foams poorly']), ('Convection', 'by moving fluid', ['q = h A ΔT', 'Fans and pumps raise h']), ('Radiation', 'by light / infrared', ['q = ε σ A T⁴', 'Dominant at high temperatures'])],
                     'The three modes of heat transfer. Real designs usually involve all three in series, like resistors in a circuit.')
F['d9-11'] = plot([(lambda q: 40 - 0.004 * q * q, 'pump curve', 'a', 70), (lambda q: 10 + 0.003 * q * q, 'system curve', 'w', 85)],
                  'A pump delivers less pressure (head) as flow rises; the piping needs more head as flow rises. The system runs where the two curves cross, the operating point.',
                  (0, 100), (0, 45), 'flow rate (L/min)', 'head (m)', pts=[(65.5, 22.9, 'm', 'operating point')])
F['d9-12'] = bars([('Steel', 200), ('Titanium', 110), ('Aluminium', 70), ('Glass', 70), ('Carbon fibre (along fibres)', 150), ('Nylon', 3), ('Rubber', 0.05)],
                  "Young's modulus (stiffness) in GPa. Material selection weighs stiffness, strength, density, cost and environment together, often with Ashby charts.", unit=' GPa')
F['d9-13'] = compare([('Steel', ['Iron + carbon', 'Heat treatment tunes hardness vs toughness', 'Alloy elements add corrosion resistance']), ('Aluminium alloys', ['One third the density of steel', 'Precipitation hardening', 'Aircraft, cans']), ('Fibre composites', ['Strong fibres in a resin matrix', 'Very stiff and light along the fibres', 'Weak across them'])],
                     'Metallurgy controls a metal\'s microstructure; composites combine materials so each covers the other\'s weakness.')
F['d9-14'] = compare([('Ohm\'s law', ['V = I R', '12 V across 4 Ω → 3 A']), ('Kirchhoff\'s current law', ['Currents into a node = currents out', 'Charge is conserved']), ('Kirchhoff\'s voltage law', ['Voltages round a loop sum to zero', 'Energy is conserved']), ('Power', ['P = V I = I² R', 'Sets component ratings'])],
                     'Four rules that solve most DC circuits.')
F['d9-15'] = plot([(lambda f: 40 - 20 * math.log10(math.sqrt(1 + (10 ** f / 1e4) ** 2)), 'gain', 'a', 5.2)],
                  'Frequency response of an amplifier with gain 100 (40 dB) and a 10 kHz bandwidth. Above the corner frequency the gain falls at 20 dB per decade. Gain × bandwidth is roughly constant for an op-amp.',
                  (1, 7), (-10, 50), 'frequency', 'gain (dB)', xticks=[(k, ['10 Hz', '100 Hz', '1 kHz', '10 kHz', '100 kHz', '1 MHz', '10 MHz'][k - 1]) for k in range(1, 8)], vlines=[(4, '−3 dB corner')])
F['d9-16'] = grid(['0 0', '0 1', '1 0', '1 1'], ['AND', 'OR', 'XOR', 'NAND'], [['0', '0', '0', '1'], ['0', '1', '1', '1'], ['0', '1', '1', '1'], ['1', '1', '0', '0']],
                  'Truth tables for the basic logic gates (inputs A B). NAND alone can build any other gate, and XOR is the heart of binary addition.', corner='A B')
F['d9-17'] = flow([('Read sensors', 'ADC, digital pins, I²C'), ('Process', 'filter, decide, control law'), ('Drive outputs', 'PWM, GPIO, communication'), ('Wait', 'timer or interrupt'), ('Repeat', 'loop forever')],
                  'The structure of almost every embedded program: an endless loop, often driven by timers and interrupts.')
F['d9-18'] = flow([('Schematic', 'what connects to what'), ('Footprints', 'physical pads per part'), ('Layout', 'place parts, route copper'), ('Design rule check', 'clearances, widths'), ('Gerbers', 'files for the factory'), ('Assemble and test', '')],
                  'From circuit idea to manufactured board.')
F['d9-19'] = flow([('Physical quantity', 'temperature, force, light'), ('Sensor', 'e.g. thermistor → resistance'), ('Signal conditioning', 'bridge, amplify, filter'), ('ADC', 'analog → digital'), ('Microcontroller', 'calibrate → engineering units')],
                  'The measurement chain. Noise and error can creep in at every stage, so condition the signal before you digitise it.')
F['d9-20'] = grid(['Brushed DC', 'Brushless DC', 'Stepper', 'Servo (hobby)'], ['Control', 'Good for'],
                  [['voltage / PWM', 'cheap, simple drives'], ['electronic commutation (ESC)', 'drones, efficient high speed'], ['step pulses, open loop', '3-D printers, precise positioning'], ['position command (PWM)', 'small angles, robots']],
                  'Common electric motors. A driver (H-bridge, ESC, stepper driver) always sits between the microcontroller and the motor.')
F['d9-24'] = flow([('Start + goal', ''), ('Configuration space', 'every possible robot pose'), ('Planner', 'A*, RRT: collision-free path'), ('Trajectory', 'add timing and speed limits'), ('Controller', 'track it using the dynamics')],
                  'Motion planning: find a path in configuration space, then turn it into a trajectory the motors can follow.')
F['d9-25'] = flow([('CAD model', ''), ('CAM', 'choose tools, toolpaths, speeds'), ('G-code', 'machine instructions'), ('CNC machine', 'cuts the part'), ('Inspect', 'measure against tolerances')],
                  'Computer-aided manufacturing turns geometry into machine motion.')
F['d9-26'] = flow([('CAD', 'design the part'), ('Export STL / 3MF', 'triangle mesh'), ('Slicer', 'layers, infill, supports → G-code'), ('Print', 'layer by layer'), ('Post-process', 'remove supports, finish')],
                  'The 3-D printing workflow. Orientation in the slicer matters: parts are weakest between layers.')
F['d9-27'] = cycle([('Sensors', 'measure'), ('Controller', 'compute'), ('Actuators', 'act'), ('Mechanism', 'moves')],
                   'Mechatronics integrates mechanics, electronics and software into one feedback loop.', center='closed loop')
F['d9-28'] = plot([(lambda c: 4.2 - 0.25 * c - 0.6 * math.exp(-(1 - c) * 30) if c < 1 else None, 'Li-ion discharge', 'a', 0.5)],
                  'Discharge curve of a lithium-ion cell: a long flat plateau, then a steep drop near empty. That flat region makes voltage a poor fuel gauge; battery systems count charge (coulomb counting) instead.',
                  (0, 1), (2.8, 4.4), 'fraction of capacity used', 'cell voltage (V)', hlines=[(3.0, 'cut-off')])
F['d9-29'] = plot([(lambda t: 3 * math.exp(-t / 0.6) + 0.5 + (0.08 * (t - 6) ** 2 if t > 6 else 0), 'failure rate', 'a', 4.5)],
                  'The bathtub curve. Early failures (manufacturing defects) fall off, then a long period of low random failures, then wear-out. Burn-in testing removes the first phase; maintenance delays the last.',
                  (0, 10), (0, 4), 'age', 'failure rate', xticks=[], yticks=[], notes=[(0.4, 3.4, 'infant mortality'), (3.2, 0.8, 'useful life'), (8.2, 2.3, 'wear-out')])


# ======================================================================= extra figures
def _arr(x1, y1, x2, y2, cls='ln', head=9):
    """Line with a filled triangular head whose colour matches the line class (ln, al, w)."""
    fc = {'ln': 'mf', 'al': 'af', 'w': 'wf'}[cls]
    a = math.atan2(y2 - y1, x2 - x1); c, s = math.cos(a), math.sin(a)
    bx, by = x2 - head * c, y2 - head * s
    p = f'{x2:.1f},{y2:.1f} {bx - head * 0.45 * s:.1f},{by + head * 0.45 * c:.1f} {bx + head * 0.45 * s:.1f},{by - head * 0.45 * c:.1f}'
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" class="{cls}"/><polygon points="{p}" class="{fc}"/>'


def _t(x, y, s, cls='t', anchor='start'):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}">{s}</text>'


def _poly(pts, cls='b', close=True):
    tag = 'polygon' if close else 'polyline'
    return f'<{tag} points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" class="{cls}"/>'


def _ln(x1, y1, x2, y2, cls='ln'):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}"/>'


# ---- d9-3: real orthographic projection of an L-bracket (replaces the generic comparison)
def _ortho():
    s = 2.0; b = ''
    fx, fy = 70, 300                     # front view origin (x right, y up)
    F_ = lambda x, y: (fx + x * s, fy - y * s)
    b += _poly([F_(0, 0), F_(60, 0), F_(60, 10), F_(10, 10), F_(10, 50), F_(0, 50)], 'b')
    for xx in (32, 44): b += _ln(*F_(xx, 0), *F_(xx, 10), 'dash')
    b += _ln(*F_(38, -4), *F_(38, 14), 'gr')
    tx, ty = 70, 150                     # top view: x right, z up (front face z=0 at bottom)
    T = lambda x, z: (tx + x * s, ty - z * s)
    b += _poly([T(0, 0), T(60, 0), T(60, 40), T(0, 40)], 'b') + _ln(*T(10, 0), *T(10, 40), 'ln')
    cx, cy = T(38, 20); b += f'<circle cx="{cx}" cy="{cy}" r="{6 * s}" class="b"/>' + _ln(cx - 18, cy, cx + 18, cy, 'gr') + _ln(cx, cy - 18, cx, cy + 18, 'gr')
    sx, sy = 260, 300                    # right side view: z right (front face nearest front view), y up
    S = lambda z, y: (sx + z * s, sy - y * s)
    b += _poly([S(0, 0), S(40, 0), S(40, 50), S(0, 50)], 'b') + _ln(*S(0, 10), *S(40, 10), 'ln')
    for zz in (14, 26): b += _ln(*S(zz, 0), *S(zz, 10), 'dash')
    for xx in (0, 10, 60): b += _ln(*F_(xx, 52), *T(xx, -2), 'gr')
    for yy in (0, 10, 50): b += _ln(*F_(62, yy), *S(-2, yy), 'gr')
    b += _t(130, 324, 'FRONT', 'm', 'middle') + _t(130, 174, 'TOP', 'm', 'middle') + _t(300, 324, 'RIGHT SIDE', 'm', 'middle')
    c30 = math.cos(math.pi / 6); k = 1.55; ox, oy = 430, 235
    I = lambda x, y, z: (ox + (x + z) * c30 * k, oy + (x - z) * 0.5 * k - y * k)
    faces = [[(10, 10, 0), (60, 10, 0), (60, 10, 40), (10, 10, 40)],
             [(10, 10, 0), (10, 50, 0), (10, 50, 40), (10, 10, 40)],
             [(60, 0, 0), (60, 10, 0), (60, 10, 40), (60, 0, 40)],
             [(0, 50, 0), (10, 50, 0), (10, 50, 40), (0, 50, 40)],
             [(0, 0, 0), (60, 0, 0), (60, 10, 0), (10, 10, 0), (10, 50, 0), (0, 50, 0)]]
    for i, f in enumerate(faces):
        b += _poly([I(*p) for p in f], 'a' if i == 4 else 'b')
        if i == 0:
            b += _poly([I(38 + 6 * math.cos(t / 20 * math.pi), 10, 20 + 6 * math.sin(t / 20 * math.pi)) for t in range(40)], 'ln')
    b += _t(520, 324, 'isometric view, for context', 'm', 'middle')
    return raw(b, 640, 335, 'Third-angle orthographic projection of an L-bracket with a drilled hole: the top view sits above the front view and the right side view to its right, aligned by projection lines. Each view shows two of the three dimensions; the hole is a circle from above and dashed hidden lines in the other two views.')


F['d9-3'] = _ortho()


# ---- d9-5: ladder free-body diagram and roof truss
def _ladder():
    th = math.radians(51.3); L = 250; x0, y0 = 90, 280
    xt, yt = x0 + L * math.cos(th), y0 - L * math.sin(th)
    xm, ym = (x0 + xt) / 2, (y0 + yt) / 2
    b = _ln(30, y0, 300, y0, 'ln') + _ln(xt + 4, 20, xt + 4, y0, 'ln')
    b += ''.join(_ln(x, y0, x - 8, y0 + 8, 'gr') for x in range(40, 300, 12))
    b += ''.join(_ln(xt + 4, y, xt + 12, y - 8, 'gr') for y in range(32, y0, 12))
    nx, ny = 4 * math.sin(th), 4 * math.cos(th)
    b += _poly([(x0 - nx, y0 - ny), (xt - nx, yt - ny), (xt + nx, yt + ny), (x0 + nx, y0 + ny)], 'b')
    b += _arr(xm, ym, xm, ym + 70, 'w') + _t(xm + 6, ym + 64, 'W', 't h')
    b += _arr(xt, yt, xt - 70, yt, 'al') + _t(xt - 74, yt - 8, 'N_w = W / (2 tan θ)', 't h', 'end')
    b += _arr(x0, y0, x0, y0 - 70, 'al') + _t(x0 - 8, y0 - 60, 'N_f = W', 't h', 'end')
    b += _arr(x0 - 50, y0 + 16, x0 - 4, y0 + 16, 'al') + _t(x0 - 50, y0 + 36, 'friction F ≤ μN_f', 't h')
    b += f'<path d="M{x0 + 40},{y0} A40,40 0 0 0 {x0 + 40 * math.cos(th):.1f},{y0 - 40 * math.sin(th):.1f}" class="ln"/>' + _t(x0 + 46, y0 - 14, 'θ', 't h')
    b += _t(xt - 8, 16, 'smooth wall', 'm', 'end')
    lines = ['ΣF_y = 0:  N_f = W', 'ΣF_x = 0:  F = N_w', 'ΣM about the foot:', '   N_w L sin θ = W (L/2) cos θ', 'No slip needs F ≤ μW:', '   tan θ ≥ 1 / (2μ)', 'μ = 0.4  →  θ ≥ 51°']
    b += ''.join(_t(395, 70 + 26 * i, l, 't h' if i == 6 else 't') for i, l in enumerate(lines))
    return raw(b, 640, 310, 'Free-body diagram of the ladder at its critical angle. Taking moments about the foot removes N_f and F at once; length and weight then cancel, so only the friction coefficient sets the smallest safe angle.')


def _truss():
    x1, x2, y = 190, 450, 300; xa, ya = 320, y - 130 * math.sqrt(3)
    b = _ln(x1, y, xa, ya, 'w') + _ln(x2, y, xa, ya, 'w') + _ln(x1, y, x2, y, 'al')
    for x, yy in ((x1, y), (x2, y), (xa, ya)): b += f'<circle cx="{x}" cy="{yy:.1f}" r="5" class="b"/>'
    b += _poly([(x1, y + 5), (x1 - 13, y + 26), (x1 + 13, y + 26)], 'b') + f'<circle cx="{x2}" cy="{y + 14}" r="9" class="b"/>' + _ln(x2 - 20, y + 24, x2 + 20, y + 24, 'ln')
    b += _arr(xa, ya - 70, xa, ya - 7, 'ln') + _t(xa + 8, ya - 52, '10 kN', 't h')
    b += _arr(x1 - 40, y + 70, x1 - 40, y + 20, 'ln') + _t(x1 - 48, y + 64, '5 kN', 't h', 'end')
    b += _arr(x2 + 40, y + 70, x2 + 40, y + 20, 'ln') + _t(x2 + 48, y + 64, '5 kN', 't h')
    b += _t((x1 + xa) / 2 - 14, (y + ya) / 2, '5.77 kN', 't h', 'end') + _t((x1 + xa) / 2 - 14, (y + ya) / 2 + 16, 'compression', 'm', 'end')
    b += _t((x2 + xa) / 2 + 14, (y + ya) / 2, '5.77 kN', 't h') + _t((x2 + xa) / 2 + 14, (y + ya) / 2 + 16, 'compression', 'm')
    b += _t(320, y + 20, '2.89 kN tension', 't h', 'middle')
    b += _t(320, y + 86, 'apex: 2F sin 60° = 10 kN   ·   support joint: tie = 5.77 cos 60° = 2.89 kN', 'm', 'middle')
    return raw(b, 640, 395, 'The equilateral roof truss solved by the method of joints. The sloping members (orange) are in compression; the bottom tie (blue) holds the feet together in tension. 3 members + 3 reactions = 2 × 3 joints, so statics alone is enough.')


F['d9-5'] = [F['d9-5'], _ladder(), _truss()]


# ---- d9-6: bending stress profiles of the plank, and torsion in solid vs hollow shafts
def _plank():
    b = ''; k = 0.8; sc = 1.1   # mm -> px for the section; px per MPa
    def sect(cx, cy, w, h, sig, I, dl, title):
        s = f'<rect x="{cx - w * k / 2:.1f}" y="{cy - h * k / 2:.1f}" width="{w * k:.1f}" height="{h * k:.1f}" class="a"/>'
        px = cx + w * k / 2 + 24 + sig * sc; top, bot = cy - h * k / 2, cy + h * k / 2
        s += _ln(cx - w * k / 2 - 10, cy, px + sig * sc + 10, cy, 'dash')
        s += _ln(px, top - 6, px, bot + 6, 'ln')
        s += _poly([(px, cy), (px + sig * sc, top), (px, top)], 'ar') + _ln(px, top, px + sig * sc, top, 'w') + _ln(px, cy, px + sig * sc, top, 'w')
        s += _poly([(px, cy), (px - sig * sc, bot), (px, bot)], 'ar') + _ln(px, bot, px - sig * sc, bot, 'al') + _ln(px, cy, px - sig * sc, bot, 'al')
        s += _t(px, top - 10, f'{sig} MPa compression', 'm', 'middle') + _t(px, bot + 20, f'{sig} MPa tension', 'm', 'middle')
        s += _t(cx - w * k / 2, 30, title, 't h') + _t(cx - w * k / 2, 290, f'I = {I} × 10⁶ mm⁴', 't') + _t(cx - w * k / 2, 308, f'mid-span sag δ = {dl} mm', 't h')
        return s
    b += sect(60, 150, 50, 200, 15, '33.3', 20, 'On edge (200 mm deep)')
    b += sect(330, 150, 200, 50, 60, '2.08', 320, 'Flat (50 mm deep)')
    return raw(b, 640, 320, 'Bending stress across the 50 × 200 mm joist under the same 5 kN·m moment, compression above the neutral axis (dashed) and tension below. Stress grows linearly with distance from that axis, σ = My/I. On edge the peak is 15 MPa; laid flat the section works four times harder (60 MPa) and sags sixteen times more.')


F['d9-6'] = [F['d9-6'], _plank(),
             plot([(lambda r: 500000 * r / 251000 if r <= 20 else None, '', 'a'), (lambda r: 500000 * r / 172000 if 15 <= r <= 20 else None, '', 'w')],
                  'Shear stress in the two shafts carrying 500 N·m, τ = Tr/J. Stress rises linearly from the axis, so the solid shaft\'s core (r < 15 mm) is lightly loaded. The tube drops that core: 44% of the material, 68% of the torsional stiffness, and a peak of 58 MPa instead of 40 MPa.',
                  (0, 21), (0, 65), 'radius r (mm)', 'shear stress τ (MPa)', pts=[(20, 39.8, 'a', '39.8 MPa'), (20, 58.1, 'w', '58.2 MPa')], vlines=[(15, 'tube bore')], notes=[(5, 17, 'solid 40 mm shaft'), (15.4, 54, 'tube 40/30 mm')])]

# ---- d9-7: Goodman diagram and Paris-law crack growth
_KP = 1e-11 * 100 ** 3 * math.pi ** 1.5
F['d9-7'] = [F['d9-7'],
             plot([(lambda m: 200 * (1 - m / 600), '', 'w'), (lambda m: 150 * (1 - m / 450), '', 'a')],
                  'Goodman diagram for Example 2 (S_u = 600 MPa, S_e = 200 MPa). Combinations of mean and alternating stress below the orange line survive indefinitely. The working point (150, 100) sits on the line shrunk by n = 1.33: the steady 150 MPa of tension eats a third of the margin that pure cycling would leave.',
                  (0, 650), (0, 230), 'mean stress σ_m (MPa)', 'alternating stress σ_a (MPa)', pts=[(150, 100, 'a', 'working point (150, 100)'), (600, 0, 'w', 'S_u = 600'), (0, 200, 'w', 'S_e = 200')],
                  notes=[(330, 150, 'Goodman line: σ_a/S_e + σ_m/S_u = 1'), (30, 55, 'design line, n = 1.33')]),
             plot([(lambda x: 1000 / (31.623 - x * 1e5 * _KP / 2) ** 2, '', 'a')],
                  'Crack length versus cycles from the Paris law in Example 3 (Δσ = 100 MPa, m = 3). The crack crawls while it is small and races at the end: growing from 1 to 2 mm uses over 40% of the 780,000-cycle life.',
                  (0, 8.5), (0, 11), 'cycles N (× 10⁵)', 'crack length a (mm)', pts=[(3.3, 2.0, 'a'), (7.76, 10, 'w', 'critical 10 mm at 776,000')], notes=[(3.3, 0.9, '2 mm after 330,000 cycles', 'middle')])]


# ---- d9-8: bearing life cube law and a four-bar linkage
def _fourbar():
    A, D = (100, 250), (400, 250); a, b, c = 80, 280, 200
    th = math.radians(70); B = (A[0] + a * math.cos(th), A[1] - a * math.sin(th))
    dx, dy = D[0] - B[0], D[1] - B[1]; d = math.hypot(dx, dy)
    x = (b * b - c * c + d * d) / (2 * d); h = math.sqrt(b * b - x * x)
    C = (B[0] + x * dx / d + h * dy / d, B[1] + x * dy / d - h * dx / d)
    s = f'<circle cx="{A[0]}" cy="{A[1]}" r="{a}" class="dash" style="fill:none"/>'
    s += _ln(*A, *D, 'ln') + ''.join(_ln(xx, 256, xx - 8, 264, 'gr') for xx in range(90, 415, 12))
    s += f'<line x1="{A[0]}" y1="{A[1]}" x2="{B[0]:.1f}" y2="{B[1]:.1f}" class="w"/>'
    s += _ln(*B, *C, 'al') + _ln(*D, *C, 'al')
    for P in (A, B, C, D): s += f'<circle cx="{P[0]:.1f}" cy="{P[1]:.1f}" r="5" class="b"/>'
    s += _t(A[0] - 6, A[1] + 22, 'A', 't h', 'middle') + _t(D[0], D[1] + 22, 'D', 't h', 'middle')
    s += _t(B[0] - 10, B[1] - 6, 'B', 't h', 'end') + _t(C[0] + 10, C[1] - 6, 'C', 't h')
    s += _t((A[0] + B[0]) / 2 + 8, (A[1] + B[1]) / 2 + 20, 'crank 80', 'm') + _t((B[0] + C[0]) / 2, (B[1] + C[1]) / 2 - 10, 'coupler 280', 'm', 'middle')
    s += _t((C[0] + D[0]) / 2 + 10, (C[1] + D[1]) / 2, 'rocker 200', 'm') + _t(260, 282, 'ground (fixed link) 300', 'm', 'middle')
    s += _t(480, 60, 'n = 4 links, j₁ = 4 pins', 't') + _t(480, 84, 'F = 3(4 − 1) − 2 × 4 = 1', 't h')
    s += _t(480, 200, 'Grashof:', 't') + _t(480, 220, '80 + 300 ≤ 280 + 200', 't') + _t(480, 240, '→ the crank turns fully', 'm')
    s += _t(480, 290, 'one motor at A drives', 'm') + _t(480, 306, 'the whole mechanism', 'm')
    return raw(s, 640, 340, 'A four-bar linkage. The crank (orange) spins fully round its dashed circle while the rocker swings back and forth; Grübler\'s count gives one degree of freedom, so a single motor fixes every link\'s position.')


F['d9-8'] = [F['d9-8'], _fourbar(),
             plot([(lambda P: (10 / P) ** 3 * 1e3 / (1500 * 60), '', 'a')],
                  'Rated life of the ball bearing in Example 3 (C = 10 kN, 1500 rpm), L₁₀ = (C/P)³. Doubling the load from 1 to 2 kN cuts life eightfold, from 11,100 to 1,390 hours. Bearings are sized by this steep curve, not by whether they can merely carry the load.',
                  (0.5, 5), (0.05, 100), 'bearing load P (kN)', 'L₁₀ life (thousand hours, log scale)', logy=True, yticks=[0.1, 1, 10, 100],
                  pts=[(1, 11.1, 'a', '1 kN: 11,100 h'), (2, 1.389, 'w', '2 kN: 1,390 h')])]

# ---- d9-9: energy flow through a power plant, and heat-pump COP limit
def _band(pts, cls='ar'):
    return _poly(pts, cls)


def _plant():
    k = 0.04  # px per MW
    b = '<rect x="200" y="10" width="240" height="44" rx="7" class="b"/>' + _t(320, 37, 'Furnace / reactor: heat in 2500 MW', 't h', 'middle')
    w_in, w_out, w_rej = 2500 * k, 1000 * k, 1500 * k
    b += _band([(320 - w_in / 2, 54), (320 + w_in / 2, 54), (320 + w_in / 2, 120), (320 - w_in / 2, 120)])
    b += '<rect x="230" y="120" width="180" height="50" rx="7" class="a"/>' + _t(320, 142, 'Steam cycle', 't h', 'middle') + _t(320, 158, 'efficiency 40%', 'm', 'middle')
    # work branch to the right
    b += _band([(410, 125), (500, 125), (500, 125 + w_out), (410, 125 + w_out)], 'ar') + _arr(500, 145, 530, 145, 'al')
    b += _t(538, 141, 'Electricity', 't h') + _t(538, 157, '1000 MW', 't')
    # rejected heat branch down
    b += _poly([(320 - w_rej / 2, 170), (320 + w_rej / 2, 170), (320 + w_rej / 2, 230), (320 - w_rej / 2, 230)], 'ar')
    b += '<rect x="190" y="230" width="260" height="58" rx="7" class="b"/>' + _t(320, 252, 'Condenser → river: 1500 MW', 't h', 'middle')
    b += _t(320, 270, '36 tonnes of water per second, warmed 10 K', 'm', 'middle')
    b += _t(20, 100, 'band widths are', 'm') + _t(20, 116, 'proportional to power', 'm')
    b += _t(20, 190, 'Carnot: at least T_C/T_H', 'm') + _t(20, 206, 'of the heat must leave', 'm') + _t(20, 222, 'to the cold side', 'm')
    return raw(b, 640, 295, 'Energy flows through the 1000 MW power station of Example 2. Only 40% of the heat becomes electricity; the other 1500 MW must go to the cold side, which is why the plant needs a river of cooling water. No design can shrink the lower band below the Carnot share.')


F['d9-9'] = [F['d9-9'],
             plot([(lambda x: 294 / (21 - x), '', 'a')],
                  'The best possible heating COP, T_H / (T_H − T_C), for a house at 21 °C. At 0 °C outside the limit is 14; real heat pumps reach about 3–4 because their coils need extra temperature differences. As the outdoor air gets colder the gap widens and the limit falls, which is why heat pumps struggle in severe cold.',
                  (-20, 15), (0, 40), 'outdoor temperature (°C)', 'coefficient of performance', pts=[(0, 14, 'a'), (-20, 7.17, 'a')], notes=[(1, 10, 'ideal 14 at 0 °C'), (-19.3, 12, 'ideal 7.2 at −20 °C'), (-9, 26, 'ideal (Carnot) limit, 21 °C indoors')],
                  hlines=[(3.5, 'real heat pumps ≈ 3–4')]), _plant()]


# ---- d9-10: temperature profile through a window, and the critical insulation radius
def _window():
    Y = lambda T: 250 - T * 10
    b = '<rect x="160" y="40" width="120" height="215" class="ar"/><rect x="300" y="40" width="120" height="215" class="ar"/>'
    b += '<rect x="280" y="30" width="20" height="230" class="a"/>'
    pts = [(40, Y(20)), (160, Y(20))]
    for i in range(1, 21):
        u = i / 20; pts.append((160 + 120 * u, Y(20 - 14.7 * (1 - (1 - u) ** 2))))
    pts += [(300, Y(4.7))]
    for i in range(1, 21):
        u = i / 20; pts.append((300 + 120 * u, Y(4.7 * (1 - u) ** 2)))
    pts += [(600, Y(0))]
    b += _poly(pts, 'w', close=False)
    b += _ln(40, Y(0), 600, Y(0), 'gr') + _ln(40, Y(20), 600, Y(20), 'gr')
    b += _t(36, Y(20) + 4, '20 °C', 'm', 'end') + _t(36, Y(0) + 4, '0 °C', 'm', 'end')
    b += _t(100, Y(20) - 10, 'room air', 'm', 'middle') + _t(520, Y(0) - 10, 'outside air', 'm', 'middle')
    b += _t(220, 30, 'inside air film', 'm', 'middle') + _t(360, 30, 'outside film', 'm', 'middle') + _t(290, 22, 'glass', 'm', 'middle')
    b += _t(150, 140, '14.7 K drop', 't h', 'end') + _t(150, 156, 'R = 0.125 K/W', 'm', 'end')
    b += _t(290, 290, '0.6 K across the glass (R = 0.005)', 't', 'middle')
    b += _t(430, 205, '4.7 K drop', 't h') + _t(430, 221, 'R = 0.04 K/W', 'm')
    return raw(b, 640, 300, 'Temperature through a 1 m² single-glazed window with 20 K across it (glass drawn much thicker than 4 mm). Like voltage across resistors in series, the temperature falls where the resistance is: almost all of it across the two still-air films, almost none across the glass itself.')


def _qins(r):
    r1 = 0.005; k = 0.2; h = 10; rr = r / 1000
    return 1 / (math.log(rr / r1) / (2 * math.pi * k) + 1 / (2 * math.pi * rr * h))


F['d9-10'] = [F['d9-10'], _window(),
              plot([(_qins, '', 'a')],
                   'Heat loss per metre of a 5 mm-radius wire per kelvin of temperature difference, as plastic insulation (k = 0.2 W/m·K) is added in still air (h = 10 W/m²·K). Loss first rises, because the growing surface sheds heat faster than the thin layer resists it, and peaks at the critical radius r_c = k/h = 20 mm.',
                   (5, 80), (0.25, 0.6), 'outer radius of insulation (mm)', 'heat loss (W per m per K)', pts=[(5, _qins(5), 'm', 'bare wire'), (20, _qins(20), 'w', 'critical radius 20 mm')])]


# ---- d9-11: pump slowed by 20%, and laminar vs turbulent velocity profiles
F['d9-11'] = [F['d9-11'],
              plot([(lambda q: 40 - 0.0375 * q * q, '', 'a'), (lambda q: 25.6 - 0.0375 * q * q, '', 'm'),
                    (lambda q: 0.0625 * q * q, '', 'w')],
                   'Example 2 on a chart. The closed loop has no static lift, so its curve passes through the origin. Slowing the pump to 80% moves the operating point down that curve from A (20 L/s, 25 m) to B (16 L/s, 16 m); power ∝ QH falls to 0.8³ = 51%, from 7 kW to 3.6 kW.',
                   (0, 30), (0, 45), 'flow Q (L/s)', 'head H (m)', pts=[(20, 25, 'a'), (16, 16, 'm')],
                   notes=[(20.3, 27, 'A', 'start'), (15.3, 18, 'B', 'end'), (24, 22, 'pump at 1450 rpm'), (2, 21, 'pump at 1160 rpm'), (16.5, 38, 'closed-loop system curve')])]


def _profiles():
    b = ''
    for i, (x0, name, f, um, note) in enumerate([(60, 'Laminar (Re &lt; 2300)', lambda y: 1 - y * y, 120, 'parabola: centre speed = 2 × mean'),
                                                 (370, 'Turbulent (Re &gt; 4000)', lambda y: (1 - abs(y)) ** (1 / 7), 73.4, 'flat core, steep near the wall')]):
        top, bot = 70, 230; R = (bot - top) / 2; yc = (top + bot) / 2
        b += _ln(x0 - 20, top, x0 + 220, top, 'ln') + _ln(x0 - 20, bot, x0 + 220, bot, 'ln')
        b += ''.join(_ln(xx, top, xx + 8, top - 8, 'gr') + _ln(xx, bot, xx + 8, bot + 8, 'gr') for xx in range(x0 - 20, x0 + 220, 12))
        b += _ln(x0, top, x0, bot, 'dash')
        pts = [(x0 + um * f((y - yc) / R), y) for y in [top + (bot - top) * k / 60 for k in range(61)]]
        b += _poly(pts, 'al', close=False)
        for k in range(1, 8):
            y = top + (bot - top) * k / 8; u = um * f((y - yc) / R)
            if u > 10: b += _arr(x0, y, x0 + u, y, 'ln', head=6)
        b += _ln(x0 + 60, top + 4, x0 + 60, bot - 4, 'dash')
        b += _t(x0 + 64, bot - 8, 'mean', 'm')
        b += _t(x0 + 90, 40, name, 't h', 'middle') + _t(x0 + 90, 262, note, 'm', 'middle')
    return raw(b, 640, 275, 'Velocity across a pipe at the same mean speed. Laminar flow is a smooth parabola; in turbulent flow eddies mix fast fluid toward the walls, flattening the core and concentrating shear (and friction) in a thin layer at the wall.')


F['d9-11'] = F['d9-11'][:1] + [_profiles()] + F['d9-11'][1:]


# ---- d9-12: Ashby chart with the lesson's four materials and index lines
_AM = [('steel', 7.8, 210), ('aluminium', 2.7, 70), ('CFRP', 1.6, 70), ('spruce', 0.45, 10)]
L1 = lambda r: math.log10(r) + 1   # shifted log axis so x never crosses zero
F['d9-12'] = [F['d9-12'],
              plot([(lambda x: 43.8 * 10 ** (x - 1), '', 'm'), (lambda x: (7.03 * 10 ** (x - 1)) ** 2, '', 'w')],
                   'A small Ashby chart of the four materials in Example 1 (both axes logarithmic). Lines of constant index are straight: slope 1 for a tie (E/ρ), slope 2 for a beam (E^½/ρ). Materials above a line beat it. Nothing lies above the steep beam line through spruce, so spruce wins for beams, while CFRP sits on the best tie line.',
                   (L1(0.3), L1(10)), (3, 1000), 'density ρ (Mg/m³, log scale)', "Young's modulus E (GPa, log scale)", logy=True, yticks=[10, 100],
                   xticks=[(L1(v), f'{v:g}') for v in (0.3, 0.5, 1, 2, 5, 10)],
                   pts=[(L1(r), e, 'a') for n, r, e in _AM],
                   notes=[(L1(0.48), 7.5, 'spruce'), (L1(1.5), 50, 'CFRP'), (L1(2.6), 50, 'aluminium'), (L1(7.5), 150, 'steel', 'end'),
                          (L1(4), 95, 'tie line: E/ρ = 43.8'), (L1(0.32), 70, 'beam line: E^½/ρ = 7.03')])]

# ---- d9-13: steel corner of the Fe–C phase diagram with the lever rule, and composite stiffness vs fibre fraction
F['d9-13'] = [F['d9-13'],
              plot([(lambda x: 912 - 185 * x / 0.76 if x <= 0.76 else None, '', 'a'), (lambda x: 727 + 421 * (x - 0.76) / 1.34 if x >= 0.76 else None, '', 'a'),
                    (lambda x: 727 if 0.02 <= x else None, '', 'm')],
                   'The steel corner of the iron–carbon phase diagram (simplified, straight phase boundaries). Just above 727 °C a 0.4% carbon steel is ferrite (0.02% C) plus austenite (0.76% C). The lever rule gives (0.4 − 0.02)/(0.76 − 0.02) = 51% austenite, which becomes pearlite on cooling.',
                   (0, 2.2), (550, 1200), 'carbon content (wt %)', 'temperature (°C)',
                   pts=[(0.02, 740, 'm'), (0.76, 740, 'm'), (0.4, 740, 'w')], vlines=[(0.4, '0.4% steel')],
                   notes=[(0.75, 1050, 'austenite γ (FCC)'), (0.15, 790, 'α + γ'), (1.5, 790, 'γ + cementite'), (0.06, 640, 'ferrite + pearlite'),
                          (1.05, 640, 'pearlite + cementite'), (1.4, 712, '727 °C eutectoid', 'start'), (0.76, 680, '0.76%', 'middle')]),
              plot([(lambda v: v * 230 + (1 - v) * 3.5, 'along fibres (parallel springs)', 'a', 0.78), (lambda v: 1 / (v / 230 + (1 - v) / 3.5), 'across fibres (series springs)', 'w', 0.86)],
                   'Ply stiffness against fibre volume fraction for carbon fibre (230 GPa) in epoxy (3.5 GPa). Along the fibres stiffnesses add (rule of mixtures); across them compliances add, so the soft matrix dominates. At V_f = 0.6 the ply is 139 GPa one way and only 8.6 GPa the other.',
                   (0, 1), (0, 240), 'fibre volume fraction V_f', 'Young\'s modulus (GPa)', pts=[(0.6, 139, 'a', 'E_L = 139 GPa'), (0.6, 8.6, 'w', 'E_T = 8.6 GPa')], vlines=[(0.6, '')])]


# ---- d9-14: low-side MOSFET switch with flyback diode, and linear vs buck efficiency
def _lowside():
    X, D = 312, 430
    b = _ln(200, 40, 480, 40, 'ln') + _t(200, 32, '+12 V', 't h')
    b += _ln(X, 40, X, 100) + f'<circle cx="{X}" cy="128" r="28" class="b"/>' + _t(X, 134, 'M', 't h', 'middle') + _ln(X, 156, X, 200)
    b += _t(X - 40, 124, 'pump', 't h', 'end') + _t(X - 40, 140, '2 A, 1 mH winding', 'm', 'end')
    b += _ln(D, 40, D, 112) + _poly([(D, 112), (D - 12, 140), (D + 12, 140)], 'b') + _ln(D - 13, 112, D + 13, 112) + _ln(D, 140, D, 200) + _ln(D, 200, X, 200)
    b += _t(D + 20, 124, 'flyback diode', 't h') + _t(D + 20, 140, '(cathode to +12 V)', 'm')
    b += f'<circle cx="{X}" cy="200" r="3" class="af"/>'
    b += _ln(X, 200, X, 232) + f'<line x1="{X}" y1="232" x2="{X}" y2="288" class="ln" style="stroke-width:3"/>' + _ln(X - 14, 238, X - 14, 282) + _ln(X, 288, X, 330)
    b += _ln(170, 260, X - 14, 260) + _t(164, 264, '3.3 V pin', 't h', 'end')
    b += _ln(X - 16, 330, X + 16, 330) + _ln(X - 10, 336, X + 10, 336) + _ln(X - 4, 342, X + 4, 342)
    b += _t(X + 14, 262, 'logic-level N-MOSFET', 't h') + _t(X + 14, 278, 'R_DS(on) = 0.05 Ω → 0.2 W', 'm')
    b += f'<path d="M{X + 34},92 L{D - 22},92 L{D - 22},186 L{X + 34},186" class="al" style="fill:none;stroke-dasharray:6 4"/>'
    b += _arr(X + 34, 186, X + 34, 100, 'al') if False else ''
    b += _t(470, 220, 'switch opens: the winding\'s', 'm') + _t(470, 236, 'current loops through the', 'm') + _t(470, 252, 'diode, capping the spike', 'm') + _t(470, 268, 'at ≈ 12.7 V instead of 2000 V', 'm')
    return raw(b, 640, 350, 'The pump switch of Example 2. The MOSFET sits on the low side, so a 3.3 V gate signal relative to ground turns it fully on. The diode across the pump gives the inductor\'s current a loop (dashed) when the MOSFET turns off; without it L·dI/dt = 1 mH × 2 A / 1 µs = 2000 V would appear across a 30 V transistor.')


F['d9-14'] = [F['d9-14'], _lowside(),
              plot([(lambda v: 500 / v, 'linear regulator: η ≤ V_out / V_in', 'w', 18), (lambda v: 90, 'buck converter ≈ 90%', 'a', 15)],
                   'Efficiency of making 5 V from a higher input. A linear regulator burns the whole voltage difference as heat, so its efficiency falls as V_out/V_in; a switching buck converter stays near 90%. From a 12 V battery (Example 3) the linear part wastes 3.5 W against the buck\'s 0.28 W.',
                   (5, 24), (0, 105), 'input voltage (V)', 'efficiency (%)', pts=[(12, 41.7, 'w', '42% at 12 V'), (12, 90, 'a', '90%')], vlines=[(12, '12 V battery')])]
