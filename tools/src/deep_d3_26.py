L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-26', 'Advanced', r'''
<p>Benzene has 42 electrons. Its exact quantum state is a wavefunction that depends on the positions of all of them at once: 3 coordinates each, so a function of 126 variables. Suppose you tried to store it on a modest grid of just 10 points per coordinate. You would need $10^{126}$ numbers. There are only about $10^{80}$ atoms in the observable universe. And yet a laptop can compute benzene's structure, vibrations and colour in minutes, accurate enough to guide real chemistry. How? By finding clever approximations that capture the physics that matters while discarding the impossible bookkeeping. <b>Quantum chemistry</b> solves the Schrödinger equation for molecules to predict bonding, structure, energies, spectra and reactivity from first principles. It is the engine inside computational chemistry, and its hardest problems are a leading target for quantum computers. This lesson builds the key ideas from the simplest molecule upward.</p>

<h2>Core ideas</h2>

<h3>1. The electronic structure problem</h3>
<p>Freeze the nuclei in place (the Born–Oppenheimer approximation: they are thousands of times heavier than electrons). The electrons then obey $\hat H_{el}\Psi=E\Psi$, where the electronic Hamiltonian has three parts: each electron's kinetic energy, each electron's attraction to each nucleus, and the repulsion between every pair of electrons. The first two would let us treat electrons one at a time. The third couples every electron to every other, so the wavefunction cannot be split into independent pieces. That is the source of the $10^{126}$ problem. Solving for $E$ at many nuclear geometries traces out the potential energy surface on which all of chemistry happens: for H₂, a curve with a well 0.74 Å from the centre and about 4.5 eV deep.</p>
<p>Energies are usually quoted in <b>hartrees</b> (1 Eh = 27.21 eV = 627.5 kcal/mol). The total electronic energy of even a small molecule is hundreds of hartrees, while chemistry depends on differences of a few kcal/mol, about one part in $10^5$. Methods must be accurate in differences, which helps: many errors cancel between similar structures.</p>

<h3>2. Orbitals: building molecules from atoms</h3>
<p>The first approximation is to give each electron its own wavefunction, an <b>orbital</b>, built as a combination of atomic orbitals (LCAO, linear combination of atomic orbitals). Take H₂⁺ (one electron, two protons). Try $\psi=c_A\phi_A+c_B\phi_B$, where $\phi_A$ and $\phi_B$ are hydrogen 1s orbitals on each nucleus. Define $\alpha=\langle\phi_A|\hat H|\phi_A\rangle$ (the energy of the electron on one atom, slightly lowered by the other nucleus) and $\beta=\langle\phi_A|\hat H|\phi_B\rangle$ (the coupling, negative). Minimising the energy turns the problem into a 2×2 matrix eigenvalue problem, with solutions</p>
$$E_\pm=\frac{\alpha\pm\beta}{1\pm S},\qquad\psi_\pm\propto\phi_A\pm\phi_B,$$
<p>where $S$ is the overlap of the two atomic orbitals. Since $\beta&lt;0$, the in-phase combination $\psi_+$ is lower: the <b>bonding</b> orbital, with electron density piled between the nuclei. $\psi_-$ is the <b>antibonding</b> orbital. Put two electrons in $\psi_+$ and you have the H₂ bond.</p>
<p>The same idea with a crude model, Hückel theory (keep only $\alpha$ on each carbon and $\beta$ between bonded neighbours, ignore overlap), already explains conjugation. Ethene's two π orbitals sit at $\alpha\pm\beta$, a gap of $2|\beta|$. For butadiene, four carbons in a chain, the 4×4 matrix gives $\alpha\pm1.618\beta$ and $\alpha\pm0.618\beta$. The highest occupied and lowest unoccupied orbitals (HOMO and LUMO) are now only $1.236|\beta|$ apart, 62% of ethene's gap, so butadiene absorbs at a longer wavelength, the trend seen in UV spectra. The total π energy, $2(\alpha+1.618\beta)+2(\alpha+0.618\beta)=4\alpha+4.47\beta$, is $0.47\beta$ lower than two separate ethenes ($4\alpha+4\beta$): delocalisation stabilises. For benzene the levels are $\alpha+2\beta$, $\alpha+\beta$ (twice), $\alpha-\beta$ (twice), $\alpha-2\beta$; six electrons give $6\alpha+8\beta$, a full $2\beta$ below three ethenes. That extra stability is aromaticity.</p>

<h3>3. The variational principle and basis sets</h3>
<p>Why does "minimise the energy" give good wavefunctions? The <b>variational principle</b>: for any trial wavefunction, the expected energy is at least the true ground-state energy, with equality only for the exact one. Expand the trial in the exact eigenstates, $\Psi=\sum c_n\Psi_n$; then $\langle E\rangle=\sum|c_n|^2E_n\ge E_0\sum|c_n|^2=E_0$. So a lower energy always means a better approximation, and you can improve a calculation by giving the trial wavefunction more freedom.</p>
<p>That freedom comes from the <b>basis set</b>: the set of functions (usually Gaussians centred on each atom) from which orbitals are built. A minimal basis (STO-3G) gives each atom just its occupied atomic orbitals. Better basis sets add more functions per orbital (6-31G, cc-pVTZ) and <b>polarisation functions</b> (d functions on carbon, p on hydrogen), which let orbitals bend and shift in a polar bond. With $K$ basis functions, the orbital problem becomes the matrix equation $FC=SC\varepsilon$, which computers solve efficiently. Larger basis sets lower the energy toward the limit set by the method itself.</p>

<h3>4. Hartree–Fock: the mean-field approximation</h3>
<p>Electrons are fermions, so the many-electron wavefunction must change sign when two electrons are swapped. Writing it as a <b>Slater determinant</b> of orbitals builds this in automatically: swapping two electrons swaps two columns, flipping the sign, and two electrons in the same spin-orbital give two identical columns, making it zero. That is Pauli exclusion. In <b>Hartree–Fock</b> (HF), each electron moves in the <em>average</em> field of all the others. But that average depends on the orbitals you are solving for, so the equations are solved <b>self-consistently</b>: guess orbitals, build the average field, solve for new orbitals, rebuild the field, and repeat until nothing changes (the SCF cycle). The cost grows roughly as $K^4$.</p>
<p>What HF misses is <b>electron correlation</b>: real electrons dodge each other instant by instant, not just on average. For the helium atom, HF gives $-2.862$ Eh against an exact $-2.904$ Eh. The missing 0.042 Eh is only 1.4% of the total, but it is 26 kcal/mol, far larger than the 1 kcal/mol needed for chemistry. Correlation is small in fraction but decisive in practice.</p>
<p>A telling failure: pull H₂ apart. In HF both electrons share one bonding orbital $\phi_A+\phi_B$. Expanding the product, half the terms put one electron on each atom (H + H) and half put both on the same atom (H⁺ + H⁻). At large distance, HF therefore predicts a 50% mixture of ions, far too high in energy. The true state is two neutral atoms. One determinant cannot describe it; you need at least two. Bond breaking, diradicals and many transition-metal compounds have this "multireference" character.</p>

<h3>5. Climbing past Hartree–Fock</h3>
<p>Correlated methods add the missing electron avoidance, at steeply rising cost:</p>
<ul><li><b>MP2</b> (Møller–Plesset perturbation theory) treats correlation as a small correction: cost $\propto N^5$; often recovers most of it for well-behaved molecules.</li>
<li><b>Configuration interaction</b> mixes in determinants where electrons are promoted into empty orbitals; complete (full) CI is exact within the basis but grows exponentially.</li>
<li><b>Coupled cluster</b>, particularly CCSD(T), includes promotions in a clever exponential form that keeps it accurate for larger molecules. It is the "gold standard", typically within about 1 kcal/mol for well-behaved molecules, but scales as $N^7$: twice the size costs 128 times more.</li>
<li><b>Multireference</b> methods (CASSCF and its corrections) start from several determinants at once, needed for bond breaking and many metal complexes.</li></ul>

<h3>6. Density functional theory: the workhorse</h3>
<p>In 1964 Hohenberg and Kohn proved something startling: the ground-state energy is completely determined by the <b>electron density</b> $\rho(\mathbf r)$, a function of just 3 variables, no matter how many electrons there are. Benzene's 126-dimensional problem becomes, in principle, a 3-dimensional one. The catch: the exact functional (the rule from density to energy) is unknown. Kohn and Sham made it practical by computing most of the energy exactly from a set of fictitious non-interacting orbitals that reproduce the true density, and packing everything else, the quantum effects of exchange and correlation, into one small term, the <b>exchange–correlation functional</b>, which must be approximated.</p>
<p>Approximations form a ladder: the local density approximation (LDA) uses the density at each point; GGAs such as PBE add its gradient; hybrids such as B3LYP and ωB97X-D mix in some exact HF exchange. DFT achieves accuracy often near MP2 at roughly HF cost, scaling as about $N^3$, and is the workhorse of chemistry and materials science (Nobel Prize 1998). Its known weaknesses: standard functionals miss dispersion (fixed by added corrections), an electron spuriously interacts with itself (self-interaction error, which underestimates barriers and over-delocalises charge), and strongly correlated systems remain hard.</p>

<h3>7. What you can compute, and what is next</h3>
<p>From one well-chosen calculation you get: equilibrium geometries (bond lengths typically within 0.01–0.02 Å); reaction energies and barriers; vibrational frequencies from the curvature of the energy (harmonic values are usually scaled by about 0.96 to match IR spectra); NMR chemical shifts; electronic excitation energies with time-dependent DFT (TD-DFT) for UV-Vis spectra; dipole moments and atomic charges; and orbital pictures, where a small HOMO–LUMO gap signals reactivity and long-wavelength absorption.</p>
<p>Some molecules defeat every classical method: strongly correlated systems such as the iron–molybdenum cofactor (FeMoco) of nitrogenase, the enzyme that fixes nitrogen, where many electrons in many near-degenerate orbitals must be treated together, and the cost of exact methods grows exponentially. A quantum computer represents such wavefunctions naturally, since $n$ qubits span a space of $2^n$ states. Algorithms such as quantum phase estimation could compute their energies; estimates suggest this needs fault-tolerant machines with many logical qubits, not today's noisy devices.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: scaling budgets</b><p>A CCSD(T) calculation on a 10-atom molecule takes 2 hours. Estimate the time for 20 and 40 atoms, and for DFT ($N^3$) taking 1 minute at 10 atoms.</p>
<p>CCSD(T): $2^7=128$, so 256 hours (11 days) at 20 atoms and $4^7=16{,}384$, so about 3.7 years, at 40. DFT: $2^3=8$ minutes and $4^3=64$ minutes. That is why DFT dominates for anything larger than a few dozen atoms.</p></div>

<div class="ex"><b>Example 2: Hückel for the allyl system</b><p>Three carbons in a chain (allyl) have π levels $\alpha+\sqrt2\beta$, $\alpha$, $\alpha-\sqrt2\beta$. Find the π energy of the allyl cation (2 π electrons) and compare with ethene plus an empty p orbital.</p>
<p>Cation: $2(\alpha+1.414\beta)=2\alpha+2.83\beta$. An isolated ethene plus an empty p orbital: $2(\alpha+\beta)=2\alpha+2\beta$. Delocalisation stabilises the cation by $0.83\beta$ (remember $\beta&lt;0$), which is why allyl cations form more easily than ordinary primary carbocations.</p></div>

<div class="ex"><b>Example 3: is the correlation energy worth computing?</b><p>Two conformers of a molecule differ by 0.5 kcal/mol at the HF level. The correlation energy of each is about −0.8 Eh. Can you trust the HF ordering?</p>
<p>−0.8 Eh is about −500 kcal/mol. Even if correlation differs by just 0.2% between the conformers, that is 1 kcal/mol, double the HF gap. So no: the ordering needs a correlated method (or a good DFT functional with dispersion), because small relative changes in a huge correlation energy can reverse it.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking orbitals are physical objects.</b> Individual orbitals depend on the method; the density and the energy are the observables.</p>
<p><b>Assuming more expensive is always better.</b> A single-reference method like CCSD(T) can be badly wrong for bond breaking; the right method depends on the electronic structure.</p>
<p><b>Using a minimal basis for production results.</b> Without polarisation functions, orbitals cannot change shape in polar bonds.</p>
<p><b>Treating DFT as exact.</b> All practical functionals are approximate; check dispersion corrections and benchmark against higher-level results.</p>
<p><b>Comparing total energies from different basis sets.</b> Only energy differences computed with the same method and basis are meaningful.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does the electron–electron repulsion make the many-electron problem so hard?</li>
<li>Derive the bonding and antibonding energies of H₂⁺ from a 2×2 eigenvalue problem.</li>
<li>Prove the variational principle by expanding a trial wavefunction in exact eigenstates.</li>
<li>Why does restricted Hartree–Fock fail when H₂ is pulled apart?</li>
<li>What did Hohenberg and Kohn prove, and what remains to be approximated in practical DFT?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>If a method scales as $N^7$, how much longer does a molecule twice as big take?</p><details><summary>Show solution</summary><p>$2^7=128$ times.</p></details></div>
<div class="prob"><p>Why does a minimal basis set give poor results for polarised bonds?</p><details><summary>Show solution</summary><p>Too few functions to let orbitals change shape; polarisation functions (d on carbon, p on hydrogen) are needed.</p></details></div>
<div class="prob"><p>What does a large HOMO–LUMO gap suggest about a molecule?</p><details><summary>Show solution</summary><p>Kinetic stability and low reactivity; absorption at shorter wavelengths.</p></details></div>
<div class="prob"><p>Show that swapping two rows of a 2×2 Slater determinant changes its sign, and that two electrons in the same spin-orbital give zero.</p><details><summary>Show solution</summary><p>$\Psi=\phi_a(1)\phi_b(2)-\phi_b(1)\phi_a(2)$. Swapping electrons 1 and 2 gives $\phi_a(2)\phi_b(1)-\phi_b(2)\phi_a(1)=-\Psi$. If $\phi_a=\phi_b$, the two terms are equal and cancel.</p></details></div>
<div class="prob"><p>Using Hückel levels, what is the HOMO–LUMO gap of ethene and of butadiene in units of $|\beta|$? Which absorbs at longer wavelength?</p><details><summary>Show solution</summary><p>Ethene: HOMO $\alpha+\beta$, LUMO $\alpha-\beta$, gap $2|\beta|$. Butadiene: HOMO $\alpha+0.618\beta$, LUMO $\alpha-0.618\beta$, gap $1.236|\beta|$. Butadiene absorbs at longer wavelength.</p></details></div>
<div class="prob"><p>The helium atom's correlation energy is 0.042 Eh. Express it in eV and kcal/mol.</p><details><summary>Show solution</summary><p>$0.042\times27.21=1.14$ eV; $0.042\times627.5=26$ kcal/mol.</p></details></div>
<div class="prob"><p>A trial wavefunction gives energy −1.10 Eh for a system whose exact ground state is −1.17 Eh. Could another trial give −1.20 Eh?</p><details><summary>Show solution</summary><p>No. By the variational principle no trial wavefunction can give an energy below the exact ground state (unless the calculation has an error, such as basis-set superposition or a non-variational method).</p></details></div>
<div class="prob"><p>Why does density functional theory scale much better than wavefunction methods in principle?</p><details><summary>Show solution</summary><p>The density depends on 3 variables regardless of electron number, while the wavefunction depends on $3N$. Kohn–Sham DFT solves for $N$ one-electron orbitals with cost about $N^3$, with all many-body effects in an approximate functional.</p></details></div>
</div>
''', ['d2-21', 'd3-25', 'd2-22'])
