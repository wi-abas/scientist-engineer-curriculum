L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d8-18', 'Advanced', r'''
<p>A typical folded protein is only barely stable. The energy holding it together, after all the attractions and repulsions are counted, is about the same as a few hydrogen bonds. A single wrong amino acid can tip the balance, and that is the root of many inherited diseases: the protein is made correctly but spends too much time unfolded, where it is destroyed or clumps together. The same thin margins govern how proteins bind each other and how drugs bind proteins: a drug that binds ten times more tightly needs only a small extra energy. This lesson builds the thermodynamics of folding and binding from one equation that links energy to probability, works out with numbers why small energy changes have large effects, and then surveys the computational and experimental tools built on these ideas.</p>

<h2>Core ideas</h2>

<h3>1. One equation: from energy to probability</h3>
<p>Consider a protein that can be either folded (F) or unfolded (U), flipping back and forth. At equilibrium the ratio of the two populations is a constant, $K=[U]/[F]$. Thermodynamics links this ratio to the <b>free energy difference</b> between the states (the energy change adjusted for entropy, the number of ways each state can be arranged) by an exponential law.</p>
$$\Delta G=-RT\ln K\qquad\Longleftrightarrow\qquad K=e^{-\Delta G/RT}.$$
<p>Here $R$ is the gas constant and $T$ the absolute temperature; at 25 °C, $RT=0.593$ kcal/mol. The exponential is the crucial feature: free energy is the logarithm of a probability ratio, so adding a fixed amount of energy multiplies the ratio by a fixed factor. Every $RT\ln10=1.36$ kcal/mol changes $K$ tenfold.</p>

<h3>2. Why proteins fold, and why only just</h3>
<p>Folding is a contest. Driving it: the <b>hydrophobic effect</b> (oily side chains hidden from water in the core; water molecules forced to order themselves around exposed oily groups regain freedom when those groups are buried), hydrogen bonds, attractions between charges, and tight packing (van der Waals contacts). Opposing it: the loss of <b>conformational entropy</b>, since an unfolded chain can wiggle into an astronomical number of shapes and the folded one into very few. Both sides are large, hundreds of kcal/mol, and they nearly cancel. The net stability, written $\Delta G_{\text{unfold}}$ (the free energy of unfolding), is typically only 5–15 kcal/mol.</p>
<p>Put numbers in. With $\Delta G_{\text{unfold}}=5$ kcal/mol, $K=[U]/[F]=e^{-5/0.593}\approx2.2\times10^{-4}$: about 0.02% of molecules are unfolded at any moment. Now a mutation destabilises the protein by $\Delta\Delta G=3$ kcal/mol (the change in stability caused by a mutation), leaving 2 kcal/mol. Then $K=e^{-2/0.593}\approx0.034$, and the unfolded fraction is $K/(1+K)\approx3.3\%$, about 150 times more. Unfolded chains expose sticky oily residues, so they are tagged for destruction or aggregate. That is how a single mutation causes disease without damaging the protein's active site at all.</p>
<p>Why does folding happen fast despite Levinthal's paradox (previous lesson)? The energy landscape is shaped like a <b>funnel</b>: from almost any unfolded shape, many small steps lead downhill toward the native state, so the chain never searches randomly. Rugged funnels with local dips create <b>kinetic traps</b> where molecules get stuck in misfolded forms; cells use <b>chaperones</b>, helper proteins that rescue such molecules. Small proteins fold in microseconds to seconds.</p>

<h3>3. Measuring stability</h3>
<p>Stability is measured by unfolding the protein gradually, with heat or with a chemical denaturant such as urea, while watching a signal that differs between F and U: circular dichroism (sensitive to helices and sheets), the fluorescence of buried tryptophans, or heat absorbed (differential scanning calorimetry). The <b>melting temperature</b> $T_m$ is where $K=1$, half folded. Fitting the curve gives $\Delta G_{\text{unfold}}$, and comparing mutant with normal protein gives $\Delta\Delta G$. Computational tools (FoldX, Rosetta, machine-learning predictors) estimate $\Delta\Delta G$, while <b>deep mutational scanning</b> measures the effects of thousands of variants at once by linking each variant's DNA to a readout of its stability or function.</p>

<h3>4. Binding uses the same equation</h3>
<p>A protein P binds a ligand L (a drug, a hormone, another protein) to form a complex PL. The <b>dissociation constant</b> $K_d=[P][L]/[PL]$ is the ligand concentration at which half the protein is bound. Smaller $K_d$ means tighter binding. The binding free energy is $\Delta G=RT\ln K_d$ (with $K_d$ in mol/L). For $K_d=1$ nM, $\Delta G=0.593\times\ln(10^{-9})=-12.3$ kcal/mol; for 1 µM, $-8.2$. A thousandfold improvement in affinity costs only 4.1 kcal/mol, three times 1.36.</p>
<p>The fraction of protein bound at ligand concentration $[L]$ follows from the definition: $\theta=[L]/([L]+K_d)$. At $[L]=K_d$, half bound; at $10K_d$, 91%; at $100K_d$, 99%. Going from 91% to 99% occupancy needs ten times more ligand: this saturation shape governs drug dosing.</p>
<p>Binding is also a rate process. Molecules meet with an <b>on-rate</b> $k_{on}$ and separate with an <b>off-rate</b> $k_{off}$; at equilibrium the two flows balance, which gives $K_d=k_{off}/k_{on}$. With $k_{on}=10^6$ M⁻¹s⁻¹ and $k_{off}=10^{-3}$ s⁻¹, $K_d=10^{-9}$ M. The <b>residence time</b> $1/k_{off}$ is 1,000 s, a complex half-life of $\ln2/k_{off}\approx11.5$ minutes. Two drugs with equal $K_d$ can differ tenfold in $k_{off}$; the slower one stays on its target longer, even after its concentration in the blood falls, which can matter more than affinity. Binding is measured by surface plasmon resonance and biolayer interferometry (which follow binding in real time and give both rates), and by isothermal titration calorimetry (which measures the heat released and so separates energy from entropy).</p>

<h3>5. What makes an interface</h3>
<p>Protein–protein interfaces are usually large (about 1,500–2,000 Å² of buried surface), with shape complementarity, buried oily patches ringed by polar contacts, and water molecules bridging gaps. Energy is not spread evenly: mutating each interface residue to alanine one at a time ("alanine scanning") shows that a few <b>hot spots</b> contribute most of the binding energy, often more than 2 kcal/mol each, while many contribute almost nothing. Hot spots are where small molecules have the best chance of breaking an interaction.</p>

<h3>6. Computing structures, motions and affinities</h3>
<ul><li><b>Docking</b> samples many placements (poses) of a ligand in a pocket and scores each with a fast function. It often finds the right pose but ranks affinities poorly, because quick scores crudely approximate solvation, entropy and protein flexibility, all of which are large terms that nearly cancel.</li>
<li><b>Molecular dynamics</b> (MD) simulates every atom by Newton's laws, with forces from a <b>force field</b> (a parametrised model of bonds, angles, charges and van der Waals contacts) in time steps of about 2 femtoseconds ($2\times10^{-15}$ s). A microsecond takes 500 million steps, which is why reaching biologically slow motions needs special hardware or enhanced-sampling tricks. MD reveals flexibility, hidden pockets and allostery (binding at one site changing another).</li>
<li><b>Free energy calculations</b> (free energy perturbation, thermodynamic integration) "alchemically" transform one ligand into a related one in simulation, in the bound state and in water, and take the difference. Errors around 1 kcal/mol, which is about a factor of 5 in $K_d$, make them useful for ranking close analogues in drug design. MM/PBSA is a cheaper, rougher approximation.</li>
<li><b>Co-folding models</b> (AlphaFold3 and successors) predict complexes directly from sequences and ligand structures, but their outputs are predictions, not affinities.</li></ul>

<h3>7. When folding goes wrong</h3>
<p>Some proteins, or fragments of them, can refold into <b>amyloid</b>: long fibrils in which strands from many molecules stack into a continuous sheet. Amyloid deposits mark Alzheimer's disease (amyloid-β and tau), Parkinson's disease (α-synuclein) and transthyretin amyloidosis. <b>Prions</b> are misfolded proteins that template the misfolding of normal copies. In other diseases the problem is too little working protein: many cystic fibrosis mutations destabilise the CFTR channel so that cells destroy it before it reaches the membrane. Therapies follow from the thermodynamics. <b>Kinetic stabilisers</b> such as tafamidis bind the native transthyretin tetramer and raise the barrier to its dissociation, the first step toward amyloid. <b>Correctors</b> for CFTR bind the protein during folding and stabilise it enough to reach the membrane.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: how much stability is enough?</b>
<p>A protein has $\Delta G_{\text{unfold}}=8$ kcal/mol, so $K=e^{-8/0.593}\approx1.4\times10^{-6}$. A destabilising mutation of 3 kcal/mol leaves 5, unfolded fraction $2\times10^{-4}$: still tiny. The same mutation in a protein with only 4 kcal/mol leaves 1, unfolded fraction $e^{-1/0.593}/(1+e^{-1/0.593})\approx16\%$. Identical mutations have very different consequences depending on the starting margin, which is why stabilising mutations elsewhere can rescue a destabilised protein.</p></div>
<div class="ex"><b>Example 2: affinity from energy</b>
<p>A medicinal chemist adds a group that makes one extra hydrogen bond worth 1.4 kcal/mol. $K_d$ is multiplied by $e^{-1.4/0.593}\approx0.094$: about tenfold tighter binding, say from 100 nM to 9 nM. Often, though, the gain is smaller than expected because the new contact also costs entropy or displaces a well-placed water molecule.</p></div>
<div class="ex"><b>Example 3: occupancy and dose</b>
<p>A drug has $K_d=10$ nM and its free concentration at the target is 100 nM. Occupancy $=100/110=91\%$. To reach 99% it would need about 1 µM, ten times the dose, with a matching rise in side-effect risk. A drug with slower $k_{off}$ might keep high occupancy between doses instead.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Thinking of stability as large.</b> Net folding free energies are small differences between huge terms.</li>
<li><b>Forgetting the exponential.</b> A few kcal/mol means orders of magnitude in populations or $K_d$.</li>
<li><b>Using docking scores as affinities.</b> They rank poses, not binding strengths.</li>
<li><b>Ignoring kinetics.</b> Equal $K_d$ does not mean equal behaviour in the body.</li>
<li><b>Assuming a mutation away from the active site is harmless.</b> Destabilising the fold reduces the amount of working protein.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does every 1.36 kcal/mol change an equilibrium constant tenfold at 25 °C?</li>
<li>What drives folding and what opposes it?</li>
<li>How can a mutation far from the active site cause loss of function?</li>
<li>Why is $K_d=k_{off}/k_{on}$?</li>
<li>Why is docking good at poses but poor at affinities?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A mutation destabilises a protein by 3 kcal/mol; wild-type $\Delta G_{\text{unfold}}=5$ kcal/mol. Fraction unfolded at 25 °C before and after?</p><details><summary>Show solution</summary><p>Before: $e^{-5/0.593}\approx2\times10^{-4}$ (0.02%). After: $K=e^{-2/0.593}\approx0.034$, unfolded fraction about 3.3%, roughly 150 times more, which can promote degradation or aggregation.</p></details></div>
<div class="prob"><p>Two drugs have equal $K_d$, but drug A has a 10 times slower $k_{off}$. Why might A work better?</p><details><summary>Show solution</summary><p>Longer residence on the target keeps it inhibited even after blood levels fall.</p></details></div>
<div class="prob"><p>Why is docking good at predicting poses but poor at ranking affinities?</p><details><summary>Show solution</summary><p>Its fast scoring functions crudely treat entropy, solvation and protein flexibility, large terms that nearly cancel in real binding.</p></details></div>
<div class="prob"><p>Compute the binding free energy at 25 °C for $K_d=1$ µM.</p><details><summary>Show solution</summary><p>$0.593\times\ln(10^{-6})\approx-8.2$ kcal/mol.</p></details></div>
<div class="prob"><p>$k_{on}=2\times10^5$ M⁻¹s⁻¹ and $k_{off}=0.02$ s⁻¹. Compute $K_d$ and the complex half-life.</p><details><summary>Show solution</summary><p>$K_d=0.02/(2\times10^5)=10^{-7}$ M (100 nM). Half-life $\ln2/0.02\approx35$ s.</p></details></div>
<div class="prob"><p>What fraction of a receptor is occupied at a ligand concentration of $3K_d$?</p><details><summary>Show solution</summary><p>$3/(3+1)=75\%$.</p></details></div>
<div class="prob"><p>How many 2-fs time steps are needed to simulate 10 microseconds?</p><details><summary>Show solution</summary><p>$10^{-5}/(2\times10^{-15})=5\times10^9$ steps.</p></details></div>
<div class="prob"><p>A free energy method has typical errors of 1 kcal/mol. By what factor might predicted $K_d$ values be off?</p><details><summary>Show solution</summary><p>$e^{1/0.593}\approx5.4$: roughly fivefold either way, adequate for ranking close analogues, not for exact values.</p></details></div>
</div>
''', ['d8-17', 'd4-37'])
