L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d8-22', 'Advanced', r'''
<p>Two tumours contain the same mix of cells: the same proportions of cancer cells, killer T cells and fibroblasts. In one, the T cells have pushed deep among the cancer cells; in the other they are stuck in the surrounding tissue, walled off by fibroblasts. The first patient is far more likely to respond to immunotherapy. Single-cell RNA-seq cannot tell these tumours apart, because it begins by dissolving the tissue into a suspension of separate cells, destroying where each one was. <b>Spatial transcriptomics</b> measures gene expression while keeping each measurement's position in a tissue section. The new information is geometry: who sits next to whom, which genes form gradients, which neighbourhoods recur. This lesson explains the two families of technology, then derives the main analyses from small examples: unmixing spots that contain several cells, measuring spatial patterns, and testing whether two cell types sit together more than chance.</p>

<h2>Core ideas</h2>

<h3>1. Two ways to keep position</h3>
<p><b>Sequencing-based capture.</b> A thin tissue section (about 10 µm, one cell layer) is laid on a slide covered with a grid of spots. Each spot carries DNA primers with a <b>spatial barcode</b>, a sequence that encodes the spot's location. The tissue is made permeable, its mRNAs diffuse down onto the spot beneath and are captured and tagged, and sequencing then reads both the gene and the barcode. The original 10x Visium uses spots 55 µm wide, each covering a handful of cells; newer versions (Visium HD, Stereo-seq) use bins of about 2 µm. The advantage: every gene is measured, without choosing in advance. The cost: lower resolution (in the original form) and capture of only a fraction of molecules.</p>
<p><b>Imaging-based.</b> Here the tissue stays under a microscope and individual mRNA molecules are detected as fluorescent dots by <b>single-molecule FISH</b> (fluorescence in situ hybridisation: labelled DNA probes that stick to a specific RNA). To distinguish hundreds of genes with only a few colours, the methods use multiple rounds: in each round a different subset of genes lights up, and each gene's pattern of on and off across rounds forms a binary code. With 16 rounds of on/off there are $2^{16}=65{,}536$ possible codes, far more than needed, so codes are chosen to differ in several positions and a single misread round can be corrected, as with error-correcting codes. MERFISH, seqFISH, Xenium and CosMx work this way. The advantage: single-cell or even subcellular resolution. The cost: a pre-chosen panel of hundreds to a few thousand genes. Related methods image proteins instead (CODEX or PhenoCycler, imaging mass cytometry).</p>

<h3>2. Assigning molecules to cells: segmentation</h3>
<p>Imaging methods produce dots, not cells. <b>Segmentation</b> draws cell boundaries, usually from a nuclear stain plus membrane or cytoplasm stains, often with deep-learning tools (Cellpose), or by grouping transcripts with similar composition (Baysor). Errors are inevitable where cells are crowded, and they have a recognisable signature: a cell appears to express markers of its neighbour. A tumour cell touching a T cell may "express" a T-cell receptor gene because a few T-cell transcripts were assigned to it. Any claim that one cell type expresses another's markers should first be checked against segmentation.</p>

<h3>3. Unmixing spots: deconvolution, worked out</h3>
<p>A 55 µm spot contains several cells, so its expression is a mixture. If we know each cell type's typical profile (from a single-cell reference), we can solve for the mixture. Suppose T cells express three genes at 10, 0 and 5 counts per cell, and tumour cells at 0, 8 and 5. A spot shows 30, 16 and 25. If it holds $a$ T cells and $b$ tumour cells:</p>
$$10a+0b=30,\qquad 0a+8b=16,\qquad 5a+5b=25.$$
<p>The first gives $a=3$, the second $b=2$, and the third checks: $5\times3+5\times2=25$. The spot holds about 3 T cells and 2 tumour cells. Real data have thousands of genes, noise and capture differences, so the equations cannot be satisfied exactly. Methods find the best non-negative fit, using statistical models of counts (RCTD, cell2location) or mapping individual reference cells onto spots (Tangram). The reference must contain all the cell types present, or the missing type's expression gets attributed to whichever reference types resemble it.</p>

<h3>4. Spatial patterns: Moran's I by hand</h3>
<p>Is a gene's expression spatially organised, or scattered at random? <b>Spatial autocorrelation</b> asks whether neighbouring locations have similar values. The classic measure is <b>Moran's I</b>:</p>
$$I=\frac{n}{W}\cdot\frac{\sum_{i,j}w_{ij}(x_i-\bar x)(x_j-\bar x)}{\sum_i(x_i-\bar x)^2},$$
<p>where $w_{ij}=1$ if locations $i$ and $j$ are neighbours (0 otherwise) and $W$ is the total of the weights. The numerator adds, over neighbouring pairs, the product of their deviations from the mean: positive when neighbours are both high or both low, negative when one is high and the other low.</p>
<p>Take six spots in a row with values 1, 1, 1, 0, 0, 0. The mean is 0.5, so each deviation is $\pm0.5$. Five neighbouring pairs, each counted in both directions, give $W=10$. Four of the five pairs are alike (product $+0.25$) and one, in the middle, differs ($-0.25$): the sum over both directions is $2\times0.75=1.5$. The denominator is $6\times0.25=1.5$. So $I=\frac6{10}\times1=0.6$: strong positive autocorrelation, a gradient or block. For 1, 0, 1, 0, 1, 0, every neighbouring pair differs, and $I=-1$: a checkerboard. For random arrangements the expected value is $-1/(n-1)=-0.2$, slightly negative. Significance comes from <b>permutation</b>: shuffle the values among the locations many times, recompute $I$, and see how often a shuffled value is as extreme as the real one. Genes with significant $I$ are <b>spatially variable genes</b> (also found by SpatialDE and similar model-based methods).</p>
<p>A caution: tissues are built from layers and regions of different cell types. Almost every cell-type marker is spatially variable simply because its cell type is clustered. To find genes whose spatial pattern is not just cell-type layout, compare within a cell type or model the cell-type composition first.</p>

<h3>5. Who sits next to whom: neighbourhood enrichment</h3>
<p>Do macrophages sit next to tumour cells more often than chance? Count, over all cells, how many macrophage–tumour neighbour pairs there are (neighbours defined by distance, say within 30 µm, or by a graph linking adjacent cells). Then shuffle the cell-type labels among the cell positions, keeping positions fixed, and recount, many times. The shuffles show how many contacts you would expect if types were placed randomly in the same tissue architecture. If the observed count is 480 and shuffles give 300 ± 25, the observed value is about 7 standard deviations above chance: strong co-localisation. A z-score below zero indicates avoidance, such as T cells excluded from tumour nests.</p>
<p>Shuffling labels globally, though, compares against a tissue where tumour cells could be anywhere, including in normal regions far away. If the question is about the tumour region, shuffle within it. The choice of null model is part of the question.</p>

<h3>6. Niches, domains and communication</h3>
<p>Larger-scale structure is found by describing each cell by the composition of its neighbourhood (for example, the cell types among its 20 nearest neighbours) and clustering those descriptions into recurring <b>niches</b>, such as "T cells plus B cells plus dendritic cells", a tertiary lymphoid structure. Tissue <b>domains</b> are found by clustering spots on expression smoothed over neighbours. <b>Cell–cell communication</b> analysis looks for ligand–receptor pairs (a signalling molecule in one cell and its receptor on another) and asks whether cells expressing them are actually near each other, which filters out pairs that could only signal across long distances. Tools: Squidpy, Giotto, Seurat and the SpatialData framework.</p>

<h3>7. Applications</h3>
<p>Mapping the tumour microenvironment (immune exclusion, invasive fronts, tertiary lymphoid structures that predict response to immunotherapy); brain atlases placing hundreds of cell types in their anatomical positions; patterning in embryos; and linking routine histology to molecules. Pathologists' standard stain (H&amp;E) shows cell shapes and tissue structure; models trained on paired H&amp;E and spatial data can now predict expression patterns from the stained image alone, though with limited accuracy for individual genes.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a two-type spot</b>
<p>With the profiles of section 3, a spot shows 10, 24 and 20. $a=1$ from the first gene, $b=3$ from the second, check: $5+15=20$. One T cell and three tumour cells. If the third gene had read 40, no non-negative mixture of these two types fits: a sign that a third cell type, missing from the reference, is present.</p></div>
<div class="ex"><b>Example 2: Moran's I for a different pattern</b>
<p>Six spots in a row with values 1, 0, 0, 1, 1, 0. Mean 0.5. Neighbouring pairs: (1,0) unlike, (0,0) like, (0,1) unlike, (1,1) like, (1,0) unlike; sum of products $2\times0.25-3\times0.25=-0.25$, doubled $-0.5$. $I=\frac6{10}\times\frac{-0.5}{1.5}=-0.2$, exactly the random expectation: no spatial pattern.</p></div>
<div class="ex"><b>Example 3: interpreting co-localisation</b>
<p>CD8 T cells show a neighbourhood enrichment z-score of $-4$ with tumour cells and $+6$ with fibroblasts. The T cells are present but kept at the margins, the "immune-excluded" pattern. A treatment that remodels the fibroblast barrier would be one hypothesis to test.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Treating spots as cells.</b> Capture spots of 55 µm hold mixtures; deconvolve first.</li>
<li><b>Believing cross-lineage expression from imaging data.</b> Check segmentation before claiming a tumour cell expresses T-cell genes.</li>
<li><b>Calling cell-type markers "spatially variable" as if that were a discovery.</b> Account for tissue layout.</li>
<li><b>Using an unrealistic null model.</b> Shuffle labels within the relevant tissue region.</li>
<li><b>Deconvolving with an incomplete reference.</b> Missing cell types are forced into the wrong labels.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What are the main trade-offs between capture-based and imaging-based methods?</li>
<li>How does multi-round barcoding let a few colours identify hundreds of genes?</li>
<li>What does a Moran's I of 0.6 mean, and of $-1$?</li>
<li>Why is permutation used to test co-localisation?</li>
<li>Why does deconvolution need a complete reference?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A Visium spot contains about 5 cells. Why is deconvolution needed?</p><details><summary>Show solution</summary><p>Each spot's expression is a mixture of several cell types; deconvolution estimates their proportions.</p></details></div>
<div class="prob"><p>Imaging data show a T-cell marker inside tumour cells adjacent to T cells. Likely artefact?</p><details><summary>Show solution</summary><p>Segmentation error: transcripts from neighbouring T cells were assigned to the tumour cell.</p></details></div>
<div class="prob"><p>How would you test whether macrophages sit closer to tumour cells than expected?</p><details><summary>Show solution</summary><p>Count observed neighbour pairs (or distances) and compare with a permutation null that shuffles cell labels within the tissue (or within the tumour region).</p></details></div>
<div class="prob"><p>How many distinct on/off codes do 10 imaging rounds allow? Why use fewer genes than that?</p><details><summary>Show solution</summary><p>$2^{10}=1{,}024$. Using only codes that differ in several rounds allows errors to be detected and corrected, at the cost of fewer usable codes.</p></details></div>
<div class="prob"><p>Compute Moran's I for four spots in a row with values 2, 2, 0, 0.</p><details><summary>Show solution</summary><p>Mean 1, deviations $+1,+1,-1,-1$. Pairs: (+,+) 1, (+,−) $-1$, (−,−) 1; sum 1, doubled 2; $W=6$; denominator 4. $I=\frac46\times\frac24=0.33$.</p></details></div>
<div class="prob"><p>T-cell profile (10, 0, 5), tumour profile (0, 8, 5). A spot reads (20, 8, 15). Estimate its composition.</p><details><summary>Show solution</summary><p>$a=2$, $b=1$; check $10+5=15$. Two T cells and one tumour cell.</p></details></div>
<div class="prob"><p>Observed macrophage–fibroblast contacts: 210. Permutations give a mean of 250 with standard deviation 10. Interpretation?</p><details><summary>Show solution</summary><p>$z=-4$: fewer contacts than chance, so the two types avoid each other in this tissue.</p></details></div>
<div class="prob"><p>You need whole-transcriptome discovery of unknown regional programmes in a mouse brain section. Which technology family, and what is the trade-off?</p><details><summary>Show solution</summary><p>Sequencing-based capture, because it measures all genes without a pre-chosen panel; the trade-off is coarser resolution (or sparser capture at fine bins) than imaging methods.</p></details></div>
</div>
''', ['d8-11'])
