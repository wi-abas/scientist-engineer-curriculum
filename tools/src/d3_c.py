L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d3-21', 'Core', r'''
<p>Analytical chemistry answers "what is in this sample, and how much?" with known accuracy. Chromatography separates mixtures so their components can be identified and measured. These methods test drugs, food, blood, water and every biological sample in omics research.</p>
<h2>Core ideas</h2>
<h3>The analytical process</h3>
<p>Define the question → sample (representatively) → prepare (extract, clean up, derivatise) → measure → calibrate → evaluate data with uncertainty. Most errors happen in sampling and preparation, not the instrument.</p>
<h3>Figures of merit</h3>
<ul><li><b>Accuracy</b> (closeness to truth; check with certified reference materials and spike recovery) and <b>precision</b> (repeatability, as relative standard deviation).</li>
<li><b>Sensitivity</b> (slope of the calibration curve), <b>limit of detection</b> (~3× noise) and <b>limit of quantification</b> (~10× noise).</li>
<li><b>Selectivity:</b> response to the analyte and not interferents.</li>
<li><b>Linear dynamic range.</b></li></ul>
<h3>Calibration</h3>
<p>External standards (a curve of known concentrations), <b>internal standards</b> (a known amount of a similar compound added to every sample to correct for losses and instrument drift; isotope-labelled versions are the gold standard in mass spectrometry), and standard addition (spiking the sample itself to cancel matrix effects).</p>
<h3>Chromatography: the principle</h3>
<p>A mobile phase carries the mixture past a stationary phase. Components partition between the two; those that stick more travel slower and elute later. Key quantities: retention time, resolution $R_s=\frac{2(t_2-t_1)}{w_1+w_2}$ (≥1.5 for baseline separation), and efficiency (plate number).</p>
<table><tr><th>Technique</th><th>Mobile / stationary</th><th>Separates by</th><th>Used for</th></tr>
<tr><td>Gas chromatography (GC)</td><td>gas / liquid film in a capillary</td><td>volatility, polarity</td><td>volatile compounds, drugs of abuse, environmental</td></tr>
<tr><td>HPLC, reversed phase</td><td>water/organic solvent / C18 hydrophobic beads</td><td>hydrophobicity</td><td>drugs, peptides, metabolites</td></tr>
<tr><td>Ion exchange</td><td>buffer / charged resin</td><td>charge</td><td>proteins, nucleotides</td></tr>
<tr><td>Size exclusion</td><td>buffer / porous beads</td><td>size</td><td>proteins, polymers</td></tr>
<tr><td>Affinity</td><td>buffer / immobilised binder</td><td>specific binding</td><td>His-tagged protein purification, antibodies</td></tr>
<tr><td>TLC</td><td>solvent / silica plate</td><td>polarity</td><td>quick checks of reactions</td></tr></table>
<p>Electrophoresis separates by charge and size in a field: agarose gels for DNA, SDS-PAGE for proteins, capillary electrophoresis for Sanger sequencing.</p>
<h3>Detectors and hyphenated methods</h3>
<p>UV absorbance, fluorescence, refractive index, and above all mass spectrometry: LC-MS/MS is the workhorse for quantifying drugs in plasma, proteomics and metabolomics; GC-MS for volatile compounds. Other techniques: titration, atomic absorption and ICP-MS for metals, electrochemical sensors (glucose meters), immunoassays (ELISA).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A calibration line is $A=0.052c+0.003$ ($c$ in µM). A sample reads 0.419. Concentration?</p><details><summary>Show solution</summary><p>$(0.419-0.003)/0.052=8.0$ µM.</p></details></div>
<div class="prob"><p>In reversed-phase HPLC, which elutes first: a polar or a non-polar compound?</p><details><summary>Show solution</summary><p>Polar (it interacts less with the hydrophobic C18 phase).</p></details></div>
<div class="prob"><p>Peaks at 5.0 and 5.6 min, each 0.4 min wide at base. Resolution? Adequate?</p><details><summary>Show solution</summary><p>$2(0.6)/0.8=1.5$: just baseline-resolved.</p></details></div>
<div class="prob"><p>Why add a ¹³C-labelled version of a drug as internal standard in LC-MS?</p><details><summary>Show solution</summary><p>It behaves identically in extraction, chromatography and ionisation but is distinguished by mass, correcting for losses and ion suppression.</p></details></div>
</div>
''', ['d3-17', 'd2-29'])

add('d3-22', 'Core', r'''
<p>Polymers are huge molecules made of repeating units. They include plastics, rubbers, fibres, coatings and adhesives, as well as biology's own polymers: proteins, DNA, cellulose. Designing them means controlling chain chemistry, length and architecture.</p>
<h2>Core ideas</h2>
<h3>Making polymers</h3>
<ul><li><b>Chain-growth (addition):</b> monomers with C=C bonds add one at a time to an active chain end (radical, cationic, anionic). Polyethylene, polypropylene, PVC, polystyrene, PMMA. High molecular weight forms early.</li>
<li><b>Step-growth (condensation):</b> monomers with two reactive groups link, often releasing water. Polyesters (PET), nylons (polyamides), polyurethanes, epoxies. Long chains only appear near complete conversion (Carothers equation: $\bar X_n=\frac{1}{1-p}$; 99% conversion gives only ~100 units).</li>
<li><b>Controlled/living polymerisations</b> (ATRP, RAFT, ring-opening) give precise lengths and block copolymers.</li></ul>
<h3>Molecular weight</h3>
<p>Chains have a distribution of lengths. Number-average $M_n$ and weight-average $M_w$; dispersity $Đ=M_w/M_n\ge1$. Measured by size-exclusion chromatography. Longer chains entangle more: stronger, more viscous.</p>
<h3>Architecture and structure</h3>
<p>Linear, branched, crosslinked networks (thermosets, rubbers, hydrogels). Copolymers: random, alternating, block, graft. <b>Tacticity</b> (stereochemistry along the chain) decides whether chains pack into crystals: isotactic polypropylene is a strong crystalline plastic, atactic is a soft goo.</p>
<h3>Physical states and properties</h3>
<p>Amorphous regions have a <b>glass transition temperature</b> $T_g$: below it, rigid and glassy; above, rubbery. Semicrystalline polymers also have a melting point $T_m$. Thermoplastics soften on heating and can be remoulded and recycled; thermosets (epoxy, vulcanised rubber) are crosslinked permanently. Rubber elasticity is entropic: stretching aligns chains, reducing entropy, so they spring back.</p>
<h3>Polymers in biology and medicine</h3>
<p>Proteins and nucleic acids are sequence-defined polymers whose sequence encodes function. Biomedical polymers: PLGA (biodegradable sutures and drug-release microparticles), PEG (attached to drugs to extend circulation: "PEGylation"; also in mRNA vaccine lipid nanoparticles), hydrogels (contact lenses, tissue scaffolds), silicones.</p>
<h3>Sustainability</h3>
<p>Most plastics come from petroleum and persist for centuries. Approaches: mechanical and chemical recycling, biodegradable and bio-based polymers (PLA, PHA), designing polymers for depolymerisation, and enzymes that break down PET.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Is nylon-6,6 made by chain or step growth? What's released?</p><details><summary>Show solution</summary><p>Step growth (condensation) from a diamine and a diacid; water is released.</p></details></div>
<div class="prob"><p>A step-growth reaction reaches 98% conversion. Average degree of polymerisation?</p><details><summary>Show solution</summary><p>$1/(1-0.98)=50$.</p></details></div>
<div class="prob"><p>Why does a rubber band feel brittle after dipping in liquid nitrogen?</p><details><summary>Show solution</summary><p>It's cooled below its $T_g$, so chains can't move and it becomes glassy.</p></details></div>
<div class="prob"><p>Samples: 50% of chains at 10 kDa, 50% at 30 kDa (by number). Compute $M_n$, $M_w$, Đ.</p><details><summary>Show solution</summary><p>$M_n=20$ kDa. $M_w=\frac{0.5(10^2)+0.5(30^2)}{20}=25$ kDa. Đ = 1.25.</p></details></div>
</div>
''', ['d3-15', 'd3-4'])

add('d3-23', 'Core', r'''
<p>Biochemistry is the chemistry of life: the structures of biological molecules and the reactions cells use to make energy, build themselves and pass on information. It's the bridge between chemistry and molecular biology, medicine and drug discovery.</p>
<h2>Core ideas</h2>
<h3>The four classes of biomolecules</h3>
<ul><li><b>Proteins:</b> chains of 20 amino acids linked by peptide bonds; fold into specific 3D shapes that do almost all cellular work (enzymes, structure, transport, signalling, defence).</li>
<li><b>Nucleic acids:</b> DNA and RNA, chains of nucleotides (sugar + phosphate + base) storing and transmitting genetic information.</li>
<li><b>Carbohydrates:</b> sugars (glucose) for energy; polymers for storage (glycogen, starch) and structure (cellulose, chitin); glycans on cell surfaces for recognition (blood groups).</li>
<li><b>Lipids:</b> fatty acids, triglycerides (energy storage), phospholipids (membranes), steroids (cholesterol, hormones). Hydrophobic.</li></ul>
<h3>Amino acids</h3>
<p>Each has an amino group, a carboxyl group and a side chain (R) that decides its character: hydrophobic (Leu, Val, Phe), polar (Ser, Asn), acidic (Asp, Glu: negative at pH 7), basic (Lys, Arg: positive), special (Gly is flexible, Pro is rigid, Cys forms disulfide bonds, His has pKa ~6 and is a common catalytic residue). Protein structure levels: primary (sequence), secondary (helices, sheets), tertiary (3D fold), quaternary (multiple chains).</p>
<h3>Enzymes</h3>
<p>Protein catalysts with an active site that binds substrate and stabilises the transition state. Michaelis–Menten kinetics: $v=\frac{V_{max}[S]}{K_m+[S]}$. Regulated by inhibitors (competitive, non-competitive), allosteric effectors and covalent modification (phosphorylation). Most drugs are enzyme inhibitors or receptor ligands.</p>
<h3>Metabolism overview</h3>
<p>Catabolism breaks molecules down to release energy; anabolism builds. Central pathways: <b>glycolysis</b> (glucose → 2 pyruvate, net 2 ATP, 2 NADH); the <b>citric acid cycle</b> (oxidises acetyl-CoA to CO₂, producing NADH and FADH₂); <b>oxidative phosphorylation</b> (electron transport creates a proton gradient that drives ATP synthase, ~30 ATP per glucose). Fatty acids are oxidised by β-oxidation; amino acids feed in at various points. Energy carriers: ATP (energy currency), NADH/NADPH (electron carriers).</p>
<h3>Information flow</h3>
<p>DNA → (transcription) → RNA → (translation) → protein. Covered in depth in biology.</p>
<h3>Experimental biochemistry</h3>
<p>Protein expression and purification (chromatography), SDS-PAGE and Western blots, enzyme assays, PCR, spectroscopy, structural methods (X-ray crystallography, cryo-EM, NMR) and mass spectrometry.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Net charge of the peptide Lys–Asp–Glu–Ala at pH 7 (ignore termini)?</p><details><summary>Show solution</summary><p>Lys +1, Asp −1, Glu −1, Ala 0: net −1.</p></details></div>
<div class="prob"><p>An enzyme has $K_m=2$ mM. At [S] = 2 mM, what fraction of $V_{max}$? At 18 mM?</p><details><summary>Show solution</summary><p>50%; $18/20=90\%$.</p></details></div>
<div class="prob"><p>Where does the oxygen we breathe end up during respiration?</p><details><summary>Show solution</summary><p>It accepts electrons at the end of the electron transport chain and becomes water.</p></details></div>
<div class="prob"><p>Why would a mutation from Glu to Val on a protein's surface matter? (Hint: sickle cell.)</p><details><summary>Show solution</summary><p>A charged hydrophilic residue becomes hydrophobic, creating a sticky patch; in haemoglobin it makes molecules polymerise into fibres when deoxygenated.</p></details></div>
</div>
''', ['d3-14', 'd3-9'])

add('d3-24', 'Advanced', r'''
<p>Medicinal chemistry designs and optimises molecules that become drugs: potent at their target, selective, able to reach it in the body, safe, and manufacturable. It sits where organic chemistry, biology, pharmacology and computation meet.</p>
<h2>Core ideas</h2>
<h3>The drug discovery pipeline</h3>
<p>Target identification and validation → hit finding (high-throughput screening of ~10⁶ compounds, fragment screening, DNA-encoded libraries, virtual screening) → hit-to-lead → lead optimisation → preclinical candidate → clinical trials (phases I–III) → approval. Typically 10–15 years and over a billion US dollars per approved drug, with ~90% of clinical candidates failing.</p>
<h3>Binding</h3>
<p>Drugs bind targets through hydrogen bonds, ionic interactions, hydrophobic contacts, π-stacking and shape complementarity. Potency is measured as IC₅₀, $K_i$ or $K_d$ (lower is better; good drugs are often nM). $\Delta G=RT\ln K_d$: every ~1.4 kcal/mol (5.7 kJ/mol) of extra binding energy is a 10× potency gain. <b>Ligand efficiency</b> (binding energy per heavy atom) keeps molecules from bloating.</p>
<h3>Structure–activity relationships (SAR)</h3>
<p>Systematically change parts of a molecule and measure effects: which groups are essential (the <b>pharmacophore</b>), which tolerate change. Tools: bioisosteres (swap groups with similar shape/electronics but better properties: e.g. a tetrazole for a carboxylic acid), conformational restriction, adding or removing hydrogen-bond donors. Structure-based design uses X-ray or cryo-EM structures of the target with the ligand bound.</p>
<h3>Drug-likeness and ADMET</h3>
<p>A potent molecule is useless if it can't reach its target. <b>ADMET</b>: Absorption, Distribution, Metabolism, Excretion, Toxicity. Lipinski's rule of five for oral drugs (guidelines, not laws): MW ≤ 500, logP ≤ 5, ≤ 5 H-bond donors, ≤ 10 acceptors. Lipophilicity (logP/logD) trades off permeability against solubility, metabolism and off-target toxicity. Liver enzymes (cytochrome P450s) oxidise drugs; blocking metabolic soft spots (e.g. adding fluorine) extends half-life. Safety screens include hERG channel binding (heart rhythm risk).</p>
<h3>Modalities beyond small molecules</h3>
<p>Antibodies and antibody–drug conjugates, peptides (e.g. GLP-1 agonists), PROTACs and molecular glues (recruit the cell's own protein-disposal machinery to degrade a target), covalent inhibitors, oligonucleotides (siRNA, antisense), mRNA, gene and cell therapies.</p>
<h3>Computation and AI</h3>
<p>Docking, free-energy perturbation, QSAR models, ML property predictors, generative models proposing new structures, and protein structure prediction (AlphaFold) for targets without crystal structures.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A compound has MW 620, logP 6.2, 2 donors, 8 acceptors. How many rule-of-five violations?</p><details><summary>Show solution</summary><p>Two (MW and logP). Oral bioavailability may be challenging.</p></details></div>
<div class="prob"><p>Optimisation improved $K_d$ from 1 µM to 10 nM. How much binding free energy was gained at 298 K?</p><details><summary>Show solution</summary><p>$RT\ln100=2.48\times4.61=11.4$ kJ/mol (≈2.7 kcal/mol).</p></details></div>
<div class="prob"><p>A lead is potent but cleared in minutes by liver metabolism at a benzylic CH₂. Suggest a fix.</p><details><summary>Show solution</summary><p>Block the soft spot: replace H with F, add a methyl to make it quaternary, or incorporate it into a ring; also consider lowering overall lipophilicity.</p></details></div>
</div>
''', ['d3-15', 'd3-23', 'd3-16'])

add('d3-25', 'Advanced', r'''
<p>Computational chemistry uses simulation to predict molecular structures, energies, properties and reactions. It's now routine in drug design, catalysis and materials discovery, and increasingly powered by machine learning.</p>
<h2>Core ideas</h2>
<h3>The hierarchy of methods</h3>
<table><tr><th>Level</th><th>Method</th><th>System size</th><th>Use</th></tr>
<tr><td>Quantum (ab initio)</td><td>Hartree–Fock, MP2, coupled cluster</td><td>~10–100 atoms</td><td>accurate energies, benchmarks</td></tr>
<tr><td>Quantum (DFT)</td><td>density functional theory</td><td>~100–1000 atoms</td><td>reaction mechanisms, materials, spectra</td></tr>
<tr><td>Semi-empirical</td><td>xTB, PM7</td><td>thousands</td><td>fast screening</td></tr>
<tr><td>Classical</td><td>molecular mechanics force fields</td><td>millions of atoms</td><td>proteins, membranes, materials</td></tr>
<tr><td>Coarse-grained</td><td>beads for groups of atoms</td><td>huge</td><td>assemblies, long times</td></tr>
<tr><td>ML potentials</td><td>neural networks trained on quantum data</td><td>large, near-quantum accuracy</td><td>increasingly everything</td></tr></table>
<p>QM/MM combines a quantum region (an enzyme active site) with a classical environment.</p>
<h3>Force fields and molecular mechanics</h3>
<p>Energy as a sum of simple terms: bond stretching $\frac12k(r-r_0)^2$, angle bending, torsions (periodic), and non-bonded Lennard-Jones and Coulomb interactions. Parameters fitted to experiment and QM (AMBER, CHARMM, OPLS, GAFF). Cheap enough to simulate whole proteins in water.</p>
<h3>Tasks</h3>
<ul><li><b>Geometry optimisation:</b> find energy minima (structures) and transition states (saddle points) on the potential energy surface.</li>
<li><b>Conformational search:</b> flexible molecules have many minima.</li>
<li><b>Molecular dynamics:</b> integrate Newton's equations (fs steps) to sample motion and thermodynamics.</li>
<li><b>Free energy calculations:</b> alchemical perturbation (FEP) computes relative binding affinities of drug candidates to ~1 kcal/mol.</li>
<li><b>Docking:</b> fast placement and scoring of ligands in a binding site; good for screening, weak at exact affinities.</li>
<li><b>Property prediction:</b> spectra, pKa, solubility, reactivity.</li></ul>
<h3>Cheminformatics</h3>
<p>Molecules as data: SMILES strings, molecular graphs, fingerprints (bit vectors of substructures), descriptors. Similarity searching (Tanimoto coefficient), QSAR models, virtual libraries of billions of compounds. RDKit is the standard Python toolkit.</p>
<h3>Machine learning</h3>
<p>Graph neural networks predict properties from molecular graphs; ML interatomic potentials (MACE, NequIP) bring quantum accuracy to MD; generative models design molecules; protein structure models (AlphaFold, RoseTTAFold) and co-folding models predict complexes. Always validate against experiment and beware of training-set bias.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>You need binding-energy differences between 20 close analogues of a drug in a protein. Which method?</p><details><summary>Show solution</summary><p>Relative free-energy perturbation (FEP) with MD and a good force field.</p></details></div>
<div class="prob"><p>Why can't classical force fields model bond breaking?</p><details><summary>Show solution</summary><p>Bonds are harmonic springs with fixed connectivity; there's no electronic structure to describe bonds forming or breaking. Use QM, QM/MM or reactive/ML potentials.</p></details></div>
<div class="prob"><p>Two molecules' fingerprints share 40 bits; one has 60 bits set, the other 50. Tanimoto similarity?</p><details><summary>Show solution</summary><p>$40/(60+50-40)=0.57$.</p></details></div>
</div>
''', ['d3-20', 'd2-28'])

add('d3-26', 'Advanced', r'''
<p>Quantum chemistry solves the Schrödinger equation for molecules to predict bonding, structure, energies, spectra and reactivity from first principles. It's the theory behind computational chemistry, and its hardest problems are a leading application for quantum computers.</p>
<h2>Prerequisites</h2>
<p>Quantum mechanics (wavefunctions, operators, Hamiltonians), linear algebra (eigenvalue problems), atomic structure.</p>
<h2>Core ideas</h2>
<h3>The electronic structure problem</h3>
<p>With the Born–Oppenheimer approximation, solve for electrons with fixed nuclei: $\hat H_{el}\Psi=E\Psi$, where $\hat H_{el}$ has electron kinetic energy, electron–nucleus attraction and electron–electron repulsion. The last term couples all electrons, making exact solutions impossible beyond tiny systems: the wavefunction of $N$ electrons lives in $3N$ dimensions.</p>
<h3>Hartree–Fock</h3>
<p>Approximate $\Psi$ by a single Slater determinant of orbitals (antisymmetric, satisfying Pauli). Each electron feels the average field of the others. Solve self-consistently: guess orbitals → build the field → solve for new orbitals → repeat until converged (SCF). Orbitals are expanded in a <b>basis set</b> of Gaussian functions (STO-3G, 6-31G*, cc-pVTZ…), turning it into a matrix eigenvalue problem $FC=SC\varepsilon$. HF misses <b>electron correlation</b> (electrons avoiding each other instantaneously), typically ~1% of the energy but the part that matters for chemistry.</p>
<h3>Correlated methods</h3>
<p>Møller–Plesset perturbation (MP2), configuration interaction, and coupled cluster (CCSD(T), the "gold standard", accurate to ~1 kcal/mol but scaling as $N^7$). Multireference methods (CASSCF) for bond breaking and transition metals where one determinant is qualitatively wrong.</p>
<h3>Density functional theory</h3>
<p>Hohenberg–Kohn: the ground-state energy is a functional of the electron density alone (3 dimensions instead of $3N$). Kohn–Sham DFT solves for non-interacting orbitals that reproduce the density, with all the hard physics in the exchange–correlation functional, which must be approximated (LDA, GGA like PBE, hybrids like B3LYP, ωB97X-D). Good accuracy at roughly HF cost: the workhorse of chemistry and materials science (Nobel 1998). Known weaknesses: dispersion (fixed with corrections), self-interaction error, strongly correlated systems.</p>
<h3>What you can compute</h3>
<p>Equilibrium geometries, reaction energies and barriers, vibrational frequencies (IR), NMR shifts, excitation energies (TD-DFT for UV-Vis), dipole moments, charges, orbital pictures (HOMO/LUMO for reactivity).</p>
<h3>Quantum computing for chemistry</h3>
<p>Strongly correlated molecules (FeMoco in nitrogenase, some catalysts) are exponentially hard classically. Quantum computers could represent their wavefunctions natively, via algorithms like phase estimation or variational eigensolvers; useful advantage likely needs fault-tolerant machines.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>If a method scales as $N^7$, how much longer does a molecule twice as big take?</p><details><summary>Show solution</summary><p>$2^7=128$ times.</p></details></div>
<div class="prob"><p>Why does a minimal basis set give poor results for polarised bonds?</p><details><summary>Show solution</summary><p>Too few functions to let orbitals change shape; polarisation functions (d on carbon, p on hydrogen) are needed.</p></details></div>
<div class="prob"><p>What does a large HOMO–LUMO gap suggest about a molecule?</p><details><summary>Show solution</summary><p>Kinetic stability and low reactivity; absorption at shorter wavelengths.</p></details></div>
</div>
''', ['d2-21', 'd3-25', 'd2-22'])

add('d3-27', 'Advanced', r'''
<p>Materials chemistry designs and makes substances with useful properties: battery electrodes, solar absorbers, catalysts, semiconductors, magnets, ceramics, porous frameworks and biomaterials. It links atomic structure to bulk performance.</p>
<h2>Core ideas</h2>
<h3>Structure–property relationships</h3>
<p>Bonding type sets the basics: metallic (conductive, ductile), ionic and covalent ceramics (hard, brittle, high-melting, often insulating), molecular solids (soft), polymers. Crystal structure, defects, grain size and composition then fine-tune: doping a semiconductor, adding carbon to iron for steel, creating oxygen vacancies in an oxide catalyst.</p>
<h3>Synthesis routes</h3>
<ul><li><b>Solid-state reactions:</b> grind and heat powders (ceramics, battery cathodes).</li>
<li><b>Solution methods:</b> sol–gel, hydrothermal/solvothermal (zeolites, MOFs), precipitation, colloidal nanoparticle synthesis.</li>
<li><b>Vapour deposition:</b> CVD, ALD (atomic-layer precision for chips), sputtering, MBE (thin films).</li>
<li><b>Electrochemical deposition</b>, 3D printing, self-assembly.</li></ul>
<h3>Characterisation</h3>
<p>X-ray diffraction (crystal phase and structure), electron microscopy (SEM for surfaces, TEM to atomic resolution), spectroscopy (XPS for surface chemistry, Raman), thermal analysis (TGA, DSC), surface area (BET gas adsorption), electrochemical testing.</p>
<h3>Key material families</h3>
<ul><li><b>Energy storage:</b> Li-ion cathodes (layered LiNiMnCoO₂, olivine LiFePO₄), anodes (graphite, silicon), solid electrolytes, sodium-ion alternatives.</li>
<li><b>Photovoltaics:</b> silicon, CdTe, metal-halide perovskites (cheap, efficient, but stability is a challenge).</li>
<li><b>Catalysts:</b> supported metal nanoparticles, zeolites, single-atom catalysts, electrocatalysts for water splitting and CO₂ reduction.</li>
<li><b>Porous materials:</b> zeolites and metal–organic frameworks for gas storage, separation and carbon capture.</li>
<li><b>2D materials:</b> graphene, MoS₂, hBN.</li>
<li><b>Biomaterials:</b> hydroxyapatite (bone), titanium alloys (implants), hydrogels.</li></ul>
<h3>Materials discovery</h3>
<p>High-throughput DFT databases (Materials Project) and ML models screen candidate compositions; self-driving labs combine robotic synthesis with Bayesian optimisation. See the computational materials discovery lesson.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why are ceramics brittle while metals are ductile?</p><details><summary>Show solution</summary><p>Metals' non-directional bonding lets dislocations glide; in ceramics, shifting ions brings like charges together and directional covalent bonds resist slip, so cracks propagate instead.</p></details></div>
<div class="prob"><p>Which technique tells you whether your synthesised powder is the intended crystal phase?</p><details><summary>Show solution</summary><p>Powder X-ray diffraction, compared with the reference pattern.</p></details></div>
<div class="prob"><p>Why is LiFePO₄ considered safer than LiCoO₂ for batteries?</p><details><summary>Show solution</summary><p>Strong P–O bonds hold oxygen in the structure, so it resists thermal runaway and oxygen release; it also avoids cobalt.</p></details></div>
</div>
''', ['d3-18', 'd2-25'])

add('d3-28', 'Advanced', r'''
<p>Surfaces are where materials meet the world: where catalysis, corrosion, adhesion, wetting and sensing happen. At the nanoscale, a large fraction of atoms are on the surface and quantum effects appear, so materials behave differently from their bulk forms, which powers nanomedicine and nanotechnology.</p>
<h2>Core ideas</h2>
<h3>Surface energy and wetting</h3>
<p>Surface atoms have fewer neighbours, so surfaces cost energy (surface tension, J/m²). Liquids bead or spread depending on the balance of interfacial energies, measured by the contact angle (Young's equation): water on a lotus leaf beads (superhydrophobic, &gt;150°); on clean glass it spreads. Surfactants (soaps, detergents, lung surfactant) lower surface tension and form micelles above the critical micelle concentration.</p>
<h3>Adsorption</h3>
<p><b>Physisorption</b> (weak, van der Waals) and <b>chemisorption</b> (bond formation). The Langmuir isotherm assumes a monolayer of equivalent sites: coverage $\theta=\frac{KP}{1+KP}$. BET theory extends to multilayers and measures surface areas (activated carbon: ~1000 m²/g; MOFs up to ~7000 m²/g).</p>
<h3>Heterogeneous catalysis</h3>
<p>Reactants adsorb, react on the surface, products desorb. The <b>Sabatier principle</b>: the best catalysts bind intermediates neither too weakly nor too strongly, giving "volcano plots" of activity. Active sites are often steps, edges and defects. Examples: catalytic converters (Pt, Pd, Rh), ammonia synthesis (Fe), electrocatalysts (Pt for fuel cells, IrO₂ for oxygen evolution).</p>
<h3>Nanoscale effects</h3>
<ul><li><b>Surface-to-volume ratio:</b> a 5 nm particle has ~25% of its atoms on the surface: more reactive (gold, inert in bulk, is catalytic as nanoparticles).</li>
<li><b>Quantum confinement:</b> in semiconductor quantum dots, smaller size widens the band gap, so emission colour is tuned by size (Nobel 2023).</li>
<li><b>Plasmonics:</b> gold and silver nanoparticles absorb strongly at size- and shape-dependent wavelengths (red gold colloids; lateral-flow pregnancy and COVID tests use them).</li>
<li><b>Melting point depression</b> and different magnetic behaviour (superparamagnetism).</li></ul>
<h3>Making and controlling nanomaterials</h3>
<p>Bottom-up (colloidal synthesis with ligands controlling size and shape, self-assembly) and top-down (lithography). Surface ligands keep particles dispersed and set their chemistry.</p>
<h3>Nanomedicine</h3>
<p>Lipid nanoparticles deliver mRNA vaccines and siRNA drugs; liposomal formulations (e.g. liposomal doxorubicin) change drug distribution; iron oxide nanoparticles serve as MRI contrast and for hyperthermia. In the body, particles get coated with proteins (the "protein corona") that dictate their fate, and size governs clearance by kidneys (&lt;~6 nm) or liver and spleen.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Langmuir: $K=0.5$ atm⁻¹. Coverage at 2 atm? At 20 atm?</p><details><summary>Show solution</summary><p>$1/2=50\%$; $10/11=91\%$.</p></details></div>
<div class="prob"><p>A CdSe quantum dot emits green. Will a larger dot emit bluer or redder?</p><details><summary>Show solution</summary><p>Redder: less confinement, smaller gap.</p></details></div>
<div class="prob"><p>Fraction of atoms on the surface: roughly, for a cube of $n^3$ atoms, it's $\approx6/n$. Estimate for $n=10$ and $n=1000$.</p><details><summary>Show solution</summary><p>~50% (≈ 49% exactly) versus ~0.6%.</p></details></div>
</div>
''', ['d3-27', 'd3-4'])
