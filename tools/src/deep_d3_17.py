L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-17', 'Core', r'''
<p>You are handed a vial of colourless liquid and told only that its molecular formula is C₃H₆O. That formula fits several quite different molecules: acetone (nail-polish remover), propanal (a sharp-smelling aldehyde), allyl alcohol, methyl vinyl ether and more. They have the same atoms in different arrangements, and you cannot see molecules. How do you decide which it is, in about twenty minutes and without destroying much of the sample? You shine different kinds of radiation at it, or break it apart and weigh the pieces, and read the answers each technique gives. <b>Spectroscopy</b> is the set of methods that identify and measure molecules by how they interact with radiation: mass spectrometry weighs them, infrared reveals which bonds they contain, UV-visible shows conjugated electrons, and NMR maps the hydrogen and carbon skeleton atom by atom. This lesson explains the physics behind each one, then uses all four to solve the vial.</p>

<h2>Core ideas</h2>

<h3>1. One idea behind all of them</h3>
<p>Molecules have quantised energy levels (electronic, vibrational, rotational, nuclear-spin), and a photon is absorbed only if its energy $E=h\nu$ matches a gap. Different gaps sit in different parts of the spectrum, so each region of radiation probes a different kind of motion. Electronic transitions need several eV (ultraviolet and visible light); bond vibrations need about 0.1 eV (infrared); nuclear spins in a magnet need only about $10^{-7}$ eV (radio waves). Mass spectrometry is the odd one out: it does not use absorption at all, but measures the mass of ions.</p>

<h3>2. Mass spectrometry: weighing molecules</h3>
<p>A mass spectrometer turns molecules into ions, accelerates them, separates them by <b>mass-to-charge ratio</b> $m/z$, and counts them. In a time-of-flight instrument every ion of charge $q$ gets the same kinetic energy from an accelerating voltage $V$: $\frac12mv^2=qV$, so $v=\sqrt{2qV/m}$, and the time to fly a tube of length $L$ is $t=L\sqrt{\frac{m}{2qV}}$. Heavier ions arrive later, with $t\propto\sqrt m$, so arrival times are a mass scale.</p>
<p>The heaviest common peak is usually the <b>molecular ion</b>, the intact molecule minus one electron, which gives the molecular mass. High-resolution instruments measure mass to about 0.001 u, enough to tell formulas apart because atomic masses are not whole numbers: CO weighs 27.995, N₂ 28.006 and C₂H₄ 28.031, all "28" at low resolution. <b>Isotope patterns</b> add clues. Chlorine is 76% ³⁵Cl and 24% ³⁷Cl, so a molecule with one Cl shows peaks at M and M+2 in a 3:1 ratio; bromine (⁷⁹Br and ⁸¹Br nearly 50:50) gives 1:1. Each carbon has a 1.1% chance of being ¹³C, so the M+1 peak's height relative to M estimates the number of carbons. Ions also break apart in characteristic ways (fragmentation), and the pieces tell you about substructures: a loss of 15 suggests a methyl group, a peak at 43 often means CH₃CO⁺.</p>
<p>From the formula, compute the <b>degree of unsaturation</b>, the number of rings plus π bonds. A fully saturated, open-chain molecule with $C$ carbons has $2C+2$ hydrogens. Every ring or double bond removes two hydrogens. Halogens count like hydrogens and each nitrogen adds one extra hydrogen to the saturated count, so</p>
$$\text{DoU}=\frac{2C+2+N-H-X}{2}.$$
<p>For C₃H₆O: $\frac{8-6}{2}=1$, one ring or one double bond (oxygen does not change the count).</p>

<h3>3. Infrared: bonds as springs</h3>
<p>A chemical bond behaves like a spring joining two masses. A spring of stiffness $k$ between masses $m_1$ and $m_2$ vibrates at $\omega=\sqrt{k/\mu}$, where $\mu=\frac{m_1m_2}{m_1+m_2}$ is the reduced mass. IR chemists quote wavenumbers, $\tilde\nu=\frac{\omega}{2\pi c}$ in cm⁻¹. Two numbers explain most of an IR chart:</p>
<ul><li><b>Stiffer bonds vibrate faster.</b> Take carbon–carbon bonds with stiffness roughly 500, 1000 and 1600 N/m for single, double and triple: $\tilde\nu$ rises from about 1200 to 1680 to 2130 cm⁻¹. Real C=C stretches sit near 1650, C≡C near 2100–2260.</li>
<li><b>Light atoms vibrate faster.</b> For C–H, $\mu=\frac{12\times1}{13}=0.92$ u, much less than for C–C (6 u). With $k=500$ N/m, $\tilde\nu=3030$ cm⁻¹: all C–H, O–H and N–H stretches sit high, above 2800.</li></ul>
<p>The carbonyl C=O ($k\approx1200$ N/m, $\mu=6.86$ u) gives $\tilde\nu=1720$ cm⁻¹, and because the bond is very polar its absorption is strong. A light wave can only drive a vibration that changes the molecule's dipole moment, so polar bonds give intense peaks and symmetric ones (the C=C in ethene) weak or none. Useful landmarks: O–H broad 3200–3550 (broadened because hydrogen bonding gives each molecule a slightly different bond stiffness); carboxylic acid O–H very broad 2500–3300; N–H 3300–3500; C–H 2850–3000; aldehyde C–H, a pair near 2720 and 2820; C≡N about 2250; C=O strong about 1700. Below about 1500 cm⁻¹, many coupled bends and stretches make a <b>fingerprint region</b> unique to each compound.</p>

<h3>4. UV-visible: electrons and conjugation</h3>
<p>Ultraviolet and visible photons promote electrons from the highest occupied orbital to an empty one. In molecules with alternating single and double bonds (<b>conjugation</b>), the π electrons spread along the whole chain, like a particle in a box. A longer box means smaller gaps between levels ($E\propto\frac1{L^2}$), so absorption moves to longer wavelengths as conjugation grows. Ethene absorbs at 171 nm; β-carotene, with 11 conjugated double bonds, absorbs blue light near 450 nm, which is why carrots look orange.</p>
<p>UV-Vis is mainly used to measure concentration. Each thin layer of solution absorbs the same <em>fraction</em> of the light entering it, so intensity falls exponentially with path length and with concentration. Taking the base-10 logarithm turns this into a straight line, the <b>Beer–Lambert law</b>:</p>
$$A=\log_{10}\frac{I_0}{I}=\varepsilon\ell c,$$
<p>with molar absorptivity $\varepsilon$, path length $\ell$ and concentration $c$. An absorbance of 1 means 10% of the light gets through; 2 means 1%. Keep readings between about 0.1 and 1 for accuracy: below that the difference from the blank is tiny, above it almost no light reaches the detector. Biologists use it daily: DNA at 260 nm, protein at 280 nm, cell density at 600 nm.</p>

<h3>5. NMR: listening to nuclei</h3>
<p>Nuclei such as ¹H and ¹³C have spin, which makes them tiny magnets. In a strong field $B$ they have two energy states, aligned and opposed, split by an energy that corresponds to a radio frequency proportional to the field: 42.58 MHz per tesla for protons. A 9.4 T magnet makes a "400 MHz" spectrometer. The gap is so small that at room temperature the two states differ in population by only $\frac{h\nu}{2k_BT}\approx3\times10^{-5}$, which is why NMR needs milligrams of sample and strong magnets.</p>
<p>The useful information comes from small shifts. Electrons around each nucleus circulate in the field and partly <b>shield</b> it, so each hydrogen feels a slightly different field depending on its chemical neighbourhood. Electronegative atoms pull electron density away, deshielding the hydrogen and raising its frequency. The shift is reported in parts per million of the spectrometer frequency (the <b>chemical shift</b> δ, ppm), so it is the same on any magnet. Typical values: alkyl CH 0.9–1.5; next to C=O about 2.1; next to O 3.3–4; alkene 4.5–6.5; aromatic 6.5–8; aldehyde 9–10; carboxylic acid 10–12.</p>
<p>Three further pieces of information: the <b>number of signals</b> (distinct hydrogen environments), the <b>integral</b> (area, proportional to the number of hydrogens), and <b>splitting</b>. Why splitting? Each neighbouring hydrogen is a tiny magnet pointing up or down, slightly raising or lowering the field the observed hydrogen feels. With $n$ equivalent neighbours, the possible totals are "all up" to "all down": $n+1$ values, with weights from Pascal's triangle. Two neighbours give up-up, up-down, down-up, down-down: three lines in ratio 1:2:1 (a triplet). Three neighbours give 1:3:3:1 (a quartet). So an ethyl group shows a CH₃ triplet and a CH₂ quartet. Two-dimensional NMR maps which atoms are bonded or close in space, and is used to solve protein structures; MRI is proton NMR of water in the body.</p>

<h3>6. Putting it together</h3>
<p>The standard route: MS for the molecular mass and formula; degree of unsaturation; IR for functional groups; NMR to assemble the skeleton; then check every peak against the proposed structure. No single technique is decisive, but together they rarely leave doubt.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: solving the vial</b><p>C₃H₆O shows a strong IR peak at 1715 cm⁻¹ and no band above 3000 except C–H; the ¹H NMR has a single peak at δ 2.1 (6H). Identify it.</p>
<p>DoU = 1. The 1715 cm⁻¹ peak is a C=O, using up the unsaturation, so there is no ring or C=C, and no O–H. One NMR signal means all six hydrogens are equivalent, at the shift typical of CH₃ next to C=O, with no splitting (no neighbouring H). Two equivalent CH₃ groups on a C=O: <b>acetone</b>, CH₃COCH₃. Propanal would instead show an aldehyde H near 9.8 (a triplet, split by the CH₂), a CH₂ near 2.4 and a CH₃ triplet near 1.1, plus the aldehyde C–H pair near 2720 and 2820 cm⁻¹. Allyl alcohol would show a broad O–H near 3300 and alkene signals at 5–6 ppm.</p></div>

<div class="ex"><b>Example 2: a chlorine compound</b><p>A mass spectrum shows peaks at m/z 78 and 80 in a 3:1 ratio, and a strong fragment at 43. Suggest a structure.</p>
<p>The 3:1 pair means one chlorine. 78 − 35 = 43, the remaining fragment, which fits C₃H₇ (mass 43). So C₃H₇Cl, a chloropropane; DoU $=\frac{8-7-1}{2}=0$, so saturated. NMR would distinguish 1-chloropropane (three signals) from 2-chloropropane (two signals: a 6H doublet and a 1H septet).</p></div>

<div class="ex"><b>Example 3: measuring a concentration</b><p>NADH absorbs at 340 nm with $\varepsilon=6220$ M⁻¹cm⁻¹. A sample in a 1 cm cuvette reads $A=0.311$. What is the concentration?</p>
<p>$c=\frac{A}{\varepsilon\ell}=\frac{0.311}{6220\times1}=5.0\times10^{-5}$ M $=50$ µM. Since $10^{-0.311}=0.49$, about half the light gets through, well inside the accurate range. Enzyme assays follow NADH this way as it forms or is used up.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Counting the splitting partner as "n" for itself.</b> A CH₃ next to a CH₂ is a triplet (2 neighbours + 1), not a quartet.</p>
<p><b>Splitting by O–H protons.</b> Exchangeable O–H and N–H protons usually appear as broad singlets and do not split their neighbours.</p>
<p><b>Reading absorbance as a percentage.</b> $A=1$ means 10% transmitted, not 1% absorbed.</p>
<p><b>Expecting every vibration in the IR.</b> Only vibrations that change the dipole absorb; symmetric stretches can be invisible (they show in Raman instead).</p>
<p><b>Forgetting that the molecular ion may be weak.</b> Fragile molecules fragment; soft ionisation (electrospray) helps.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why do different spectroscopies use such different regions of the spectrum?</li>
<li>Use the spring model to explain why C–H stretches appear above 2800 cm⁻¹ and C=O near 1700.</li>
<li>Derive the Beer–Lambert law from the idea that each thin layer absorbs the same fraction.</li>
<li>Why does a CH₂ next to a CH₃ appear as a quartet?</li>
<li>How does the degree of unsaturation formula follow from the saturated count $2C+2$?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Predict the ¹H NMR of ethanol (CH₃CH₂OH).</p><details><summary>Show solution</summary><p>Three signals: CH₃ triplet near 1.2 (3H), CH₂ quartet near 3.7 (2H), OH broad singlet at 2–5 (1H, variable).</p></details></div>
<div class="prob"><p>An IR spectrum shows a strong peak at 1715 cm⁻¹ and a very broad band from 2500 to 3300. Which functional group?</p><details><summary>Show solution</summary><p>Carboxylic acid (C=O plus the very broad, hydrogen-bonded O–H).</p></details></div>
<div class="prob"><p>A DNA sample has A260 = 0.5 in a 1 cm cuvette. What is its concentration (50 µg/mL per A260 unit for dsDNA)?</p><details><summary>Show solution</summary><p>25 µg/mL.</p></details></div>
<div class="prob"><p>Find the degree of unsaturation for C₇H₈ and for C₄H₅N.</p><details><summary>Show solution</summary><p>C₇H₈: $\frac{16-8}2=4$, a benzene ring (toluene). C₄H₅N: $\frac{10+1-5}{2}=3$ (pyrrole has a ring and two C=C).</p></details></div>
<div class="prob"><p>Replacing O–H by O–D (deuterium) shifts its IR stretch from about 3600 to about what?</p><details><summary>Show solution</summary><p>$\mu$ changes from $\frac{16}{17}=0.94$ to $\frac{32}{18}=1.78$ u. $\tilde\nu\propto\frac1{\sqrt\mu}$: $3600/\sqrt{1.89}\approx2620$ cm⁻¹.</p></details></div>
<div class="prob"><p>A compound shows M and M+2 peaks of equal height at m/z 136 and 138. What does this suggest?</p><details><summary>Show solution</summary><p>One bromine. The rest weighs $136-79=57$, which fits C₄H₉: a bromobutane.</p></details></div>
<div class="prob"><p>Predict the splitting of the CH and CH₃ signals in 2-chloropropane, (CH₃)₂CHCl.</p><details><summary>Show solution</summary><p>The CH has 6 equivalent neighbours: a septet (7 lines). Each CH₃ has 1 neighbour: a doublet (6H).</p></details></div>
<div class="prob"><p>A sample transmits 25% of the light at its absorption peak. What is its absorbance? If you dilute it 4-fold, what fraction is transmitted?</p><details><summary>Show solution</summary><p>$A=\log_{10}4=0.60$. Diluted: $A=0.15$, transmitted $10^{-0.15}=71\%$.</p></details></div>
</div>
''', ['d3-14', 'd2-22'])
