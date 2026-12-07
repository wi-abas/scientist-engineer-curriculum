import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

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

