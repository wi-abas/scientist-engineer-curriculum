L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d8-12', 'Advanced', r'''
<p>In 2006 Shinya Yamanaka turned skin cells into embryonic-like stem cells by switching on just four genes. Out of some 1,600 human transcription factors (proteins that bind DNA and switch genes on or off), four were enough to rewrite a cell's identity, because they sit near the top of a hierarchy that controls thousands of other genes. That hierarchy is a <b>gene regulatory network</b> (GRN): a map of which regulators control which genes. If we could read GRNs from data, we could predict which few factors to change to turn one cell type into another, or which factor drives a cancer. The difficulty is that gene expression data show which genes rise and fall together, and genes that move together are not necessarily controlling each other. This lesson builds GRNs from a single regulated gene upwards, then shows why inferring them is hard and which evidence actually establishes an edge.</p>

<h2>Core ideas</h2>

<h3>1. One edge: a regulator and its target</h3>
<p>A GRN is a directed graph. Nodes are genes; an arrow from regulator X to target Y means X's protein binds near Y and changes how fast Y is transcribed. Arrows ideally carry a sign: activation or repression. They are also context-specific: the same factor may regulate different targets in liver and in brain, depending on which DNA regions are open.</p>
<p>Write the edge as an equation. Y's protein level changes by production minus degradation:</p>
$$\frac{dY}{dt}=\beta\,\frac{X^n}{K^n+X^n}-\gamma Y.$$
<p>The fraction $X^n/(K^n+X^n)$ is a <b>Hill function</b>: it rises from 0 to 1 as X increases, reaching one half at $X=K$. The exponent $n$ (cooperativity, often from several X molecules binding together) sets how switch-like the response is. $\beta$ is the maximal production rate and $\gamma$ the degradation rate. At steady state $dY/dt=0$, so $Y^*=\frac\beta\gamma\cdot\frac{X^n}{K^n+X^n}$.</p>
<p>Put in numbers: $\beta=10$, $\gamma=0.5$, $K=1$, $n=2$. At $X=0.3$, $Y^*=20\times0.09/1.09\approx1.7$; at $X=1$, $Y^*=10$; at $X=3$, $Y^*=18$. A tenfold change in X from 0.3 to 3 gives roughly a tenfold change in Y, but the response saturates: beyond about $3K$, more X adds little. With $n=4$, the same curve becomes a sharper switch: $Y^*=1.2$ at $X=0.5$ and $18.8$ at $X=2$. This non-linearity is one reason correlations between regulator and target can be weak even when the edge is real.</p>
<!--fig-->

<h3>2. Small circuits with characteristic behaviour</h3>
<p>Networks are built from recurring <b>motifs</b> (small wiring patterns), each with a typical behaviour:</p>
<ul><li><b>Negative autoregulation</b> (a gene represses itself): speeds up response and reduces noise.</li>
<li><b>Positive feedback</b> (two factors that activate each other, or two that repress each other): creates two stable states, a memory or switch. This is how cell-fate decisions become irreversible.</li>
<li><b>Feed-forward loop</b> (X activates Y, and both X and Y are needed to activate Z): Z responds only to a sustained X signal, filtering out brief blips because Y needs time to accumulate.</li></ul>
<p>Master regulators such as Yamanaka's factors sit in positive feedback loops that keep a cell type stable, which is why it takes forcing several of them at once to flip identity.</p>

<h3>3. What counts as evidence for an edge</h3>
<p>Different experiments measure different parts of "X regulates Y":</p>
<ul><li><b>Binding:</b> ChIP-seq and CUT&amp;RUN locate where a factor sits on DNA. But many binding events have no effect on any nearby gene, and "nearby" is ambiguous: enhancers can act on genes hundreds of thousands of letters away.</li>
<li><b>Motifs in open chromatin:</b> a factor's preferred DNA pattern (its position weight matrix) inside accessible regions (from ATAC-seq) suggests where it could bind.</li>
<li><b>Co-expression:</b> regulator and target levels vary together across samples or cells.</li>
<li><b>Perturbation:</b> knock the factor down or out (CRISPR, RNA interference) or over-express it, and see which genes change. This is the strongest causal evidence, now possible at scale with Perturb-seq, which measures the full transcriptome for thousands of perturbations.</li>
<li><b>3D contacts and genetics:</b> Hi-C shows which enhancers physically touch which promoters; expression QTLs (genetic variants that change a gene's expression) tie regulatory DNA to genes.</li></ul>

<h3>4. Why correlation misleads: a worked example</h3>
<p>Suppose factor X activates both Y and Z, and Y and Z have nothing to do with each other. Model it as $Y=X+\epsilon_1$ and $Z=X+\epsilon_2$, where X varies across cells with variance 1 and each $\epsilon$ is independent noise with variance 0.5. Then $\text{Cov}(Y,Z)=\text{Var}(X)=1$, and each of Y and Z has variance 1.5, so their correlation is $1/1.5=0.67$. A correlation network would draw a strong Y–Z edge that does not exist.</p>
<!--fig-->
<p>The cure is to ask whether Y and Z are still related once X is accounted for. Their <b>partial correlation</b> given X is the correlation between what is left of each after removing X's contribution, here $\epsilon_1$ and $\epsilon_2$, which is 0. Methods that look for direct dependencies (regression of each gene on all candidate regulators, or the ARACNe method that removes the weakest edge of every triangle) exploit exactly this. But they can only adjust for regulators that were measured, and they still cannot tell direction: correlation between X and Y is symmetric, so "X regulates Y" and "Y regulates X" look the same without extra information, such as knowing which gene is a transcription factor, timing, or perturbations.</p>

<h3>5. Inference methods, and the logic of each</h3>
<ul><li><b>Co-expression modules</b> (WGCNA): group genes that rise and fall together into modules, then correlate modules with traits. Good for finding programmes, not edges.</li>
<li><b>Regression on regulators</b> (GENIE3, GRNBoost2): for each target gene, predict its expression from the expression of all transcription factors using a tree ensemble; the factors that matter most for the prediction become candidate regulators. Restricting predictors to transcription factors supplies the direction.</li>
<li><b>SCENIC:</b> start from co-expression candidates, then keep only targets whose regulatory DNA contains the factor's motif. Indirect targets (regulated through an intermediate factor) usually lack the motif, so this step removes many of them. The surviving sets of targets, called <b>regulons</b>, get an activity score in every cell.</li>
<li><b>Multi-omic linking</b> (SCENIC+, CellOracle): connect factor to enhancer (motif in an open region) to gene (enhancer accessibility correlates with gene expression), using single-cell chromatin and RNA data together.</li>
<li><b>Dynamic models:</b> fit differential equations or on/off (Boolean) rules to time courses, which add direction because causes precede effects.</li>
<li><b>Sequence-to-expression deep learning</b> (Enformer, Borzoi): learn from DNA sequence alone which patterns drive expression, and predict the effect of mutating them.</li></ul>

<h3>6. How good are inferred networks?</h3>
<p>Benchmarks (the DREAM challenges, BEELINE for single-cell data) compare inferred edges with gold-standard networks. Precision, the fraction of predicted edges that are real, is often low. To judge a precision, compare it with random guessing. With 1,600 factors and 20,000 genes there are $3.2\times10^7$ possible edges; if 0.5% are real, random predictions have 0.5% precision. A method with 5% precision is ten times better than chance, yet 95% of its edges are still wrong. That is why inferred networks are hypotheses to be tested, best followed by perturbation experiments, and why methods that integrate several evidence types (motif plus accessibility plus co-expression) generally outperform any one alone.</p>

<h3>7. What GRNs are used for</h3>
<p>Finding master regulators of a cell type (candidates for reprogramming, as in Yamanaka's experiment); identifying factors that drive cancer cell states; simulating perturbations in silico (CellOracle shifts a factor's level in the network and predicts how cell identity moves); and interpreting disease-associated genetic variants that fall outside genes, by asking which factor's motif they disrupt and which gene that enhancer controls.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: steady state of a regulated gene</b>
<p>With $\beta=10$, $\gamma=0.5$, $K=1$, $n=2$, what level of X gives $Y^*=16$? Need $X^2/(1+X^2)=0.8$, so $X^2=4$, $X=2$. Going from $Y^*=16$ to the maximum 20 would require infinite X: saturation.</p></div>
<div class="ex"><b>Example 2: SCENIC pruning</b>
<p>GRNBoost2 lists 400 genes co-expressed with factor F. Motif analysis finds F's motif enriched near 90 of them. SCENIC keeps those 90 as F's regulon. The other 310 may be downstream of F through other factors, or merely share a cell type with F. If F is knocked out, the 90 are the best bet for direct effects.</p></div>
<div class="ex"><b>Example 3: testing a master regulator</b>
<p>A network predicts factor M drives a fibrotic state. The decisive test: knock M out in cells in the fibrotic state (and switch it on in healthy cells), then measure whether the predicted targets and the state itself change. Correlation alone, however strong, cannot settle it.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Reading correlation as regulation.</b> Common regulators and shared cell-type identity create strong correlations without edges.</li>
<li><b>Treating binding as regulation.</b> Many bound sites have no functional effect.</li>
<li><b>Assigning enhancers to the nearest gene.</b> Enhancers often control genes further away.</li>
<li><b>Forgetting context.</b> Networks inferred from one cell type do not transfer automatically to another.</li>
<li><b>Reporting inferred networks as facts.</b> Benchmark precision is low; validate key edges by perturbation.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What do $K$ and $n$ control in a Hill function?</li>
<li>Why does a common regulator create correlation between two unrelated targets?</li>
<li>How does restricting predictors to transcription factors give an inferred edge a direction?</li>
<li>Why does motif filtering remove indirect targets?</li>
<li>Why is perturbation stronger evidence than co-expression?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>TF X and gene Y are highly correlated across cells. Give two explanations other than "X activates Y".</p><details><summary>Show solution</summary><p>Both are driven by a common upstream regulator; Y regulates X; or both are markers of the same cell type and co-vary with cell identity.</p></details></div>
<div class="prob"><p>Why does SCENIC filter co-expression targets by motif enrichment?</p><details><summary>Show solution</summary><p>To keep likely direct targets with the factor's binding motif in their regulatory regions, removing many indirect correlations.</p></details></div>
<div class="prob"><p>What experiment best tests whether a predicted master regulator controls a cell state?</p><details><summary>Show solution</summary><p>Perturb it (CRISPR knockout, interference or activation) and measure whether the predicted targets and the cell state change.</p></details></div>
<div class="prob"><p>With $\beta=8$, $\gamma=2$, $K=1$, $n=1$, compute $Y^*$ at $X=1$ and $X=9$.</p><details><summary>Show solution</summary><p>$\beta/\gamma=4$. At $X=1$: $4\times0.5=2$. At $X=9$: $4\times0.9=3.6$. Ninefold more X gives only 1.8-fold more Y: saturation.</p></details></div>
<div class="prob"><p>If $Y=X+\epsilon_1$ and $Z=X+\epsilon_2$ with Var(X) = 2 and noise variances 1, what is the correlation of Y and Z?</p><details><summary>Show solution</summary><p>$\text{Cov}=2$, each variance 3, correlation $2/3\approx0.67$.</p></details></div>
<div class="prob"><p>An inference method's top 1,000 edges contain 80 true ones; random guessing would give 5. Summarise its performance.</p><details><summary>Show solution</summary><p>Precision 8%, 16 times better than chance, but 92% of predicted edges are still false. Useful for prioritising, not for stating regulation.</p></details></div>
<div class="prob"><p>Why can two mutually repressing factors act as a memory?</p><details><summary>Show solution</summary><p>Whichever is high keeps the other low, which keeps it high: two self-sustaining stable states. A transient signal can flip the switch, and the new state persists after the signal ends.</p></details></div>
<div class="prob"><p>A disease-associated variant lies in an enhancer 200 kb from the nearest gene. How would you find its target gene?</p><details><summary>Show solution</summary><p>Use 3D contact data (Hi-C or promoter capture), correlation of enhancer accessibility with gene expression across cells, eQTL data, and finally CRISPR perturbation of the enhancer to see which gene changes.</p></details></div>
</div>
''', ['d4-11', 'd8-9'])
