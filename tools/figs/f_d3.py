import math
from dg import *

F = {}
F['d3-1'] = grid(['n = 1', 'n = 2', 'n = 3', 'n = 4'], ['s (2 e⁻)', 'p (6 e⁻)', 'd (10 e⁻)', 'f (14 e⁻)'],
                 [['1s · 1st', '', '', ''], ['2s · 2nd', '2p · 3rd', '', ''], ['3s · 4th', '3p · 5th', '3d · 7th', ''], ['4s · 6th', '4p · 8th', '4d · 10th', '4f · 13th']],
                 'Subshells and the order they fill (Aufbau). Note 4s fills before 3d, which is why potassium and calcium start row 4 before the transition metals. Example: iron (26 e⁻) is 1s² 2s² 2p⁶ 3s² 3p⁶ 4s² 3d⁶.',
                 hl={(2, 2), (3, 0)})

_ie = [13.6, 24.6, 5.39, 9.32, 8.30, 11.26, 14.53, 13.62, 17.42, 21.56, 5.14, 7.65, 5.99, 8.15, 10.49, 10.36, 12.97, 15.76, 4.34, 6.11]
_sym = 'H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca'.split()
F['d3-2'] = plot([(lambda z: _ie[int(z) - 1] + (_ie[min(19, int(z))] - _ie[int(z) - 1]) * (z - int(z)) if z < 20 else _ie[19], '', 'm')],
                 'First ionisation energy for elements 1–20. It climbs across each period (more protons pull harder) and crashes at the start of the next (a new, farther shell). Noble gases sit at the peaks, alkali metals at the troughs.',
                 (1, 20), (0, 27), 'atomic number Z', 'ionisation energy (eV)', xticks=[1, 2, 3, 10, 11, 18, 19],
                 pts=[(z, _ie[z - 1], 'a' if _sym[z - 1] in ('He', 'Ne', 'Ar') else 'w' if _sym[z - 1] in ('Li', 'Na', 'K') else 'm', _sym[z - 1] if _sym[z - 1] in ('He', 'Ne', 'Ar', 'Li', 'Na', 'K') else None) for z in range(1, 21)] and
                 [(z, _ie[z - 1], 'a' if _sym[z - 1] in ('He', 'Ne', 'Ar') else 'w' if _sym[z - 1] in ('Li', 'Na', 'K') else 'm') + ((_sym[z - 1],) if _sym[z - 1] in ('He', 'Ne', 'Ar', 'Li', 'Na', 'K') else ()) for z in range(1, 21)])

F['d3-3'] = grid(['2 domains', '3 domains', '4 domains', '4 (1 lone pair)', '4 (2 lone pairs)', '6 domains'], ['Shape', 'Bond angle', 'Example'],
                 [['linear', '180°', 'CO₂'], ['trigonal planar', '120°', 'BF₃'], ['tetrahedral', '109.5°', 'CH₄'], ['trigonal pyramidal', '≈ 107°', 'NH₃'], ['bent', '≈ 104.5°', 'H₂O'], ['octahedral', '90°', 'SF₆']],
                 'VSEPR: electron domains around the central atom push as far apart as possible. Lone pairs push harder than bonds, squeezing the angles in NH₃ and H₂O.', hl={(4, 1)})

F['d3-4'] = bars([('London dispersion', 2), ('dipole–dipole', 8), ('hydrogen bond', 20), ('ion–dipole', 50), ('covalent bond', 400, '(for comparison)')],
                 'Typical strengths of intermolecular forces in kJ/mol (rough midpoints; real values vary widely). Even a hydrogen bond is about 20 times weaker than the covalent bonds inside a molecule, but there are vast numbers of them.', unit=' kJ/mol', hl=(4,))

F['d3-5'] = flow([('grams of A', ''), ('moles of A', '÷ molar mass of A'), ('moles of B', '× mole ratio from the balanced equation'), ('grams of B', '× molar mass of B')],
                 'The stoichiometry road map. Every mass-to-mass problem goes through moles, because balanced equations count particles, not grams.', hl=(2,))

F['d3-6'] = flow([('Stock solution', '2.0 M'), ('Take V₁ = 25 mL', 'moles of solute = 0.050'), ('Add water to V₂ = 100 mL', 'same moles, more volume'), ('Diluted solution', 'C₂ = 0.50 M')],
                 'Dilution keeps the amount of solute fixed, so C₁V₁ = C₂V₂: here 2.0 × 25 = 0.50 × 100.', hl=(3,))

F['d3-8'] = plot([(lambda t: 0.35 + 0.65 * math.exp(-t), '[reactant]', 'w', 1.2), (lambda t: 0.65 * (1 - math.exp(-t)), '[product]', 'a', 1.2)],
                 'Concentrations approach equilibrium. The reactions never stop: forward and reverse rates become equal, so the concentrations stop changing. Their ratio at that point is the equilibrium constant K.',
                 (0, 6), (0, 1.05), 'time', 'concentration (M)', vlines=[(4, 'equilibrium: rates equal')])

F['d3-10'] = compare([('Anode: oxidation', 'zinc electrode', ['Zn → Zn²⁺ + 2e⁻', 'Loses electrons (OIL: oxidation is loss)', 'Electrode slowly dissolves']),
                      ('Cathode: reduction', 'copper electrode', ['Cu²⁺ + 2e⁻ → Cu', 'Gains electrons (RIG: reduction is gain)', 'Copper plates out'])],
                     'A zinc–copper galvanic cell. Electrons flow through the wire from anode to cathode (about 1.10 V); a salt bridge carries ions to keep both halves neutral.')

def _rx(x, a, b):
    return a + (b - a) / (1 + math.exp(-(x - 5) * 1.6)) + 1.1 * math.exp(-(x - 5) ** 2 / 1.2)
F['d3-11'] = plot([(lambda x: _rx(x, 1.0, 0.2), 'exothermic', 'a', 8.5), (lambda x: _rx(x, 0.2, 1.0) - 0.0, 'endothermic', 'w', 8.5)],
                  'Energy profiles. Both reactions must climb an activation barrier. The exothermic one ends lower (ΔH below 0, heat released); the endothermic one ends higher (ΔH above 0, heat absorbed). A catalyst lowers the hump, not the ends.',
                  (0, 10), (0, 2.2), 'reaction progress', 'energy', xticks=[], yticks=[], notes=[(0.5, 1.08, 'reactants'), (5, 2.05, 'transition state', 'middle')])

F['d3-12'] = plot([(lambda v, T=T: 8.314 * T / v / 1000, f'T = {T} K', c, 9) for T, c in ((200, 'm'), (300, 'a'), (400, 'w'))],
                  "Boyle's law: at fixed temperature, pressure × volume is constant, so halving the volume doubles the pressure. Hotter gas (higher curve) pushes harder at every volume. All from PV = nRT (here n = 1 mol).",
                  (1, 12), (0, 2.5), 'volume (L)', 'pressure (kPa × 1000)')

F['d3-13'] = hub('Carbon', ['Forms 4 bonds', 'Long chains', 'Rings', 'Double and triple bonds', 'Functional groups', 'Isomers'],
                 "Why carbon underpins organic chemistry: four bonds and strong C–C bonds let it build chains, rings and endless variations.")

F['d3-14'] = grid(['alcohol', 'aldehyde', 'ketone', 'carboxylic acid', 'amine', 'ester'], ['Group', 'Name ending', 'Example'],
                  [['–OH', '-ol', 'ethanol'], ['–CHO', '-al', 'ethanal'], ['C=O in the chain', '-one', 'propanone (acetone)'], ['–COOH', '-oic acid', 'ethanoic acid (vinegar)'],
                   ['–NH₂', '-amine', 'methylamine'], ['–COO–', '-oate', 'ethyl ethanoate']],
                  'Common functional groups. The group decides how the molecule reacts; the name ending tells you which group is present.')

F['d3-15'] = compare([('SN2', 'one step', ['Nucleophile attacks as leaving group leaves', 'Rate depends on both reactants', 'Best on primary carbons', 'Inverts the stereocentre']),
                      ('SN1', 'two steps', ['Leaving group leaves first → carbocation', 'Rate depends only on the substrate', 'Best on tertiary carbons', 'Gives a mixture of both stereoisomers'])],
                     'The two classic substitution mechanisms. Which one happens depends mostly on how crowded the carbon is and how stable the carbocation would be.')

F['d3-16'] = tree('Isomers', [('Constitutional', 'atoms connected differently', ['butane vs isobutane', 'ethanol vs dimethyl ether']),
                              ('Stereoisomers', 'same connections, different 3-D arrangement', ['Enantiomers: mirror images, like hands', 'Diastereomers: not mirror images, incl. cis/trans'])],
                  'Family tree of isomers: same molecular formula, different molecules.')

F['d3-17'] = grid(['NMR', 'IR', 'UV-Vis', 'Mass spec'], ['Probes', 'Tells you'],
                  [['nuclear spins in a magnet (radio waves)', 'C–H framework, neighbouring atoms'], ['bond vibrations (infrared)', 'which functional groups are present'],
                   ['electron jumps (UV and visible light)', 'conjugation; concentration via Beer–Lambert'], ['mass of ions and fragments', 'molecular mass and formula']],
                  'Four spectroscopy techniques and what each one reveals. Chemists combine them to pin down an unknown structure.')

F['d3-18'] = compare([('Main-group elements', ['s- and p-block', 'Predictable charges (Na⁺, Cl⁻)', 'Mostly colourless compounds']),
                      ('Transition metals', ['d-block', 'Several oxidation states (Fe²⁺, Fe³⁺)', 'Coloured compounds, good catalysts']),
                      ('Lanthanides and actinides', ['f-block', 'Similar chemistry within the series', 'Magnets, lasers, nuclear fuel'])],
                     'Inorganic chemistry by block of the periodic table.')

F['d3-19'] = raw('''
<line x1="60" y1="190" x2="220" y2="190" class="ln" style="stroke-width:3"/><text x="140" y="212" class="m" text-anchor="middle">free ion: five d orbitals, same energy</text>
<line x1="380" y1="110" x2="440" y2="110" class="al" style="stroke-width:3"/><line x1="460" y1="110" x2="520" y2="110" class="al" style="stroke-width:3"/>
<text x="540" y="114" class="t h">e_g (2)</text>
<line x1="350" y1="250" x2="400" y2="250" class="al" style="stroke-width:3"/><line x1="425" y1="250" x2="475" y2="250" class="al" style="stroke-width:3"/><line x1="500" y1="250" x2="550" y2="250" class="al" style="stroke-width:3"/>
<text x="560" y="254" class="t h">t₂g (3)</text>
<line x1="225" y1="190" x2="370" y2="112" class="dash"/><line x1="225" y1="190" x2="345" y2="248" class="dash"/>
<line x1="330" y1="115" x2="330" y2="245" class="ln" marker-start="ARROW" marker-end="ARROW"/><text x="322" y="185" class="t h" text-anchor="end">Δₒ</text>
<text x="450" y="290" class="m" text-anchor="middle">octahedral complex: ligands raise two orbitals</text>
''', 640, 300, 'Crystal-field splitting in an octahedral complex. The gap Δₒ matches the energy of visible light, so electrons jumping across it absorb certain colours. That is why so many transition-metal complexes are coloured.')

F['d3-20'] = hub('Physical chemistry', [('Thermodynamics', 'will it happen?'), ('Kinetics', 'how fast?'), ('Quantum mechanics', 'why do bonds form?'),
                                        ('Statistical mechanics', 'molecules → bulk properties'), ('Spectroscopy', 'how do we see it?'), ('Electrochemistry', 'charge and energy')],
                 'Physical chemistry applies physics to chemistry; each branch answers a different question.')

_pk = lambda t: sum(h * math.exp(-(t - c) ** 2 / (2 * w * w)) for c, h, w in ((2.1, 0.9, 0.12), (3.4, 0.45, 0.15), (5.2, 1.0, 0.2), (7.8, 0.3, 0.3)))
F['d3-21'] = plot([(_pk, '', 'a')], 'A chromatogram. Each compound reaches the detector at its own retention time, depending on how strongly it sticks to the column. Peak area tells you how much is there.',
                  (0, 10), (0, 1.15), 'retention time (min)', 'detector signal', area=(_pk, 0, 10),
                  notes=[(2.1, 0.97, 'A', 'middle'), (3.4, 0.52, 'B', 'middle'), (5.2, 1.07, 'C', 'middle'), (7.8, 0.37, 'D', 'middle')])

F['d3-22'] = compare([('Chain growth', 'addition polymerisation', ['Monomers add one at a time to a growing chain', 'High molecular weight appears quickly', 'Polyethylene, PVC, polystyrene']),
                      ('Step growth', 'condensation polymerisation', ['Any two molecules can join, often releasing water', 'Long chains only near full conversion', 'Nylon, polyester, PET'])],
                     'The two ways to build a polymer from small monomers.')

F['d3-23'] = tree('Biomolecules', [('Proteins', ['monomer: amino acids', 'enzymes, structure, signals']), ('Nucleic acids', ['monomer: nucleotides', 'store and transmit information']),
                                   ('Carbohydrates', ['monomer: sugars', 'energy, cell walls']), ('Lipids', ['fatty acids + glycerol', 'membranes, energy storage'])],
                  'The four classes of biological molecules, their building blocks and their jobs.')

F['d3-24'] = cycle([('Design', 'propose structures'), ('Make', 'synthesise them'), ('Test', 'measure potency, safety, properties'), ('Analyse', 'learn structure–activity relationships')],
                   'The design–make–test–analyse cycle that drives medicinal chemistry. Each lap refines the molecule.', center='each lap improves the candidate')

F['d3-25'] = scale([(10, 'Coupled cluster', '≈ 10 atoms · gold-standard accuracy'), (300, 'DFT', '≈ 100s of atoms'), (1e5, 'Molecular dynamics', 'force fields · 10⁵–10⁶ atoms'),
                    (1e8, 'Coarse-grained', 'beads, not atoms · 10⁸')],
                   'Computational chemistry trades accuracy for size. The more atoms you need, the more approximate the method must be.', log=True, left='most accurate', right='largest systems')

_morse = lambda r: 4.5 * (1 - math.exp(-1.9 * (r - 0.74))) ** 2 - 4.5
F['d3-26'] = plot([(_morse, 'H₂ potential energy', 'a', 2.2)], 'Energy of two hydrogen atoms versus distance. Too close and they repel; far apart they ignore each other. The bond sits at the bottom of the well (0.74 Å); the depth (≈ 4.5 eV) is the energy needed to break it. Quantum chemistry computes this curve from first principles.',
                  (0.3, 3.5), (-5, 3), 'H–H distance (Å)', 'energy (eV)', pts=[(0.74, -4.5, 'w', 'bond length 0.74 Å')], hlines=[(0, 'separate atoms')])

F['d3-27'] = tree('Materials', [('Metals', ['ductile, conductive', 'steel, aluminium']), ('Ceramics', ['hard, brittle, heat-resistant', 'alumina, glass']),
                                ('Polymers', ['light, flexible, cheap', 'nylon, PET']), ('Composites', ['combine two classes', 'carbon fibre, concrete'])],
                  'The four families of engineering materials. Properties follow from bonding: metallic, ionic/covalent, chain molecules, or a mix.')

F['d3-28'] = plot([(lambda d: 1 - ((d / 2 - 0.25) / (d / 2)) ** 3, '', 'a')],
                  'Fraction of atoms on the surface of a spherical particle (surface layer ≈ 0.25 nm). At 1 nm almost 90% of atoms are on the surface; at 50 nm, about 3%. Surface atoms behave differently, which is why nanoparticles have unusual properties.',
                  (1, 50), (0, 1), 'particle diameter (nm)', 'fraction of atoms at surface', pts=[(1, 0.875, 'w', '1 nm: 88%'), (10, 0.143, 'w', '10 nm: 14%')])
