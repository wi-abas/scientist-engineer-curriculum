import math, random
from dg import *

F = {}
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
F['d8-6'] = bars([('Human', 3100), ('Mouse', 2700), ('Zebrafish', 1400), ('Fruit fly', 140), ('Yeast', 12), ('E. coli', 4.6)],
                 'Genome sizes in megabases. Size tracks gene count only loosely; much of large genomes is repeats and regulatory DNA. Comparative genomics finds the conserved parts, which are usually functional.', unit=' Mb')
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
F['d8-9'] = flow([('Dissociate tissue', 'single cells'), ('Barcode', 'droplets tag each cell\'s RNA'), ('Sequence', ''), ('Count matrix', 'cells × genes, mostly zeros'), ('Analyse', 'QC → normalise → cluster → annotate')],
                 'Single-cell RNA-seq measures expression in thousands of individual cells, revealing cell types and states that bulk data averages away.')
F['d8-10'] = compare([('Remove bad cells', ['Too few genes: empty droplets', 'Too many: doublets', 'High mitochondrial %: dying cells']), ('Normalise', ['Scale each cell to the same total', 'Log-transform', 'Pick highly variable genes']), ('Correct', ['Regress out unwanted variation', 'Integrate batches (Harmony, scVI)'])],
                     'Single-cell quality control and normalisation. Thresholds depend on the tissue, so always look at the distributions before filtering.')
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
