import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d12-6', 'Core', r'''
<p>PyTorch is the dominant framework for deep learning research: NumPy-like tensors with automatic differentiation and GPU acceleration, plus everything needed to define, train and deploy neural networks.</p>
<h2>Core ideas</h2>
<h3>Tensors and autograd</h3>
<p>Tensors behave like NumPy arrays but live on CPU or GPU and track gradients. Setting <code>requires_grad=True</code> makes PyTorch build a graph of operations; calling <code>.backward()</code> computes gradients of a scalar with respect to every leaf tensor.</p>
''' + C('''
import torch
x = torch.tensor([2.0], requires_grad=True)
y = (x ** 3 + 2 * x).sum()
y.backward()
print(x.grad)        # 3x^2 + 2 = 14
''') + r'''
<h3>The training loop</h3>
''' + C('''
import torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

model = nn.Sequential(nn.Linear(20, 128), nn.ReLU(), nn.Dropout(0.2), nn.Linear(128, 2))
device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)
opt = torch.optim.AdamW(model.parameters(), lr=3e-4, weight_decay=1e-2)
loss_fn = nn.CrossEntropyLoss()
loader = DataLoader(TensorDataset(X, y), batch_size=64, shuffle=True, num_workers=4)

for epoch in range(20):
    model.train()
    for xb, yb in loader:
        xb, yb = xb.to(device), yb.to(device)
        opt.zero_grad()                 # clear old gradients
        loss = loss_fn(model(xb), yb)
        loss.backward()                 # backpropagation
        opt.step()                      # update weights
    model.eval()
    with torch.no_grad():               # no graph needed for evaluation
        val_loss = loss_fn(model(Xval.to(device)), yval.to(device)).item()
''') + r'''
<h3>Custom models and data</h3>
<p>Subclass <code>nn.Module</code> with an <code>__init__</code> defining layers and a <code>forward</code> defining computation; subclass <code>Dataset</code> with <code>__len__</code> and <code>__getitem__</code> for your own data. Save and load with <code>state_dict</code>.</p>
<h3>Practical notes</h3>
<ul><li>Classic bugs: forgetting <code>zero_grad()</code>, forgetting <code>model.eval()</code> (dropout and batch norm stay in training mode), computing loss on logits with the wrong loss function, and leaving tensors on the wrong device.</li>
<li>Debug by overfitting a single batch to near-zero loss; if that fails, the model or loss is wrong.</li>
<li>Speed: mixed precision (<code>torch.autocast</code>), <code>torch.compile</code>, larger batches, pinned memory, more dataloader workers.</li>
<li>Ecosystem: torchvision, Hugging Face Transformers, PyTorch Lightning (removes boilerplate), Weights &amp; Biases or TensorBoard for tracking, PyTorch Geometric for graphs. JAX is the main alternative, functional and strong for scientific computing.</li></ul>
''' + P(('Your training loss stays flat at the start. What quick test isolates the problem?', 'Try to overfit one small batch; if loss doesn\'t fall, there is a bug in the model, loss or optimiser setup (e.g. missing <code>zero_grad</code> or a detached graph).'),
('Why wrap evaluation in <code>torch.no_grad()</code>?', 'It skips building the autograd graph, saving memory and time.'),
('What does <code>model.eval()</code> change?', 'Dropout is disabled and batch norm uses running statistics instead of batch statistics.')), ['d7-10', 'd12-2'])

add('d12-7', 'Foundation', r'''
<p>scikit-learn is the standard Python library for classical machine learning: a consistent API for dozens of algorithms, plus the pipelines, preprocessing and model-selection tools that make analyses correct rather than merely runnable.</p>
<h2>Core ideas</h2>
<h3>The consistent API</h3>
<p>Every estimator has <code>fit(X, y)</code>; predictors add <code>predict</code> (and <code>predict_proba</code>); transformers add <code>transform</code>. This uniformity means swapping models is a one-line change.</p>
<h3>Pipelines prevent leakage</h3>
<p>Put every preprocessing step inside a <code>Pipeline</code> so it's fitted only on training folds during cross-validation.</p>
''' + C('''
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import StratifiedKFold, cross_validate, GridSearchCV

num = Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())])
cat = Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                ("oh", OneHotEncoder(handle_unknown="ignore"))])
pre = ColumnTransformer([("num", num, num_cols), ("cat", cat, cat_cols)])
pipe = Pipeline([("pre", pre), ("clf", HistGradientBoostingClassifier())])

cv = StratifiedKFold(5, shuffle=True, random_state=0)
scores = cross_validate(pipe, X, y, cv=cv, scoring=["roc_auc", "average_precision"])
search = GridSearchCV(pipe, {"clf__max_depth": [3, 6, None]}, cv=cv, scoring="roc_auc")
''') + r'''
<h3>What's included</h3>
<p>Linear and logistic regression (with ridge, lasso, elastic net), SVMs, k-NN, naive Bayes, decision trees, random forests, gradient boosting (<code>HistGradientBoosting</code> is fast and strong), clustering (k-means, DBSCAN, hierarchical, Gaussian mixtures), dimensionality reduction (PCA, NMF, t-SNE, manifold methods), feature selection, calibration (<code>CalibratedClassifierCV</code>), metrics, and model inspection (permutation importance, partial dependence).</p>
<h3>Good practice</h3>
<ul><li>Choose the right CV splitter: stratified for imbalance, <code>GroupKFold</code> for repeated measures, <code>TimeSeriesSplit</code> for time.</li>
<li>Always compare against <code>DummyClassifier</code> and a simple linear model.</li>
<li>Set <code>random_state</code> for reproducibility; report variability across folds.</li>
<li>For tabular data, gradient boosting usually beats neural networks; reach for deep learning for images, text and sequences.</li>
<li>Related tools: XGBoost/LightGBM/CatBoost, imbalanced-learn, SHAP, Optuna for hyperparameter search, scikit-survival, statsmodels for inference-oriented statistics.</li></ul>
''' + P(('Why scale inside the pipeline rather than before splitting?', 'Scaling on all data leaks test-set statistics into training, inflating cross-validation scores.'),
('Which splitter when each patient contributes several samples?', '<code>GroupKFold</code> (or <code>StratifiedGroupKFold</code>) with patient ID as the group.'),
('Your classifier has 0.97 accuracy on 3% positives. What should you report instead?', 'Precision, recall, PR AUC and the confusion matrix; compare with a majority-class baseline, which already reaches 0.97.')), ['d7-7', 'd12-3'])

add('d12-8', 'Core', r'''
<p>Biopython is the standard toolkit for biological computing in Python: parsing sequence and structure files, running and reading alignments, querying databases, and handling the formats that fill bioinformatics.</p>
<h2>Core ideas</h2>
<h3>Sequences</h3>
''' + C('''
from Bio.Seq import Seq
from Bio import SeqIO

dna = Seq("ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG")
dna.reverse_complement()
dna.translate(to_stop=True)                      # protein until the first stop
gc = 100 * (dna.count("G") + dna.count("C")) / len(dna)

# Stream a large FASTA without loading it all into memory
long_seqs = (r for r in SeqIO.parse("genome.fa", "fasta") if len(r) > 10_000)
SeqIO.write(long_seqs, "filtered.fa", "fasta")
''') + r'''
<p><code>SeqIO</code> reads and writes FASTA, FASTQ, GenBank, EMBL and more with one interface; <code>SeqRecord</code> objects carry the sequence plus id, description and annotated features (genes, CDS, with locations).</p>
<h3>Alignments and phylogenetics</h3>
<p><code>Bio.Align.PairwiseAligner</code> does global and local alignment with substitution matrices; <code>AlignIO</code> reads multiple alignments; <code>Bio.Phylo</code> reads, manipulates and draws trees (Newick, Nexus); wrappers run external tools (BLAST, Clustal, MAFFT).</p>
''' + C('''
from Bio import Align
aligner = Align.PairwiseAligner(mode="local", open_gap_score=-10, extend_gap_score=-0.5)
aligner.substitution_matrix = Align.substitution_matrices.load("BLOSUM62")
best = aligner.align(prot_a, prot_b)[0]
print(best.score)
''') + r'''
<h3>Databases and structures</h3>
<p><code>Bio.Entrez</code> searches and fetches from NCBI (set your email; respect rate limits). <code>Bio.PDB</code> parses PDB and mmCIF files into a structure → model → chain → residue → atom hierarchy, with tools for superposition, distances, DSSP secondary structure and neighbour searching.</p>
<h3>The wider ecosystem</h3>
<p>pysam (BAM/VCF), pyranges and bedtools (intervals), scikit-bio, Biotite (fast, modern alternative), scanpy and AnnData (single cell), RDKit (chemistry), ete3 (trees), and the Bioconductor world in R. Use Biopython for parsing and glue; for heavy computation, call specialised tools and read their outputs.</p>
''' + P(('How do you avoid loading a 3 GB FASTA into memory?', 'Iterate with <code>SeqIO.parse</code> (a generator) and process records one at a time, or index with <code>SeqIO.index</code> for random access.'),
('Why set <code>Entrez.email</code> before querying NCBI?', 'NCBI requires it to contact you about excessive usage; without it your access may be blocked.'),
('You need the distance between two residues\' alpha carbons in a PDB file. Which module?', '<code>Bio.PDB</code>: parse the structure and subtract the two <code>CA</code> atom coordinates (or use the built-in subtraction operator on atoms).')), ['d8-2', 'd12-1'])

add('d12-9', 'Advanced', r'''
<p>Scanpy is the standard Python toolkit for single-cell analysis, built on AnnData, a data structure designed for annotated matrices. Together they handle datasets from thousands to tens of millions of cells.</p>
<h2>Core ideas</h2>
<h3>The AnnData object</h3>
<p><code>adata.X</code> is the cells × genes matrix (often sparse). Around it: <code>obs</code> (per-cell metadata DataFrame: sample, cluster, QC metrics), <code>var</code> (per-gene metadata), <code>obsm</code> (per-cell matrices: PCA, UMAP coordinates), <code>varm</code>, <code>layers</code> (alternative matrices: raw counts, normalised, spliced/unspliced), <code>uns</code> (unstructured results), and <code>obsp</code>/<code>varp</code> (pairwise graphs). Saved as <code>.h5ad</code>; MuData extends it to multiple modalities.</p>
<h3>A standard workflow</h3>
''' + C('''
import scanpy as sc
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
adata.write("processed.h5ad")
''') + r'''
<h3>Ecosystem</h3>
<p>scvi-tools (deep generative models for integration, label transfer, differential expression), scVelo (RNA velocity), CellRank (fate mapping), squidpy (spatial), muon (multi-omics), decoupler (pathway and TF activity), cellxgene for interactive browsing, and Seurat as the R equivalent (interoperable via h5ad/zarr).</p>
<h3>Practical advice</h3>
<ul><li>Keep raw counts in a layer: most statistical methods need them.</li>
<li>Use <code>.copy()</code> after subsetting to avoid views that behave unexpectedly.</li>
<li>Track parameters: results depend strongly on filtering thresholds, variable-gene number, PCs, neighbours and resolution.</li>
<li>For cross-condition comparisons, aggregate to pseudobulk per sample rather than testing per cell (see the single-cell lessons).</li>
<li>Memory: use sparse matrices, backed mode or on-disk formats (zarr) for very large atlases.</li></ul>
''' + P(('Why store counts in <code>adata.layers["counts"]</code> before normalising?', 'Differential expression and pseudobulk methods need raw counts, which normalisation and log transformation would otherwise overwrite.'),
('Your UMAP separates by sample rather than cell type. What step is missing?', 'Batch integration (Harmony, scVI or similar) before building the neighbour graph.'),
('What does <code>adata.obs</code> hold?', 'A DataFrame of per-cell annotations: sample, QC metrics, clusters, cell-type labels.')), ['d8-10', 'd12-3'])

add('d12-10', 'Core', r'''
<p>R remains the language of statistics and of much of computational biology, and Bioconductor is its curated ecosystem of over 2000 biological analysis packages. Even if you work mainly in Python, many standard methods (DESeq2, limma, edgeR) are R-only.</p>
<h2>Core ideas</h2>
<h3>R basics worth knowing</h3>
<p>Vectors are the core type and operations are vectorised; data frames hold tables; factors encode categorical variables (watch their levels, which set reference groups in models); <code>&lt;-</code> is the usual assignment; indexing is 1-based. Formula notation expresses models directly: <code>y ~ treatment + batch</code>.</p>
''' + C('''
fit <- lm(log_tpm ~ treatment + batch, data = df)
summary(fit); confint(fit)
t.test(value ~ group, data = df)
''') + r'''
<h3>The tidyverse</h3>
<p>A coherent set of packages for data work: <code>dplyr</code> (filter, mutate, group_by, summarise, joins), <code>tidyr</code> (pivot_longer/wider), <code>ggplot2</code> (grammar of graphics), <code>readr</code>, <code>purrr</code>, <code>stringr</code>, with the pipe <code>|&gt;</code> chaining steps.</p>
''' + C('''
library(tidyverse)
df |>
  filter(quality > 7) |>
  mutate(log_tpm = log1p(tpm)) |>
  group_by(tissue) |>
  summarise(n = n(), mean_log = mean(log_tpm), .groups = "drop") |>
  ggplot(aes(reorder(tissue, mean_log), mean_log)) +
    geom_col() + coord_flip() + labs(x = NULL, y = "mean log TPM")
''') + r'''
<h3>Bioconductor</h3>
<p>Installed via <code>BiocManager::install()</code>, with coordinated releases and shared data structures: <code>SummarizedExperiment</code> (assay matrices + row and column metadata, the analogue of AnnData), <code>SingleCellExperiment</code>, <code>GRanges</code> (genomic intervals with powerful overlap operations). Core packages: <b>DESeq2</b> and <b>edgeR</b> (differential expression), <b>limma</b> (linear models for omics), <b>clusterProfiler</b> (enrichment), <b>Seurat</b> (single cell, CRAN), <b>GenomicRanges</b>/<b>rtracklayer</b>, <b>ComplexHeatmap</b>, <b>Bioconductor annotation</b> packages (org.Hs.eg.db, biomaRt) for ID mapping.</p>
''' + C('''
library(DESeq2)
dds <- DESeqDataSetFromMatrix(counts, colData = meta, design = ~ batch + condition)
dds <- DESeq(dds)
res <- lfcShrink(dds, coef = "condition_treated_vs_control", type = "apeglm")
''') + r'''
<h3>Practice</h3>
<p>Use RStudio or Positron; organise work as projects with <code>renv</code> for reproducible package versions; write reports with R Markdown or Quarto. Mix languages when it helps: <code>reticulate</code> calls Python from R, <code>rpy2</code> calls R from Python, and <code>anndata</code>/<code>zellkonverter</code> convert single-cell objects between ecosystems.</p>
''' + P(('Why is <code>~ batch + condition</code> better than <code>~ condition</code> when samples were processed in two batches?', 'It adjusts for batch effects, so the condition estimate is not confounded by processing differences (provided the design is not fully confounded).'),
('What is the R analogue of AnnData?', '<code>SummarizedExperiment</code> (or <code>SingleCellExperiment</code> for single-cell data).'),
('How would you run DESeq2 from a mostly Python project?', 'Export counts and metadata, run an R script (or use rpy2), and read the results table back; or use a Python reimplementation such as PyDESeq2 with care.')), ['d8-8', 'd12-3'])
