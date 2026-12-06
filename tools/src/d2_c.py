import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d2-21', 'Advanced', r'''
<p>Quantum mechanics is the theory of matter and light at small scales. It explains why atoms are stable, why chemistry works, how lasers, transistors and MRI function, and it's the basis of quantum chemistry and quantum computing. It's strange, but it's the most precisely tested theory in science. This lesson builds it from the ground up.</p>

<h2>Prerequisites</h2>
<p>Complex numbers ($e^{i\theta}$), waves and standing waves, linear algebra (eigenvalues, inner products), and basic probability. You don't need to have studied it before.</p>

<h2>Why classical physics failed</h2>
<ul><li><b>Blackbody radiation:</b> classical theory predicted infinite UV energy. Planck (1900) fixed it by assuming energy comes in packets $E=hf$.</li>
<li><b>Photoelectric effect:</b> light below a threshold frequency ejects no electrons however bright it is. Einstein: light is made of photons, each with $E=hf$.</li>
<li><b>Atomic spectra:</b> atoms emit only specific wavelengths, and classical orbiting electrons should radiate and spiral into the nucleus in ~$10^{-11}$ s.</li>
<li><b>Electron diffraction:</b> electrons fired through a crystal or double slit make interference patterns, like waves.</li></ul>
<p>De Broglie's idea: every particle has a wavelength $\lambda=h/p$. For a baseball it's ~$10^{-34}$ m (unobservable); for an electron at 100 eV it's 0.12 nm, the size of atoms. That's why quantum effects dominate at atomic scales.</p>

<h2>The postulates, plainly</h2>
<h3>1. The state is a wavefunction</h3>
<p>A particle's state is a complex function $\psi(x,t)$. It isn't a physical wave in space; it's a <b>probability amplitude</b>. The <b>Born rule</b>: the probability of finding the particle between $x$ and $x+dx$ is $|\psi(x)|^2dx$, so $\int|\psi|^2dx=1$.</p>
<p>Amplitudes, not probabilities, add. That's the source of interference: in the double slit, $\psi=\psi_1+\psi_2$ and $|\psi_1+\psi_2|^2=|\psi_1|^2+|\psi_2|^2+2\text{Re}(\psi_1^*\psi_2)$. The cross term makes fringes, even when electrons go through one at a time. If you measure which slit each goes through, the cross term disappears and so do the fringes.</p>

<h3>2. Evolution: the Schrödinger equation</h3>
$$i\hbar\frac{\partial\psi}{\partial t}=\hat H\psi,\qquad\hat H=-\frac{\hbar^2}{2m}\nabla^2+V(\mathbf r)$$
<p>The Hamiltonian $\hat H$ is the energy operator: kinetic (the $\nabla^2$ term, which measures how curved, i.e. how "wiggly", $\psi$ is) plus potential. Where does it come from? Plug a free wave $e^{i(kx-\omega t)}$ into $E=\frac{p^2}{2m}$ with $E=\hbar\omega$ and $p=\hbar k$: you get exactly this equation. It's deterministic and linear: $\psi$ evolves smoothly.</p>
<p>For states of definite energy, $\psi(x,t)=\phi(x)e^{-iEt/\hbar}$ and we get the <b>time-independent</b> equation $\hat H\phi=E\phi$: an eigenvalue problem. The allowed energies are the eigenvalues.</p>

<h3>3. Observables are operators</h3>
<p>Each measurable quantity corresponds to a (Hermitian) operator: position $\hat x$, momentum $\hat p=-i\hbar\frac{\partial}{\partial x}$, energy $\hat H$. The possible results of a measurement are the operator's eigenvalues, which are real because the operator is Hermitian.</p>

<h3>4. Measurement</h3>
<p>Write the state in the operator's eigenbasis: $\psi=\sum c_n\phi_n$. A measurement gives $a_n$ with probability $|c_n|^2$, and afterwards the state is $\phi_n$ ("collapse"). The expected value is $\langle A\rangle=\int\psi^*\hat A\psi\,dx$. What measurement "really" is remains debated (interpretations: Copenhagen, many-worlds, decoherence-based views), but the predictions are unambiguous.</p>

<h2>Solved systems</h2>
<h3>Particle in a box</h3>
<p>$V=0$ inside $[0,L]$, infinite walls. $\psi$ must vanish at the walls, so only standing waves fit: $\phi_n=\sqrt{2/L}\sin(n\pi x/L)$ and</p>
$$E_n=\frac{n^2h^2}{8mL^2},\quad n=1,2,3,\dots$$
<p>Confinement causes quantisation. The ground state energy isn't zero. Smaller boxes mean bigger gaps: this is why quantum dots of different sizes glow in different colours.</p>
<div class="viz" data-viz="pbox"></div>

<h3>Harmonic oscillator</h3>
<p>$V=\frac12m\omega^2x^2$ gives $E_n=\hbar\omega(n+\frac12)$: evenly spaced levels. Models molecular vibrations (IR spectroscopy), phonons, and each mode of the electromagnetic field (photons).</p>

<h3>Tunnelling</h3>
<p>A particle can cross a barrier higher than its energy: inside the barrier $\psi$ decays exponentially rather than vanishing, so if the barrier is thin some amplitude leaks through. Probability $\sim e^{-2\kappa d}$ with $\kappa=\sqrt{2m(V-E)}/\hbar$. Explains alpha decay, fusion in the Sun, scanning tunnelling microscopes, flash memory, and enzyme-catalysed proton transfer.</p>

<h3>The hydrogen atom</h3>
<p>The Coulomb potential gives $E_n=-\frac{13.6\text{ eV}}{n^2}$ and orbitals labelled by quantum numbers $n,\ell,m$ plus spin. Transitions between levels emit photons at precise wavelengths. Covered in the next lesson; it's the foundation of chemistry.</p>

<h2>Uncertainty</h2>
<p>$\Delta x\,\Delta p\ge\frac{\hbar}{2}$. It's not about clumsy measurement: a wavefunction localised in position must be built from many wavelengths (momenta), the same Fourier fact that a short pulse has a broad spectrum. It sets the size of atoms: squeezing an electron closer to the nucleus raises its kinetic energy, and the balance with Coulomb attraction gives a radius of ~0.05 nm.</p>

<h2>Spin and the bra–ket notation</h2>
<p>Particles carry intrinsic angular momentum, <b>spin</b>. An electron's spin measured along any axis gives only $\pm\hbar/2$. A spin is a two-state system: $|\psi\rangle=\alpha|{\uparrow}\rangle+\beta|{\downarrow}\rangle$ with $|\alpha|^2+|\beta|^2=1$. Dirac's notation: kets $|\psi\rangle$ are vectors, bras $\langle\phi|$ are their conjugate transposes, $\langle\phi|\psi\rangle$ is the inner product. Quantum mechanics is linear algebra on complex vector spaces. A two-state system is exactly a <b>qubit</b>.</p>
<p>Spin is what NMR and MRI measure: proton spins in a magnetic field split into two energy levels, and radio waves at the matching frequency flip them.</p>

<h2>Many particles: entanglement and exclusion</h2>
<p>Two particles share one wavefunction. Some states can't be split into "particle A's state × particle B's state": they're <b>entangled</b>, e.g. $\frac1{\sqrt2}(|{\uparrow\downarrow}\rangle-|{\downarrow\uparrow}\rangle)$. Measuring one instantly fixes the correlation with the other, even far apart (without allowing faster-than-light signalling). Bell-test experiments (Nobel 2022) confirmed no local hidden-variable theory can explain these correlations.</p>
<p>Identical fermions have antisymmetric wavefunctions, so two can't share a state: the <b>Pauli exclusion principle</b>, which builds the periodic table.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>An electron in a 1 nm box: energy of the photon emitted when it drops from $n=2$ to $n=1$?</p>
<p>$E_1=\frac{h^2}{8mL^2}=\frac{(6.63\times10^{-34})^2}{8(9.11\times10^{-31})(10^{-18})}=6.0\times10^{-20}$ J $=0.376$ eV. $E_2-E_1=3E_1=1.13$ eV, so $\lambda=1240/1.13\approx1100$ nm (near infrared). Halve the box and the photon energy quadruples. That's the principle of quantum-dot colour tuning.</p></div>

<h2>Common misconceptions</h2>
<div class="callout warn"><p>"The electron is a tiny ball orbiting the nucleus": no, it's described by a probability cloud. "Uncertainty is measurement disturbance": it's a property of the state itself. "Observation requires a conscious observer": any interaction that records information (decoherence) does it. "Entanglement allows faster-than-light messages": it doesn't.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>De Broglie wavelength of an electron with kinetic energy 50 eV?</p><details><summary>Show solution</summary><p>$p=\sqrt{2mE}=\sqrt{2\times9.11\times10^{-31}\times8\times10^{-18}}=3.82\times10^{-24}$; $\lambda=h/p=0.17$ nm.</p></details></div>
<div class="prob"><p>A state is $\psi=\frac{1}{\sqrt3}\phi_1+\sqrt{\frac23}\phi_2$ in a box. Probability of measuring $E_2$? Expected energy?</p><details><summary>Show solution</summary><p>2/3. $\langle E\rangle=\frac13E_1+\frac23(4E_1)=3E_1$.</p></details></div>
<div class="prob"><p>Show that $\phi_n=\sin(n\pi x/L)$ satisfies $-\frac{\hbar^2}{2m}\phi''=E\phi$ and find $E$.</p><details><summary>Show solution</summary><p>$\phi''=-(n\pi/L)^2\phi$, so $E=\frac{\hbar^2n^2\pi^2}{2mL^2}=\frac{n^2h^2}{8mL^2}$.</p></details></div>
<div class="prob"><p>An electron is confined to 0.1 nm (an atom). Estimate the minimum momentum spread and kinetic energy.</p><details><summary>Show solution</summary><p>$\Delta p\gtrsim\hbar/2\Delta x=5.3\times10^{-25}$; $E\sim\frac{(\Delta p)^2}{2m}\approx1$ eV (order of magnitude; atoms' energies are a few eV, consistent).</p></details></div>
<div class="prob"><p>A qubit is in $\frac{1}{\sqrt2}(|0\rangle+i|1\rangle)$. Probabilities of measuring 0 and 1?</p><details><summary>Show solution</summary><p>$|1/\sqrt2|^2=\frac12$ and $|i/\sqrt2|^2=\frac12$. The phase $i$ doesn't change these probabilities but does affect interference in later operations.</p></details></div>
</div>
''', ['d1-8', 'd1-20', 'd2-9', 'd1-33'])

add('d2-22', 'Advanced', r'''
<p>Atomic and molecular physics applies quantum mechanics to real atoms and molecules: it explains spectra, chemical bonds, the periodic table, lasers, atomic clocks and every spectroscopy technique used in chemistry and biology.</p>
<h2>Core ideas</h2>
<h3>The hydrogen atom</h3>
<p>Solving the Schrödinger equation with the Coulomb potential gives energies $E_n=-\frac{13.6\text{ eV}}{n^2}$ and wavefunctions labelled by quantum numbers:</p>
<ul><li>$n=1,2,3,\dots$: principal (energy, size).</li>
<li>$\ell=0,\dots,n-1$: orbital angular momentum (s, p, d, f shapes).</li>
<li>$m_\ell=-\ell,\dots,\ell$: orientation.</li>
<li>$m_s=\pm\frac12$: spin.</li></ul>
<p>A transition from $n_i$ to $n_f$ emits a photon of energy $13.6\left(\frac1{n_f^2}-\frac1{n_i^2}\right)$ eV. Transitions to $n=2$ give the visible Balmer lines (656 nm red H-alpha). Selection rules ($\Delta\ell=\pm1$) say which transitions are allowed.</p>
<h3>Many-electron atoms</h3>
<p>Electron–electron repulsion means no exact solution, but the picture of orbitals filled in order of energy (Aufbau), at most two electrons each (Pauli), spread out with parallel spins where possible (Hund), explains the periodic table. Inner electrons screen the nucleus, so outer electrons feel an effective charge $Z_{\text{eff}}$. Chemical behaviour is set by valence electrons.</p>
<h3>Fine details</h3>
<p>Spin–orbit coupling splits lines (fine structure, the sodium D doublet); nuclear spin gives hyperfine structure (the 21 cm hydrogen line used by radio astronomers; the caesium hyperfine transition defines the second). Magnetic fields split levels (Zeeman effect), the principle of NMR and ESR.</p>
<h3>Molecules</h3>
<p>The Born–Oppenheimer approximation: nuclei are ~2000× heavier than electrons, so solve for electrons with nuclei fixed. The resulting energy versus nuclear positions is the <b>potential energy surface</b> on which chemistry happens.</p>
<p>Bonds form when atomic orbitals combine into bonding molecular orbitals (lower energy, electron density between nuclei) and antibonding ones. Bond order $=\frac12$(bonding − antibonding electrons). Molecular orbital theory explains why O₂ is magnetic (two unpaired electrons) and why He₂ doesn't exist.</p>
<h3>Molecular energy levels and spectroscopy</h3>
<table><tr><th>Motion</th><th>Energy scale</th><th>Region</th><th>Technique</th></tr>
<tr><td>Electronic</td><td>~1–10 eV</td><td>UV–visible</td><td>UV-Vis absorption, fluorescence</td></tr>
<tr><td>Vibrational</td><td>~0.1 eV</td><td>infrared</td><td>IR, Raman</td></tr>
<tr><td>Rotational</td><td>~0.001 eV</td><td>microwave</td><td>microwave spectroscopy</td></tr>
<tr><td>Nuclear spin in a field</td><td>~$10^{-7}$ eV</td><td>radio</td><td>NMR, MRI</td></tr></table>
<p>Fluorescence: a molecule absorbs, relaxes slightly, then emits at a longer wavelength (Stokes shift). Fluorescent proteins like GFP and dyes power modern cell biology. FRET between two dyes measures distances of 2–10 nm, a "molecular ruler".</p>
<h3>Lasers and cooling</h3>
<p>Lasers need population inversion and stimulated emission. Laser cooling slows atoms to microkelvin temperatures, enabling atomic clocks accurate to 1 second in billions of years and Bose–Einstein condensates.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Wavelength of the hydrogen $n=3\to2$ transition?</p><details><summary>Show solution</summary><p>$13.6(\frac14-\frac19)=1.89$ eV; $1240/1.89=656$ nm.</p></details></div>
<div class="prob"><p>Ionisation energy of hydrogen from its ground state?</p><details><summary>Show solution</summary><p>13.6 eV.</p></details></div>
<div class="prob"><p>Write the electron configuration of nitrogen and explain its 3 unpaired electrons.</p><details><summary>Show solution</summary><p>1s² 2s² 2p³. Hund's rule puts one electron in each of the three 2p orbitals with parallel spins.</p></details></div>
<div class="prob"><p>Bond order of O₂ (8 bonding, 4 antibonding valence electrons)?</p><details><summary>Show solution</summary><p>$(8-4)/2=2$, a double bond.</p></details></div>
</div>
''', ['d2-21'])

add('d2-23', 'Core', r'''
<p>Nuclear physics studies the atomic nucleus: what holds it together, why some nuclei decay, and how to release the enormous energy stored there. It underlies nuclear power, nuclear medicine (PET, radiotherapy, radioactive tracers), radiocarbon dating and the energy of the stars.</p>
<h2>Core ideas</h2>
<h3>The nucleus</h3>
<p>Protons ($Z$) and neutrons ($N$), together nucleons ($A=Z+N$), packed into ~$10^{-15}$ m (femtometres): radius $R\approx1.2A^{1/3}$ fm. Isotopes share $Z$ but differ in $N$. The <b>strong nuclear force</b> binds nucleons, overpowering proton repulsion, but only at very short range (~2 fm).</p>
<h3>Binding energy</h3>
<p>A nucleus weighs less than its separate nucleons. The mass defect times $c^2$ is the binding energy. Binding energy per nucleon peaks near iron-56 (~8.8 MeV). So splitting heavy nuclei (fission) and fusing light ones (fusion) both release energy. Nuclear energies are MeV per reaction versus eV for chemical reactions: a million times more per atom.</p>
<h3>Radioactive decay</h3>
<table><tr><th>Type</th><th>What's emitted</th><th>Change</th><th>Stopped by</th></tr>
<tr><td>Alpha (α)</td><td>He-4 nucleus</td><td>$Z-2$, $A-4$</td><td>paper, skin</td></tr>
<tr><td>Beta⁻ (β⁻)</td><td>electron + antineutrino</td><td>neutron → proton, $Z+1$</td><td>mm of aluminium</td></tr>
<tr><td>Beta⁺ (β⁺)</td><td>positron + neutrino</td><td>proton → neutron, $Z-1$</td><td>annihilates → two 511 keV γ (PET)</td></tr>
<tr><td>Gamma (γ)</td><td>high-energy photon</td><td>energy only</td><td>cm of lead, m of concrete</td></tr></table>
<p>Decay is random for each nucleus but statistical in bulk: $N(t)=N_0e^{-\lambda t}$, half-life $t_{1/2}=\ln2/\lambda$, activity $A=\lambda N$ (becquerels = decays per second). Half-lives range from microseconds to billions of years (U-238: 4.5 Gyr; C-14: 5730 yr; F-18 used in PET: 110 min; Tc-99m in medical imaging: 6 h).</p>
<h3>Fission and fusion</h3>
<p><b>Fission:</b> U-235 absorbs a neutron, splits into two fragments plus 2–3 neutrons and ~200 MeV. Those neutrons can trigger more fissions: a chain reaction, controlled in reactors with moderators and control rods. <b>Fusion:</b> light nuclei combine (D + T → He-4 + n + 17.6 MeV). It powers stars; on Earth it requires plasmas at ~100 million K (tokamaks, laser fusion).</p>
<h3>Radiation and health</h3>
<p>Ionising radiation damages DNA. Absorbed dose is in grays (J/kg); biological effect in sieverts (dose × weighting for radiation type and tissue). Background is ~2–3 mSv/year; a chest X-ray ~0.1 mSv; a CT scan ~2–10 mSv. Radiotherapy delivers tens of Gy to tumours, shaped to spare healthy tissue. Protection: time, distance (inverse square), shielding.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A PET tracer (F-18, $t_{1/2}=110$ min) is made at 8:00 with 10 GBq. Activity at 11:40?</p><details><summary>Show solution</summary><p>220 min = 2 half-lives: 2.5 GBq.</p></details></div>
<div class="prob"><p>Write the β⁻ decay of carbon-14.</p><details><summary>Show solution</summary><p>¹⁴C → ¹⁴N + e⁻ + ν̄.</p></details></div>
<div class="prob"><p>How many fissions per second produce 1 GW of thermal power (200 MeV each)?</p><details><summary>Show solution</summary><p>$200$ MeV $=3.2\times10^{-11}$ J; $10^9/3.2\times10^{-11}=3.1\times10^{19}$ per second.</p></details></div>
<div class="prob"><p>Moving from 1 m to 3 m from a point gamma source reduces the dose rate by what factor?</p><details><summary>Show solution</summary><p>9 (inverse square).</p></details></div>
</div>
''', ['d2-19', 'd1-7'])

add('d2-24', 'Advanced', r'''
<p>Particle physics asks what the universe is fundamentally made of and how those pieces interact. The Standard Model answers with 17 particles and three forces, and has passed every experimental test for 50 years, though it leaves deep questions open.</p>
<h2>Core ideas</h2>
<h3>Matter particles (fermions, spin ½)</h3>
<table><tr><th></th><th>Generation 1</th><th>Generation 2</th><th>Generation 3</th></tr>
<tr><td>Up-type quarks (+2/3)</td><td>up</td><td>charm</td><td>top</td></tr>
<tr><td>Down-type quarks (−1/3)</td><td>down</td><td>strange</td><td>bottom</td></tr>
<tr><td>Charged leptons (−1)</td><td>electron</td><td>muon</td><td>tau</td></tr>
<tr><td>Neutrinos (0)</td><td>$\nu_e$</td><td>$\nu_\mu$</td><td>$\nu_\tau$</td></tr></table>
<p>Everything around you is made of the first generation: protons (uud), neutrons (udd) and electrons. The heavier generations are unstable copies. Each particle has an antiparticle.</p>
<h3>Forces and their carriers (bosons)</h3>
<ul><li><b>Electromagnetism:</b> photon (massless). Theory: quantum electrodynamics (QED), which predicts the electron's magnetic moment to ~12 significant figures.</li>
<li><b>Strong force:</b> 8 gluons, acting on "colour charge". Theory: quantum chromodynamics (QCD). <b>Confinement:</b> quarks are never seen alone; pulling them apart creates new quark pairs. Most of a proton's mass comes from the strong-field energy, not the quark masses.</li>
<li><b>Weak force:</b> W⁺, W⁻, Z (heavy, ~80–91 GeV, so short-ranged). Causes beta decay and changes particle flavours. Unified with electromagnetism into the electroweak theory.</li>
<li><b>Higgs boson</b> (discovered 2012): the excitation of the Higgs field, whose interaction gives W, Z and fermions their masses.</li></ul>
<p>Gravity is not included.</p>
<h3>The organising principle: symmetry</h3>
<p>The forces follow from requiring the equations to be unchanged under local "gauge" transformations: the symmetry group U(1) × SU(2) × SU(3). By Noether's theorem, symmetries give conservation laws (charge, energy, momentum). Feynman diagrams are a visual shorthand for terms in the calculations.</p>
<h3>How we know</h3>
<p>Particle accelerators (LHC: 13.6 TeV proton collisions) and detectors that track the debris; cosmic rays; neutrino observatories. Discovery requires 5σ statistical significance. Units: natural units with $\hbar=c=1$, energies in GeV ($m_p\approx0.938$ GeV).</p>
<h3>Beyond the Standard Model</h3>
<p>Open problems: neutrinos have mass (they oscillate between flavours), which the original model didn't include; dark matter (~85% of matter) isn't any known particle; matter–antimatter asymmetry; why three generations and these masses; dark energy; quantum gravity. Candidates include supersymmetry, axions and sterile neutrinos; so far none confirmed.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Check the charges of the proton (uud) and neutron (udd).</p><details><summary>Show solution</summary><p>$\frac23+\frac23-\frac13=1$; $\frac23-\frac13-\frac13=0$.</p></details></div>
<div class="prob"><p>In β⁻ decay, which quark changes, and which boson mediates it?</p><details><summary>Show solution</summary><p>A down quark becomes an up quark, emitting a virtual W⁻ that decays to an electron and an electron antineutrino.</p></details></div>
<div class="prob"><p>Why is the weak force short-ranged while electromagnetism is long-ranged?</p><details><summary>Show solution</summary><p>Its carriers are massive; by the uncertainty principle a virtual particle of mass $m$ can travel only ~$\hbar/mc\approx2\times10^{-18}$ m. The photon is massless.</p></details></div>
</div>
''', ['d2-21', 'd2-23'])

add('d2-25', 'Advanced', r'''
<p>Condensed matter physics studies how huge numbers of atoms behave collectively in solids and liquids. It's the largest field of physics and gives us semiconductors, magnets, superconductors, batteries, LEDs, and new materials for computing and energy.</p>
<h2>Core ideas</h2>
<h3>Crystals and lattices</h3>
<p>Atoms in solids often form periodic lattices: simple cubic, body-centred cubic (iron), face-centred cubic (copper, aluminium), hexagonal close-packed, diamond (silicon). The repeating unit is the unit cell. X-ray, electron and neutron diffraction reveal structure via Bragg's law. Defects (vacancies, dislocations, grain boundaries) control strength and conductivity.</p>
<h3>Reciprocal space</h3>
<p>Because the lattice is periodic, wave-like properties (electron states, vibrations) are best described by wavevector $\mathbf k$ in reciprocal space, within the Brillouin zone. Diffraction patterns are pictures of the reciprocal lattice.</p>
<h3>Phonons</h3>
<p>Atoms vibrate collectively in quantised modes called phonons. Acoustic phonons carry sound and heat; their dispersion relation $\omega(k)$ is linear at long wavelengths. Phonons explain heat capacity (Debye model: $C\propto T^3$ at low $T$) and thermal conductivity of insulators.</p>
<h3>Electrons in solids: band theory</h3>
<p>Free-electron model: valence electrons as a gas in a box, filling states up to the <b>Fermi energy</b> (Pauli exclusion), which explains metals' conductivity and heat capacity. Add the periodic potential and electron energies form <b>bands</b> separated by <b>gaps</b> (Bloch's theorem: $\psi=e^{i\mathbf k\cdot\mathbf r}u(\mathbf r)$ with $u$ periodic).</p>
<ul><li><b>Metal:</b> Fermi level inside a band; electrons can move freely.</li>
<li><b>Insulator:</b> full band, big gap (diamond 5.5 eV).</li>
<li><b>Semiconductor:</b> small gap (silicon 1.1 eV); a few electrons are thermally excited, and doping controls conductivity.</li></ul>
<h3>Magnetism</h3>
<p>Diamagnetism (weak repulsion, all materials), paramagnetism (unpaired spins align with a field), ferromagnetism (spins spontaneously align below the Curie temperature due to the quantum exchange interaction; domains), antiferromagnetism. Hard drives, MRI magnets and electric motors depend on magnetic materials.</p>
<h3>Superconductivity and emergent phenomena</h3>
<p>Below a critical temperature, some materials have exactly zero resistance and expel magnetic fields (Meissner effect). Conventional superconductors: electrons pair via phonons (BCS theory). High-temperature cuprates (up to ~133 K at ambient pressure) are still not fully understood. Other emergent states: topological insulators, quantum Hall effects, graphene's massless electrons. Condensed matter shows that "more is different": collective behaviour can't be guessed from single particles.</p>
<h3>Soft matter</h3>
<p>Polymers, liquid crystals (displays), colloids, gels, foams and biological membranes, where thermal energy $k_BT$ competes with weak interactions. Overlaps heavily with biophysics.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why is diamond transparent while silicon is opaque to visible light?</p><details><summary>Show solution</summary><p>Visible photons (1.8–3.1 eV) can't bridge diamond's 5.5 eV gap, so they pass; they easily exceed silicon's 1.1 eV gap and are absorbed.</p></details></div>
<div class="prob"><p>How many atoms per unit cell in FCC and BCC?</p><details><summary>Show solution</summary><p>FCC: 8 corners × ⅛ + 6 faces × ½ = 4. BCC: 8 × ⅛ + 1 = 2.</p></details></div>
<div class="prob"><p>Why does a metal's resistance rise with temperature but a semiconductor's falls?</p><details><summary>Show solution</summary><p>Metals: more phonon scattering, fixed carrier number. Semiconductors: carriers increase exponentially with $T$ across the gap, outweighing scattering.</p></details></div>
</div>
''', ['d2-21', 'd2-12'])

add('d2-26', 'Advanced', r'''
<p>Semiconductor physics explains the transistor, the most manufactured object in history (trillions per day). It also underlies LEDs, solar cells, photodetectors, laser diodes and the image sensors in every camera and microscope.</p>
<h2>Core ideas</h2>
<h3>Intrinsic semiconductors</h3>
<p>Silicon has a 1.12 eV band gap. At room temperature a few electrons jump to the conduction band, leaving <b>holes</b> in the valence band that act as positive carriers. Intrinsic carrier density in Si is ~$10^{10}$ cm⁻³, tiny next to $5\times10^{22}$ atoms/cm³. Density rises as $e^{-E_g/2k_BT}$, so semiconductors are very temperature-sensitive.</p>
<h3>Doping</h3>
<p>Replace a few Si atoms with phosphorus (5 valence electrons): each donates an electron, making <b>n-type</b>. Use boron (3 valence electrons): each accepts an electron, creating a hole, making <b>p-type</b>. Doping at one part per million raises conductivity by a factor of ~10,000 and lets engineers set carrier type and density precisely.</p>
<h3>The p–n junction</h3>
<p>Join p and n regions: electrons diffuse into the p side and holes into the n side, leaving a <b>depletion region</b> of fixed ions and a built-in field (~0.7 V for Si). Forward bias shrinks the barrier and current grows exponentially; reverse bias widens it and almost no current flows. Diode equation: $I=I_s\left(e^{qV/k_BT}-1\right)$. A diode is a one-way valve for current.</p>
<h3>Optoelectronics</h3>
<ul><li><b>LEDs:</b> forward-biased junctions where electrons and holes recombine and emit photons of energy ≈ $E_g$. Needs direct-gap materials (GaAs, GaN: blue LEDs, Nobel 2014). Colour is set by the gap.</li>
<li><b>Photodiodes and solar cells:</b> run in reverse: absorbed photons create electron–hole pairs that the junction field separates into current. Silicon cells max out near ~33% (Shockley–Queisser limit for a single junction).</li>
<li><b>Image sensors</b> (CMOS, CCD): arrays of photodiodes, each a pixel.</li></ul>
<h3>Transistors</h3>
<p>The <b>MOSFET</b>: a gate electrode separated from the silicon by a thin insulator. Gate voltage attracts carriers into a thin channel between source and drain, switching current on or off. It's a voltage-controlled switch with almost no gate current. CMOS logic pairs n- and p-type MOSFETs so almost no current flows except when switching. Modern chips pack tens of billions of transistors with features of a few nanometres, using 3D designs (FinFET, gate-all-around) because quantum tunnelling and leakage limit further shrinking.</p>
<h3>Bipolar transistors</h3>
<p>Two junctions (npn): a small base current controls a large collector current, with current gain $\beta\sim100$. Used in analog amplifiers.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A diode at room temperature ($k_BT/q=25.9$ mV): how much does current increase when forward voltage rises by 60 mV?</p><details><summary>Show solution</summary><p>$e^{60/25.9}\approx10$ times.</p></details></div>
<div class="prob"><p>What colour LED would a material with $E_g=2.0$ eV give?</p><details><summary>Show solution</summary><p>$1240/2.0=620$ nm: red-orange.</p></details></div>
<div class="prob"><p>Is arsenic-doped silicon n- or p-type?</p><details><summary>Show solution</summary><p>Arsenic has 5 valence electrons: n-type.</p></details></div>
<div class="prob"><p>Why can't silicon solar cells use infrared photons below 1.1 eV?</p><details><summary>Show solution</summary><p>They can't excite an electron across the gap, so they pass through or heat the cell.</p></details></div>
</div>
''', ['d2-25', 'd2-14'])

add('d2-27', 'Advanced', r'''
<p>Plasma, ionised gas where electrons are separated from nuclei, is the most common state of visible matter in the universe: stars, the solar wind, lightning, the ionosphere. On Earth it's used for fusion research, chip manufacturing, sterilisation and propulsion.</p>
<h2>Core ideas</h2>
<h3>What makes a plasma</h3>
<p>Heat a gas enough (or apply strong fields) and collisions strip electrons off atoms. A plasma is quasi-neutral overall but full of free charges, so it conducts electricity and responds collectively to electric and magnetic fields.</p>
<h3>Key length and time scales</h3>
<ul><li><b>Debye length</b> $\lambda_D=\sqrt{\frac{\varepsilon_0k_BT_e}{n_ee^2}}$: the distance over which a charge's field is screened by the surrounding plasma. A gas is a plasma when it's much bigger than $\lambda_D$.</li>
<li><b>Plasma frequency</b> $\omega_p=\sqrt{\frac{n_ee^2}{\varepsilon_0m_e}}$: how fast electrons oscillate when displaced. Radio waves below $\omega_p$ reflect; that's why the ionosphere bounces AM radio around the globe and why metals (a dense electron plasma) reflect visible light.</li>
<li><b>Gyrofrequency and Larmor radius:</b> charges spiral around magnetic field lines with $\omega_c=qB/m$, radius $r_L=mv_\perp/qB$.</li></ul>
<h3>Charged particles in fields</h3>
<p>Particles spiral along field lines, so magnetic fields can confine plasmas. Drifts ($\mathbf E\times\mathbf B$, gradient and curvature drifts) push them across. Magnetic mirrors (stronger field at the ends) reflect particles, which traps them in Earth's Van Allen belts and causes aurorae near the poles.</p>
<h3>Magnetohydrodynamics (MHD)</h3>
<p>Treat the plasma as a conducting fluid: Navier–Stokes plus Maxwell. In highly conducting plasmas, field lines are "frozen in" and move with the fluid. Explains solar flares, sunspots, the solar wind and Alfvén waves.</p>
<h3>Fusion</h3>
<p>D–T fusion needs ~150 million K. The Lawson criterion: density × confinement time × temperature must exceed ~$3\times10^{21}$ keV·s/m³. <b>Tokamaks</b> (ITER) confine with twisted toroidal magnetic fields; <b>stellarators</b> use complex 3D coils; <b>inertial confinement</b> (NIF) compresses fuel with lasers and exceeded scientific break-even in 2022. Instabilities and turbulence are the main challenges; machine learning is increasingly used to control them.</p>
<h3>Industrial plasmas</h3>
<p>Low-temperature plasmas etch and deposit nanometre features on chips, sterilise medical instruments, treat surfaces and drive ion thrusters on spacecraft.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Plasma frequency of the ionosphere with $n_e=10^{12}$ m⁻³?</p><details><summary>Show solution</summary><p>$\omega_p=\sqrt{\frac{10^{12}(1.6\times10^{-19})^2}{8.85\times10^{-12}\times9.11\times10^{-31}}}=5.6\times10^7$ rad/s, $f\approx9$ MHz. Lower radio frequencies reflect.</p></details></div>
<div class="prob"><p>Larmor radius of a 1 keV proton in Earth's field ($5\times10^{-5}$ T)?</p><details><summary>Show solution</summary><p>$v=\sqrt{2E/m}=4.4\times10^5$ m/s; $r=\frac{1.67\times10^{-27}\times4.4\times10^5}{1.6\times10^{-19}\times5\times10^{-5}}\approx92$ m.</p></details></div>
<div class="prob"><p>Why does a magnetic field confine particles across, but not along, its field lines?</p><details><summary>Show solution</summary><p>The force $q\mathbf v\times\mathbf B$ acts only on velocity perpendicular to $\mathbf B$, causing circular motion; motion along $\mathbf B$ is unaffected. Hence toroidal (closed) field geometries.</p></details></div>
</div>
''', ['d2-15', 'd2-10', 'd2-12'])

add('d2-28', 'Core', r'''
<p>Computational physics solves physics problems numerically when equations have no closed-form solution, which is almost always. Simulation is now a third pillar of science alongside theory and experiment, used for weather, materials, drug binding, galaxies and engineering design.</p>
<h2>Core ideas</h2>
<h3>Modelling workflow</h3>
<ol><li>Choose the physics and approximations (classical or quantum? continuum or particles?).</li>
<li>Non-dimensionalise; identify scales and parameters.</li>
<li>Discretise in space and time; pick an algorithm.</li>
<li>Verify: compare with analytic limits, conservation laws, convergence tests.</li>
<li>Validate against experiment; quantify uncertainty.</li></ol>
<h3>Integrating equations of motion</h3>
<p>For Newton's laws, Euler's method drifts and gains energy. <b>Velocity Verlet</b> is the workhorse of molecular dynamics and orbital simulation: second-order, time-reversible and <b>symplectic</b> (it conserves a slightly modified energy forever instead of drifting).</p>
''' + C('''
import numpy as np
def verlet(x, v, accel, dt, steps):
    a = accel(x)
    traj = [x.copy()]
    for _ in range(steps):
        x = x + v*dt + 0.5*a*dt**2
        a_new = accel(x)
        v = v + 0.5*(a + a_new)*dt
        a = a_new
        traj.append(x.copy())
    return np.array(traj), v

# Kepler orbit (GM = 1): energy should stay constant
accel = lambda r: -r / np.linalg.norm(r)**3
traj, v = verlet(np.array([1.0, 0.0]), np.array([0.0, 1.1]), accel, 0.01, 5000)
''') + r'''
<h3>Main method families</h3>
<table><tr><th>Method</th><th>For</th></tr>
<tr><td>ODE integrators (RK4, Verlet, implicit)</td><td>orbits, circuits, kinetics</td></tr>
<tr><td>Finite differences / elements / volumes</td><td>PDEs: heat, elasticity, fluids, electromagnetism</td></tr>
<tr><td>Spectral methods (FFT)</td><td>smooth periodic problems, turbulence</td></tr>
<tr><td>Molecular dynamics</td><td>atoms with force fields: proteins, materials</td></tr>
<tr><td>Monte Carlo (Metropolis, kinetic MC)</td><td>statistical mechanics, radiation transport</td></tr>
<tr><td>N-body (Barnes–Hut, fast multipole)</td><td>gravity, electrostatics with $O(N\log N)$ instead of $O(N^2)$</td></tr>
<tr><td>Quantum solvers (DFT, exact diagonalisation)</td><td>electronic structure</td></tr></table>
<h3>Stability and accuracy</h3>
<p>Time steps must resolve the fastest motion (bond vibrations at ~10 fs force MD to ~1–2 fs steps). Explicit schemes have stability limits like the CFL condition $v\Delta t/\Delta x\le1$. Always run a convergence study: halve $\Delta t$ and $\Delta x$ and check the answer changes by the expected amount.</p>
<h3>Machine learning in physics</h3>
<p>Neural network potentials give near-quantum accuracy at MD speed; ML emulators replace expensive simulations; physics-informed neural networks fit PDE solutions. Covered in the scientific machine learning lesson.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why does explicit Euler make a planet spiral outward?</p><details><summary>Show solution</summary><p>It's not symplectic: each step uses the old velocity, systematically adding energy to circular motion.</p></details></div>
<div class="prob"><p>An explicit fluid solver has $v=10$ m/s and $\Delta x=1$ cm. Max time step by CFL?</p><details><summary>Show solution</summary><p>1 ms.</p></details></div>
<div class="prob"><p>Why is direct N-body gravity infeasible for $10^9$ particles, and what fixes it?</p><details><summary>Show solution</summary><p>$N^2/2\approx5\times10^{17}$ pairs per step. Tree codes group distant particles ($O(N\log N)$) or particle-mesh methods use FFTs.</p></details></div>
</div>
''', ['d1-34', 'd1-32', 'd6-27'])

add('d2-29', 'Core', r'''
<p>Experimental physics is the craft of getting trustworthy numbers from nature: designing measurements, building and calibrating instruments, recording data and quantifying how wrong it might be. These skills transfer to every lab science and to engineering testing.</p>
<h2>Core ideas</h2>
<h3>Designing a measurement</h3>
<p>Start from the quantity you want and the precision you need. Identify the dominant sources of error before building anything (an error budget). Measure differences or ratios when you can, so common systematic errors cancel. Vary one parameter at a time, or use designed experiments for many factors.</p>
<h3>The measurement chain</h3>
<p>Physical quantity → sensor/transducer → signal conditioning (amplification, filtering) → analog-to-digital conversion → storage and analysis. Each stage adds noise, offset, gain error, nonlinearity, limited bandwidth and resolution. ADC resolution: an $n$-bit converter over range $R$ resolves $R/2^n$.</p>
<h3>Calibration</h3>
<p>Compare your instrument against known standards across the range you'll use, fit a calibration curve, and check it periodically for drift. Traceability: your standard was calibrated against a better one, back to SI definitions.</p>
<h3>Noise</h3>
<ul><li><b>Thermal (Johnson) noise:</b> $V_{rms}=\sqrt{4k_BTR\Delta f}$; reduce with lower bandwidth or temperature.</li>
<li><b>Shot noise:</b> from discrete charges or photons, $\propto\sqrt{N}$; sets the limit for counting experiments (signal-to-noise $\sqrt N$).</li>
<li><b>1/f (flicker) noise:</b> dominates at low frequency; avoid by modulating the signal to higher frequency (chopping) and using a <b>lock-in amplifier</b> to detect only at the modulation frequency.</li>
<li>Interference: 50/60 Hz mains pickup, ground loops; fix with shielding, twisted pairs and proper grounding.</li></ul>
<p>Averaging $N$ independent measurements improves random noise by $\sqrt N$ but never removes systematic error.</p>
<h3>Analysing data</h3>
<p>Plot raw data first. Fit models with appropriate weights ($\chi^2=\sum\frac{(y_i-f(x_i))^2}{\sigma_i^2}$; a good fit has reduced $\chi^2\approx1$). Report parameters with uncertainties (from the fit covariance or bootstrap). Look at residuals. Plan blind analyses for important results to avoid unconsciously steering toward expectations.</p>
<h3>Lab notebooks and records</h3>
<p>Record everything as you go, with dates, settings, instrument serial numbers, environmental conditions and what went wrong. Keep raw data untouched. An experiment someone else can't reproduce from your notes is unfinished.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 12-bit ADC spans 0–5 V. Smallest voltage step?</p><details><summary>Show solution</summary><p>$5/4096=1.22$ mV.</p></details></div>
<div class="prob"><p>Thermal noise of a 1 MΩ resistor at 300 K over 10 kHz bandwidth?</p><details><summary>Show solution</summary><p>$\sqrt{4\times1.38\times10^{-23}\times300\times10^6\times10^4}=12.9$ µV rms.</p></details></div>
<div class="prob"><p>A photon-counting detector records 400 counts. Relative uncertainty? How many counts for 1%?</p><details><summary>Show solution</summary><p>$\sqrt{400}/400=5\%$. Need 10,000 counts.</p></details></div>
<div class="prob"><p>A fit gives reduced $\chi^2=8$. What could it mean?</p><details><summary>Show solution</summary><p>The model is wrong, or the uncertainties are underestimated (e.g. unaccounted systematic errors or correlated noise).</p></details></div>
</div>
''', ['d2-1', 'd1-27'])

add('d2-30', 'Advanced', r'''
<p>Astrophysics applies all of physics to stars, galaxies and the universe; cosmology studies the universe as a whole: its origin, history, composition and fate. It's where gravity, nuclear physics, thermodynamics and particle physics meet.</p>
<h2>Core ideas</h2>
<h3>Measuring the sky</h3>
<p>Almost everything comes from light (and now gravitational waves and neutrinos). Spectra give composition, temperature (Wien's law), velocity (Doppler shift) and magnetic fields. Distances use a ladder: parallax for nearby stars ($d$ in parsecs $=1/p$ in arcseconds), standard candles (Cepheid variables, type Ia supernovae) farther out. Brightness falls as $1/d^2$.</p>
<h3>Stars</h3>
<p>A star balances gravity against pressure from hot gas (hydrostatic equilibrium), powered by fusion of hydrogen into helium in its core. Luminosity $L=4\pi R^2\sigma T^4$. The Hertzsprung–Russell diagram (luminosity vs temperature) shows the main sequence where stars spend most of their lives. Mass decides everything: heavier stars are hotter, brighter and short-lived ($t\propto M^{-2.5}$).</p>
<p>Fates: Sun-like stars swell into red giants and leave white dwarfs (held up by electron degeneracy pressure, the Pauli principle at stellar scale). Stars above ~8 solar masses explode as core-collapse supernovae, leaving neutron stars or black holes and spreading heavy elements. The iron in your blood was made in stars.</p>
<h3>Galaxies and dark matter</h3>
<p>Galaxies hold billions of stars. Their rotation curves stay flat at large radii, meaning far more mass than we see: <b>dark matter</b>, also needed for gravitational lensing and structure formation. It makes up ~85% of matter and isn't any known particle.</p>
<h3>The expanding universe</h3>
<p>Distant galaxies recede with speed proportional to distance (Hubble–Lemaître law $v=H_0d$, with $H_0\approx67$–$73$ km/s/Mpc; the disagreement between methods is the "Hubble tension"). Space itself is expanding; redshift $z$ measures how much it has stretched since the light left. General relativity applied to a uniform universe gives the Friedmann equation:</p>
$$\left(\frac{\dot a}{a}\right)^2=\frac{8\pi G}{3}\rho-\frac{kc^2}{a^2}+\frac{\Lambda c^2}{3}.$$
<h3>The Big Bang and its evidence</h3>
<ul><li><b>Cosmic microwave background:</b> the afterglow from ~380,000 years after the Big Bang, when the universe became transparent; a 2.725 K blackbody with tiny ($10^{-5}$) fluctuations that seeded galaxies.</li>
<li><b>Big Bang nucleosynthesis:</b> the predicted ~25% helium by mass matches observation.</li>
<li><b>Large-scale structure</b> and the expansion itself.</li></ul>
<p>Age: about 13.8 billion years. Composition today: ~5% ordinary matter, ~27% dark matter, ~68% dark energy (driving accelerating expansion, discovered 1998).</p>
<h3>Exoplanets and gravitational waves</h3>
<p>Over 5,000 exoplanets found by transits (dips in starlight) and radial-velocity wobbles; JWST probes their atmospheres. LIGO/Virgo detect merging black holes and neutron stars; the 2017 neutron-star merger also produced gold and platinum.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A star has parallax 0.1″. Distance?</p><details><summary>Show solution</summary><p>10 parsecs ≈ 32.6 light-years.</p></details></div>
<div class="prob"><p>A galaxy recedes at 7000 km/s. With $H_0=70$ km/s/Mpc, distance?</p><details><summary>Show solution</summary><p>100 Mpc ≈ 326 million light-years.</p></details></div>
<div class="prob"><p>Estimate the age of the universe as $1/H_0$ for $H_0=70$ km/s/Mpc.</p><details><summary>Show solution</summary><p>$1\text{ Mpc}=3.086\times10^{19}$ km, so $1/H_0=4.4\times10^{17}$ s ≈ 14 Gyr.</p></details></div>
<div class="prob"><p>A star 10× the Sun's mass: how does its lifetime compare (using $t\propto M^{-2.5}$)?</p><details><summary>Show solution</summary><p>$10^{-2.5}\approx1/316$: ~30 million years versus the Sun's ~10 billion.</p></details></div>
</div>
''', ['d2-20', 'd2-23', 'd2-17'])
