L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d3-14', 'Foundation', r'''
<p>A functional group is a specific arrangement of atoms that gives a molecule its characteristic reactions. Recognising them is like recognising words: once you know the groups, you can predict properties and read any molecule's name.</p>
<h2>Core ideas</h2>
<h3>The main groups</h3>
<table><tr><th>Group</th><th>Structure</th><th>Example</th><th>Notes</th></tr>
<tr><td>Alkyl halide</td><td>R–X</td><td>chloromethane</td><td>electrophilic C; substitution/elimination</td></tr>
<tr><td>Alcohol</td><td>R–OH</td><td>ethanol</td><td>H-bonding; oxidised to aldehydes/ketones/acids</td></tr>
<tr><td>Ether</td><td>R–O–R</td><td>diethyl ether</td><td>fairly unreactive solvents</td></tr>
<tr><td>Amine</td><td>R–NH₂, R₂NH, R₃N</td><td>methylamine</td><td>basic, nucleophilic; protonated at pH 7</td></tr>
<tr><td>Aldehyde</td><td>R–CHO</td><td>formaldehyde</td><td>reactive carbonyl</td></tr>
<tr><td>Ketone</td><td>R–CO–R</td><td>acetone</td><td>carbonyl</td></tr>
<tr><td>Carboxylic acid</td><td>R–COOH</td><td>acetic acid</td><td>acidic (pKa ~4–5)</td></tr>
<tr><td>Ester</td><td>R–COO–R</td><td>ethyl acetate</td><td>fruity smells; fats; polyesters</td></tr>
<tr><td>Amide</td><td>R–CONR₂</td><td>acetamide</td><td>very stable; the peptide bond</td></tr>
<tr><td>Thiol</td><td>R–SH</td><td>cysteine side chain</td><td>forms disulfide bridges</td></tr>
<tr><td>Phosphate ester</td><td>R–OPO₃²⁻</td><td>DNA backbone, ATP</td><td>energy currency, nucleic acids</td></tr>
<tr><td>Nitrile, nitro, aromatic ring, alkene, alkyne</td><td></td><td></td><td></td></tr></table>
<h3>IUPAC nomenclature (the system)</h3>
<ol><li>Find the longest carbon chain containing the main functional group: root name (meth-, eth-, prop-, but-, pent-, hex-, hept-, oct-, non-, dec-).</li>
<li>Suffix from the highest-priority group (acid &gt; ester &gt; amide &gt; nitrile &gt; aldehyde &gt; ketone &gt; alcohol &gt; amine): -oic acid, -oate, -amide, -nitrile, -al, -one, -ol, -amine. Alkenes -ene, alkynes -yne.</li>
<li>Number the chain to give the main group the lowest number.</li>
<li>Name substituents as prefixes (methyl-, chloro-, hydroxy-, amino-) alphabetically, with locants.</li></ol>
<p>Example: CH₃CH(OH)CH₂CH₃ is butan-2-ol. CH₃COCH₂CH₃ is butan-2-one. Many common names persist (acetone, acetic acid, toluene), and drugs have generic names (ibuprofen) and trade names.</p>
<h3>Groups decide properties</h3>
<p>Solubility (OH, NH, COOH make molecules water-friendly), acidity/basicity, reactivity, and how drugs interact with proteins (hydrogen-bond donors/acceptors, charged groups, hydrophobic rings).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Identify the functional groups in aspirin (acetylsalicylic acid).</p><details><summary>Show solution</summary><p>Carboxylic acid, ester, and an aromatic (benzene) ring.</p></details></div>
<div class="prob"><p>Name CH₃CH₂CH₂COOH and CH₃COOCH₂CH₃.</p><details><summary>Show solution</summary><p>Butanoic acid; ethyl ethanoate (ethyl acetate).</p></details></div>
<div class="prob"><p>Draw (describe) 3-methylpentan-2-one.</p><details><summary>Show solution</summary><p>A 5-carbon chain with C=O at carbon 2 and a methyl on carbon 3: CH₃–CO–CH(CH₃)–CH₂–CH₃.</p></details></div>
<div class="prob"><p>Which functional group links amino acids in proteins, and why is it so stable?</p><details><summary>Show solution</summary><p>The amide (peptide bond). Resonance gives the C–N partial double-bond character, making it planar and resistant to hydrolysis without enzymes.</p></details></div>
</div>
''', ['d3-13'])

add('d3-17', 'Core', r'''
<p>Spectroscopy identifies molecules and measures them by how they interact with radiation. NMR, IR, UV-Vis and mass spectrometry are the core toolkit of chemistry, biochemistry, metabolomics, proteomics and drug development.</p>
<h2>Core ideas</h2>
<h3>NMR (nuclear magnetic resonance)</h3>
<p>Nuclei with spin (¹H, ¹³C, ¹⁵N, ³¹P) in a strong magnetic field have two energy levels; radio waves flip them. The exact frequency depends on the local electron environment, reported as <b>chemical shift</b> δ (ppm). ¹H NMR tells you:</p>
<ul><li><b>Number of signals:</b> distinct hydrogen environments.</li>
<li><b>Chemical shift:</b> environment. Alkyl 0.9–1.5; next to C=O ~2.1; next to O 3.3–4; alkene 4.5–6.5; aromatic 6.5–8; aldehyde 9–10; carboxylic acid 10–12.</li>
<li><b>Integration:</b> relative number of H's.</li>
<li><b>Splitting</b> (n+1 rule): a signal is split by $n$ equivalent neighbouring H's into $n+1$ peaks. Ethyl group: a triplet (CH₃) and a quartet (CH₂).</li></ul>
<p>2D NMR (COSY, HSQC, NOESY) maps connectivity and proximity; NMR also solves protein structures in solution. MRI is NMR of water protons in the body.</p>
<h3>IR (infrared) spectroscopy</h3>
<p>Bonds vibrate at characteristic frequencies (wavenumbers, cm⁻¹). Quick functional-group identification: O–H broad 3200–3550; N–H 3300–3500; C–H ~2850–3000; C≡N ~2250; <b>C=O strong ~1700</b> (the most useful peak); C=C ~1650. Below 1500 is the "fingerprint region", unique to each molecule.</p>
<h3>UV-Vis spectroscopy</h3>
<p>Electronic transitions in conjugated systems and metal complexes. <b>Beer–Lambert law</b>: $A=\varepsilon\ell c$ (absorbance = molar absorptivity × path length × concentration). Used to quantify DNA (A260) and proteins (A280), follow enzyme reactions, and measure cell density (OD600). Keep absorbance roughly in 0.1–1 for accuracy. More conjugation shifts absorption to longer wavelengths (why carrots are orange).</p>
<h3>Mass spectrometry</h3>
<p>Ionise molecules, separate ions by mass-to-charge ratio ($m/z$), detect. Gives molecular mass (high-resolution MS to 0.001 Da distinguishes formulas), isotope patterns (Cl gives M and M+2 in 3:1; Br 1:1), and fragmentation patterns revealing structure. Soft ionisation (electrospray, MALDI) handles proteins; tandem MS (MS/MS) sequences peptides. Coupled to chromatography (LC-MS, GC-MS), it's the main tool of proteomics and metabolomics.</p>
<h3>Solving structures</h3>
<p>Combine: MS for formula → degree of unsaturation (rings + π bonds = $\frac{2C+2+N-H-X}{2}$) → IR for functional groups → NMR for the carbon–hydrogen framework.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Predict the ¹H NMR of ethanol (CH₃CH₂OH).</p><details><summary>Show solution</summary><p>Three signals: CH₃ triplet ~1.2 (3H), CH₂ quartet ~3.7 (2H), OH broad singlet ~2–5 (1H, variable).</p></details></div>
<div class="prob"><p>An IR spectrum shows a strong peak at 1715 cm⁻¹ and a very broad band 2500–3300. Functional group?</p><details><summary>Show solution</summary><p>Carboxylic acid.</p></details></div>
<div class="prob"><p>A DNA sample has A260 = 0.5 in a 1 cm cuvette. Concentration (50 µg/mL per A260 unit for dsDNA)?</p><details><summary>Show solution</summary><p>25 µg/mL.</p></details></div>
<div class="prob"><p>Degree of unsaturation for C₇H₈?</p><details><summary>Show solution</summary><p>$(14+2-8)/2=4$: a benzene ring (toluene).</p></details></div>
</div>
''', ['d3-14', 'd2-22'])

add('d3-18', 'Core', r'''
<p>Inorganic chemistry covers all the elements beyond carbon-centred compounds: metals, minerals, main-group compounds, catalysts and materials. It explains batteries, pigments, semiconductors, fertilisers, and the metals in enzymes and drugs.</p>
<h2>Core ideas</h2>
<h3>Main-group chemistry</h3>
<ul><li><b>Group 1–2 metals:</b> reactive, form ionic compounds; Na⁺, K⁺, Mg²⁺, Ca²⁺ are essential ions in biology (nerve signals, muscle contraction, bone).</li>
<li><b>Boron, aluminium:</b> electron-deficient; Lewis acids.</li>
<li><b>Carbon group:</b> silicon (chips, silicates make up most of Earth's crust), tin, lead.</li>
<li><b>Nitrogen group:</b> N₂ is extremely stable (triple bond); fixing it into ammonia needs the Haber process or nitrogenase enzymes. Phosphorus: phosphates in DNA, ATP, bones, fertiliser.</li>
<li><b>Oxygen group:</b> oxides, sulfur (sulfuric acid is the most produced industrial chemical).</li>
<li><b>Halogens:</b> strong oxidisers; chlorine disinfection; fluoride in toothpaste and drugs.</li>
<li><b>Noble gases:</b> mostly inert; xenon forms some compounds.</li></ul>
<h3>Ionic solids and lattices</h3>
<p>Crystal structures (rock salt, cesium chloride, fluorite, perovskite) depend on ion size ratios. <b>Lattice energy</b> grows with charge and shrinking size (Coulomb's law), explaining melting points and solubility trends. Born–Haber cycles apply Hess's law to compute it.</p>
<h3>Transition metals</h3>
<p>Partially filled d orbitals give: multiple oxidation states, coloured compounds, magnetism, and catalytic activity. Coordination chemistry (next lesson) explains much of this.</p>
<h3>Acid–base concepts beyond Brønsted</h3>
<p>Lewis acids (electron-pair acceptors: BF₃, AlCl₃, metal ions). Hard–soft acid–base (HSAB) principle: hard acids (small, highly charged: Mg²⁺, Al³⁺) prefer hard bases (O, F donors); soft acids (large, polarisable: Hg²⁺, Pb²⁺, Pt²⁺) prefer soft bases (S donors). Explains why heavy metals poison enzymes by binding cysteine thiols, and why chelation therapy works.</p>
<h3>Bioinorganic chemistry</h3>
<p>About a third of proteins need metals: iron in haemoglobin and cytochromes, zinc in zinc fingers and carbonic anhydrase, copper in oxidases, magnesium with ATP and in chlorophyll, molybdenum in nitrogenase. Metal-based drugs include cisplatin (cancer), lithium (bipolar disorder), gadolinium (MRI contrast) and technetium-99m (imaging).</p>
<h3>Solid-state inorganic materials</h3>
<p>Zeolites (molecular-sieve catalysts), metal oxides (battery cathodes like LiCoO₂, LiFePO₄), perovskites (solar cells), ceramics, and metal–organic frameworks (MOFs: porous crystals for gas capture; Nobel 2025 in chemistry).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Which has the higher lattice energy, NaCl or MgO? Why?</p><details><summary>Show solution</summary><p>MgO: charges 2+/2− versus 1+/1− quadruple the Coulomb attraction, and the ions are smaller.</p></details></div>
<div class="prob"><p>Why is mercury toxic in terms of HSAB?</p><details><summary>Show solution</summary><p>Hg²⁺ is a soft acid that binds tightly to soft sulfur (thiol) groups in enzymes, disrupting their function.</p></details></div>
<div class="prob"><p>Why is N₂ so unreactive?</p><details><summary>Show solution</summary><p>Its triple bond (945 kJ/mol) is among the strongest known, and its filled orbitals are low in energy, making it a poor nucleophile and electrophile.</p></details></div>
</div>
''', ['d3-2', 'd3-3'])

add('d3-19', 'Core', r'''
<p>Coordination compounds are metal ions surrounded by molecules or ions (ligands) that donate electron pairs. They explain the colours of gems and paints, how haemoglobin carries oxygen, how many catalysts and anticancer drugs work, and how MRI contrast agents enhance images.</p>
<h2>Core ideas</h2>
<h3>Structure</h3>
<p>A central metal (a Lewis acid) bonds to ligands (Lewis bases) through coordinate bonds. The <b>coordination number</b> is how many donor atoms: 4 (tetrahedral or square planar), 6 (octahedral) are most common. Ligands can be <b>monodentate</b> (H₂O, NH₃, Cl⁻, CN⁻, CO) or <b>polydentate chelators</b> that grab with several atoms (ethylenediamine: 2; EDTA: 6). Chelates are much more stable (the chelate effect, largely entropic), which is why EDTA strips metals in lab buffers and chelation therapy treats lead poisoning.</p>
<p>Naming: [Co(NH₃)₆]Cl₃ is hexaamminecobalt(III) chloride. Isomers include cis/trans (cisplatin is cis-[Pt(NH₃)₂Cl₂]; the trans isomer is inactive) and optical isomers.</p>
<h3>Crystal field theory</h3>
<p>Ligands approaching the metal raise the energy of d orbitals pointing at them. In an octahedral field, the five d orbitals split into a lower set (t₂g, 3 orbitals) and an upper set (e_g, 2 orbitals) separated by $\Delta_o$.</p>
<ul><li><b>Colour:</b> an electron absorbs light to jump across $\Delta_o$; we see the complementary colour. [Cu(H₂O)₆]²⁺ absorbs orange-red and looks blue.</li>
<li><b>Spectrochemical series:</b> ligands ordered by how much they split: I⁻ &lt; Br⁻ &lt; Cl⁻ &lt; F⁻ &lt; OH⁻ &lt; H₂O &lt; NH₃ &lt; en &lt; CN⁻ &lt; CO. Changing ligands changes colour.</li>
<li><b>Spin state:</b> if $\Delta_o$ exceeds the pairing energy, electrons pair in t₂g (low spin, fewer unpaired electrons); otherwise they spread out (high spin). This determines magnetism.</li></ul>
<p>Ligand field and molecular orbital theory refine the picture with covalent bonding and π effects.</p>
<h3>In biology and medicine</h3>
<p>Haem: iron coordinated by four nitrogens of a porphyrin ring plus a histidine, with O₂ binding at the sixth site. Binding O₂ switches Fe²⁺ from high to low spin, shrinking it so it moves into the ring plane, which triggers the cooperative shape change of haemoglobin. CO and cyanide bind more strongly than O₂, which is why they're lethal. Vitamin B₁₂ is a cobalt complex; chlorophyll a magnesium one. Cisplatin crosslinks DNA by coordinating to guanine nitrogens.</p>
<h3>Catalysis</h3>
<p>Transition-metal complexes catalyse hydrogenation, polymerisation and cross-coupling (palladium) by cycling through oxidative addition, ligand exchange and reductive elimination.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Oxidation state of Fe in [Fe(CN)₆]³⁻?</p><details><summary>Show solution</summary><p>$x-6=-3\Rightarrow+3$.</p></details></div>
<div class="prob"><p>Fe³⁺ (d⁵) in an octahedral field: unpaired electrons in high spin vs low spin?</p><details><summary>Show solution</summary><p>High spin: 5 (t₂g³e_g²). Low spin: 1 (t₂g⁵).</p></details></div>
<div class="prob"><p>Replacing water ligands with ammonia makes a copper solution deeper blue-violet. What happened to $\Delta_o$?</p><details><summary>Show solution</summary><p>NH₃ is a stronger-field ligand, so $\Delta_o$ increased; absorption shifted to shorter wavelengths.</p></details></div>
</div>
''', ['d3-18'])

add('d3-20', 'Advanced', r'''
<p>Physical chemistry applies physics (thermodynamics, quantum mechanics, statistical mechanics, kinetics) to chemical systems. It explains the "why" behind the rules of general chemistry and provides the quantitative foundations for spectroscopy, biophysics and materials.</p>
<h2>Core ideas</h2>
<h3>Chemical thermodynamics, rigorously</h3>
<p>The <b>chemical potential</b> $\mu_i=\left(\frac{\partial G}{\partial n_i}\right)_{T,P}$ governs where matter flows: from high to low $\mu$. For solutions, $\mu_i=\mu_i^\circ+RT\ln a_i$ where activity $a_i=\gamma_ic_i$ corrects for non-ideality (important in concentrated electrolytes; Debye–Hückel theory for dilute ones). Equilibrium is where $\sum\nu_i\mu_i=0$, which gives $\Delta G^\circ=-RT\ln K$. Phase equilibria: the Gibbs phase rule $F=C-P+2$; Clausius–Clapeyron for vapour pressure; Raoult's law and its deviations (azeotropes).</p>
<h3>Statistical thermodynamics</h3>
<p>Molecular partition functions (translational, rotational, vibrational, electronic) give thermodynamic quantities and equilibrium constants from molecular properties alone. This connects spectroscopy (measured energy levels) to macroscopic heat capacities and entropies.</p>
<h3>Quantum chemistry and spectroscopy</h3>
<p>Model systems with direct chemical meaning: particle in a box (conjugated dyes), harmonic oscillator (IR), rigid rotor (microwave spectra, bond lengths), hydrogen atom (orbitals). Selection rules from symmetry (group theory) predict which transitions appear in IR vs Raman.</p>
<h3>Chemical kinetics, deeper</h3>
<p>Collision theory and transition-state theory (Eyring: $k=\frac{k_BT}{h}e^{-\Delta G^\ddagger/RT}$); steady-state and pre-equilibrium approximations for mechanisms; diffusion-limited rates (~$10^9$–$10^{10}$ M⁻¹s⁻¹); kinetic isotope effects reveal which bonds break in the rate-determining step; fast techniques (stopped flow, laser flash photolysis, femtosecond spectroscopy, Nobel 1999).</p>
<h3>Electrochemistry and interfaces</h3>
<p>Electrode kinetics (Butler–Volmer), double layers, cyclic voltammetry. Surface adsorption isotherms (Langmuir). Colloids and macromolecules: light scattering, sedimentation, osmotic pressure determine molecular weights.</p>
<h3>Biophysical chemistry</h3>
<p>Protein folding thermodynamics (two-state models, melting curves), binding (isothermal titration calorimetry measures $\Delta H$, $K$ and stoichiometry in one experiment), single-molecule methods, fluorescence (FRET, anisotropy).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Use the phase rule for pure water at its triple point.</p><details><summary>Show solution</summary><p>$F=1-3+2=0$: no freedom; the triple point is a single $(T,P)$.</p></details></div>
<div class="prob"><p>A protein unfolds with $\Delta H=400$ kJ/mol and $T_m=330$ K (two-state). What's $\Delta S$ of unfolding?</p><details><summary>Show solution</summary><p>At $T_m$, $\Delta G=0$: $\Delta S=400/330=1.21$ kJ/mol·K.</p></details></div>
<div class="prob"><p>Replacing C–H with C–D slows a reaction 7-fold. What does that suggest?</p><details><summary>Show solution</summary><p>A primary kinetic isotope effect: the C–H bond is broken in the rate-determining step.</p></details></div>
</div>
''', ['d2-12', 'd3-8', 'd3-9', 'd2-21'])
