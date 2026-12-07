L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-1', 'Foundation', r'''
<p>Sodium is a soft metal that fizzes and bursts into flame in water. Chlorine is a choking green gas. Neon, sitting between them in the periodic table, does essentially nothing at all. Yet all three are built from the same three ingredients: protons, neutrons and electrons, differing only in how many of each. Why should one extra or one missing electron turn a placid gas into a violent metal? The answer is the arrangement of electrons around the nucleus. Once you understand why electrons sit in shells and subshells, and why some arrangements are especially stable, most of chemistry (which atoms bond, what charges their ions carry, what colours they glow) stops being a list of facts and becomes something you can predict.</p>

<h2>Core ideas</h2>

<h3>1. What an atom is made of</h3>
<p>An atom has a tiny, dense <b>nucleus</b> containing <b>protons</b> (charge +1) and <b>neutrons</b> (charge 0), surrounded by <b>electrons</b> (charge −1). The nucleus holds over 99.9% of the mass but is about 100,000 times smaller than the atom: if the atom were a football stadium, the nucleus would be a pea on the centre spot. The rest is space in which electrons move.</p>
<p>The number of protons, the <b>atomic number</b> $Z$, defines the element: every atom with 6 protons is carbon. The <b>mass number</b> $A$ counts protons plus neutrons. Atoms of the same element with different numbers of neutrons are <b>isotopes</b>: carbon-12 (6 neutrons), carbon-13 (7) and carbon-14 (8). Isotopes have nearly identical chemistry, because chemistry is about electrons, and the electron count is set by the protons.</p>
<p>A neutral atom has as many electrons as protons. An <b>ion</b> has gained or lost electrons: Na⁺ has lost one (11 protons, 10 electrons), Cl⁻ has gained one (17 protons, 18 electrons). Notation: in $^{56}\text{Fe}^{3+}$ the 56 is the mass number and 3+ the charge, so it has 26 protons, 30 neutrons and 23 electrons.</p>
<p><b>Atomic mass.</b> Masses are measured in daltons (Da), where 1 Da is one twelfth of a carbon-12 atom, close to the mass of one proton or neutron. The mass printed on the periodic table is a weighted average over the isotopes found in nature. Chlorine is about 75.8% Cl-35 (34.97 Da) and 24.2% Cl-37 (36.97 Da), so its average is $0.758\times34.97+0.242\times36.97=35.45$ Da. That is why it is not a whole number.</p>

<h3>2. Why electrons have energy levels at all</h3>
<p>A ball can roll around a bowl at any height. An electron bound to a nucleus cannot: it is allowed only certain energies. The evidence came from light. Heat hydrogen gas and it glows, but pass that glow through a prism and you do not see a continuous rainbow. You see a few sharp coloured lines at exact wavelengths. Each line is a photon emitted when an electron drops from one allowed energy to a lower one, and the photon's energy equals the gap: $E_{\text{photon}}=h f=\frac{hc}{\lambda}$. Sharp lines mean sharp, fixed energy levels.</p>
<p>The reason is that electrons behave as waves. A wave confined to a region can only form certain standing patterns, just as a guitar string fixed at both ends can only vibrate at its fundamental note and its harmonics. For an electron wrapped around a nucleus, each allowed standing-wave pattern is an <b>orbital</b>, and each has a definite energy. An orbital is not a path; it is a 3D map of where the electron is likely to be found.</p>
<p>Two more rules from quantum mechanics complete the picture:</p>
<ul>
<li><b>Each orbital holds at most two electrons</b>, and if it holds two they must have opposite <b>spin</b> (a built-in magnetic property with two possible values, called up and down). This is the <b>Pauli exclusion principle</b>: no two electrons in an atom can be in exactly the same state.</li>
<li>Orbitals come in families labelled by the <b>shell</b> number $n=1,2,3,\ldots$ (roughly, distance from the nucleus) and a <b>subshell</b> letter giving the shape.</li>
</ul>

<h3>3. Shells, subshells and how many electrons fit</h3>
<p>Shell $n$ contains $n$ kinds of subshell. Shell 1 has only s; shell 2 has s and p; shell 3 has s, p and d; shell 4 adds f. Each kind contains a fixed number of orbitals:</p>
<table><tr><th>Subshell</th><th>Shape</th><th>Orbitals</th><th>Max electrons</th></tr>
<tr><td>s</td><td>sphere</td><td>1</td><td>2</td></tr>
<tr><td>p</td><td>dumbbell, along x, y or z</td><td>3</td><td>6</td></tr>
<tr><td>d</td><td>four-lobed (mostly)</td><td>5</td><td>10</td></tr>
<tr><td>f</td><td>more complex</td><td>7</td><td>14</td></tr></table>
<p>Add them up: shell 1 holds 2, shell 2 holds 2 + 6 = 8, shell 3 holds 2 + 6 + 10 = 18, shell 4 holds 32. In general shell $n$ holds $2n^2$. Notice the numbers 2 and 8: they are the lengths of the first two rows of the periodic table, which is no coincidence.</p>

<h3>4. The filling order, and why 4s comes before 3d</h3>
<p>To build an atom's ground state, add electrons one at a time into the lowest-energy orbital that has room (the <b>Aufbau</b> or "building-up" principle). In hydrogen, with one electron, all subshells of a shell have the same energy. With more electrons, they don't, because of <b>shielding</b>.</p>
<p>Think about what an outer electron "sees". The inner electrons sit between it and the nucleus and cancel part of the nuclear charge. But orbitals differ in how much they <b>penetrate</b> inside that inner cloud. An s orbital has some probability right at the nucleus; a p orbital has none there; a d orbital stays further out still. So within one shell, s electrons feel more of the nucleus and are lower in energy than p, which are lower than d.</p>
<p>The effect is big enough that the 4s subshell, which penetrates deeply, drops below 3d. That is why potassium (19) and calcium (20) put their outermost electrons in 4s, and only then do the ten transition metals scandium to zinc fill 3d. The usual order is</p>
$$1s,\ 2s,\ 2p,\ 3s,\ 3p,\ 4s,\ 3d,\ 4p,\ 5s,\ 4d,\ 5p,\ 6s,\ 4f,\ 5d,\ 6p,\ldots$$
<p>You do not need to memorise it. Read the periodic table left to right, row by row: the s-block (2 columns wide), d-block (10) and p-block (6) are exactly the subshells being filled, and the table's shape is the filling order.</p>
<p><b>Hund's rule.</b> When electrons enter a set of equal-energy orbitals (the three 2p, say), they go in one per orbital with parallel spins before any pairing. Two electrons in the same orbital are crowded together and repel more, so spreading out is lower in energy. Carbon's two 2p electrons sit in different p orbitals, not the same one. Unpaired electrons make a substance attracted to magnets (paramagnetic), which gives a direct test.</p>

<h3>5. Writing configurations</h3>
<p>A configuration lists occupied subshells with superscript electron counts. Oxygen (8 electrons): 1s² 2s² 2p⁴. Because inner shells repeat the previous noble gas, we abbreviate with its symbol in brackets: sodium is [Ne] 3s¹, iron (26) is [Ar] 4s² 3d⁶.</p>
<table><tr><th>Element</th><th>Configuration</th><th>Valence electrons</th></tr>
<tr><td>C (6)</td><td>1s² 2s² 2p²</td><td>4</td></tr>
<tr><td>O (8)</td><td>1s² 2s² 2p⁴</td><td>6</td></tr>
<tr><td>Na (11)</td><td>[Ne] 3s¹</td><td>1</td></tr>
<tr><td>Cl (17)</td><td>[Ne] 3s² 3p⁵</td><td>7</td></tr>
<tr><td>Fe (26)</td><td>[Ar] 4s² 3d⁶</td><td>transition metal</td></tr>
<tr><td>Cu (29)</td><td>[Ar] 4s¹ 3d¹⁰</td><td>exception</td></tr></table>
<p>Two famous exceptions, chromium ([Ar] 4s¹ 3d⁵) and copper ([Ar] 4s¹ 3d¹⁰), move one electron from 4s to 3d. In this region 4s and 3d are so close in energy that the extra stability of a half-filled or completely filled d subshell (fewer pairing repulsions, more symmetric charge) wins.</p>
<p><b>Ions of transition metals lose 4s first.</b> Once 3d is occupied it is pulled in and drops below 4s, so the 4s electrons are now the outermost. Fe²⁺ is [Ar] 3d⁶, not [Ar] 4s² 3d⁴.</p>

<h3>6. Valence electrons: why noble gases are inert and sodium is not</h3>
<p>Only the outermost electrons, the <b>valence electrons</b>, take part in chemistry; the inner ones are held too tightly. A noble gas has a completely filled outer s and p (s² p⁶, an <b>octet</b>). Its next electron would have to start a new, farther, well-shielded shell, and removing one of its own takes a lot of energy because it is close to a nucleus that is poorly shielded. So it neither wants to gain nor lose: it is inert.</p>
<p>Sodium is neon plus one 3s electron. That electron is alone in a new shell, far out and shielded by ten inner electrons, so it feels an effective pull of only about +1 to +2 and is easy to remove. Losing it leaves the neon arrangement: Na⁺. Chlorine is one electron short of argon; its outer electrons feel a strong effective charge, so it readily grabs one more to become Cl⁻. Put them together and electrons flow from sodium to chlorine, releasing a great deal of energy. That is the violent reaction that makes table salt, and the "octet rule" is shorthand for this energy bookkeeping.</p>

<h3>7. Spectra: fingerprints of the levels</h3>
<p>Because each element has its own set of levels, it absorbs and emits its own set of wavelengths. Sodium's strongest line is at 589 nm (the yellow of old street lamps and of salt sprinkled on a gas flame); copper glows green; strontium red (the red in fireworks). Atomic absorption and emission spectroscopy use these lines to measure trace metals in blood or water, and astronomers read the composition of stars from the dark lines in their light. Helium was found in the Sun's spectrum before it was found on Earth.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: counting particles</b><p>How many protons, neutrons and electrons are in $^{37}\text{Cl}^-$?</p>
<p>Chlorine has $Z=17$: 17 protons. Neutrons $=A-Z=37-17=20$. The charge −1 means one extra electron: 18 electrons, the same count as argon.</p></div>

<div class="ex"><b>Example 2: configuration and unpaired electrons of phosphorus</b><p>Write the configuration of P ($Z=15$) and find the number of unpaired electrons.</p>
<p>Fill in order: 1s² (2), 2s² (4), 2p⁶ (10), 3s² (12), 3p³ (15). So [Ne] 3s² 3p³. By Hund's rule the three 3p electrons go into three separate p orbitals with parallel spins: 3 unpaired electrons. Phosphorus has 5 valence electrons (3s² 3p³), matching its group (15).</p></div>

<div class="ex"><b>Example 3: the energy of a spectral line</b><p>Sodium's yellow line is at 589 nm. What energy gap does it correspond to, per atom and per mole?</p>
<p>$E=\frac{hc}{\lambda}=\frac{(6.626\times10^{-34})(3.00\times10^8)}{589\times10^{-9}}=3.37\times10^{-19}$ J per atom. Multiply by Avogadro's number: $3.37\times10^{-19}\times6.022\times10^{23}=203$ kJ/mol. This is the gap between sodium's 3p and 3s levels. Chemical bond energies are of the same order (a few hundred kJ/mol), which is why visible and ultraviolet light can drive chemistry, as in photosynthesis and sunburn.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Confusing mass number with atomic mass.</b> The mass number is a whole-number count for one isotope; the atomic mass on the table is an average over isotopes.</p>
<p><b>Picturing orbitals as orbits.</b> An orbital is a probability cloud with a definite energy, not a circular track.</p>
<p><b>Removing 3d electrons first from transition-metal ions.</b> Ions lose 4s electrons first: Fe³⁺ is [Ar] 3d⁵.</p>
<p><b>Pairing electrons too early.</b> In p, d or f subshells, put one electron in each orbital before doubling up.</p>
<p><b>Thinking isotopes react differently.</b> Their chemistry is almost identical; they differ in mass and nuclear stability.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>What experimental observation shows that electrons in atoms have only certain energies?</li>
<li>Why does shell $n$ hold $2n^2$ electrons?</li>
<li>Explain, using penetration and shielding, why 4s fills before 3d.</li>
<li>Why is sodium's outer electron easy to remove, while neon's are not?</li>
<li>How does the shape of the periodic table encode the filling order?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How many protons, neutrons and electrons are in ⁵⁶Fe³⁺?</p><details><summary>Show solution</summary><p>26 protons, 30 neutrons, 23 electrons.</p></details></div>
<div class="prob"><p>Write the configuration of sulfur and of S²⁻.</p><details><summary>Show solution</summary><p>S: [Ne] 3s² 3p⁴. S²⁻: [Ne] 3s² 3p⁶, the same as argon.</p></details></div>
<div class="prob"><p>Chlorine is 75.8% Cl-35 (34.97 Da) and 24.2% Cl-37 (36.97 Da). What is its average atomic mass?</p><details><summary>Show solution</summary><p>$0.758(34.97)+0.242(36.97)=35.45$ Da.</p></details></div>
<div class="prob"><p>How many unpaired electrons are in oxygen? In Fe²⁺ ([Ar] 3d⁶)?</p><details><summary>Show solution</summary><p>O: 2 (2p⁴ is one pair and two singles). Fe²⁺: 4 (five d orbitals, six electrons: five go in singly, the sixth pairs).</p></details></div>
<div class="prob"><p>Write the configuration of calcium and of Ca²⁺. Why does calcium form a 2+ ion and not 1+ or 3+?</p><details><summary>Show solution</summary><p>Ca: [Ar] 4s². Ca²⁺: [Ar]. Losing both 4s electrons reaches the argon core; a third electron would have to come from that tightly held core, costing far more energy than any bond could repay.</p></details></div>
<div class="prob"><p>Write the configuration of chromium and explain why it is unusual.</p><details><summary>Show solution</summary><p>[Ar] 4s¹ 3d⁵, not 4s² 3d⁴. 4s and 3d are nearly equal in energy, and a half-filled d subshell (five unpaired, parallel electrons) is especially stable.</p></details></div>
<div class="prob"><p>Copper's green flame colour comes from light near 520 nm. What energy gap is that, in kJ/mol?</p><details><summary>Show solution</summary><p>$E=\frac{hc}\lambda=3.82\times10^{-19}$ J per atom; × $6.022\times10^{23}$ = 230 kJ/mol.</p></details></div>
<div class="prob"><p>Which element has configuration [Kr] 5s² 4d¹⁰ 5p⁵, and what ion does it usually form?</p><details><summary>Show solution</summary><p>Count: krypton 36 + 2 + 10 + 5 = 53, iodine. With 7 valence electrons it gains one to form I⁻, reaching the xenon configuration.</p></details></div>
</div>
''', ['d2-21'])
