L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-17', 'Core', r'''
<p>Take a chain of 100 amino acids. Suppose each link in the chain can sit in just three positions. Then the chain has $3^{100}\approx5\times10^{47}$ possible shapes. Even trying ten trillion shapes per second, searching them all would take about $10^{27}$ years, far longer than the age of the universe. Yet real proteins of this size fold into one precise shape in milliseconds to seconds. This is <b>Levinthal's paradox</b>, posed in 1969. Its resolution, and the question of how a protein's sequence decides its shape and its shape decides its job, is the subject of this lesson. It matters because almost everything a cell does is done by proteins, and almost every drug works by fitting into one.</p>

<h2>Core ideas</h2>

<h3>1. The backbone: a chain of flat plates</h3>
<p>A protein is a chain of amino acids joined by <b>peptide bonds</b>, written from the end with a free amino group (the N-terminus) to the end with a free carboxyl group (the C-terminus). The sequence of amino acids is the <b>primary structure</b>. The peptide bond is not an ordinary single bond: electrons are shared between the C=O and the C–N, giving the C–N bond partial double-bond character. As a result, the six atoms around each peptide bond lie flat in a rigid plane and cannot rotate about it.</p>
<p>So the backbone is a chain of flat plates, joined at the central carbon of each amino acid, where rotation is allowed about two bonds. Their angles are called φ (phi) and ψ (psi). Most combinations of φ and ψ make atoms bump into each other, so only a few regions are allowed. A map of the allowed regions, the <b>Ramachandran plot</b>, shows two main islands, corresponding to the two common regular structures below. Glycine, with no side chain, is unusually flexible; proline, whose side chain loops back onto the backbone, is unusually stiff.</p>

<h3>2. Secondary structure: helices and sheets</h3>
<p>Backbone C=O and N–H groups can hydrogen-bond to each other. Two regular patterns satisfy them neatly.</p>
<ul>
<li>The <b>α-helix</b>: the chain coils so that each C=O bonds to the N–H four amino acids further on. There are 3.6 amino acids per turn, each advancing 0.15 nm along the axis, so one turn rises 0.54 nm. Side chains point outward like the bristles of a bottle brush.</li>
<li>The <b>β-sheet</b>: stretched strands lie side by side, hydrogen-bonded between strands, running in the same direction (parallel) or opposite directions (antiparallel). Side chains point alternately above and below the sheet.</li>
</ul>
<p>Turns and loops connect these elements. These local patterns are the <b>secondary structure</b>.</p>

<h3>3. Tertiary structure: why a protein folds</h3>
<p>The full 3D fold of one chain is its <b>tertiary structure</b>. The main driving force is the <b>hydrophobic effect</b>: oily side chains force nearby water into ordered cages, and burying them together in a core releases that water, increasing entropy. A folded protein typically has an oily core and a surface of polar and charged side chains. Hydrogen bonds, salt bridges (pairs of opposite charges) and, outside the cell, disulfide bridges between cysteines add to stability.</p>
<p>Yet folded proteins are only just stable. The free energy of folding, $\Delta G=\Delta H-T\Delta S$, is the small difference between large opposing terms: many favourable contacts gained, against the large loss of freedom of a floppy chain. Typical values are only 20–60 kJ/mol, the energy of a few hydrogen bonds. How unfolded is a protein at equilibrium? The ratio unfolded to folded is $K=e^{-\Delta G/RT}$. At 40 kJ/mol and 37 °C ($RT=2.58$ kJ/mol), $K=e^{-15.5}\approx2\times10^{-7}$: almost all folded. But a single mutation costing 10–15 kJ/mol, or a modest rise in temperature, can tip the balance. Marginal stability is probably useful: proteins need flexibility to work, and need to be unfolded to be broken down and recycled.</p>

<h3>4. Folding: a funnel, not a search</h3>
<p>In the 1950s Christian Anfinsen unfolded the enzyme ribonuclease with chemicals and showed that, when he removed them, it refolded on its own into its active shape. The sequence alone contains the information for the fold (Nobel Prize 1972).</p>
<p>So how does it avoid Levinthal's impossible search? The protein does not try shapes at random. Its energy landscape is shaped like a <b>funnel</b>. Almost any local move that forms a few favourable contacts, a helical turn, a pair of oily side chains coming together, lowers the energy a little, so the chain slides downhill through ever more native-like shapes, many paths converging on the same bottom. Partially folded pieces form quickly and guide the rest. In the crowded cell, <b>chaperone</b> proteins help by shielding exposed oily patches of chains still folding, so they do not stick to other proteins on the way.</p>

<h3>5. Domains, quaternary structure and disorder</h3>
<p>Larger proteins are built from <b>domains</b>: compact units of about 50–250 amino acids that often fold on their own and do a particular job, such as binding a phosphate tag or DNA. Evolution reuses domains like modules, combining them in new arrangements; the same kinase domain appears in hundreds of human proteins. Several chains can assemble into one functional complex, the <b>quaternary structure</b>: haemoglobin is four chains, two α and two β.</p>
<p>Not every protein has a fixed shape. About 30% of human proteins contain long <b>intrinsically disordered</b> regions that stay floppy and often fold only on binding a partner. They are common in signalling and regulation, where flexibility allows one region to bind many partners, and some help form liquid-like droplets inside cells that concentrate particular molecules without a membrane.</p>

<h3>6. When folding fails</h3>
<p>Misfolded proteins expose oily surfaces and tend to clump. Some form long, extremely stable fibres called <b>amyloid</b>, rich in β-sheet. Amyloid deposits accompany Alzheimer's and Parkinson's diseases. In prion diseases, a misfolded protein can convert normal copies of the same protein to its own shape, spreading like an infection. Cells defend themselves with chaperones and with systems that tag misfolded proteins with ubiquitin for destruction.</p>

<h3>7. Shape makes function</h3>
<ul>
<li><b>Binding</b>: a binding site fits its partner in shape and chemistry, like a lock and key with charges and oily patches in matching places. Binding strength is measured by the dissociation constant $K_d$, related to free energy by $\Delta G=RT\ln K_d$. A $K_d$ of 1 nM corresponds to about −53 kJ/mol at 37 °C. Antibodies, receptors and drugs all work this way.</li>
<li><b>Catalysis</b>: an enzyme's active site holds reacting groups in exact positions.</li>
<li><b>Allostery</b>: binding at one site changes the shape, and so the activity, at another site. Many enzymes and receptors are switched this way.</li>
<li><b>Motion</b>: motor proteins such as myosin and kinesin change shape in cycles driven by ATP, walking along filaments.</li>
<li><b>Structure</b>: collagen, keratin and actin form cables and scaffolds.</li>
</ul>
<p><b>Haemoglobin</b> shows how shape gives function. Each of its four chains binds one oxygen. When one binds, its chain shifts shape slightly, and through the contacts between chains this makes the others bind oxygen more easily. This <b>cooperative binding</b> makes the curve of oxygen saturation against oxygen pressure S-shaped rather than gradual, which is exactly what is needed to load oxygen in the lungs and release it in the tissues (see Example 2).</p>

<h3>8. Seeing and predicting structure</h3>
<p>Structures are determined experimentally by X-ray crystallography (shining X-rays through a protein crystal and working back from the pattern), cryo-electron microscopy (imaging many frozen single molecules and averaging; Nobel Prize 2017) and NMR spectroscopy. The Protein Data Bank holds over 200 000 structures. Since 2020, deep-learning systems led by AlphaFold have predicted structures from sequence alone, often close to experimental accuracy (Nobel Prize 2024), and newer models predict how proteins bind to DNA, drugs and each other.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: how long is a helix?</b><p>A helix in a membrane protein must span the 3 nm oily core of the membrane. How many amino acids does it need?</p>
<p>Each amino acid adds 0.15 nm along a helix: $\frac{3.0}{0.15}=20$ amino acids. Indeed, stretches of about 20 oily amino acids in a row are how computer programs recognise membrane-spanning helices in a sequence.</p></div>

<div class="ex"><b>Example 2: why cooperative binding delivers more oxygen</b><p>Saturation follows $Y=\frac{P^n}{P_{50}^n+P^n}$, where $P$ is oxygen pressure and $P_{50}=26$ mmHg. Compare $n=2.8$ (haemoglobin) with $n=1$ (no cooperativity), for lungs at 100 mmHg and exercising muscle at 20 mmHg.</p>
<p>With $n=2.8$: lungs $Y=\frac1{1+(26/100)^{2.8}}\approx0.98$; muscle $Y=\frac1{1+(26/20)^{2.8}}\approx0.32$. It releases $0.98-0.32=66\%$ of its oxygen.</p>
<p>With $n=1$: lungs $\frac{100}{126}=0.79$; muscle $\frac{20}{46}=0.43$. It releases only 36%. Cooperativity nearly doubles delivery, by making binding steep exactly in the range between tissue and lung pressures.</p></div>

<div class="ex"><b>Example 3: a destabilising mutation</b><p>A protein's folding free energy is 30 kJ/mol. A mutation reduces it to 15 kJ/mol. What fraction is unfolded before and after, at 37 °C?</p>
<p>Before: $K=e^{-30/2.58}=e^{-11.6}\approx9\times10^{-6}$, about 1 in 100 000. After: $e^{-15/2.58}=e^{-5.8}\approx3\times10^{-3}$, about 1 in 330, a 300-fold rise. Unfolded molecules can clump and are destroyed faster, so the cell ends up with less working protein. Many disease mutations act exactly this way, which is why some drugs ("pharmacological chaperones") work by binding and stabilising the folded form.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking proteins search all shapes to find the folded one.</b> They follow a funnel-shaped energy landscape downhill; Levinthal's paradox shows a random search is impossible.</p>
<p><b>Thinking hydrogen bonds are the main force driving folding.</b> Backbone groups can hydrogen-bond to water just as well when unfolded. The hydrophobic effect is the main driver.</p>
<p><b>Assuming proteins are very stable.</b> Folded proteins are only marginally stable, which is why single mutations and heat can unfold them.</p>
<p><b>Thinking every protein has one fixed shape.</b> Many have long disordered regions that work precisely because they are flexible.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the peptide bond flat, and what does that do to the backbone's flexibility?</li>
<li>Why does burying oily side chains make folding favourable?</li>
<li>How does an energy funnel resolve Levinthal's paradox?</li>
<li>Why is it useful for proteins to be only marginally stable?</li>
<li>Why does cooperative binding help haemoglobin deliver oxygen?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A protein's surface residue changes from Lys to Glu. What might change?</p><details><summary>Show solution</summary><p>The charge flips from + to −, which could break a salt bridge, disrupt a binding surface or change solubility.</p></details></div>
<div class="prob"><p>Why does cooking an egg turn it white and solid, irreversibly?</p><details><summary>Show solution</summary><p>Heat unfolds the proteins, exposing oily cores that stick together into a tangled network that cannot refold.</p></details></div>
<div class="prob"><p>Why is haemoglobin's S-shaped binding curve useful?</p><details><summary>Show solution</summary><p>It loads oxygen almost fully in the lungs yet releases a large fraction in the tissues across a modest pressure drop.</p></details></div>
<div class="prob"><p>How long is an α-helix of 30 amino acids?</p><details><summary>Show solution</summary><p>$30\times0.15=4.5$ nm (about 8.3 turns).</p></details></div>
<div class="prob"><p>A drug binds its target with $K_d=10$ nM. What is the binding free energy at 37 °C?</p><details><summary>Show solution</summary><p>$\Delta G=RT\ln K_d=2.58\times\ln(10^{-8})=2.58\times(-18.4)\approx-48$ kJ/mol.</p></details></div>
<div class="prob"><p>A protein's folding free energy is 25 kJ/mol. What fraction of molecules is unfolded at 37 °C?</p><details><summary>Show solution</summary><p>$e^{-25/2.58}=e^{-9.7}\approx6\times10^{-5}$.</p></details></div>
<div class="prob"><p>A stretch of 22 consecutive oily amino acids appears in a protein sequence. What might it be?</p><details><summary>Show solution</summary><p>A membrane-spanning α-helix: 22 × 0.15 nm ≈ 3.3 nm, enough to cross the membrane's oily core.</p></details></div>
<div class="prob"><p>Why do Gly→Pro mutations inside an α-helix tend to be damaging?</p><details><summary>Show solution</summary><p>Proline's side chain loops onto its own backbone nitrogen, which then has no hydrogen to give a helix hydrogen bond, and its rigid ring kinks the chain, breaking the helix.</p></details></div>
</div>
''', ['d3-23', 'd4-10'])
