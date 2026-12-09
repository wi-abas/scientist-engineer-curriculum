import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = html.escape('''import scanpy as sc
adata.var["mt"] = adata.var_names.str.startswith("MT-")
sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], inplace=True)
adata = adata[(adata.obs.n_genes_by_counts > 300) & (adata.obs.pct_counts_mt < 15)].copy()
adata.layers["counts"] = adata.X.copy()          # keep raw counts
sc.pp.normalize_total(adata, target_sum=1e4)      # same total per cell
sc.pp.log1p(adata)                                # log(1 + x)
sc.pp.highly_variable_genes(adata, n_top_genes=3000, batch_key="sample")''')

add('d8-10', 'Advanced', r'''
<p>Your first single-cell dataset arrives with 12,000 barcodes. The software says they are cells. They are not all cells. Some are droplets that caught no cell, only free-floating RNA. Some are cells that were dying and leaking. Some are two cells stuck in one droplet. And every real cell was captured with a different efficiency, so one may show 2,000 molecules and its identical neighbour 8,000. If you cluster this raw table, you will "discover" a cluster of dying cells, a cluster of doublets, and clusters that differ only in how well they were captured. Quality control (QC) and normalisation are the steps that remove such artefacts before they masquerade as biology. Each one follows from understanding how the artefact arises, and this lesson derives them one at a time.</p>

<h2>Core ideas</h2>

<h3>1. Three numbers per barcode</h3>
<p>For each barcode compute: the <b>total UMI count</b> (molecules captured), the <b>number of genes detected</b> (genes with at least one UMI) and the <b>mitochondrial fraction</b> (the share of UMIs from genes encoded in the mitochondrial genome, whose names start with MT- in human data). Each points to a different failure.</p>
<ul><li><b>Very low counts and genes:</b> an empty droplet holding only stray RNA, or a cell fragment.</li>
<li><b>Very high counts and genes:</b> possibly a doublet, since two cells' RNA adds up.</li>
<li><b>High mitochondrial fraction:</b> a damaged cell. Why? Mitochondria are sealed compartments inside the cell. When the outer membrane breaks, the free cytoplasmic mRNA leaks out of the cell, while mitochondrial transcripts stay trapped inside the mitochondria. What is left is enriched for mitochondrial RNA. Common cut-offs are 10–20%, but this depends on tissue: heart muscle cells are packed with mitochondria and naturally show high values.</li></ul>
<p>Two further indicators: <b>complexity</b> (genes per UMI; a few genes taking all the counts suggests a low-quality cell or a cell type such as red blood cells dominated by haemoglobin), and ribosomal or haemoglobin gene fractions.</p>

<h3>2. Data-driven thresholds with the median absolute deviation</h3>
<p>Fixed cut-offs ("remove cells above 15% mitochondrial") ignore that samples differ. A more robust idea: flag cells that are outliers relative to their own sample. The usual tool is the <b>median absolute deviation</b> (MAD), because medians are not dragged around by the very outliers we want to find, as a mean and standard deviation would be.</p>
<p>Take mitochondrial percentages for nine cells: 2, 3, 3, 4, 5, 5, 6, 30, 45. The median is 5. The absolute deviations from it are 3, 2, 2, 1, 0, 0, 1, 25, 40, whose median is 2. Scaled by 1.4826 (which makes the MAD comparable to a standard deviation for bell-shaped data), it is about 3. Flagging cells more than 3 scaled MADs above the median gives a threshold of $5+3\times2.97\approx13.9$, removing the cells at 30 and 45. Compare the mean and standard deviation: mean 11.4, SD about 15, threshold $11.4+3\times15\approx57$, which removes nothing, because the outliers inflated the SD. Total counts are usually handled on a log scale, since they vary multiplicatively.</p>
<!--fig-->
<p>Always look at what you remove. Some genuine cells are small (few counts) or metabolically odd (high mitochondrial reads), and a threshold can delete a whole real population.</p>

<h3>3. Empty droplets and ambient RNA</h3>
<p>A run produces hundreds of thousands of barcodes, most from droplets with no cell. They are not blank: the cell suspension contains free RNA from cells that broke during preparation, and every droplet captures a little of it. Plotting barcodes ranked by total UMIs shows a "knee": a plateau of real cells with thousands of UMIs, then a sharp drop to empty droplets with tens. The EmptyDrops method goes further: it estimates the profile of the ambient RNA "soup" from the clearly empty barcodes, then asks for each borderline barcode whether its profile differs significantly from the soup, which rescues small real cells that a simple count threshold would discard.</p>
<!--fig-->
<p>Ambient RNA also contaminates real cells. In a blood sample, broken red cells release haemoglobin mRNA, and every T cell shows some haemoglobin. Estimating the contamination fraction is a small calculation. Suppose haemoglobin genes make up 20% of the soup, and a T cell (which makes no haemoglobin) has 4 haemoglobin UMIs out of 2,000. If a fraction $\rho$ of the cell's UMIs came from the soup, then $2{,}000\times\rho\times0.2=4$, so $\rho=1\%$. Tools such as SoupX and CellBender estimate $\rho$ (from genes known to be absent in some cells, or with a full statistical model) and subtract the expected soup counts from every gene.</p>

<h3>4. Finding doublets by simulating them</h3>
<p>Expected doublet rates follow from Poisson loading (previous lesson): roughly 0.8% per 1,000 cells recovered on a 10x chip, so about 8% at 10,000 cells. Doublets of two cells of the same type are nearly harmless; doublets of two different types create fake intermediate cells. To find them, tools such as scDblFinder and Scrublet use a simple trick: create thousands of artificial doublets by adding together the counts of random pairs of real cells, mix them into the data, and for each real cell measure how many of its nearest neighbours are artificial doublets. A real cell that looks like the simulated doublets is probably one. A barcode expressing strong markers of two unrelated cell types (a T-cell marker and a monocyte marker, say) is the classic signature.</p>

<h3>5. Normalisation: removing capture depth</h3>
<p>Two identical cells can yield 2,000 and 8,000 UMIs, because capture and reverse transcription efficiency vary from droplet to droplet. Gene X then shows 10 and 40. The fix is to scale each cell to the same total. <b>Library-size normalisation</b> divides each count by the cell's total and multiplies by a common number, often 10,000: both cells now show $10/2{,}000\times10{,}000=50$ and $40/8{,}000\times10{,}000=50$. Identical.</p>
<p>Then take $\log(1+x)$. Why the log? Counts vary multiplicatively and their variance grows with the mean, so a few very highly expressed genes would dominate every distance and every principal component. On the log scale, a doubling is the same step whether from 5 to 10 or from 500 to 1,000. Why add 1? Because $\log 0$ is undefined and zeros are everywhere; $\log(1+0)=0$. The cost is that the pseudocount distorts low values: $\log(1+1)=0.69$ and $\log(1+9)=2.30$, a ratio that does not equal $\log 9$.</p>
<p>Simple scaling assumes total counts reflect only technical depth. Large cells with more RNA (or cells of different types) break that assumption, which is why alternatives exist. <b>scran pooling</b> estimates size factors from pools of similar cells, more stably than from sparse individual cells. <b>Pearson residuals</b> (as in sctransform) model each gene with a negative binomial whose mean is proportional to the cell's depth, and replace each count by how surprising it is: $r=(x-\mu)/\sqrt{\mu+\mu^2/\theta}$. For a gene making up 0.1% of transcripts, a cell with 5,000 UMIs is expected to have $\mu=5$; observing 12 with $\theta=100$ gives $r=7/\sqrt{5.25}\approx3.1$, a clear excess. Residuals have roughly equal variance across genes, so they handle the mean–variance relationship better than log-scaling.</p>

<h3>6. Choosing informative genes</h3>
<p>Of 20,000 genes, most vary across cells only by sampling noise. Including them adds noise to every distance. <b>Highly variable gene</b> selection keeps the 2,000–5,000 genes whose variance exceeds what their mean predicts: after fitting the typical variance at each mean expression level, genes far above the trend carry real differences between cells. When there are several samples, pick genes variable within samples (the <code>batch_key</code> option), so that genes differing only between batches are not favoured.</p>

<h3>7. Batch effects and integration</h3>
<p>Different samples, donors, days or chips differ technically, and cells of the same type from two batches may separate on a map purely by batch. <b>Integration</b> methods learn a shared space in which the same cell types from different batches overlap: Harmony iteratively shifts cells in PCA space so that each cluster is mixed across batches; scVI learns a latent space with a neural network that includes batch as an input; Seurat finds "anchors" (pairs of mutual nearest neighbours across batches); BBKNN builds the neighbour graph within each batch. The danger is <b>over-correction</b>: if a disease-specific cell state exists in only one batch, a method forcing batches to overlap can erase it. Check that known markers still separate cell types and that biology you expect to differ still differs.</p>
<pre><code>''' + CODE + r'''</code></pre>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: diagnosing a cluster</b>
<p>A cluster has median 600 UMIs, 400 genes and 40% mitochondrial reads, and its top genes are mitochondrial. These are damaged or dying cells, not a cell type. Remove them and re-cluster; if a real population also has high mitochondrial content, use a per-cell-type threshold.</p></div>
<div class="ex"><b>Example 2: estimating ambient contamination</b>
<p>In a tumour sample, an immunoglobulin gene (made only by plasma cells) makes up 5% of the soup. A fibroblast with 4,000 UMIs shows 6 immunoglobulin UMIs. Then $4{,}000\times\rho\times0.05=6$, so $\rho=3\%$. Before correction, you might wrongly conclude fibroblasts make antibodies.</p></div>
<div class="ex"><b>Example 3: why the log</b>
<p>Gene A goes from 1,000 to 2,000 (normalised) across two cells; gene B from 1 to 2. Raw differences: 1,000 and 1. On the natural log scale: $\log 2001-\log 1001\approx0.69$ and $\log 3-\log 2\approx0.41$. Both now register as changes of similar order; without the log, gene A would dominate distances completely.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Applying one fixed threshold to all samples and tissues.</b> Use per-sample, data-driven cut-offs and check what is removed.</li>
<li><b>Mistaking ambient RNA for expression.</b> Low-level signal of a highly abundant gene in every cell type is a warning sign.</li>
<li><b>Skipping doublet detection.</b> Doublet clusters are reported as novel transitional states.</li>
<li><b>Overwriting raw counts.</b> Keep them in a separate layer; differential expression needs them.</li>
<li><b>Integrating away real biology.</b> Over-correction can merge disease and healthy states.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a broken cell show a high mitochondrial fraction?</li>
<li>Why use the median absolute deviation rather than the standard deviation to set thresholds?</li>
<li>How does simulating artificial doublets help find real ones?</li>
<li>What does scaling to 10,000 counts remove, and what does it assume?</li>
<li>Why choose highly variable genes before PCA?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A cluster has low gene counts and 40% mitochondrial reads. What is it likely to be?</p><details><summary>Show solution</summary><p>Damaged or dying cells, not a real cell type.</p></details></div>
<div class="prob"><p>Every cell in a blood-derived sample shows some haemoglobin expression, including T cells. Cause and fix?</p><details><summary>Show solution</summary><p>Ambient RNA from lysed red cells; estimate the contamination and subtract it with SoupX or CellBender.</p></details></div>
<div class="prob"><p>Why log-transform after normalisation?</p><details><summary>Show solution</summary><p>To make changes multiplicative, stabilise variance and stop highly expressed genes dominating PCA and distances.</p></details></div>
<div class="prob"><p>Cell totals: 3,000 and 12,000 UMIs; gene Y has 6 and 24. Normalise to 10,000 per cell.</p><details><summary>Show solution</summary><p>$6/3{,}000\times10{,}000=20$ and $24/12{,}000\times10{,}000=20$: equal after normalisation.</p></details></div>
<div class="prob"><p>For values 10, 11, 12, 12, 13, 14, 40, compute the median, MAD and the threshold at median + 3 scaled MADs (scale 1.4826).</p><details><summary>Show solution</summary><p>Median 12; deviations 2, 1, 0, 0, 1, 2, 28, median 1; scaled MAD 1.48; threshold $12+4.45\approx16.4$. Only 40 is flagged.</p></details></div>
<div class="prob"><p>About 15,000 cells are recovered from one 10x channel. Roughly what doublet rate do you expect?</p><details><summary>Show solution</summary><p>About $0.8\%\times15\approx12\%$, so detection is essential.</p></details></div>
<div class="prob"><p>A gene contributes 0.2% of transcripts; a cell has 2,500 UMIs and 1 count of it. With $\theta=100$, compute the Pearson residual.</p><details><summary>Show solution</summary><p>$\mu=5$; variance $5+25/100=5.25$; $r=(1-5)/2.29\approx-1.7$: somewhat below expectation.</p></details></div>
<div class="prob"><p>After Harmony integration, a disease-specific macrophage state seen in patients disappears into the healthy macrophage cluster. What may have happened and how would you check?</p><details><summary>Show solution</summary><p>Over-correction: if disease and batch overlap, integration can remove the disease signal. Compare marker expression before and after integration, try weaker correction, and test the state's markers with pseudobulk on uncorrected counts.</p></details></div>
</div>
''', ['d8-9'])
