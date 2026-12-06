L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d3-1', 'Foundation', r'''
<p>Chemistry is the behaviour of electrons around nuclei. Everything about how an element reacts (what it bonds to, its charge in compounds, its colour) follows from how its electrons are arranged. This lesson gives you that arrangement.</p>
<h2>Core ideas</h2>
<h3>Inside the atom</h3>
<p>A tiny dense nucleus of protons (charge +1) and neutrons (0), surrounded by electrons (−1) occupying a volume ~100,000 times wider. The <b>atomic number</b> $Z$ (protons) defines the element. The <b>mass number</b> $A$ = protons + neutrons; isotopes differ in neutrons (C-12, C-13, C-14). Atomic masses on the periodic table are weighted averages over natural isotopes, in daltons (1 Da ≈ mass of a nucleon). Ions have gained or lost electrons.</p>
<h3>Orbitals</h3>
<p>Quantum mechanics says electrons occupy <b>orbitals</b>: regions where an electron is likely to be found, each holding at most two electrons with opposite spins. Orbitals are labelled by shell $n$ (1, 2, 3…) and type: s (spherical, 1 per shell), p (dumbbells, 3), d (5), f (7). So shells hold 2, 8, 18, 32 electrons.</p>
<h3>Filling order</h3>
<p>Electrons fill the lowest available energy first (Aufbau): 1s, 2s, 2p, 3s, 3p, 4s, 3d, 4p, 5s, 4d, 5p, 6s, 4f, 5d, 6p… (follow the diagonal "n + ℓ" rule, or just read the periodic table left to right, row by row). Within a set of equal-energy orbitals, electrons spread out with parallel spins before pairing (Hund's rule).</p>
<table><tr><th>Element</th><th>Configuration</th></tr>
<tr><td>C (6)</td><td>1s² 2s² 2p²</td></tr>
<tr><td>O (8)</td><td>1s² 2s² 2p⁴</td></tr>
<tr><td>Na (11)</td><td>[Ne] 3s¹</td></tr>
<tr><td>Cl (17)</td><td>[Ne] 3s² 3p⁵</td></tr>
<tr><td>Fe (26)</td><td>[Ar] 4s² 3d⁶</td></tr>
<tr><td>Cu (29)</td><td>[Ar] 4s¹ 3d¹⁰ (exception: full d is extra stable)</td></tr></table>
<h3>Valence electrons</h3>
<p>The outermost electrons do the chemistry. Atoms tend toward the stable configuration of a noble gas (a full outer s and p: an "octet"), by losing, gaining or sharing electrons. Sodium (one valence electron) easily loses it to become Na⁺; chlorine (seven) gains one to become Cl⁻. That's why they react violently to form table salt.</p>
<h3>Evidence: spectra</h3>
<p>Each element absorbs and emits light at characteristic wavelengths, corresponding to electrons jumping between energy levels. Flame tests (sodium yellow, copper green) and atomic absorption spectroscopy identify elements this way.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How many protons, neutrons and electrons in ⁵⁶Fe³⁺?</p><details><summary>Show solution</summary><p>26 protons, 30 neutrons, 23 electrons.</p></details></div>
<div class="prob"><p>Write the configuration of sulfur and of S²⁻.</p><details><summary>Show solution</summary><p>S: [Ne] 3s² 3p⁴. S²⁻: [Ne] 3s² 3p⁶ = [Ar].</p></details></div>
<div class="prob"><p>Chlorine is 75.8% Cl-35 (34.97 Da) and 24.2% Cl-37 (36.97 Da). Average atomic mass?</p><details><summary>Show solution</summary><p>$0.758(34.97)+0.242(36.97)=35.45$ Da.</p></details></div>
<div class="prob"><p>How many unpaired electrons in oxygen? In Fe²⁺ ([Ar] 3d⁶)?</p><details><summary>Show solution</summary><p>O: 2 (2p⁴ = one pair + two singles). Fe²⁺: 4 (five d orbitals, six electrons: one pair, four singles).</p></details></div>
</div>
''', ['d2-21'])

add('d3-2', 'Foundation', r'''
<p>The periodic table organises all elements so that position predicts behaviour. Learn to read it and you can predict reactivity, ion charges, bond types, sizes and much more without memorising each element.</p>
<h2>Core ideas</h2>
<h3>Structure</h3>
<p>Rows (<b>periods</b>) correspond to electron shells; columns (<b>groups</b>) share valence configurations and hence chemistry. Blocks: s (groups 1–2), p (13–18), d (transition metals), f (lanthanides, actinides). Key families: alkali metals (group 1: very reactive, +1 ions), alkaline earths (2: +2), halogens (17: reactive non-metals, −1 ions), noble gases (18: nearly inert). Metals on the left, non-metals upper right, metalloids (B, Si, Ge, As) along the staircase.</p>
<h3>Effective nuclear charge</h3>
<p>The key to all trends. Inner electrons shield outer ones from the nucleus. Across a period, protons are added but shielding barely grows, so outer electrons feel a stronger pull ($Z_{\text{eff}}$ rises). Down a group, new shells are added farther out.</p>
<h3>The trends</h3>
<table><tr><th>Property</th><th>Across a period →</th><th>Down a group ↓</th></tr>
<tr><td>Atomic radius</td><td>decreases</td><td>increases</td></tr>
<tr><td>Ionisation energy (remove an electron)</td><td>increases</td><td>decreases</td></tr>
<tr><td>Electronegativity (pull on bonding electrons)</td><td>increases</td><td>decreases</td></tr>
<tr><td>Metallic character</td><td>decreases</td><td>increases</td></tr></table>
<p>Fluorine is the most electronegative element (3.98 on the Pauling scale); caesium and francium the least. Electronegativity differences decide bond type: big difference (&gt; ~1.7) is ionic, moderate is polar covalent, small is non-polar covalent.</p>
<h3>Ions and their charges</h3>
<p>Main-group elements form ions reaching noble-gas configurations: Na⁺, Mg²⁺, Al³⁺, O²⁻, Cl⁻. Cations are smaller than their atoms; anions larger. Transition metals form several charges (Fe²⁺/Fe³⁺, Cu⁺/Cu²⁺), which is why they're good at redox chemistry and catalysis, and why they're at the heart of enzymes (iron in haemoglobin, zinc in many enzymes, magnesium in chlorophyll).</p>
<h3>Irregularities worth knowing</h3>
<p>Ionisation energy dips from N to O (pairing repulsion in O's 2p) and from Be to B (2p is higher than 2s). Successive ionisation energies jump sharply once a noble-gas core is reached, revealing the number of valence electrons.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Rank by radius: Na, Mg, K, Cl.</p><details><summary>Show solution</summary><p>K &gt; Na &gt; Mg &gt; Cl.</p></details></div>
<div class="prob"><p>Predict the formula of the compound of aluminium and oxygen.</p><details><summary>Show solution</summary><p>Al³⁺ and O²⁻: Al₂O₃.</p></details></div>
<div class="prob"><p>Element X has ionisation energies 738, 1451, 7733 kJ/mol. Which group?</p><details><summary>Show solution</summary><p>The jump after the second means two valence electrons: group 2 (it's magnesium).</p></details></div>
<div class="prob"><p>Is the bond in HCl ionic or covalent? (H 2.20, Cl 3.16)</p><details><summary>Show solution</summary><p>Difference 0.96: polar covalent, with partial negative charge on Cl.</p></details></div>
</div>
''', ['d3-1'])

add('d3-3', 'Foundation', r'''
<p>Atoms bond to lower their energy. The kind of bond and the 3D shape of the molecule determine nearly everything: boiling point, solubility, reactivity, and in biology whether a drug fits its target.</p>
<h2>Core ideas</h2>
<h3>Bond types</h3>
<ul><li><b>Ionic:</b> electrons transferred; ions held by electrostatic attraction in a lattice (NaCl). High melting points, conduct when molten or dissolved.</li>
<li><b>Covalent:</b> electron pairs shared between non-metals. Single, double, triple bonds: more shared pairs means shorter and stronger. Polar when electronegativities differ.</li>
<li><b>Metallic:</b> a "sea" of delocalised electrons around cations. Conductive, malleable.</li></ul>
<h3>Lewis structures</h3>
<ol><li>Count total valence electrons (adjust for charge).</li>
<li>Connect atoms with single bonds (least electronegative atom central, H always terminal).</li>
<li>Complete octets on outer atoms, then put leftovers on the central atom.</li>
<li>If the central atom lacks an octet, form double or triple bonds.</li>
<li>Check formal charges (valence − nonbonding − ½ bonding); prefer structures with charges near zero.</li></ol>
<p>When several valid structures exist (ozone, benzene, carboxylates), the real molecule is a <b>resonance hybrid</b>: electrons delocalised over several atoms, which adds stability.</p>
<h3>VSEPR: predicting shape</h3>
<p>Electron domains (bonds and lone pairs) around a central atom repel and spread out as far as possible.</p>
<table><tr><th>Domains</th><th>Lone pairs</th><th>Shape</th><th>Angle</th><th>Example</th></tr>
<tr><td>2</td><td>0</td><td>linear</td><td>180°</td><td>CO₂</td></tr>
<tr><td>3</td><td>0</td><td>trigonal planar</td><td>120°</td><td>BF₃</td></tr>
<tr><td>4</td><td>0</td><td>tetrahedral</td><td>109.5°</td><td>CH₄</td></tr>
<tr><td>4</td><td>1</td><td>trigonal pyramidal</td><td>~107°</td><td>NH₃</td></tr>
<tr><td>4</td><td>2</td><td>bent</td><td>~104.5°</td><td>H₂O</td></tr>
<tr><td>5</td><td>0</td><td>trigonal bipyramidal</td><td>90°, 120°</td><td>PCl₅</td></tr>
<tr><td>6</td><td>0</td><td>octahedral</td><td>90°</td><td>SF₆</td></tr></table>
<p>Lone pairs repel more than bonds, squeezing angles. Water's bent shape makes it polar, which makes life's chemistry possible.</p>
<h3>Hybridisation</h3>
<p>Atomic orbitals mix to match the geometry: sp³ (tetrahedral), sp² (trigonal planar, leaving one p for a π bond), sp (linear, two p orbitals for two π bonds). A σ bond is head-on overlap (free rotation); a π bond is side-by-side overlap (no rotation, so double bonds lock geometry and create cis/trans isomers).</p>
<h3>Polarity</h3>
<p>A molecule is polar if bond dipoles don't cancel. CO₂ has polar bonds but is linear, so non-polar; H₂O is bent, so polar. Polarity governs solubility ("like dissolves like").</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Draw the Lewis structure of CO₂ and give its shape.</p><details><summary>Show solution</summary><p>16 valence electrons: O=C=O with two lone pairs on each O. Linear, 180°.</p></details></div>
<div class="prob"><p>Shape and polarity of NH₃ and BF₃?</p><details><summary>Show solution</summary><p>NH₃: pyramidal, polar. BF₃: trigonal planar, non-polar (dipoles cancel).</p></details></div>
<div class="prob"><p>Hybridisation of each carbon in ethene (C₂H₄) and ethyne (C₂H₂)?</p><details><summary>Show solution</summary><p>sp² in ethene (one σ + one π between carbons); sp in ethyne (one σ + two π).</p></details></div>
<div class="prob"><p>Why is the carbonate ion's C–O bond length the same for all three oxygens?</p><details><summary>Show solution</summary><p>Resonance: the double bond is delocalised over the three positions; each C–O has bond order 4/3.</p></details></div>
</div>
''', ['d3-2'])

add('d3-4', 'Foundation', r'''
<p>Intermolecular forces are the attractions <em>between</em> molecules. They're much weaker than bonds, but they decide boiling points, solubility, surface tension, how proteins fold, how DNA's strands pair and how drugs bind.</p>
<h2>Core ideas</h2>
<h3>The forces, weakest to strongest (typical)</h3>
<ul><li><b>London dispersion:</b> momentary fluctuations in electron clouds create temporary dipoles that induce dipoles in neighbours. Present in all molecules; grows with size and surface area (more electrons, more polarisable). Why iodine is solid and fluorine a gas, and how geckos stick to walls.</li>
<li><b>Dipole–dipole:</b> between polar molecules; partial charges attract.</li>
<li><b>Hydrogen bonds:</b> a hydrogen on N, O or F (a donor) attracted to a lone pair on another N, O or F (an acceptor). ~5–30 kJ/mol, about 5–10% of a covalent bond. Directional.</li>
<li><b>Ion–dipole:</b> ions surrounded by polar solvent molecules (salt dissolving in water).</li></ul>
<p>Covalent bonds are ~150–500 kJ/mol; thermal energy at room temperature ($RT$) is ~2.5 kJ/mol. Weak forces in large numbers add up, and their weakness lets biological structures assemble and come apart reversibly.</p>
<h3>Consequences</h3>
<ul><li><b>Boiling points:</b> water (18 g/mol) boils at 100 °C while methane (16 g/mol) boils at −162 °C, because of hydrogen bonding.</li>
<li><b>Ice floats:</b> hydrogen bonds hold ice in an open lattice less dense than liquid water.</li>
<li><b>Solubility:</b> like dissolves like. Polar and ionic substances dissolve in water; non-polar in oil.</li>
<li><b>The hydrophobic effect:</b> non-polar molecules cluster in water not because they attract each other strongly but because it frees water to hydrogen-bond more (an entropy effect). It drives protein folding, membrane formation and soap micelles.</li></ul>
<h3>In biology</h3>
<p>DNA's base pairs: A–T with 2 hydrogen bonds, G–C with 3, so GC-rich DNA melts at higher temperature. Protein secondary structures (α-helices, β-sheets) are held by backbone hydrogen bonds. Drug binding combines hydrogen bonds, hydrophobic contacts, ionic interactions and shape complementarity.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Rank by boiling point: CH₄, H₂O, H₂S, and explain.</p><details><summary>Show solution</summary><p>CH₄ &lt; H₂S &lt; H₂O. H₂S is polar with more dispersion than CH₄; H₂O has hydrogen bonds.</p></details></div>
<div class="prob"><p>Why does ethanol mix with water but hexane doesn't?</p><details><summary>Show solution</summary><p>Ethanol's OH hydrogen-bonds with water; hexane is non-polar and can't, so mixing would disrupt water's hydrogen-bond network.</p></details></div>
<div class="prob"><p>Which has the higher boiling point, n-pentane or neopentane (same formula)? Why?</p><details><summary>Show solution</summary><p>n-Pentane (36 °C vs 9.5 °C): its long chain has more surface contact, so stronger dispersion forces.</p></details></div>
</div>
''', ['d3-3'])

add('d3-5', 'Foundation', r'''
<p>Stoichiometry is chemical accounting: how much of each substance reacts and is produced. It's the everyday maths of the lab: making solutions, scaling reactions, predicting yields and dosing drugs.</p>
<h2>Core ideas</h2>
<h3>The mole</h3>
<p>One mole is $6.022\times10^{23}$ particles (Avogadro's number $N_A$). Its usefulness: the molar mass in g/mol equals the atomic or molecular mass in daltons. Water is 18.02 g/mol, so 18.02 g of water contains $N_A$ molecules.</p>
$$n=\frac{m}{M}\qquad N=nN_A$$
<h3>Balancing equations</h3>
<p>Atoms are conserved, so equations must balance. Adjust coefficients (never subscripts). Balance the most complex molecule's elements first, leave H and O (or free elements) for last:</p>
$$\text{C}_6\text{H}_{12}\text{O}_6+6\,\text{O}_2\to6\,\text{CO}_2+6\,\text{H}_2\text{O}$$
<p>Coefficients are mole ratios: 1 mol of glucose reacts with 6 mol O₂.</p>
<h3>The standard calculation</h3>
<p>grams of A → moles of A → (mole ratio) → moles of B → grams of B.</p>
<h3>Limiting reagent and yield</h3>
<p>The reactant that runs out first limits how much product forms. Compute the product each reactant could make; the smallest wins. <b>Percent yield</b> = actual/theoretical × 100%. In multi-step synthesis, yields multiply: five steps at 80% give 33% overall.</p>
<h3>Empirical and molecular formulas</h3>
<p>From mass percentages: convert to moles of each element, divide by the smallest, scale to whole numbers. The molecular formula is a whole-number multiple, found from the molar mass (e.g. by mass spectrometry).</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>10.0 g of H₂ reacts with 64.0 g of O₂. How much water forms?</p>
<p>$2\text{H}_2+\text{O}_2\to2\text{H}_2\text{O}$. H₂: 4.96 mol (could make 4.96 mol water). O₂: 2.00 mol (could make 4.00 mol). O₂ limits: 4.00 mol × 18.02 = 72.1 g of water; 1.0 g of H₂ is left over.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How many molecules are in 1.00 g of caffeine (C₈H₁₀N₄O₂, 194.2 g/mol)?</p><details><summary>Show solution</summary><p>$\frac{1}{194.2}\times6.022\times10^{23}=3.10\times10^{21}$.</p></details></div>
<div class="prob"><p>Balance: Fe + O₂ → Fe₂O₃.</p><details><summary>Show solution</summary><p>4Fe + 3O₂ → 2Fe₂O₃.</p></details></div>
<div class="prob"><p>A compound is 40.0% C, 6.7% H, 53.3% O, molar mass 180 g/mol. Formula?</p><details><summary>Show solution</summary><p>Moles per 100 g: C 3.33, H 6.65, O 3.33 → CH₂O (30 g/mol). ×6: C₆H₁₂O₆.</p></details></div>
<div class="prob"><p>Burning 1.00 kg of octane (C₈H₁₈) produces how much CO₂?</p><details><summary>Show solution</summary><p>2C₈H₁₈ + 25O₂ → 16CO₂ + 18H₂O. 8.75 mol octane → 70.0 mol CO₂ × 44.01 = 3.08 kg.</p></details></div>
</div>
''', ['d3-1', 'd1-1'])

add('d3-6', 'Foundation', r'''
<p>Most chemistry and all of biology happens in solution. Preparing solutions accurately, and converting between concentration units, is a daily lab skill where small mistakes ruin experiments.</p>
<h2>Core ideas</h2>
<h3>Concentration units</h3>
<table><tr><th>Unit</th><th>Definition</th><th>Use</th></tr>
<tr><td>Molarity (M)</td><td>mol solute / L solution</td><td>most lab work</td></tr>
<tr><td>Molality (m)</td><td>mol solute / kg solvent</td><td>temperature-independent; colligative properties</td></tr>
<tr><td>Mass percent (w/w), w/v</td><td>g per 100 g, or g per 100 mL</td><td>commercial reagents, media</td></tr>
<tr><td>ppm, ppb</td><td>parts per million / billion</td><td>trace contaminants</td></tr>
<tr><td>Mole fraction</td><td>mol component / total mol</td><td>gas mixtures, thermodynamics</td></tr>
<tr><td>mg/mL, µg/mL</td><td>mass per volume</td><td>proteins, drugs</td></tr></table>
<p>Biology uses mM, µM, nM: a drug might bind its target at 10 nM.</p>
<h3>Making a solution</h3>
<p>Mass needed = molarity × volume × molar mass. For 250 mL of 0.15 M NaCl (58.44 g/mol): $0.15\times0.250\times58.44=2.19$ g. Dissolve in less than the final volume, then make up to the mark in a volumetric flask.</p>
<h3>Dilution</h3>
<p>Moles of solute don't change when you add solvent: $C_1V_1=C_2V_2$. Serial dilutions (e.g. 1:10 repeatedly) make standard curves spanning orders of magnitude. Stock solutions are stored concentrated ("10× buffer") and diluted for use.</p>
<h3>Solubility</h3>
<p>The maximum amount that dissolves at a given temperature. Most solids dissolve better when hot; gases worse (warm soda goes flat; fish suffer in warm water). Henry's law: dissolved gas ∝ its partial pressure (why divers get the bends).</p>
<h3>Colligative properties</h3>
<p>Depend on the number of dissolved particles, not their identity: boiling-point elevation, freezing-point depression ($\Delta T_f=iK_fm$; salt on icy roads), and <b>osmotic pressure</b> $\Pi=iMRT$. The van 't Hoff factor $i$ counts particles per formula unit (NaCl → 2). Osmosis is central to physiology: red blood cells swell and burst in pure water and shrivel in concentrated salt; IV fluids are isotonic (~0.9% NaCl, ~300 mOsm/L).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How do you make 500 mL of 50 mM Tris from a 1 M stock?</p><details><summary>Show solution</summary><p>$V_1=\frac{0.05\times500}{1}=25$ mL of stock, made up to 500 mL.</p></details></div>
<div class="prob"><p>Convert 5 mg/mL of a 50 kDa protein to µM.</p><details><summary>Show solution</summary><p>5 g/L ÷ 50,000 g/mol = $10^{-4}$ M = 100 µM.</p></details></div>
<div class="prob"><p>Osmotic pressure of 0.15 M NaCl at 37 °C?</p><details><summary>Show solution</summary><p>$2\times0.15\times0.08206\times310=7.6$ atm.</p></details></div>
<div class="prob"><p>A 1:10 serial dilution repeated 6 times from 1 mM gives what concentration?</p><details><summary>Show solution</summary><p>$10^{-3}\times10^{-6}=1$ nM.</p></details></div>
</div>
''', ['d3-5'])

add('d3-7', 'Foundation', r'''
<p>Acid–base chemistry controls enzyme activity, blood chemistry, drug absorption, soil fertility and countless lab procedures. Buffers keep pH stable, and your blood depends on them every second.</p>
<h2>Core ideas</h2>
<h3>Definitions</h3>
<p><b>Brønsted–Lowry:</b> an acid donates a proton (H⁺), a base accepts one. Each acid has a conjugate base: $\text{HA}\rightleftharpoons\text{H}^++\text{A}^-$. <b>Lewis:</b> an acid accepts an electron pair, a base donates one (broader, covers metal ions).</p>
<h3>pH</h3>
<p>$\text{pH}=-\log_{10}[\text{H}^+]$. Water self-ionises: $[\text{H}^+][\text{OH}^-]=K_w=10^{-14}$ at 25 °C, so neutral is pH 7 and pH + pOH = 14. Each pH unit is a 10× change. Blood is 7.35–7.45; stomach acid ~1.5–2; lysosomes ~4.5.</p>
<h3>Strong and weak</h3>
<p>Strong acids (HCl, H₂SO₄, HNO₃) dissociate completely: 0.01 M HCl has pH 2. Weak acids (acetic acid, carbonic acid, amino-acid side chains) dissociate partially, described by</p>
$$K_a=\frac{[\text{H}^+][\text{A}^-]}{[\text{HA}]},\qquad\text{p}K_a=-\log K_a.$$
<p>Lower pKa means stronger acid. For a weak acid at concentration $C$, $[\text{H}^+]\approx\sqrt{K_aC}$.</p>
<h3>The Henderson–Hasselbalch equation</h3>
$$\text{pH}=\text{p}K_a+\log\frac{[\text{A}^-]}{[\text{HA}]}$$
<p>When pH = pKa, the acid is half dissociated. Each pH unit above pKa means 10× more A⁻. This tells you the charge state of any ionisable group: a carboxylic acid (pKa ~4) is deprotonated and negative at pH 7.4; an amine (pKa ~10) is protonated and positive. Drug absorption depends on this, since neutral forms cross membranes more easily.</p>
<h3>Buffers</h3>
<p>A mixture of a weak acid and its conjugate base resists pH change: added H⁺ is mopped up by A⁻, added OH⁻ by HA. Buffering is best within ±1 of the pKa. Common lab buffers: phosphate (pKa 7.2), Tris (8.1), HEPES (7.5), acetate (4.76). Blood uses bicarbonate (CO₂ + H₂O ⇌ H₂CO₃ ⇌ H⁺ + HCO₃⁻), with lungs and kidneys adjusting the ratio.</p>
<h3>Titration</h3>
<p>Adding base of known concentration to an acid until neutralised. The curve's shape tells you the acid's strength and pKa:</p>
<div class="viz" data-viz="titration"></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>pH of 0.001 M NaOH?</p><details><summary>Show solution</summary><p>pOH 3, pH 11.</p></details></div>
<div class="prob"><p>pH of 0.1 M acetic acid (pKa 4.76)?</p><details><summary>Show solution</summary><p>$[\text{H}^+]=\sqrt{1.74\times10^{-5}\times0.1}=1.32\times10^{-3}$; pH 2.88.</p></details></div>
<div class="prob"><p>What ratio of Na₂HPO₄ to NaH₂PO₄ gives pH 7.4 (pKa 7.2)?</p><details><summary>Show solution</summary><p>$10^{0.2}=1.58$: 1.58 to 1.</p></details></div>
<div class="prob"><p>A drug is a weak base with pKa 9. What fraction is uncharged at pH 7.4?</p><details><summary>Show solution</summary><p>For a base, $\frac{[\text{B}]}{[\text{BH}^+]}=10^{\text{pH}-\text{pKa}}=10^{-1.6}=0.025$; about 2.5% neutral.</p></details></div>
</div>
''', ['d3-6', 'd1-7'])

add('d3-8', 'Core', r'''
<p>Many reactions don't go to completion: they reach a balance where forward and reverse rates are equal. Equilibrium tells you where that balance lies and how to shift it, from industrial ammonia synthesis to oxygen binding in your blood and drug–receptor occupancy.</p>
<h2>Core ideas</h2>
<h3>Dynamic equilibrium and K</h3>
<p>For $a\text{A}+b\text{B}\rightleftharpoons c\text{C}+d\text{D}$, at equilibrium</p>
$$K=\frac{[\text{C}]^c[\text{D}]^d}{[\text{A}]^a[\text{B}]^b}.$$
<p>(Pure solids and liquids are omitted; gases can use partial pressures, $K_p$.) $K\gg1$: products favoured. $K\ll1$: reactants favoured. $K$ depends only on temperature.</p>
<h3>Reaction quotient Q</h3>
<p>Same expression with current concentrations. If $Q&lt;K$ the reaction proceeds forward; $Q&gt;K$, backward; $Q=K$, at equilibrium.</p>
<h3>Le Chatelier's principle</h3>
<p>A system at equilibrium responds to a disturbance by partially counteracting it:</p>
<ul><li>Add reactant (or remove product): shifts toward products.</li>
<li>Increase pressure: shifts toward fewer gas molecules.</li>
<li>Raise temperature: shifts in the endothermic direction (and changes $K$).</li>
<li>A catalyst speeds both directions equally: no shift, just faster arrival.</li></ul>
<p>Haber process (N₂ + 3H₂ ⇌ 2NH₃, exothermic): high pressure favours ammonia; lower temperature would too, but is too slow, so a compromise of ~450 °C with an iron catalyst and recycling unreacted gas. It feeds about half the world's population via fertiliser.</p>
<h3>Solving equilibrium problems: ICE tables</h3>
<p>Initial, Change, Equilibrium concentrations in terms of an unknown $x$; substitute into $K$; solve (often a quadratic, or approximate if $x$ is small).</p>
<h3>Connection to thermodynamics</h3>
$$\Delta G^\circ=-RT\ln K,\qquad\Delta G=\Delta G^\circ+RT\ln Q$$
<p>Every 5.7 kJ/mol of $\Delta G^\circ$ at 25 °C changes $K$ by a factor of 10. Van 't Hoff: $\ln K$ varies linearly with $1/T$ with slope $-\Delta H^\circ/R$.</p>
<h3>Binding equilibria in biology</h3>
<p>Ligand binding to a protein: $\text{P}+\text{L}\rightleftharpoons\text{PL}$ with dissociation constant $K_d=\frac{[\text{P}][\text{L}]}{[\text{PL}]}$. Fraction bound $=\frac{[\text{L}]}{K_d+[\text{L}]}$: half occupied when $[\text{L}]=K_d$. Antibodies have $K_d$ ~ nM to pM; that's how drug potency is reported.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>For H₂ + I₂ ⇌ 2HI, $K=50$. Start with 1 M each of H₂ and I₂. Equilibrium [HI]?</p><details><summary>Show solution</summary><p>$\frac{(2x)^2}{(1-x)^2}=50\Rightarrow\frac{2x}{1-x}=7.07\Rightarrow x=0.78$; [HI] = 1.56 M.</p></details></div>
<div class="prob"><p>N₂O₄ ⇌ 2NO₂ (endothermic). What do higher temperature and higher pressure each do?</p><details><summary>Show solution</summary><p>Higher T: more NO₂ (brown). Higher P: more N₂O₄ (fewer molecules).</p></details></div>
<div class="prob"><p>$\Delta G^\circ=-20$ kJ/mol at 298 K. Find $K$.</p><details><summary>Show solution</summary><p>$K=e^{20000/(8.314\times298)}=e^{8.07}\approx3200$.</p></details></div>
<div class="prob"><p>A drug has $K_d=5$ nM. What concentration gives 90% receptor occupancy?</p><details><summary>Show solution</summary><p>$\frac{L}{5+L}=0.9\Rightarrow L=45$ nM.</p></details></div>
</div>
''', ['d3-6', 'd1-7'])

add('d3-9', 'Core', r'''
<p>Thermodynamics says whether a reaction can happen; kinetics says how fast. Rates decide whether a drug lasts hours or minutes, whether food spoils, and how industrial processes are designed. Catalysts, including enzymes, are how chemistry is sped up.</p>
<h2>Core ideas</h2>
<h3>Rate laws</h3>
<p>Rate = $k[\text{A}]^m[\text{B}]^n$. The orders $m,n$ are found experimentally, not from the balanced equation. Integrated forms:</p>
<table><tr><th>Order</th><th>Rate law</th><th>Concentration</th><th>Half-life</th></tr>
<tr><td>0</td><td>$k$</td><td>$[\text{A}]_0-kt$</td><td>$[\text{A}]_0/2k$</td></tr>
<tr><td>1</td><td>$k[\text{A}]$</td><td>$[\text{A}]_0e^{-kt}$</td><td>$\ln2/k$ (constant)</td></tr>
<tr><td>2</td><td>$k[\text{A}]^2$</td><td>$\frac{1}{[\text{A}]}=\frac{1}{[\text{A}]_0}+kt$</td><td>$1/k[\text{A}]_0$</td></tr></table>
<p>Identify the order by which plot is linear: $[\text{A}]$, $\ln[\text{A}]$ or $1/[\text{A}]$ versus time. Radioactive decay and most drug elimination are first order.</p>
<h3>Mechanisms</h3>
<p>Overall reactions happen in elementary steps. The slowest step is <b>rate-determining</b>. Intermediates form and are consumed:</p>
<div class="viz" data-viz="kinetics"></div>
<h3>Temperature: the Arrhenius equation</h3>
$$k=Ae^{-E_a/RT}$$
<p>Only collisions with enough energy (activation energy $E_a$) and the right orientation react. The fraction of molecules above $E_a$ grows steeply with temperature; for $E_a\approx50$ kJ/mol near room temperature, +10 °C roughly doubles the rate. Plot $\ln k$ vs $1/T$: the slope is $-E_a/R$.</p>
<div class="viz" data-viz="arrhenius"></div>
<h3>Transition state theory</h3>
<p>Reactants pass through a high-energy <b>transition state</b> at the top of the energy barrier. The Eyring equation relates the rate to the free energy of activation. Reaction coordinate diagrams show reactants, transition states, intermediates and products.</p>
<h3>Catalysis</h3>
<p>A catalyst offers an alternative pathway with a lower $E_a$ and isn't consumed. It doesn't change $K$ or $\Delta G$. Homogeneous catalysts are in the same phase (acids, organometallic complexes); heterogeneous are surfaces (platinum in catalytic converters, iron in Haber). <b>Enzymes</b> are protein catalysts accelerating reactions by up to $10^{17}$-fold by binding the transition state tightly; see enzyme kinetics in biology.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A first-order reaction has $k=0.023$ min⁻¹. Half-life? Time to 10% remaining?</p><details><summary>Show solution</summary><p>30 min. $t=\ln10/k=100$ min.</p></details></div>
<div class="prob"><p>Doubling [A] quadruples the rate. Order in A?</p><details><summary>Show solution</summary><p>Second order.</p></details></div>
<div class="prob"><p>A rate doubles from 25 °C to 35 °C. Estimate $E_a$.</p><details><summary>Show solution</summary><p>$\ln2=\frac{E_a}{R}\left(\frac1{298}-\frac1{308}\right)\Rightarrow E_a=52.9$ kJ/mol.</p></details></div>
<div class="prob"><p>Does a catalyst change the equilibrium yield? Why or why not?</p><details><summary>Show solution</summary><p>No: it lowers the barrier for forward and reverse equally, so $K$ is unchanged; equilibrium is just reached faster.</p></details></div>
</div>
''', ['d3-8', 'd1-32'])

add('d3-10', 'Core', r'''
<p>Redox reactions move electrons from one species to another. They power batteries and fuel cells, corrode metals, run cellular respiration and photosynthesis, and underlie electroplating, sensors and electrolysis.</p>
<h2>Core ideas</h2>
<h3>Oxidation and reduction</h3>
<p><b>Oxidation</b> is loss of electrons, <b>reduction</b> is gain ("OIL RIG"). They always happen together. The <b>reducing agent</b> gets oxidised; the <b>oxidising agent</b> gets reduced.</p>
<h3>Oxidation states</h3>
<p>Bookkeeping charges assuming bonds were ionic. Rules: elements = 0; monatomic ions = their charge; O usually −2; H usually +1; F always −1; the sum equals the overall charge. Carbon ranges from −4 (CH₄) to +4 (CO₂): burning fuel and respiration oxidise carbon.</p>
<h3>Balancing redox equations (half-reaction method)</h3>
<ol><li>Split into oxidation and reduction halves.</li><li>Balance atoms other than O and H.</li><li>Balance O with H₂O, H with H⁺ (in base, then add OH⁻ to both sides).</li><li>Balance charge with electrons.</li><li>Multiply so electrons cancel; add.</li></ol>
<h3>Electrochemical cells</h3>
<p>Separate the halves and electrons flow through a wire: a <b>galvanic</b> cell. Oxidation at the <b>anode</b>, reduction at the <b>cathode</b>. Each half-reaction has a standard reduction potential $E^\circ$ relative to hydrogen; cell voltage $E^\circ_{cell}=E^\circ_{cathode}-E^\circ_{anode}$. Positive $E^\circ_{cell}$ means spontaneous, since $\Delta G^\circ=-nFE^\circ$ ($F=96{,}485$ C/mol).</p>
<p>The <b>Nernst equation</b> handles non-standard concentrations: $E=E^\circ-\frac{RT}{nF}\ln Q$ ($\frac{0.0592}{n}\log Q$ at 25 °C). It's how pH electrodes work, and it gives the resting potential of neurons from ion concentration gradients (for K⁺ ≈ −90 mV).</p>
<h3>Electrolysis</h3>
<p>Driving a non-spontaneous reaction with external voltage: splitting water into H₂ and O₂, producing aluminium and chlorine, electroplating. Faraday's law: moles of product = charge / ($nF$).</p>
<h3>Batteries and corrosion</h3>
<p>Lithium-ion: Li⁺ shuttles between a graphite anode and a metal-oxide cathode (~3.7 V). Fuel cells oxidise H₂ continuously. Corrosion is unwanted redox: iron oxidised by oxygen and water; prevented by coatings, galvanising (zinc sacrifices itself), or cathodic protection.</p>
<h3>Biological redox</h3>
<p>Respiration passes electrons from glucose via NADH and FADH₂ down the electron transport chain to O₂, the most powerful common oxidant, pumping protons that drive ATP synthesis. Photosynthesis runs the reverse using light.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Oxidation state of Mn in MnO₄⁻ and Cr in Cr₂O₇²⁻?</p><details><summary>Show solution</summary><p>Mn: $x-8=-1\Rightarrow+7$. Cr: $2x-14=-2\Rightarrow+6$.</p></details></div>
<div class="prob"><p>Zn²⁺/Zn is −0.76 V, Cu²⁺/Cu is +0.34 V. Cell voltage? Which is the anode?</p><details><summary>Show solution</summary><p>1.10 V; zinc is oxidised (anode).</p></details></div>
<div class="prob"><p>Balance in acid: MnO₄⁻ + Fe²⁺ → Mn²⁺ + Fe³⁺.</p><details><summary>Show solution</summary><p>MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O; 5Fe²⁺ → 5Fe³⁺ + 5e⁻. Sum: MnO₄⁻ + 8H⁺ + 5Fe²⁺ → Mn²⁺ + 5Fe³⁺ + 4H₂O.</p></details></div>
<div class="prob"><p>How long to deposit 1.00 g of copper from Cu²⁺ at 2.0 A?</p><details><summary>Show solution</summary><p>0.01574 mol × 2 × 96,485 = 3037 C; 1519 s ≈ 25 min.</p></details></div>
</div>
''', ['d3-8', 'd2-13'])
