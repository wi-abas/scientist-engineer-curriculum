L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d8-27', 'Advanced', r'''
<p>A human cell has about 19,000 protein-coding genes. Knocking them out one at a time is now feasible in a single large experiment. Knocking them out two at a time means about 180 million pairs; adding a few thousand drugs at several doses, across hundreds of cell types, puts the number of possible experiments beyond any lab, forever. To explore that space we need models that predict how cells will respond to interventions nobody has tried, learned from the ones somebody has. That is <b>perturbation modelling</b>: predicting the effect of a gene knockout, a drug or a signal on a cell's state, including combinations and contexts never measured. It is one of the most active areas of computational biology, and also one where it is easy to fool yourself, because a model that predicts nothing can look excellent under the wrong metric. This lesson builds the main approaches from simple baselines upward and works through why evaluation is the crux.</p>

<h2>Core ideas</h2>

<h3>1. The data</h3>
<p>Modern perturbation datasets measure the effect of thousands of interventions. <b>Perturb-seq</b> combines pooled CRISPR libraries with single-cell RNA-seq, giving the full transcriptome of thousands of cells for each knocked-down gene; genome-scale versions cover every expressed gene in a cell line. <b>Chemical screens</b> with single-cell readout (such as sci-Plex) do the same for drugs at several doses. The Connectivity Map (L1000) holds bulk expression signatures for tens of thousands of compounds and genetic perturbations; DepMap holds viability effects across a thousand cancer cell lines; Cell Painting records microscope images of cells stained for several compartments. Each record is a pair: a perturbation, and the cell state it produced.</p>

<h3>2. What exactly is predicted</h3>
<ul><li><b>Unseen perturbation:</b> the expression profile after knocking out a gene never knocked out in training.</li>
<li><b>Unseen combination:</b> the effect of two perturbations together, from their individual effects.</li>
<li><b>Unseen context:</b> a known perturbation's effect in a new cell type, donor or species.</li>
<li><b>Dose and time:</b> how responses grow with dose and unfold over hours.</li></ul>
<p>The "effect" is usually the change in each gene's average (log) expression relative to control cells, a vector of 20,000 numbers called the <b>delta</b>. Distribution-level versions predict the whole spread of perturbed cells, not just the average.</p>

<h3>3. Start with baselines</h3>
<p>Before any deep model, two simple predictors set the bar.</p>
<p><b>The mean baseline.</b> Many perturbations share a generic response (stress, slowed growth). Predicting, for an unseen perturbation, the average delta of all training perturbations already captures that shared part. A model that cannot beat this has learned nothing specific.</p>
<p><b>The additive baseline for combinations.</b> On a log scale, independent effects add. If knocking out A lowers gene X by 1 log unit and knocking out B lowers it by 1, the additive prediction for A and B together is $-2$. Departures from additivity are biologically interesting: they are <b>genetic interactions</b>. If the double knockout lowers X by 4, the interaction is $-4-(-2)=-2$: <b>synergy</b>, the two act on X through redundant routes, so losing both is worse than the sum. If the double knockout lowers X by only 1, the interaction is $+1$: <b>buffering</b> or epistasis, typical when A and B lie in the same pathway, so losing one already does the damage. For growth, the same idea is usually written multiplicatively: if A alone leaves 80% fitness and B alone 70%, independence predicts $0.8\times0.7=56\%$; observing 20% means a strong negative interaction (<b>synthetic sickness</b>), the principle behind drugs that kill cancer cells carrying a particular mutation.</p>
<p>Simple linear models trained on gene features (for example, regressing each perturbation's delta on an embedding of the perturbed gene) form a third, often surprisingly strong, baseline.</p>

<h3>4. Model families and the idea behind each</h3>
<ul><li><b>Latent arithmetic.</b> Train an autoencoder (encoder to a small latent space, decoder back to expression) on all cells. If a perturbation acts as a consistent shift in latent space, compute that shift in cell types where it was measured and add it to an unperturbed cell of a new type, then decode (scGen). CPA (compositional perturbation autoencoder) extends this with separate learned vectors for each perturbation, dose and covariate, added together in latent space, which directly allows combinations and doses never seen.</li>
<li><b>Knowledge graphs.</b> To predict a never-perturbed gene, use what is known about it: its neighbours in a gene interaction or Gene Ontology graph. GEARS learns embeddings that propagate along such a graph, so a new gene borrows information from related, measured genes.</li>
<li><b>Mechanistic simulation.</b> Use an inferred gene regulatory network: set the knocked-out factor to zero and propagate the change through the network's edges (CellOracle), or use differential-equation models for well-studied pathways.</li>
<li><b>Foundation models.</b> Fine-tune a single-cell foundation model on perturbation data, or perform "in silico perturbation" by altering a gene's input token and reading the shift in the cell's embedding.</li></ul>

<h3>5. Matching cells: why optimal transport appears</h3>
<p>Sequencing destroys a cell, so we never see the same cell before and after treatment. We see a population of control cells and a different population of treated cells. To learn a cell-level response, we need a plausible correspondence: which control cell would have become which treated cell? <b>Optimal transport</b> finds the matching that moves one distribution onto the other with the least total cost. In one dimension it is simple: sort both. Control cells with marker values 1, 2, 3, 4 and treated cells with 3, 4, 5, 6 are matched 1→3, 2→4, 3→5, 4→6, each moving by 2, total squared cost 16. Matching 1→6 and 4→3 instead would cost $25+1$ for those two alone, more than the sorted matching's 8. In many dimensions the computation is harder but the idea is the same, and methods such as CellOT learn a map that transports control cells to their likely perturbed states.</p>

<h3>6. Evaluation is the hard part</h3>
<p>Here is the trap. Suppose a model predicts that a knockout changes nothing: its prediction equals the control profile. In the real data, 20 of 2,000 genes rise by 2 log units and the rest stay put. The Pearson correlation between the predicted and observed profiles, across all genes, is about 0.998. A model that learned nothing scores nearly perfectly, because the correlation is dominated by the large differences in baseline expression between genes, which any prediction that resembles a cell will reproduce.</p>
<p>Honest evaluation follows from that diagnosis:</p>
<ul><li>Compare <b>deltas</b> (predicted change versus observed change), not raw profiles.</li>
<li>Focus on the genes that actually respond (the top differentially expressed genes for each perturbation).</li>
<li>Always report the mean and additive baselines alongside the model.</li>
<li>Hold out <b>perturbations</b> (or contexts) entirely, not random cells, so the test asks the real question.</li>
<li>For distributions, use distribution distances (such as energy distance or maximum mean discrepancy) rather than only means.</li></ul>
<p>Independent benchmarks applying these rules have found that many published deep models do not outperform the simple baselines on unseen perturbations. That is not a reason for despair, but it means any claim needs these comparisons.</p>

<h3>7. Closing the loop</h3>
<p>Because experiments are expensive, models are most valuable for deciding what to test next. In <b>active learning</b> (or "lab-in-the-loop"), the model proposes the perturbations whose outcome it is most uncertain about, or that it predicts are most interesting; these are measured, the model is retrained, and the cycle repeats. Even a model that is not yet accurate can make experiments more informative than random choice.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: scoring an interaction</b>
<p>Knockout A raises gene Y by 0.5, B raises it by 0.8, and A plus B raises it by 1.3 (log scale). Additive expectation $1.3$: interaction 0. A and B act independently on Y. Had the double reached 3.0, the interaction of $+1.7$ would flag cooperation, worth mechanistic follow-up.</p></div>
<div class="ex"><b>Example 2: beating the mean baseline</b>
<p>On 100 held-out knockouts, the mean baseline achieves a correlation of 0.35 between predicted and observed deltas on the top 50 responsive genes; a new model achieves 0.38. The model's real contribution is the 0.03 above baseline, a modest gain, and should be reported as such, with uncertainty across perturbations.</p></div>
<div class="ex"><b>Example 3: choosing a split</b>
<p>A dataset has 2,000 knockouts with 100 cells each. Holding out 20% of cells at random lets every perturbation appear in training, so the test only measures interpolation. Holding out 400 whole knockouts tests prediction of unseen perturbations, the actual goal.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Evaluating with correlation of full profiles.</b> A no-change prediction scores near 1.</li>
<li><b>Omitting the mean and additive baselines.</b></li>
<li><b>Random cell-level splits.</b> Hold out perturbations or contexts.</li>
<li><b>Ignoring that cells are destroyed by measurement.</b> Before and after are different cells; matching them is an assumption.</li>
<li><b>Treating predicted effects as measured ones.</b> Predictions prioritise experiments; they do not replace them.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the average effect of all perturbations a meaningful baseline?</li>
<li>How is a genetic interaction defined relative to the additive expectation?</li>
<li>How does latent arithmetic transfer a perturbation to a new cell type?</li>
<li>Why does optimal transport appear in perturbation modelling?</li>
<li>Why can a useless model have a correlation near 1 with observed profiles?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Knockouts A and B each reduce gene X by 1 log unit; together they reduce it by 4. What does that indicate?</p><details><summary>Show solution</summary><p>A synergistic genetic interaction: the combined effect exceeds the additive expectation of 2, with interaction $-2$.</p></details></div>
<div class="prob"><p>Why is Pearson correlation of predicted versus observed expression across all genes a weak metric?</p><details><summary>Show solution</summary><p>Baseline expression differences between genes dominate it; predicting the control profile already gives a high correlation. Measure changes (deltas) on responsive genes instead.</p></details></div>
<div class="prob"><p>Why does optimal transport appear in perturbation modelling?</p><details><summary>Show solution</summary><p>Measurement destroys cells, so treated and control cells are different individuals; optimal transport finds a plausible correspondence between the two populations.</p></details></div>
<div class="prob"><p>Fitness: A alone 0.9, B alone 0.5, A and B together 0.45. Is there an interaction?</p><details><summary>Show solution</summary><p>Expected under independence $0.9\times0.5=0.45$: observed equals expected, no interaction.</p></details></div>
<div class="prob"><p>Match control cells with values 0, 5, 9 to treated cells with values 10, 2, 7 by one-dimensional optimal transport. What is the matching and total squared cost?</p><details><summary>Show solution</summary><p>Sort both: 0→2, 5→7, 9→10. Costs $4+4+1=9$.</p></details></div>
<div class="prob"><p>A model predicts unseen combinations with error 0.30; the additive baseline has error 0.31. What should the paper conclude?</p><details><summary>Show solution</summary><p>The model adds almost nothing beyond additivity; most of its apparent skill comes from the individual effects. Report this honestly and check whether it improves specifically on the interacting pairs.</p></details></div>
<div class="prob"><p>Describe how scGen would predict a drug's effect on a cell type where the drug was never applied.</p><details><summary>Show solution</summary><p>Encode cells into latent space; compute the average latent shift between treated and control cells in cell types where the drug was measured; add that shift to the latent codes of untreated cells of the new type; decode to expression.</p></details></div>
<div class="prob"><p>Why might a model choose the experiments it is most uncertain about?</p><details><summary>Show solution</summary><p>Measuring where the model is uncertain gives the most information per experiment, improving the model fastest (active learning).</p></details></div>
</div>
''', ['d8-26', 'd8-12'])
