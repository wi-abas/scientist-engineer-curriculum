import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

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
