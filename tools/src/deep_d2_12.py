L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-12', 'Advanced', r'''
<p>The air molecules in your room fly around at about 500 m/s, colliding billions of times a second, in completely random directions. Nothing forbids them from all drifting into one corner and leaving you in a vacuum. Why does it never happen? Not because of a force, but because of counting. For just 100 molecules, the chance that all are in the left half of the room at a given instant is $2^{-100}\approx8\times10^{-31}$. For the $10^{27}$ molecules in a real room, the number is beyond comprehension. <b>Statistical mechanics</b> turns this kind of counting into physics: it derives temperature, pressure, entropy and heat capacity from the random motion of atoms, and explains why heat flows from hot to cold. Its tools now run through chemistry, biophysics and materials science, and through machine learning, where Boltzmann machines, energy-based models and diffusion models borrow its mathematics directly.</p>

<h2>Core ideas</h2>

<h3>1. Microstates, macrostates and overwhelming odds</h3>
<p>A <b>microstate</b> is a complete specification of every particle (which way each coin landed, where each molecule is). A <b>macrostate</b> is what you can actually measure (how many heads; the pressure and temperature). Many microstates give the same macrostate, and the number of them, $\Omega$, is called the <b>multiplicity</b>.</p>
<p>Start small. Four coins have $2^4=16$ microstates. The macrostate "2 heads" has $\binom42=6$ of them; "4 heads" has 1. With 100 coins, "50 heads" has $\binom{100}{50}\approx1.0\times10^{29}$ microstates, "100 heads" has 1, and 73% of all microstates have between 45 and 55 heads. The spread of the distribution grows like $\sqrt N$ while the range grows like $N$, so the <em>relative</em> fluctuation shrinks like $\frac{1}{\sqrt N}$. For $N=10^{20}$ particles that is $10^{-10}$: the most probable macrostate is, for all practical purposes, the only one you will ever see. That is what <b>equilibrium</b> means: the macrostate with overwhelmingly the most microstates.</p>

<h3>2. Entropy is the logarithm of multiplicity</h3>
<p>Boltzmann defined</p>
$$S=k_B\ln\Omega,\qquad k_B=1.381\times10^{-23}\text{ J/K}.$$
<p>Why a logarithm? Put two independent systems side by side. Their multiplicities multiply ($\Omega=\Omega_1\Omega_2$: every microstate of one can pair with every microstate of the other), but we want entropy to add like energy or mass. The logarithm turns products into sums. The second law, "entropy tends to increase", is now simply "systems drift toward macrostates with more microstates", because there are more of them to drift into.</p>
<p>Example: a gas of $N$ molecules expands into a vacuum to double its volume. Each molecule now has twice as many places to be, so $\Omega$ grows by $2^N$ and $\Delta S=k_B\ln2^N=Nk_B\ln2$. For one mole, $\Delta S=R\ln2=5.76$ J/K, the same answer thermodynamics gives for an isothermal doubling.</p>

<h3>3. What temperature really is</h3>
<p>Let two systems share a fixed total energy $E$, with $E_1$ in the first and $E-E_1$ in the second. The combined multiplicity is $\Omega_1(E_1)\Omega_2(E-E_1)$, and energy will flow until the most likely split is reached: the one that maximises $\ln\Omega_1+\ln\Omega_2$. Setting the derivative with respect to $E_1$ to zero gives</p>
$$\frac{\partial\ln\Omega_1}{\partial E_1}=\frac{\partial\ln\Omega_2}{\partial E_2}.$$
<p>Whatever this quantity is, it must be equal for two systems in thermal equilibrium, which is the defining property of temperature. So we define $\frac1T=\frac{\partial S}{\partial E}$. If one system has a larger $\frac{\partial S}{\partial E}$ (it is colder), moving energy into it gains more entropy than the other side loses, so energy flows from hot to cold. The second law and the zeroth law both fall out of counting.</p>

<h3>4. The Boltzmann distribution, derived</h3>
<p>Now take a small system (one molecule, one protein) in contact with a huge reservoir at temperature $T$. Total energy $E_{tot}$ is fixed. If the small system is in a particular state $i$ with energy $E_i$, the reservoir has $E_{tot}-E_i$, and the probability of that state is proportional to the number of reservoir microstates available: $p_i\propto\Omega_R(E_{tot}-E_i)$. Because $E_i$ is tiny compared with $E_{tot}$, expand the logarithm to first order:</p>
$$\ln\Omega_R(E_{tot}-E_i)\approx\ln\Omega_R(E_{tot})-E_i\frac{\partial\ln\Omega_R}{\partial E}=\text{const}-\frac{E_i}{k_BT}.$$
<p>Exponentiating and normalising gives the most important formula in the subject:</p>
$$p_i=\frac{e^{-E_i/k_BT}}{Z},\qquad Z=\sum_ie^{-E_i/k_BT}.$$
<p>A state costing extra energy $\Delta E$ is less likely by the factor $e^{-\Delta E/k_BT}$, because taking that energy from the reservoir shrinks its multiplicity. At 300 K, $k_BT=4.14\times10^{-21}$ J $=0.0259$ eV, or per mole $RT=2.49$ kJ/mol. This is the thermal energy scale. A bond of 400 kJ/mol is 160 $RT$ and never breaks spontaneously; a hydrogen bond of 20 kJ/mol is 8 $RT$ and breaks often. The same factor gives the Arrhenius law for reaction rates and the thinning of the atmosphere with height: a molecule at height $h$ has extra energy $mgh$, so density falls as $e^{-mgh/k_BT}$, by a factor $e$ every $\frac{RT}{Mg}=\frac{8.314\times290}{0.029\times9.81}\approx8.5$ km.</p>

<h3>5. The partition function is the master key</h3>
<p>The normaliser $Z$ (the <b>partition function</b>, from the German <i>Zustandssumme</i>, "sum over states") contains all the thermodynamics. Write $\beta=\frac{1}{k_BT}$. The average energy is $\langle E\rangle=\sum_iE_ip_i=\frac{1}{Z}\sum_iE_ie^{-\beta E_i}$. Notice that $\frac{\partial Z}{\partial\beta}=-\sum_iE_ie^{-\beta E_i}$, so</p>
$$\langle E\rangle=-\frac{1}{Z}\frac{\partial Z}{\partial\beta}=-\frac{\partial\ln Z}{\partial\beta}.$$
<p>Similarly the free energy is $F=-k_BT\ln Z$, entropy is $S=-\frac{\partial F}{\partial T}$, and pressure is $P=-\frac{\partial F}{\partial V}$. Compute one sum and differentiate.</p>
<p>Simplest case: a two-level system with energies 0 and $\Delta$. $Z=1+e^{-\beta\Delta}$, and $\langle E\rangle=\frac{\Delta e^{-\beta\Delta}}{1+e^{-\beta\Delta}}=\frac{\Delta}{e^{\beta\Delta}+1}$. At low temperature ($\beta\Delta\gg1$) it is nearly 0: everyone is in the ground state. At high temperature it approaches $\frac\Delta2$: the two levels are equally filled, never inverted.</p>
<!--fig-->

<h3>6. Equipartition: $\frac12k_BT$ per quadratic term</h3>
<p>For a molecule's velocity component $v_x$, the energy is $\frac12mv_x^2$ and the Boltzmann weight is $e^{-mv_x^2/2k_BT}$, a Gaussian. The average of $\frac12mv_x^2$ under a Gaussian works out (by the standard Gaussian integral) to exactly $\frac12k_BT$, independent of $m$. The same holds for any energy term that is quadratic in one variable, like a spring's $\frac12kx^2$. This is the <b>equipartition theorem</b>. A monatomic gas has three such terms per atom, so $U=\frac32Nk_BT$ and the molar heat capacity at constant volume is $\frac32R=12.5$ J/mol·K, as measured for helium and argon. Diatomic gases add two rotational terms, giving $\frac52R$. Their vibrations should add two more but do not at room temperature: the vibrational level spacing is much larger than $k_BT$, so by the two-level result the mode is "frozen out". That failure of classical equipartition was one of the first clues to quantum mechanics.</p>

<h3>7. How fast do gas molecules move?</h3>
<p>Combine the Boltzmann factor for kinetic energy with a counting factor. The number of velocity vectors with speed between $v$ and $v+dv$ is proportional to the area of a sphere of radius $v$ in velocity space, $4\pi v^2$. So the speed distribution is</p>
$$f(v)\propto v^2e^{-mv^2/2k_BT}.$$
<p>The $v^2$ makes very slow molecules rare (few ways to be nearly still); the exponential makes very fast ones rare (they cost energy). Setting $\frac{df}{dv}=0$ gives the most probable speed $v_p=\sqrt{2k_BT/m}$. Equipartition gives the root-mean-square speed $v_{rms}=\sqrt{3k_BT/m}$. For nitrogen at 300 K ($M=0.028$ kg/mol, so use $R/M$ for $k_B/m$): $v_p=422$ m/s, mean speed $\sqrt{8k_BT/\pi m}=476$ m/s, $v_{rms}=517$ m/s. Explore how the distribution shifts and widens with temperature and mass:</p>
<div class="viz" data-viz="maxwell"></div>
<p>The long high-speed tail matters: it is why a small fraction of molecules can always clear a reaction barrier, and why light gases like hydrogen and helium gradually escape from Earth's atmosphere.</p>

<h3>8. Quantum statistics</h3>
<p>Identical quantum particles cannot be labelled, and that changes the counting. <b>Fermions</b> (electrons, protons, neutrons) obey the Pauli principle: at most one per quantum state. The average occupation of a state of energy $E$ is the Fermi–Dirac function $\frac{1}{e^{(E-\mu)/k_BT}+1}$, never above 1, where $\mu$ is the chemical potential. This explains why metals have a sharp "Fermi sea" of electrons, why the periodic table has shells, and why white dwarfs do not collapse. <b>Bosons</b> (photons, helium-4 atoms) follow Bose–Einstein statistics, $\frac{1}{e^{(E-\mu)/k_BT}-1}$, which can grow without limit: they pile into the same state, giving lasers, superfluid helium, Bose–Einstein condensates and Planck's blackbody spectrum. When occupations are small (high temperature, low density), both reduce to the Boltzmann factor.</p>

<h3>9. Phase transitions and simulation</h3>
<p>Collective behaviour emerges from simple rules. In the <b>Ising model</b>, spins on a lattice each point up or down and prefer to align with neighbours. Below a critical temperature the energy gain wins and the spins align on their own (a magnet); above it entropy wins and they disorder. Near the critical point, behaviour follows universal power laws shared by very different systems (magnets, liquid–gas critical points).</p>
<p>Most systems cannot be summed exactly, so we sample. The <b>Metropolis algorithm</b> proposes a random change, accepts it if it lowers the energy, and otherwise accepts it with probability $e^{-\Delta E/k_BT}$. Why that rule? In equilibrium the flow from state $a$ to $b$ must equal the reverse flow (<b>detailed balance</b>), so the ratio of transition probabilities must be $\frac{p_b}{p_a}=e^{-(E_b-E_a)/k_BT}$, which this acceptance rule produces. Run long enough and states appear with Boltzmann probabilities. Molecular dynamics and Monte Carlo built on this compute free energies of drug binding, protein folding and material phases.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a protein's two conformations</b><p>A protein's open state is 5 kJ/mol higher in energy than its closed state. What fraction is open at 310 K?</p>
<p>$RT=8.314\times310=2.58$ kJ/mol. Ratio open:closed $=e^{-5/2.58}=0.144$. Fraction open $=\frac{0.144}{1+0.144}=12.6\%$. Raising the gap to 10 kJ/mol drops it to about 2%: each extra $RT$ of cost divides the population by $e$.</p></div>
<!--fig-->

<div class="ex"><b>Example 2: average energy of a two-level system</b><p>A defect has two states separated by $\Delta=0.05$ eV. What fraction is excited at 300 K, and what is $\langle E\rangle$?</p>
<p>$\beta\Delta=\frac{0.05}{0.0259}=1.93$, $e^{-1.93}=0.145$. Excited fraction $=\frac{0.145}{1.145}=12.7\%$. $\langle E\rangle=0.127\times0.05=6.3$ meV. Check with the formula: $\frac{\Delta}{e^{\beta\Delta}+1}=\frac{0.05}{6.9+1}=6.3$ meV. ✓</p></div>

<div class="ex"><b>Example 3: heat capacity of a gas</b><p>Estimate the energy needed to warm 1 mol of argon and 1 mol of nitrogen from 300 K to 310 K at constant volume.</p>
<p>Argon: $\frac32R\times10=125$ J. Nitrogen (3 translations + 2 rotations, vibration frozen): $\frac52R\times10=208$ J. Measured values agree within about 1%.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking entropy is "disorder" in a vague sense.</b> It is a precise count: $k_B$ times the log of the number of microstates consistent with what you know.</p>
<p><b>Using kJ/mol with $k_B$, or eV with $R$.</b> Match units: $k_BT$ per particle, $RT$ per mole.</p>
<p><b>Forgetting degeneracy.</b> If an energy level has $g$ states, its population is $g\,e^{-E/k_BT}/Z$.</p>
<p><b>Applying equipartition to frozen modes.</b> It holds only when $k_BT$ is large compared with the level spacing.</p>
<p><b>Thinking the second law is absolute for small systems.</b> For a few molecules, entropy-decreasing fluctuations are common; the law becomes certain only for large $N$.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why do relative fluctuations shrink like $\frac1{\sqrt N}$, and why does that make equilibrium sharp?</li>
<li>Why is entropy defined with a logarithm?</li>
<li>Derive the condition for thermal equilibrium from maximising total multiplicity.</li>
<li>Derive the Boltzmann factor from the reservoir's multiplicity.</li>
<li>Where does the $v^2$ in the Maxwell–Boltzmann distribution come from?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A two-level system has gap $\Delta$. Write $Z$ and $\langle E\rangle$, and find the high-temperature limit.</p><details><summary>Show solution</summary><p>$Z=1+e^{-\beta\Delta}$; $\langle E\rangle=\frac{\Delta}{e^{\beta\Delta}+1}$. As $T\to\infty$, $\beta\Delta\to0$ and $\langle E\rangle\to\frac\Delta2$.</p></details></div>
<div class="prob"><p>Find the RMS and most probable speeds of N₂ at 300 K.</p><details><summary>Show solution</summary><p>$v_{rms}=\sqrt{3RT/M}=\sqrt{3\times8.314\times300/0.028}=517$ m/s; $v_p=\sqrt{2RT/M}=422$ m/s.</p></details></div>
<div class="prob"><p>How much faster, on average, do helium atoms move than nitrogen molecules at the same temperature?</p><details><summary>Show solution</summary><p>Speeds scale as $\frac{1}{\sqrt M}$: $\sqrt{28/4}=2.65$ times faster.</p></details></div>
<div class="prob"><p>In the Metropolis algorithm at $k_BT=1$, a move raises the energy by 2. Acceptance probability? A move lowering it by 2?</p><details><summary>Show solution</summary><p>$e^{-2}=0.135$; lowering moves are always accepted (probability 1).</p></details></div>
<div class="prob"><p>Why does the entropy of a gas increase when it expands into a vacuum? Compute $\Delta S$ for 2 mol tripling its volume.</p><details><summary>Show solution</summary><p>Each molecule has more positions available. $\Delta S=nR\ln3=2\times8.314\times1.099=18.3$ J/K.</p></details></div>
<div class="prob"><p>Two states of a molecule differ by 0.1 eV. What is their population ratio at 300 K and at 600 K?</p><details><summary>Show solution</summary><p>$e^{-0.1/0.0259}=e^{-3.86}=0.021$; at 600 K, $e^{-1.93}=0.145$. Doubling $T$ raised the ratio sevenfold.</p></details></div>
<div class="prob"><p>At what altitude is atmospheric pressure half its sea-level value, taking a scale height of 8.5 km?</p><details><summary>Show solution</summary><p>$e^{-h/H}=\frac12$, so $h=H\ln2=5.9$ km.</p></details></div>
<div class="prob"><p>Show that for a level of degeneracy 3 at energy $\varepsilon$ above a non-degenerate ground state, the excited population exceeds the ground population when $k_BT&gt;\varepsilon/\ln3$.</p><details><summary>Show solution</summary><p>Ratio $=3e^{-\varepsilon/k_BT}&gt;1$ when $e^{\varepsilon/k_BT}&lt;3$, i.e. $k_BT&gt;\frac{\varepsilon}{\ln3}$. More states can outweigh higher energy: entropy versus energy in miniature.</p></details></div>
</div>
''', ['d2-11', 'd1-25'])
