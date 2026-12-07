L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d8-26', 'Advanced', r'''
<p>Hide one amino acid in a protein sequence and ask a model to guess it. To guess well across hundreds of millions of proteins, the model has to learn which residues fit in a buried core, which pairs of positions change together because they touch, which motifs bind metals. Nobody labels any of this; the sequences alone are the teacher. Models trained this way, and their cousins trained on DNA, single-cell profiles and microscope images, are called <b>biological foundation models</b>: large networks pretrained once on huge unlabelled datasets and then reused for many tasks. They are biology's counterpart of large language models. This lesson explains how they are trained and used, works through the zero-shot scoring of a mutation, and then the part that matters most in practice: how to tell whether one actually beats a simple method.</p>

<h2>Core ideas</h2>

<h3>1. Self-supervised pretraining</h3>
<p>Labelled biological data are scarce (a few thousand measured enzyme activities, say), but unlabelled data are vast: hundreds of millions of protein sequences, thousands of genomes, tens of millions of single-cell profiles. <b>Self-supervised</b> objectives create a task from unlabelled data itself. In <b>masked modelling</b>, about 15% of the input tokens are hidden and the model predicts them from the rest. In <b>next-token prediction</b>, the model predicts each token from those before it. In <b>contrastive learning</b>, the model learns to place two views of the same object (two crops of an image, two measurements of one cell) close together and different objects apart.</p>
<p>How is the guess scored? The model outputs a probability for each possible token, and the loss is $-\ln$ of the probability given to the true one. Guessing uniformly among 20 amino acids gives loss $\ln20\approx3.0$; a model that puts probability 0.6 on the right answer scores $0.51$. Driving the loss down across billions of examples forces the model's internal representation to capture whatever regularities make residues predictable, and those regularities are largely structure and function.</p>

<h3>2. The main families</h3>
<table><tr><th>Data</th><th>Examples</th><th>Typical uses</th></tr>
<tr><td>Protein sequences</td><td>ESM-2, ESM-3, ProtT5</td><td>embeddings for function prediction, variant effect scores, structure (ESMFold)</td></tr>
<tr><td>DNA</td><td>Nucleotide Transformer, Evo, HyenaDNA; Enformer and Borzoi (trained on labelled expression tracks)</td><td>regulatory element prediction, variant effects on expression</td></tr>
<tr><td>Single-cell expression</td><td>Geneformer, scGPT, UCE, scFoundation</td><td>cell-type annotation, batch integration, simulated perturbation</td></tr>
<tr><td>Structure</td><td>AlphaFold3, RFdiffusion, ProteinMPNN</td><td>structure prediction and design</td></tr>
<tr><td>Imaging and pathology</td><td>models trained on millions of slide images</td><td>tumour classification, biomarker prediction from stained tissue</td></tr></table>
<p>Each needs a <b>tokenisation</b>, a way to cut data into units. Proteins use amino acids; DNA uses single nucleotides or k-mers. A cell's expression profile has no natural order, so models invent one: Geneformer ranks genes by expression and feeds the ranked gene names as a "sentence"; others bin expression values into tokens attached to gene identities.</p>

<h3>3. Three ways to use a pretrained model</h3>
<ul><li><b>Embeddings plus a simple model.</b> Run your sequences or cells through the frozen network and take an internal vector (often the average over positions) as a description. Fit a linear or tree model on your few labelled examples. Cheap, hard to overfit, and the right first step.</li>
<li><b>Fine-tuning.</b> Continue training the network on your labelled task. Parameter-efficient methods such as LoRA (which trains small low-rank additions to the weight matrices instead of all weights) make this affordable, but with few labels it overfits easily.</li>
<li><b>Zero-shot scoring.</b> Use the pretraining objective directly, with no labels at all.</li></ul>

<h3>4. Zero-shot variant scoring, worked out</h3>
<p>At position 45 of a protein, the normal (wild-type) residue is leucine. A patient carries proline there. Mask position 45 and ask a protein language model for its probabilities: say it gives leucine 0.6 and proline 0.01. The score is the log-likelihood ratio</p>
$$s=\ln\frac{P(\text{mutant})}{P(\text{wild type})}=\ln\frac{0.01}{0.6}\approx-4.1.$$
<p>A strongly negative score says the model, having seen this protein family's evolution, finds proline here very unexpected, which suggests it is damaging. A substitution the model considers nearly as plausible, say 0.3 against 0.5, scores $\ln0.6=-0.5$, mild. Why does this work? Evolution has already filtered out most damaging changes, so residues common at a position in the family are tolerated and rare ones usually are not; the model has absorbed those statistics. Such scores correlate well with deep mutational scanning measurements for many proteins, without any training labels. They capture evolutionary plausibility, not specific disease mechanisms, so they serve as one line of evidence.</p>

<h3>5. Evaluating honestly</h3>
<p>Impressive benchmarks often hide two problems.</p>
<p><b>Leakage.</b> Proteins come in families. If a close relative of a test protein was in the training set, the model can succeed by recall rather than understanding. Splits must be made by sequence similarity: cluster all proteins at, say, 30% identity and put whole clusters in either training or test. For cells, split by donor or study; for genomes, by chromosome or species.</p>
<p><b>Weak baselines.</b> Benchmarks have shown that several single-cell foundation models do not beat simple methods: highly variable genes plus PCA for clustering, or, for predicting the effect of a perturbation on expression, a model that always predicts the average effect of all perturbations, or a linear model. A claim of usefulness requires beating strong simple baselines on genuinely new conditions (unseen cell types, unseen perturbations), with metrics that focus on what changes rather than on the many genes that stay constant. Training data biases also carry through: well-studied organisms, popular tissues and genomes mostly of European ancestry are over-represented.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: choosing a strategy</b>
<p>You have 300 enzymes with measured thermostability. Start with embeddings from a protein language model plus ridge regression, evaluated with cluster-based splits. Fine-tune only if that clearly helps on held-out clusters; with 300 labels, full fine-tuning of a large model is very likely to overfit.</p></div>
<div class="ex"><b>Example 2: a suspicious benchmark</b>
<p>A paper reports 95% accuracy predicting enzyme class from sequence with random train–test splits. When re-split by 30% identity clusters, accuracy falls to 70%. The first number measured how well the model recognises close relatives; the second is the honest estimate for a truly new enzyme.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Random splits on related data.</b> Split by homology cluster, donor or study.</li>
<li><b>No simple baseline.</b> Always compare with PCA, linear models or mean predictors.</li>
<li><b>Treating zero-shot scores as diagnoses.</b> They measure evolutionary plausibility.</li>
<li><b>Fine-tuning a huge model on a tiny dataset</b> without checking a frozen-embedding baseline.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does predicting masked residues teach a model about structure and function?</li>
<li>What are the three ways to use a pretrained model, and when would you pick each?</li>
<li>What does a log-likelihood ratio of $-4$ mean for a variant?</li>
<li>Why must train and test sets be split by similarity?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How might a protein language model score a missense variant without any labelled data?</p><details><summary>Show solution</summary><p>Mask the position and compare the model's probability of the mutant with that of the wild-type residue; very unlikely substitutions are predicted damaging.</p></details></div>
<div class="prob"><p>Why must train and test proteins be split by sequence-similarity clusters?</p><details><summary>Show solution</summary><p>Close relatives in both sets let the model memorise rather than generalise, inflating performance.</p></details></div>
<div class="prob"><p>A single-cell model claims to predict perturbation effects. What baselines should it beat?</p><details><summary>Show solution</summary><p>Simple ones: predicting the average shift across all perturbations, or linear models on gene features. Several published models struggle to beat these.</p></details></div>
<div class="prob"><p>A model gives the true residue probability 0.25. What is its loss for that position, and how does it compare with uniform guessing?</p><details><summary>Show solution</summary><p>$-\ln0.25=1.39$, versus $\ln20\approx3.0$ for uniform guessing over 20 amino acids.</p></details></div>
<div class="prob"><p>Wild type has probability 0.4 and the mutant 0.2. Compute the score and interpret.</p><details><summary>Show solution</summary><p>$\ln(0.2/0.4)=-0.69$: a mild penalty, the mutant is fairly plausible in this family, so probably tolerated.</p></details></div>
<div class="prob"><p>A cell foundation model is trained mostly on blood and brain data. What risk arises when you use it on kidney organoids?</p><details><summary>Show solution</summary><p>Distribution shift: kidney cell states are under-represented, so embeddings may blur or mislabel them. Check against simple baselines and known markers on your own data.</p></details></div>
</div>
''', ['d7-18', 'd8-9', 'd8-17'])
