import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d8-26', 'Advanced', r'''
<p>Biological foundation models are large neural networks pretrained on massive biological datasets (protein sequences, genomes, single-cell profiles, structures) and then adapted to many tasks. They're biology's analogue of large language models.</p>
<h2>Core ideas</h2>
<h3>Families</h3>
<table><tr><th>Data</th><th>Examples</th><th>Typical uses</th></tr>
<tr><td>Protein sequences</td><td>ESM-2, ESM-3, ProtT5</td><td>embeddings for function prediction, variant effect scores, structure (ESMFold)</td></tr>
<tr><td>DNA</td><td>Nucleotide Transformer, Evo, HyenaDNA, Enformer/Borzoi (supervised)</td><td>regulatory element prediction, variant effects on expression</td></tr>
<tr><td>Single-cell expression</td><td>Geneformer, scGPT, UCE, scFoundation</td><td>cell-type annotation, batch integration, in-silico perturbation</td></tr>
<tr><td>Structure</td><td>AlphaFold3, RFdiffusion, ProteinMPNN</td><td>structure prediction and design</td></tr>
<tr><td>Imaging and pathology</td><td>pathology foundation models trained on millions of slides</td><td>tumour classification, biomarker prediction from H&amp;E</td></tr></table>
<h3>How they're trained</h3>
<p>Self-supervised objectives on unlabelled data: masked-token prediction (hide amino acids or genes and predict them), next-token prediction, contrastive learning. Inputs need tokenisation choices: amino acids, nucleotides or k-mers; for single cells, genes ranked by expression or binned expression values. Scale (parameters, data, compute) generally improves representations, though gains in biology are less consistent than in language.</p>
<h3>How to use them</h3>
<ul><li><b>Embeddings + simple models:</b> extract per-sequence or per-cell vectors and fit a linear or tree model on your labels.</li>
<li><b>Fine-tuning</b> (often with LoRA) for a specific task.</li>
<li><b>Zero-shot scoring:</b> e.g. the log-likelihood ratio of mutant vs wild-type residue from a protein language model predicts variant effects without labels.</li></ul>
<h3>Critical evaluation</h3>
<p>Benchmarks have shown that some single-cell foundation models don't beat simple baselines (highly variable genes + PCA, linear models) on tasks like perturbation prediction or zero-shot clustering. Always compare against strong simple baselines, split data to avoid homology leakage (similar sequences in train and test), and test on genuinely new conditions. Training data biases (well-studied organisms, European-ancestry genomes, popular tissues) carry through.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How might a protein language model score a missense variant without any labelled data?</p><details><summary>Show solution</summary><p>Compare the model's probability of the mutant vs the wild-type amino acid at that position (masked marginal); unlikely substitutions are predicted damaging.</p></details></div>
<div class="prob"><p>Why must train and test proteins be split by sequence similarity clusters?</p><details><summary>Show solution</summary><p>Close homologs in both sets let the model memorise rather than generalise, inflating performance.</p></details></div>
<div class="prob"><p>A single-cell model claims to predict perturbation effects. What baseline should it beat?</p><details><summary>Show solution</summary><p>Simple ones: predicting the mean shift across all perturbations, or linear models on gene embeddings. Many published models struggle to beat these.</p></details></div>
</div>
''', ['d7-18', 'd8-9', 'd8-17'])

add('d8-27', 'Advanced', r'''
<p>Perturbation modelling predicts how cells respond to interventions (gene knockouts, chemical treatments, signals) including ones never tested. It aims to turn biology from describing cells to predicting the effect of changing them.</p>
<h2>Core ideas</h2>
<h3>The data</h3>
<p>Large perturbation datasets: Perturb-seq (CRISPR + single-cell RNA-seq; genome-scale screens in cell lines), sci-Plex and similar chemical screens with single-cell readout, Connectivity Map / LINCS L1000 (bulk expression signatures for thousands of compounds and knockdowns), DepMap viability screens, Cell Painting images.</p>
<h3>Prediction tasks</h3>
<ul><li><b>Unseen perturbation:</b> predict the expression profile after knocking out a gene never perturbed in training.</li>
<li><b>Unseen combination:</b> predict the effect of two perturbations together from their individual effects (genetic interactions: synergy, buffering).</li>
<li><b>Unseen context:</b> transfer a perturbation effect from one cell type or donor to another.</li>
<li><b>Dose and time</b> responses.</li></ul>
<h3>Approaches</h3>
<ul><li><b>Linear / additive baselines:</b> predict combinations as the sum of individual effects; predict unseen genes from similar genes. Surprisingly strong.</li>
<li><b>Latent-space arithmetic:</b> autoencoders where perturbations shift cells in a latent space (scGen, CPA: compositional perturbation autoencoder with dose and covariate embeddings).</li>
<li><b>Graph-informed models:</b> use gene interaction networks or GO graphs to predict unseen perturbations (GEARS).</li>
<li><b>Mechanistic models:</b> GRN-based simulation (CellOracle), ODE models.</li>
<li><b>Foundation-model fine-tuning</b> and in-silico perturbation.</li>
<li><b>Optimal transport</b> to map unperturbed to perturbed cell distributions (since the same cell can't be measured before and after).</li></ul>
<h3>Evaluation is hard</h3>
<p>Most genes don't change after most perturbations, so correlation over all genes looks deceptively good. Evaluate on differentially expressed genes, against "mean perturbation" and additive baselines, with proper held-out perturbations, and on distribution-level metrics. Recent benchmarks found many deep models don't outperform simple baselines, an active research area.</p>
<h3>Active learning loops</h3>
<p>Use models to choose which perturbations to test next (lab-in-the-loop), improving models where they're uncertain.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Knockouts A and B each reduce gene X by 1 log-unit; together they reduce it by 4. What does that indicate?</p><details><summary>Show solution</summary><p>A synergistic genetic interaction: the combined effect exceeds the additive expectation of 2.</p></details></div>
<div class="prob"><p>Why is Pearson correlation of predicted vs observed expression across all genes a weak metric?</p><details><summary>Show solution</summary><p>Baseline expression dominates; predicting the control profile already gives high correlation. Measure changes (deltas) on responsive genes instead.</p></details></div>
<div class="prob"><p>Why does optimal transport appear in perturbation modelling?</p><details><summary>Show solution</summary><p>Single-cell measurement destroys cells, so treated and control are different cells; OT finds a plausible correspondence between the two distributions.</p></details></div>
</div>
''', ['d8-26', 'd8-12'])

add('d8-28', 'Advanced', r'''
<p>Multi-omics integration combines measurements of different molecular layers (genome, epigenome, transcriptome, proteome, metabolome, microbiome) from the same samples or cells to build a more complete picture than any layer alone.</p>
<h2>Core ideas</h2>
<h3>Why integrate</h3>
<p>Each layer tells part of the story: a variant may change chromatin, then expression, then protein and metabolism. Integration finds coordinated programmes, explains mechanisms (eQTLs link variants to expression), improves prediction (disease subtypes, drug response), and compensates for noise in individual layers.</p>
<h3>Matched vs unmatched</h3>
<p><b>Vertical</b> integration: several omics measured on the same samples or cells (multiome scRNA + scATAC, CITE-seq, TCGA tumours with DNA, RNA, methylation). <b>Horizontal / diagonal</b>: different samples or cells per layer, aligned via shared features or biology. Missing layers for some samples are common.</p>
<h3>Strategies</h3>
<ul><li><b>Early integration:</b> concatenate features. Simple; dominated by high-dimensional or high-variance layers; scale and weight carefully.</li>
<li><b>Intermediate (joint latent factors):</b> find shared low-dimensional factors across layers: MOFA+ (factor analysis that tells you which layer each factor is active in), iCluster, joint NMF, CCA-based methods, multimodal VAEs (totalVI, MultiVI), WNN in Seurat for single-cell.</li>
<li><b>Late integration:</b> model each layer separately, combine predictions or clusters (ensembles, similarity network fusion).</li>
<li><b>Knowledge-guided:</b> map features onto pathways or networks and integrate there.</li></ul>
<h3>Practical challenges</h3>
<ul><li>Different noise models and scales (counts, proportions, intensities); normalise each layer appropriately.</li>
<li>Batch effects layered on each other.</li>
<li>Many more features than samples: regularisation and validation are critical.</li>
<li>Feature linking: mapping peaks to genes, proteins to transcripts, metabolites to enzymes.</li>
<li>Interpretation: a latent factor needs biological annotation (loadings, enrichment).</li></ul>
<h3>Causal integration</h3>
<p>Genetic variants act as natural randomisation: QTL mapping (eQTL, pQTL, mQTL), colocalisation (do a GWAS signal and an eQTL share a causal variant?) and Mendelian randomisation to infer causal effects between molecular traits and disease.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why can concatenating 20,000 RNA features and 200 protein features fail?</p><details><summary>Show solution</summary><p>RNA dominates distances and variance; protein information is swamped unless layers are weighted or reduced separately.</p></details></div>
<div class="prob"><p>A MOFA factor is active only in methylation and RNA. What could it represent?</p><details><summary>Show solution</summary><p>An epigenetically regulated transcriptional programme (or a shared technical factor; check loadings and covariates).</p></details></div>
<div class="prob"><p>What does colocalisation of a GWAS hit and an eQTL suggest?</p><details><summary>Show solution</summary><p>The same causal variant likely affects both, suggesting the disease association acts through that gene's expression.</p></details></div>
</div>
''', ['d8-8', 'd7-4'])

add('d8-29', 'Core', r'''
<p>Biological data are complex and analyses involve many steps and choices. Clear visualisation communicates findings honestly; reproducible workflows let others (and future you) verify and build on them.</p>
<h2>Core ideas</h2>
<h3>Visualisation principles</h3>
<ul><li><b>Show the data:</b> plot individual points (with jitter or swarm) instead of bar charts of means; add distributions (box, violin) for large n.</li>
<li><b>Choose the right encoding:</b> position is read most accurately, then length, then angle and area, then colour.</li>
<li><b>Colour:</b> sequential palettes for magnitudes (viridis), diverging for signed values centred at zero (fold changes), categorical for groups (limited number); colour-blind safe; avoid rainbow (jet) maps.</li>
<li><b>Scales:</b> log axes for multiplicative data; consistent axes across panels; start bar charts at zero.</li>
<li><b>Label</b> units, n, error bar meaning (SD, SEM or CI), and statistical tests.</li></ul>
<h3>Genomics-specific plots</h3>
<p>Volcano and MA plots (differential expression), heatmaps with clustering (scale rows; show the colour key), genome browser tracks (IGV, UCSC), Manhattan and QQ plots (GWAS), sequence logos (motifs), UMAP/t-SNE (with caveats), dot plots of markers, phylogenetic trees (ggtree, iTOL), network diagrams (Cytoscape), structures (ChimeraX).</p>
<h3>Reproducibility in computational biology</h3>
<ul><li><b>Version control</b> for code (Git) and data versioning for large files (DVC, data repositories).</li>
<li><b>Environments:</b> conda/mamba environment files with pinned versions, containers (Docker, Apptainer).</li>
<li><b>Workflow managers:</b> Snakemake, Nextflow (nf-core has peer-reviewed pipelines for RNA-seq, variant calling and more): define steps and dependencies, run anywhere, resume after failure.</li>
<li><b>Record everything:</b> reference genome version and annotation release, tool versions and parameters, random seeds.</li>
<li><b>Literate analysis:</b> notebooks or Quarto/R Markdown reports that regenerate figures from raw data.</li>
<li><b>Share:</b> raw data in public archives (GEO, SRA, ENA, PRIDE, EGA for controlled human data), code on GitHub with a DOI (Zenodo), FAIR metadata.</li></ul>
''' + C('''
# Snakefile fragment
rule quant:
    input: r1="data/{s}_R1.fq.gz", r2="data/{s}_R2.fq.gz", idx="ref/salmon_idx"
    output: "quant/{s}/quant.sf"
    conda: "envs/salmon.yaml"
    threads: 8
    shell: "salmon quant -i {input.idx} -l A -1 {input.r1} -2 {input.r2} -p {threads} -o quant/{wildcards.s}"
''') + r'''
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A figure shows bar charts of means ± SEM with n = 3. What's better?</p><details><summary>Show solution</summary><p>Plot all three points per group (dot plot) with the mean; state that error bars are SD or CI.</p></details></div>
<div class="prob"><p>Which palette for a heatmap of log₂ fold changes?</p><details><summary>Show solution</summary><p>A diverging palette centred at 0 (e.g. blue–white–red), symmetric limits.</p></details></div>
<div class="prob"><p>List four things needed to rerun an RNA-seq analysis from scratch a year later.</p><details><summary>Show solution</summary><p>Raw reads, the exact reference and annotation versions, the code/workflow at a tagged commit, and the software environment (container or lock file), plus parameters.</p></details></div>
</div>
''', ['d6-18', 'd6-27'])
