import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d8-21', 'Advanced', r'''
<p>Metagenomics sequences all the DNA in an environmental or clinical sample (gut, soil, ocean, wastewater, a patient's blood) without culturing, revealing which organisms are present and what genes they carry. Most microbes can't be grown in the lab, so this opened up the "microbial dark matter".</p>
<h2>Core ideas</h2>
<h3>Amplicon vs shotgun</h3>
<ul><li><b>Amplicon sequencing:</b> PCR-amplify a marker gene (16S rRNA for bacteria/archaea, ITS for fungi, 18S for eukaryotes) and sequence it. Cheap, identifies taxa (usually genus level), but PCR biases abundances and reveals no functions. Analysis: denoise reads into exact amplicon sequence variants (DADA2), assign taxonomy against SILVA or GTDB.</li>
<li><b>Shotgun metagenomics:</b> sequence random fragments of all DNA. Species and strain resolution, functional genes (metabolic pathways, antibiotic resistance, virulence), viruses and eukaryotes too. More expensive; host DNA can dominate clinical samples.</li></ul>
<h3>Shotgun analysis paths</h3>
<ol><li>QC, trim, remove host reads.</li>
<li><b>Read-based profiling:</b> classify reads by k-mer matching (Kraken2 + Bracken) or marker genes (MetaPhlAn) for taxonomic abundances; map to gene databases (HUMAnN) for functional profiles.</li>
<li><b>Assembly-based:</b> co-assemble reads (MEGAHIT, metaSPAdes, metaFlye for long reads), then <b>bin</b> contigs into metagenome-assembled genomes (MAGs) using coverage and composition (MetaBAT2, SemiBin); assess with CheckM (completeness, contamination). Discovers new species.</li>
<li>Annotate genes, resistance (CARD), pathways.</li></ol>
<h3>Statistics: compositional data</h3>
<p>Sequencing gives relative, not absolute, abundances: if one taxon blooms, all others appear to drop. Use compositional methods (centred log-ratio transforms, ANCOM-BC, ALDEx2), report diversity carefully (alpha: within sample, e.g. Shannon; beta: between samples, e.g. Bray–Curtis or UniFrac, visualised with PCoA, tested with PERMANOVA). Spike-ins or qPCR give absolute quantities.</p>
<h3>Contamination and controls</h3>
<p>Low-biomass samples (blood, placenta, tumours) are dominated by reagent contaminants ("kitome"); include extraction and sequencing blanks and use decontamination tools. Several high-profile "microbiome of X" claims didn't survive this scrutiny.</p>
<h3>Applications</h3>
<p>Gut microbiome studies, clinical diagnosis of unknown infections (metagenomic next-generation sequencing of CSF or blood), wastewater surveillance for pathogens and resistance, environmental ecology, discovery of new enzymes and CRISPR systems.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Which approach to ask whether gut communities carry a specific resistance gene?</p><details><summary>Show solution</summary><p>Shotgun metagenomics (gene content isn't seen by 16S).</p></details></div>
<div class="prob"><p>Taxon A goes from 10% to 5% relative abundance after treatment. Did A decline in absolute terms?</p><details><summary>Show solution</summary><p>Not necessarily: other taxa may have grown. You need absolute quantification to tell.</p></details></div>
<div class="prob"><p>A MAG has 95% completeness and 15% contamination. Usable?</p><details><summary>Show solution</summary><p>Contamination is high (likely mixed genomes); refine the bin. High-quality MAGs typically have &gt;90% completeness and &lt;5% contamination.</p></details></div>
</div>
''', ['d4-32', 'd8-5'])

add('d8-22', 'Advanced', r'''
<p>Spatial transcriptomics measures gene expression while keeping track of where in the tissue it occurs. Single-cell RNA-seq tells you which cells exist; spatial methods show how they're arranged and who neighbours whom, which matters for tumours, brain circuits, development and immune responses.</p>
<h2>Core ideas</h2>
<h3>Technology families</h3>
<ul><li><b>Sequencing-based capture:</b> tissue sections on slides with spatially barcoded capture spots (10x Visium: 55 µm spots, several cells each; Visium HD and Stereo-seq at ~2 µm or subcellular bins; Slide-seq beads). Whole-transcriptome, lower resolution.</li>
<li><b>Imaging-based:</b> multiplexed single-molecule FISH detects targeted genes by repeated rounds of hybridisation and imaging (MERFISH, seqFISH, Xenium, CosMx). Single-cell or subcellular resolution; panels of hundreds to a few thousand genes.</li>
<li><b>Spatial proteomics</b> (CODEX/PhenoCycler, imaging mass cytometry) and spatial multi-omics.</li></ul>
<h3>Analysis workflow</h3>
<ol><li>Register images and data; QC spots/cells.</li>
<li><b>Cell segmentation</b> (imaging methods): assign transcripts to cells using nuclear and membrane stains (Cellpose, Baysor). Errors cause transcript mixing between neighbours.</li>
<li>Normalise, cluster, annotate (often by mapping to a scRNA-seq reference).</li>
<li>For spot-based data, <b>deconvolution</b> estimates cell-type proportions per spot (cell2location, RCTD, Tangram).</li>
<li><b>Spatial statistics:</b> spatially variable genes (SpatialDE, Moran's I), neighbourhood enrichment (which cell types co-occur more than chance), niche or domain detection, ligand–receptor communication constrained by proximity, spatial gradients.</li></ol>
<p>Tools: Squidpy, Giotto, Seurat, SpatialData framework.</p>
<h3>Spatial statistics basics</h3>
<p>Moran's I measures spatial autocorrelation: positive when nearby locations have similar values. Permutation tests (shuffle labels across positions) give null distributions for co-localisation. Beware tissue structure confounding: many genes look "spatially variable" simply because they mark cell types arranged in layers.</p>
<h3>Applications</h3>
<p>Tumour microenvironment (immune exclusion, tertiary lymphoid structures, invasive fronts), brain cell-type atlases with anatomical context, developmental patterning, pathology (linking H&amp;E morphology to expression; models now predict expression from H&amp;E images).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A Visium spot contains ~5 cells. Why is deconvolution needed?</p><details><summary>Show solution</summary><p>Each spot's expression is a mixture of several cell types; deconvolution estimates their proportions.</p></details></div>
<div class="prob"><p>Imaging data show a T-cell marker inside tumour cells adjacent to T cells. Likely artefact?</p><details><summary>Show solution</summary><p>Segmentation error: transcripts from neighbouring T cells assigned to the tumour cell.</p></details></div>
<div class="prob"><p>How would you test whether macrophages sit closer to tumour cells than expected?</p><details><summary>Show solution</summary><p>Compute observed neighbour counts or distances and compare with a permutation null (shuffling cell labels within the tissue).</p></details></div>
</div>
''', ['d8-11'])

add('d8-23', 'Advanced', r'''
<p>Pooled CRISPR screens test the effect of knocking out (or repressing, or activating) thousands of genes in one experiment, finding which genes matter for cell survival, drug resistance or a reporter phenotype. This lesson covers how screen data are analysed.</p>
<h2>Core ideas</h2>
<h3>Screen designs</h3>
<ul><li><b>Library:</b> several guide RNAs per gene (typically 4–10) plus non-targeting and safe-targeting controls, delivered at low multiplicity of infection so most cells get one guide.</li>
<li><b>Modalities:</b> knockout (Cas9), CRISPR interference (dCas9-KRAB) to repress, CRISPR activation to overexpress, base-editor tiling screens for variant effects.</li>
<li><b>Selections:</b> proliferation/fitness over time (dropout of essential genes), drug treatment vs vehicle (resistance or sensitivity), or FACS sorting on a marker (high vs low bins).</li>
<li><b>Readout:</b> sequence the guide sequences integrated in cells at start and end to count each guide's abundance.</li>
<li><b>Coverage:</b> maintain several hundred cells per guide throughout to avoid random loss (bottlenecks).</li></ul>
<h3>Analysis pipeline</h3>
<ol><li>Count guides from FASTQ (MAGeCK count). QC: mapping rate, Gini index of guide distribution (evenness), zero-count guides, correlation between replicates.</li>
<li>Normalise for sequencing depth (median ratio or control guides).</li>
<li>Guide-level log fold changes between conditions.</li>
<li>Aggregate to gene level: MAGeCK (robust rank aggregation or MLE), BAGEL2 (Bayesian classifier against reference essential and non-essential genes), Chronos/CERES (model guide efficiency and copy-number effects).</li>
<li>FDR-controlled hit calling; check that known essential genes drop out (positive controls: precision–recall against gold standards).</li></ol>
<h3>Biases to correct</h3>
<ul><li><b>Copy-number effect:</b> Cas9 cutting in amplified regions causes many DNA breaks and toxicity, regardless of gene function; correct with CRISPRcleanR or Chronos.</li>
<li>Variable guide efficiency; off-target guides.</li>
<li>Bottlenecks and jackpotting (one clone expanding).</li></ul>
<h3>Single-cell CRISPR screens</h3>
<p>Perturb-seq combines guides with scRNA-seq so each perturbation's full transcriptional effect is measured, not just one phenotype. Requires assigning guides to cells and handling cells with no or multiple guides.</p>
<h3>Resources</h3>
<p>DepMap catalogues genome-wide screens across ~1000 cancer cell lines: gene dependencies, co-essentiality networks and cancer-specific vulnerabilities.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A library has 80,000 guides; you want 500× coverage. How many cells at each passage?</p><details><summary>Show solution</summary><p>40 million.</p></details></div>
<div class="prob"><p>Many genes in an amplified chromosome region appear essential. Real?</p><details><summary>Show solution</summary><p>Likely a copy-number artefact from multiple Cas9 cuts; correct for copy number before interpreting.</p></details></div>
<div class="prob"><p>How do you check a fitness screen worked before looking at novel hits?</p><details><summary>Show solution</summary><p>Verify reference essential genes (ribosomal, proteasome) strongly drop out and non-essential controls don't (high AUC/precision-recall).</p></details></div>
</div>
''', ['d8-8', 'd4-14'])

