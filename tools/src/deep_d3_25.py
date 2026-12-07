L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-25', 'Advanced', r'''
<p>Here is a paradox. A modern computer can simulate a million-atom patch of cell membrane, jiggling in water, for a microsecond. Yet the same computer struggles to calculate, to chemical accuracy, the energy of one benzene molecule with twelve atoms. Both are "simulating molecules", so why do they differ by a factor of a hundred thousand in size? Because they answer different questions at different levels of physics. The membrane simulation treats atoms as balls on springs, using rules fitted in advance; the benzene calculation solves quantum mechanics for every electron. <b>Computational chemistry</b> is the art of choosing the cheapest level of theory that still answers your question. It is now routine in drug design, catalysis and materials discovery, and increasingly powered by machine learning. This lesson builds the core ideas from the energy landscape up, with numbers you can check.</p>

<h2>Core ideas</h2>

<h3>1. Everything is a landscape</h3>
<p>Because nuclei are thousands of times heavier than electrons, we can treat the electrons as instantly adjusting to wherever the nuclei are (the Born–Oppenheimer approximation). The result is a single function: the energy $E$ for every arrangement of the nuclei, called the <b>potential energy surface</b>. For two hydrogen atoms it is a curve with a well at 0.74 Å; for a protein it is a landscape in thousands of dimensions. Almost every question becomes a question about this landscape.</p>
<p>Its main features each have a chemical meaning:</p>
<ul><li><b>Structures</b> are minima (valleys).</li>
<li><b>Transition states</b> are saddle points: a maximum along the reaction path and a minimum in every other direction, like a mountain pass. The energy difference from reactant valley to pass is the barrier.</li>
<li><b>Forces</b> on atoms are the downhill slope, $\mathbf F=-\nabla E$; they drive molecular dynamics.</li>
<li><b>Vibrational frequencies</b> come from the curvature at a minimum (the second-derivative matrix, or Hessian). At a true minimum every curvature is positive; at a transition state exactly one is negative, which is how programs confirm they found a pass and not a valley.</li></ul>
<p>Computational methods differ only in how they compute $E$ for a given geometry, and the trade-off between accuracy and cost is steep.</p>

<h3>2. Force fields: chemistry as balls and springs</h3>
<p>The cheapest approach skips electrons entirely and writes the energy as a sum of simple terms fitted to experiments and quantum calculations (force fields such as AMBER, CHARMM, OPLS and GAFF):</p>
$$E=\sum_{\text{bonds}}k_b(r-r_0)^2+\sum_{\text{angles}}k_\theta(\theta-\theta_0)^2+\sum_{\text{torsions}}V_n[1+\cos(n\phi-\gamma)]+\sum_{\text{pairs}}\left[4\varepsilon\left(\frac{\sigma^{12}}{r^{12}}-\frac{\sigma^6}{r^6}\right)+\frac{q_iq_j}{4\pi\varepsilon_0r}\right].$$
<p>Each term is ordinary physics with fitted numbers. A C–C bond with $k_b=310$ kcal/mol/Å² stretched by 0.1 Å costs $310\times0.01=3.1$ kcal/mol: stiff, as bonds should be. Torsion terms set the preference for staggered over eclipsed conformations. The <b>Lennard-Jones</b> term models atoms that attract weakly at a distance (dispersion, the $r^{-6}$ part) and repel strongly when their electron clouds overlap (the $r^{-12}$ part). Its minimum sits at $2^{1/6}\sigma$ with depth $\varepsilon$: for argon, $\sigma=3.4$ Å gives a preferred spacing of 3.8 Å and $\varepsilon=0.24$ kcal/mol, about $k_BT$ at 120 K, which is roughly why argon is a liquid only near 85 K. The <b>Coulomb</b> term uses partial charges on each atom: two charges of $\pm0.4e$ at 3 Å attract by $332\times\frac{-0.16}{3}=-17.7$ kcal/mol in vacuum, but water's dielectric constant of about 80 screens this to only $-0.2$ kcal/mol, which is why solvent must be included.</p>
<p>Force fields are fast because each term is a simple formula. Their limit is built in: bonds are springs with fixed partners, so they cannot describe bonds breaking or forming, and they have no electrons, so no electronic spectra or charge transfer.</p>

<h3>3. Cost: why classical simulations can be enormous</h3>
<p>Bonded terms are cheap: their number grows only in proportion to the number of atoms $N$. The expensive part is the non-bonded pairs: $\frac{N^2}{2}$ of them, $5\times10^9$ for $10^5$ atoms. Simulations make this tractable by using a <b>cutoff</b> for Lennard-Jones forces (they are negligible beyond about 10 Å, so each atom has only a few hundred neighbours) and by computing the long-range electrostatics with a Fourier-transform trick (particle-mesh Ewald) that costs about $N\log N$. Then each step costs roughly $N\times300$ pair evaluations, $3\times10^7$ for $10^5$ atoms, which a GPU handles thousands of times per second. With 2 fs steps (set by the fastest bond vibrations), that is how microseconds of a membrane or protein become reachable.</p>

<h3>4. Quantum methods: climbing the accuracy ladder</h3>
<p>To describe electrons, you must solve the Schrödinger equation approximately (the subject of the quantum chemistry lesson). The methods form a ladder of accuracy and cost, where cost grows as a power of system size $N$:</p>
<table><tr><th>Level</th><th>Method</th><th>Typical scaling</th><th>System size</th><th>Use</th></tr>
<tr><td>Quantum, wavefunction</td><td>Hartree–Fock, MP2, coupled cluster</td><td>$N^4$ to $N^7$</td><td>~10–100 atoms</td><td>accurate energies, benchmarks</td></tr>
<tr><td>Quantum, density</td><td>density functional theory (DFT)</td><td>$N^3$ to $N^4$</td><td>~100–1000 atoms</td><td>mechanisms, materials, spectra</td></tr>
<tr><td>Semi-empirical</td><td>xTB, PM7</td><td>$N^2$ to $N^3$</td><td>thousands</td><td>fast screening</td></tr>
<tr><td>Classical</td><td>force fields</td><td>~$N\log N$</td><td>millions</td><td>proteins, membranes, materials</td></tr>
<tr><td>Coarse-grained</td><td>beads for groups of atoms</td><td>~$N$</td><td>huge</td><td>assemblies, long times</td></tr>
<tr><td>ML potentials</td><td>neural networks trained on quantum data</td><td>~$N$</td><td>large</td><td>near-quantum accuracy at speed</td></tr></table>
<p>The scaling explains the opening paradox. A method scaling as $N^7$ (the "gold standard" CCSD(T)) costs $2^7=128$ times more for a molecule twice as big; doubling ten times would cost $10^{21}$ times more. A force field scales almost linearly. <b>QM/MM</b> combines the two: treat the few dozen atoms where bonds actually change (an enzyme's active site) with quantum mechanics, and the surrounding protein and water with a force field.</p>

<h3>5. Free energies: what experiments actually measure</h3>
<p>A single minimum-energy structure is not what an experiment sees. Molecules at room temperature fluctuate, and what decides binding constants, conformations and solubilities is <b>free energy</b>, which includes entropy. The free energy difference between two states A and B is $\Delta G=-k_BT\ln\frac{P_B}{P_A}$, where $P$ is the probability of being in each state. So computing free energies means <b>sampling</b>: running molecular dynamics or Monte Carlo long enough to visit states in proportion to their Boltzmann weights.</p>
<p>Direct sampling of binding and unbinding is usually far too slow. <b>Alchemical free-energy perturbation</b> (FEP) avoids it with a thermodynamic cycle. Instead of pulling drug A out of the protein and putting drug B in, you gradually "mutate" A into B, both in the protein and in water. Free energy is a state function, so the difference between those two mutation costs equals the difference in binding free energies. Each small step uses Zwanzig's formula, $\Delta G=-k_BT\ln\left\langle e^{-\Delta U/k_BT}\right\rangle_A$, an average over configurations sampled in state A. Well-run FEP predicts relative binding affinities of close analogues to about 1 kcal/mol.</p>
<p>Why does 1 kcal/mol matter? At 298 K, $RT=0.593$ kcal/mol, so 1 kcal/mol changes a binding constant by $e^{1/0.593}=5.4$, and 1.36 kcal/mol is a factor of 10. A nanomolar drug binds about 4.1 kcal/mol more strongly than a micromolar one. Chemical accuracy is not a vanity target: it is the resolution needed to rank drug candidates.</p>

<h3>6. Docking and screening</h3>
<p><b>Docking</b> places a candidate molecule into a protein's binding pocket, trying many positions and conformations, and scores each pose with a fast approximate function. It is good at finding plausible binding modes and at enriching hits when screening millions of compounds, but poor at exact affinities, because its scores neglect most of the entropy and solvent effects that FEP captures. A typical pipeline narrows down: dock billions of virtual compounds, re-score the best thousand more carefully, run FEP on a few dozen, synthesise a handful.</p>

<h3>7. Molecules as data: cheminformatics</h3>
<p>Molecules can also be handled as data without any physics. A <b>SMILES</b> string writes a structure as text (ethanol is <code>CCO</code>, benzene <code>c1ccccc1</code>). A <b>fingerprint</b> is a long bit vector, each bit recording whether a particular substructure is present. The <b>Tanimoto similarity</b> of two fingerprints is (bits in common)/(bits in either): $T=\frac{c}{a+b-c}$, where $a$ and $b$ are the bits set in each and $c$ those set in both. Values above about 0.7 usually mean close analogues. Fingerprints and descriptors feed <b>QSAR</b> models that predict activity or solubility from structure, and allow searching libraries of billions of molecules in seconds. RDKit is the standard open-source Python toolkit.</p>

<h3>8. Machine learning in the loop</h3>
<p>Machine learning is changing every rung of the ladder. <b>ML interatomic potentials</b> (such as MACE and NequIP) are neural networks trained on thousands of DFT calculations; they predict energies and forces with near-DFT accuracy at nearly force-field speed, and unlike force fields they can describe bond breaking within their training domain. Graph neural networks predict properties directly from molecular graphs; generative models propose new molecules; protein-structure models such as AlphaFold, and newer co-folding models, predict how proteins and ligands fit together. The caution is the same as for any model: predictions are reliable only near the training data, so they must be validated against experiment or higher-level theory.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: choosing a method</b><p>For each task, pick a level of theory. (a) Barrier for a proton transfer in an enzyme's active site. (b) Which of 20 close analogues binds a kinase most strongly. (c) Screening 10 million compounds for possible binders. (d) The exact atomisation energy of a 6-atom molecule.</p>
<p>(a) QM/MM: bonds break, so the active site needs quantum mechanics, while the protein environment can be classical. (b) Relative FEP with molecular dynamics and a good force field. (c) Docking, perhaps with ML re-scoring. (d) CCSD(T) with a large basis set: the system is small enough to afford the $N^7$ cost.</p></div>

<div class="ex"><b>Example 2: affinity from free energy</b><p>FEP predicts analogue B binds 2.0 kcal/mol more strongly than A, whose $K_d$ is 500 nM. What $K_d$ is predicted for B?</p>
<p>The ratio of dissociation constants is $e^{2.0/0.593}=e^{3.37}=29$. So $K_d(B)\approx\frac{500}{29}=17$ nM. With a typical error of ±1 kcal/mol, the true value could lie between about 3 and 90 nM, still a confident improvement.</p></div>

<div class="ex"><b>Example 3: fingerprint similarity</b><p>Two molecules' fingerprints have 60 and 50 bits set, with 40 in common. Compute the Tanimoto similarity.</p>
<p>$T=\frac{40}{60+50-40}=\frac{40}{70}=0.57$: related, but not close analogues.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Using a force field for chemistry that breaks bonds.</b> Classical force fields have fixed connectivity; use QM, QM/MM or reactive/ML potentials.</p>
<p><b>Confusing energy with free energy.</b> A single optimised structure ignores entropy and solvent fluctuations; binding and conformational preferences need sampling.</p>
<p><b>Trusting docking scores as affinities.</b> They rank poses and enrich hits; they rarely predict $K_d$ accurately.</p>
<p><b>Ignoring convergence.</b> Free-energy estimates from too-short simulations can be confidently wrong; check that results stop changing with more sampling.</p>
<p><b>Extrapolating ML models far from their training data.</b> They can fail silently on new chemistry.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>How do minima, saddle points and gradients of the potential energy surface relate to structures, transition states and forces?</li>
<li>Why can force fields not describe bond breaking?</li>
<li>Why does a method scaling as $N^7$ become impractical so quickly?</li>
<li>How does a thermodynamic cycle let FEP compute relative binding free energies without simulating binding?</li>
<li>Why is 1 kcal/mol accuracy needed for ranking drug candidates?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>You need binding-energy differences between 20 close analogues of a drug in a protein. Which method?</p><details><summary>Show solution</summary><p>Relative free-energy perturbation (FEP) with molecular dynamics and a good force field.</p></details></div>
<div class="prob"><p>Why can't classical force fields model bond breaking?</p><details><summary>Show solution</summary><p>Bonds are harmonic springs with fixed connectivity; there is no electronic structure to describe bonds forming or breaking. Use QM, QM/MM or reactive/ML potentials.</p></details></div>
<div class="prob"><p>Two molecules' fingerprints share 40 bits; one has 60 bits set, the other 50. What is the Tanimoto similarity?</p><details><summary>Show solution</summary><p>$40/(60+50-40)=0.57$.</p></details></div>
<div class="prob"><p>A DFT calculation scaling as $N^3$ takes 1 hour for 50 atoms. Roughly how long for 200 atoms?</p><details><summary>Show solution</summary><p>$4^3=64$ hours, nearly 3 days.</p></details></div>
<div class="prob"><p>Find the Lennard-Jones minimum distance and depth for $\sigma=3.0$ Å, $\varepsilon=0.15$ kcal/mol.</p><details><summary>Show solution</summary><p>$r_{\min}=2^{1/6}\times3.0=3.37$ Å; depth $-0.15$ kcal/mol (at $r=\sigma$ the energy is zero).</p></details></div>
<div class="prob"><p>A frequency calculation on an optimised structure gives one imaginary frequency. What have you found?</p><details><summary>Show solution</summary><p>A first-order saddle point, a transition-state candidate: one negative curvature direction (the reaction coordinate). A true minimum has none.</p></details></div>
<div class="prob"><p>By what factor does a 3 kcal/mol stronger binding change $K_d$ at 298 K?</p><details><summary>Show solution</summary><p>$e^{3/0.593}=e^{5.06}\approx160$ times smaller $K_d$.</p></details></div>
<div class="prob"><p>A simulation has $2\times10^5$ atoms. How many pair interactions per step without a cutoff, and roughly how many with a 10 Å cutoff (about 400 neighbours per atom)?</p><details><summary>Show solution</summary><p>Without: $\frac{N^2}{2}=2\times10^{10}$. With: $\frac{2\times10^5\times400}{2}=4\times10^7$, 500 times fewer. Long-range electrostatics are then added with particle-mesh Ewald.</p></details></div>
</div>
''', ['d3-20', 'd2-28'])
