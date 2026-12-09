import math
from dg import *

F = {}
F['d4-1'] = cycle(['Observe', 'Ask a question', 'Form a hypothesis', 'Design an experiment', 'Collect and analyse data', 'Conclude and share'],
                  'The scientific method is a loop, not a line: conclusions raise new questions.', center='the scientific method')
F['d4-2'] = layers(['Biosphere', 'Ecosystem', 'Community', 'Population', 'Organism', 'Organ system', 'Organ', 'Tissue', 'Cell', 'Molecule'],
                   'Levels of biological organisation. Each level has properties that its parts alone do not, such as a heartbeat, which no single heart cell has.', side='larger, more complex')
F['d4-3'] = grid(['Nucleus', 'Mitochondrion', 'Ribosome', 'Endoplasmic reticulum', 'Golgi apparatus', 'Lysosome', 'Chloroplast'], ['Job', 'Analogy'],
                 [['stores DNA, controls the cell', 'head office'], ['makes ATP by respiration', 'power station'], ['builds proteins', 'factory machine'],
                  ['makes proteins (rough) and lipids (smooth)', 'assembly line'], ['packages and ships proteins', 'post office'], ['digests waste', 'recycling plant'],
                  ['photosynthesis (plants only)', 'solar panel']],
                 'The main organelles of a eukaryotic cell and what each one does.')
F['d4-4'] = compare([('Passive transport', 'no energy needed', ['Down the concentration gradient', 'Simple diffusion: O₂, CO₂ cross directly', 'Facilitated: channels and carriers (glucose)', 'Osmosis: water across the membrane']),
                     ('Active transport', 'uses ATP', ['Against the gradient', 'Pumps: the Na⁺/K⁺ pump', 'Bulk transport: endocytosis and exocytosis'])],
                    'How substances cross the cell membrane. Going downhill is free; going uphill costs energy.')
F['d4-5'] = compare([('Catabolism', 'breaking down', ['Large molecules → small ones', 'Releases energy, captured as ATP', 'Example: glucose → CO₂ + H₂O']),
                     ('Anabolism', 'building up', ['Small molecules → large ones', 'Consumes ATP', 'Example: amino acids → protein'])],
                    'Metabolism is the sum of two opposite sets of pathways, linked by ATP as the energy currency.')
F['d4-6'] = [flow([('Glycolysis', 'cytoplasm · glucose → 2 pyruvate · 2 ATP'), ('Link reaction + Krebs cycle', 'mitochondrial matrix · releases CO₂ · makes NADH, FADH₂'),
                   ('Electron transport chain', 'inner membrane · pumps H⁺ · uses O₂'), ('ATP synthase', 'H⁺ flows back · ≈ 30 ATP')],
                  'The stages of aerobic respiration. Most ATP is made at the end, by the proton gradient driving ATP synthase.', hl=(3,), vertical=True),
             bars([('Glycolysis', 2), ('Krebs cycle', 2), ('Oxidative phosphorylation', 28)], 'Approximate ATP yield per glucose molecule (about 32 in total).', unit=' ATP', hl=(2,))]
F['d4-7'] = flow([('Light reactions', 'thylakoids · light splits water, releases O₂, makes ATP and NADPH'), ('Calvin cycle', 'stroma · uses ATP and NADPH to fix CO₂ into sugar')],
                 'Photosynthesis in two stages: 6CO₂ + 6H₂O + light → C₆H₁₂O₆ + 6O₂. The light reactions charge the batteries; the Calvin cycle spends them.')
F['d4-8'] = flow([('Helicase unzips', 'breaks hydrogen bonds between bases'), ('Primase adds primer', 'a short RNA start point'), ('DNA polymerase copies', "adds bases 5′→3′: A–T, G–C"),
                  ('Lagging strand in pieces', 'Okazaki fragments'), ('Ligase seals gaps', 'two identical double helices')],
                 'DNA replication. Each new molecule keeps one old strand and one new one (semi-conservative).')
F['d4-9'] = flow([('Initiation', 'RNA polymerase binds the promoter'), ('Elongation', 'reads the template strand, builds mRNA (U instead of T)'), ('Termination', 'stops at a terminator sequence'),
                  ('Processing', 'eukaryotes: cap, poly-A tail, splice out introns')], 'Transcription: copying a gene from DNA into RNA.')
F['d4-10'] = [flow(['DNA', ('mRNA', 'transcription'), ('Protein', 'translation')], 'The central dogma: information flows DNA → RNA → protein.', hl=(2,)),
              grid(['codon (mRNA)', 'anticodon (tRNA)', 'amino acid'], ['1', '2', '3', '4'], [['AUG', 'GCU', 'UGG', 'UAA'], ['UAC', 'CGA', 'ACC', '–'], ['Met (start)', 'Ala', 'Trp', 'STOP']],
                   'The ribosome reads mRNA three bases at a time. Each codon is matched by a tRNA carrying one amino acid; a stop codon ends the chain.', hl={(2, 0), (2, 3)})]
F['d4-11'] = layers([('Chromatin', 'is the DNA packed tight or open?'), ('Transcription', 'transcription factors switch genes on or off'), ('RNA processing', 'alternative splicing gives different proteins'),
                     ('mRNA stability', 'microRNAs and decay control lifespan'), ('Translation', 'how often the mRNA is read'), ('Protein', 'modification and degradation')],
                    'Gene expression can be tuned at every step from DNA to finished protein.', side='DNA → protein')
F['d4-12'] = grid(['parent 1: A', 'parent 1: a'], ['parent 2: A', 'parent 2: a'], [['AA', 'Aa'], ['Aa', 'aa']],
                  'Punnett square for two Aa parents. Offspring are 1 AA : 2 Aa : 1 aa, so if A is dominant, 3 in 4 show the dominant trait and 1 in 4 the recessive one.', hl={(1, 1)})
F['d4-14'] = compare([('Point mutations', ['Silent: same amino acid', 'Missense: different amino acid', 'Nonsense: early stop codon']),
                      ('Frameshifts', ['Insertion or deletion not a multiple of 3', 'Every codon downstream is misread', 'Usually destroys the protein']),
                      ('Larger changes', ['Duplications, deletions of whole genes', 'Chromosome rearrangements', 'Copy-number variation'])],
                     'Types of mutation, from a single letter to whole chromosomes.')
F['d4-15'] = compare([('DNA methylation', ['Methyl tags on cytosine (CpG)', 'Usually silences genes', 'Can persist through cell division']),
                      ('Histone modification', ['Tags on histone tails', 'Acetylation opens chromatin (on)', 'Some methylation closes it (off)']),
                      ('Non-coding RNA', ['Small and long RNAs', 'Guide silencing complexes', 'X-chromosome inactivation'])],
                     'Epigenetics: heritable changes in gene activity without changing the DNA sequence.')
F['d4-16'] = layers([('DNA double helix', '2 nm wide'), ('Nucleosomes', 'DNA wrapped round histones, "beads on a string", 11 nm'), ('Chromatin fibre', 'coiled nucleosomes, ≈ 30 nm'),
                     ('Loops and domains', 'anchored to a protein scaffold'), ('Mitotic chromosome', 'fully condensed, ≈ 1400 nm')],
                    'How 2 metres of DNA fits into a nucleus a few micrometres wide: successive levels of coiling.', side='more compact')
F['d4-17'] = layers([('Primary', 'sequence of amino acids'), ('Secondary', 'α-helices and β-sheets, held by hydrogen bonds'), ('Tertiary', 'the whole chain folded into a 3-D shape'),
                     ('Quaternary', 'several chains assembled, e.g. haemoglobin (4 chains)')],
                    'The four levels of protein structure. The sequence determines the fold, and the fold determines the function.')
F['d4-19'] = flow([('Signal', 'hormone or growth factor'), ('Receptor', 'on the membrane or inside'), ('Transduction', 'relay and amplify: second messengers, kinases'), ('Response', 'gene expression, movement, secretion')],
                  'Every signalling pathway follows this shape. Amplification means one hormone molecule can trigger millions of events.')
F['d4-20'] = cycle([('G1', 'growth'), ('S', 'DNA replication'), ('G2', 'prepare to divide'), ('M', 'mitosis + cytokinesis')],
                   'The cell cycle. Checkpoints at G1/S, G2/M and in mitosis stop the cycle if DNA is damaged or chromosomes are not attached. Cancer cells ignore them.', center='checkpoints guard each transition')
F['d4-21'] = compare([('Apoptosis', 'programmed death', ['Cell shrinks and packages itself', 'Caspase enzymes do the work', 'No inflammation: neighbours eat the pieces', 'Shapes fingers, removes damaged cells']),
                      ('Necrosis', 'accidental death', ['Cell swells and bursts', 'Contents spill out', 'Triggers inflammation', 'Caused by injury, toxins, no blood supply'])],
                     'Two ways a cell can die: tidily, by its own programme, or messily, by damage.')
F['d4-22'] = layers([('Totipotent', 'zygote: can make the whole organism, placenta included'), ('Pluripotent', 'embryonic stem cells, iPS cells: any body cell type'),
                     ('Multipotent', 'adult stem cells: blood stem cells make all blood types'), ('Unipotent', 'one cell type, e.g. skin progenitors'), ('Differentiated', 'neuron, muscle cell, red blood cell')],
                    'Stem-cell potency narrows as cells differentiate.', side='less potential')
F['d4-23'] = flow([('Fertilisation', 'zygote'), ('Cleavage', 'rapid divisions'), ('Gastrulation', 'three germ layers form'), ('Organogenesis', 'organs develop'), ('Growth', 'and maturation')],
                  'The stages of animal development. The three germ layers (ectoderm, mesoderm, endoderm) give rise to every tissue.')
F['d4-24'] = flow([('Variation', 'individuals differ, partly due to genes'), ('Inheritance', 'offspring resemble parents'), ('Selection', 'some variants survive and reproduce more'), ('Adaptation', 'favoured traits become common')],
                  'Natural selection in four steps. No foresight is needed: the environment filters what already exists.')
F['d4-25'] = compare([('Gram-positive', ['Thick peptidoglycan wall', 'Stains purple', 'Staphylococcus, Streptococcus']), ('Gram-negative', ['Thin wall plus outer membrane', 'Stains pink', 'E. coli, Salmonella; often harder to treat'])],
                     'The Gram stain splits bacteria by cell-wall structure, which matters for which antibiotics work.')
F['d4-26'] = cycle([('Attachment', 'binds a receptor'), ('Entry', 'genome gets inside'), ('Replication', 'host machinery copies it'), ('Assembly', 'new virus particles'), ('Release', 'budding or bursting')],
                   'The viral life cycle. Viruses have no metabolism of their own, so every step hijacks the host cell, and each step is a possible drug target.')
F['d4-27'] = compare([('Innate immunity', 'fast, general', ['Minutes to hours', 'Barriers, phagocytes, inflammation', 'Same response every time']),
                      ('Adaptive immunity', 'slow, specific', ['Days to weeks the first time', 'B cells (antibodies), T cells (killing, helping)', 'Memory: faster next time, the basis of vaccines'])],
                     'The two arms of the immune system work together: innate buys time, adaptive finishes the job and remembers.')
F['d4-28'] = scale([(0, 'Superior', 'toward the head'), (1, 'Inferior', 'toward the feet'), (2, 'Anterior', 'front'), (3, 'Posterior', 'back'), (4, 'Medial', 'toward the midline'),
                    (5, 'Lateral', 'away from the midline'), (6, 'Proximal', 'near the trunk'), (7, 'Distal', 'far from the trunk')],
                   'Anatomical direction terms come in opposite pairs, always relative to the standard anatomical position (standing, facing forward, palms forward).')
F['d4-29'] = flow([('Change', 'blood glucose rises'), ('Sensor', 'pancreas detects it'), ('Control centre', 'releases insulin'), ('Effector', 'cells take up glucose'), ('Back to set point', 'insulin release falls')],
                  'Negative feedback, the core logic of homeostasis: the response cancels the change that triggered it.', hl=(4,))
F['d4-30'] = flow([('Hypothalamus', 'releasing hormone'), ('Pituitary', 'stimulating hormone'), ('Target gland', 'e.g. thyroid → T₄/T₃'), ('Body cells', 'metabolism up')],
                  'A hormonal axis. The final hormone feeds back to shut down the hypothalamus and pituitary, keeping levels stable.')
def _ap(t):
    if t < 0.6: return -70
    if t < 1.0: return -70 + 15 * (t - 0.6) / 0.4
    return -55 - 15 / (1 + math.exp(-(t - 1.4) * 10)) + 95 * math.exp(-((t - 1.3) / 0.18) ** 2) - 12 * math.exp(-((t - 2.0) / 0.4) ** 2)
F['d4-31'] = plot([(_ap, '', 'a')],
                  'An action potential. A stimulus nudges the neuron to threshold (about −55 mV); Na⁺ channels open and it spikes to about +40 mV; K⁺ channels then bring it back down, briefly overshooting below rest.',
                  (0, 4), (-90, 50), 'time (ms)', 'voltage (mV)', hlines=[(-70, 'resting −70 mV'), (-55, 'threshold')])
F['d4-32'] = hub('Gut microbiome', ['Digests fibre → short-chain fatty acids', 'Makes vitamins K and B12', 'Trains the immune system', 'Blocks pathogens', 'Affects drug metabolism', 'Shaped by diet and antibiotics'],
                 'What the trillions of microbes in your gut do for you.')
F['d4-33'] = compare([('Gain of function', 'oncogenes', ['The accelerator stuck down', 'One mutated copy is enough', 'Example: RAS, MYC']), ('Loss of function', 'tumour suppressors', ['The brakes fail', 'Usually both copies must be lost', 'Example: TP53, RB1'])],
                     'Cancer usually needs several hits to both kinds of gene, which is why risk rises steeply with age.')
F['d4-34'] = compare([('Regeneration', ['Lost tissue is regrown with full function', 'Salamander limbs, human liver', 'Uses stem or dedifferentiated cells']), ('Repair (scarring)', ['Gap filled with collagen scar', 'Fast but loses function', 'Most human tissues, e.g. heart after a heart attack'])],
                     'Regenerative biology asks why some tissues regrow and others scar, and how to tip the balance.')
F['d4-35'] = flow([('Measure', 'omics data: genes, proteins, metabolites'), ('Network', 'map interactions'), ('Model', 'equations or simulations'), ('Predict', 'perturb in silico'), ('Test', 'experiment, then refine the model')],
                  'The systems-biology loop: study how parts interact rather than one part at a time.')
F['d4-36'] = compare([('X-ray crystallography', ['Needs a crystal', 'Atomic resolution', 'Most structures in the PDB']), ('Cryo-EM', ['Flash-frozen molecules, no crystal', 'Large complexes', 'Rapidly growing since ≈ 2013']),
                      ('NMR', ['Molecules in solution', 'Shows motion', 'Small proteins only'])], 'Three ways to see a biomolecule\'s 3-D structure.')
F['d4-37'] = scale([(1e-21, 'thermal energy kT', '4 × 10⁻²¹ J'), (8e-21, 'hydrogen bond', '≈ 2–8 kT'), (8e-20, 'ATP hydrolysis', '≈ 20 kT'), (6e-19, 'covalent bond', '≈ 150 kT')],
                   'Biophysics is about energies close to thermal noise kT. Molecular machines run on ATP worth about 20 kT; covalent bonds are far stronger, so thermal motion jostles structures without breaking molecules.', log=True, left='jiggling', right='stable')
F['d4-39'] = layers([('Apex predators', 'about 0.1% of the original energy'), ('Secondary consumers', '≈ 1%'), ('Primary consumers', 'herbivores · ≈ 10%'), ('Producers', 'plants, algae · 100% of the captured energy')],
                    'An energy pyramid. Only about 10% of the energy at each level passes to the next, which is why food chains are short and top predators rare.')
F['d4-40'] = cycle([('Menstrual phase', 'days 1–5'), ('Follicular phase', 'FSH: follicle grows; oestrogen rises'), ('Ovulation', 'LH surge ≈ day 14'), ('Luteal phase', 'corpus luteum: progesterone')],
                   'The menstrual cycle, about 28 days. Without pregnancy, progesterone falls and the cycle restarts.')


# ================================================================ extra figures (build-up rewrite)
def _ext(k, *more):
    """Append figures after the lesson's existing first figure."""
    base = F[k] if isinstance(F[k], list) else [F[k]]
    F[k] = base + list(more)


def ylab(fig, m=None):
    m = POW if m is None else m
    """Relabel y-axis tick labels of a plot(): m maps the printed number to new text."""
    for old, new in m.items():
        fig = fig.replace(f'text-anchor="end">{old}</text>', f'text-anchor="end">{esc(new)}</text>')
    return fig


POW = {'1e-4': '10⁻⁴', '1e-3': '10⁻³', '1e-2': '0.01', '1e3': '1000', '1e4': '10⁴', '1e5': '10⁵', '1e6': '10⁶', '1e7': '10⁷', '1e8': '10⁸', '1e9': '10⁹', '1e10': '10¹⁰', '1e11': '10¹¹', '1e12': '10¹²', '1e+10': '10¹⁰', '1e+11': '10¹¹', '1e+12': '10¹²', '1e+13': '10¹³', '1e+14': '10¹⁴', '1e-5': '10⁻⁵', '1e-6': '10⁻⁶', '1e-29': '10⁻²⁹'}


def numline(lo, hi, marks, cap, unit='', W=640, H=150, ticks=(), title='', arrows=(), y=80):
    """Horizontal number line. marks: (value, label, sub, cls 'a'|'w'|'m', up bool)."""
    x0, x1 = 40, 600
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    b = f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" class="ln" style="stroke-width:2"/>'
    for t in ticks:
        t, tl = t if isinstance(t, tuple) else (t, f'{t}{unit if t == ticks[-1] else ""}')
        b += f'<line x1="{sx(t):.1f}" y1="{y - 4}" x2="{sx(t):.1f}" y2="{y + 4}" class="ln"/><text x="{sx(t):.1f}" y="{y + 18}" class="m" text-anchor="middle">{esc(tl)}</text>'
    for v, lab, sub, c, up in marks:
        X = sx(v); cl = {'a': 'af', 'w': 'wf', 'm': 'mf'}[c]
        b += f'<circle cx="{X:.1f}" cy="{y}" r="6" class="{cl}"/>'
        if up:
            b += f'<text x="{X:.1f}" y="{y - 30}" class="t h" text-anchor="middle">{esc(lab)}</text><text x="{X:.1f}" y="{y - 15}" class="m" text-anchor="middle">{esc(sub)}</text>'
        else:
            b += f'<text x="{X:.1f}" y="{y + 38}" class="t h" text-anchor="middle">{esc(lab)}</text><text x="{X:.1f}" y="{y + 53}" class="m" text-anchor="middle">{esc(sub)}</text>'
    for v0, v1, lab, yy in arrows:
        b += f'<line x1="{sx(v0):.1f}" y1="{yy}" x2="{sx(v1):.1f}" y2="{yy}" class="al" marker-end="AARROW"/><text x="{(sx(v0) + sx(v1)) / 2:.1f}" y="{yy - 6}" class="m" text-anchor="middle">{esc(lab)}</text>'
    if title: b += f'<text x="{x0}" y="16" class="t h">{esc(title)}</text>'
    return raw(b, W, H, cap)


def plabel(fig, xr, yr, items, H=300, logy=False):
    """Add coloured text labels to a plot() figure at data coordinates. items: (x, y, text, cls a|w|m, anchor)."""
    W, L, R, T, B = 640, 52, 18, 14, 40
    fy = (lambda v: math.log10(v)) if logy else (lambda v: v)
    out = ''
    for it in items:
        x, y, t, c = it[:4]; an = it[4] if len(it) > 4 else 'start'
        px = L + (x - xr[0]) / (xr[1] - xr[0]) * (W - L - R); py = T + (1 - (fy(y) - fy(yr[0])) / (fy(yr[1]) - fy(yr[0]))) * (H - T - B)
        out += f'<text x="{px:.1f}" y="{py:.1f}" class="lbl l{c}" text-anchor="{an}">{esc(t)}</text>'
    return fig.replace('</svg>', out + '</svg>', 1)


def arr(x1, y1, x2, y2, acc=False):
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="{"al" if acc else "ln"}" marker-end="{"AARROW" if acc else "ARROW"}"/>'


def lbl(x, y, s, cls='m', anchor='middle'):
    return f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">{esc(s)}</text>'


# ---- d4-2 evolution
_ext('d4-2',
     ylab(plot([(lambda n: 1.01 ** n, '1% advantage', 'a', 560), (lambda n: 1.02 ** n, '2% advantage', 'w', 250)],
          'A small reproductive edge compounds like interest. At 1% per generation the variant gains 100-fold on the usual type in about 463 generations; at 2% it gains 10-fold in about 116. That is under a week for bacteria and many millennia for humans.',
          (0, 700), (1, 1000), 'generations n', 'variant : usual type (ratio)', logy=True,
          pts=[(463, 100, 'a', 'n ≈ 463'), (116, 10, 'w', 'n ≈ 116')], yticks=[1, 10, 100, 1000])),
     ylab(plot([(lambda t: 1e10 if t < 0 else 100 * 4 ** t, '', 'w')],
               'Worked example 1 on a log scale. The drug kills all susceptible cells, leaving about 100 resistant ones; doubling every 30 minutes, they need about 26.6 doublings, roughly 13 hours, to rebuild a population of 10¹⁰, now all resistant.',
               (-2, 15), (10, 1e11), 'time after the antibiotic is given (h)', 'number of bacteria', logy=True, yticks=[100, 1e4, 1e6, 1e8, 1e10],
               pts=[(0, 100, 'w', '100 resistant survivors'), (13.3, 1e10, 'a', '≈ 13 h: back to 10¹⁰')], vlines=[(0, 'drug given')]), POW))


# ---- d4-3 cells
_ext('d4-3',
     plot([(lambda r: 3 / r, 'surface / volume = 3/r', 'a', 9)],
          'Surface per unit volume falls as 1/r. A bacterium of radius 1 µm has 3 µm² of membrane per µm³ of cell; a eukaryotic cell of radius 20 µm has 0.15, twenty times less, which is why large cells need internal membranes and active transport.',
          (0, 25), (0, 4), 'cell radius r (µm)', 'surface / volume (per µm)', pts=[(1, 3, 'a', 'bacterium, r = 1 µm: 3'), (20, 0.15, 'w', 'eukaryote, r = 20 µm: 0.15')]),
     ylab(plot([(lambda lx: (10 ** lx) ** 2 / 2e-9, '', 'a')],
               'Diffusion time t ≈ x²/2D for a small molecule (D = 10⁻⁹ m²/s). Each tenfold step in distance costs a hundredfold in time: 0.05 s across a cell, 8 minutes over 1 mm, about 14 hours over 1 cm. Both axes are logarithmic.',
               (-6, -2), (1e-4, 1e6), 'distance x', 'time to diffuse (s)', logy=True, yticks=[1e-4, 1e-2, 1, 100, 1e4, 1e6],
               xticks=[(-6, '1 µm'), (-5, '10 µm'), (-4, '100 µm'), (-3, '1 mm'), (-2, '1 cm')],
               pts=[(-5, 0.05, 'a'), (-4, 5, 'a'), (-3, 500, 'w'), (-2, 5e4, 'w')],
               notes=[(-4.92, 0.012, '10 µm: 0.05 s'), (-3.92, 1.2, '100 µm: 5 s'), (-2.92, 120, '1 mm: 500 s (8 min)'), (-2.08, 1.2e3, '1 cm: 14 h', 'end')]), {**POW, '1e-2': '0.01', '100': '100'}))

# ---- d4-4 membranes
_nl = numline(-110, 150, [(-89, 'E_K', '−89 mV', 'a', True), (-70, 'rest', '−70 mV', 'w', False), (67, 'E_Na', '+67 mV', 'a', True), (132, 'E_Ca', '+132 mV', 'a', True)],
              'Equilibrium (Nernst) potentials, E = (61.5/z) log₁₀(c_out/c_in) mV, for typical concentrations. At rest the membrane sits near E_K because K⁺ leak channels dominate. Opening Na⁺ or Ca²⁺ channels pulls the voltage up toward their far-positive potentials, and those ions rush in.',
              unit=' mV', ticks=(-100, -50, 0, 50, 100, 150), H=190, y=80, arrows=[(-70, 62, 'Na⁺ channels open: voltage swings toward E_Na', 172)])
_ext('d4-4',
     plot([(lambda c: c / (1 + c), 'carrier (saturates)', 'a', 7), (lambda c: 0.09 * c, 'channel or bare bilayer (linear)', 'w', 4)],
          'Uptake rate against outside concentration. Flow through a bilayer or an open channel rises in proportion to Δc (J = P Δc). A carrier binds each molecule, so once every carrier is busy the rate levels off, like an enzyme: doubling c from low levels doubles uptake, but at high c it barely changes.',
          (0, 10), (0, 1.25), 'outside concentration (multiples of the carrier’s half-saturation value)', 'uptake rate (fraction of carrier maximum)',
          hlines=[(1, 'all carriers busy')], pts=[(1, 0.5, 'a', 'half the carriers busy')]),
     _nl,
     bars([('3 Na⁺ out (3 × 13.2)', 39.6), ('2 K⁺ in (2 × 1.8)', 3.7), ('one pump cycle in total', 43.3), ('one ATP supplies', 50)],
          'Worked example 3 as an energy budget (kJ/mol). Pushing 3 Na⁺ out against both concentration and voltage is the big cost; K⁺ is nearly at equilibrium, so bringing 2 in is cheap. One ATP covers the cycle with about 7 kJ/mol to spare.', unit=' kJ/mol', hl=(3,)))

# ---- d4-5 metabolism: replace the generic first figure with a map of the main roads
def _mmap():
    b = ''
    B = lambda x, y, w, h, t, s=None, hl=False: box(x, y, w, h, t, s, hl=hl)
    b += B(20, 12, 150, 44, 'Glycogen', 'store: liver, muscle')
    b += B(245, 12, 150, 44, 'Glucose', '6 carbons')
    b += B(230, 96, 180, 44, 'Glucose-6-phosphate', 'hub', True)
    b += B(460, 96, 165, 44, 'Pentose phosphate', '→ NADPH, ribose')
    b += B(250, 196, 140, 44, 'Pyruvate', 'hub', True)
    b += B(20, 196, 150, 44, 'Lactate', 'no O₂: recycles NAD⁺')
    b += B(250, 290, 140, 44, 'Acetyl-CoA', 'hub', True)
    b += B(20, 290, 150, 44, 'Fatty acids', 'fat stores')
    b += B(475, 236, 150, 44, 'Amino acids', 'N removed → urea')
    b += B(220, 380, 200, 44, 'Citric acid cycle', '→ CO₂, NADH, FADH₂')
    b += B(460, 380, 165, 44, 'Oxidative phos.', '≈ 30 ATP per glucose', True)
    b += f'<line x1="170" y1="30" x2="243" y2="30" class="ln" marker-end="ARROW" marker-start="ARROW"/>'
    b += arr(320, 58, 320, 94) + arr(412, 118, 458, 118)
    b += arr(320, 142, 320, 194, True) + lbl(328, 166, 'glycolysis: 2 ATP, 2 NADH', 'm', 'start')
    b += f'<line x1="248" y1="218" x2="172" y2="218" class="ln" marker-end="ARROW" marker-start="ARROW"/>'
    b += arr(320, 242, 320, 288, True) + lbl(328, 268, 'one-way: no route back', 'm', 'start')
    b += f'<line x1="172" y1="312" x2="248" y2="312" class="ln" marker-end="ARROW" marker-start="ARROW"/>' + lbl(210, 306, 'β-oxidation', 'm')
    b += arr(320, 336, 320, 378, True) + arr(422, 402, 458, 402, True)
    b += arr(475, 250, 392, 218) + arr(475, 266, 392, 304) + arr(540, 282, 400, 380)
    b += f'<path d="M 95 194 C 95 140, 130 60, 243 44" class="id" marker-end="ARROW"/>' + lbl(132, 150, 'gluconeogenesis', 'm', 'start') + lbl(132, 164, '(liver)', 'm', 'start')
    return raw(b, 640, 432, 'The main roads of metabolism meet at three hubs: glucose-6-phosphate, pyruvate and acetyl-CoA. Sugars, fats and amino acids all feed acetyl-CoA into the citric acid cycle; because pyruvate → acetyl-CoA is one-way, fatty acids cannot be turned back into glucose.')


F['d4-5'] = [_mmap(),
             plot([(lambda f: -0.58 + 2.58 * math.log(f), 'step A: near equilibrium', 'a', 7), (lambda f: -25 + 2.58 * math.log(f), 'step B: a "valve"', 'w', 5)],
                  'Worked example 1: ΔG = ΔG(now) + RT ln(fold rise in product). Step A starts at −0.58 kJ/mol and crosses zero (reverses) after only a 1.25-fold rise. Step B starts at −25 and is still −19 after a tenfold rise, so only changing the enzyme can slow it.',
                  (1, 10), (-28, 8), 'fold rise in product concentration', 'ΔG (kJ/mol)', hlines=[(0, 'equilibrium: ΔG = 0')],
                  pts=[(1.25, 0, 'a'), (10, 5.4, 'a'), (10, -19.1, 'w', '−19 at 10×')], notes=[(1.4, -3.5, 'A reverses at only 1.25×')]),
             bars([('glycogen, 500 g × 17 kJ/g', 1.06, '≈ 8.5 MJ'), ('fat, 12 kg × 37 kJ/g', 55, '≈ 440 MJ')],
                  'Worked example 2: how long each store would run a resting adult using 8 MJ a day. Glycogen lasts about a day; fat about 55 days, because it holds more energy per gram and is stored without water.', unit=' days')]


def _eaxis(sy, ticks, x=56, y0=30, y1=300, label='redox potential E (V)', fmt=lambda t: f'{t:+.1f}'.replace('+0.0', '0').replace('-', '−')):
    b = f'<line x1="{x}" y1="{y0}" x2="{x}" y2="{y1}" class="ln"/>'
    for t in ticks:
        b += f'<line x1="{x - 4}" y1="{sy(t):.1f}" x2="{x}" y2="{sy(t):.1f}" class="ln"/>' + lbl(x - 7, sy(t) + 4, fmt(t), 'm', 'end')
    b += f'<text transform="translate(14,{(y0 + y1) / 2}) rotate(-90)" class="m" text-anchor="middle">{esc(label)}</text>'
    return b


# ---- d4-6 respiration: the electron staircase
def _etc():
    sy = lambda E: 40 + (E + 0.45) / 1.35 * 250
    b = _eaxis(sy, [-0.4, 0, 0.4, 0.8], y0=30, y1=300)
    lv = [(110, -0.32, 'NADH', '−0.32 V'), (270, 0.0, 'ubiquinone', '≈ 0 V'), (420, 0.25, 'cytochrome c', '≈ +0.25 V'), (570, 0.82, 'O₂ → H₂O', '+0.82 V')]
    for x, E, n, v in lv:
        b += f'<line x1="{x - 45}" y1="{sy(E):.1f}" x2="{x + 45}" y2="{sy(E):.1f}" class="al" style="stroke-width:4"/>' + lbl(x, sy(E) - 10, n, 't h') + lbl(x, sy(E) + 17, v)
    for (xa, Ea, *_), (xb, Eb, *_), c in zip(lv, lv[1:], ['Complex I', 'Complex III', 'Complex IV']):
        b += arr(xa + 47, sy(Ea) + 4, xb - 47, sy(Eb) - 4, True)
        mx, my = (xa + xb) / 2 + 10, (sy(Ea) + sy(Eb)) / 2
        b += lbl(mx - 16, my + 14, c, 't', 'end') + lbl(mx - 16, my + 29, 'pumps H⁺ out', 'm', 'end')
    b += f'<line x1="240" y1="{sy(0.0) + 92:.1f}" x2="250" y2="{sy(0.0) + 30:.1f}" class="ln" marker-end="ARROW"/>' + lbl(150, sy(0.0) + 108, 'FADH₂ enters here via Complex II,', 'm', 'start') + lbl(150, sy(0.0) + 122, 'skipping Complex I: ≈ 6 H⁺ instead of 10', 'm', 'start')
    b += f'<line x1="620" y1="{sy(-0.32):.1f}" x2="620" y2="{sy(0.82):.1f}" class="dash"/>'
    b += lbl(612, sy(-0.32) + 40, 'total drop 1.14 V', 't', 'end') + lbl(612, sy(-0.32) + 56, '= 220 kJ/mol for 2 e⁻', 'm', 'end')
    return raw(b, 640, 310, 'The electron transport chain as a staircase of redox potentials. Electrons from NADH fall 1.14 V to oxygen in steps; Complexes I, III and IV each use their drop to pump protons, about 10 per NADH. FADH₂ joins at ubiquinone, so it skips the first drop and pumps only about 6.')


F['d4-6'] = [F['d4-6'][0], _etc(), F['d4-6'][1]]


# ---- d4-7 photosynthesis
def _chloro():
    b = '<rect x="10" y="10" width="620" height="230" rx="40" class="b"/>' + lbl(320, 30, 'chloroplast', 'm')
    b += box(40, 60, 230, 150, 'Light reactions', 'thylakoid membranes', hl=True)
    b += box(370, 60, 230, 150, 'Calvin cycle', 'stroma', hl=True)
    b += arr(275, 105, 365, 105, True) + lbl(320, 98, 'ATP, NADPH')
    b += arr(365, 165, 275, 165) + lbl(320, 158, 'ADP, NADP⁺')
    b += arr(120, 285, 120, 214) + lbl(120, 300, 'light + H₂O')
    b += arr(195, 214, 195, 285) + lbl(195, 300, 'O₂ released')
    b += arr(445, 285, 445, 214) + lbl(445, 300, 'CO₂ in')
    b += arr(525, 214, 525, 285) + lbl(525, 300, 'sugar (G3P) out')
    return raw(b, 640, 310, 'The two halves of photosynthesis. The light reactions use light to split water, releasing O₂ and charging the carriers ATP and NADPH; the Calvin cycle spends them to fix CO₂ into sugar and returns ADP and NADP⁺ to be recharged.')


def _zscheme():
    sy = lambda E: 30 + (E + 1.4) / 2.6 * 260
    b = _eaxis(sy, [-1.2, -0.8, -0.4, 0, 0.4, 0.8, 1.2], y0=24, y1=296, label='redox potential E (V), more negative = higher energy')
    P = lambda x, E: (x, sy(E))
    w, p680, p680s, pq, pc, p700, p700s, nadp = P(120, 0.82), P(185, 1.1), P(185, -0.8), P(260, 0.0), P(350, 0.37), P(410, 0.45), P(410, -1.3), P(560, -0.32)
    b += f'<line x1="{w[0]}" y1="{w[1]:.1f}" x2="{p680[0] - 4}" y2="{p680[1] - 2:.1f}" class="ln" marker-end="ARROW"/>' + lbl(w[0], w[1] - 30, 'H₂O → O₂', 't h') + lbl(w[0], w[1] - 14, '+0.82 V')
    b += f'<line x1="{p680[0]}" y1="{p680[1]:.1f}" x2="{p680s[0]}" y2="{p680s[1] + 4:.1f}" class="w" marker-end="ARROW"/>' + lbl(p680[0] - 10, sy(0.25), 'photon 1', 't', 'end') + lbl(p680[0] - 10, sy(0.25) + 15, 'Photosystem II', 'm', 'end')
    b += f'<polyline points="{p680s[0]},{p680s[1]:.1f} {pq[0]},{pq[1]:.1f} {pc[0]},{pc[1]:.1f} {p700[0] - 3},{p700[1] - 1:.1f}" class="al" marker-end="AARROW" style="fill:none"/>'
    b += lbl(pq[0] - 10, pq[1] + 62, 'plastoquinone, cytochrome b₆f:', 'm', 'start') + lbl(pq[0] - 10, pq[1] + 77, 'downhill, pumps H⁺ into thylakoid', 'm', 'start')
    b += f'<line x1="{p700[0]}" y1="{p700[1]:.1f}" x2="{p700s[0]}" y2="{p700s[1] + 4:.1f}" class="w" marker-end="ARROW"/>' + lbl(p700[0] + 10, sy(-0.55), 'photon 2', 't', 'start') + lbl(p700[0] + 10, sy(-0.55) + 15, 'Photosystem I', 'm', 'start')
    b += f'<line x1="{p700s[0]}" y1="{p700s[1]:.1f}" x2="{nadp[0] - 4}" y2="{nadp[1] - 2:.1f}" class="al" marker-end="AARROW"/>' + lbl(nadp[0], nadp[1] + 20, 'NADP⁺ → NADPH', 't h') + lbl(nadp[0], nadp[1] + 35, '−0.32 V')
    for p in (w, p680, p680s, pq, pc, p700, p700s, nadp):
        b += f'<circle cx="{p[0]}" cy="{p[1]:.1f}" r="4" class="mf"/>'
    return raw(b, 640, 306, 'The Z-scheme. Each electron is lifted twice by light (red arrows), once at each photosystem, and falls downhill in between, pumping protons. Overall it climbs from water at +0.82 V to NADPH at −0.32 V; two photons per electron means 8 photons per O₂.')


def _calvin():
    b = ''
    b += box(230, 10, 180, 50, '3 CO₂ in', 'fixed by RuBisCO', hl=True)
    b += box(420, 110, 200, 54, '6 three-carbon acids', 'reduced using 6 ATP + 6 NADPH')
    b += box(230, 210, 180, 50, '6 G3P', '3-carbon sugar')
    b += box(20, 110, 200, 54, '3 RuBP (5-carbon)', 'regenerated using 3 ATP')
    b += box(440, 226, 190, 62, '1 G3P profit', '→ glucose, sucrose, starch', hl=True)
    b += arr(410, 45, 490, 108, True) + arr(520, 166, 412, 225, True) + arr(228, 235, 130, 166, True) + lbl(175, 252, '5 G3P recycled') + arr(120, 108, 228, 45, True)
    b += arr(412, 245, 438, 252)
    b += lbl(320, 132, 'per 3 CO₂:', 't h') + lbl(320, 150, '9 ATP + 6 NADPH') + lbl(320, 166, '(3 ATP + 2 NADPH per CO₂)')
    return raw(b, 640, 296, 'Calvin cycle bookkeeping for 3 turns. Three CO₂ make six G3P; five are rearranged back into three RuBP to keep the cycle going and one is profit. Six CO₂, one glucose, cost 18 ATP and 12 NADPH.')


F['d4-7'] = [_chloro(), _zscheme(), _calvin(),
             bars([('ideal red light, 8 photons per CO₂', 34), ('solar panel', 20), ('C₄ plant, full sunlight (max)', 6), ('C₃ plant, full sunlight (max)', 4.6), ('typical crop over a season', 1.5, '(1–2%)')],
                  'Photosynthetic efficiency. Even under ideal red light the chemistry captures about 34% (2870 kJ stored from 8450 kJ of photons per glucose); unusable wavelengths, reflection, photorespiration and saturation cut full sunlight to a few percent.', unit='%', hl=(1,))]


# ---- d4-8 DNA replication
def _meselson():
    b = ''
    yl, yi, yh = 80, 120, 160
    for y, t in [(yl, 'light (¹⁴N/¹⁴N)'), (yi, 'intermediate'), (yh, 'heavy (¹⁵N/¹⁵N)')]:
        b += lbl(150, y + 4, t, 'm', 'end') + f'<line x1="158" y1="{y}" x2="618" y2="{y}" class="gr"/>'
    cols = [(200, 'start', {yh: 1}), (290, '1 generation', {yi: 1}), (380, '2 generations', {yi: .5, yl: .5}), (470, '3 generations', {yi: .25, yl: .75}), (575, 'if conservative', {yh: .5, yl: .5})]
    for x, t, bands in cols:
        b += f'<rect x="{x - 28}" y="40" width="56" height="160" rx="10" class="b"/>' + lbl(x, 222, t, 't' if x < 540 else 'm')
        for y, f in bands.items():
            cls = 'barw' if x > 540 else 'bar'
            b += f'<rect x="{x - 22}" y="{y - 1.5 - 5 * f:.1f}" width="44" height="{3 + 10 * f:.1f}" rx="2" class="{cls}"/>'
            b += lbl(x + 26, y - 9, f'{f:.0%}', 'm', 'end') if f < 1 else ''
    b += lbl(575, 238, '(1 generation)', 'm')
    b += '<line x1="525" y1="34" x2="525" y2="244" class="dash"/>'
    return raw(b, 640, 250, 'Meselson and Stahl\'s result. Heavy DNA shifted to light medium gives one intermediate band after one generation, then intermediate plus light (50 : 50, then 25 : 75), never heavy again. Conservative copying (right, red) would have kept a heavy band beside a light one.')


def _fork():
    b = ''
    # parental duplex
    b += '<line x1="400" y1="120" x2="620" y2="120" class="ln" style="stroke-width:2.5"/><line x1="400" y1="140" x2="620" y2="140" class="ln" style="stroke-width:2.5"/>'
    for i in range(14):
        x = 410 + i * 15; b += f'<line x1="{x}" y1="121" x2="{x}" y2="139" class="gr"/>'
    b += lbl(630, 124, '3′', 'm', 'start') + lbl(630, 144, '5′', 'm', 'start')
    # template arms
    b += '<path d="M 400 120 C 375 120, 365 70, 335 70 L 30 70" class="ln" style="stroke-width:2.5;fill:none"/>'
    b += '<path d="M 400 140 C 375 140, 365 190, 335 190 L 30 190" class="ln" style="stroke-width:2.5;fill:none"/>'
    b += lbl(20, 74, '5′', 'm', 'end') + lbl(20, 194, '3′', 'm', 'end')
    # leading strand
    b += '<line x1="30" y1="178" x2="330" y2="178" class="al" marker-end="AARROW"/>' + lbl(30, 168, '5′', 'm', 'start')
    b += lbl(180, 214, 'leading strand: made continuously, toward the fork', 't')
    # lagging strand fragments
    for x0, x1 in [(40, 125), (135, 220), (230, 312)]:
        b += f'<line x1="{x1 - 10}" y1="82" x2="{x0}" y2="82" class="al" marker-end="AARROW"/><line x1="{x1 - 10}" y1="82" x2="{x1}" y2="82" class="w" style="stroke-width:4"/>'
    b += '<line x1="318" y1="82" x2="330" y2="82" class="w" style="stroke-width:4"/>'
    b += lbl(30, 34, 'lagging strand: Okazaki fragments (100–200 nt), made away from the fork', 't', 'start')
    b += lbl(345, 58, 'RNA primer', 'm', 'start') + '<line x1="343" y1="56" x2="326" y2="78" class="ln"/>'
    b += lbl(130, 110, 'ligase seals gaps', 'm') + '<line x1="130" y1="100" x2="130" y2="87" class="ln"/>'
    # helicase and direction
    b += '<circle cx="398" cy="130" r="13" class="a"/>' + lbl(418, 166, 'helicase', 'm', 'start')
    b += arr(470, 98, 560, 98, True) + lbl(515, 90, 'fork moves', 'm')
    b += lbl(565, 166, 'parent double helix', 'm')
    return raw(b, 640, 226, 'A replication fork. Polymerase only builds 5′→3′, so on one template it follows the fork continuously (leading strand), while on the other it must work backwards in short Okazaki fragments, each started from an RNA primer (red) and later joined by ligase.')


_ext('d4-8', _meselson(), _fork(),
     numline(-10.5, -4, [(-5, 'base selection', '1 error in 10⁵', 'm', True), (-7, '+ proofreading', '1 in 10⁷', 'a', False), (-9.5, '+ mismatch repair', '1 in 10⁹ to 10¹⁰', 'a', True)],
             'The three layers of checking multiply. Base selection alone lets about 1 in 10⁵ wrong nucleotides through; proofreading removes 99% of those, and mismatch repair another 99–99.9%, leaving roughly 1 error in 10⁹–10¹⁰, about two new mutations per human cell division.',
             ticks=[(-10, '10⁻¹⁰'), (-9, '10⁻⁹'), (-8, '10⁻⁸'), (-7, '10⁻⁷'), (-6, '10⁻⁶'), (-5, '10⁻⁵'), (-4, '10⁻⁴')], title='errors per base copied', arrows=[(-5, -9.4, 'each layer cuts errors about 100-fold', 160)], H=180, y=80))


# ---- d4-9 transcription
def _m_on_off(th, k, toff=200):
    d = math.log(2) / th
    def f(t):
        if t <= toff: return k / d * (1 - math.exp(-d * t))
        return k / d * (1 - math.exp(-d * toff)) * math.exp(-d * (t - toff))
    return f


def _splice():
    b = ''
    ex = [(40, 90, '1'), (150, 200, '2'), (250, 290, '3'), (350, 400, '4'), (470, 520, '5'), (560, 610, '6')]
    y = 40
    b += lbl(20, y - 14, 'pre-mRNA (exons in boxes, introns as thin line)', 'm', 'start')
    b += f'<line x1="40" y1="{y + 12}" x2="610" y2="{y + 12}" class="ln"/>'
    for x0, x1, n in ex:
        b += f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="24" rx="3" class="{"a" if n in "1346" else "b"}"/>' + lbl((x0 + x1) / 2, y + 16, n, 't h')
    b += arr(320, 72, 320, 100) + lbl(330, 92, 'spliceosome removes introns; cap and poly(A) tail added', 'm', 'start')

    def mrna(yy, keep, title):
        s = lbl(20, yy - 8, title, 'm', 'start') + f'<circle cx="40" cy="{yy + 12}" r="6" class="wf"/>' + lbl(40, yy + 40, 'cap', 'm')
        x = 52
        for x0, x1, n in ex:
            if n not in keep: continue
            w = (x1 - x0) * 1.3
            s += f'<rect x="{x:.0f}" y="{yy}" width="{w:.0f}" height="24" rx="3" class="{"a" if n in "1346" else "b"}"/>' + lbl(x + w / 2, yy + 16, n, 't h')
            x += w
        s += f'<line x1="{x:.0f}" y1="{yy + 12}" x2="{x + 60:.0f}" y2="{yy + 12}" class="w" style="stroke-width:3"/>' + lbl(x + 30, yy + 40, 'AAA… tail', 'm')
        return s
    b += mrna(125, '123456', 'mRNA, variant 1: every exon kept')
    b += mrna(205, '13456', 'mRNA, variant 2: exon 2 skipped → a different protein')
    return raw(b, 640, 262, 'Processing a eukaryotic message. Introns are cut out and exons joined; a cap and poly(A) tail protect the ends. Skipping an optional exon (here exon 2) gives a second mRNA, and a second protein, from the same gene.')


_ext('d4-9', _splice(),
     plot([(_m_on_off(30, 10), '', 'a'), (_m_on_off(5, 10 * 6), '', 'w')],
          'mRNA level after a gene is switched on at t = 0 and off at 200 min, from dm/dt = k − δm. Both messages settle at m = k/δ ≈ 430 (worked example 2), but the unstable one (5-minute half-life) gets there, and disappears, six times faster. Response speed is set by the half-life alone.',
          (0, 400), (0, 500), 'time (min)', 'mRNA molecules per cell', vlines=[(200, 'gene switched off')], hlines=[(433, 'steady state k/δ ≈ 430')],
          pts=[(30, 216, 'a'), (320, 27, 'a')], notes=[(36, 190, 'half-way after one half-life'), (395, 60, '≈ 27 left after 4 half-lives', 'end'), (68, 290, 'half-life 30 min'), (24, 452, 'half-life 5 min')]))


# ---- d4-10 translation
def _frames():
    rows = [('original', ['AUG', 'GCU', 'UGG', 'AAA', 'UAG'], ['Met', 'Ala', 'Trp', 'Lys', 'stop'], (), ''),
            ('(a) GCU → GCC', ['AUG', 'GCC', 'UGG', 'AAA', 'UAG'], ['Met', 'Ala', 'Trp', 'Lys', 'stop'], (1,), 'silent: same protein'),
            ('(b) UGG → UGA', ['AUG', 'GCU', 'UGA'], ['Met', 'Ala', 'stop'], (2,), 'nonsense: 2-amino-acid stub'),
            ('(c) G inserted', ['AUG', 'GGC', 'UUG', 'GAA', 'AUA', 'G…'], ['Met', 'Gly', 'Leu', 'Glu', 'Ile', '…'], (1, 2, 3, 4, 5), 'frameshift')]
    b = ''
    for r, (name, cod, aa, hl, note) in enumerate(rows):
        y = 10 + r * 60
        b += lbl(118, y + 19, name, 't h', 'end')
        for i, (c, a) in enumerate(zip(cod, aa)):
            x = 128 + i * 58
            b += f'<rect x="{x}" y="{y}" width="54" height="26" rx="4" class="{"a" if i in hl else "b"}"/>' + lbl(x + 27, y + 18, c, 't') + lbl(x + 27, y + 42, a, 'm')
        if note: b += lbl(128 + len(cod) * 58 + 6, y + 18, note, 'm', 'start')
    return raw(b, 640, 250, 'Worked example 2, codon by codon. A third-letter change can be silent; a change that creates a stop codon truncates the protein; one inserted letter shifts the reading frame so every later codon is read wrongly (highlighted).')


_errp = plot([(lambda n: 100 * math.exp(-n / 1e4), 'error rate 1 in 10⁴', 'a', 4300), (lambda n: 100 * math.exp(-n / 1e3), 'ten times sloppier: 1 in 10³', 'w', 1650)],
             'Chance that a protein comes out with no errors, (1 − p)ⁿ ≈ e^(−n p). At the real rate of about 1 error in 10⁴ amino acids, 97% of 300-residue proteins are perfect but only 74% of 3000-residue ones; ten times more errors would make long proteins mostly faulty.',
             (0, 5000), (0, 100), 'protein length n (amino acids)', 'error-free molecules (%)', xticks=[0, (1000, '1000'), (2000, '2000'), (3000, '3000'), (4000, '4000'), (5000, '5000')],
             pts=[(300, 97, 'a'), (3000, 74.1, 'a')], notes=[(330, 86, '300 aa: 97%'), (3050, 80, '3000 aa: 74%')])
F['d4-10'] = [F['d4-10'][0], F['d4-10'][1], _errp, _frames()]


# ---- d4-11 gene regulation
_hill = lambda n, K=10: (lambda u: 100 * (10 ** (u - 1)) ** n / (K ** n + (10 ** (u - 1)) ** n))


def _motifs():
    b = ''
    def node(x, y, t, hl=False):
        return f'<circle cx="{x}" cy="{y}" r="17" class="{"a" if hl else "b"}"/>' + lbl(x, y + 4, t, 't h')
    def rep(x1, y1, x2, y2):
        dx, dy = x2 - x1, y2 - y1; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" class="w"/><line x1="{x2 - uy * 8:.1f}" y1="{y2 + ux * 8:.1f}" x2="{x2 + uy * 8:.1f}" y2="{y2 - ux * 8:.1f}" class="w"/>'
    pw = 160
    titles = [('Self-repression', 'steady level, faster response'), ('Delayed feedback', 'oscillation: the ≈ 24 h clock'),
              ('Positive feedback', 'bistable switch: memory'), ('Feed-forward loop', 'ignores brief pulses')]
    for i, (t, s) in enumerate(titles):
        x0 = i * pw
        b += f'<rect x="{x0 + 4}" y="4" width="{pw - 8}" height="190" rx="8" class="b"/>' + lbl(x0 + pw / 2, 24, t, 't h') + lbl(x0 + pw / 2, 182, s, 'm')
    # 1 negative autoregulation
    b += node(80, 110, 'X') + '<path d="M 70 95 C 55 55, 105 55, 90 95" class="w" style="fill:none"/>' + '<line x1="82" y1="97" x2="98" y2="93" class="w"/>'
    # 2 delayed feedback
    b += node(200, 110, 'gene') + node(280, 110, 'PER') + arr(218, 110, 261, 110) + '<path d="M 280 92 C 270 55, 210 55, 200 90" class="w" style="fill:none"/>' + '<line x1="192" y1="89" x2="208" y2="91" class="w"/>' + lbl(240, 62, 'slow: delay', 'm')
    b += '<polyline points="' + ' '.join(f'{185 + k * 1.1:.1f},{150 - 10 * math.sin(k / 9):.1f}' for k in range(100)) + '" class="al" style="fill:none"/>'
    # 3 positive feedback
    b += node(400, 110, 'X', True) + '<path d="M 390 95 C 375 55, 425 55, 410 93" class="al" style="fill:none" marker-end="AARROW"/>'
    # 4 feed-forward
    b += node(510, 70, 'A') + node(590, 110, 'B') + node(510, 145, 'C', True) + arr(527, 78, 573, 101) + arr(510, 88, 510, 126) + arr(575, 120, 527, 138)
    b += lbl(630, 150, 'C needs A and B', 'm', 'end')
    return raw(b, 640, 200, 'Four recurring wiring patterns. Blunt red ends mean repression, arrows mean activation. A factor that represses itself holds a steady level; repression after a delay makes a rhythm; self-activation locks a cell into one of two states; and a feed-forward loop responds only to a signal that lasts long enough for B to build up.')


_ext('d4-11',
     plabel(plot([(_hill(1), '', 'm'), (_hill(2), '', 'a'), (_hill(4), '', 'w')],
          'Occupancy θ = xⁿ/(Kⁿ + xⁿ) with K = 10 nM (worked example 2), on a log scale of activator concentration. Going from 10% to 90% on takes an 81-fold rise for n = 1 (1.1 → 90 nM), 9-fold for n = 2 (3.3 → 30 nM) and only 3-fold for n = 4: cooperativity turns a dimmer into a switch.',
          (0, 4), (0, 100), 'activator concentration (nM)', 'site occupied (%)', xticks=[(0, '0.1'), (1, '1'), (2, '10'), (3, '100'), (4, '1000')],
          hlines=[(10, '10%'), (90, '90%')], pts=[(1 + math.log10(1.11), 10, 'm'), (1 + math.log10(90), 90, 'm'), (1 + math.log10(3.33), 10, 'a'), (1 + math.log10(30), 90, 'a')]),
          (0, 4), (0, 100), [(2.2, 94, 'n = 4: 3-fold', 'w', 'end'), (2.6, 55, 'n = 2: 9-fold', 'a'), (3.1, 70, 'n = 1: 81-fold', 'm')]),
     _motifs())
