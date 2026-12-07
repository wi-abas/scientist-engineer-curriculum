import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

BASICS = html.escape('''x <- c(4, 8, 15)          # a numeric vector
x * 2                      # 8 16 30: operations apply element by element
x[1]                       # 4: indexing starts at 1
df <- data.frame(sample = c("s1", "s2", "s3", "s4"),
                 batch = factor(c("B1", "B1", "B2", "B2")),
                 condition = factor(c("control", "treated", "control", "treated")),
                 y = c(5, 7, 6, 8))
levels(df$condition)       # "control" "treated": the first level is the reference
model.matrix(~ batch + condition, data = df)
fit <- lm(y ~ batch + condition, data = df)
coef(fit)                  # (Intercept) 5, batchB2 1, conditiontreated 2''')

TIDY = html.escape('''library(tidyverse)
df |>
  filter(quality > 7) |>
  mutate(log_tpm = log1p(tpm)) |>
  group_by(tissue) |>
  summarise(n = n(), mean_log = mean(log_tpm), .groups = "drop") |>
  ggplot(aes(reorder(tissue, mean_log), mean_log)) +
    geom_col() + coord_flip() + labs(x = NULL, y = "mean log TPM")''')

DESEQ = html.escape('''library(DESeq2)
meta$condition <- relevel(factor(meta$condition), ref = "control")
dds <- DESeqDataSetFromMatrix(counts, colData = meta, design = ~ batch + condition)
dds <- DESeq(dds)
res <- lfcShrink(dds, coef = "condition_treated_vs_control", type = "apeglm")''')

add('d12-10', 'Core', r'''
<p>You run a differential expression analysis in R and find that your treatment lowers a key gene twofold. A colleague reruns the same code and gets the gene going <em>up</em> twofold. Nobody changed the data. The difference: your samples were labelled "control" and "treated", theirs "WT" and "KO", and R sorts category labels alphabetically and compares everything with the first one. Your comparison was treated versus control; theirs was WT versus KO, the reverse. Small conventions like this decide what an analysis means. R is the language in which most statistical methods for genomics were first written, and <b>Bioconductor</b> is its curated collection of more than 2,000 packages for biological data, including standard tools (DESeq2, edgeR, limma) that have no full Python equivalent. This lesson covers the language features that matter most for analysis, especially how R turns a model formula into numbers, and the Bioconductor data structures.</p>

<h2>Core ideas</h2>

<h3>1. The language in brief</h3>
<p>The basic object in R is the <b>vector</b>, and operations are <b>vectorised</b>: they apply element by element without a loop. Indexing starts at 1, not 0. <code>&lt;-</code> is the usual assignment. A <b>data frame</b> holds a table whose columns can have different types. A <b>factor</b> is a categorical variable with a fixed set of <b>levels</b>; the first level is the <b>reference</b> that statistical models compare against, and by default levels are sorted alphabetically.</p>
<pre><code>''' + BASICS + r'''</code></pre>

<h3>2. From formula to numbers: the design matrix</h3>
<p>R describes models with <b>formulas</b>: <code>y ~ batch + condition</code> means "explain y by batch and condition". Behind the scenes, <code>model.matrix</code> converts the formula into a <b>design matrix</b>: one row per sample, one column per coefficient. For the four samples above (two batches, each with a control and a treated sample), it has three columns: an intercept (all 1s), <code>batchB2</code> (1 for samples in batch B2) and <code>conditiontreated</code> (1 for treated samples). The rows are $(1,0,0)$, $(1,0,1)$, $(1,1,0)$ and $(1,1,1)$.</p>
<p>Each sample's predicted value is the sum of the coefficients in the columns where its row has a 1. With values 5, 7, 6, 8: sample 1 (B1, control) is the intercept alone, 5. Sample 2 (B1, treated) is intercept plus treatment, so treatment $=7-5=2$. Sample 3 (B2, control) is intercept plus batch, so batch $=6-5=1$. Sample 4 should be $5+1+2=8$, and it is. The treatment coefficient, 2, is the treated-minus-control difference measured <em>within</em> batches, which is exactly why including batch in the formula protects the estimate from batch differences.</p>
<p>Now the opening puzzle. If the levels are "KO" and "WT", alphabetical order makes KO the reference, the column becomes <code>conditionWT</code>, and its coefficient is WT minus KO: the opposite sign. Setting the reference explicitly with <code>relevel(..., ref = "WT")</code> fixes it. Other formula pieces follow the same logic: <code>~ patient + treatment</code> gives each patient its own baseline, for paired designs; <code>~ genotype * treatment</code> adds an <b>interaction</b> column (the product of the genotype and treatment columns) whose coefficient asks whether the treatment effect differs between genotypes.</p>

<h3>3. The tidyverse</h3>
<p>The tidyverse is a coherent set of packages for everyday data work: <code>dplyr</code> (filter rows, create columns, group and summarise, join tables), <code>tidyr</code> (reshape between long and wide), <code>ggplot2</code> (a "grammar of graphics": map data columns to visual properties, then add layers), <code>readr</code>, <code>purrr</code> and <code>stringr</code>. The pipe <code>|&gt;</code> passes the result of one step into the next, so analyses read top to bottom.</p>
<pre><code>''' + TIDY + r'''</code></pre>

<h3>4. Bioconductor and its data structures</h3>
<p>Bioconductor packages are installed with <code>BiocManager::install()</code> and released together twice a year, so versions are tested to work with each other. Their power comes from shared data structures. A <b>SummarizedExperiment</b> holds one or more assay matrices (features × samples, for example counts and normalised values) together with row metadata (gene information) and column metadata (sample information), kept aligned when subset: the R analogue of AnnData, with the axes transposed (genes are rows). <b>SingleCellExperiment</b> extends it with reduced dimensions such as PCA. <b>GRanges</b> stores genomic intervals (chromosome, start, end, strand) and computes overlaps efficiently, answering questions like "which peaks lie within 1 kb of a gene start?".</p>
<p>Core packages: <b>DESeq2</b> and <b>edgeR</b> (count-based differential expression), <b>limma</b> (linear models for many kinds of omics data), <b>clusterProfiler</b> (enrichment analysis), <b>GenomicRanges</b> and <b>rtracklayer</b> (intervals and genome annotation files), <b>ComplexHeatmap</b>, and annotation packages such as <code>org.Hs.eg.db</code> and <code>biomaRt</code> for converting between gene identifiers. <b>Seurat</b>, the main R single-cell toolkit, lives on CRAN (R's general package repository).</p>
<pre><code>''' + DESEQ + r'''</code></pre>

<h3>5. Working reproducibly, and across languages</h3>
<p>Use an editor such as RStudio or Positron; organise each analysis as a project; record package versions with <code>renv</code> so the analysis can be rerun years later; write reports that mix code and results with R Markdown or Quarto. Mixing languages is routine: <code>reticulate</code> calls Python from R, <code>rpy2</code> calls R from Python, and <code>zellkonverter</code> or <code>anndata</code> readers convert single-cell objects between the two ecosystems.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: reading a coefficient name</b>
<p>DESeq2 reports a coefficient <code>condition_treated_vs_control</code> with log₂ fold change $-1.2$. The name says treated is compared with the reference control: the gene is about $2^{1.2}\approx2.3$ times lower in treated samples. Had the reference been "treated", the same data would give $+1.2$ for control versus treated.</p></div>
<div class="ex"><b>Example 2: a confounded design</b>
<p>If both control samples were in batch B1 and both treated in B2, the design matrix columns for batch and condition would be identical. The model cannot separate them; R reports a coefficient as not estimable (NA) and DESeq2 refuses the design with an error about a matrix that is not full rank. The fix is in the experiment, not the code.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Leaving the reference level to alphabetical order.</b> Set it with <code>relevel</code>.</li>
<li><b>Off-by-one indexing</b> when translating code from Python.</li>
<li><b>Mixing gene identifier types</b> (symbols, Ensembl, Entrez) without mapping.</li>
<li><b>Not recording package versions.</b> Results can change between Bioconductor releases.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What does the first level of a factor control in a model?</li>
<li>How does <code>~ batch + condition</code> estimate the condition effect within batches?</li>
<li>What is a SummarizedExperiment, and what is its Python analogue?</li>
<li>Why are Bioconductor packages released together?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why is <code>~ batch + condition</code> better than <code>~ condition</code> when samples were processed in two batches?</p><details><summary>Show solution</summary><p>It adjusts for batch effects, so the condition estimate is not confounded by processing differences (provided the design is not fully confounded).</p></details></div>
<div class="prob"><p>What is the R analogue of AnnData?</p><details><summary>Show solution</summary><p><code>SummarizedExperiment</code> (or <code>SingleCellExperiment</code> for single-cell data), with genes as rows.</p></details></div>
<div class="prob"><p>How would you run DESeq2 from a mostly Python project?</p><details><summary>Show solution</summary><p>Export counts and metadata, run an R script (or use rpy2), and read the results table back; or use a Python reimplementation such as PyDESeq2, checking results against the original.</p></details></div>
<div class="prob"><p>For four samples with values 10, 13, 12, 15 (B1 control, B1 treated, B2 control, B2 treated), find the intercept, batch and treatment coefficients of <code>~ batch + condition</code>.</p><details><summary>Show solution</summary><p>Intercept 10, treatment $13-10=3$, batch $12-10=2$; check $10+2+3=15$.</p></details></div>
<div class="prob"><p>A factor has levels "KO" and "WT". Which is the reference by default, and how do you make WT the reference?</p><details><summary>Show solution</summary><p>"KO" (alphabetical). Use <code>relevel(factor(x), ref = "WT")</code> or set <code>levels</code> explicitly.</p></details></div>
<div class="prob"><p>What does <code>c(2, 4, 6)[2]</code> return in R, and what would index 2 give in Python?</p><details><summary>Show solution</summary><p>R returns 4 (1-based indexing); Python's <code>[2, 4, 6][2]</code> returns 6 (0-based).</p></details></div>
</div>
''', ['d8-8', 'd12-3'])
