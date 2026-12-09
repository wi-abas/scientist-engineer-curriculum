import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = html.escape('''library(DESeq2)
dds <- DESeqDataSetFromMatrix(counts, colData = meta, design = ~ batch + condition)
dds <- dds[rowSums(counts(dds) >= 10) >= 3, ]     # drop genes with almost no reads
dds <- DESeq(dds)                                 # size factors, dispersions, tests
res <- results(dds, contrast = c("condition", "treated", "control"), alpha = 0.05)
res <- lfcShrink(dds, coef = "condition_treated_vs_control", type = "apeglm")''')

add('d8-8', 'Core', r'''
<p>Three dishes of cells get a drug and three get a placebo. RNA-seq counts reads for 20,000 genes in each dish. For one gene, the treated dishes show 210, 180 and 260 reads and the control dishes 100, 90 and 130. Did the drug double the gene's activity, or are these just the ups and downs you would see between any six dishes? Now ask that question 20,000 times. Even if the drug did nothing at all, testing 20,000 genes at a 5% threshold would flag about 1,000 of them by luck. <b>Differential expression</b> (DE) analysis answers both problems: it models how much counts vary when nothing is going on, so that it can recognise real changes, and it controls how many of the reported genes are false alarms. This lesson builds the method step by step: fold changes, normalisation, the right noise model, the test, and multiple-testing correction.</p>

<h2>Core ideas</h2>

<h3>1. Fold change on a log scale</h3>
<p>The natural measure of change is the ratio of expression levels, the <b>fold change</b>. Ratios are awkward: doubling is 2, halving is 0.5, and these do not look symmetric. Taking logarithms base 2 fixes it: doubling becomes $+1$, halving $-1$, no change 0, and a fourfold rise $+2$. So results are reported as <b>log₂ fold change</b> (LFC). An LFC of $-1.5$ means a fold change of $2^{-1.5}\approx0.35$, about 2.8 times lower.</p>

<h3>2. Normalisation: making samples comparable</h3>
<p>If sample 2 was sequenced twice as deeply as sample 1, every gene gets roughly twice the reads. That is not biology, so each sample gets a <b>size factor</b> to divide by. The naive choice, total reads, fails when a few very highly expressed genes change: they eat a large share of the reads and make everything else look lower (the composition effect). DESeq2's <b>median-of-ratios</b> method avoids this by assuming that most genes do not change. Work it through with four genes in two samples:</p>
<table><tr><th>gene</th><th>S1</th><th>S2</th><th>geometric mean</th><th>S1 ratio</th><th>S2 ratio</th></tr>
<tr><td>g1</td><td>100</td><td>200</td><td>141.4</td><td>0.71</td><td>1.41</td></tr>
<tr><td>g2</td><td>50</td><td>100</td><td>70.7</td><td>0.71</td><td>1.41</td></tr>
<tr><td>g3</td><td>30</td><td>30</td><td>30.0</td><td>1.00</td><td>1.00</td></tr>
<tr><td>g4</td><td>400</td><td>800</td><td>565.7</td><td>0.71</td><td>1.41</td></tr></table>
<p>For each gene, compute a reference level, the geometric mean across samples (the square root of the product, for two samples). Divide each count by its gene's reference. Each sample's size factor is the median of its ratios: 0.71 for S1, 1.41 for S2. S2 was sequenced twice as deeply. After dividing, g1, g2 and g4 are identical in both samples, while g3 has 42 versus 21: g3 is the gene that really changed, by half. The median ignores the odd one out, which is the whole point. edgeR's TMM method follows the same idea with a trimmed mean.</p>

<h3>3. The right noise model: why counts need special statistics</h3>
<p>Why not just run a t-test on each gene? Counts are whole numbers, never negative, and their spread grows with their mean: a gene averaging 10 reads might range from 5 to 15, one averaging 10,000 from 8,000 to 12,000. A t-test assumes a bell curve with the same spread in both groups, and with three samples per group it cannot estimate that spread reliably.</p>
<p>Start with pure counting noise. If the true share of reads were fixed, the count would follow a Poisson distribution, with variance equal to the mean. Real replicates vary more, because the biology itself varies between dishes or animals. The <b>negative binomial</b> distribution captures both: variance $=\mu+\alpha\mu^2$. The first term is counting noise; the second is biological, with $\alpha$ the <b>dispersion</b> (the squared biological coefficient of variation). For $\mu=100$ and $\alpha=0.1$, the variance is $100+1{,}000=1{,}100$, a standard deviation of 33 rather than Poisson's 10. Such extra variance is called <b>overdispersion</b>, and ignoring it would make every small difference look significant.</p>
<!--fig-->

<h3>4. Borrowing strength across genes</h3>
<p>Each gene has its own dispersion, but three replicates per group give a very noisy estimate: by bad luck one gene's three values may happen to agree closely, making its dispersion look tiny and its test wildly overconfident. The fix is to notice that genes with similar mean expression tend to have similar dispersion. DESeq2 and edgeR fit a trend of dispersion against mean across all genes, then pull each gene's estimate toward the trend, more strongly when the gene's own estimate is unreliable. This <b>empirical Bayes shrinkage</b> uses the 20,000 genes to help each one, which is what makes three replicates workable at all.</p>

<h3>5. The test for one gene</h3>
<p>DESeq2 fits a <b>generalised linear model</b> for each gene: the log of the expected count is a sum of terms, one for each factor in the design (the size factor, the condition, perhaps the batch). The fitted condition coefficient is the LFC, with a standard error (SE) reflecting the noise. The <b>Wald test</b> divides them: $z=\text{LFC}/\text{SE}$. Under "no change", $z$ is approximately standard normal. For LFC $=1.0$ and SE $=0.3$, $z=3.33$ and the two-sided p-value is about $0.0009$.</p>
<p>The design formula describes the experiment. <code>~ condition</code> compares groups. <code>~ batch + condition</code> estimates the batch effect and the condition effect together, so the condition effect is measured within batches. <code>~ patient + treatment</code> handles paired samples (before and after in the same patient) by comparing each patient with themselves. <code>~ genotype + treatment + genotype:treatment</code> includes an <b>interaction</b> term asking whether the treatment works differently in different genotypes. One thing no formula can fix: if every treated sample was in batch 2 and every control in batch 1, the two effects are perfectly confounded and cannot be separated.</p>

<h3>6. Twenty thousand tests: the false discovery rate</h3>
<p>A p-value below 0.05 means a result this extreme would happen 5% of the time with no real effect. Across 20,000 genes with no real effects, that gives about 1,000 false positives. Two kinds of correction exist. <b>Bonferroni</b> divides the threshold by the number of tests, guarding against even one false positive; with 20,000 tests it demands $p&lt;2.5\times10^{-6}$ and misses most real effects. The <b>false discovery rate</b> (FDR) asks for something more useful: among the genes reported, the expected fraction of false ones should be at most, say, 5%.</p>
<p>The <b>Benjamini–Hochberg</b> procedure controls the FDR. Sort the $m$ p-values from smallest to largest. Find the largest rank $k$ for which $p_{(k)}\le\frac{k}{m}q$, where $q$ is the target FDR, and report the $k$ smallest. With ten p-values 0.001, 0.008, 0.012, 0.03, 0.04, 0.2, 0.3, 0.5, 0.7, 0.9 and $q=0.05$, the thresholds are $0.005k$: 0.005, 0.010, 0.015, 0.020, 0.025, ... The first three p-values pass (0.001, 0.008, 0.012), the fourth (0.03 against 0.020) fails, and no later one passes, so three genes are reported. Bonferroni at $0.05/10=0.005$ would report only one. Why does the rule work? If all $m$ hypotheses were null, p-values would be spread evenly between 0 and 1, so about $mt$ of them would fall below any threshold $t$; requiring the $k$ reported genes to fall below $kq/m$ keeps the expected number of false ones at about $m\times kq/m=kq$, a fraction $q$ of the $k$. The adjusted p-value (padj) reported for each gene is the smallest $q$ at which it would be included.</p>
<!--fig-->

<h3>7. Reading the results</h3>
<p>For each gene the output lists the LFC, p-value and padj. A <b>volcano plot</b> shows LFC across and $-\log_{10}p$ up, so the interesting genes sit in the two top corners: large change and strong evidence. An <b>MA plot</b> shows LFC against average expression, revealing that low-count genes have the noisiest fold changes. That is why LFC shrinkage (such as apeglm) pulls noisy estimates toward zero for ranking and plotting. If you care only about changes above a minimum size, test that directly (DESeq2's <code>lfcThreshold</code>) rather than filtering significant genes by LFC afterwards, which does not control the error rate.</p>
<!--fig-->
<pre><code>''' + CODE + r'''</code></pre>
<p>A gene list is a starting point. Statistical significance is not biological importance; a list goes on to pathway analysis and to validation (qPCR, protein measurements, functional experiments). In tissue samples, beware changes in cell-type composition: if a treatment kills immune cells, every immune gene goes down without any cell changing its expression.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the opening gene</b>
<p>Treated 210, 180, 260; control 100, 90, 130 (assume equal size factors). Means 216.7 and 106.7, ratio 2.03, LFC $\approx1.02$. The spread within groups is modest relative to the means, each group's squared coefficient of variation is about 0.035, of which counting noise explains less than 0.01, so the dispersion is about 0.03. That gives an SE of about 0.23 on the log₂ scale and $z\approx4.5$: a convincing change for a single gene, and very likely to survive FDR correction.</p></div>
<div class="ex"><b>Example 2: size factors catch depth</b>
<p>From the median-of-ratios table, S2 has size factor 1.41 and S1 0.71. Dividing g1's counts gives $100/0.71=141$ and $200/1.41=141$: no change. g3 gives $30/0.71=42$ and $30/1.41=21$: halved. Using total reads instead (580 and 1,130) would also roughly halve g3 but slightly distort the rest; with a big composition shift, it would distort everything.</p></div>
<div class="ex"><b>Example 3: how many false discoveries?</b>
<p>20,000 genes are tested and 1,000 have padj below 0.05. On average at most about 5%, so roughly 50, are false discoveries. You cannot tell which 50, which is why key genes are validated independently.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Using raw p-values across thousands of genes.</b> Always use FDR-adjusted values.</li>
<li><b>Normalising by TPM and feeding that to DESeq2 or edgeR.</b> They need counts.</li>
<li><b>Confounded designs.</b> Condition perfectly aligned with batch, sex or date cannot be rescued by any model.</li>
<li><b>Filtering by fold change after testing</b> and claiming FDR control for "big" changes; test against a threshold instead.</li>
<li><b>Treating a non-significant gene as unchanged.</b> Absence of evidence with three replicates is weak evidence of absence.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is a log₂ scale used for fold changes?</li>
<li>Why does median-of-ratios normalisation resist a few genes changing a lot?</li>
<li>What do the two terms of the negative binomial variance represent?</li>
<li>Why does sharing information across genes help with three replicates?</li>
<li>In Benjamini–Hochberg, why does the threshold grow with the rank $k$?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A gene has log₂ fold change $-1.5$. What is the fold change?</p><details><summary>Show solution</summary><p>$2^{-1.5}=0.35$: about 2.8-fold down.</p></details></div>
<div class="prob"><p>A gene's mean count rises from 100 to 300. What is the LFC?</p><details><summary>Show solution</summary><p>$\log_2 3\approx1.58$.</p></details></div>
<div class="prob"><p>For mean 400 and dispersion 0.05, compute the negative binomial variance and compare its standard deviation with Poisson.</p><details><summary>Show solution</summary><p>$400+0.05\times160{,}000=8{,}400$, SD about 92, versus Poisson's 20.</p></details></div>
<div class="prob"><p>20,000 genes tested, 1,000 with padj below 0.05. About how many are false discoveries?</p><details><summary>Show solution</summary><p>Up to about 5%, roughly 50 (FDR control holds on average).</p></details></div>
<div class="prob"><p>Apply Benjamini–Hochberg at $q=0.1$ to the p-values 0.002, 0.02, 0.03, 0.15, 0.6.</p><details><summary>Show solution</summary><p>Thresholds $0.02k$: 0.02, 0.04, 0.06, 0.08, 0.10. Ranks 1–3 pass (0.002, 0.02, 0.03); 0.15 exceeds 0.08 and 0.6 exceeds 0.10. Three genes reported.</p></details></div>
<div class="prob"><p>All control samples were sequenced in run 1 and all treated samples in run 2. Can you include "run" in the model?</p><details><summary>Show solution</summary><p>No: run and condition are perfectly confounded, so their effects cannot be separated.</p></details></div>
<div class="prob"><p>Compute median-of-ratios size factors for two samples with genes (10, 20), (40, 80), (5, 50).</p><details><summary>Show solution</summary><p>Geometric means 14.1, 56.6, 15.8. S1 ratios 0.71, 0.71, 0.32, median 0.71. S2 ratios 1.41, 1.41, 3.16, median 1.41. The third gene is the changed one.</p></details></div>
<div class="prob"><p>A bulk tumour study finds all T-cell genes "down" after treatment. Give an explanation other than reduced expression per cell.</p><details><summary>Show solution</summary><p>Fewer T cells in the sample (a composition change). Estimate cell proportions (deconvolution) or use single-cell data.</p></details></div>
</div>
''', ['d8-7', 'd1-27'])
