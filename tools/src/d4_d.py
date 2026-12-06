L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d4-31', 'Core', r'''
<p>Neuroscience studies the nervous system, from ion channels to behaviour and thought. It connects biology, physics (electrical signals), computation (neural coding, inspiration for AI) and medicine (stroke, epilepsy, depression, neurodegeneration).</p>
<h2>Core ideas</h2>
<h3>Neurons and glia</h3>
<p>~86 billion neurons in the human brain, each with dendrites (inputs), a cell body, an axon (output, up to a metre long) and synapses (~10¹⁴–10¹⁵ in total). Glia are as numerous: astrocytes (support, synapse regulation, blood–brain barrier), oligodendrocytes and Schwann cells (myelin), microglia (immune cells).</p>
<h3>The action potential</h3>
<p>Resting potential ~−70 mV. When depolarised past threshold (~−55 mV), voltage-gated Na⁺ channels open, Na⁺ rushes in, and the membrane spikes to ~+40 mV (positive feedback); Na⁺ channels then inactivate and K⁺ channels open, repolarising. A refractory period makes spikes travel one way. All-or-none: information is coded in spike timing and rate. Myelin insulates axons, so spikes jump between nodes of Ranvier (saltatory conduction): up to ~120 m/s versus ~1 m/s unmyelinated. Multiple sclerosis destroys myelin.</p>
<h3>Synapses</h3>
<p>At chemical synapses, an arriving spike opens voltage-gated Ca²⁺ channels; Ca²⁺ triggers vesicles to release neurotransmitter, which binds receptors on the next neuron. Excitatory (glutamate via AMPA/NMDA receptors) or inhibitory (GABA, glycine). Modulators (dopamine, serotonin, noradrenaline, acetylcholine) tune circuits over longer timescales, mostly via GPCRs. The neuron sums inputs in space and time and fires if threshold is crossed. Most psychiatric drugs act at synapses (SSRIs block serotonin reuptake; antipsychotics block dopamine D2 receptors; benzodiazepines boost GABA-A).</p>
<h3>Plasticity, learning and memory</h3>
<p>"Cells that fire together wire together" (Hebb). <b>Long-term potentiation</b>: NMDA receptors act as coincidence detectors (need both glutamate and depolarisation), letting Ca²⁺ in, which strengthens the synapse by adding AMPA receptors. The hippocampus is crucial for forming new episodic memories (patient H.M.). Artificial neural networks are loosely inspired by these ideas.</p>
<h3>Organisation of the nervous system</h3>
<p>Central (brain, spinal cord) and peripheral (somatic and autonomic: sympathetic "fight or flight", parasympathetic "rest and digest"). Brain regions: cortex (perception, action, cognition; organised into maps such as the motor and somatosensory homunculi), thalamus (relay), basal ganglia (action selection; Parkinson's), cerebellum (coordination, timing), hippocampus (memory), amygdala (emotion, fear), hypothalamus (homeostasis), brainstem (breathing, heart rate, arousal).</p>
<h3>Sensory systems</h3>
<p>Receptors transduce stimuli into electrical signals: photoreceptors (light via rhodopsin), hair cells (sound, balance), mechanoreceptors (touch; Piezo channels, Nobel 2021), chemoreceptors (smell via ~400 odorant GPCRs, taste).</p>
<h3>Methods</h3>
<p>Electrophysiology (patch clamp, multi-electrode arrays like Neuropixels), imaging (calcium indicators, fMRI, EEG/MEG), optogenetics (light-controlled channels to activate or silence specific neurons), connectomics (electron microscopy maps of wiring; the full fly brain was mapped in 2024), and computational models.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Tetrodotoxin (pufferfish) blocks voltage-gated Na⁺ channels. Effect?</p><details><summary>Show solution</summary><p>No action potentials: paralysis, including the breathing muscles.</p></details></div>
<div class="prob"><p>How long does a signal take to travel 1 m along a myelinated axon at 100 m/s versus an unmyelinated one at 1 m/s?</p><details><summary>Show solution</summary><p>10 ms versus 1 s.</p></details></div>
<div class="prob"><p>Why is the NMDA receptor called a coincidence detector?</p><details><summary>Show solution</summary><p>It opens only when glutamate is bound <em>and</em> the membrane is depolarised (removing its Mg²⁺ block), i.e. when pre- and postsynaptic neurons are active together.</p></details></div>
</div>
''', ['d4-4', 'd4-19'])

add('d4-32', 'Advanced', r'''
<p>The microbiome is the community of trillions of microbes living in and on us, especially in the gut. It digests fibre, makes vitamins, trains the immune system, protects against pathogens and affects drug metabolism, and it's linked (sometimes causally, often not yet) to many diseases.</p>
<h2>Core ideas</h2>
<h3>Composition</h3>
<p>Bacterial cells in the body roughly equal human cells in number (~3.8×10¹³, mostly in the colon). The gut is dominated by Bacillota (Firmicutes) and Bacteroidota, plus archaea, fungi and many phages. Each person's composition is fairly unique and stable, shaped by birth mode, early feeding, diet, antibiotics, geography and genetics. Skin, mouth, airways and vagina each host distinct communities.</p>
<h3>Functions</h3>
<ul><li><b>Fermentation of dietary fibre</b> into short-chain fatty acids (butyrate fuels colon cells and is anti-inflammatory; acetate, propionate affect metabolism).</li>
<li>Vitamin K and B-vitamin synthesis; bile acid transformation.</li>
<li><b>Colonisation resistance:</b> occupying niches so pathogens can't (why antibiotics can trigger <i>C. difficile</i> infection).</li>
<li>Immune education: germ-free mice have underdeveloped immune systems.</li>
<li>Drug metabolism: gut bacteria inactivate digoxin and reactivate the toxicity of some chemotherapy (irinotecan); they influence responses to checkpoint immunotherapy.</li></ul>
<h3>How it's studied</h3>
<ul><li><b>16S rRNA amplicon sequencing:</b> who's there (genus level), cheaply.</li>
<li><b>Shotgun metagenomics:</b> all genes, species and strain resolution, functional potential (see bioinformatics).</li>
<li>Metatranscriptomics, metabolomics: what they're doing.</li>
<li>Culturing ("culturomics"), gnotobiotic (germ-free) animal models colonised with defined communities.</li></ul>
<p>Data are compositional (relative abundances sum to 1), which requires special statistics; diversity is measured within samples (alpha) and between samples (beta).</p>
<h3>Health and disease</h3>
<p>Altered microbiomes ("dysbiosis") are associated with inflammatory bowel disease, obesity, type 2 diabetes, colorectal cancer, allergies and even neurological conditions via the gut–brain axis. Association is not causation: disease and its treatment change the microbiome too. Strong causal evidence exists for recurrent <i>C. difficile</i>, where <b>faecal microbiota transplantation</b> cures ~80–90% of patients (now approved as standardised products).</p>
<h3>Interventions</h3>
<p>Diet (fibre diversity), probiotics (evidence is mixed and strain-specific), prebiotics, defined bacterial consortia, phages targeting specific bacteria, and engineered microbes delivering therapeutics.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A study finds lower Faecalibacterium in IBD patients. Give two explanations besides "low Faecalibacterium causes IBD".</p><details><summary>Show solution</summary><p>Inflammation itself depletes it (reverse causation); IBD medications or diet changes alter it (confounding).</p></details></div>
<div class="prob"><p>Why do broad-spectrum antibiotics predispose to <i>C. difficile</i> infection?</p><details><summary>Show solution</summary><p>They wipe out competing commensals and change bile acids, removing colonisation resistance so spores can germinate and grow.</p></details></div>
<div class="prob"><p>16S or shotgun metagenomics to ask which antibiotic-resistance genes are present?</p><details><summary>Show solution</summary><p>Shotgun: 16S only identifies taxa, not their gene content.</p></details></div>
</div>
''', ['d4-25', 'd4-27'])

add('d4-33', 'Advanced', r'''
<p>Cancer is a disease of cells that escape the controls on growth, evolve within the body and invade other tissues. Cancer biology combines genetics, cell signalling, immunology and evolution, and it's where many of the most advanced therapies (targeted drugs, immunotherapy, CAR-T) were born.</p>
<h2>Core ideas</h2>
<h3>Cancer is genetic and evolutionary</h3>
<p>Tumours arise from accumulated somatic mutations (plus epigenetic changes) in a single lineage. Each advantageous change lets a subclone outgrow its neighbours: <b>clonal evolution</b>. Most cancers need several "hits" over years, which is why risk rises with age. Causes: replication errors (bad luck accounts for many), carcinogens (tobacco, UV), viruses (HPV, hepatitis B/C, EBV), inherited predisposition (BRCA1/2, Lynch syndrome, Li–Fraumeni).</p>
<h3>Oncogenes and tumour suppressors</h3>
<ul><li><b>Oncogenes:</b> activated versions of normal growth genes; one mutated copy suffices (gain of function). RAS, MYC, EGFR, HER2, BRAF, PIK3CA.</li>
<li><b>Tumour suppressors:</b> brakes and caretakers; both copies must be lost (Knudson's two-hit hypothesis from retinoblastoma). TP53 (mutated in ~half of cancers), RB1, PTEN, APC, BRCA1/2.</li></ul>
<h3>The hallmarks of cancer</h3>
<p>Hanahan and Weinberg's framework: sustained proliferative signalling, evading growth suppressors, resisting cell death, replicative immortality (telomerase), inducing angiogenesis (new blood vessels), activating invasion and metastasis, reprogramming metabolism (Warburg effect), and evading immune destruction; enabled by genome instability and tumour-promoting inflammation (with further additions in recent updates).</p>
<h3>The tumour microenvironment and metastasis</h3>
<p>Tumours are ecosystems: cancer cells plus fibroblasts, immune cells, blood vessels and matrix, which can support or suppress growth. Metastasis (invasion, entering blood, surviving, exiting, colonising distant organs) causes ~90% of cancer deaths. Epithelial–mesenchymal transition helps cells move.</p>
<h3>Treatment</h3>
<ul><li><b>Surgery, radiotherapy, chemotherapy</b> (kill dividing cells; side effects on hair, gut and marrow).</li>
<li><b>Targeted therapy:</b> imatinib for BCR-ABL (transformed chronic myeloid leukaemia survival), trastuzumab for HER2⁺ breast cancer, EGFR and ALK inhibitors in lung cancer, PARP inhibitors exploiting BRCA defects (synthetic lethality), KRAS G12C inhibitors.</li>
<li><b>Immunotherapy:</b> checkpoint inhibitors (durable responses in melanoma, lung cancer), CAR-T cells (B-cell leukaemias and lymphomas), bispecific antibodies, cancer vaccines.</li>
<li><b>Precision oncology:</b> sequencing tumours to match therapies; liquid biopsies (circulating tumour DNA) to detect and monitor.</li></ul>
<h3>Resistance</h3>
<p>Because tumours are diverse, therapy selects resistant subclones. Strategies: combinations, sequencing drugs, adaptive therapy.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why do inherited BRCA1 mutations raise cancer risk dramatically even though cells still have one good copy?</p><details><summary>Show solution</summary><p>Every cell already has one hit, so only one more somatic loss is needed to remove homologous-recombination repair.</p></details></div>
<div class="prob"><p>Explain why PARP inhibitors kill BRCA-deficient tumour cells but spare normal cells.</p><details><summary>Show solution</summary><p>Synthetic lethality: blocking PARP-mediated repair creates breaks that normal cells fix by homologous recombination; BRCA-deficient cells can't, and die.</p></details></div>
<div class="prob"><p>Is a gene amplified 20-fold in a tumour more likely an oncogene or a tumour suppressor?</p><details><summary>Show solution</summary><p>An oncogene (more copies, more activity). Tumour suppressors are typically deleted or inactivated.</p></details></div>
</div>
''', ['d4-20', 'd4-14', 'd4-27'])

add('d4-34', 'Advanced', r'''
<p>Some animals regrow limbs, hearts or even heads; humans regenerate liver and skin but scar elsewhere. Regenerative biology studies how regeneration works and how to induce it, aiming to repair damaged tissues and organs.</p>
<h2>Core ideas</h2>
<h3>Regeneration across species</h3>
<ul><li><b>Planarian flatworms:</b> a small fragment regrows an entire animal, thanks to pluripotent stem cells (neoblasts) spread through the body.</li>
<li><b>Axolotls and newts:</b> regrow limbs, tail, spinal cord, parts of heart and eye. A <b>blastema</b> forms: a mass of dedifferentiated, lineage-restricted progenitors that rebuilds the structure with correct patterning. Requires nerves and specific wound epidermis signals.</li>
<li><b>Zebrafish:</b> regenerate fins, heart (cardiomyocytes re-enter the cell cycle), retina.</li>
<li><b>Mammals:</b> neonatal mice regenerate heart in the first week; adult mammals regenerate the liver (hepatocytes divide to restore mass after up to ~2/3 removal), skin, gut lining, blood, bone fractures, fingertips (if the nail bed is kept), deer antlers. Most other injuries heal with fibrotic scars.</li></ul>
<h3>Mechanisms</h3>
<p>Resident stem cells, dedifferentiation, transdifferentiation, and proliferation of mature cells; signals from the wound (Wnt, FGF, BMP, retinoic acid), the immune system (macrophages are required for salamander limb regeneration) and bioelectric cues. Positional memory tells cells what to rebuild. Scarring trades function for speed and infection control.</p>
<h3>Regenerative medicine strategies</h3>
<ul><li><b>Cell therapy:</b> stem cell–derived cells (retinal pigment epithelium, dopamine neurons, islets), haematopoietic transplants.</li>
<li><b>Tissue engineering:</b> scaffolds (biodegradable polymers, decellularised organs) seeded with cells; bioprinting; engineered skin, cartilage, bladders, tracheas.</li>
<li><b>Organoids</b> and organ-on-chip for modelling and eventually transplantation.</li>
<li><b>In vivo reprogramming:</b> converting fibroblasts into cardiomyocytes or neurons in place; partial reprogramming to reverse cellular ageing signatures (active research).</li>
<li><b>Drugs and biologics</b> that promote regeneration or block fibrosis.</li>
<li><b>Xenotransplantation:</b> gene-edited pig organs (first pig heart and kidney transplants into living patients since 2022).</li></ul>
<h3>Challenges</h3>
<p>Vascularising thick tissues, integrating with nerves, immune rejection, tumour risk, scaling manufacturing and regulatory approval.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why can the liver regrow after partial removal but the heart can't after a heart attack?</p><details><summary>Show solution</summary><p>Hepatocytes readily re-enter the cell cycle; adult human cardiomyocytes have almost stopped dividing, so damage is replaced by fibrotic scar.</p></details></div>
<div class="prob"><p>What is a blastema?</p><details><summary>Show solution</summary><p>A mass of proliferating progenitor cells formed at an amputation site that regrows and patterns the lost structure.</p></details></div>
<div class="prob"><p>What's the main obstacle to engineering a thick organ like a kidney in the lab?</p><details><summary>Show solution</summary><p>Vascularisation: oxygen diffuses only ~100–200 µm, so cells deeper inside die without a perfusable blood-vessel network.</p></details></div>
</div>
''', ['d4-22', 'd4-23'])

add('d4-35', 'Advanced', r'''
<p>Systems biology studies how components (genes, proteins, metabolites) interact to produce the behaviour of cells and organisms. It combines large-scale measurements with mathematical models, asking questions reductionism alone can't answer: why oscillations, switches or robustness emerge.</p>
<h2>Core ideas</h2>
<h3>Networks</h3>
<p>Biology as graphs: protein–protein interaction networks, gene regulatory networks, metabolic networks, signalling networks. Typical properties: a few highly connected hubs, modularity, recurring motifs (feed-forward loops, negative and positive feedback). Network analysis predicts gene function ("guilt by association") and disease modules.</p>
<h3>Dynamic models</h3>
<p>Write ODEs for concentrations: production minus degradation, with regulation terms. Gene regulation is often modelled with Hill functions $\frac{x^n}{K^n+x^n}$, where $n$ (cooperativity) sharpens responses. Design principles discovered this way:</p>
<ul><li><b>Negative feedback:</b> speeds response, reduces noise; with delay, produces <b>oscillations</b> (circadian clocks, p53 pulses, the "repressilator" synthetic circuit).</li>
<li><b>Positive feedback:</b> bistability and memory (cell fate decisions, the lac operon, cell-cycle commitment).</li>
<li><b>Incoherent feed-forward loops:</b> pulse generation, adaptation, fold-change detection.</li>
<li><b>Robustness:</b> bacterial chemotaxis adapts perfectly to any background level through integral feedback.</li></ul>
<h3>Stochasticity</h3>
<p>Small numbers of molecules (a few copies of a transcription factor, one or two gene copies) make expression noisy. Identical cells in identical environments differ. Modelled with the chemical master equation and simulated with the Gillespie algorithm. Noise can be harmful or useful (bet-hedging in bacterial persistence).</p>
<h3>Constraint-based metabolic models</h3>
<p><b>Flux balance analysis:</b> genome-scale stoichiometric matrix $S$, steady state $S\mathbf v=0$, bounds on fluxes, and linear programming to maximise an objective (growth). Predicts gene knockout effects and guides metabolic engineering without knowing kinetic parameters.</p>
<h3>Omics and data-driven systems biology</h3>
<p>Transcriptomics, proteomics, metabolomics, single-cell and spatial data, perturbation screens; inferring networks from data; multi-omics integration; whole-cell models; and increasingly ML foundation models trained on cell data (see bioinformatics).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A protein is made at rate 10 nM/min and degraded with half-life 20 min. Steady-state level?</p><details><summary>Show solution</summary><p>$k=\ln2/20=0.0347$/min; steady state $=10/0.0347\approx288$ nM. Time to reach it is set by the degradation rate (~4–5 half-lives).</p></details></div>
<div class="prob"><p>What does increasing the Hill coefficient do to a dose–response curve?</p><details><summary>Show solution</summary><p>Makes it steeper (more switch-like) around $K$.</p></details></div>
<div class="prob"><p>FBA predicts a knockout is lethal but the strain grows. Two possible reasons?</p><details><summary>Show solution</summary><p>Missing alternative pathway or isozyme in the model; wrong medium or objective assumptions; gene annotation errors.</p></details></div>
</div>
''', ['d4-11', 'd1-32', 'd1-35'])

add('d4-36', 'Advanced', r'''
<p>Structural biology determines the 3D shapes of biological molecules and complexes, revealing how they work at atomic detail. It's the foundation of rational drug design, protein engineering, and understanding mechanisms from ion channels to the ribosome.</p>
<h2>Core ideas</h2>
<h3>Why structure</h3>
<p>Function follows form: an enzyme's active-site geometry, a channel's selectivity filter, an antibody's binding loops. Seeing a drug bound to its target explains potency and guides improvement.</p>
<h3>X-ray crystallography</h3>
<p>Grow a crystal of the protein; X-rays diffract from the ordered lattice (Bragg's law); measure spot intensities. The <b>phase problem</b>: detectors capture intensities but not phases, recovered by molecular replacement (using a similar structure, now often an AlphaFold model), heavy-atom methods or anomalous scattering. Fourier transform gives an electron-density map; build and refine an atomic model. Resolution ~1–3 Å typical. Most of the Protein Data Bank came from crystallography. Limitation: crystallising some proteins (membrane proteins, flexible complexes) is very hard.</p>
<h3>Cryo-electron microscopy</h3>
<p>Flash-freeze molecules in thin vitreous ice; image hundreds of thousands of particles with an electron microscope; computationally align and average 2D images into a 3D reconstruction (single-particle analysis). The "resolution revolution" (direct electron detectors, ~2013) brought near-atomic resolution to large complexes and membrane proteins without crystals. Cryo-electron tomography images molecules inside cells.</p>
<h3>NMR spectroscopy</h3>
<p>Solution structures of smaller proteins (&lt;~40 kDa) and, uniquely, their dynamics on many timescales; also fragment screening for drug discovery.</p>
<h3>Other methods</h3>
<p>Small-angle X-ray scattering (overall shape in solution), hydrogen–deuterium exchange MS (flexibility, binding sites), crosslinking MS, FRET and single-molecule methods, and integrative modelling combining many data types.</p>
<h3>Prediction</h3>
<p>AlphaFold2 (2020) predicts single-chain structures with often experimental accuracy; AlphaFold3, RoseTTAFold and others predict complexes with proteins, nucleic acids and ligands. Confidence scores (pLDDT, PAE) indicate reliability. Prediction hasn't replaced experiment for novel complexes, conformational changes and precise ligand poses, but it transformed the field. Generative design (RFdiffusion, ProteinMPNN) creates new proteins.</p>
<h3>Reading structures</h3>
<p>Use PyMOL, ChimeraX or Mol* to view PDB entries; check resolution, R-free (crystallography) or local resolution (cryo-EM), and B-factors (flexibility).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>You want the structure of a 600 kDa membrane transporter complex. Which method first?</p><details><summary>Show solution</summary><p>Single-particle cryo-EM: suited to large membrane complexes without crystals.</p></details></div>
<div class="prob"><p>An AlphaFold model has pLDDT &lt; 50 over a 60-residue region. Interpretation?</p><details><summary>Show solution</summary><p>Low confidence, often an intrinsically disordered or flexible region; don't over-interpret its coordinates.</p></details></div>
<div class="prob"><p>What is the phase problem?</p><details><summary>Show solution</summary><p>Diffraction measures amplitudes (intensities) but loses the phases needed to compute the electron-density map by Fourier transform.</p></details></div>
</div>
''', ['d4-17', 'd2-18', 'd1-37'])

add('d4-37', 'Advanced', r'''
<p>Biophysics uses the concepts and tools of physics to understand biological systems: the forces that fold proteins, the mechanics of cells, how molecular motors move and how signals are sensed. It answers "how" questions quantitatively.</p>
<h2>Core ideas</h2>
<h3>Scales and the role of thermal energy</h3>
<p>At the molecular scale, thermal energy $k_BT\approx4.1$ pN·nm ≈ 0.6 kcal/mol is the yardstick. Molecular motors generate a few piconewtons; a hydrogen bond is a few $k_BT$; ATP hydrolysis gives ~20 $k_BT$. Life operates in a world where random thermal kicks are comparable to its forces.</p>
<h3>Life at low Reynolds number</h3>
<p>For a bacterium, viscosity dominates inertia ($Re\sim10^{-5}$): stop pushing and it stops in less than an atom's width. Swimming requires non-reciprocal motion (rotating helical flagella), as Purcell explained.</p>
<h3>Diffusion</h3>
<p>Molecules move by random walk: $\langle x^2\rangle=2Dt$ per dimension. A protein ($D\approx10$ µm²/s) crosses a bacterium (1 µm) in ~0.05 s but would take years to travel 1 m. Hence active transport by motors along cytoskeletal tracks, circulatory systems, and why cells are small. Stokes–Einstein: $D=\frac{k_BT}{6\pi\eta r}$.</p>
<h3>Molecular motors and machines</h3>
<p>Kinesin walks along microtubules in 8 nm steps, one ATP per step, stalling at ~6 pN; myosin pulls actin in muscle; dynein; the rotary ATP synthase; the bacterial flagellar motor. Measured with optical tweezers (Nobel 2018) and single-molecule fluorescence. They convert chemical energy into work using thermal fluctuations rectified by binding and ATP hydrolysis.</p>
<h3>Mechanics of biological materials</h3>
<p>DNA as a semiflexible polymer (persistence length ~50 nm; worm-like chain model fitted to force–extension curves); membranes with bending rigidity and tension; the cytoskeleton as an active gel; cells sense stiffness (mechanotransduction: stem cells differentiate differently on soft vs stiff substrates). Tissue mechanics in development and cancer.</p>
<h3>Thermodynamics of biomolecules</h3>
<p>Binding and folding free energies; cooperativity (Hill, MWC models); phase separation forming membraneless organelles (biomolecular condensates); electrostatics screened by salt (Debye length ~1 nm in cells).</p>
<h3>Methods</h3>
<p>Single-molecule force spectroscopy (optical/magnetic tweezers, AFM), fluorescence techniques (FRET, FRAP, FCS, super-resolution), calorimetry, scattering, patch clamp, and simulations (molecular dynamics, coarse-grained models).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A protein has $D=10$ µm²/s. How long to diffuse ~10 µm across a cell (3D: $\langle r^2\rangle=6Dt$)?</p><details><summary>Show solution</summary><p>$t=100/60\approx1.7$ s.</p></details></div>
<div class="prob"><p>Kinesin steps 8 nm against 6 pN. Work per step in $k_BT$ units (4.1 pN·nm)?</p><details><summary>Show solution</summary><p>48 pN·nm ≈ 12 $k_BT$, about half of the ~20 $k_BT$ from ATP: ~50–60% efficiency.</p></details></div>
<div class="prob"><p>Why must a 1 m long nerve axon use motor proteins to deliver proteins from the cell body?</p><details><summary>Show solution</summary><p>Diffusion time scales as distance squared: ~years for 1 m. Kinesin moves ~1 µm/s, about 10 days for 1 m.</p></details></div>
</div>
''', ['d2-12', 'd4-17', 'd2-10'])

