import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = html.escape('''from scipy.stats import hypergeom
N, K, n, k = 15000, 200, 500, 20      # universe, pathway, DE genes, overlap
p = hypergeom.sf(k - 1, N, K, n)      # P(X >= k); expected overlap n*K/N = 6.7
print(p)                              # about 1.2e-05''')

add('d8-13', 'Core', r'''
<p>Your differential expression analysis returns 500 genes. Scrolling the list, you recognise a few: two involved in cholesterol synthesis, an inflammation gene, a dozen you have never heard of. Is the drug doing something to cholesterol metabolism, or did two cholesterol genes turn up by chance among 500? Reading genes one at a time cannot answer this. <b>Pathway enrichment analysis</b> asks the question statistically: given a set of genes known to work together (a pathway), does your list contain more of them than random chance would give? This lesson derives the two standard tests from small examples, the over-representation test, which is a counting problem with an exact probability, and gene set enrichment analysis, which uses the whole ranked list, and then the traps that make enrichment results look stronger than they are.</p>

<h2>Core ideas</h2>

<h3>1. The question as a counting problem</h3>
<p>Imagine an urn holding $N$ balls, one for each gene that could have appeared in your list. $K$ of them are red: the genes in the pathway. Your experiment draws $n$ balls (the differentially expressed genes) and $k$ of them are red. If the drug had nothing to do with the pathway, your list would be like a random draw, and the number of red balls would follow the <b>hypergeometric distribution</b>.</p>
<p>The expected overlap is the list size times the pathway's share of the universe: $nK/N$. With a universe of 10,000 genes, a 100-gene pathway and 500 DE genes, expect $500\times100/10{,}000=5$. Seeing 15 is three times that. How surprising is it?</p>

<h3>2. Over-representation analysis, computed by hand</h3>
<p>Start tiny so every step can be checked. A universe of $N=20$ genes, a pathway of $K=5$, a list of $n=4$, overlap $k=3$. The number of ways to draw 4 genes from 20 is $\binom{20}{4}=4{,}845$, all equally likely under the null. The number of draws with exactly 3 pathway genes is (ways to pick 3 of the 5 pathway genes) × (ways to pick 1 of the 15 others) $=\binom53\binom{15}1=10\times15=150$. So $P(X=3)=150/4{,}845=0.031$. With all 4 from the pathway: $\binom54=5$ ways, probability 0.001. The p-value is the chance of an overlap at least as large as observed:</p>
$$P(X\ge k)=\sum_{i\ge k}\frac{\binom Ki\binom{N-K}{n-i}}{\binom Nn},$$
<p>here $0.031+0.001=0.032$. This is the same as the one-sided <b>Fisher's exact test</b> on the 2×2 table (in list or not, in pathway or not). For the larger example, 15 overlaps where 5 are expected, the sum gives $p\approx1.2\times10^{-4}$.</p>

<h3>3. The universe matters</h3>
<p>The urn must contain only genes that <em>could</em> have ended up in your list: genes that were measured and expressed enough to be tested. Suppose you study liver, where 5,000 genes are expressed, and all 100 genes of a liver-metabolism pathway are among them. A DE list of 500 includes 15 of them. With the correct universe of 5,000 the expected overlap is $500\times100/5{,}000=10$, and $P(X\ge15)\approx0.07$: not significant. Use the whole genome of 10,000 (in this toy version) as the universe and the expected overlap halves to 5, giving $p\approx1.2\times10^{-4}$. Including genes that could never be detected makes every pathway active in the tissue look enriched. This is one of the most common errors in published enrichment analyses.</p>
<!--fig-->

<h3>4. Testing thousands of pathways</h3>
<p>Databases hold thousands of gene sets, and each test is a chance for a false positive. Apply false discovery rate control (Benjamini–Hochberg) across all sets tested, exactly as with genes. Also note that ORA depends on the arbitrary cut-off used to define the list: a pathway whose genes all changed modestly, just missing the threshold, scores nothing.</p>

<h3>5. Gene set enrichment analysis: using the whole ranked list</h3>
<p>GSEA avoids the cut-off. Rank all genes by a statistic, for example from most up-regulated to most down-regulated. Then ask whether the pathway's genes cluster near the top (or the bottom) rather than being scattered. Walk down the list keeping a running score: step up when you meet a pathway gene and down otherwise, with step sizes chosen so the walk ends at zero. The <b>enrichment score</b> (ES) is the largest distance from zero reached.</p>
<p>Ten ranked genes; the set holds the genes at ranks 1, 2, 4 and 9. Steps: $+1/4$ for each of the 4 hits, $-1/6$ for each of the 6 misses. The running score goes 0.25, 0.50, 0.33, 0.58, 0.42, 0.25, 0.08, −0.08, 0.17, 0. The maximum, 0.58 at rank 4, is the ES: the set is concentrated near the top. A set at ranks 7–10 would dip to −1.0 at rank 6, a strongly negative ES, meaning concentrated at the bottom (down-regulated).</p>
<!--fig-->
<p>Is 0.58 large? It depends on set size and list length, so significance comes from <b>permutation</b>: shuffle sample labels (or gene labels) many times, recompute the ES each time, and see how often a shuffled ES is as extreme. Real GSEA weights steps by each gene's statistic, so strongly changed genes count more. Fast implementations (fgsea) make thousands of permutations practical. GSEA's strength is detecting coordinated small shifts: 40 genes of a pathway each up by 15% may never pass a significance cut-off individually, yet together they move a pathway.</p>

<h3>6. Where gene sets come from</h3>
<p>The <b>Gene Ontology</b> (next lesson) describes functions, processes and locations. KEGG draws metabolic and signalling pathways; Reactome curates individual reactions; WikiPathways is community-edited. MSigDB collects many of these plus its <b>hallmark</b> sets, 50 compact, less redundant sets (such as hallmark inflammatory response), along with cancer and immune signatures. Cell-type marker sets and sets of transcription factor targets are also used, the latter to ask which regulators might explain a list.</p>

<h3>7. Biases that create false themes</h3>
<ul><li><b>Redundancy:</b> overlapping terms (immune response, defence response, response to virus) appear together because they share genes. Cluster similar results or use compact collections.</li>
<li><b>Study bias:</b> famous genes are annotated to more sets, so lists containing them hit many terms.</li>
<li><b>Detection bias:</b> long and highly expressed genes have more reads and more power to be called DE; pathways full of such genes are enriched for technical reasons. Methods such as goseq correct for it.</li>
<li><b>Annotation is not activity:</b> a "cardiac muscle contraction" term in liver data may reflect shared cytoskeleton genes, not a beating liver.</li>
<li><b>Composition:</b> in bulk tissue, enrichment of "immune response" may just mean more immune cells in the sample.</li>
<li><b>Direction:</b> mixing up- and down-regulated genes can hide two opposite stories; analyse them separately, or use GSEA, which keeps direction.</li></ul>
<pre><code>''' + CODE + r'''</code></pre>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: expected overlap</b>
<p>Universe 15,000 expressed genes, a 200-gene pathway, 500 DE genes, overlap 20. Expected $500\times200/15{,}000=6.7$, observed three times as many, $p\approx1.2\times10^{-5}$. If 3,000 sets were tested, Bonferroni would require $p&lt;1.7\times10^{-5}$, and it passes even that.</p></div>
<div class="ex"><b>Example 2: the same list, two universes</b>
<p>As in section 3: 15 of 500 DE genes in a 100-gene pathway gives $p\approx0.07$ against the 5,000 expressed genes, but $p\approx10^{-4}$ against a 10,000-gene genome. Only the first is honest, because the other 5,000 genes were never candidates.</p></div>
<div class="ex"><b>Example 3: reading a GSEA result</b>
<p>A hallmark set has normalised ES $-2.1$ and FDR 0.002 in a drug-versus-control ranking ordered from up to down. Negative means its genes cluster at the bottom: the pathway is down-regulated by the drug. The "leading edge", the genes before the score reaches its extreme, shows which members drive the signal.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Using the whole genome as the universe.</b> Use the genes actually tested.</li>
<li><b>Not correcting for the number of gene sets tested.</b></li>
<li><b>Reading many overlapping terms as many findings.</b> They are one signal counted repeatedly.</li>
<li><b>Ignoring direction.</b> Combining up and down genes blurs both.</li>
<li><b>Treating enrichment as mechanism.</b> It points to themes worth testing, nothing more.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the hypergeometric distribution the right null model for over-representation?</li>
<li>What happens to the expected overlap when the universe is made too large?</li>
<li>Why can GSEA detect pathways that ORA misses?</li>
<li>Why is significance in GSEA assessed by permutation?</li>
<li>How can a change in cell composition produce pathway enrichment?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Universe 10,000 genes, pathway 100, DE list 500. Expected overlap by chance?</p><details><summary>Show solution</summary><p>$500\times100/10{,}000=5$.</p></details></div>
<div class="prob"><p>Why might using all 20,000 genome genes as background give misleadingly strong enrichment in a liver RNA-seq study?</p><details><summary>Show solution</summary><p>Many genes are not expressed in liver and could never be DE; this lowers the expected overlap and makes liver-expressed pathways look enriched.</p></details></div>
<div class="prob"><p>When is GSEA preferable to ORA?</p><details><summary>Show solution</summary><p>When effects are modest and spread across many genes, or when there is no natural significance cut-off.</p></details></div>
<div class="prob"><p>$N=10$, $K=4$, $n=3$. What is the probability that all 3 listed genes are in the pathway?</p><details><summary>Show solution</summary><p>$\binom43/\binom{10}3=4/120=0.033$.</p></details></div>
<div class="prob"><p>Compute the running score for a 4-gene set at ranks 1, 3, 5, 7 in a 10-gene list (steps $+0.25$ and $-1/6$). What is the ES?</p><details><summary>Show solution</summary><p>0.25, 0.083, 0.333, 0.167, 0.417, 0.25, 0.5, 0.333, 0.167, 0. ES = 0.5 at rank 7: weak concentration near the top.</p></details></div>
<div class="prob"><p>"Cell cycle" is the top enriched term in a tumour-versus-normal comparison. Give two possible explanations.</p><details><summary>Show solution</summary><p>Tumour cells divide more (a real regulatory programme), or the tumour sample simply contains more dividing cells (composition). Both are plausible; single-cell data or proliferation markers can separate them.</p></details></div>
<div class="prob"><p>Your top 20 terms are all variations of "immune response". Is that 20 findings?</p><details><summary>Show solution</summary><p>No: they share most of their genes and represent one signal. Collapse redundant terms or use a non-redundant collection such as hallmarks.</p></details></div>
<div class="prob"><p>Long genes are more often called DE in your data. How could that bias pathway results, and what fixes it?</p><details><summary>Show solution</summary><p>Pathways rich in long genes are enriched for technical reasons. Use a method that models detection probability as a function of length (such as goseq), or use a ranking-based method with appropriate weighting.</p></details></div>
</div>
''', ['d8-8'])
