import math, random
from dg import *

F = {}
F['d10-1'] = raw('''
<path d="M40,40 L320,250 L600,40" class="ln" style="stroke-width:1"/>
''' + ''.join(f'<rect x="{x - 70}" y="{y - 19}" width="140" height="38" rx="6" class="{c}"/><text x="{x}" y="{y + 5}" class="t h" text-anchor="middle">{t}</text>'
              for x, y, t, c in [(110, 50, 'Requirements', 'a'), (180, 110, 'System design', 'b'), (250, 170, 'Detailed design', 'b'), (320, 240, 'Build', 'a'),
                                 (390, 170, 'Unit tests', 'b'), (460, 110, 'Integration tests', 'b'), (530, 50, 'Validation', 'a')]) + '''
<line x1="190" y1="50" x2="450" y2="50" class="dash"/><text x="320" y="44" class="m" text-anchor="middle">each level is tested against its own spec</text>
''', 640, 270, 'The systems-engineering V model. Design decomposes the system on the way down; testing verifies it level by level on the way up.')
random.seed(2)
_deg = sorted([int(1 / (random.random() ** 0.9)) for _ in range(4000)])
F['d10-2'] = plot([(lambda k: 1000 * k ** -2.1, 'scale-free: power law', 'a', 30), (lambda k: 4000 * math.exp(-6) * 6 ** k / math.gamma(k + 1), 'random: Poisson', 'w', 9)],
                  'Degree distributions. In a random network nearly every node has close to the average number of links. Many real networks (the web, protein interactions) are scale-free: most nodes have few links, a few hubs have huge numbers.',
                  (1, 60), (0.1, 1000), 'number of links k', 'number of nodes (log scale)', logy=True)
F['d10-3'] = layers([('Whole brain', 'networks, behaviour · fMRI, EEG'), ('Systems', 'visual, motor, memory circuits'), ('Microcircuits', 'cortical columns, local circuits'), ('Neurons', 'spikes, dendrites'), ('Synapses', 'neurotransmitters, plasticity')],
                    'Levels of analysis in neuroscience. Systems neuroscience asks how circuits produce perception and behaviour.', side='larger scale')
F['d10-4'] = plot([(lambda I: 0 if I < 1 else 1000 / (20 * math.log(I / (I - 1))) if I > 1 else 0, 'firing rate', 'a', 3.5)],
                  'Firing rate of a leaky integrate-and-fire neuron versus input current (in units of the threshold current). Below threshold it never fires; above, rate rises quickly then grows almost linearly.',
                  (0, 5), (0, 260), 'input current (× threshold)', 'firing rate (Hz)', vlines=[(1, 'threshold')])
F['d10-5'] = flow([('Record', 'electrodes, imaging'), ('Decode', 'what is the signal saying?'), ('Stimulate', 'electrical, optogenetic'), ('Close the loop', 'adjust stimulation in real time')],
                  'Neural engineering reads from and writes to the nervous system: cochlear implants, deep brain stimulation, neuroprosthetics.')
F['d10-6'] = cycle([('Brain signals', 'EEG, ECoG, implanted arrays'), ('Feature extraction', 'filter, band power, spikes'), ('Decoder', 'map features → intention'), ('Device', 'cursor, robotic arm, speech'), ('Feedback', 'user sees result and adapts')],
                   'A brain–computer interface is a closed loop: the user and the decoder learn from each other.')
F['d10-7'] = flow([('Initial structure', 'from PDB or a prediction'), ('Force field', 'bonds, angles, charges, van der Waals'), ('Compute forces', 'F = −∇U for every atom'), ('Integrate', 'Newton\'s laws, ≈ 2 fs per step'), ('Repeat millions of times', 'analyse the trajectory')],
                  'Molecular dynamics: simulate atoms moving under physics. A microsecond needs about 500 million steps, which is why GPUs and approximations matter.')
F['d10-8'] = flow([('Dose', ''), ('Pharmacokinetics', 'absorption, distribution, metabolism, excretion'), ('Target engagement', 'binding at the site of action'), ('Network response', 'signalling, feedback'), ('Clinical effect', 'and side effects')],
                  'Systems pharmacology links what the body does to a drug with what the drug does to the body\'s networks.')
F['d10-9'] = flow([('Pathogen protein', ''), ('Cut into peptides', 'antigen processing'), ('Predict MHC binding', 'which peptides are presented?'), ('Predict T-cell recognition', 'immunogenicity'), ('Rank epitopes', 'for vaccines and diagnostics')],
                  'A core task in computational immunology: predicting which pieces of a protein the immune system will see.')
F['d10-11'] = cycle([('Diversify', 'mutate the gene library'), ('Express', 'make the protein variants'), ('Screen or select', 'keep the best performers'), ('Amplify', 'next round starts from winners')],
                    'Directed evolution: Darwinian selection in a test tube. Machine-learning models now guide which mutations to try, cutting the rounds needed.', center='better each round')
F['d10-15'] = compare([('Classical bit', ['Either 0 or 1', 'Copyable', 'n bits hold one of 2ⁿ values']), ('Qubit', ['α|0⟩ + β|1⟩, with |α|² + |β|² = 1', 'Cannot be copied (no-cloning)', 'n qubits carry 2ⁿ amplitudes at once'])],
                      'Bits versus qubits. Measuring a qubit gives 0 with probability |α|² and collapses it; entanglement links qubits so their outcomes are correlated.')
F['d10-16'] = flow([('Initialise', 'all qubits in |0⟩'), ('Hadamard gates', 'create superpositions'), ('Entangling gates', 'CNOT links qubits'), ('Interference', 'amplify right answers, cancel wrong ones'), ('Measure', 'read out classical bits')],
                   'The shape of a quantum algorithm. The speed-up comes from interference, not from "trying every answer at once".')
F['d10-17'] = hub('Spacecraft', [('Power', 'solar arrays, batteries'), ('Thermal', 'radiators, insulation'), ('Attitude control', 'reaction wheels, star trackers'), ('Communications', 'antennas, radios'), ('Propulsion', 'thrusters'), ('Payload', 'the reason for the mission')],
                  'Spacecraft subsystems. Systems engineering balances them within tight limits on mass, power and budget.')
F['d10-18'] = plot([(lambda r: math.sqrt(398600 / r), 'circular orbit speed', 'a', 30000)],
                   'Circular orbital speed v = √(GM/r) around Earth. Low orbit (≈ 6,800 km from Earth\'s centre) needs about 7.7 km/s; geostationary orbit (42,164 km) only 3.1 km/s. Higher orbits are slower.',
                   (6371, 45000), (0, 8.5), 'distance from Earth\'s centre (km)', 'speed (km/s)', pts=[(6771, 7.67, 'w', 'ISS'), (42164, 3.07, 'w', 'geostationary')])
F['d10-19'] = scale([(0.45, 'Blue', '0.45 µm'), (0.55, 'Green', '0.55 µm'), (0.65, 'Red', '0.65 µm'), (0.85, 'Near-infrared', 'vegetation glows'), (1.6, 'Short-wave IR', 'moisture'), (11, 'Thermal IR', 'surface temperature')],
                    'Satellite sensors image in several bands. Healthy plants reflect strongly in near-infrared and absorb red, so NDVI = (NIR − Red) / (NIR + Red) maps vegetation.', log=True, left='visible', right='infrared')
F['d10-20'] = cycle([('Sense', 'cameras, lidar, radar'), ('Perceive', 'detect and track objects'), ('Localise', 'where am I? (SLAM, GPS)'), ('Plan', 'choose a safe path'), ('Act', 'steer, brake, accelerate')],
                    'The autonomy stack, running many times a second.')
F['d10-21'] = cycle([('Understand users', 'interviews, observation'), ('Define needs', ''), ('Ideate', ''), ('Prototype', 'sketch, mock-up'), ('Test with users', 'usability studies')],
                    'User-centred design. Testing with real people early catches problems that designers cannot see in their own work.')
F['d10-22'] = compare([('Pure physics model', ['Equations from first principles', 'Extrapolates well', 'Can be slow or incomplete']), ('Pure data model', ['Learned from examples', 'Fast once trained', 'Fails outside its data']),
                       ('Scientific ML', ['Physics-informed losses, surrogates, neural operators', 'Combines both', 'Fewer data, physically plausible'])], 'Scientific machine learning builds known physics into learning.')
F['d10-23'] = cycle([('Physical asset', 'engine, factory, organ'), ('Sensor data', 'streamed in real time'), ('Digital twin', 'simulation updated with data'), ('Predict and optimise', 'what if?'), ('Act', 'adjust the real system')],
                    'A digital twin stays synchronised with its real counterpart, so you can test decisions on the model first.')
F['d10-24'] = flow([('Candidate space', 'millions of compositions'), ('Fast screening', 'ML models predict properties'), ('Accurate check', 'DFT on the best few'), ('Synthesise and test', 'automated labs'), ('Feed back', 'results retrain the model')],
                   'Computational materials discovery narrows a huge search space step by step, spending expensive computation only on the most promising candidates.')
F['d10-25'] = flow([('Emissions scenario', 'energy use, policy'), ('Carbon cycle', 'how much stays in the air'), ('Radiative forcing', 'extra energy trapped'), ('Climate response', 'temperature, rainfall'), ('Impacts', 'and feedbacks into the energy system')],
                   'The chain an integrated climate–energy model follows. Each link has its own uncertainty, which models report as ranges.')

# ---- d10-12 metabolic engineering
F['d10-12'] = [
    raw('''
<rect x="30" y="30" width="150" height="150" rx="6" class="b"/>
<text x="105" y="22" class="m" text-anchor="middle">reactions (columns)</text>
<text x="18" y="105" class="m" text-anchor="middle" transform="rotate(-90,18,105)">metabolites (rows)</text>
<text x="105" y="100" class="t h" text-anchor="middle">S</text>
<text x="105" y="120" class="m" text-anchor="middle">stoichiometry</text>
<text x="200" y="110" class="t h" text-anchor="middle">&#215;</text>
<rect x="220" y="30" width="34" height="150" rx="6" class="b"/>
<text x="237" y="22" class="m" text-anchor="middle">v</text>
<text x="237" y="110" class="t h" text-anchor="middle">v</text>
<text x="275" y="110" class="t h" text-anchor="middle">=</text>
<rect x="295" y="30" width="34" height="150" rx="6" class="a"/>
<text x="312" y="110" class="t h" text-anchor="middle">0</text>
<text x="180" y="208" class="m" text-anchor="middle">nothing piles up inside the cell</text>
<line x1="360" y1="105" x2="400" y2="105" class="al" marker-end="AARROW"/>
<polygon points="440,40 580,60 600,150 470,185 430,120" class="ar"/>
<polygon points="440,40 580,60 600,150 470,185 430,120" class="ln" fill="none"/>
<text x="515" y="30" class="m" text-anchor="middle">all flux patterns that balance</text>
<circle cx="580" cy="62" r="5" class="af"/>
<text x="572" y="86" class="t" text-anchor="end">most growth</text>
<text x="572" y="102" class="m" text-anchor="end">the LP picks this corner</text>
<text x="515" y="205" class="m" text-anchor="middle">a few thousand unknowns, solved in seconds</text>
''', 640, 225,
        'Flux balance analysis. Steady state turns the stoichiometry into Sv = 0, which leaves a whole space of possible flux patterns; a linear program picks the one corner that maximises growth. No rate constants are needed, which is why it scales to a whole genome.'),
    bars([('oxygen supply, kLa = 200 h⁻¹', 1.4, 'the tank can deliver this'),
          ('cells at 10 g/L demand', 3.2, '2.3× more than supply')],
         'Why a strain that thrives in a flask starves in a 100 m³ tank. Oxygen is barely soluble (about 7 mg/L), so supply is capped at kLa × C* = 1.4 g per litre per hour, while a dense culture respiring at 10 mmol O₂ per gram per hour demands 3.2. The culture goes oxygen-limited and makes by-products instead.',
         unit=' g/(L·h)', hl=(1,)),
]
