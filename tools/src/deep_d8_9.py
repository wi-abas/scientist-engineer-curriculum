L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d8-9', 'Advanced', r'''
<p>Blend a fruit salad and measure the juice: you learn the average flavour but cannot tell whether there were strawberries in it, or how many. Bulk RNA-seq does this to tissue. A tumour sample is a mixture of cancer cells, immune cells, blood vessel cells and fibroblasts, and its RNA-seq profile is their weighted average. If a drug makes 5% of the immune cells switch into a new state, the average barely moves. <b>Single-cell RNA sequencing</b> (scRNA-seq) measures each cell separately, thousands to millions per experiment. The puzzle is how: a single cell holds only picograms of RNA, and you cannot run a separate sequencing library for each of 10,000 cells. The answer is molecular bookkeeping, tagging every molecule with where it came from, and that bookkeeping shapes everything about the data, from its many zeros to how you must do statistics on it.</p>

<h2>Core ideas</h2>

<h3>1. Barcodes: labelling every molecule with its cell</h3>
<p>The dominant approach, droplet-based scRNA-seq (for example 10x Genomics Chromium), flows cells and tiny gel beads through a microfluidic chip that wraps them in oil droplets about a nanolitre in size. Each bead carries millions of short DNA primers that all share one <b>cell barcode</b>, a sequence of about 16 letters unique to that bead. Inside a droplet, the cell bursts, its mRNAs stick to the bead's primers, and reverse transcription copies each mRNA into DNA that now carries the barcode. Then all droplets are broken and pooled into one library. After sequencing, reads are sorted back to cells by their barcode.</p>
<p>Why 16 letters? There are $4^{16}\approx4.3\times10^9$ possible sequences, so even with millions of beads, two beads almost never share one by accident, and the manufacturer uses a fixed list of allowed barcodes chosen to differ by several letters, so a single sequencing error can be corrected back to the right barcode.</p>

<h3>2. UMIs: counting molecules, not copies</h3>
<p>One cell's few picograms of RNA must be amplified by PCR before sequencing, and PCR copies some molecules much more than others. If you counted reads, a molecule that happened to be copied 50 times would count as 50. So each primer also carries a <b>unique molecular identifier</b> (UMI), a random sequence of about 12 letters, different on each primer. Every copy of one original molecule carries the same UMI; different molecules almost always carry different ones. Counting distinct UMIs per gene per cell counts original molecules.</p>
<p>Could two different molecules of the same gene in the same cell share a UMI by chance? With $4^{12}\approx1.7\times10^7$ possible UMIs and, say, 50 molecules of one gene, the birthday-problem estimate of any collision is about $1-e^{-50\cdot49/(2\cdot4^{12})}\approx7\times10^{-5}$: negligible. With a 10-letter UMI and 1,000 molecules it would be about 38%, which is why UMIs cannot be too short.</p>
<p>Processing pipelines (Cell Ranger, STARsolo, alevin-fry, kallisto with bustools) read the barcode and UMI from each read, map the rest to genes, correct errors, and produce a cells × genes table of UMI counts. Typically about 20,000 genes and tens of thousands of cells, stored as a <b>sparse matrix</b> that records only the non-zero entries.</p>

<h3>3. Loading cells: Poisson statistics and doublets</h3>
<p>Cells enter droplets at random. If the average number of cells per droplet is $\lambda$, the number in a given droplet follows a Poisson distribution: the probability of $k$ cells is $\lambda^ke^{-\lambda}/k!$. Most droplets are kept empty on purpose by choosing a small $\lambda$. Why? Because the fraction of cell-containing droplets that hold two or more cells is</p>
$$\frac{1-e^{-\lambda}-\lambda e^{-\lambda}}{1-e^{-\lambda}}\approx\frac{\lambda}{2}.$$
<p>At $\lambda=0.1$, about 9.5% of droplets contain a cell, and about 4.9% of those contain two or more. Such a <b>doublet</b> looks like one barcode with the combined RNA of two cells. Loading more cells (larger $\lambda$) gives more data but proportionally more doublets, roughly 0.8% extra doublets per 1,000 cells recovered on the 10x platform. Doublets matter because a T cell plus a monocyte looks like a strange new hybrid cell type.</p>
<!--fig-->
<p>Other designs make different trade-offs. <b>Combinatorial indexing</b> (split-pool barcoding) skips droplets: cells are split into wells, each well adds a barcode piece, cells are pooled and split again, and after three rounds of 96 wells there are $96^3\approx885{,}000$ barcode combinations, enough for millions of cells with no special hardware. <b>Plate-based</b> methods (Smart-seq3) put one cell per well, capturing full-length transcripts and more genes per cell, but for hundreds rather than tens of thousands of cells. <b>Single-nucleus</b> RNA-seq sequences nuclei instead of whole cells, which works on frozen tissue and on cells such as neurons that are hard to separate intact.</p>

<h3>4. Why the matrix is mostly zeros</h3>
<p>A typical cell holds a few hundred thousand mRNA molecules, but only a fraction (often 10–30%) is captured, reverse-transcribed and sequenced. Each cell yields perhaps 1,000–10,000 UMIs. Now take a gene with 5 mRNA copies in a cell and a 10% capture rate. The chance that none of the 5 is captured is $0.9^5=0.59$: more often than not, the gene reads zero although it is expressed. A gene with 50 copies is missed with probability $0.9^{50}\approx0.005$.</p>
<!--fig-->
<p>So the matrix is often more than 90% zeros, and most of those zeros mean "not sampled", not "not expressed". This has consequences. Calling a gene "absent" from a single cell is unreliable. Analysis works with groups of similar cells or with patterns over many genes at once, which average out sampling noise, and statistical models treat counts as samples from an underlying expression level (Poisson-like or negative binomial with the cell's capture depth as a factor).</p>

<h3>5. The standard workflow, and why each step</h3>
<ol><li><b>Quality control:</b> remove barcodes that are empty droplets, broken or dying cells, or doublets (next lesson).</li>
<li><b>Normalise</b> for each cell's capture depth, then log-transform so very high genes do not dominate.</li>
<li><b>Select highly variable genes</b> (a few thousand): genes that vary more across cells than counting noise predicts are the ones that carry information about cell identity.</li>
<li><b>Principal component analysis</b> to 20–50 dimensions: cell types differ in coordinated programmes of genes, so a few combined axes capture them while averaging away per-gene noise.</li>
<li><b>Integrate batches</b> if samples were processed separately.</li>
<li><b>Build a nearest-neighbour graph</b> (each cell linked to its 15 or so most similar cells), <b>cluster</b> it into communities (Leiden algorithm) and draw a 2D <b>UMAP</b> map for viewing.</li>
<li><b>Annotate</b> clusters as cell types using marker genes or reference atlases.</li>
<li><b>Downstream:</b> differential expression, changes in cell-type proportions, trajectories, cell–cell signalling, regulatory networks.</li></ol>

<h3>6. Continuous processes: pseudotime and RNA velocity</h3>
<p>Development is often continuous: a stem cell drifts through intermediate states to become a mature cell. A snapshot of many cells at different stages contains the whole path, just unordered. <b>Pseudotime</b> methods (Monocle, PAGA, Slingshot) order cells along the path by following the nearest-neighbour graph from a chosen starting cell, so that each cell's position reflects how far along it is.</p>
<p>Which way is each cell moving? <b>RNA velocity</b> uses a clever internal clock. A newly made RNA still contains its introns (unspliced); minutes later they are removed (spliced). A gene that has just been switched on has many unspliced copies relative to spliced ones; a gene being switched off has relatively few. Comparing the two for every gene gives each cell an arrow pointing toward its likely future state.</p>

<h3>7. Statistics across conditions: the pseudoreplication trap</h3>
<p>Suppose 3 patients and 3 healthy donors each contribute 5,000 cells. A test that treats each of the 30,000 cells as an independent sample will find thousands of "significant" genes, because with 15,000 cells per group, any difference between individuals becomes overwhelmingly significant. But the question is about patients versus donors, and there are only three of each; cells from one person share that person's genetics, age and sample handling. Treating them as independent is <b>pseudoreplication</b>.</p>
<p>The fix is to analyse at the level of the true replicate. <b>Pseudobulk</b>: for each person and cell type, add up the counts of all its cells to make one bulk-like profile, then run DESeq2 or edgeR on 3 versus 3. Or use mixed models with a random effect for each person. Changes in the proportion of cell types are compared with methods that respect that proportions sum to one.</p>

<h3>8. Atlases and multi-modal assays</h3>
<p>Large atlases (Human Cell Atlas, Tabula Sapiens, CELLxGENE Census with tens of millions of cells) provide references against which new data are compared. Multi-modal assays measure more than RNA in the same cell: CITE-seq adds surface proteins read through barcoded antibodies, scATAC-seq measures open chromatin, "multiome" kits measure RNA and chromatin together, and Perturb-seq reads the CRISPR guide in each cell together with its transcriptome, linking each genetic perturbation to its full effect.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: choosing the loading</b>
<p>At $\lambda=0.05$, 4.9% of droplets hold a cell and 2.5% of those are doublets. At $\lambda=0.2$, 18% hold a cell (almost four times the throughput) but 9.7% of those are doublets. Doubling the loading roughly doubles the doublet rate, so experiments balance cell numbers against doublet contamination and rely on doublet-detection software.</p></div>
<div class="ex"><b>Example 2: interpreting a zero</b>
<p>A transcription factor is expressed at about 3 copies per cell and capture efficiency is 15%. Probability of a zero: $0.85^3\approx0.61$. Seeing it in only 40% of cells of a cluster is exactly what uniform expression in every cell would produce. Its "patchy" detection says nothing about heterogeneity.</p></div>
<div class="ex"><b>Example 3: pseudobulk</b>
<p>Patient A has 2,000 T cells; summing their UMI counts for each gene gives one T-cell profile for A. Do the same for each of 6 people, and test with a 3-versus-3 design. The resulting p-values honestly reflect that there are six people, not 12,000 cells.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Treating cells as independent replicates</b> when comparing conditions: use pseudobulk or mixed models.</li>
<li><b>Reading a zero as "not expressed".</b> Most zeros are sampling failures for low-copy genes.</li>
<li><b>Ignoring doublets.</b> They form small "intermediate" clusters that look like new cell types.</li>
<li><b>Over-reading UMAP distances.</b> The map preserves neighbourhoods, not distances between clusters.</li>
<li><b>Assuming a pseudotime is a real time.</b> It is an ordering by similarity; direction needs a known start, or RNA velocity, or real time points.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What do the cell barcode and the UMI each identify?</li>
<li>Why are droplets loaded so that most are empty?</li>
<li>Why is a zero count weak evidence that a gene is off?</li>
<li>How does RNA velocity infer the direction of change from a single snapshot?</li>
<li>Why is testing thousands of cells per group misleading when there are three donors per group?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why are UMIs needed?</p><details><summary>Show solution</summary><p>PCR amplifies molecules unevenly; counting distinct UMIs per gene per cell counts original molecules, not copies.</p></details></div>
<div class="prob"><p>A study compares 3 patients with 3 controls, 5,000 cells each, and finds 8,000 DE genes using cell-level tests. Concern?</p><details><summary>Show solution</summary><p>Pseudoreplication: the sample size is 3 versus 3, not 15,000 cells. Use pseudobulk or mixed models.</p></details></div>
<div class="prob"><p>What does a doublet look like in the data?</p><details><summary>Show solution</summary><p>A barcode with unusually high counts expressing markers of two distinct cell types; doublets often form small intermediate clusters.</p></details></div>
<div class="prob"><p>At an average of $\lambda=0.1$ cells per droplet, what fraction of droplets are empty?</p><details><summary>Show solution</summary><p>$e^{-0.1}\approx0.905$, about 90%.</p></details></div>
<div class="prob"><p>A gene has 20 mRNA copies and capture efficiency is 5%. Probability of observing zero UMIs?</p><details><summary>Show solution</summary><p>$0.95^{20}\approx0.36$.</p></details></div>
<div class="prob"><p>A split-pool design uses four rounds of 48 wells. How many barcode combinations?</p><details><summary>Show solution</summary><p>$48^4\approx5.3$ million.</p></details></div>
<div class="prob"><p>A gene has many unspliced reads relative to spliced reads in a group of cells. What does RNA velocity infer?</p><details><summary>Show solution</summary><p>Its transcription has recently been switched on or up, so expression is rising in those cells.</p></details></div>
<div class="prob"><p>You need transcripts from frozen brain tissue. Single-cell or single-nucleus, and why?</p><details><summary>Show solution</summary><p>Single-nucleus: freezing ruptures cell membranes and neurons are hard to dissociate intact, while nuclei survive and can be isolated. The trade-off is more intronic (unspliced) reads and fewer cytoplasmic transcripts.</p></details></div>
</div>
''', ['d8-7', 'd7-4'])
