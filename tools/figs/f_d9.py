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
