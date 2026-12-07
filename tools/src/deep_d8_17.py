L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d8-17', 'Advanced', r'''
<p>A chain of 100 amino acids folds into its working shape in about a millisecond. Yet if each amino acid could take just three orientations and the chain tried them one after another, there would be about $3^{99}\approx1.7\times10^{47}$ shapes to test; at ten trillion shapes per second, the search would take some $5\times10^{26}$ years, vastly longer than the age of the universe. This is <b>Levinthal's paradox</b>, and its resolution (proteins do not search randomly; they slide down a funnel-shaped energy landscape) shows that the sequence alone contains enough information to find the structure. For fifty years, though, nobody could compute that structure from the sequence. In 2020 a neural network, AlphaFold2, began predicting single protein chains with accuracy often close to experiment. This lesson explains where the information comes from (evolution), how it is read (co-evolution and deep learning), how to judge a prediction, and what predictions still cannot tell you.</p>

<h2>Core ideas</h2>

<h3>1. Sequence determines structure</h3>
<p>In the 1960s Christian Anfinsen unfolded a small enzyme with chemicals, removed them, and watched it refold by itself into its active shape. Nothing else was needed: the amino-acid sequence encodes the fold, because the folded state has the lowest free energy (oily side chains buried in the core, polar ones on the surface, hydrogen bonds satisfied). In principle, then, structure could be computed from physics. In practice, physics-based simulation of folding is enormously expensive and the energy functions are not accurate enough. The breakthrough came from a different source of information.</p>

<h3>2. Evolution leaves clues: co-evolution</h3>
<p>Collect hundreds or thousands of versions of the same protein from different species and line them up in a <b>multiple sequence alignment</b> (MSA). Each column holds the amino acids found at one position across evolution. Now suppose positions 30 and 85 touch in the folded protein, a negatively charged aspartate (D) at 30 paired with a positively charged lysine (K) at 85. If a mutation turns K into a negative residue, the two would repel and the protein would misfold, unless position 30 also changes to a positive residue. Over evolution, contacting positions therefore change together: they <b>co-evolve</b>.</p>
<p>Make this measurable with a tiny MSA of eight sequences. Column $i$ reads D, D, E, E, D, E, D, E; column $j$ reads K, K, R, R, K, R, K, R; column $k$ reads A, G, A, G, G, A, A, G. Whenever $i$ is D, $j$ is K; whenever $i$ is E, $j$ is R. Column $k$ shows no such link. <b>Mutual information</b> quantifies it:</p>
$$\text{MI}(i,j)=\sum_{a,b}p(a,b)\log_2\frac{p(a,b)}{p(a)\,p(b)}.$$
<p>For $i$ and $j$: the pairs (D,K) and (E,R) each have frequency 1/2, and each single letter also has frequency 1/2, so each term is $\frac12\log_2\frac{1/2}{1/4}=\frac12$ and MI $=1$ bit: knowing one column tells you the other completely. For $i$ and $k$, every combination occurs with frequency 1/4 = 1/2 × 1/2, so every log is 0 and MI $=0$. High MI flags a likely contact.</p>
<p>Raw MI has a weakness: if A contacts B and B contacts C, then A and C also appear correlated, an indirect chain. <b>Direct coupling analysis</b> (around 2011) fitted a global statistical model to the whole MSA that explains all correlations at once, separating direct couplings from such chains. Its top-ranked pairs were real contacts often enough that a list of predicted contacts could guide the folding of a chain into roughly the right shape. Deep networks then learned to read these signals far better.</p>

<h3>3. AlphaFold2 in outline</h3>
<ul><li><b>Inputs:</b> the sequence, an MSA of its relatives found by searching huge sequence databases, and optionally known structures of similar proteins (templates).</li>
<li><b>Two representations, refined together.</b> An MSA representation (each sequence at each position) and a <b>pair representation</b> (a vector for every pair of residues, describing their relationship, such as how far apart they are likely to be). The core block, the <b>Evoformer</b>, is a transformer: an attention-based network in which each element gathers information from the others. Information flows between the two representations over 48 blocks: co-variation patterns in the MSA update the pair picture, and the pair picture guides attention over the MSA.</li>
<li><b>Geometric consistency.</b> "Triangle" updates make each pair's distance consistent with the third sides of triangles: if residue $i$ is close to $j$ and $j$ is close to $k$, then $i$ cannot be far from $k$. Distances must obey the triangle inequality.</li>
<li><b>Structure module.</b> Each residue is treated as a rigid frame (a position plus an orientation), and the network moves all frames simultaneously into 3D, using attention that does not change if the whole protein is rotated or shifted. Then side-chain angles are added.</li>
<li><b>Recycling.</b> The output is fed back in for several more passes, refining it. Training compares predicted and true atom positions directly, end to end, on structures from the Protein Data Bank.</li></ul>
<p>The AlphaFold Database now holds predicted structures for over 200 million proteins, nearly every known protein sequence.</p>

<h3>4. Knowing when to trust a prediction</h3>
<p>Every prediction comes with confidence estimates learned during training, and reading them is essential.</p>
<ul><li><b>pLDDT</b> (predicted local distance difference test, 0–100) per residue: how well the local environment of that residue is likely to match the true structure. Above 90: very high, side chains generally reliable. 70–90: backbone generally right. Below 50: usually not a structure at all; often an <b>intrinsically disordered region</b>, a part of the protein that has no fixed shape on its own and appears as a loose ribbon.</li>
<li><b>PAE</b> (predicted aligned error), a matrix over all residue pairs: if the prediction were aligned on residue $i$, how far off (in ångströms, Å; 1 Å $=10^{-10}$ m) would residue $j$ be? Low PAE inside two blocks and high PAE between them means each domain is confident but their relative orientation is not.</li></ul>
<p>Why does a deep MSA help? Co-variation is a statistical signal; detecting that two positions change together needs many independent sequences. A protein with thousands of diverse relatives provides it; an orphan protein with five relatives gives little, and confidence (and accuracy) drop accordingly.</p>

<h3>5. Beyond single chains</h3>
<p>AlphaFold-Multimer extended the approach to protein complexes, and AlphaFold3 (2024) predicts structures of proteins together with DNA, RNA, small molecules and ions, replacing the structure module with a <b>diffusion</b> model that generates atom positions by starting from noise and iteratively denoising. Open alternatives include RoseTTAFold, OpenFold, Boltz and Chai. <b>Protein language models</b> such as ESM-2 learn from hundreds of millions of single sequences by predicting masked amino acids; to do that well they implicitly learn which positions co-vary, so ESMFold can predict structure from one sequence with no MSA. It is much faster, and less accurate for proteins with few relatives.</p>

<h3>6. What predictions cannot tell you</h3>
<ul><li><b>One static shape.</b> Proteins move: channels open and close, enzymes clamp onto substrates. A prediction usually shows one state, not the ensemble or the motion between states.</li>
<li><b>Effects of single mutations.</b> The network learned from evolution what the family looks like; one destabilising change usually leaves the predicted structure almost identical. Use stability predictors or experiments to assess whether a mutation unfolds the protein.</li>
<li><b>Disorder, orphans and some interfaces.</b> Disordered regions, novel folds with no relatives, and antibody–antigen contacts (where co-evolution across two species is absent) remain hard.</li>
<li><b>Ligands and affinity.</b> Predicted ligand poses are less reliable than backbones, and predictions do not give binding strength.</li></ul>
<p>High confidence is not proof. Key conclusions should be checked experimentally, but predictions now routinely help solve experimental structures (as starting models for crystallography, fitted into cryo-electron microscopy maps), interpret disease variants (AlphaMissense), find binding pockets, plan mutations and design new proteins.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: reading pLDDT</b>
<p>A 400-residue prediction shows pLDDT above 90 for residues 1–250, below 40 for 251–310 and about 85 for 311–400. Residues 251–310 are probably a disordered linker: do not interpret their coordinates. Check the PAE between the two ordered regions before trusting how they sit relative to each other.</p></div>
<div class="ex"><b>Example 2: partial co-variation</b>
<p>Change the last sequence's column $j$ entry from R to K in the eight-sequence example (so $j$ reads K, K, R, R, K, R, K, K). Now D still always pairs with K, but E pairs with R three times and K once. MI drops from 1 bit to about 0.55 bits: still a strong signal, but weaker. Real columns have noise like this, which is why thousands of sequences are needed.</p></div>
<div class="ex"><b>Example 3: a mutation question</b>
<p>A patient's protein has a glycine replaced by tryptophan in the core. The AlphaFold model of the mutant looks the same as the normal one. That does not mean the mutation is harmless: the network was not trained to predict stability changes. Placing a huge side chain where a tiny glycine fitted is likely to disrupt packing, which stability calculations or experiments should test.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Interpreting low-pLDDT regions as structure.</b> They are often disordered.</li>
<li><b>Trusting domain arrangement without checking PAE.</b></li>
<li><b>Using predictions to judge single-mutation effects.</b></li>
<li><b>Treating a predicted ligand pose as an experimental one.</b></li>
<li><b>Assuming one predicted structure captures how the protein works.</b> Many functions involve shape changes.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>How does Levinthal's paradox show that folding is not a random search?</li>
<li>Why do contacting residues co-evolve?</li>
<li>What does mutual information measure, and what is its weakness for contact prediction?</li>
<li>What do pLDDT and PAE each tell you?</li>
<li>Why does a deep MSA usually improve predictions?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A predicted structure has two confident domains but high PAE between them. Interpretation?</p><details><summary>Show solution</summary><p>Each domain's fold is reliable, but their relative orientation is not.</p></details></div>
<div class="prob"><p>Why does a deep MSA usually improve AlphaFold2 predictions?</p><details><summary>Show solution</summary><p>More diverse relatives give stronger co-evolution signals about which residues are in contact.</p></details></div>
<div class="prob"><p>Can AlphaFold2 tell you whether a point mutation destabilises a protein?</p><details><summary>Show solution</summary><p>Not reliably: predictions often barely change for single mutations. Use stability predictors and experiments.</p></details></div>
<div class="prob"><p>For a 50-residue chain with 3 orientations per residue, how many conformations would a random search face (use $3^{49}$)? At $10^{13}$ per second, how long?</p><details><summary>Show solution</summary><p>$3^{49}\approx2.4\times10^{23}$; time $\approx2.4\times10^{10}$ s, about 760 years. Even a small protein could not fold by random search.</p></details></div>
<div class="prob"><p>Two MSA columns: column 1 is A, A, B, B and column 2 is X, Y, X, Y. Compute their mutual information.</p><details><summary>Show solution</summary><p>Each pair (A,X), (A,Y), (B,X), (B,Y) has frequency 1/4, equal to the product of single frequencies $1/2\times1/2$. All logs are 0, so MI $=0$: no co-variation.</p></details></div>
<div class="prob"><p>An AlphaFold model has pLDDT below 50 over a 60-residue region. Interpretation?</p><details><summary>Show solution</summary><p>Low confidence, often an intrinsically disordered or flexible region; do not over-interpret its coordinates.</p></details></div>
<div class="prob"><p>Why are antibody–antigen interfaces harder to predict than interfaces within one protein family?</p><details><summary>Show solution</summary><p>The antibody and antigen did not co-evolve as a pair across species (antibodies are generated anew in each individual), so the MSA contains no co-variation signal linking them.</p></details></div>
<div class="prob"><p>Why can a protein language model predict structure from a single sequence?</p><details><summary>Show solution</summary><p>Trained to predict masked residues across hundreds of millions of sequences, it internalises family-level patterns, including co-variation, so the information an MSA would supply is partly stored in its weights.</p></details></div>
</div>
''', ['d4-36', 'd7-16', 'd8-4'])
