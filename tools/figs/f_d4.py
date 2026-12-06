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
