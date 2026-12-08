L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d10-7', 'Advanced', r'''
<p>Myoglobin, the protein that stores oxygen in muscle, was the first protein whose 3D structure was solved, in the late 1950s. It held a puzzle: the oxygen-binding iron sits buried inside the protein, and the crystal structure shows no open channel through which an oxygen molecule could get in or out. Yet myoglobin loads and unloads oxygen in microseconds. The answer is that a structure is a photograph of a molecule that never stands still. Side chains swing, loops breathe, and transient gaps open and close billions of times a second. <b>Molecular dynamics</b> (MD) turns the photograph into a film: it computes the forces on every atom and moves them according to Newton's laws, one femtosecond at a time. This lesson builds up how that works, what it costs, and why the hardest part is not the physics but waiting long enough.</p>

<h2>Core ideas</h2>
<p>An MD simulation has three ingredients: a recipe for the energy of any arrangement of atoms, a way to step Newton's equations forward in time, and statistical mechanics to turn a trajectory into measurable quantities. We take them in turn and then face the sampling problem.</p>

<h3>1. Atoms as classical balls</h3>
<p>Atoms really obey quantum mechanics, but nuclei are thousands of times heavier than electrons, so for most purposes they move like classical particles on an energy surface created by the electrons. MD therefore treats each atom as a point mass with a partial charge, and moves it with Newton's second law:</p>
$$m_i\frac{d^2\mathbf r_i}{dt^2}=\mathbf F_i=-\frac{\partial U}{\partial\mathbf r_i}.$$
<p>The force is the downhill slope of a potential energy $U$ that depends on all atom positions. Everything rests on how good $U$ is. A consequence worth remembering: an ordinary force field has fixed bonds, so it cannot break or form covalent bonds. Chemical reactions need quantum methods (often a QM/MM hybrid where only the reacting region is treated quantum mechanically).</p>

<h3>2. The force field: energy as a sum of simple terms</h3>
<p>A biomolecular <b>force field</b> (AMBER, CHARMM, OPLS) writes $U$ as a sum of terms each with a clear physical meaning:</p>
$$U=\sum_{\text{bonds}}k_b(r-r_0)^2+\sum_{\text{angles}}k_\theta(\theta-\theta_0)^2+\sum_{\text{torsions}}\tfrac{V_n}2[1+\cos(n\phi-\delta)]+\sum_{i&lt;j}\Big(4\varepsilon_{ij}\Big[\big(\tfrac{\sigma_{ij}}{r_{ij}}\big)^{12}-\big(\tfrac{\sigma_{ij}}{r_{ij}}\big)^6\Big]+\frac{q_iq_j}{4\pi\varepsilon_0r_{ij}}\Big).$$
<ul>
<li><b>Bonds and angles</b> are stiff springs that keep geometry near ideal values.</li>
<li><b>Torsions</b> describe rotation about bonds; their periodic form produces the preferred staggered conformations and controls backbone flexibility.</li>
<li>The <b>Lennard-Jones</b> term acts between all non-bonded pairs. The $r^{-12}$ part is a steep wall (atoms cannot overlap); the $r^{-6}$ part is weak attraction from fluctuating dipoles. Its minimum, depth $\varepsilon$, lies at $r=2^{1/6}\sigma\approx1.12\sigma$.</li>
<li><b>Coulomb</b> interactions between partial charges give hydrogen bonds and salt bridges.</li>
</ul>
<p>The parameters are fitted to quantum calculations and experiments on small molecules. Solvent matters enormously. Two opposite unit charges 3 Å apart in vacuum attract with about $332/3\approx110$ kcal/mol, far more than any hydrogen bond; in water, whose dielectric constant is about 80, the effective attraction drops to roughly 1.4 kcal/mol. That is why MD usually surrounds the protein with thousands of explicit water molecules and ions.</p>

<h3>3. Stepping through time, and why 2 femtoseconds</h3>
<p>Newton's equations for thousands of coupled atoms cannot be solved exactly, so we take small time steps $\Delta t$. The standard <b>velocity Verlet</b> scheme is</p>
$$\mathbf r(t+\Delta t)=\mathbf r(t)+\mathbf v(t)\Delta t+\frac{\mathbf F(t)}{2m}\Delta t^2,\qquad \mathbf v(t+\Delta t)=\mathbf v(t)+\frac{\mathbf F(t)+\mathbf F(t+\Delta t)}{2m}\Delta t.$$
<p>It looks like a Taylor series, but its real virtue is that it is time-reversible and preserves phase-space volume (it is <b>symplectic</b>), so the total energy wobbles slightly but does not drift over millions of steps, unlike a naive Euler method that steadily pumps energy in.</p>
<p>How big can $\Delta t$ be? It must resolve the fastest motion. A C–H bond stretch vibrates at about 3000 cm⁻¹, i.e. a frequency of $3\times10^{10}\,\text{cm/s}\times3000\,\text{cm}^{-1}=9\times10^{13}$ Hz, a period of about 11 fs. Integration needs roughly ten steps per period, so about 1 fs. Since those bond vibrations hardly matter for biology, simulations usually freeze bonds to hydrogen with constraint algorithms and use 2 fs. Then one microsecond takes $10^{-6}/(2\times10^{-15})=5\times10^8$ steps, each requiring the forces on every atom.</p>

<h3>4. Making it affordable: boxes, cutoffs and Ewald sums</h3>
<p>A small protein in water is about 50 000 to 100 000 atoms. Computing every pair interaction would cost $N^2/2\approx5\times10^9$ evaluations per step. Two tricks fix this. First, Lennard-Jones forces fade fast, so they are cut off beyond about 10 Å, and each atom only checks a neighbour list. Second, Coulomb forces fade only as $1/r^2$ and cannot be simply cut; <b>particle-mesh Ewald</b> splits them into a short-range part computed directly and a smooth long-range part computed on a grid with fast Fourier transforms, giving cost proportional to about $N\log N$. To avoid a water droplet with an artificial surface, the box is surrounded by copies of itself: <b>periodic boundary conditions</b>, so an atom leaving one face re-enters the opposite one. On a modern GPU this gives on the order of hundreds of nanoseconds to a microsecond per day for such systems; special-purpose machines reach milliseconds.</p>

<h3>5. From trajectories to thermodynamics</h3>
<p>Temperature in MD is kinetic energy: each atom averages $\frac32k_BT$, and a <b>thermostat</b> nudges velocities to hold the target $T$ (a barostat does the same for pressure). Over a long enough run, the fraction of time spent in each conformation follows the <b>Boltzmann distribution</b>, $p\propto e^{-G/k_BT}$. That links populations to free energy:</p>
$$\Delta G_{A\to B}=-k_BT\ln\frac{p_B}{p_A}.$$
<p>At 300 K, $k_BT=0.596$ kcal/mol. If a loop spends 90% of the time closed and 10% open, the open state is $0.596\ln9\approx1.3$ kcal/mol higher. A factor of 10 in population corresponds to only 1.4 kcal/mol, which shows how sensitive populations are to small energy errors, and how accurate a force field must be.</p>
<p>Common analyses: <b>RMSD</b> (how far the structure has moved from a reference), <b>RMSF</b> (how much each residue fluctuates, a map of flexibility), contacts and hydrogen bonds, principal component analysis of collective motions, and <b>Markov state models</b>, which cut the conformations into states and estimate transition rates between them from many short simulations.</p>

<h3>6. The sampling problem</h3>
<p>Here is the catch. Transitions between states require crossing free-energy barriers, and the rate falls exponentially with barrier height. Transition-state theory gives roughly</p>
$$k\approx\frac{k_BT}{h}e^{-\Delta G^\ddagger/k_BT},$$
<p>with prefactor $k_BT/h\approx6\times10^{12}$ s⁻¹ at 300 K. A 10 kcal/mol barrier gives $k\approx3\times10^5$ s⁻¹: an event every 3 µs, which is reachable. A 15 kcal/mol barrier gives about 70 s⁻¹: one event per 14 ms, far beyond routine MD. Every extra 1.4 kcal/mol multiplies the waiting time by 10. Many biologically important events (domain motions, folding of larger proteins, drug unbinding) sit in this range. And seeing one event is not enough: a free-energy estimate needs many crossings.</p>
<p><b>Enhanced sampling</b> attacks this. <b>Replica exchange</b> runs copies at higher temperatures, where barriers are crossed more easily, and swaps configurations between them with a rule that preserves the correct distribution at each temperature. <b>Umbrella sampling</b> and <b>metadynamics</b> add a bias along a chosen <b>collective variable</b> (a distance, an angle) to flatten the barrier, then remove the bias mathematically. <b>Alchemical free-energy</b> methods compute binding differences without simulating binding at all: they gradually mutate ligand A into ligand B, once in the protein and once in water, and use a thermodynamic cycle, since free energy is a state function. These are now used routinely to rank drug candidates, typically to within about 1 kcal/mol. <b>Coarse-grained</b> models (Martini merges about four heavy atoms into one bead) trade detail for longer times and bigger systems such as membranes.</p>

<h3>7. Accuracy and validation</h3>
<p>Results depend on the force field, the water model, protonation states and the starting structure. Simulations should be checked against experiment: NMR order parameters and couplings, hydrogen–deuterium exchange, small-angle X-ray scattering, measured binding free energies. Machine-learned potentials trained on quantum calculations are improving accuracy for small molecules and materials, at higher cost than classical force fields.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: how many steps?</b>
<p>You plan 500 ns of simulation with a 2 fs step on a GPU that does 400 million steps per day. How long will it take?</p>
<p>Steps $=500\times10^{-9}/(2\times10^{-15})=2.5\times10^8$. Time $=2.5\times10^8/4\times10^8\approx0.6$ days. With 4 fs steps (possible with hydrogen mass repartitioning, which slows the fastest vibrations) it halves.</p></div>
<div class="ex"><b>Example 2: is the event reachable?</b>
<p>A conformational change has a 12 kcal/mol barrier. Estimate its mean waiting time at 300 K.</p>
<p>$k\approx6.25\times10^{12}e^{-12/0.596}=6.25\times10^{12}e^{-20.1}\approx1.1\times10^4$ s⁻¹, so about 90 µs per event. Seeing it a few dozen times needs milliseconds of sampling: use enhanced sampling or many parallel runs with a Markov state model.</p></div>
<div class="ex"><b>Example 3: free energy from populations</b>
<p>Over a long, converged simulation a side chain spends 75% of its time in rotamer A and 25% in B. What is $\Delta G_{A\to B}$?</p>
<p>$\Delta G=-0.596\ln(0.25/0.75)=0.596\times1.10\approx0.65$ kcal/mol. B is slightly less favourable. A force-field error of 0.65 kcal/mol could reverse the preference, a sense of the accuracy required.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Treating "it didn't happen in my simulation" as "it doesn't happen".</b> Absence of an event in 100 ns says little about millisecond processes.</li>
<li><b>Trusting a single trajectory.</b> Run independent replicas from different starting velocities and check that averages agree.</li>
<li><b>Analysing before equilibration.</b> Discard the initial relaxation; watch RMSD, energy and density plateau first.</li>
<li><b>Forgetting protonation states and missing residues,</b> which change charges and hence the whole electrostatic picture.</li>
<li><b>Expecting bond breaking</b> from a classical force field.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why can nuclei be treated as classical particles, and what does a force field leave out?</li>
<li>What does each term of a force field represent physically?</li>
<li>Why is the time step about 1 to 2 fs, and what sets it?</li>
<li>Why is velocity Verlet preferred over a simple Euler step?</li>
<li>How do populations in a simulation give free energies?</li>
<li>Why does a few kcal/mol of extra barrier make an event impossible to see directly?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How many 2 fs steps make one microsecond?</p><details><summary>Show solution</summary><p>$10^{-6}/(2\times10^{-15})=5\times10^8$.</p></details></div>
<div class="prob"><p>An O–H stretch vibrates at about 3600 cm⁻¹. What is its period, and what time step would resolve it?</p><details><summary>Show solution</summary><p>Frequency $=3\times10^{10}\times3600\approx1.1\times10^{14}$ Hz, period about 9 fs. About ten steps per period, so roughly 1 fs; or constrain the bond and use 2 fs.</p></details></div>
<div class="prob"><p>For a Lennard-Jones pair with $\sigma=3.4$ Å, where is the energy minimum?</p><details><summary>Show solution</summary><p>$2^{1/6}\times3.4\approx3.8$ Å.</p></details></div>
<div class="prob"><p>A 100 ns simulation shows a ligand never leaves its pocket. Can you conclude it binds tightly?</p><details><summary>Show solution</summary><p>No. Real unbinding often takes milliseconds to hours; staying for 100 ns is consistent with both weak and strong binders. Use alchemical free-energy or enhanced-sampling methods.</p></details></div>
<div class="prob"><p>Two states have a free-energy difference of 2.8 kcal/mol at 300 K. What is the population ratio?</p><details><summary>Show solution</summary><p>$e^{2.8/0.596}=e^{4.7}\approx110$: about 99% in the lower state.</p></details></div>
<div class="prob"><p>By what factor does the transition rate change if a mutation lowers the barrier by 2 kcal/mol at 300 K?</p><details><summary>Show solution</summary><p>$e^{2/0.596}=e^{3.36}\approx29$ times faster.</p></details></div>
<div class="prob"><p>What does high RMSF in a loop indicate, and why might you care when designing a drug?</p><details><summary>Show solution</summary><p>The loop is flexible, fluctuating far from its average position. A flexible loop near a pocket can open or close it, so a single static structure may misrepresent the pocket's shape.</p></details></div>
<div class="prob"><p>Why are periodic boundary conditions used, and what artefact must you avoid when using them?</p><details><summary>Show solution</summary><p>They remove the artificial water–vacuum surface by surrounding the box with copies of itself. The box must be large enough that the protein does not interact with its own periodic image (typically at least about 10 Å of water on every side).</p></details></div>
</div>
''', ['d4-37', 'd2-28', 'd8-18'])
