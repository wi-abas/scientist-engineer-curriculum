L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-22', 'Advanced', r'''
<p>Pass the light of a hydrogen lamp through a prism and you do not get a rainbow. You get four thin coloured lines: red at 656 nm, blue-green at 486 nm, and two violet lines at 434 and 410 nm, with darkness between them. A sodium street lamp gives a yellow pair near 589 nm; neon gives its own set of reds. Every element has a unique barcode of lines, which is how we know what the Sun and distant galaxies are made of. Why lines, and why those exact wavelengths? The answer is that electrons bound in atoms can only have certain energies, and a photon carries away exactly the difference between two of them. <b>Atomic and molecular physics</b> applies quantum mechanics to real atoms and molecules. It explains spectra, the periodic table and chemical bonds, and it is the physics behind lasers, atomic clocks, MRI and every spectroscopy technique in chemistry and biology.</p>

<h2>Core ideas</h2>

<h3>1. Hydrogen's energy levels</h3>
<p>Solving the Schrödinger equation for an electron attracted to a proton by the Coulomb force gives a ladder of allowed energies, labelled by a whole number $n$.</p>
<p>The formula is</p>
$$E_n=-\frac{13.6\text{ eV}}{n^2},\qquad n=1,2,3,\dots$$
<p>So $E_1=-13.6$ eV, $E_2=-3.40$ eV, $E_3=-1.51$ eV, crowding up toward 0 eV, where the electron is no longer bound. The energies are negative because energy must be added to pull the electron away. The ground state value can be estimated from the uncertainty principle (squeezing the electron costs kinetic energy, letting it approach the proton saves potential energy; the best balance is at 0.053 nm and $-13.6$ eV), and the exact solution confirms it. The $\frac1{n^2}$ pattern comes from fitting more and more nodes into a wave bound by a $\frac1r$ potential.</p>
<p>When the electron drops from level $n_i$ to $n_f$, the atom emits one photon carrying the difference:</p>
$$E_\gamma=13.6\left(\frac1{n_f^2}-\frac1{n_i^2}\right)\text{ eV},\qquad\lambda=\frac{1240\text{ nm·eV}}{E_\gamma}.$$
<p>For $3\to2$: $13.6\left(\frac14-\frac19\right)=1.89$ eV, so $\lambda=656$ nm, the red H-alpha line. $4\to2$ gives 2.55 eV, 486 nm; $5\to2$ gives 434 nm. All drops to $n=2$ form the visible <b>Balmer series</b>. Drops to $n=1$ (the <b>Lyman series</b>) are ten times more energetic: $2\to1$ releases 10.2 eV, ultraviolet at 122 nm. Absorption is the reverse: a hydrogen atom in its ground state absorbs only photons of exactly 10.2 eV, 12.1 eV and so on, or anything above 13.6 eV, which ionises it.</p>

<h3>2. Four quantum numbers label every state</h3>
<p>In three dimensions the wavefunction has three independent ways to oscillate (radial, and two angular directions), so it needs three quantum numbers, plus one for spin:</p>
<ul><li>$n=1,2,3,\dots$: principal. Sets the energy and size.</li>
<li>$\ell=0,1,\dots,n-1$: orbital angular momentum. Named s, p, d, f for $\ell=0,1,2,3$. The wavefunction has $n-\ell-1$ radial nodes, which can't be negative, so $\ell&lt;n$.</li>
<li>$m_\ell=-\ell,\dots,+\ell$: orientation of the angular momentum, $2\ell+1$ choices.</li>
<li>$m_s=\pm\frac12$: spin up or down.</li></ul>
<p>Count the states for $n=2$: $\ell=0$ gives 1 orbital, $\ell=1$ gives 3, total 4 orbitals, each holding two spins: 8 states. In general level $n$ holds $2n^2$: 2, 8, 18, 32. These numbers reappear in the lengths of the rows of the periodic table.</p>
<p>Not every jump happens. A photon carries one unit of angular momentum, so in the usual (electric dipole) transitions $\ell$ must change by exactly one: $\Delta\ell=\pm1$. A 2s electron in hydrogen cannot drop to 1s by emitting one photon, which is why the 2s state lives about a tenth of a second instead of the usual nanoseconds. Such <b>selection rules</b> decide which lines appear in every spectrum.</p>

<h3>3. Many-electron atoms and the periodic table</h3>
<p>With more than one electron, electron–electron repulsion makes exact solutions impossible, but a simple picture works well. Each electron moves in the average field of the nucleus plus the other electrons. Inner electrons <b>screen</b> the nucleus, so an outer electron feels an <b>effective nuclear charge</b> $Z_{\text{eff}}$ smaller than the true charge $Z$. Its energy is then roughly $-13.6\frac{Z_{\text{eff}}^2}{n^2}$ eV.</p>
<p>Test it on lithium ($Z=3$): two 1s electrons and one 2s. Its measured ionisation energy is 5.39 eV. Setting $13.6\frac{Z_{\text{eff}}^2}{4}=5.39$ gives $Z_{\text{eff}}=1.26$: the two inner electrons cancel most, but not all, of two units of nuclear charge, because the 2s electron spends some time inside them.</p>
<p>That penetration also explains why, unlike in hydrogen, 2s lies below 2p: s orbitals have more probability near the nucleus, see more of its charge, and are bound more tightly. Filling orbitals in order of energy (the <b>Aufbau</b> principle), two electrons per orbital with opposite spins (<b>Pauli</b>), and spreading out with parallel spins across orbitals of equal energy (<b>Hund's rule</b>, because parallel spins keep electrons apart and reduce repulsion) builds the periodic table. Carbon is 1s² 2s² 2p², nitrogen 1s² 2s² 2p³ with three unpaired electrons. Elements with the same outer configuration behave alike chemically, which is why the table has columns.</p>

<h3>4. Fine detail: spin–orbit, hyperfine and Zeeman splitting</h3>
<p>Look closely and many lines are doublets. From the electron's point of view, the nucleus circles it, creating a magnetic field that interacts with the electron's spin: <b>spin–orbit coupling</b>. It splits sodium's 589 nm line into two lines 0.6 nm apart (the D lines). The nucleus has a spin too, and its tiny magnetic interaction with the electron gives <b>hyperfine structure</b>. In hydrogen's ground state, flipping the electron spin relative to the proton's changes the energy by only $5.9\times10^{-6}$ eV, emitting a 21 cm radio wave at 1420 MHz. Radio astronomers map our galaxy's hydrogen with it. The hyperfine transition of caesium-133 is defined to be exactly 9,192,631,770 Hz: that is the definition of the second.</p>
<p>An external magnetic field $B$ shifts levels by about $\mu_BB$ per unit of $m$, with $\mu_B=5.79\times10^{-5}$ eV/T, splitting lines into several (the <b>Zeeman effect</b>). Astronomers measure sunspot magnetic fields this way, and the same physics applied to nuclear spins is NMR.</p>

<h3>5. Molecules: freeze the nuclei, solve the electrons</h3>
<p>A proton is 1836 times heavier than an electron, so electrons adjust almost instantly to wherever the nuclei are. The <b>Born–Oppenheimer approximation</b> exploits this: fix the nuclei at some separation, solve for the electrons' energy, repeat for many separations. The result, energy versus nuclear positions, is the <b>potential energy surface</b>; for a diatomic molecule it is a single curve with a well whose bottom is the bond length and whose depth is the bond energy. The nuclei then vibrate and rotate on this curve.</p>
<p>Why do bonds form? Bring two hydrogen atoms together. Each electron's wavefunction can be the sum or the difference of the two atomic 1s orbitals. The sum (a <b>bonding</b> orbital) piles up electron density between the nuclei, where it attracts both of them, lowering the energy. The difference (an <b>antibonding</b> orbital) has a node between the nuclei and raises the energy. Two electrons in the bonding orbital make H₂. Define <b>bond order</b> $=\frac12$(bonding electrons − antibonding electrons). H₂: $\frac12(2-0)=1$. He₂ would have two bonding and two antibonding electrons, bond order 0, which is why it does not exist. In O₂ the last two electrons occupy two separate antibonding orbitals of equal energy with parallel spins (Hund's rule again): bond order $\frac12(8-4)=2$ and two unpaired electrons, which is why liquid oxygen sticks to a magnet.</p>

<h3>6. Molecular energy ladders and their spectra</h3>
<p>A molecule stores energy in three main ways, on very different scales.</p>
<p><b>Vibration.</b> Near the bottom of the well the bond acts as a spring of stiffness $k$, and the two nuclei oscillate with reduced mass $\mu=\frac{m_1m_2}{m_1+m_2}$ at $\omega=\sqrt{k/\mu}$, with quantum levels spaced by $\hbar\omega$. For HCl, $k=516$ N/m and $\mu=\frac{1\times35}{36}$ u $=1.61\times10^{-27}$ kg give $\omega=5.65\times10^{14}$ rad/s, about 3000 cm⁻¹ (measured: 2886). Vibrations are excited by infrared light.</p>
<p><b>Rotation.</b> A rotating molecule has energies $E_J=BJ(J+1)$ with $J=0,1,2,\dots$ and $B=\frac{\hbar^2}{2I}$, $I$ being the moment of inertia. Transitions $J\to J+1$ absorb $2B(J+1)$, giving evenly spaced lines in the microwave region; measuring the spacing gives $I$, hence the bond length.</p>
<table><tr><th>Motion</th><th>Energy scale</th><th>Region</th><th>Technique</th></tr>
<tr><td>Electronic</td><td>~1–10 eV</td><td>UV–visible</td><td>UV-Vis absorption, fluorescence</td></tr>
<tr><td>Vibrational</td><td>~0.1 eV</td><td>infrared</td><td>IR, Raman</td></tr>
<tr><td>Rotational</td><td>~0.001 eV</td><td>microwave</td><td>microwave spectroscopy</td></tr>
<tr><td>Nuclear spin in a field</td><td>~$10^{-7}$ eV</td><td>radio</td><td>NMR, MRI</td></tr></table>
<p>Each rung is about a hundred times smaller than the one above, because heavier things (nuclei rather than electrons, whole molecules rather than bonds) have more closely spaced quantum levels.</p>

<h3>7. Fluorescence, FRET and lasers</h3>
<p>A molecule that absorbs a visible photon first sheds a little energy as vibration, then emits a photon of slightly lower energy (longer wavelength). This <b>Stokes shift</b> lets microscopes filter out the excitation light and see only the glow of fluorescent dyes and proteins such as GFP. If a second dye is nearby, the excited one can hand its energy across without emitting (FRET, Förster resonance energy transfer), with efficiency $\frac{1}{1+(r/R_0)^6}$, where $R_0$ is typically about 5 nm. The sixth power makes it a sensitive <b>molecular ruler</b> for distances of 2–10 nm.</p>
<p>A <b>laser</b> uses stimulated emission: a photon passing an excited atom can trigger it to emit an identical photon, in phase and in the same direction. To get net amplification you need more atoms in the upper level than the lower (<b>population inversion</b>). Heating cannot do it: the Boltzmann factor always favours the lower level, and even at infinite temperature the populations only equalise. So lasers pump energy in through extra levels (three- or four-level schemes) to build the inversion. Lasers can also cool atoms: tuned slightly below a transition, they push hardest on atoms moving toward them, slowing gases to microkelvin temperatures. That makes possible atomic clocks that would lose less than a second over the age of the universe, and Bose–Einstein condensates.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the shortest hydrogen wavelength</b><p>What is the shortest wavelength hydrogen can emit in the Balmer series, and in the Lyman series?</p>
<p>The largest drop into $n=2$ starts from $n=\infty$: $E=\frac{13.6}{4}=3.40$ eV, $\lambda=365$ nm (near ultraviolet). Into $n=1$: 13.6 eV, $\lambda=91.2$ nm. Any photon shorter than 91.2 nm can ionise ground-state hydrogen, which is why interstellar hydrogen blocks such light.</p></div>

<div class="ex"><b>Example 2: effective charge of sodium's outer electron</b><p>Sodium's 3s electron has ionisation energy 5.14 eV. Estimate $Z_{\text{eff}}$.</p>
<p>$13.6\frac{Z_{\text{eff}}^2}{9}=5.14$ gives $Z_{\text{eff}}^2=3.40$, $Z_{\text{eff}}=1.84$. Ten inner electrons screen 11 protons down to an effective charge under 2. That weakly held electron is why sodium gives it up so readily and is so reactive.</p></div>

<div class="ex"><b>Example 3: a FRET measurement</b><p>A donor–acceptor pair with $R_0=5$ nm shows 12% transfer efficiency. How far apart are the dyes?</p>
<p>$\frac{1}{1+(r/5)^6}=0.12$ gives $(r/5)^6=7.33$, so $\frac{r}{5}=7.33^{1/6}=1.39$ and $r\approx7.0$ nm. A 10% change in distance near $R_0$ changes efficiency by about 15 percentage points: very sensitive.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Using $n_i$ and $n_f$ the wrong way round.</b> Emitted photon energy is positive: $13.6\left(\frac1{n_f^2}-\frac1{n_i^2}\right)$ with $n_f&lt;n_i$.</p>
<p><b>Applying $-13.6/n^2$ to many-electron atoms without screening.</b> Use $Z_{\text{eff}}$, and remember that s and p levels split.</p>
<p><b>Thinking orbitals are orbits.</b> They are standing-wave probability distributions; $\ell=0$ states have zero angular momentum and no "orbit" at all.</p>
<p><b>Counting all molecular electrons in the bond order.</b> Use the valence molecular orbitals; core electrons cancel out.</p>
<p><b>Expecting heat to make a laser.</b> Thermal populations never invert.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a hot gas emit sharp lines rather than a continuous rainbow?</li>
<li>Show that level $n$ of hydrogen holds $2n^2$ electrons.</li>
<li>Why does 2s lie below 2p in lithium but not in hydrogen?</li>
<li>Explain bonding and antibonding orbitals in terms of where electron density sits.</li>
<li>Why are rotational energy spacings so much smaller than electronic ones?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find the wavelength of the hydrogen $n=3\to2$ transition.</p><details><summary>Show solution</summary><p>$13.6(\frac14-\frac19)=1.89$ eV; $1240/1.89=656$ nm.</p></details></div>
<div class="prob"><p>What is the ionisation energy of hydrogen from its ground state, and from $n=2$?</p><details><summary>Show solution</summary><p>13.6 eV and 3.4 eV.</p></details></div>
<div class="prob"><p>Write the electron configuration of nitrogen and explain its three unpaired electrons.</p><details><summary>Show solution</summary><p>1s² 2s² 2p³. Hund's rule puts one electron in each of the three 2p orbitals with parallel spins, which keeps them apart and lowers their repulsion.</p></details></div>
<div class="prob"><p>Find the bond order of O₂ (8 bonding, 4 antibonding valence electrons) and of O₂⁺.</p><details><summary>Show solution</summary><p>O₂: $(8-4)/2=2$. O₂⁺ loses an antibonding electron: $(8-3)/2=2.5$, a stronger, shorter bond.</p></details></div>
<div class="prob"><p>How many states (including spin) are in the $n=3$ level of hydrogen? List the orbitals.</p><details><summary>Show solution</summary><p>3s (1), 3p (3), 3d (5): 9 orbitals, 18 states.</p></details></div>
<div class="prob"><p>Can a hydrogen atom in the ground state absorb a 11.0 eV photon? A 15 eV photon?</p><details><summary>Show solution</summary><p>11.0 eV matches no level difference (10.2 and 12.1 eV are the nearest), so no. 15 eV exceeds 13.6 eV: it ionises the atom, and the electron leaves with 1.4 eV of kinetic energy.</p></details></div>
<div class="prob"><p>If HCl's hydrogen is replaced by deuterium (mass 2 u), how does the vibration frequency change? (Same spring constant.)</p><details><summary>Show solution</summary><p>$\mu$ changes from $\frac{35}{36}$ u to $\frac{70}{37}$ u, a factor 1.95. $\omega\propto\frac1{\sqrt\mu}$, so the frequency falls by $\sqrt{1.95}=1.40$: from about 2890 to 2070 cm⁻¹. Isotope shifts confirm vibrational assignments.</p></details></div>
<div class="prob"><p>An electron spin in a 0.35 T field (an ESR spectrometer): estimate the energy splitting $2\mu_BB$ and the frequency of radiation that flips it.</p><details><summary>Show solution</summary><p>$2\times5.79\times10^{-5}\times0.35=4.05\times10^{-5}$ eV. $f=\frac{E}{h}=\frac{4.05\times10^{-5}\times1.6\times10^{-19}}{6.63\times10^{-34}}\approx9.8$ GHz, microwave (X-band ESR).</p></details></div>
</div>
''', ['d2-21'])
