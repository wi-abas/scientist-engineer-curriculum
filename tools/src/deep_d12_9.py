import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

TOY = html.escape('''import anndata as ad, numpy as np, pandas as pd
X = np.array([[5, 0, 1], [0, 3, 0], [2, 2, 0], [0, 0, 4]])
adata = ad.AnnData(X,
    obs=pd.DataFrame({"sample": ["a", "a", "b", "b"]}, index=["c1", "c2", "c3", "c4"]),
    var=pd.DataFrame(index=["CD3E", "MS4A1", "LYZ"]))
sub = adata[adata.obs["sample"] == "b", ["CD3E", "LYZ"]]   # a view: 2 cells x 2 genes
print(sub.X)              # [[2 0] [0 4]]
print(sub.obs_names)      # c3, c4: labels travel with the rows''')

CODE = html.escape('''import scanpy as sc
adata = sc.read_10x_mtx("filtered_feature_bc_matrix/", var_names="gene_symbols")
adata.var["mt"] = adata.var_names.str.startswith("MT-")
sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], inplace=True)
adata = adata[(adata.obs.n_genes_by_counts > 300) & (adata.obs.pct_counts_mt < 15)].copy()

adata.layers["counts"] = adata.X.copy()          # keep raw counts for DE / pseudobulk
sc.pp.normalize_total(adata, target_sum=1e4)
sc.pp.log1p(adata)
sc.pp.highly_variable_genes(adata, n_top_genes=3000, batch_key="sample")
sc.pp.pca(adata, n_comps=40, mask_var="highly_variable")
sc.external.pp.harmony_integrate(adata, key="sample")      # batch integration
sc.pp.neighbors(adata, use_rep="X_pca_harmony")
sc.tl.leiden(adata, resolution=0.8, flavor="igraph")
sc.tl.umap(adata)
sc.tl.rank_genes_groups(adata, "leiden", method="wilcoxon")
sc.pl.umap(adata, color=["leiden", "CD3E", "pct_counts_mt"], ncols=3)
adata.write("processed.h5ad")''')

add('d12-9', 'Advanced', r'''
<p>A single-cell experiment produces a table of 100,000 cells by 30,000 genes, plus a cell type, sample, quality score and map coordinates for every cell, plus a description of every gene. Keep these in separate files and one day you sort the cell table but not the expression matrix, and every cell is silently paired with another cell's label. Every result after that is wrong, and nothing crashes. <b>AnnData</b> exists to make that mistake impossible: it holds the matrix and all its annotations in one object that stays aligned whatever you do to it. <b>Scanpy</b>, the standard Python toolkit for single-cell analysis, is built on it. This lesson explains the structure with a four-cell example, works out why sparse storage is essential, and walks through a standard workflow, noting why each step is there.</p>

<h2>Core ideas</h2>

<h3>1. The anatomy of an AnnData object</h3>
<p>At the centre is <code>adata.X</code>, the cells × genes matrix. Rows are <b>observations</b> (cells) and columns are <b>variables</b> (genes). Everything else is arranged around it, aligned to one axis or the other.</p>
<ul><li><code>obs</code>: a table (pandas DataFrame) with one row per cell: sample, QC metrics, cluster, cell-type label.</li>
<li><code>var</code>: one row per gene: gene ID, whether it is mitochondrial, whether it is highly variable.</li>
<li><code>obsm</code>: matrices with one row per cell, such as PCA coordinates (<code>X_pca</code>) or UMAP coordinates (<code>X_umap</code>); <code>varm</code> is the gene-side counterpart, such as PCA loadings.</li>
<li><code>layers</code>: alternative matrices of the same shape as <code>X</code>: raw counts, normalised values, spliced and unspliced counts.</li>
<li><code>obsp</code> and <code>varp</code>: cell-by-cell or gene-by-gene matrices, such as the nearest-neighbour graph.</li>
<li><code>uns</code>: unstructured results such as parameters and colour palettes.</li></ul>
<p>The object is saved as a single <code>.h5ad</code> file; MuData extends the idea to several modalities (RNA plus protein, or RNA plus chromatin) for the same cells.</p>

<h3>2. Why alignment is the point: a four-cell example</h3>
<p>Build a tiny object: four cells (c1–c4) from two samples (a, b), three genes (CD3E, MS4A1, LYZ). Selecting the cells of sample b and two of the genes takes one expression, and the result carries its labels with it:</p>
<pre><code>''' + TOY + r'''</code></pre>
<p>The subset is 2 × 2, and its <code>obs</code> table contains exactly c3 and c4 with their sample labels, its <code>var</code> exactly CD3E and LYZ, and any <code>obsm</code> coordinates the matching rows. There is no separate bookkeeping to forget. Note that indexing returns a <b>view</b>: a lightweight window onto the original data, not a copy. Modifying a view can either modify the parent or trigger a copy with a warning. Calling <code>.copy()</code> after subsetting, when you intend to keep and change the subset, avoids surprises.</p>

<h3>3. Why the matrix is sparse</h3>
<p>Single-cell matrices are mostly zeros (often over 90%). Stored densely as 32-bit numbers, 100,000 cells × 30,000 genes take $10^5\times3\times10^4\times4$ bytes $=12$ GB. A <b>sparse</b> format (compressed sparse row, CSR) stores only the non-zero values, each with its column index, plus one pointer per row. With 5% non-zero, that is $1.5\times10^8$ values at 8 bytes each (4 for the value, 4 for the index), about 1.2 GB: ten times smaller. Some operations destroy sparsity: centring each gene to mean zero (as in scaling before PCA) turns every zero into a non-zero, so Scanpy computes PCA on sparse data without explicit centring where possible. For atlases of millions of cells, AnnData can also be opened in <b>backed</b> mode (data stay on disk and are read as needed) or stored in the chunked zarr format.</p>

<h3>4. A standard workflow, and why each step</h3>
<pre><code>''' + CODE + r'''</code></pre>
<p>Reading down: load the matrix from the 10x output; flag mitochondrial genes and compute QC metrics; filter out low-quality cells (the thresholds here are examples, chosen per dataset). Save raw counts into a layer <em>before</em> normalising, because normalisation and log transformation overwrite <code>X</code>, and differential expression and pseudobulk methods need counts. Then normalise each cell to 10,000 total counts and log-transform; choose 3,000 highly variable genes, per sample so batch differences do not drive the choice; reduce to 40 principal components; integrate batches with Harmony, which writes a corrected embedding into <code>obsm["X_pca_harmony"]</code>; build the neighbour graph on that embedding; cluster with Leiden; compute UMAP for display; rank marker genes; plot; save.</p>

<h3>5. The ecosystem</h3>
<p>Because the data structure is shared, tools plug together: scvi-tools (deep generative models for integration, label transfer and differential expression), scVelo (RNA velocity), CellRank (cell-fate mapping), squidpy (spatial data), muon (multi-omics), decoupler (pathway and transcription factor activity), and CELLxGENE for interactive browsing. Seurat is the R equivalent; data move between them through h5ad or zarr files and converters.</p>

<h3>6. Practical habits</h3>
<ul><li>Keep raw counts in a layer.</li>
<li>Use <code>.copy()</code> after subsetting when you will modify the result.</li>
<li>Record parameters: results depend strongly on filtering thresholds, number of variable genes, components, neighbours and resolution.</li>
<li>For comparisons between conditions, aggregate to pseudobulk per sample and cell type rather than testing per cell.</li>
<li>Use sparse matrices, and backed or zarr storage for very large data.</li></ul>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: where does each result live?</b>
<p>After the workflow above: cluster labels are in <code>adata.obs["leiden"]</code>; UMAP coordinates in <code>adata.obsm["X_umap"]</code>; the neighbour graph in <code>adata.obsp["connectivities"]</code>; highly variable flags in <code>adata.var["highly_variable"]</code>; marker gene results in <code>adata.uns["rank_genes_groups"]</code>; raw counts in <code>adata.layers["counts"]</code>.</p></div>
<div class="ex"><b>Example 2: a silent misalignment, avoided</b>
<p>A collaborator sends cell-type labels as a CSV in a different order from your cells. Assigning the column directly would mismatch them. Instead, read the CSV with cell barcodes as the index and assign through the index (<code>adata.obs["celltype"] = labels.reindex(adata.obs_names)["celltype"]</code>), so each label lands on its own barcode, and missing cells appear as missing values you can check.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Overwriting raw counts</b> before saving them to a layer.</li>
<li><b>Modifying a view</b> and being surprised by warnings or unchanged data.</li>
<li><b>Densifying a large matrix</b> and running out of memory.</li>
<li><b>Building the neighbour graph on uncorrected PCA</b> after computing an integrated embedding.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What do <code>obs</code>, <code>var</code>, <code>obsm</code> and <code>layers</code> each hold?</li>
<li>Why does subsetting an AnnData object prevent label mix-ups?</li>
<li>Why does sparse storage save so much memory, and which operations destroy sparsity?</li>
<li>Why are counts saved before normalising?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why store counts in <code>adata.layers["counts"]</code> before normalising?</p><details><summary>Show solution</summary><p>Differential expression and pseudobulk methods need raw counts, which normalisation and log transformation would otherwise overwrite.</p></details></div>
<div class="prob"><p>Your UMAP separates cells by sample rather than cell type. What step is missing?</p><details><summary>Show solution</summary><p>Batch integration (Harmony, scVI or similar) before building the neighbour graph, and using the integrated embedding for it.</p></details></div>
<div class="prob"><p>What does <code>adata.obs</code> hold?</p><details><summary>Show solution</summary><p>A DataFrame of per-cell annotations: sample, QC metrics, clusters, cell-type labels.</p></details></div>
<div class="prob"><p>Estimate the dense size of a 500,000-cell × 20,000-gene matrix in 32-bit floats, and its sparse size at 4% non-zero.</p><details><summary>Show solution</summary><p>Dense: $5\times10^5\times2\times10^4\times4=40$ GB. Sparse: $4\times10^8$ non-zeros × 8 bytes ≈ 3.2 GB, plus a small row-pointer array.</p></details></div>
<div class="prob"><p>In the four-cell example, what does <code>adata[adata.obs["sample"] == "a", "MS4A1"].X</code> contain?</p><details><summary>Show solution</summary><p>MS4A1 counts for cells c1 and c2: 0 and 3.</p></details></div>
<div class="prob"><p>Where would you store a cell-by-cell spatial neighbour graph, and where 2D tissue coordinates?</p><details><summary>Show solution</summary><p>The graph in <code>obsp</code> (cells × cells); the coordinates in <code>obsm</code> (one row of two numbers per cell), conventionally <code>obsm["spatial"]</code>.</p></details></div>
</div>
''', ['d8-10', 'd12-3'])
