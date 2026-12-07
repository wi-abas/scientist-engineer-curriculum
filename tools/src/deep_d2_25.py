L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-25', 'Advanced', r'''
<p>Copper and glass are both made of atoms with electrons, yet copper conducts electricity about $10^{20}$ times better. No other everyday property varies over such a range. Stranger still, diamond and silicon have exactly the same crystal structure and the same number of outer electrons per atom, but diamond is a transparent insulator while silicon is a grey, shiny semiconductor that runs every computer. Why? Not because of anything about the individual atoms, but because of what happens when $10^{23}$ of them are packed into a regular lattice and their electrons' quantum waves overlap. <b>Condensed matter physics</b>, the largest branch of physics, studies such collective behaviour. It gives us semiconductors, magnets, superconductors, batteries and LEDs, and it shows that "more is different": a crowd of atoms can do things no single atom can. This lesson builds the key ideas from crystals up to electronic bands.</p>

<h2>Core ideas</h2>

<h3>1. Crystals: atoms on a repeating grid</h3>
<p>In most solids, atoms sit on a periodic <b>lattice</b>, a pattern that repeats in three directions. The smallest repeating box is the <b>unit cell</b>. Common patterns: simple cubic, body-centred cubic (BCC, an extra atom at the cube's centre; iron at room temperature), face-centred cubic (FCC, an extra atom at the centre of each face; copper, aluminium, gold), hexagonal close-packed, and the diamond structure (carbon, silicon, germanium).</p>
<p>Count atoms per cell carefully, because atoms on corners and faces are shared. Each of the 8 corners is shared by 8 cells, so contributes $\frac18$; each of the 6 faces is shared by 2 cells. FCC: $8\times\frac18+6\times\frac12=4$ atoms. BCC: $8\times\frac18+1=2$. Check against copper, FCC with cube edge $a=0.3615$ nm: density $=\frac{4\times63.55\text{ u}}{a^3}=\frac{4\times63.55\times1.66\times10^{-27}}{(3.615\times10^{-10})^3}=8930$ kg/m³. The measured value is 8960. A lattice model reproduces a bulk property from atomic data.</p>

<h3>2. Seeing the lattice: Bragg's law</h3>
<p>Atomic spacings are about 0.1–0.5 nm, so you need waves of similar wavelength: X-rays, or electrons and neutrons (via their de Broglie wavelength). Think of the crystal as stacks of parallel atomic planes a distance $d$ apart. A wave reflecting from the second plane travels an extra $2d\sin\theta$ compared with one reflecting from the first, where $\theta$ is the angle to the planes. The reflections reinforce only when that extra path is a whole number of wavelengths:</p>
$$2d\sin\theta=n\lambda.$$
<p>For rock salt, $d=0.282$ nm, and copper X-rays with $\lambda=0.154$ nm, the first reflection is at $\sin\theta=\frac{0.154}{0.564}=0.273$, $\theta=15.8°$. Measuring the angles of many reflections reveals the lattice; their intensities reveal where the atoms sit inside the cell. That is how the structures of salt, DNA and tens of thousands of proteins were solved. Real crystals also contain defects (vacancies, dislocations, grain boundaries), which control strength, diffusion and conductivity.</p>

<h3>3. Waves in a periodic lattice</h3>
<p>Any wave travelling through a crystal (an electron, a vibration) is described by a wavevector $k=\frac{2\pi}{\lambda}$. In a lattice of spacing $a$, the wave is only ever sampled at the atoms, and a wave with $k$ and one with $k+\frac{2\pi}{a}$ take identical values at every atom ($e^{i(k+2\pi/a)na}=e^{ikna}$ because $e^{2\pi in}=1$). So all distinct waves fit in the range $-\frac\pi a&lt;k\le\frac\pi a$, called the <b>Brillouin zone</b>. In three dimensions, the set of these special wavevectors forms the <b>reciprocal lattice</b>, and a diffraction pattern is literally a picture of it. <b>Bloch's theorem</b> states that an electron in a periodic potential has a wavefunction $\psi=e^{ikx}u(x)$, where $u$ repeats with the lattice: a plane wave modulated by a periodic pattern.</p>

<h3>4. Phonons: the crystal's vibrations</h3>
<p>Model a row of atoms of mass $m$ joined by springs of stiffness $K$. Newton's law for atom $n$ is $m\ddot u_n=K(u_{n+1}-2u_n+u_{n-1})$. Try a wave $u_n=e^{i(kna-\omega t)}$; substituting gives $m\omega^2=2K(1-\cos ka)=4K\sin^2\frac{ka}2$, so</p>
$$\omega=2\sqrt{\frac Km}\left|\sin\frac{ka}{2}\right|.$$
<p>At long wavelengths (small $k$), $\sin\frac{ka}2\approx\frac{ka}2$, so $\omega\approx a\sqrt{K/m}\,k$: frequency proportional to wavenumber, a sound wave with speed $a\sqrt{K/m}$. At the zone edge $k=\frac\pi a$, neighbouring atoms move in opposite directions and the frequency reaches its maximum. Quantum mechanics makes each vibrational mode a harmonic oscillator with energy steps $\hbar\omega$; the quanta are <b>phonons</b>. At high temperature each atom has 3 directions × 2 quadratic terms of $\frac12k_BT$, giving a heat capacity of $3R=24.9$ J/mol·K (the Dulong–Petit law, true for most solids at room temperature). At low temperature only long-wavelength phonons are excited, and the Debye model gives $C\propto T^3$. Phonons also carry heat in insulators; diamond's stiff bonds and light atoms make it the best thermal conductor known.</p>

<h3>5. Free electrons and the Fermi energy</h3>
<p>In a metal, each atom releases one or more outer electrons that roam the whole crystal. Treat them as a gas of free particles in a box. Because they are fermions, at most two (spin up and down) occupy each wave state. At zero temperature they fill the lowest states up to a maximum energy, the <b>Fermi energy</b>. Counting the states in a box (the number of wavevectors inside a sphere of radius $k_F$, times 2 for spin, per volume) gives $n=\frac{k_F^3}{3\pi^2}$, so</p>
$$E_F=\frac{\hbar^2}{2m}(3\pi^2n)^{2/3}.$$
<p>Copper has one free electron per atom, $n=8.5\times10^{28}$ m⁻³, giving $E_F=7.0$ eV. That is 270 times $k_BT$ at room temperature (a "Fermi temperature" of 82,000 K). The electrons at the top move at about $1.6\times10^6$ m/s even at absolute zero, forced there by Pauli exclusion. It also explains a 19th-century puzzle: classical physics predicted that electrons should add $\frac32R$ to a metal's heat capacity, but they add almost nothing. Only electrons within about $k_BT$ of the Fermi energy can be excited (the rest have no empty states nearby), a fraction of about $\frac{k_BT}{E_F}\approx0.4\%$.</p>

<h3>6. Why bands and gaps appear</h3>
<p>Free electrons have $E=\frac{\hbar^2k^2}{2m}$ for every $k$. Now switch on the periodic pull of the ions. At $k=\pm\frac\pi a$ the electron wavelength is $2a$, exactly satisfying Bragg's condition, so a wave moving right is reflected left and vice versa. The two combine into standing waves. One standing wave piles its probability on the positive ions (lower energy); the other piles it between them (higher energy). Two different energies at the same $k$: a <b>band gap</b> opens, an energy range where no electron wave can propagate. The allowed ranges are the <b>bands</b>.</p>
<p>Now count. A crystal of $N$ unit cells has exactly $N$ distinct $k$ values in each band, and each holds 2 spins, so <b>each band holds $2N$ electrons</b>, two per unit cell. This simple count decides everything:</p>
<ul><li><b>Odd number of valence electrons per cell</b> (sodium, copper: 1): the top band is half full. Electrons just below the top filled state have empty states right next to them, so a tiny electric field can shift them into motion: a <b>metal</b>.</li>
<li><b>Even number, with a gap above the last full band</b>: every state in the top occupied band is full. To move, electrons must jump the gap. If the gap is large (diamond, 5.5 eV), almost none do: an <b>insulator</b>. If it is small (silicon, 1.12 eV), a few do at room temperature: a <b>semiconductor</b>.</li>
<li><b>Even number but overlapping bands</b> (magnesium, calcium): electrons spill into the next band, and the result is a metal.</li></ul>
<p>The number of electrons thermally kicked across a gap goes roughly as $e^{-E_g/2k_BT}$. Diamond versus silicon: $e^{-(5.5-1.12)/(2\times0.0259)}=e^{-84.6}\approx10^{-37}$. That factor, not any difference in the atoms' chemistry, is why one is an insulator and the other a semiconductor. Visible photons (1.8–3.1 eV) cannot bridge diamond's gap, so they pass through it: transparent. They easily exceed silicon's gap, so they are absorbed: opaque and grey.</p>

<h3>7. Resistance: why metals and semiconductors respond oppositely to heat</h3>
<p>In a perfect, motionless lattice, Bloch waves travel without scattering: a perfect crystal at absolute zero would have no resistance from the lattice. Resistance comes from things that break the periodicity: vibrating atoms (phonons) and defects. In the simple Drude picture, conductivity is $\sigma=\frac{ne^2\tau}{m}$, where $\tau$ is the average time between scattering events. For copper, $\sigma=5.96\times10^7$ S/m gives $\tau=\frac{\sigma m}{ne^2}=2.5\times10^{-14}$ s; at the Fermi speed, electrons travel about 40 nm, over a hundred atomic spacings, between collisions. Heating a metal adds phonons, shortening $\tau$, while $n$ stays fixed, so resistance rises. Heating a semiconductor shortens $\tau$ too, but it multiplies $n$ exponentially by exciting electrons across the gap, which wins: resistance falls.</p>

<h3>8. Magnetism and superconductivity</h3>
<p>Every material is weakly <b>diamagnetic</b> (repelled by a field). Atoms with unpaired electrons are <b>paramagnetic</b> (their spins align with an applied field). In <b>ferromagnets</b> like iron, a quantum effect called the <b>exchange interaction</b> (a consequence of Pauli exclusion and electron repulsion, far stronger than magnetic forces between spins) makes neighbouring spins align spontaneously. Above the <b>Curie temperature</b> (1043 K for iron) thermal agitation wins and the order is lost, like the Ising model's phase transition. Below it, the material splits into <b>domains</b>, each fully magnetised, and magnetising a piece of iron means growing the domains that point the right way.</p>
<p>In some materials below a critical temperature, resistance drops to exactly zero and magnetic fields are expelled (the <b>Meissner effect</b>): <b>superconductivity</b>. In conventional superconductors (BCS theory), an electron slightly distorts the lattice, attracting a second electron; the pair (a <b>Cooper pair</b>) acts as a boson, and all pairs condense into one coherent quantum state that cannot scatter one electron at a time. Critical temperatures range from 1.2 K (aluminium) to 9.3 K (niobium, used in MRI magnets) to about 133 K for copper-oxide ceramics at ambient pressure, whose mechanism is still debated. Other emergent states include topological insulators, the quantum Hall effect and graphene's massless electrons. <b>Soft matter</b> (polymers, liquid crystals, colloids, membranes), where thermal energy competes with weak interactions, is the other large branch of the field.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: density of aluminium</b><p>Aluminium is FCC with $a=0.405$ nm and atomic mass 26.98 u. Predict its density.</p>
<p>4 atoms per cell: $\frac{4\times26.98\times1.66\times10^{-27}}{(4.05\times10^{-10})^3}=\frac{1.79\times10^{-25}}{6.64\times10^{-29}}=2700$ kg/m³. Measured: 2700. ✓</p></div>

<div class="ex"><b>Example 2: Fermi energy of sodium</b><p>Sodium has $n=2.65\times10^{28}$ free electrons per m³. Find $E_F$.</p>
<p>$(3\pi^2n)^{2/3}=(7.85\times10^{29})^{2/3}=8.51\times10^{19}$ m⁻². $E_F=\frac{(1.055\times10^{-34})^2}{2\times9.11\times10^{-31}}\times8.51\times10^{19}=5.2\times10^{-19}$ J $=3.2$ eV. Lower than copper's because the electrons are less dense; $E_F\propto n^{2/3}$.</p></div>

<div class="ex"><b>Example 3: a speed of sound</b><p>A chain has atoms of mass $4.7\times10^{-26}$ kg (silicon) spaced 0.235 nm, with bond stiffness 50 N/m. Estimate the speed of sound and the maximum phonon frequency.</p>
<p>$\sqrt{K/m}=\sqrt{50/4.7\times10^{-26}}=3.26\times10^{13}$ s⁻¹. Speed $=a\sqrt{K/m}=2.35\times10^{-10}\times3.26\times10^{13}=7.7$ km/s (measured in silicon: 6–9 km/s depending on direction). Maximum $\omega=2\sqrt{K/m}=6.5\times10^{13}$ rad/s, about 10 THz, in the infrared.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Counting every atom drawn in a unit cell.</b> Corner atoms count $\frac18$ and face atoms $\frac12$.</p>
<p><b>Thinking resistance comes from electrons bumping into ions.</b> A perfect periodic lattice does not scatter Bloch waves; vibrations and defects do.</p>
<p><b>Saying metals conduct because they have more electrons.</b> Insulators have plenty of electrons; what matters is whether the top band is partly empty.</p>
<p><b>Confusing $k_BT$ with $E_F$.</b> In metals $E_F$ is hundreds of times larger, so only a thin shell of electrons participates thermally.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Derive Bragg's law from the path difference between two planes.</li>
<li>Why are wavevectors $k$ and $k+\frac{2\pi}a$ equivalent in a lattice?</li>
<li>Explain how Bragg reflection of electrons opens a band gap.</li>
<li>Why does each band hold two electrons per unit cell, and how does that decide metal versus insulator?</li>
<li>Why does a metal's resistance rise with temperature while a semiconductor's falls?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why is diamond transparent while silicon is opaque to visible light?</p><details><summary>Show solution</summary><p>Visible photons (1.8–3.1 eV) cannot bridge diamond's 5.5 eV gap, so they pass; they easily exceed silicon's 1.1 eV gap and are absorbed.</p></details></div>
<div class="prob"><p>How many atoms per unit cell are there in FCC and BCC?</p><details><summary>Show solution</summary><p>FCC: 8 corners × ⅛ + 6 faces × ½ = 4. BCC: 8 × ⅛ + 1 = 2.</p></details></div>
<div class="prob"><p>Why does a metal's resistance rise with temperature but a semiconductor's falls?</p><details><summary>Show solution</summary><p>Metals: more phonon scattering, fixed carrier number. Semiconductors: carrier number grows exponentially with $T$ across the gap, outweighing the extra scattering.</p></details></div>
<div class="prob"><p>X-rays of 0.154 nm reflect from planes 0.20 nm apart. At what angles do the first and second orders appear?</p><details><summary>Show solution</summary><p>$\sin\theta=\frac{n\lambda}{2d}$: $n=1$, 0.385, $\theta=22.6°$; $n=2$, 0.770, $\theta=50.4°$.</p></details></div>
<div class="prob"><p>If a metal had twice copper's electron density, what would its Fermi energy be?</p><details><summary>Show solution</summary><p>$E_F\propto n^{2/3}$: $7.0\times2^{2/3}=11.1$ eV.</p></details></div>
<div class="prob"><p>Estimate the molar heat capacity of copper at room temperature.</p><details><summary>Show solution</summary><p>Dulong–Petit: $3R=24.9$ J/mol·K (measured 24.4). The electrons add only about $\frac{k_BT}{E_F}$ of their classical share, negligible.</p></details></div>
<div class="prob"><p>Magnesium has 2 valence electrons per atom. A naive band count says it should be an insulator. Why is it a metal?</p><details><summary>Show solution</summary><p>Its bands overlap in energy: the second band dips below the top of the first, so electrons occupy both and neither is full.</p></details></div>
<div class="prob"><p>A semiconductor has a 0.67 eV gap (germanium). By roughly what factor does the number of thermally excited carriers change from 300 K to 350 K?</p><details><summary>Show solution</summary><p>Ratio $e^{-E_g/2k_B(1/350-1/300)}$: $\frac{E_g}{2k_B}=\frac{0.67}{2\times8.62\times10^{-5}}=3890$ K; $\frac1{300}-\frac1{350}=4.76\times10^{-4}$; factor $e^{1.85}\approx6.4$. (A $T^{3/2}$ prefactor raises it a little more.)</p></details></div>
</div>
''', ['d2-21', 'd2-12'])
