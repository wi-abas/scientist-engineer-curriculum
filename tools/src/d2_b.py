L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d2-11', 'Core', r'''
<p>Thermodynamics is the science of energy, heat and work, and of which processes can happen spontaneously. Its laws limit every engine, refrigerator, battery and living cell. Heat transfer is the engineering of how fast heat moves.</p>
<h2>Core ideas</h2>
<h3>Temperature, heat and internal energy</h3>
<p>Temperature measures the average kinetic energy of random molecular motion (in kelvin: $T_K=T_C+273.15$). Heat $Q$ is energy transferred because of a temperature difference. Internal energy $U$ is the total microscopic energy. Heating a substance raises its temperature by $Q=mc\Delta T$ ($c$ = specific heat; water's is high, 4186 J/kg·K) or changes its phase via latent heat $Q=mL$.</p>
<h3>The laws</h3>
<ol start="0"><li><b>Zeroth:</b> if A and B are each in equilibrium with C, they're in equilibrium with each other (makes thermometers meaningful).</li>
<li><b>First:</b> $\Delta U=Q-W$ (energy in as heat minus energy out as work). Energy conservation including heat.</li>
<li><b>Second:</b> the total entropy of an isolated system never decreases. Heat flows spontaneously from hot to cold, never the reverse.</li>
<li><b>Third:</b> entropy approaches a constant as $T\to0$; absolute zero is unreachable.</li></ol>
<h3>Ideal gas processes</h3>
<p>$PV=nRT$. Work done by a gas: $W=\int P\,dV$, the area under the curve on a $P$–$V$ diagram. Isothermal (constant $T$), isobaric ($P$), isochoric ($V$, no work) and adiabatic ($Q=0$, $PV^\gamma$ = constant).</p>
<h3>Entropy</h3>
<p>$dS=\frac{\delta Q_{rev}}{T}$. Microscopically, $S=k_B\ln\Omega$: the logarithm of the number of microscopic arrangements consistent with what you see. Systems drift toward macrostates with overwhelmingly more arrangements. That's the second law, and it gives time its direction.</p>
<h3>Heat engines and the Carnot limit</h3>
<p>An engine takes heat $Q_H$ from a hot reservoir, does work $W$, and dumps $Q_C$ to a cold one. Because entropy can't decrease, no engine beats the Carnot efficiency:</p>
$$\eta_{max}=1-\frac{T_C}{T_H}.$$
<p>A power plant with steam at 800 K and a river at 300 K can't exceed 62.5%. Refrigerators and heat pumps run the cycle backwards; a heat pump's coefficient of performance can exceed 3, delivering three times more heat than the electricity it uses.</p>
<h3>Free energy</h3>
<p>At constant temperature and pressure (most chemistry and biology), a process happens spontaneously if the Gibbs free energy decreases: $\Delta G=\Delta H-T\Delta S&lt;0$. Protein folding, ATP hydrolysis and dissolving salt are all governed by this balance between energy and entropy.</p>
<h3>Heat transfer</h3>
<ul><li><b>Conduction:</b> Fourier's law, $q=-k\nabla T$. Through a slab: $\dot Q=kA\frac{\Delta T}{d}$. Thermal resistances add in series like electrical ones.</li>
<li><b>Convection:</b> $\dot Q=hA\Delta T$, with $h$ depending on the flow (natural or forced).</li>
<li><b>Radiation:</b> $\dot Q=\varepsilon\sigma AT^4$ (Stefan–Boltzmann). The $T^4$ makes radiation dominate at high temperatures.</li></ul>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A window: 2 m², glass 4 mm thick ($k=0.8$ W/m·K), 20 °C inside, 0 °C outside. Heat loss through the glass alone?</p>
<p>$0.8\times2\times20/0.004=8000$ W. Real windows lose far less because still air films on each side add resistance; double glazing traps an air layer (k ≈ 0.025) for the same reason.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Energy to heat 2 L of water from 20 °C to 100 °C? Time with a 2 kW kettle?</p><details><summary>Show solution</summary><p>$2\times4186\times80=670$ kJ; ~335 s, about 5.6 min.</p></details></div>
<div class="prob"><p>Carnot efficiency of an engine between 500 °C and 25 °C?</p><details><summary>Show solution</summary><p>$1-298/773=61\%$.</p></details></div>
<div class="prob"><p>A gas expands isothermally, doubling its volume. Is heat absorbed or released?</p><details><summary>Show solution</summary><p>$\Delta U=0$ for an ideal gas at constant $T$, so $Q=W&gt;0$: absorbed ($W=nRT\ln2$).</p></details></div>
<div class="prob"><p>A reaction has $\Delta H=+20$ kJ/mol and $\Delta S=+80$ J/mol·K. Above what temperature is it spontaneous?</p><details><summary>Show solution</summary><p>$T&gt;\Delta H/\Delta S=250$ K.</p></details></div>
</div>
''', ['d2-4'])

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

add('d2-13', 'Foundation', r'''
<p>Electric charge and the forces between charges hold atoms and molecules together, drive nerve signals, and power all of electronics. Electrostatics treats charges at rest, and introduces the field and potential ideas used throughout physics.</p>
<h2>Core ideas</h2>
<h3>Charge</h3>
<p>Charge comes in two signs, is conserved, and is quantised in units of $e=1.602\times10^{-19}$ C. Like charges repel, unlike attract. Conductors let charges move freely; insulators don't.</p>
<h3>Coulomb's law</h3>
$$F=k\frac{q_1q_2}{r^2},\qquad k=\frac{1}{4\pi\varepsilon_0}=8.99\times10^9\ \text{N}\cdot\text{m}^2/\text{C}^2$$
<p>Same inverse-square form as gravity but ~$10^{36}$ times stronger between two protons. Forces from many charges add as vectors (superposition).</p>
<h3>Electric field</h3>
<p>$\mathbf E=\mathbf F/q$: force per unit charge, a property of space created by charges. Point charge: $E=kq/r^2$ radially. Field lines start on positive and end on negative charges; their density shows strength.</p>
<h3>Gauss's law</h3>
<p>The flux of $\mathbf E$ through any closed surface equals the enclosed charge over $\varepsilon_0$: $\oint\mathbf E\cdot d\mathbf A=Q_{enc}/\varepsilon_0$. With symmetry it gives fields in one line: infinite plane $E=\sigma/2\varepsilon_0$; inside a conductor $E=0$ (so charges sit on the surface, and a metal box shields its interior: a Faraday cage).</p>
<h3>Potential and voltage</h3>
<p>Electric potential $V$ is potential energy per unit charge; $\mathbf E=-\nabla V$. Voltage is a potential difference; moving charge $q$ through $\Delta V$ changes its energy by $q\Delta V$. Point charge: $V=kq/r$. An electron-volt (eV) is the energy gained by one electron through 1 V: $1.6\times10^{-19}$ J, the natural energy unit for atoms and chemistry.</p>
<h3>Capacitors and dielectrics</h3>
<p>Two conductors separated by an insulator store charge: $Q=CV$. Parallel plates: $C=\varepsilon_r\varepsilon_0A/d$. Energy stored $\frac12CV^2$. A dielectric material between the plates polarises and raises $C$ by $\varepsilon_r$ (water's is ~80, which is why it dissolves salts so well: it weakens ionic attraction 80-fold).</p>
<h3>In biology</h3>
<p>Cell membranes are capacitors (~1 µF/cm²) with a ~−70 mV resting potential maintained by ion pumps. The field across the 5 nm membrane is ~$10^7$ V/m.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Force between two 1 µC charges 10 cm apart?</p><details><summary>Show solution</summary><p>$8.99\times10^9\times10^{-12}/0.01=0.90$ N.</p></details></div>
<div class="prob"><p>An electron is accelerated through 1000 V. Its kinetic energy in eV and J? Its speed?</p><details><summary>Show solution</summary><p>1000 eV $=1.6\times10^{-16}$ J. $v=\sqrt{2E/m}=1.9\times10^7$ m/s.</p></details></div>
<div class="prob"><p>A 10 µF capacitor at 12 V: charge and stored energy?</p><details><summary>Show solution</summary><p>120 µC; 0.72 mJ.</p></details></div>
<div class="prob"><p>Field across a membrane 5 nm thick with 70 mV across it?</p><details><summary>Show solution</summary><p>$1.4\times10^7$ V/m.</p></details></div>
</div>
''', ['d2-3', 'd1-17'])

add('d2-14', 'Foundation', r'''
<p>Circuits move charge to do useful work: power devices, process signals, read sensors. Circuit theory reduces physical components to a few laws you can solve with algebra, and it's the foundation for electronics, instrumentation and models of neurons.</p>
<h2>Core ideas</h2>
<h3>Current, voltage, resistance</h3>
<p>Current $I=dQ/dt$ (amperes). Ohm's law for resistors: $V=IR$. Resistance $R=\rho L/A$ depends on material (resistivity) and geometry. Power $P=VI=I^2R=V^2/R$.</p>
<h3>Kirchhoff's laws</h3>
<ul><li><b>Current law (KCL):</b> currents into a node sum to zero (charge conservation).</li>
<li><b>Voltage law (KVL):</b> voltages around any loop sum to zero (energy conservation).</li></ul>
<p>With these two, any circuit of linear components becomes a system of linear equations: nodal analysis writes KCL at each node with unknown node voltages. Circuit simulators (SPICE) do exactly this.</p>
<h3>Series and parallel</h3>
<p>Series: $R=R_1+R_2$ (same current). Parallel: $\frac1R=\frac1{R_1}+\frac1{R_2}$ (same voltage). A <b>voltage divider</b> gives $V_{out}=V_{in}\frac{R_2}{R_1+R_2}$, the basis of many sensor circuits.</p>
<h3>Thévenin equivalent</h3>
<p>Any linear network, seen from two terminals, behaves like one voltage source in series with one resistor. Maximum power transfers to a load equal to that resistance.</p>
<h3>Capacitors and inductors: circuits in time</h3>
<p>Capacitor: $I=C\frac{dV}{dt}$. Inductor: $V=L\frac{dI}{dt}$. An RC circuit charges exponentially with time constant $\tau=RC$:</p>
<div class="viz" data-viz="rc"></div>
<p>RL circuits have $\tau=L/R$; RLC circuits oscillate at $\omega_0=1/\sqrt{LC}$ (the same equation as a damped spring).</p>
<h3>AC circuits</h3>
<p>For sinusoidal signals, use complex <b>impedance</b>: $Z_R=R$, $Z_C=\frac{1}{j\omega C}$, $Z_L=j\omega L$ (engineers write $j$ for $\sqrt{-1}$). Then Ohm's and Kirchhoff's laws work with complex numbers. Capacitors block DC and pass high frequencies; inductors do the opposite. An RC network is a <b>filter</b> with cutoff $f_c=\frac{1}{2\pi RC}$.</p>
<h3>The neuron as a circuit</h3>
<p>Hodgkin and Huxley modelled the nerve membrane as a capacitor in parallel with voltage-dependent conductances for Na⁺ and K⁺ ions, predicting the action potential (Nobel Prize 1963). Computational neuroscience still builds on this circuit.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Three resistors: 100 Ω in series with (200 Ω ∥ 200 Ω), across 12 V. Total current?</p><details><summary>Show solution</summary><p>Parallel pair = 100 Ω; total 200 Ω; 60 mA.</p></details></div>
<div class="prob"><p>Design a voltage divider giving 3.3 V from 5 V using a 10 kΩ top resistor.</p><details><summary>Show solution</summary><p>$3.3=5\frac{R_2}{10k+R_2}\Rightarrow R_2\approx19.4$ kΩ (use 20 kΩ for 3.33 V).</p></details></div>
<div class="prob"><p>Cutoff frequency of an RC low-pass with 1 kΩ and 100 nF?</p><details><summary>Show solution</summary><p>$1/(2\pi\times10^{-4})=1.59$ kHz.</p></details></div>
<div class="prob"><p>A 60 W bulb runs on 230 V. Current and resistance?</p><details><summary>Show solution</summary><p>0.26 A; $230^2/60=882$ Ω.</p></details></div>
</div>
''', ['d2-13'])

add('d2-15', 'Core', r'''
<p>Moving charges create magnetic fields, magnetic fields push on moving charges, and changing magnetic fields create electric fields. These facts give us motors, generators, transformers, MRI, mass spectrometers and wireless charging.</p>
<h2>Core ideas</h2>
<h3>Magnetic force</h3>
<p>On a moving charge: $\mathbf F=q\mathbf v\times\mathbf B$ (Lorentz force, magnetic part), perpendicular to both velocity and field, so it bends paths without changing speed. In a uniform field, charges circle with radius $r=\frac{mv}{qB}$ and cyclotron frequency $\omega=\frac{qB}{m}$. Mass spectrometers sort ions by $m/q$ this way.</p>
<p>On a current-carrying wire: $\mathbf F=I\mathbf L\times\mathbf B$. On a current loop: a torque, $\boldsymbol\tau=\boldsymbol\mu\times\mathbf B$ with magnetic moment $\mu=IA$. That torque turns electric motors.</p>
<h3>Sources of magnetic field</h3>
<p>Currents make fields. Biot–Savart law gives the field of any current; Ampère's law $\oint\mathbf B\cdot d\mathbf l=\mu_0I_{enc}$ gives it quickly with symmetry:</p>
<ul><li>Long straight wire: $B=\frac{\mu_0I}{2\pi r}$, circling the wire.</li>
<li>Solenoid: uniform $B=\mu_0nI$ inside ($n$ turns per metre). MRI magnets are superconducting solenoids at 1.5–7 T.</li></ul>
<p>There are no magnetic monopoles: $\nabla\cdot\mathbf B=0$, field lines always close. Permanent magnets come from aligned electron spins in ferromagnets (iron, neodymium alloys).</p>
<h3>Faraday's law of induction</h3>
<p>A changing magnetic flux $\Phi_B=\int\mathbf B\cdot d\mathbf A$ through a loop induces an EMF:</p>
$$\mathcal E=-\frac{d\Phi_B}{dt}.$$
<p>The minus sign is <b>Lenz's law</b>: the induced current opposes the change. Ways to change flux: move a magnet, rotate a coil (generators), vary the current in a nearby coil (transformers: $V_s/V_p=N_s/N_p$), or move a conductor through a field (eddy currents, used in induction cooktops and magnetic braking).</p>
<h3>Inductance</h3>
<p>A coil opposes changes in its own current: $\mathcal E=-L\frac{dI}{dt}$, storing energy $\frac12LI^2$ in its magnetic field. That's why switching off an inductor causes a voltage spike, and why circuits with motors need flyback diodes.</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A 100-turn coil of area 0.01 m² rotates at 50 Hz in a 0.2 T field. Peak EMF?</p>
<p>$\Phi=NBA\cos\omega t$, so $\mathcal E_{max}=NBA\omega=100\times0.2\times0.01\times314=62.8$ V. That's how power stations generate AC.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A proton moves at $10^6$ m/s perpendicular to a 0.5 T field. Radius of its path?</p><details><summary>Show solution</summary><p>$r=\frac{1.67\times10^{-27}\times10^6}{1.6\times10^{-19}\times0.5}=2.1$ cm.</p></details></div>
<div class="prob"><p>Field 5 cm from a wire carrying 10 A?</p><details><summary>Show solution</summary><p>$\frac{4\pi\times10^{-7}\times10}{2\pi\times0.05}=40$ µT, comparable to Earth's field.</p></details></div>
<div class="prob"><p>A transformer steps 230 V down to 12 V. With 1000 primary turns, how many secondary?</p><details><summary>Show solution</summary><p>$1000\times12/230\approx52$.</p></details></div>
<div class="prob"><p>A magnet is pushed north-pole first into a coil. Which way does the induced current flow, viewed from the magnet?</p><details><summary>Show solution</summary><p>It creates a north pole facing the magnet to repel it: counterclockwise as seen from the magnet.</p></details></div>
</div>
''', ['d2-13', 'd2-14'])

add('d2-16', 'Advanced', r'''
<p>Four equations describe all of classical electricity, magnetism and light. Maxwell's unification (1860s) predicted electromagnetic waves travelling at the speed of light, revealing what light is. They remain the basis of electrical engineering, antennas, optics and photonics.</p>
<h2>Prerequisites</h2>
<p>Divergence, curl, and the divergence and Stokes theorems (vector calculus lesson); electrostatics, magnetism and induction.</p>
<h2>Core ideas</h2>
<h3>The equations</h3>
<table><tr><th>Name</th><th>Integral form</th><th>Differential form</th><th>Meaning</th></tr>
<tr><td>Gauss (E)</td><td>$\oint\mathbf E\cdot d\mathbf A=Q_{enc}/\varepsilon_0$</td><td>$\nabla\cdot\mathbf E=\rho/\varepsilon_0$</td><td>charges are sources of E</td></tr>
<tr><td>Gauss (B)</td><td>$\oint\mathbf B\cdot d\mathbf A=0$</td><td>$\nabla\cdot\mathbf B=0$</td><td>no magnetic monopoles</td></tr>
<tr><td>Faraday</td><td>$\oint\mathbf E\cdot d\mathbf l=-\frac{d\Phi_B}{dt}$</td><td>$\nabla\times\mathbf E=-\frac{\partial\mathbf B}{\partial t}$</td><td>changing B makes circulating E</td></tr>
<tr><td>Ampère–Maxwell</td><td>$\oint\mathbf B\cdot d\mathbf l=\mu_0I+\mu_0\varepsilon_0\frac{d\Phi_E}{dt}$</td><td>$\nabla\times\mathbf B=\mu_0\mathbf J+\mu_0\varepsilon_0\frac{\partial\mathbf E}{\partial t}$</td><td>currents and changing E make circulating B</td></tr></table>
<p>Plus the Lorentz force $\mathbf F=q(\mathbf E+\mathbf v\times\mathbf B)$, which tells charges how to move.</p>
<h3>Maxwell's addition: displacement current</h3>
<p>Ampère's original law fails for a charging capacitor: current flows into the plates but not across the gap. Maxwell added the term $\mu_0\varepsilon_0\partial\mathbf E/\partial t$, a changing electric field that acts like a current. It's also required by charge conservation: take the divergence of both sides and you get the continuity equation $\nabla\cdot\mathbf J+\partial\rho/\partial t=0$.</p>
<h3>Deriving light</h3>
<p>In empty space ($\rho=0$, $\mathbf J=0$), take the curl of Faraday's law and substitute Ampère–Maxwell, using $\nabla\times(\nabla\times\mathbf E)=\nabla(\nabla\cdot\mathbf E)-\nabla^2\mathbf E$:</p>
$$\nabla^2\mathbf E=\mu_0\varepsilon_0\frac{\partial^2\mathbf E}{\partial t^2}.$$
<p>A wave equation with speed $c=\frac{1}{\sqrt{\mu_0\varepsilon_0}}=2.998\times10^8$ m/s, computed from tabletop measurements of electricity and magnetism. It matched the measured speed of light. Changing E makes B, changing B makes E, and the disturbance propagates itself.</p>
<h3>Potentials and gauge</h3>
<p>Write $\mathbf B=\nabla\times\mathbf A$ and $\mathbf E=-\nabla\phi-\partial\mathbf A/\partial t$. Two equations are then automatic. The potentials aren't unique (gauge freedom), a symmetry that becomes the organising principle of particle physics.</p>
<h3>In materials and engineering</h3>
<p>In matter, use $\mathbf D=\varepsilon\mathbf E$ and $\mathbf H=\mathbf B/\mu$ with free charges and currents only. Boundary conditions at interfaces give reflection and refraction. Numerical solvers (FDTD, FEM) design antennas, waveguides, MRI coils and photonic chips. Maxwell's equations are already consistent with special relativity; in fact they were the clue that led Einstein to it.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Compute $c$ from $\mu_0=4\pi\times10^{-7}$ and $\varepsilon_0=8.854\times10^{-12}$.</p><details><summary>Show solution</summary><p>$1/\sqrt{1.113\times10^{-17}}=2.998\times10^8$ m/s.</p></details></div>
<div class="prob"><p>Show that taking the divergence of Ampère–Maxwell gives charge conservation.</p><details><summary>Show solution</summary><p>$\nabla\cdot(\nabla\times\mathbf B)=0=\mu_0\nabla\cdot\mathbf J+\mu_0\varepsilon_0\partial_t(\nabla\cdot\mathbf E)=\mu_0(\nabla\cdot\mathbf J+\partial_t\rho)$.</p></details></div>
<div class="prob"><p>A parallel-plate capacitor (plate area $A$) charges with current $I$. What is the displacement current between the plates?</p><details><summary>Show solution</summary><p>$E=Q/\varepsilon_0A$, so $\varepsilon_0\frac{d\Phi_E}{dt}=\frac{dQ}{dt}=I$. It equals the conduction current in the wires.</p></details></div>
<div class="prob"><p>Which equation would change if magnetic monopoles were discovered?</p><details><summary>Show solution</summary><p>$\nabla\cdot\mathbf B=0$ would gain a magnetic charge density (and Faraday's law a magnetic current term).</p></details></div>
</div>
''', ['d2-15', 'd1-17'])

add('d2-17', 'Core', r'''
<p>Light, radio, microwaves, X-rays and gamma rays are all the same thing: electromagnetic waves of different wavelengths. Understanding them underpins communications, imaging, spectroscopy, remote sensing and the energy balance of the Earth.</p>
<h2>Core ideas</h2>
<h3>Structure of an EM wave</h3>
<p>$\mathbf E$ and $\mathbf B$ oscillate perpendicular to each other and to the direction of travel (transverse), in phase, with $E=cB$. In vacuum all travel at $c$. $c=f\lambda$.</p>
<h3>The spectrum</h3>
<table><tr><th>Band</th><th>Wavelength</th><th>Uses / sources</th></tr>
<tr><td>Radio</td><td>&gt; 1 m</td><td>broadcasting, MRI signals, radio astronomy</td></tr>
<tr><td>Microwave</td><td>1 mm – 1 m</td><td>Wi-Fi, 5G, radar, ovens, cosmic background</td></tr>
<tr><td>Infrared</td><td>700 nm – 1 mm</td><td>thermal imaging, molecular vibrations, fibre optics (1550 nm)</td></tr>
<tr><td>Visible</td><td>400–700 nm</td><td>vision, photosynthesis, fluorescence microscopy</td></tr>
<tr><td>Ultraviolet</td><td>10–400 nm</td><td>sterilisation, DNA damage, lithography</td></tr>
<tr><td>X-ray</td><td>0.01–10 nm</td><td>medical imaging, crystallography</td></tr>
<tr><td>Gamma</td><td>&lt; 0.01 nm</td><td>nuclear decay, PET scans, radiotherapy</td></tr></table>
<h3>Energy, intensity and momentum</h3>
<p>EM waves carry energy flux given by the Poynting vector $\mathbf S=\frac1{\mu_0}\mathbf E\times\mathbf B$; intensity $I=\frac12c\varepsilon_0E_0^2$. They carry momentum too, exerting radiation pressure $I/c$ (solar sails, optical tweezers that hold single cells or DNA molecules).</p>
<h3>Photons</h3>
<p>Light also comes in quanta: each photon has energy $E=hf=\frac{hc}{\lambda}$ ($hc\approx1240$ eV·nm). A green photon at 500 nm carries ~2.5 eV, enough to excite electrons in molecules; UV photons (&gt; ~4 eV) can break chemical bonds, which is why UV causes sunburn and radio waves don't, however intense.</p>
<h3>Polarisation</h3>
<p>The direction of $\mathbf E$ defines polarisation: linear, circular or elliptical. A polariser transmits $I=I_0\cos^2\theta$ (Malus's law). Uses: sunglasses, LCD screens, stress analysis, circular dichroism spectroscopy of protein structure.</p>
<h3>Emission and absorption</h3>
<p>Accelerating charges radiate: oscillating currents in antennas, electrons jumping between atomic levels, thermal motion in hot objects. Blackbody radiation peaks at $\lambda_{max}=\frac{2.898\text{ mm}\cdot\text{K}}{T}$ (Wien's law): the Sun (5800 K) peaks in visible light; your body (310 K) at ~9.3 µm in the infrared.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Wavelength of 2.4 GHz Wi-Fi?</p><details><summary>Show solution</summary><p>12.5 cm.</p></details></div>
<div class="prob"><p>Energy of a 254 nm UV-C photon in eV? Can it break a C–C bond (~3.6 eV)?</p><details><summary>Show solution</summary><p>$1240/254=4.9$ eV. Yes.</p></details></div>
<div class="prob"><p>Unpolarised light passes two polarisers at 60° to each other. Fraction transmitted?</p><details><summary>Show solution</summary><p>First halves it; second gives $\cos^260^\circ=0.25$: total 12.5%.</p></details></div>
<div class="prob"><p>A star's spectrum peaks at 400 nm. Surface temperature?</p><details><summary>Show solution</summary><p>$2.898\times10^{-3}/4\times10^{-7}\approx7250$ K.</p></details></div>
</div>
''', ['d2-16', 'd2-9'])

add('d2-18', 'Core', r'''
<p>Optics is the physics of light's paths and its wave behaviour. Geometric optics (rays) designs lenses, cameras, microscopes and eyeglasses; physical optics (waves) explains interference, diffraction and the resolution limits of every imaging system.</p>
<h2>Core ideas</h2>
<h3>Reflection and refraction</h3>
<p>Reflection: angle in equals angle out. Refraction: light slows in a medium to $v=c/n$ ($n$ = refractive index: water 1.33, glass ~1.5, diamond 2.42) and bends according to <b>Snell's law</b> $n_1\sin\theta_1=n_2\sin\theta_2$. Going from dense to less dense media beyond the critical angle $\sin\theta_c=n_2/n_1$, all light reflects: <b>total internal reflection</b>, which traps light in optical fibres and endoscopes.</p>
<p>$n$ varies with wavelength (dispersion), so prisms split white light and simple lenses have chromatic aberration.</p>
<h3>Lenses and mirrors</h3>
<p>Thin lens equation: $\frac1f=\frac1{d_o}+\frac1{d_i}$; magnification $m=-d_i/d_o$. Converging lenses ($f&gt;0$) form real inverted images beyond $f$, virtual magnified images inside it (magnifying glass). Optical power in dioptres $=1/f$ (m). Ray diagrams with three principal rays let you find any image by drawing.</p>
<p>Instruments: the eye (cornea and lens focus onto the retina), cameras, microscopes (objective then eyepiece, magnifications multiply), telescopes (gather light; angular magnification $f_{obj}/f_{eye}$).</p>
<h3>Interference</h3>
<p>Coherent waves add with phase. In Young's double slit, bright fringes appear where the path difference $d\sin\theta=m\lambda$. Thin films (soap bubbles, anti-reflection coatings) interfere between reflections off the top and bottom surfaces. Interferometers measure distances to a fraction of a wavelength; LIGO detected gravitational waves as a change of $10^{-18}$ m in a 4 km arm.</p>
<div class="viz" data-viz="doubleslit"></div>
<h3>Diffraction and the resolution limit</h3>
<p>Waves spread when passing through apertures. A circular aperture of diameter $D$ blurs a point into a spot of angular radius $\theta\approx1.22\lambda/D$ (Rayleigh criterion). For a microscope, the smallest resolvable distance is about $d\approx\frac{\lambda}{2\,\text{NA}}$ (Abbe limit), ~200 nm for visible light. Super-resolution techniques (STED, PALM/STORM, Nobel 2014) beat it using fluorescence tricks; electron microscopes use much shorter wavelengths.</p>
<p>Diffraction gratings with many slits make sharp spectral lines: the heart of spectrometers. X-ray diffraction from crystal lattices obeys Bragg's law $2d\sin\theta=n\lambda$, revealing atomic structures, including DNA's double helix.</p>
<h3>Lasers</h3>
<p>Stimulated emission in a medium with population inversion, inside a resonant cavity, produces coherent, monochromatic, highly directional light. Used in surgery, spectroscopy, optical tweezers, fluorescence microscopy, LIDAR and communications.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Light goes from water (1.33) into air at 40°. Refraction angle? Critical angle?</p><details><summary>Show solution</summary><p>$\sin\theta=1.33\sin40^\circ=0.855\Rightarrow58.8^\circ$. Critical $\arcsin(1/1.33)=48.8^\circ$.</p></details></div>
<div class="prob"><p>An object 30 cm from a lens with $f=10$ cm. Image position and magnification?</p><details><summary>Show solution</summary><p>$\frac1{d_i}=\frac1{10}-\frac1{30}\Rightarrow d_i=15$ cm, $m=-0.5$ (real, inverted, half size).</p></details></div>
<div class="prob"><p>Resolution limit of a microscope with NA 1.4 at 500 nm?</p><details><summary>Show solution</summary><p>$500/2.8\approx180$ nm.</p></details></div>
<div class="prob"><p>Double slits 0.1 mm apart, screen 2 m away, red light 650 nm. Fringe spacing?</p><details><summary>Show solution</summary><p>$\lambda L/d=13$ mm.</p></details></div>
</div>
''', ['d2-17'])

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
