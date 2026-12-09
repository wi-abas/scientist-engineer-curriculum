import math, random
from dg import *

F = {}

# ---- helpers for hand-drawn figures
MONO = 'style="font-family:var(--f-mono)"'


def cells(x, y, letters, w=26, h=26, hl=(), warn=(), mono=True, cls='t h'):
    """Row of letter boxes; hl: indices filled with accent; warn: indices outlined in warn colour."""
    o = ''
    for i, c in enumerate(letters):
        o += f'<rect x="{x + i * w:.1f}" y="{y:.1f}" width="{w - 2}" height="{h}" rx="3" class="{"a" if i in hl else "b"}"/>'
        if i in warn:
            o += f'<rect x="{x + i * w:.1f}" y="{y:.1f}" width="{w - 2}" height="{h}" rx="3" class="w"/>'
        o += f'<text x="{x + i * w + (w - 2) / 2:.1f}" y="{y + h / 2 + 4.5:.1f}" class="{cls}" text-anchor="middle" {MONO if mono else ""}>{esc(c)}</text>'
    return o


def T(x, y, s, cls='t', anchor='start', extra=''):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}" {extra}>{esc(s)}</text>'


def L_(x1, y1, x2, y2, cls='ln', arrow=None):
    m = f' marker-end="{arrow}"' if arrow else ''
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}"{m}/>'

F['d8-1'] = grid(['GenBank / ENA', 'UniProt', 'PDB', 'Ensembl', 'GEO / ArrayExpress'], ['Holds', 'Typical format'],
                 [['DNA sequences', 'FASTA, GenBank'], ['protein sequences and function', 'FASTA, text'], ['3-D structures', 'PDB, mmCIF'], ['annotated genomes', 'GTF/GFF, FASTA'], ['expression data', 'count matrices, SOFT']],
                 'Core biological databases and the file formats you will meet in each.')
F['d8-2'] = raw('''
<rect x="10" y="10" width="620" height="112" rx="6" class="b"/>
<text x="24" y="38" class="t h" style="font-family:var(--f-mono)">@read_001</text><text x="616" y="38" class="m" text-anchor="end">1 · header, starts with @</text>
<text x="24" y="62" class="t" style="font-family:var(--f-mono)">GATTTGGGGTTCAAAGCAGT</text><text x="616" y="62" class="m" text-anchor="end">2 · sequence</text>
<text x="24" y="86" class="t" style="font-family:var(--f-mono)">+</text><text x="616" y="86" class="m" text-anchor="end">3 · separator</text>
<text x="24" y="110" class="t" style="font-family:var(--f-mono)">!''*((((***+))%%%++)</text><text x="616" y="110" class="m" text-anchor="end">4 · quality, one character per base</text>
''', 640, 132, "One FASTQ record is four lines. Each quality character encodes a Phred score Q = ASCII − 33, and Q relates to error probability as P = 10^(−Q/10): Q30 means a 1 in 1000 chance the base is wrong. FASTA keeps only lines 1 and 2, with > instead of @.")
F['d8-3'] = flow([('DNA 5′→3′', 'ATG GCC TTA'), ('Reverse complement', 'TAA GGC CAT'), ('Transcribe', 'AUG GCC UUA'), ('Translate', 'Met – Ala – Leu')],
                 'Basic sequence operations. Every one is a few lines of code, and Biopython has them built in.')
F['d8-4'] = grid(['sequence 1', 'match?', 'sequence 2'], [str(i) for i in range(1, 8)],
                 [list('GATTACA'), ['✓', '✓', 'gap', '✓', '✓', '✓', '✓'], list('GA-TACA')],
                 'A pairwise alignment with one gap. Alignment algorithms score matches (+), mismatches (−) and gaps (−, larger penalty), then find the arrangement with the best total. BLAST uses short exact "seed" matches to make this fast across whole databases.',
                 hl={(1, 2)})
F['d8-5'] = flow([('Sequence reads', 'millions of short fragments'), ('Find overlaps', 'k-mers, de Bruijn or overlap graph'), ('Contigs', 'continuous stretches'), ('Scaffolds', 'order contigs using long reads or pairs'), ('Annotate', 'find genes, repeats, functions')],
                 'Genome assembly and annotation. Repeats longer than the reads are the main obstacle, which is why long-read sequencing changed the field.')
F['d8-7'] = flow([('FASTQ reads', ''), ('Quality control', 'FastQC, trim adapters'), ('Align or pseudo-align', 'STAR, Salmon'), ('Count per gene', 'count matrix'), ('Normalise', 'library size, composition'), ('Analyse', 'differential expression, clustering')],
                 'The bulk RNA-seq pipeline from raw reads to biology.')
random.seed(11)
_v = []
for _ in range(260):
    lfc = random.gauss(0, 1.1); p = min(0.999, max(1e-12, math.exp(-abs(lfc) * random.uniform(0.5, 6))))
    _v.append((lfc, -math.log10(p)))
F['d8-8'] = plot([], 'A volcano plot. Each dot is a gene: x is the fold change between conditions, y is how significant it is. Genes in the top corners (big change and small p-value) are the interesting hits.',
                 (-4, 4), (0, 14), 'log₂ fold change', '−log₁₀ p-value',
                 pts=[(x, y, 'w' if (abs(x) > 1 and y > 2) else 'm') for x, y in _v], vlines=[(-1, ''), (1, '')], hlines=[(2, 'p = 0.01')])
random.seed(5)
_cl = [(cx + random.gauss(0, 0.6), cy + random.gauss(0, 0.6), c) for cx, cy, c in [(2, 7, 'a'), (7, 7.5, 'w'), (5, 2.5, 'm')] for _ in range(40)]
F['d8-11'] = plot([], 'Cells in a 2-D embedding (UMAP), coloured by cluster. Each cluster is then named by its marker genes, e.g. high CD3E → T cells. Clusters are a hypothesis about cell types, not proof.',
                  (0, 10), (0, 10), 'UMAP 1', 'UMAP 2', pts=[(x, y, c) for x, y, c in _cl], xticks=[], yticks=[],
                  notes=[(2, 9.3, 'T cells (CD3E)', 'middle'), (7, 9.6, 'B cells (MS4A1)', 'middle'), (5, 0.4, 'monocytes (CD14)', 'middle')])
F['d8-12'] = raw('''
<rect x="40" y="40" width="130" height="44" rx="8" class="a"/><text x="105" y="67" class="t h" text-anchor="middle">TF A</text>
<rect x="260" y="40" width="130" height="44" rx="8" class="b"/><text x="325" y="67" class="t h" text-anchor="middle">gene B</text>
<rect x="470" y="40" width="130" height="44" rx="8" class="b"/><text x="535" y="67" class="t h" text-anchor="middle">gene C</text>
<rect x="260" y="170" width="130" height="44" rx="8" class="a"/><text x="325" y="197" class="t h" text-anchor="middle">TF D</text>
<line x1="172" y1="62" x2="256" y2="62" class="al" marker-end="AARROW"/><text x="214" y="54" class="m" text-anchor="middle">activates</text>
<line x1="392" y1="62" x2="466" y2="62" class="al" marker-end="AARROW"/>
<line x1="150" y1="86" x2="290" y2="166" class="al" marker-end="AARROW"/>
<line x1="360" y1="166" x2="500" y2="90" class="w"/><line x1="492" y1="84" x2="508" y2="98" class="w"/><text x="470" y="150" class="m">represses</text>
''', 640, 225, 'A small gene regulatory network. Transcription factors (TFs) switch target genes on or off; combinations of such motifs create switches, oscillators and memory.')
F['d8-13'] = grid(['in the pathway', 'not in the pathway'], ['your gene list', 'rest of genome'], [['k = 12', 'K − k = 88'], ['n − k = 188', 'N − K − n + k = 19,712']],
                  'The 2×2 table behind over-representation analysis: is the pathway (K = 100 genes) more common in your list (n = 200) than chance predicts (≈ 1 expected)? A hypergeometric or Fisher test answers that; correct for testing thousands of pathways.', hl={(0, 0)})
F['d8-14'] = tree('Gene Ontology', [('Biological process', ['what it helps do', 'e.g. "DNA repair"']), ('Molecular function', ['what it does biochemically', 'e.g. "kinase activity"']), ('Cellular component', ['where it acts', 'e.g. "nucleus"'])],
                  'GO has three separate vocabularies. Each is a hierarchy from general to specific terms, and a gene can be annotated with many terms.')
F['d8-15'] = flow([('Aligned reads (BAM)', ''), ('Call variants', 'GATK, DeepVariant → VCF'), ('Filter', 'depth, quality, strand bias'), ('Annotate', 'gene, effect, population frequency'), ('Interpret', 'ACMG categories: benign → pathogenic')],
                  'From reads to interpreted variants. Most variants in a genome are common and harmless; interpretation is about finding the few that matter.')
F['d8-16'] = flow([('Proteins', 'from cells or tissue'), ('Digest', 'trypsin → peptides'), ('LC separation', ''), ('Mass spectrometry', 'MS1 mass, MS2 fragments'), ('Database search', 'match spectra → peptides → proteins')],
                  'Bottom-up proteomics: proteins are identified and quantified from their peptides.')
F['d8-17'] = flow([('Sequence', ''), ('Search for relatives', 'multiple sequence alignment'), ('Neural network', 'AlphaFold-style: evolution + geometry'), ('3-D structure', 'with per-residue confidence (pLDDT)')],
                  'Modern structure prediction learns from co-evolution: residues that mutate together tend to touch in 3-D.', hl=(3,))
F['d8-18'] = plot([(lambda x: 3 * math.exp(-((x - 1) / 0.7) ** 2) + 2.2 * math.exp(-((x - 4) / 0.5) ** 2) + 2.8 * math.exp(-((x - 7.5) / 0.9) ** 2) - 0.6 * x + 6, '', 'a')],
                  'A folding energy landscape drawn in one dimension. Unfolded chains (left) roll downhill toward the native fold (lowest point), sometimes getting stuck in misfolded traps along the way.',
                  (0, 9), (0, 10), 'folding progress', 'free energy', xticks=[], yticks=[], notes=[(0.2, 8.6, 'unfolded'), (8.9, 1.3, 'native fold', 'end'), (2.75, 3.3, 'misfolded trap', 'middle')])
F['d8-19'] = compare([('Compare structures', ['Superpose and measure RMSD', 'Similar folds can hide in different sequences']), ('Find binding sites', ['Pockets, conserved surfaces', 'Docking small molecules']), ('Simulate', ['Molecular dynamics', 'Flexibility and allostery'])],
                     'What structural bioinformatics does with a 3-D structure once you have it.')
F['d8-20'] = raw('''
<path d="M40,140 H120 V60 H420" class="ln"/><path d="M120,140 V220 H260" class="ln"/><path d="M260,220 V185 H420" class="ln"/><path d="M260,220 V255 H420" class="ln"/>
<path d="M420,60 H500 V35 H600" class="ln"/><path d="M500,60 V85 H600" class="ln"/>
<text x="606" y="39" class="t">human</text><text x="606" y="89" class="t">chimpanzee</text><text x="426" y="189" class="t">mouse</text><text x="426" y="259" class="t">rat</text>
<text x="270" y="52" class="m" text-anchor="middle">human–chimp split ≈ 6 million years ago at the next node →</text>
<circle cx="120" cy="140" r="4" class="af"/><text x="112" y="132" class="m" text-anchor="end">root</text>
''', 700, 275, 'A phylogenetic tree. Branch points are shared ancestors; branch lengths can represent time or amount of change. Humans and chimpanzees share a more recent ancestor with each other than with rodents.')
F['d8-21'] = flow([('Environmental sample', 'soil, gut, ocean'), ('Extract all DNA', ''), ('Sequence', '16S amplicons or whole shotgun'), ('Classify reads', 'Kraken2, MetaPhlAn'), ('Community profile', 'who is there and what genes they carry')],
                  'Metagenomics studies whole microbial communities without culturing them; most microbes cannot be grown in the lab.')
F['d8-22'] = flow([('Tissue section', 'on a barcoded slide'), ('Capture RNA', 'each spot records its position'), ('Sequence', ''), ('Map back', 'expression per spot over the image'), ('Analyse', 'spatial domains, cell neighbourhoods')],
                  'Spatial transcriptomics keeps the location that single-cell methods lose when they dissociate tissue.')
F['d8-23'] = flow([('Guide library', 'thousands of sgRNAs, several per gene'), ('Transduce cells', 'one guide per cell'), ('Apply selection', 'drug, time, sorting'), ('Sequence guides', 'count each before and after'), ('Score genes', 'MAGeCK: depleted or enriched?')],
                  'A pooled CRISPR knockout screen. Guides that drop out point to genes the cells need under that condition.')
F['d8-26'] = compare([('DNA / genome models', ['Learn from genomes across species', 'Predict regulatory effects of variants']), ('Protein language models', ['Learn from millions of sequences', 'Embeddings predict structure and function']), ('Single-cell models', ['Learn from millions of cells', 'Cell-type annotation, perturbation prediction'])],
                     'Biological foundation models: pretrain on huge unlabelled data, then fine-tune for specific tasks, as in language AI.')
F['d8-27'] = flow([('Baseline cell state', 'expression profile'), ('Perturbation', 'gene knockout or compound'), ('Model', 'predicts the new profile'), ('Compare', 'with held-out experiments'), ('Prioritise', 'which experiments to run next')],
                  'Perturbation modelling: predict how cells respond to interventions before testing them. Generalising to unseen perturbations is the hard part.')
F['d8-28'] = compare([('Early integration', ['Concatenate all features', 'Simple; dominated by the biggest data type']), ('Intermediate', ['Learn a shared latent space', 'MOFA, multi-modal autoencoders']), ('Late integration', ['Model each omic separately', 'Combine predictions at the end'])],
                     'Three strategies for combining genomics, transcriptomics, proteomics and more.')
F['d8-29'] = flow([('Raw data', 'with metadata'), ('Pipeline', 'Snakemake / Nextflow'), ('Pinned environment', 'conda, containers'), ('Figures', 'generated by code'), ('Archive', 'code + data with DOIs')],
                  'A reproducible bioinformatics analysis: someone else can rerun it and get the same figures.')


# ======================================================================= extra figures (build-up lessons)
# ---- d8-3 sequence analysis
def _d8_3_strands():
    w = 36; x0 = 70; o = ''
    o += L_(x0, 22, x0 + 6 * w - 4, 22, 'al', 'AARROW') + T(x0 + 3 * w, 15, 'top strand read 5′ → 3′', 'm', 'middle')
    o += T(x0 - 10, 50, '5′', 't h', 'end') + cells(x0, 32, 'ATGCGT', w=w) + T(x0 + 6 * w + 4, 50, '3′', 't h')
    for i in range(6):
        cx = x0 + i * w + (w - 2) / 2
        o += L_(cx, 60, cx, 88, 'gr')
    o += T(x0 + 6 * w + 4, 79, 'A–T, G–C pairs', 'm')
    o += T(x0 - 10, 108, '3′', 't h', 'end') + cells(x0, 90, 'TACGCA', w=w) + T(x0 + 6 * w + 4, 108, '5′', 't h')
    o += L_(x0 + 6 * w - 4, 128, x0, 128, 'w', 'ARROW') + T(x0 + 3 * w, 145, 'bottom strand runs the other way', 'm', 'middle')
    X = 380
    o += T(X, 40, 'complement each base', 'm') + cells(X, 46, 'TACGCA', w=w)
    o += L_(X + 3 * w, 76, X + 3 * w, 96, 'ln', 'ARROW') + T(X + 3 * w + 8, 90, 'reverse the order', 'm')
    o += cells(X, 100, 'ACGCAT', w=w, hl=range(6))
    o += T(X, 146, 'reverse complement = what the cell', 'm') + T(X, 160, 'reads on the bottom strand, 5′ → 3′', 'm')
    return raw(o, 640, 168, 'The two strands of DNA pair A with T and G with C and run in opposite directions. To read the partner strand of ATGCGT in its own 5′→3′ direction you complement and then reverse: ACGCAT, not TACGCA.')


_d8_3_orf = plot([(lambda n: (61 / 64) ** n, '', 'a')],
                 'Each random codon avoids the 3 stop codons with probability 61/64, so the chance of a long open frame falls geometrically: a straight line on this log scale. 50 codons survive 9% of the time, 100 codons under 1%, 300 codons essentially never.',
                 (0, 200), (1e-4, 1), 'length of open reading frame (codons)', 'probability in random sequence', logy=True,
                 yticks=[1, 0.1, 0.01, 0.001, 1e-4], xticks=[0, 21, 50, 100, 150, 200], notes=[(112, 0.3, 'P(no stop in n codons) = (61/64)ⁿ')],
                 pts=[(21, (61 / 64) ** 21, 'm', 'mean stop spacing ≈ 21 codons'), (50, (61 / 64) ** 50, 'a', '50 codons: 0.091'), (100, (61 / 64) ** 100, 'a', '100 codons: 0.008')])

_wt = {0: '−1', 1: '0', 3: '+1', 4: '+1.32'}
_cnt = {'A': [0, 4, 0, 3, 4, 0], 'C': [0, 0, 1, 0, 0, 0], 'G': [1, 0, 0, 1, 0, 0], 'T': [3, 0, 3, 0, 0, 4]}
_d8_3_pwm = grid(['A', 'C', 'G', 'T'], [f'position {i}' for i in range(1, 7)],
                 [[_wt[_cnt[b][i]] for i in range(6)] for b in 'ACGT'],
                 'The position weight matrix from the four example sites, as log₂(probability ÷ 0.25) with a pseudocount of 1. Scoring a candidate means adding one cell per column: the highlighted path TATAAT sums to 1 + 1.32 + 1 + 1 + 1.32 + 1.32 = 6.97, the best possible score.',
                 hl={(3, 0), (0, 1), (3, 2), (0, 3), (0, 4), (3, 5)}, corner='letter')
F['d8-3'] = [_d8_3_strands(), _d8_3_orf, _d8_3_pwm]


# ---- d8-4 alignment
def _d8_4_dp():
    xs, ys = '-GAATC', '-GATC'
    Fm = [[0, -2, -4, -6, -8], [-2, 1, -1, -3, -5], [-4, -1, 2, 0, -2], [-6, -3, 0, 1, -1], [-8, -5, -2, 1, 0], [-10, -7, -4, -1, 2]]
    path = [(0, 0), (1, 1), (2, 2), (3, 2), (4, 3), (5, 4)]
    cw, ch, x0, y0 = 48, 32, 60, 34; o = ''
    for j, c in enumerate(ys):
        o += T(x0 + j * cw + cw / 2, y0 - 10, c if c != '-' else '–', 't h', 'middle', MONO)
    o += T(x0 + 2.5 * cw, y0 - 26, 'y = GATC →', 'm', 'middle')
    for i, c in enumerate(xs):
        o += T(x0 - 14, y0 + i * ch + ch / 2 + 5, c if c != '-' else '–', 't h', 'middle', MONO)
        for j in range(5):
            on = (i, j) in path
            o += f'<rect x="{x0 + j * cw + 1}" y="{y0 + i * ch + 1}" width="{cw - 2}" height="{ch - 2}" rx="3" class="{"a" if on else "b"}"/>'
            o += T(x0 + j * cw + cw / 2, y0 + i * ch + ch / 2 + 5, str(Fm[i][j]).replace('-', '−'), 't h' if on else 'm', 'middle')
    o += f'<text transform="translate(18,{y0 + 3 * ch}) rotate(-90)" class="m" text-anchor="middle">x = GAATC</text>'
    for (a, b), (c, d) in zip(path, path[1:]):
        x1, y1 = x0 + b * cw + cw / 2, y0 + a * ch + ch / 2; x2, y2 = x0 + d * cw + cw / 2, y0 + c * ch + ch / 2
        if x1 == x2:
            o += L_(x1 - 15, y1 + 2, x1 - 15, y2 - 4, 'al', 'AARROW')
        else:
            o += L_(x1 + 12, y1 + 7, x2 - 13, y2 - 8, 'al', 'AARROW')
    X = 345
    o += T(X, 52, 'Each cell = best of three moves:', 't h')
    o += T(X, 72, '↘ diagonal: pair xᵢ with yⱼ, add ±1', 'm')
    o += T(X, 90, '↓ down: xᵢ against a gap, −2', 'm')
    o += T(X, 108, '→ right: yⱼ against a gap, −2', 'm')
    o += T(X, 140, 'Traceback from the corner (score 2):', 't h')
    o += cells(X, 150, 'GAATC', w=30) + cells(X, 182, 'GA-TC', w=30, warn=(2,))
    o += T(X + 160, 168, 'x', 'm') + T(X + 160, 200, 'y', 'm')
    o += T(X, 232, '4 matches × (+1) + 1 gap × (−2) = 2', 'm')
    return raw(o, 640, y0 + 6 * ch + 8, 'The Needleman–Wunsch table for GAATC against GATC (match +1, mismatch −1, gap −2). Following the highlighted cells back from the bottom-right corner, the single downward step is where the extra A of x meets a gap.')


_d8_4_e = plot([(lambda s: 1.5e11 * 2 ** -s, '', 'a')],
               'E = mn·2^(−bit score) for a 300-residue query against 5 × 10⁸ residues (mn ≈ 2³⁷). At 37 bits one hit this good is expected by luck; every extra bit halves E, so 50 bits gives about 10⁻⁴ and the convincing threshold of 10⁻⁵ is crossed near 54 bits.',
               (20, 70), (1e-10, 1e6), 'bit score S′', 'E-value (expected chance hits)', logy=True,
               yticks=[1e6, 1e4, 100, 1, 0.01, 1e-4, 1e-6, 1e-8, 1e-10], hlines=[(1, 'E = 1: expected by chance'), (1e-5, 'E = 10⁻⁵: convincing')],
               pts=[(37, 1.5e11 * 2 ** -37, 'w', '37 bits: E ≈ 1'), (50, 1.5e11 * 2 ** -50, 'a', '50 bits: E ≈ 1.3 × 10⁻⁴')])
F['d8-4'] = [F['d8-4'], _d8_4_dp(), _d8_4_e]


# ---- d8-5 assembly
def _d8_5_tiling():
    G0, G1, RL = 70, 620, 60
    starts = [40, 72, 101, 128, 150, 176, 205, 222, 251, 266, 283, 377, 392, 418, 440, 458, 489, 502, 530, 548, 571, 588]
    rows = []; o = ''
    for s in starts:
        for r in range(len(rows)):
            if rows[r] < s - 6: rows[r] = s + RL; break
        else:
            rows.append(s + RL); r = len(rows) - 1
        a, b = max(s, G0), min(s + RL, G1)
        o += f'<rect x="{a:.1f}" y="{14 + r * 12}" width="{b - a:.1f}" height="8" rx="2" class="a"/>'
    yg = 14 + len(rows) * 12 + 10
    o += f'<rect x="{G0}" y="{yg}" width="{G1 - G0}" height="10" rx="2" class="b"/>' + T(G0 - 6, yg + 9, 'genome', 'm', 'end')
    # depth profile
    yb = yg + 62; pts = []
    for x in range(G0, G1 + 1):
        d = sum(1 for s in starts if s <= x < s + RL)
        pts.append((x, yb - d * 9))
    o += '<polyline points="' + ' '.join(f'{x},{y}' for x, y in pts) + '" class="al"/>'
    o += L_(G0, yb, G1, yb, 'ln') + T(G0 - 6, yb - 12, 'depth', 'm', 'end')
    gl, gr_ = 343, 377
    o += f'<rect x="{gl}" y="{yg - 2}" width="{gr_ - gl}" height="14" class="w"/>' + T((gl + gr_) / 2, yb + 16, 'no read here: a gap', 'm', 'middle')
    cov = sum(min(s + RL, G1) - max(s, G0) for s in starts) / (G1 - G0)
    o += T(G1, yb + 16, f'c = NL/G ≈ {cov:.1f}', 'm', 'end')
    return raw(o, 640, yb + 24, 'Reads land at random positions, so depth fluctuates around the average coverage c, and by chance some stretches get no read at all. Higher coverage makes such gaps exponentially rarer.')


_d8_5_cov = plot([(lambda c: math.exp(-c), '', 'a')],
                 'Fraction of the genome covered by no read, e^(−c), against average coverage c. Each extra 1× divides the missing fraction by e ≈ 2.7: 37% at 1×, 0.7% at 5×, 0.005% at 10× (still about 136,000 letters of a 3-billion-letter genome).',
                 (0, 30), (1e-14, 3), 'coverage c (×)', 'fraction never sequenced', logy=True, yticks=[1, 1e-3, 1e-6, 1e-9, 1e-12],
                 pts=[(1, math.exp(-1), 'a', '1×: 37%'), (5, math.exp(-5), 'a', '5×: 0.7%'), (10, math.exp(-10), 'a', '10×: 0.005%'), (30, math.exp(-30), 'w', '30×: about 10⁻¹³')])


def _d8_5_dbg():
    P = {'TA': (50, 60), 'AA': (150, 60), 'AT': (250, 60), 'TG': (370, 60), 'GG': (500, 60), 'GC': (420, 170), 'CC': (310, 205), 'CA': (200, 170)}
    o = ''
    def edge(a, b, lab, bend=0, dlab=(0, -8)):
        (x1, y1), (x2, y2) = P[a], P[b]; dx, dy = x2 - x1, y2 - y1; n = math.hypot(dx, dy); ux, uy = dx / n, dy / n
        sx, sy, ex, ey = x1 + ux * 21, y1 + uy * 21, x2 - ux * 23, y2 - uy * 23
        mx, my = (sx + ex) / 2 - uy * bend, (sy + ey) / 2 + ux * bend
        s = f'<path d="M{sx:.1f},{sy:.1f} Q{mx:.1f},{my:.1f} {ex:.1f},{ey:.1f}" class="al" marker-end="AARROW"/>'
        return s + T((sx + ex) / 2 - uy * bend * 0.55 + dlab[0], (sy + ey) / 2 + ux * bend * 0.55 + dlab[1], lab, 'm', 'middle', MONO)
    o += edge('TA', 'AA', 'TAA') + edge('AA', 'AT', 'AAT') + edge('AT', 'TG', 'ATG', bend=-16) + edge('AT', 'TG', 'ATG', bend=16, dlab=(0, 14))
    o += edge('TG', 'GG', 'TGG') + edge('TG', 'GC', 'TGC', dlab=(20, 0)) + edge('GC', 'CC', 'GCC', dlab=(10, 12)) + edge('CC', 'CA', 'CCA', dlab=(-10, 12)) + edge('CA', 'AT', 'CAT', dlab=(-20, 0))
    x, y = P['GG']
    o += f'<path d="M{x + 14},{y - 15} C{x + 70},{y - 60} {x + 70},{y + 60} {x + 16},{y + 14}" class="al" marker-end="AARROW"/>' + T(x + 62, y + 4, 'GGG', 'm', 'start', MONO)
    for k, (x, y) in P.items():
        o += f'<circle cx="{x}" cy="{y}" r="20" class="{"a" if k in ("AT", "TG") else "b"}"/>' + T(x, y + 5, k, 't h', 'middle', MONO)
    o += T(50, 100, 'start', 'm', 'middle')
    o += T(452, 205, 'the repeat ATG closes', 'm', 'start') + T(452, 219, 'a loop AT → … → AT', 'm', 'start')
    return raw(o, 640, 235, 'The de Bruijn graph of TAATGCCATGGG with k = 3: nodes are 2-mers, each 3-mer is an edge. The repeated ATG becomes two parallel edges from AT to TG. Walking every edge exactly once (TA → AA → AT → TG → GC → CC → CA → AT → TG → GG → GG) spells the genome back.')


def _d8_5_rep():
    o = ''; segs = ['A', 'R', 'B', 'R', 'C', 'R', 'D']; w = [70, 80, 70, 80, 70, 80, 70]
    def row(y, order, lab):
        s = T(10, y + 20, lab, 'm'); x = 110
        for c, ww in zip(order, w):
            s += f'<rect x="{x}" y="{y}" width="{ww - 3}" height="28" rx="4" class="{"a" if c != "R" else "b"}"/>'
            if c == 'R': s += f'<rect x="{x}" y="{y}" width="{ww - 3}" height="28" rx="4" class="w"/>'
            s += T(x + (ww - 3) / 2, y + 19, c, 't h', 'middle'); x += ww
        return s
    o += row(20, segs, 'true genome') + row(100, ['A', 'R', 'C', 'R', 'B', 'R', 'D'], 'also fits')
    # short reads: junction-spanning only
    for x0 in (160, 210, 235, 300, 365, 380, 445, 515):
        o += f'<rect x="{x0}" y="60" width="44" height="7" rx="2" class="mf"/>'
    o += T(110, 82, 'short reads (shorter than R) only ever see one junction, which both orders share', 'm')
    o += f'<rect x="125" y="142" width="200" height="7" rx="2" class="af"/>' + T(330, 150, '← one long read spanning A–R–B settles it', 'm')
    return raw(o, 640, 165, 'Why repeats break assembly. When a repeat R is longer than every read, the reads only show junctions such as A→R or R→C, and two different genome orders share exactly the same junctions. A read longer than R that includes its neighbours is the only thing that tells the orders apart.')


F['d8-5'] = [_d8_5_tiling(), _d8_5_cov, _d8_5_dbg(), _d8_5_rep()]


# ---- d8-6 genomics and comparative genomics
def _loginterp(pts):
    def f(x):
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if x0 <= x <= x1:
                return 10 ** (math.log10(y0) + (math.log10(y1) - math.log10(y0)) * (x - x0) / (x1 - x0))
        return None
    return f


_cost = [(2001, 9.5e7), (2004, 2.0e7), (2007, 8.9e6), (2008, 1.0e6), (2009, 7e4), (2011, 1.0e4), (2014, 4e3), (2015, 1.4e3), (2019, 900), (2024, 300)]
_d8_6_cost = plot([(_loginterp(_cost), '', 'a'), (lambda y: 9.5e7 * 2 ** (-(y - 2001) / 2), '', 'm')],
                  'Approximate cost of sequencing one human genome, in US dollars on a log scale. Until 2007 it fell about as fast as computing got cheaper; when short-read machines arrived it dropped by a factor of about 10,000 in a few years, to a few hundred dollars today.',
                  (2001, 2024), (100, 1e9), 'year', 'cost per genome (US dollars)', logy=True, yticks=[100, 1e3, 1e4, 1e5, 1e6, 1e7, 1e8, 1e9],
                  xticks=[(y, str(y)) for y in (2001, 2005, 2010, 2015, 2020, 2024)], pts=[(c[0], c[1], 'a') for c in _cost],
                  notes=[(2012.5, 3e6, 'halving every 2 years (computer chips)'), (2015.3, 3800, 'cost per human genome')])


def _d8_6_tree():
    o = ''
    o += '<path d="M40,140 H160" class="ln"/><path d="M160,140 V60 H520" class="ln"/><path d="M160,140 V200 H330" class="ln"/>'
    o += '<path d="M330,200 V165 H520" class="ln"/><path d="M330,200 V235 H520" class="ln"/>'
    o += '<circle cx="160" cy="140" r="7" class="af"/>' + T(150, 128, 'speciation', 'm', 'end') + T(150, 158, 'human–mouse split', 'm', 'end')
    o += '<rect x="323" y="193" width="14" height="14" class="wf"/>' + T(325, 186, 'duplication', 'm', 'end') + T(325, 224, 'in an early primate', 'm', 'end')
    o += T(36, 144, 'A', 't h', 'end')
    o = o.replace('H520', 'H460')
    o += T(468, 64, 'mouse A', 't h') + T(468, 169, 'human A1', 't h') + T(468, 239, 'human A2', 't h')
    o +='<path d="M552,60 H562 V165 H552" class="al"/>' + T(570, 116, 'orthologs', 'm')
    o += '<path d="M552,172 H562 V235 H552" class="w"/>' + T(570, 207, 'paralogs', 'm')
    return raw(o, 640, 250, 'A gene tree for example 2. The split at a speciation node (circle) makes orthologs: mouse A and each human copy. The split at the duplication node (square) makes paralogs: human A1 and A2. Orthologs tend to keep the ancestral job; paralogs are free to diverge.')


_pois = lambda k, m: math.exp(-m) * m ** k / math.factorial(k)
_d8_6_pois = plot([(lambda x: _pois(round(x), 30) if x >= -0.5 else None, '', 'm')],
                  'If a 100-letter stretch evolved neutrally, the number of differences would be Poisson with mean 30 (grey). Observing only 5 lies far out in the left tail: P(5 or fewer) ≈ 2 × 10⁻⁸, so mutations there were being removed by purifying selection.',
                  (0, 55), (0, 0.08), 'differences in 100 letters (human vs mouse)', 'probability', notes=[(3, 0.009, 'P(5 or fewer) ≈ 2 × 10⁻⁸')],
                  pts=[(k, _pois(k, 30), 'm') for k in range(10, 51, 2)] + [(5, 0.0, 'w', 'observed: 5')], vlines=[(30, 'neutral expectation 30')])
F['d8-6'] = [_d8_6_cost, _d8_6_tree(), _d8_6_pois]


# ---- d8-7 RNA-seq
def _barpanel(x0, y0, w, h, title, items, mx, fmt, hl=None):
    """Small vertical bar chart. items: (label, value)."""
    o = T(x0 + w / 2, y0 - 30, title, 't h', 'middle')
    n = len(items); bw = w / n * 0.6
    o += L_(x0, y0 + h, x0 + w, y0 + h, 'ln')
    for i, (lab, v) in enumerate(items):
        cx = x0 + w / n * (i + 0.5); bh = h * v / mx
        o += f'<rect x="{cx - bw / 2:.1f}" y="{y0 + h - bh:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="2" class="{"barw" if lab == hl else "bar"}"/>'
        o += T(cx, y0 + h - bh - 5, fmt(v), 'm', 'middle') + T(cx, y0 + h + 16, lab, 't h', 'middle')
    return o


def _d8_7_tpm():
    o = _barpanel(20, 50, 180, 120, 'raw reads', [('A', 1000), ('B', 2000), ('C', 1000)], 2000, lambda v: f'{v:,}', hl='B')
    o += T(222, 100, '÷ length', 'm', 'middle') + T(222, 114, '(1, 5, 2 kb)', 'm', 'middle') + L_(200, 122, 244, 122, 'ln', 'ARROW')
    o += _barpanel(250, 50, 170, 120, 'reads per kilobase', [('A', 1000), ('B', 400), ('C', 500)], 1000, lambda v: f'{v:,}', hl='A')
    o += T(442, 100, 'scale to', 'm', 'middle') + T(442, 114, '10⁶ total', 'm', 'middle') + L_(422, 122, 462, 122, 'ln', 'ARROW')
    o += _barpanel(468, 50, 170, 120, 'TPM', [('A', 526), ('B', 211), ('C', 263)], 526, lambda v: f'{v}k', hl='A')
    return raw(o, 640, 195, 'TPM in two steps for the three-gene example. B has the most reads only because it is five times longer; dividing by length shows A has the most molecules, and rescaling to a million makes the values shares of the transcriptome.')


_th = [0.5]
for _ in range(7): _th.append((60 + 40 * _th[-1]) / 120)
_d8_7_em = plot([(lambda x: 0.75, '', 'i')],
                'EM for the shared reads. Starting from equal abundance (θ = 0.5), each round splits the 40 shared reads in proportion to the current estimate and recomputes θ = (60 + 40θ)/120. The estimate climbs 0.5 → 0.667 → 0.722 → 0.741 … and settles at the self-consistent value 0.75: T1 gets 90 reads, T2 gets 30.',
                (0, 7), (0.45, 0.8), 'EM iteration', 'estimated share of T1, θ', H=260,
                pts=[(i, t, 'a', f'{t:.3f}') for i, t in enumerate(_th) if i < 4] + [(i, t, 'a') for i, t in enumerate(_th) if i >= 4],
                notes=[(6.9, 0.765, 'fixed point θ = 0.75', 'end')])

_d8_7_var = plot([(lambda lm: 1 / 10 ** lm + 0.04, 'total CV² = 1/μ + φ', 'a', 1.75), (lambda lm: 1 / 10 ** lm, 'technical (Poisson) part 1/μ', 'm', 2.3)],
                 'Squared coefficient of variation of a gene\'s count against its mean read count μ, with biological CV 20% (φ = 0.04). Deeper sequencing moves you right along the curve, but past a few hundred reads the total sits on the biological floor, which only more replicates can average down.',
                 (1, 5), (0, 0.15), 'mean reads per gene, μ (log scale)', 'squared CV of the count',
                 xticks=[(1, '10'), (2, '100'), (3, '1,000'), (4, '10,000'), (5, '100,000')], hlines=[0.04], notes=[(1.05, 0.032, 'biological floor φ = 0.04'), (3, 0.05, 'μ = 1,000: 0.041', 'middle'), (4, 0.05, '10× deeper: 0.0401', 'middle')],
                 pts=[(3, 0.041, 'a'), (4, 0.0401, 'w')])
F['d8-7'] = [F['d8-7'], _d8_7_tpm(), _d8_7_em, _d8_7_var]


# ---- d8-8 differential expression
def _d8_8_lfc():
    o = ''; x0, x1 = 60, 600
    fx = lambda f: x0 + (x1 - x0) * f / 4
    lx = lambda l: x0 + (x1 - x0) * (l + 2) / 4
    o += L_(x0, 40, x1, 40, 'ln') + T(x0 - 8, 44, 'fold change', 'm', 'end') + T(x0, 24, '', 'm')
    o += L_(x0, 130, x1, 130, 'ln') + T(x0 - 8, 134, 'log₂ FC', 'm', 'end')
    for f, l, lab in [(0.25, -2, '¼'), (0.5, -1, '½'), (1, 0, '1'), (2, 1, '2'), (4, 2, '4')]:
        c = 'w' if f < 1 else ('a' if f > 1 else 'm')
        o += f'<circle cx="{fx(f):.1f}" cy="40" r="4.5" class="{c}f"/>' + T(fx(f), 28, lab, 't h', 'middle')
        o += f'<circle cx="{lx(l):.1f}" cy="130" r="4.5" class="{c}f"/>' + T(lx(l), 152, (f'{l:+d}' if l else '0').replace('-', '−'), 't h', 'middle')
        o += L_(fx(f), 46, lx(l), 124, 'gr')
    o += T(fx(2.75), 78, '½ and ¼ crowd between 0 and 1,', 'm', 'start') + T(fx(2.75), 92, 'while 2 and 4 spread out', 'm', 'start')
    o += T(lx(0), 176, 'on the log scale, up and down changes of the same size are equally far from 0', 'm', 'middle')
    return raw(o, 640, 184, 'Why fold changes are reported on a log₂ scale. On the ratio scale a halving (0.5) sits much closer to "no change" than a doubling (2); after taking log₂ they become −1 and +1, symmetric around 0.')


_d8_8_nb = plot([(lambda lm: math.log10(10 ** lm + 0.1 * 10 ** (2 * lm)), '', 'a'), (lambda lm: lm, '', 'm')],
                'Variance of a gene\'s count against its mean, both on log scales, with dispersion α = 0.1. Poisson counting noise grows like μ; biological variation adds αμ², which dominates above about 10 reads. At μ = 100 the variance is 1,100 instead of 100.',
                (0, 4), (0, 7), 'mean count μ', 'variance', xticks=[(0, '1'), (1, '10'), (2, '100'), (3, '1,000'), (4, '10,000')],
                yticks=[0, 1, 2, 3, 4, 5, 6, 7], pts=[(2, math.log10(1100), 'a', 'μ = 100: variance 1,100'), (2, 2, 'm', 'Poisson: 100')], notes=[(1.75, 5.4, 'negative binomial: μ + αμ²'), (3.2, 2.7, 'Poisson: variance = μ')])
for _k in range(8):
    _d8_8_nb = _d8_8_nb.replace(f'class="m" text-anchor="end">{_k}</text>', f'class="m" text-anchor="end">10{"⁰¹²³⁴⁵⁶⁷"[_k]}</text>')

_bh = [0.001, 0.008, 0.012, 0.03, 0.04]
_d8_8_bh = plot([(lambda k: 0.005 * k, '', 'a'), (lambda k: 0.005, '', 'i')],
                'Benjamini–Hochberg for the ten example p-values (q = 0.05, m = 10). Sorted p-values are compared with a threshold that rises with rank. The largest rank still under the line is 3, so three genes are reported; Bonferroni\'s flat cut at 0.005 (dashed) keeps only one. Ranks 6–10 (p ≥ 0.2) are off the top of the chart.',
                (0, 10.5), (0, 0.06), 'rank k of sorted p-value', 'p-value', H=280, xticks=list(range(1, 11)),
                pts=[(k + 1, p, 'a' if k < 3 else 'w') for k, p in enumerate(_bh)],
                notes=[(6.3, 0.047, 'BH line k·q/m = 0.005k'), (10.3, 0.0075, 'Bonferroni 0.05/10', 'end'), (3.25, 0.0105, '3 genes pass'), (4.25, 0.031, '0.03 > 0.020: fails')])
_volcano = F['d8-8']
F['d8-8'] = [_d8_8_lfc(), _d8_8_nb, _d8_8_bh, _volcano]


# ---- d8-9 single-cell RNA-seq
def _d8_9_bead():
    o = '<circle cx="62" cy="88" r="44" class="a"/>' + T(62, 84, 'gel bead', 't h', 'middle') + T(62, 100, '(one per cell)', 'm', 'middle')
    umis = ['ACGTTAGC…', 'GGTACCAT…', 'TTCAGGAC…']
    for i, y in enumerate((44, 82, 120)):
        o += L_(100, 88 + (y - 88) * 0.4 + 6, 116, y + 12, 'ln')
        o += f'<rect x="118" y="{y}" width="150" height="24" rx="3" class="a"/>' + T(193, y + 16, 'AACGTCTG…', 't', 'middle', MONO)
        o += f'<rect x="270" y="{y}" width="110" height="24" rx="3" class="b"/>' + T(325, y + 16, umis[i], 't', 'middle', MONO)
        o += f'<rect x="382" y="{y}" width="70" height="24" rx="3" class="b"/>' + T(417, y + 16, 'TTTTT', 't', 'middle', MONO)
        o += f'<path d="M454,{y + 12} q10,-8 20,0 t20,0 t20,0 t20,0" class="w"/>' + T(540, y + 16, 'mRNA (AAAA tail)', 'm')
    o += T(193, 30, 'cell barcode, 16 nt', 't h', 'middle') + T(325, 30, 'UMI, 12 nt', 't h', 'middle') + T(417, 30, 'poly-T', 't h', 'middle')
    o += T(193, 162, 'same on every primer', 'm', 'middle') + T(193, 176, 'of this bead → which cell', 'm', 'middle')
    o += T(325, 162, 'different on each primer', 'm', 'middle') + T(325, 176, '→ which molecule', 'm', 'middle')
    o += T(417, 162, 'grabs the', 'm', 'middle') + T(417, 176, 'mRNA tail', 'm', 'middle')
    # collapse panel
    y0 = 200
    o += T(20, y0 + 14, 'After PCR and sequencing, reads with the same barcode + UMI + gene are copies of one molecule:', 'm')
    rows = [('AACGTCTG', 'ACGTTAGC', 'gene X'), ('AACGTCTG', 'ACGTTAGC', 'gene X'), ('AACGTCTG', 'ACGTTAGC', 'gene X'), ('AACGTCTG', 'GGTACCAT', 'gene X')]
    for i, (b, u, g) in enumerate(rows):
        y = y0 + 28 + i * 20
        o += T(30, y + 12, f'read {i + 1}:  {b} · {u} · {g}', 't', 'start', MONO)
    o += '<path d="M372,' + str(y0 + 30) + ' h10 v54 h-10" class="al"/>' + T(392, y0 + 61, '3 reads, 1 UMI → 1 molecule', 'm')
    o += '<path d="M372,' + str(y0 + 90) + ' h10 v12 h-10" class="al"/>' + T(392, y0 + 100, '1 read → 1 molecule', 'm')
    o += T(392, y0 + 128, 'gene X in this cell: 2 UMIs', 't h')
    return raw(o, 640, y0 + 140, 'Molecular bookkeeping in droplet scRNA-seq. Each primer carries the bead\'s cell barcode, its own random UMI and a poly-T tail that captures mRNA. Sorting reads by barcode assigns them to cells; counting distinct UMIs, not reads, undoes uneven PCR amplification.')


def _d8_9_load():
    pc = lambda l: 1 - math.exp(-l)
    dbl = lambda l: (1 - math.exp(-l) - l * math.exp(-l)) / (1 - math.exp(-l))
    return plot([(lambda l: 100 * pc(l), '', 'a'), (lambda l: 100 * dbl(l), '', 'w')],
                'Poisson loading of cells into droplets. Raising the mean number of cells per droplet λ raises throughput, but the share of cell-containing droplets that hold two or more cells grows almost in step, at about λ/2.',
                (0, 0.4), (0, 35), 'mean cells per droplet, λ', 'percent', H=280,
                pts=[(0.05, 100 * pc(0.05), 'a'), (0.1, 100 * pc(0.1), 'a', '9.5%'), (0.2, 100 * pc(0.2), 'a', '18%'),
                     (0.05, 100 * dbl(0.05), 'w'), (0.1, 100 * dbl(0.1), 'w', '4.9%'), (0.2, 100 * dbl(0.2), 'w', '9.7%')],
                xticks=[0, 0.05, 0.1, 0.2, 0.3, 0.4], notes=[(0.02, 28, 'droplets holding ≥ 1 cell'), (0.25, 8, 'of those, doublets (≈ λ/2)')])


_d8_9_zero = plot([(lambda n: 0.9 ** n, 'capture 10%', 'a', 22), (lambda n: 0.85 ** n, 'capture 15%', 'm', 9)],
                  'Probability that an expressed gene reads zero in one cell, (1 − capture rate)^copies. A gene with 5 copies is missed 59% of the time at 10% capture; even 3 copies at 15% gives a zero in 61% of cells. Only around 50 copies make detection near certain.',
                  (0, 60), (0, 1), 'mRNA copies of the gene in the cell', 'probability of a zero count', H=280,
                  pts=[(5, 0.9 ** 5, 'a', '5 copies: 0.59'), (3, 0.85 ** 3, 'm'), (50, 0.9 ** 50, 'a', '50 copies: 0.005')])
F['d8-9'] = [_d8_9_bead(), _d8_9_load(), _d8_9_zero]


# ---- d8-10 single-cell QC
def _d8_10_qc():
    r = random.Random(3); P = []
    P += [(r.gauss(3.45, 0.18), max(0.5, r.gauss(5, 1.8)), 'a') for _ in range(110)]   # healthy
    P += [(r.gauss(2.85, 0.15), r.uniform(20, 48), 'w') for _ in range(22)]          # damaged
    P += [(r.uniform(1.2, 2.3), r.uniform(0, 18), 'm') for _ in range(30)]           # empty
    P += [(r.gauss(4.05, 0.07), max(0.5, r.gauss(5, 1.5)), 'm') for _ in range(10)]   # doublets
    return plot([], 'Each barcode placed by its total UMIs and mitochondrial share (illustrative). Healthy cells (blue) form the main cloud; damaged cells (red) have lost cytoplasmic mRNA, so fewer UMIs and a high mitochondrial share; empty droplets sit far left; suspected doublets sit at the high-count edge.',
                (1, 4.5), (0, 50), 'total UMIs per barcode (log scale)', 'mitochondrial UMIs (%)', H=300,
                xticks=[(1, '10'), (2, '100'), (3, '1,000'), (4, '10,000')], pts=[(x, y, c) for x, y, c in P],
                hlines=[(15, 'mito cut-off')], vlines=[(2.5, '')],
                notes=[(1.75, 24, 'empty droplets', 'middle'), (2.85, 49, 'damaged cells', 'middle'), (3.1, 12, 'healthy cells', 'middle'), (4.12, 12, 'doublets?', 'middle')])


def _d8_10_mad():
    vals = [2, 3, 3, 4, 5, 5, 6, 30, 45]; x0, x1 = 40, 610; sx = lambda v: x0 + (x1 - x0) * v / 60
    o = L_(x0, 70, x1, 70, 'ln')
    for t in range(0, 61, 10):
        o += L_(sx(t), 70, sx(t), 76, 'ln') + T(sx(t), 90, str(t), 'm', 'middle')
    o += T((x0 + x1) / 2, 108, 'mitochondrial UMIs (%)', 'm', 'middle')
    seen = {}
    for v in vals:
        k = seen.get(v, 0); seen[v] = k + 1
        o += f'<circle cx="{sx(v):.1f}" cy="{62 - k * 10}" r="4.5" class="{"wf" if v > 13.9 else "af"}"/>'
    o += f'<line x1="{sx(13.9):.1f}" y1="14" x2="{sx(13.9):.1f}" y2="70" class="al"/>' + T(sx(13.9) + 5, 22, 'median + 3 MAD = 13.9', 'm') + T(sx(13.9) + 5, 36, 'removes 30 and 45', 'm')
    o += f'<line x1="{sx(57):.1f}" y1="14" x2="{sx(57):.1f}" y2="70" class="w"/>' + T(sx(57) - 5, 22, 'mean + 3 SD ≈ 57', 'm', 'end') + T(sx(57) - 5, 36, 'removes nothing', 'm', 'end')
    o += T(sx(5), 112 + 14, '', 'm')
    return raw(o, 640, 116, 'The nine example cells. The two outliers inflate the standard deviation so much that a mean-based cut-off sits above them; the median and MAD ignore them, so the robust cut-off at 13.9% catches both.')


def _knee(lr):
    r = 10 ** lr
    return 3.8 - 0.25 * lr / 4 - 2.3 / (1 + (8000 / r) ** 5) - 0.2 * max(0, lr - 4.5)


_d8_10_knee = plot([(_knee, '', 'a')],
                   'Barcodes ranked by total UMIs, both axes on log scales (illustrative). Real cells form the plateau of a few thousand UMIs; at the knee the curve drops by about a hundredfold to droplets holding only ambient RNA. EmptyDrops tests the borderline barcodes near the knee rather than cutting at a fixed count.',
                   (0, 5.5), (0.5, 4.5), 'barcode rank', 'total UMIs', H=280,
                   xticks=[(0, '1'), (1, '10'), (2, '100'), (3, '1,000'), (4, '10,000'), (5, '100,000')], yticks=[1, 2, 3, 4],
                   vlines=[(math.log10(8000), 'knee ≈ 8,000 cells')], notes=[(1.2, 3.3, 'real cells: thousands of UMIs'), (4.15, 1.75, 'empty droplets: tens')])
_d8_10_knee = _d8_10_knee.replace('text-anchor="end">1</text>', 'text-anchor="end">10</text>').replace('text-anchor="end">2</text>', 'text-anchor="end">100</text>').replace('text-anchor="end">3</text>', 'text-anchor="end">1,000</text>').replace('text-anchor="end">4</text>', 'text-anchor="end">10,000</text>')
F['d8-10'] = [_d8_10_qc(), _d8_10_mad(), _d8_10_knee]


# ---- d8-11 clustering and annotation
def _d8_11_mod():
    N = {'a': (60, 40), 'b': (60, 160), 'c': (150, 100), 'd': (270, 100), 'e': (360, 40), 'f': (360, 160)}
    E = ['ab', 'ac', 'bc', 'de', 'df', 'ef']
    o = f'<rect x="28" y="14" width="150" height="172" rx="14" class="a" style="fill-opacity:.35"/><rect x="242" y="14" width="150" height="172" rx="14" class="a" style="fill-opacity:.35"/>'
    for u, v in E:
        o += L_(*N[u], *N[v], 'al')
    o += L_(*N['c'], *N['d'], 'w') + T(210, 92, 'bridge', 'm', 'middle')
    for k, (x, y) in N.items():
        deg = 3 if k in 'cd' else 2
        o += f'<circle cx="{x}" cy="{y}" r="15" class="b"/>' + T(x, y + 4.5, str(deg), 't h', 'middle')
    o += T(103, 204, 'community 1: 3 edges, degrees sum 7', 'm', 'middle') + T(317, 204, 'community 2: same', 'm', 'middle')
    X = 420
    o += T(X, 40, 'm = 7 edges', 't h')
    o += T(X, 66, 'two triangles:', 't') + T(X, 84, 'Q = 2 × (3/7 − (7/14)²) = 0.357', 'm')
    o += T(X, 110, 'everything together:', 't') + T(X, 128, 'Q = 7/7 − (14/14)² = 0', 'm')
    o += T(X, 154, 'one node split off:', 't') + T(X, 172, 'Q ≈ 0.19', 'm')
    return raw(o, 640, 214, 'Modularity for two triangles joined by a bridge (numbers on the nodes are degrees). Splitting at the bridge puts 6 of the 7 edges inside communities, well above the 50% chance level given the degrees, so it scores highest.')


def _d8_11_rank():
    vals = [(1, 'o'), (2, 'o'), (3, 'o'), (5, 'A'), (6, 'o'), (7, 'A'), (8, 'A')]
    x0, x1 = 60, 600; sx = lambda v: x0 + (x1 - x0) * (v - 0) / 9
    o = L_(x0, 70, x1, 70, 'ln') + T(x0 - 10, 74, 'value', 'm', 'end') + T(x0 - 10, 110, 'rank', 'm', 'end')
    for r, (v, g) in enumerate(vals, 1):
        c = 'af' if g == 'A' else 'mf'
        o += f'<circle cx="{sx(v):.1f}" cy="70" r="8" class="{c}"/>' + T(sx(v), 50, str(v), 't h', 'middle')
        o += f'<rect x="{sx(v) - 13:.1f}" y="94" width="26" height="24" rx="4" class="{"a" if g == "A" else "b"}"/>' + T(sx(v), 111, str(r), 't h', 'middle')
    o += f'<circle cx="80" cy="150" r="6" class="af"/>' + T(92, 154, 'cluster A (5, 7, 8)', 'm') + f'<circle cx="250" cy="150" r="6" class="mf"/>' + T(262, 154, 'other cells (1, 2, 3, 6)', 'm')
    o += T(x0, 184, 'A rank sum 4 + 6 + 7 = 17;  U = 17 − 6 = 11 of a possible 3 × 4 = 12;  AUC = 0.92', 't')
    return raw(o, 640, 196, 'The Wilcoxon rank-sum test by hand. Only the order matters: A loses one of its twelve pairwise comparisons (5 < 6), so a random A cell out-expresses a random other cell 92% of the time.')


F['d8-11'] = [F['d8-11'], _d8_11_mod(), _d8_11_rank()]


# ---- d8-12 gene regulatory networks
_hill = lambda x, n: 20 * x ** n / (1 + x ** n)
_d8_12_hill = plot([(lambda x: _hill(x, 2), 'n = 2', 'a', 2.6), (lambda x: _hill(x, 4), 'n = 4', 'w', 1.35)],
                   'Steady-state level of the target, Y* = (β/γ)·Xⁿ/(Kⁿ + Xⁿ), with β/γ = 20 and K = 1. Y* is half its maximum at X = K and saturates beyond about 3K; a larger Hill exponent n turns the same edge into a sharper switch.',
                   (0, 4), (0, 23), 'regulator level X (units of K)', 'target level Y*', H=280,
                   hlines=[(20, 'maximum β/γ = 20')], vlines=[1], notes=[(1.06, 6, 'X = K: half of maximum')],
                   pts=[(0.3, _hill(0.3, 2), 'a', '1.7'), (1, 10, 'a', '10'), (3, 18, 'a', '18'), (0.5, _hill(0.5, 4), 'w', '1.2'), (2, _hill(2, 4), 'w', '18.8')])


def _d8_12_conf():
    o = '<circle cx="320" cy="40" r="24" class="a"/>' + T(320, 45, 'X', 't h', 'middle')
    o += '<circle cx="180" cy="150" r="24" class="b"/>' + T(180, 155, 'Y', 't h', 'middle')
    o += '<circle cx="460" cy="150" r="24" class="b"/>' + T(460, 155, 'Z', 't h', 'middle')
    o += L_(302, 56, 200, 134, 'al', 'AARROW') + L_(338, 56, 440, 134, 'al', 'AARROW')
    o += T(230, 84, 'Y = X + ε₁', 'm', 'end') + T(410, 84, 'Z = X + ε₂', 'm')
    o += f'<line x1="206" y1="150" x2="434" y2="150" class="w" style="stroke-dasharray:6 5"/>'
    o += T(320, 142, 'correlation 1/1.5 = 0.67', 'm', 'middle') + T(320, 170, 'partial correlation given X = 0', 'm', 'middle')
    o += T(320, 200, 'no Y–Z edge exists: X drives both', 't h', 'middle')
    return raw(o, 640, 210, 'A shared regulator makes two unrelated targets correlate. With Var(X) = 1 and noise variance 0.5 each, Y and Z correlate at 0.67, but once X is accounted for nothing is left between them.')


F['d8-12'] = [F['d8-12'], _d8_12_hill, _d8_12_conf()]


# ---- d8-13 pathway enrichment
def _hyp(k, N, K=100, n=500):
    k = round(k)
    return math.comb(K, k) * math.comb(N - K, n - k) / math.comb(N, n) if 0 <= k <= K else 0


_d8_13_hyp = plot([(lambda k: _hyp(k, 10000), 'universe 10,000: mean 5', 'm', 3.2), (lambda k: _hyp(k, 5000), 'universe 5,000: mean 10', 'a', 13.5)],
                  'Chance overlap between a 100-gene pathway and a 500-gene list, under the hypergeometric null. Against the honest universe of 5,000 expressed genes (blue), an overlap of 15 is unremarkable (P ≥ 15 ≈ 0.07); against a padded universe of 10,000 (grey) the same 15 looks like p ≈ 10⁻⁴.',
                  (0, 25), (0, 0.2), 'overlap k (pathway genes in the list)', 'probability', H=280,
                  vlines=[(15, 'observed 15')], pts=[(k, _hyp(k, 5000), 'a') for k in range(26)] + [(k, _hyp(k, 10000), 'm') for k in range(26)])


def _d8_13_gsea():
    hits = {1, 2, 4, 9}; s = [0.0]
    for r in range(1, 11): s.append(s[-1] + (0.25 if r in hits else -1 / 6))
    f = lambda x: s[min(10, max(0, round(x)))]
    p = plot([(lambda x: s[int(x)] + (s[min(10, int(x) + 1)] - s[int(x)]) * (x - int(x)), '', 'a')],
             'The GSEA running score for the ten-gene example. Each pathway gene (tick) steps up by 1/4, each other gene steps down by 1/6, and the walk ends at 0. The furthest point from zero, 0.58 at rank 4, is the enrichment score: the set sits near the top of the ranking.',
             (0, 10), (-0.2, 0.7), 'rank in list (most up-regulated first)', 'running score', H=260, xticks=list(range(0, 11)),
             pts=[(r, s[r], 'w' if r == 4 else 'a') for r in range(11)], hlines=[0],
             notes=[(4.2, 0.63, 'ES = 0.58 at rank 4')])
    ticks = ''.join(f'<line x1="{52 + (640 - 70) * r / 10:.1f}" y1="{260 - 40 - 2}" x2="{52 + (640 - 70) * r / 10:.1f}" y2="{260 - 40 - 16}" class="w"/>' for r in hits)
    return p.replace('</svg>', ticks + '</svg>')


F['d8-13'] = [F['d8-13'], _d8_13_hyp, _d8_13_gsea()]

# ==== END
