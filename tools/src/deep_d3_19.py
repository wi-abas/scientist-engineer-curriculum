L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-19', 'Core', r'''
<p>A ruby is deep red; an emerald is vivid green. Remarkably, both owe their colour to the same impurity, a trace of chromium ions (Cr³⁺) replacing about 1% of the aluminium in the crystal. Pure aluminium oxide (sapphire without impurities) and pure beryl are colourless. So why does the same chromium ion look red in one stone and green in another? And why does pale blue copper sulfate solution turn a deep royal blue the moment you add ammonia, though the copper itself has not changed? The answer lies in how the atoms or molecules surrounding a metal ion reshape the energies of its d electrons. A metal ion bonded to a set of surrounding molecules or ions is a <b>coordination compound</b>. Such compounds explain the colours of gems and paints, how haemoglobin carries oxygen and why carbon monoxide is deadly, how many catalysts and anticancer drugs work, and how MRI contrast agents brighten images. This lesson builds the theory from the shapes of d orbitals.</p>

<h2>Core ideas</h2>

<h3>1. Metals and ligands: a Lewis acid–base partnership</h3>
<p>A transition-metal ion such as Cu²⁺ or Fe³⁺ has empty orbitals that can accept electron pairs: it is a <b>Lewis acid</b>. Molecules or ions with a lone pair to donate (water, ammonia, chloride, cyanide, carbon monoxide) are <b>Lewis bases</b>; bound to a metal they are called <b>ligands</b>. Each donated pair forms a coordinate bond. The number of donor atoms attached is the <b>coordination number</b>: 6 (octahedral) and 4 (tetrahedral or square planar) are the most common.</p>
<p>Formulas are bracketed to show the complex: [Co(NH₃)₆]Cl₃ is a cobalt ion with six ammonia ligands, its charge balanced by three chloride ions outside, named hexaamminecobalt(III) chloride. To find the metal's oxidation state, subtract the ligand charges from the complex's charge: in [Fe(CN)₆]³⁻, $x+6(-1)=-3$, so iron is +3. Then count d electrons: iron (group 8) as Fe³⁺ has $8-3=5$ d electrons.</p>

<h3>2. Chelates: why grabbing with two hands is so much stronger</h3>
<p>Some ligands bind through more than one atom. Ethylenediamine (en, H₂NCH₂CH₂NH₂) uses both nitrogens, so it is <b>bidentate</b>; EDTA wraps around a metal with six donor atoms. Such multi-armed ligands are <b>chelators</b> (from the Greek for "claw"), and they bind far more strongly than the equivalent number of single-armed ligands. For nickel, three ethylenediamines bind about $10^{10}$ times more strongly than six ammonias, though both attach through six similar nitrogen atoms.</p>
<p>The reason is mostly entropy, which you can see by counting particles. $[\text{Ni(NH}_3)_6]^{2+}+3\,\text{en}\to[\text{Ni(en)}_3]^{2+}+6\,\text{NH}_3$ turns 4 free particles into 7. More free particles means more ways to arrange them, so entropy rises and the reaction is favoured. There is also a kinetic picture: when one arm of a chelate lets go, the other arm keeps it close, so it almost always re-attaches. This <b>chelate effect</b> is why EDTA strips metal ions out of solutions, why chelation therapy can remove lead from the body, and why many enzymes hold their metals so firmly.</p>

<h3>3. Crystal field theory: splitting the d orbitals</h3>
<p>An isolated metal ion has five d orbitals of equal energy. Two of them, $d_{z^2}$ and $d_{x^2-y^2}$, point along the $x$, $y$ and $z$ axes. The other three, $d_{xy}$, $d_{xz}$ and $d_{yz}$, point between the axes. Now bring six ligands up along the axes to form an octahedron. Their lone pairs are negative, so an electron in an orbital pointing straight at them is repelled more than one in an orbital pointing between them. The five orbitals split into two sets:</p>
<ul><li>the <b>e_g</b> pair ($d_{z^2}$, $d_{x^2-y^2}$), pushed up in energy;</li>
<li>the <b>t₂g</b> trio ($d_{xy}$, $d_{xz}$, $d_{yz}$), lower.</li></ul>
<p>The gap is called $\Delta_o$ (o for octahedral). The average energy stays where it was, so if the three t₂g orbitals drop by $x$ and the two e_g rise by $y$, then $3x=2y$ and $x+y=\Delta_o$. Solving: t₂g sit $0.4\Delta_o$ below the average and e_g $0.6\Delta_o$ above. Each electron in t₂g therefore gains $0.4\Delta_o$ of stabilisation and each in e_g costs $0.6\Delta_o$: the <b>crystal field stabilisation energy</b>. Cr³⁺ (d³) puts all three electrons in t₂g, gaining $1.2\Delta_o$, one reason chromium(III) complexes are so stable and slow to react.</p>
<p>In a tetrahedral complex, four ligands approach between the axes, so the ordering flips (two orbitals low, three high) and the splitting is smaller, about $\frac49\Delta_o$ for the same ligands. In square-planar complexes, the $d_{x^2-y^2}$ orbital, pointing at all four ligands, is pushed very high; d⁸ ions such as Pt²⁺ and Ni²⁺ with strong ligands prefer this shape, leaving that orbital empty.</p>

<h3>4. Colour: seeing $\Delta_o$</h3>
<p>For most complexes $\Delta_o$ is 1.5–4 eV, the energy of visible or near-ultraviolet photons. An electron in t₂g can absorb a photon of energy $\Delta_o$ and jump to e_g. The solution absorbs that colour and we see the remaining light, roughly the <b>complementary colour</b>. The simplest case is [Ti(H₂O)₆]³⁺, with a single d electron. It absorbs most strongly near 500 nm (green), so $\Delta_o=\frac{1240}{500}=2.5$ eV, about 240 kJ/mol, and the solution looks purple (red plus blue transmitted).</p>
<p>Now the gems. In ruby, Cr³⁺ sits in aluminium oxide, whose oxide ions crowd it slightly more closely, giving a larger splitting: it absorbs yellow-green and violet, transmitting red. In emerald, Cr³⁺ sits in beryl, where the field is somewhat weaker, so the absorption shifts to lower energy (yellow-orange-red) and the transmitted light is green. A modest change in $\Delta_o$, from about 2.2 to 2.0 eV, changes the colour completely.</p>

<h3>5. The spectrochemical series</h3>
<p>Measuring $\Delta_o$ for one metal with different ligands gives a consistent ranking, the <b>spectrochemical series</b>:</p>
<p>I⁻ &lt; Br⁻ &lt; Cl⁻ &lt; F⁻ &lt; OH⁻ &lt; H₂O &lt; NH₃ &lt; en &lt; CN⁻ &lt; CO</p>
<p>Halides are weak-field ligands; cyanide and carbon monoxide are the strongest. The order is not simply electrostatic (neutral CO beats charged F⁻), because covalent bonding matters: CN⁻ and CO also accept electron density back from the metal's t₂g orbitals into their own empty π* orbitals (<b>back-bonding</b>), which lowers t₂g further and widens the gap. Swapping water for ammonia on copper raises $\Delta$, moving the absorption from about 800 nm toward 600 nm: the pale blue becomes deep blue-violet, which answers the second opening question.</p>

<h3>6. High spin or low spin: a competition</h3>
<p>With more than three d electrons there is a choice. Take Fe²⁺, d⁶. The fourth electron can go into an empty e_g orbital, costing $\Delta_o$, or pair up with an electron in t₂g, costing the <b>pairing energy</b> $P$ (the extra repulsion of two electrons in one orbital). Whichever is cheaper wins.</p>
<ul><li>If $\Delta_o&lt;P$ (weak-field ligands): electrons spread out, one per orbital first. Fe²⁺ becomes t₂g⁴e_g², with <b>4 unpaired electrons</b>: <b>high spin</b>. [Fe(H₂O)₆]²⁺ is high spin.</li>
<li>If $\Delta_o&gt;P$ (strong-field ligands): electrons pair in t₂g. Fe²⁺ becomes t₂g⁶, with <b>0 unpaired</b>: <b>low spin</b>. [Fe(CN)₆]⁴⁻ is low spin.</li></ul>
<p>Unpaired electrons make a compound paramagnetic (attracted to a magnet), with a spin-only magnetic moment $\sqrt{n(n+2)}$ Bohr magnetons for $n$ unpaired electrons: 4.90 for high-spin Fe²⁺, 0 for low spin. Measuring the moment tells you the spin state, and through it, roughly where $\Delta_o$ lies. Tetrahedral complexes, with their small splitting, are almost always high spin. Gadolinium(III), with seven unpaired f electrons, makes a strong MRI contrast agent because its large magnetic moment speeds up the relaxation of nearby water protons; it is held in a chelate because the free ion is toxic.</p>

<h3>7. Coordination chemistry in biology, medicine and industry</h3>
<p><b>Haemoglobin.</b> In haem, an Fe²⁺ ion is held by the four nitrogens of a porphyrin ring, with a histidine from the protein below. Oxygen binds at the sixth site. Without O₂, the iron is high spin and slightly too large to fit in the ring's plane; binding O₂ makes it low spin and smaller, so it slips into the plane, tugging the histidine and shifting the protein. That movement passes between the four subunits, making oxygen binding cooperative. Carbon monoxide, a strong-field ligand, binds the same site about 200 times more tightly than O₂, which is why it is lethal at low concentrations; cyanide instead blocks the iron in cytochrome c oxidase, halting respiration.</p>
<p><b>Drugs.</b> Cisplatin, cis-[Pt(NH₃)₂Cl₂], is square planar. Inside cells the chlorides are replaced by water, and the platinum binds two neighbouring guanine nitrogens on DNA, kinking it and triggering cell death. The trans isomer, with the chlorides opposite, cannot bridge neighbouring bases and is inactive: geometry is function. Vitamin B₁₂ is a cobalt complex and chlorophyll a magnesium complex.</p>
<p><b>Catalysis.</b> Transition-metal complexes speed up hydrogenation, polymerisation and carbon–carbon bond formation by cycling through steps such as adding a molecule across the metal (oxidative addition), swapping ligands, and releasing the product (reductive elimination). Palladium cross-coupling, which links carbon fragments to build many drugs, won the 2010 Nobel Prize.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: counting electrons and spins</b><p>For [CoF₆]³⁻ (high spin) and [Co(NH₃)₆]³⁺ (low spin), find the oxidation state, d count, configuration and unpaired electrons.</p>
<p>Both: Co is +3 ($x-6=-3$ and $x+0=+3$), and cobalt is in group 9, so d⁶. With weak-field F⁻: t₂g⁴e_g², 4 unpaired, paramagnetic. With NH₃ (stronger field, and Co³⁺ has a large $\Delta$): t₂g⁶, 0 unpaired, diamagnetic. Same metal, same oxidation state, different magnetism, decided by the ligand.</p></div>

<div class="ex"><b>Example 2: from colour to splitting</b><p>A nickel complex absorbs most strongly at 570 nm. What colour does it appear, and what is $\Delta$ in kJ/mol?</p>
<p>570 nm is yellow-green; the complement is violet-purple. $E=\frac{1240}{570}=2.18$ eV; multiply by 96.5 kJ/mol per eV: 210 kJ/mol.</p></div>

<div class="ex"><b>Example 3: crystal field stabilisation</b><p>Compare the CFSE of high-spin d⁵ and d³ ions in octahedral fields.</p>
<p>High-spin d⁵ (Fe³⁺, Mn²⁺): t₂g³e_g², so $3(-0.4)+2(0.6)=0$. No stabilisation, so these ions show no special preference for octahedral sites and their colours are pale (spin-forbidden transitions). d³ (Cr³⁺): $3(-0.4)=-1.2\Delta_o$, strongly stabilised, which explains chromium(III)'s inertness.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Forgetting to subtract ligand charges.</b> The oxidation state comes from the complex's overall charge minus the ligands' charges.</p>
<p><b>Saying the complex has the colour it absorbs.</b> You see the transmitted, roughly complementary colour.</p>
<p><b>Ranking ligands by charge alone.</b> CO and CN⁻ are strong-field because of back-bonding, not charge.</p>
<p><b>Assuming all d⁶ complexes are diamagnetic.</b> Weak-field d⁶ complexes are high spin with four unpaired electrons.</p>
<p><b>Applying octahedral splitting to tetrahedral complexes.</b> The order flips and the gap is about $\frac49$ as large.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why are the e_g orbitals raised in an octahedral field?</li>
<li>Derive the $-0.4\Delta_o$ and $+0.6\Delta_o$ energies from the barycentre rule.</li>
<li>Why does the same Cr³⁺ ion give red ruby and green emerald?</li>
<li>Explain the high-spin/low-spin choice as a competition between $\Delta_o$ and pairing energy.</li>
<li>Why is the chelate effect largely about entropy?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What is the oxidation state of Fe in [Fe(CN)₆]³⁻ and in [Fe(H₂O)₆]²⁺?</p><details><summary>Show solution</summary><p>$x-6=-3\Rightarrow+3$. Water is neutral, so +2.</p></details></div>
<div class="prob"><p>Fe³⁺ (d⁵) in an octahedral field: how many unpaired electrons in high spin and in low spin?</p><details><summary>Show solution</summary><p>High spin: 5 (t₂g³e_g²). Low spin: 1 (t₂g⁵).</p></details></div>
<div class="prob"><p>Replacing water ligands with ammonia makes a copper solution deeper blue-violet. What happened to $\Delta_o$?</p><details><summary>Show solution</summary><p>NH₃ is a stronger-field ligand, so $\Delta_o$ increased and the absorption moved to shorter wavelength.</p></details></div>
<div class="prob"><p>How many d electrons do Mn²⁺, Ni²⁺ and Zn²⁺ have? Which of their complexes are colourless, and why?</p><details><summary>Show solution</summary><p>Mn²⁺ d⁵, Ni²⁺ d⁸, Zn²⁺ d¹⁰. Zn²⁺ complexes are colourless: with a full d shell there is no empty e_g orbital to jump into. (High-spin Mn²⁺ is very pale for a subtler reason: its transitions require a spin flip.)</p></details></div>
<div class="prob"><p>Find the spin-only magnetic moment of high-spin Mn²⁺.</p><details><summary>Show solution</summary><p>5 unpaired: $\sqrt{5\times7}=\sqrt{35}=5.92$ Bohr magnetons.</p></details></div>
<div class="prob"><p>Calculate the CFSE (ignoring pairing energy) of low-spin d⁶ in units of $\Delta_o$.</p><details><summary>Show solution</summary><p>t₂g⁶: $6\times(-0.4)=-2.4\Delta_o$. That large stabilisation is why low-spin Co³⁺ complexes are so inert.</p></details></div>
<div class="prob"><p>Why does EDTA bind Ca²⁺ much more strongly than six separate water molecules?</p><details><summary>Show solution</summary><p>Chelate effect: one EDTA releases six waters, increasing the number of free particles (entropy gain), and its connected arms re-bind quickly if one detaches.</p></details></div>
<div class="prob"><p>A complex absorbs at 430 nm. Estimate $\Delta$ in eV and kJ/mol and its colour.</p><details><summary>Show solution</summary><p>$\frac{1240}{430}=2.88$ eV, 278 kJ/mol. It absorbs violet-blue, so appears yellow.</p></details></div>
</div>
''', ['d3-18'])
