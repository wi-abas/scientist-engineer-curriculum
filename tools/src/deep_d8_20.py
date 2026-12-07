L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d8-20', 'Core', r'''
<p>In 1992 a Florida dentist was suspected of having infected several of his patients with HIV. Viral genomes evolve quickly, so each infected person carries a slightly different version of the virus. Investigators sequenced the virus from the dentist, the patients and other local people with HIV, and built a family tree of the sequences. Several patients' viruses clustered with the dentist's, closer to his than to anyone else's in the area: strong evidence of transmission from him. Reconstructing such trees from sequences is <b>phylogenetics</b>. It traces outbreaks, dates when species split, sorts genes into families and maps the history of life. This lesson builds it from small examples: what a tree represents, how to correct distances for hidden changes, three ways to choose a tree (distances, parsimony, likelihood) and how to say how confident you are.</p>

<h2>Core ideas</h2>

<h3>1. What a tree says</h3>
<p>The <b>leaves</b> (tips) of a phylogenetic tree are the sequences or species you sampled. Each internal <b>node</b> is an inferred common ancestor, and each <b>branch</b> a line of descent. Branch lengths usually measure the amount of change, in substitutions per site, or sometimes time. A <b>clade</b> is an ancestor together with all its descendants: in a tree of human, chimpanzee and mouse, (human, chimpanzee) is a clade because they share an ancestor not shared with mouse.</p>
<p>A <b>rooted</b> tree has a starting point, the oldest ancestor, so it shows the direction of time. An <b>unrooted</b> tree shows only which tips are related to which. Most methods produce unrooted trees, which are then rooted with an <b>outgroup</b>, a sequence known to have branched off before all the others (a fish to root a tree of mammals), or by assuming changes accumulate at a roughly constant rate (a <b>molecular clock</b>).</p>

<h3>2. Why tree search is hard</h3>
<p>How many unrooted trees are there for $n$ tips? With 3 tips there is exactly one. A fourth tip can be attached to any of the 3 branches, giving 3 trees. Each tree with $k$ tips has $2k-3$ branches, so the next tip can join in $2k-3$ places. Multiplying: $1\times3\times5\times\cdots\times(2n-5)$, written $(2n-5)!!$. For 6 tips: $1\times3\times5\times7=105$. For 10: about 2 million. For 20: about $2\times10^{20}$. Checking every tree is impossible beyond a dozen or so tips, so programs search cleverly: build a reasonable tree, then try local rearrangements (such as swapping subtrees across a branch) and keep improvements.</p>

<h3>3. Counting differences, and correcting for hidden ones</h3>
<p>Start from a <b>multiple sequence alignment</b>: columns of positions believed to share ancestry (with unreliable, gap-filled columns trimmed). The simplest measure of how far apart two sequences are is $p$, the fraction of sites that differ. But $p$ underestimates the true amount of change. If a site mutated A→G and later G→A, we see no difference; if it went A→G→T, we see one difference for two events. The longer the time, the more such hidden changes.</p>
<p>The <b>Jukes–Cantor</b> model corrects for this by assuming every base changes to each of the other three at the same rate. Under that model, the chance that a site is still the same in two sequences separated by $d$ expected substitutions per site works out to $\frac14+\frac34e^{-4d/3}$. (It starts at 1 when $d=0$ and decays toward $\frac14$, the chance two random bases match.) So the expected fraction of differences is $p=\frac34(1-e^{-4d/3})$. Solving for $d$:</p>
$$d=-\frac34\ln\left(1-\frac43p\right).$$
<p>For $p=0.1$, $d=0.107$: little correction. For $p=0.3$, $d=0.383$. For $p=0.6$, $d=1.21$, double the observed. As $p$ approaches 0.75, $d$ goes to infinity: the sequences look random and the distance cannot be estimated. More realistic models let rates differ by type of change, since <b>transitions</b> (A↔G, C↔T, chemically similar swaps) happen more often than <b>transversions</b> (K80 model), let all six kinds of change differ (GTR, general time reversible), and let some sites evolve faster than others (+Γ, a gamma distribution of rates) or not at all (+I, invariant sites). Programs such as ModelFinder pick the best model by comparing how well each fits.</p>

<h3>4. Distance methods: neighbour joining</h3>
<p>Given a table of corrected distances, the obvious idea is to join the closest pair first. That fails when one lineage evolves faster. Take a true tree in which A and B are sisters, C and D are sisters, with branch lengths A 1, B 4, C 4, D 1 and an internal branch of 2.5. Path lengths give the distances: AB = 5, CD = 5, AD = 4.5, AC = 7.5, BD = 7.5, BC = 10.5. The closest pair is A and D, which are not sisters: they are both slow-evolving, so they look similar.</p>
<p><b>Neighbour joining</b> corrects for this by penalising tips that are far from everything. For each tip compute $r_i$, the sum of its distances: $r_A=17$, $r_B=23$, $r_C=23$, $r_D=17$. Then for each pair compute $Q_{ij}=(n-2)d_{ij}-r_i-r_j$ with $n=4$ tips, and join the pair with the smallest $Q$. $Q_{AB}=2\times5-17-23=-30$, $Q_{CD}=-30$, $Q_{AD}=9-34=-25$, and the remaining pairs are also $-25$. Neighbour joining joins A with B, correctly. The branch from the new node to A is $\frac{d_{AB}}2+\frac{r_A-r_B}{2(n-2)}=2.5-1.5=1$, exactly the true length. The method then treats the joined pair as one tip and repeats. It is fast and good for large quick trees, though it discards information by reducing sequences to distances.</p>

<h3>5. Parsimony: the fewest changes</h3>
<p><b>Maximum parsimony</b> prefers the tree that explains the alignment with the fewest substitutions. For one site where A and B have letter A and C and D have G, the tree ((A,B),(C,D)) needs a single change on the internal branch, while ((A,C),(B,D)) needs two. Summing over sites scores each tree. Parsimony is intuitive but can be fooled. When two unrelated lineages both have long branches, they independently acquire many changes, some of which happen to match by chance, and parsimony reads those coincidences as shared ancestry: <b>long-branch attraction</b>. Model-based methods correct for multiple hits and are much less prone to it.</p>

<h3>6. Maximum likelihood</h3>
<p><b>Maximum likelihood</b> asks: for a given tree with branch lengths and a substitution model, what is the probability of the observed alignment? Choose the tree and parameters that make it largest. Take two sequences of 10 sites differing at 3. Under Jukes–Cantor, a matching site has probability proportional to $\frac14+\frac34e^{-4d/3}$ and a differing one to $\frac14-\frac14e^{-4d/3}$. The log-likelihood $7\ln(\cdot)+3\ln(\cdot)$ is largest at $d=0.383$, matching the Jukes–Cantor distance for $p=0.3$, as it must. For many sequences, the likelihood of each column sums over all possible letters at the ancestral nodes (computed efficiently by working from tips to root, Felsenstein's pruning algorithm), columns are multiplied, and tree search explores topologies. IQ-TREE and RAxML-NG are the standard programs.</p>
<p><b>Bayesian</b> methods (MrBayes, BEAST) instead sample trees in proportion to their posterior probability using Markov chain Monte Carlo, giving a whole distribution of trees. BEAST also uses sampling dates and clock models to put branches in calendar time.</p>

<h3>7. How confident is a clade?</h3>
<p>The <b>bootstrap</b> resamples alignment columns with replacement to make many pseudo-alignments of the same length, rebuilds the tree from each, and reports for each clade the percentage of trees containing it. If a clade relies on a handful of columns, it often disappears in resampled data. Values above about 70% (or posterior probabilities above 0.95) are usually taken as support; 45% is weak. Pitfalls remain that no resampling fixes: poor alignment, long-branch attraction, recombination (different parts of a genome having different histories), horizontal gene transfer, <b>incomplete lineage sorting</b> (when species split rapidly, individual gene trees can disagree with the species tree) and paralogs mistaken for orthologs.</p>

<h3>8. Phylodynamics: trees in real time</h3>
<p>For fast-evolving pathogens, sampling dates on the tips calibrate the clock. If genomes collected in March and June differ by about 6 substitutions per 30,000 sites on average, the rate is about 2 per month, and the root of the tree estimates when the outbreak began. The shape of the tree carries more: rapid branching means rapid spread. Nextstrain applied this to SARS-CoV-2 in near real time, tracking variants as they arose and moved between regions.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: correcting a distance</b>
<p>Two genes differ at 45 of 300 aligned sites, $p=0.15$. $d=-\frac34\ln(1-0.2)=0.167$. The correction is small at this level; with 150 of 300 differing ($p=0.5$) it is large: $d=-\frac34\ln(1/3)=0.82$.</p></div>
<div class="ex"><b>Example 2: parsimony on four sites</b>
<p>Sites (tips A, B, C, D): site 1 is A, A, G, G; site 2 is C, C, T, T; site 3 is A, G, A, G; site 4 is T, T, T, C. Tree ((A,B),(C,D)) needs 1+1+2+1 = 5 changes; tree ((A,C),(B,D)) needs 2+2+1+1 = 6. Parsimony prefers ((A,B),(C,D)). Site 4, with a change on one tip only, costs 1 on every tree and so does not help choose.</p></div>
<div class="ex"><b>Example 3: interpreting support</b>
<p>A clade grouping two bat viruses has 98% bootstrap support; a clade placing them next to a human virus has 52%. Conclusion: the bat viruses are confidently each other's closest relatives, but their relationship to the human virus is unresolved by these data.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Reading tip order as meaningful.</b> Branches can rotate around nodes; only the branching pattern matters.</li>
<li><b>Using raw $p$ distances for divergent sequences.</b> They underestimate change.</li>
<li><b>Joining the closest pair first.</b> Unequal rates mislead; neighbour joining corrects for this.</li>
<li><b>Ignoring low support.</b> A clade at 45% bootstrap is not established.</li>
<li><b>Assuming one gene tree equals the species tree.</b> Lineage sorting, transfer and paralogy can make them differ.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does the number of trees grow as $(2n-5)!!$?</li>
<li>Why does the observed fraction of differences underestimate the true number of changes?</li>
<li>Why did joining the closest pair fail in the four-tip example, and what does $Q$ correct for?</li>
<li>What is long-branch attraction?</li>
<li>What does a bootstrap value of 70% mean?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Two sequences differ at 30% of sites. Jukes–Cantor corrected distance?</p><details><summary>Show solution</summary><p>$-\frac34\ln(1-0.4)=0.383$ substitutions per site, more than the observed 0.30.</p></details></div>
<div class="prob"><p>A clade has 45% bootstrap support. How much should you trust it?</p><details><summary>Show solution</summary><p>Weakly: the data do not consistently support that grouping.</p></details></div>
<div class="prob"><p>How many unrooted trees are there for 6 taxa?</p><details><summary>Show solution</summary><p>$7!!=7\times5\times3\times1=105$.</p></details></div>
<div class="prob"><p>Why can the Jukes–Cantor distance not be computed when $p\ge0.75$?</p><details><summary>Show solution</summary><p>$1-\frac43p\le0$, so the logarithm is undefined: sequences that differ this much look as different as random sequences and carry no distance information.</p></details></div>
<div class="prob"><p>In the neighbour-joining example, compute the branch length from the new node to B.</p><details><summary>Show solution</summary><p>$d_{AB}-1=5-1=4$ (or $\frac52+\frac{23-17}4=4$), matching the true length.</p></details></div>
<div class="prob"><p>At a site, tips A, B, C, D have T, C, T, C. How many changes do the trees ((A,B),(C,D)) and ((A,C),(B,D)) need?</p><details><summary>Show solution</summary><p>((A,B),(C,D)): 2 changes. ((A,C),(B,D)): 1 change. This site supports ((A,C),(B,D)).</p></details></div>
<div class="prob"><p>Root a tree of five mammals. What would you add and why?</p><details><summary>Show solution</summary><p>An outgroup, such as a bird or reptile, known to have diverged before the mammals split; the root lies on the branch leading to it.</p></details></div>
<div class="prob"><p>Virus genomes sampled 4 months apart differ by about 8 substitutions on average along the tree. Estimate the rate.</p><details><summary>Show solution</summary><p>About 2 substitutions per genome per month. Extrapolating back from the tip dates estimates when the common ancestor existed.</p></details></div>
</div>
''', ['d8-4', 'd4-24'])
