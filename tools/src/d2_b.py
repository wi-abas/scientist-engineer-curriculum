L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d2-12', 'Advanced', r'''
<p>Statistical mechanics explains thermodynamics from the motion of countless atoms. It derives temperature, pressure and entropy from probability, and its tools now run through chemistry, biophysics, materials science and machine learning (energy-based models, Boltzmann machines, diffusion models).</p>
<h2>Core ideas</h2>
<h3>Microstates and macrostates</h3>
<p>A macrostate (temperature, pressure, volume) corresponds to an astronomical number $\Omega$ of microstates (exact positions and velocities of every particle). Boltzmann: $S=k_B\ln\Omega$. Toss 100 coins: "50 heads" has $\binom{100}{50}\approx10^{29}$ arrangements, "100 heads" has 1. With $10^{23}$ particles, the most likely macrostate is so dominant that fluctuations away from it are never seen. That's equilibrium.</p>
<h3>The Boltzmann distribution</h3>
<p>For a system in contact with a heat bath at temperature $T$, the probability of a microstate with energy $E_i$ is</p>
$$p_i=\frac{e^{-E_i/k_BT}}{Z},\qquad Z=\sum_ie^{-E_i/k_BT}.$$
<p>Low energies are favoured, more strongly at low temperature. The ratio of populations of two states is $e^{-\Delta E/k_BT}$. At room temperature, $k_BT\approx4.1\times10^{-21}$ J $\approx0.025$ eV $\approx2.5$ kJ/mol: the thermal energy scale for molecular biology. This single formula explains reaction rates (Arrhenius), the atmosphere thinning with height, and protein conformations.</p>
<h3>The partition function</h3>
<p>$Z$ is the master key: everything follows from it.</p>
$$\langle E\rangle=-\frac{\partial\ln Z}{\partial\beta},\quad F=-k_BT\ln Z,\quad S=-\frac{\partial F}{\partial T},\quad\beta=\frac{1}{k_BT}.$$
<h3>Equipartition</h3>
<p>Each quadratic term in the energy (like $\frac12mv_x^2$ or $\frac12kx^2$) carries an average of $\frac12k_BT$. A monatomic gas has 3 per atom: $U=\frac32Nk_BT$. Explains heat capacities (until quantum effects freeze out modes at low $T$).</p>
<h3>Maxwell–Boltzmann speeds</h3>
<p>Applying the Boltzmann distribution to kinetic energy gives the speed distribution of gas molecules:</p>
<div class="viz" data-viz="maxwell"></div>
<h3>Quantum statistics</h3>
<p>Identical quantum particles obey different counting. <b>Fermions</b> (electrons, protons) follow Fermi–Dirac statistics: at most one per state, which explains the structure of the periodic table, metals and white dwarfs. <b>Bosons</b> (photons, helium-4) follow Bose–Einstein statistics: they can pile into one state, giving lasers, superfluids and blackbody radiation (Planck's law).</p>
<h3>Phase transitions</h3>
<p>Collective behaviour emerges: water freezes, magnets magnetise below the Curie temperature. The <b>Ising model</b> (spins on a lattice that prefer to align) is the simplest model that shows a phase transition, and its Monte Carlo simulation is a classic exercise. Near critical points, systems show universal power laws.</p>
<h3>Fluctuations and computation</h3>
<p>Fluctuations are related to response (fluctuation–dissipation theorem; Einstein's $D=\mu k_BT$ links diffusion to friction). Molecular dynamics and Markov chain Monte Carlo (the Metropolis algorithm: accept a move with probability $\min(1,e^{-\Delta E/k_BT})$) sample the Boltzmann distribution to compute free energies of drug binding, protein folding and materials.</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A protein has two conformations; the open state is 5 kJ/mol higher in energy. Fraction open at 310 K?</p>
<p>$k_BT$ per mole $=RT=2.58$ kJ/mol. Ratio $=e^{-5/2.58}=0.144$. Fraction open $=0.144/1.144=12.6\%$.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A two-level system with gap $\Delta E$: write $Z$ and the average energy.</p><details><summary>Show solution</summary><p>$Z=1+e^{-\beta\Delta E}$; $\langle E\rangle=\frac{\Delta E}{e^{\beta\Delta E}+1}$. At high $T$ it approaches $\Delta E/2$.</p></details></div>
<div class="prob"><p>RMS speed of N₂ at 300 K?</p><details><summary>Show solution</summary><p>$\sqrt{3RT/M}=\sqrt{3\times8.314\times300/0.028}=517$ m/s.</p></details></div>
<div class="prob"><p>In the Metropolis algorithm at $k_BT=1$, a move raises energy by 2. Acceptance probability?</p><details><summary>Show solution</summary><p>$e^{-2}=0.135$.</p></details></div>
<div class="prob"><p>Why does the entropy of a gas increase when it expands into a vacuum?</p><details><summary>Show solution</summary><p>Each molecule has more positions available, so $\Omega$ grows (by $2^N$ for doubled volume): $\Delta S=Nk_B\ln2$.</p></details></div>
</div>
''', ['d2-11', 'd1-25'])

add('d2-19', 'Core', r'''
<p>Special relativity (Einstein, 1905) follows from two simple postulates and overturns everyday ideas of space and time. It's essential for particle accelerators, GPS, nuclear energy and the structure of physical law, and it's the most accessible "mind-bending" physics.</p>
<h2>Core ideas</h2>
<h3>The two postulates</h3>
<ol><li>The laws of physics are the same in all inertial frames.</li>
<li>The speed of light in vacuum, $c$, is the same for all observers, regardless of the source's or observer's motion.</li></ol>
<p>The second contradicts everyday velocity addition, and something has to give: it's absolute time and absolute length.</p>
<h3>Time dilation</h3>
<p>A clock moving at speed $v$ ticks slowly by the Lorentz factor:</p>
$$\Delta t=\gamma\Delta t_0,\qquad\gamma=\frac{1}{\sqrt{1-v^2/c^2}}.$$
<p>Derivation in one picture: a light clock bouncing between two mirrors; seen from outside, the moving clock's light travels a longer diagonal path at the same speed $c$, so each tick takes longer. Confirmed daily: muons created high in the atmosphere live long enough to reach the ground only because their clocks run slow.</p>
<div class="viz" data-viz="gamma"></div>
<h3>Length contraction and simultaneity</h3>
<p>Moving objects are shortened along their motion: $L=L_0/\gamma$. And events simultaneous in one frame aren't in another (relativity of simultaneity). This last point resolves every "paradox" (twins, barn and pole).</p>
<h3>Lorentz transformation and spacetime</h3>
<p>$x'=\gamma(x-vt)$, $t'=\gamma(t-vx/c^2)$. Space and time mix into 4D <b>spacetime</b>. All observers agree on the interval $s^2=c^2\Delta t^2-\Delta x^2$, like rotations preserving length. Velocities add as $u'=\frac{u+v}{1+uv/c^2}$, never exceeding $c$.</p>
<h3>Energy and momentum</h3>
<p>$p=\gamma mv$, $E=\gamma mc^2$, so $E^2=(pc)^2+(mc^2)^2$. At rest, $E=mc^2$: mass is a form of energy. Nuclear reactions convert ~0.1% of mass into energy; the Sun loses 4 million tonnes per second. Massless particles (photons) have $E=pc$ and always travel at $c$. Nothing with mass can reach $c$: $\gamma\to\infty$ needs infinite energy.</p>
<h3>Where it matters</h3>
<p>Particle accelerators (the LHC's protons have $\gamma\approx7000$), PET scans (positron annihilation to $2\times511$ keV photons), GPS (satellite clocks run 7 µs/day slow from motion, plus a larger general-relativistic effect), and the magnetic field itself, which is what electric fields look like from a moving frame.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A muon (lifetime 2.2 µs at rest) moves at $0.995c$. Lifetime in the lab? Distance travelled?</p><details><summary>Show solution</summary><p>$\gamma=10$: 22 µs; $0.995\times3\times10^8\times22\times10^{-6}\approx6.6$ km.</p></details></div>
<div class="prob"><p>Two ships approach each other, each at $0.6c$ relative to Earth. Speed of one relative to the other?</p><details><summary>Show solution</summary><p>$\frac{1.2}{1+0.36}c=0.882c$.</p></details></div>
<div class="prob"><p>Energy released by converting 1 g of mass?</p><details><summary>Show solution</summary><p>$10^{-3}\times(3\times10^8)^2=9\times10^{13}$ J, about 21 kilotonnes of TNT.</p></details></div>
<div class="prob"><p>Rest energy of an electron in MeV?</p><details><summary>Show solution</summary><p>$9.11\times10^{-31}\times9\times10^{16}=8.2\times10^{-14}$ J $=0.511$ MeV.</p></details></div>
</div>
''', ['d2-5', 'd2-17'])

add('d2-20', 'Advanced', r'''
<p>General relativity (Einstein, 1915) explains gravity not as a force but as the curvature of spacetime by mass and energy. It predicts black holes, gravitational waves, the expansion of the universe, gravitational lensing and the time shifts that GPS must correct for.</p>
<h2>Prerequisites</h2>
<p>Special relativity, tensors (index notation, metric), and calculus of variations help.</p>
<h2>Core ideas</h2>
<h3>The equivalence principle</h3>
<p>In a small freely falling lab, gravity vanishes: you can't tell free fall from floating in deep space. And standing on Earth feels identical to accelerating at $g$ in a rocket. So gravity and acceleration are locally indistinguishable. Consequence: free-falling objects simply follow the "straightest possible paths" (<b>geodesics</b>) through spacetime, and gravity is the geometry that shapes those paths.</p>
<h3>Curved spacetime</h3>
<p>The metric tensor $g_{\mu\nu}$ defines distances and times: $ds^2=g_{\mu\nu}dx^\mu dx^\nu$. In flat spacetime it's the Minkowski metric. Mass bends it. Wheeler's summary: "spacetime tells matter how to move; matter tells spacetime how to curve."</p>
<h3>Einstein's field equations</h3>
$$G_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}$$
<p>Left: the Einstein tensor, built from the curvature (second derivatives of the metric). Right: the stress–energy tensor (density and flow of energy and momentum). $\Lambda$ is the cosmological constant (dark energy). Ten coupled nonlinear PDEs; in weak fields they reduce to Newton's gravity.</p>
<h3>The Schwarzschild solution</h3>
<p>Outside a spherical mass:</p>
$$ds^2=-\left(1-\frac{r_s}{r}\right)c^2dt^2+\left(1-\frac{r_s}{r}\right)^{-1}dr^2+r^2d\Omega^2,\qquad r_s=\frac{2GM}{c^2}.$$
<p>If an object is smaller than its Schwarzschild radius $r_s$, it's a <b>black hole</b>: the event horizon at $r_s$ is a one-way surface. $r_s$ is 9 mm for Earth, 3 km for the Sun.</p>
<h3>Predictions confirmed</h3>
<ul><li><b>Gravitational time dilation:</b> clocks lower in a gravitational field run slower: $\Delta t\approx\Delta t_0(1-\frac{GM}{rc^2})$ for weak fields. GPS satellite clocks gain ~45 µs/day from weaker gravity and lose ~7 µs/day from speed; without correcting the net 38 µs/day, positions would drift ~10 km per day.</li>
<li><b>Mercury's perihelion</b> precesses 43″ per century beyond Newtonian predictions.</li>
<li><b>Light bending</b> by the Sun (1919 eclipse); gravitational lensing maps dark matter.</li>
<li><b>Gravitational waves:</b> ripples of spacetime from merging black holes, detected by LIGO in 2015.</li>
<li><b>Black hole images</b> by the Event Horizon Telescope (M87*, 2019; Sgr A*, 2022).</li>
<li><b>Expanding universe:</b> the Friedmann equations (see cosmology).</li></ul>
<h3>Open problems</h3>
<p>General relativity and quantum mechanics are incompatible at extreme scales (inside black holes, the Big Bang). Quantum gravity (string theory, loop quantum gravity) remains unsolved.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Schwarzschild radius of a 10-solar-mass black hole ($M_\odot=2\times10^{30}$ kg)?</p><details><summary>Show solution</summary><p>$2\times6.67\times10^{-11}\times2\times10^{31}/9\times10^{16}\approx30$ km.</p></details></div>
<div class="prob"><p>Estimate how much slower a clock on the ground runs than one 20,000 km up, per day (gravitational part only).</p><details><summary>Show solution</summary><p>$\Delta\Phi/c^2=\frac{GM}{c^2}\left(\frac1{R_E}-\frac1{R_E+h}\right)\approx\frac{4.4\times10^{-3}}{6.37\times10^6}-\frac{4.4\times10^{-3}}{2.64\times10^7}\approx5.3\times10^{-10}$, times 86,400 s ≈ 45 µs/day.</p></details></div>
<div class="prob"><p>Why can't you feel gravity in a freely falling elevator?</p><details><summary>Show solution</summary><p>You and the elevator follow the same geodesic, so there's no relative acceleration: locally, a freely falling frame is inertial.</p></details></div>
</div>
''', ['d2-19', 'd1-39', 'd2-7'])
