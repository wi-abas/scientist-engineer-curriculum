L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d4-1', 'Foundation', r'''
<p>Biology is an experimental science: almost everything we know came from carefully designed experiments, and living systems are variable enough that bad design gives confident wrong answers. This lesson covers how biologists reason and design experiments; the research section of the curriculum goes deeper.</p>
<h2>Core ideas</h2>
<h3>The cycle</h3>
<p>Observe → ask a question → form a testable, falsifiable hypothesis → predict what you'd see if it were true (and if false) → design an experiment → collect data → analyse → conclude, and revise. A good hypothesis proposes a mechanism and risks being wrong: "Gene X is required for wing development, so knocking it out will prevent wings forming."</p>
<h3>Variables and controls</h3>
<ul><li><b>Independent variable:</b> what you manipulate (drug dose).</li>
<li><b>Dependent variable:</b> what you measure (tumour size).</li>
<li><b>Controlled variables:</b> everything you hold constant (strain, age, diet, time of day).</li>
<li><b>Negative control:</b> where no effect is expected (vehicle-only, non-targeting siRNA) to show the effect isn't an artefact.</li>
<li><b>Positive control:</b> where an effect is known to occur, to show the assay can detect it.</li></ul>
<h3>Replication, randomisation, blinding</h3>
<p><b>Biological replicates</b> (independent animals, cultures, patients) capture real variability; <b>technical replicates</b> (the same sample measured twice) only measure assay noise, and treating them as independent inflates confidence ("pseudoreplication"). Randomise which subjects get which treatment to spread unknown confounders evenly. Blind the experimenter (and patients) to group identity to prevent bias in handling and scoring. Decide sample sizes beforehand with a power analysis.</p>
<h3>Model systems</h3>
<p>Biologists study tractable organisms whose biology generalises: <i>E. coli</i> (molecular biology), yeast (cell cycle, gene regulation), <i>C. elegans</i> (development, ageing, neurons), <i>Drosophila</i> (genetics, development), zebrafish (vertebrate development, transparent embryos), mice (mammalian physiology and disease), <i>Arabidopsis</i> (plants), human cell lines and organoids. Each has trade-offs between ease and relevance to humans.</p>
<h3>Correlation, causation and levels of evidence</h3>
<p>Observational associations suggest hypotheses; interventions (knockouts, drugs, randomised trials) test causation. Converging evidence from independent methods (genetic, pharmacological, biochemical) is far stronger than any single experiment.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>You test whether a compound kills bacteria by adding it in DMSO. What controls do you need?</p><details><summary>Show solution</summary><p>Negative: DMSO alone (vehicle) and untreated cells. Positive: a known antibiotic. Plus a no-cell blank for the assay readout.</p></details></div>
<div class="prob"><p>A student measures one mouse's blood glucose 6 times and reports n = 6. What's wrong?</p><details><summary>Show solution</summary><p>Those are technical replicates of one biological unit: n = 1. Use 6 independent mice.</p></details></div>
<div class="prob"><p>Turn "diet affects lifespan" into a falsifiable hypothesis with a prediction.</p><details><summary>Show solution</summary><p>"30% calorie restriction extends median lifespan in C57BL/6 mice": predict longer median survival in restricted versus ad libitum groups, randomised from the same cohort.</p></details></div>
</div>
''')

add('d4-2', 'Foundation', r'''
<p>Life is organised in levels, from molecules to the biosphere, and unified by one explanatory theory: evolution by natural selection. In Dobzhansky's words, nothing in biology makes sense except in its light.</p>
<h2>Core ideas</h2>
<h3>Levels of organisation</h3>
<p>Atoms → molecules → macromolecules → organelles → cells → tissues → organs → organ systems → organisms → populations → communities → ecosystems → biosphere. Each level has <b>emergent properties</b> not obvious from the parts: a single neuron doesn't think, a single water molecule isn't wet.</p>
<h3>Properties of life</h3>
<p>Cellular organisation, metabolism (using energy), homeostasis (keeping internal conditions stable), growth and development, reproduction, heredity (DNA), response to stimuli, and evolution of populations over generations.</p>
<h3>The tree of life</h3>
<p>Three domains: <b>Bacteria</b> and <b>Archaea</b> (prokaryotes: no nucleus) and <b>Eukarya</b> (nucleus and organelles: protists, fungi, plants, animals). All share the same genetic code and core machinery, strong evidence for a single common ancestor (LUCA), roughly 4 billion years ago. Mitochondria and chloroplasts descend from engulfed bacteria (endosymbiosis).</p>
<h3>Evolution in brief</h3>
<p>Darwin's logic: (1) individuals vary; (2) variation is heritable; (3) more offspring are produced than can survive; (4) individuals with variants better suited to the environment leave more offspring. So heritable traits that help survival and reproduction become more common: <b>natural selection</b>. Plus genetic drift, mutation, migration and sexual selection. Evolution acts on populations, not individuals, and has no foresight.</p>
<p>Evidence: fossils and transitional forms, comparative anatomy (homologous structures), DNA sequence similarity, biogeography, and evolution observed directly (antibiotic resistance, Lenski's 75,000+ generations of <i>E. coli</i>, Galápagos finch beaks).</p>
<h3>Why it matters to you</h3>
<p>Evolution explains antibiotic and drug resistance, cancer progression (clonal evolution within a tumour), viral variants, why mouse results sometimes don't translate to humans, and how to infer gene function from conservation across species.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Is a virus alive? Argue both sides using the properties of life.</p><details><summary>Show solution</summary><p>For: it has genetic material, evolves, reproduces (inside cells). Against: no cells, no own metabolism, can't reproduce independently. It's a boundary case.</p></details></div>
<div class="prob"><p>Explain antibiotic resistance with Darwin's four points.</p><details><summary>Show solution</summary><p>Bacteria vary (some carry resistance mutations or genes); it's heritable; antibiotics kill most; resistant ones survive and multiply, so the population becomes resistant.</p></details></div>
<div class="prob"><p>Why do human and chimpanzee DNA share ~98.8% identity?</p><details><summary>Show solution</summary><p>Recent common ancestry (~6–7 million years ago); too little time for many differences to accumulate.</p></details></div>
</div>
''')

add('d4-3', 'Foundation', r'''
<p>The cell is the basic unit of life. Knowing its parts and what each does is the map you'll use for everything from metabolism and signalling to disease and drug action.</p>
<h2>Core ideas</h2>
<h3>Prokaryotic vs eukaryotic cells</h3>
<p><b>Prokaryotes</b> (bacteria, archaea): ~1–5 µm, no nucleus (DNA in a nucleoid), no membrane-bound organelles, ribosomes (70S), often a cell wall, may have plasmids, flagella, pili. <b>Eukaryotes</b>: ~10–100 µm, DNA in a nucleus, an internal membrane system and organelles, 80S ribosomes, a cytoskeleton.</p>
<h3>Eukaryotic organelles</h3>
<table><tr><th>Organelle</th><th>Function</th></tr>
<tr><td>Nucleus</td><td>holds DNA; transcription; nuclear pores control traffic; nucleolus makes ribosomes</td></tr>
<tr><td>Ribosomes</td><td>protein synthesis (free in cytosol or on the ER)</td></tr>
<tr><td>Rough ER</td><td>synthesises and folds secreted and membrane proteins</td></tr>
<tr><td>Smooth ER</td><td>lipid synthesis, detoxification, Ca²⁺ storage</td></tr>
<tr><td>Golgi apparatus</td><td>modifies (glycosylation), sorts and ships proteins</td></tr>
<tr><td>Lysosomes</td><td>acidic digestion of macromolecules and old organelles</td></tr>
<tr><td>Peroxisomes</td><td>fatty acid oxidation, H₂O₂ breakdown</td></tr>
<tr><td>Mitochondria</td><td>ATP production; own DNA; apoptosis signalling</td></tr>
<tr><td>Chloroplasts (plants)</td><td>photosynthesis</td></tr>
<tr><td>Vacuole (plants)</td><td>storage, turgor pressure</td></tr>
<tr><td>Cytoskeleton</td><td>actin (shape, movement), microtubules (transport tracks, mitotic spindle), intermediate filaments (strength)</td></tr>
<tr><td>Plasma membrane</td><td>boundary, transport, signalling</td></tr></table>
<h3>The secretory pathway</h3>
<p>A secreted protein (insulin, an antibody) is made on ribosomes bound to the rough ER, threaded into the ER, folded, sent in vesicles to the Golgi, modified, packaged and released by exocytosis. Signal sequences in the protein act as address labels.</p>
<h3>Size and scale</h3>
<p>Cells stay small because volume grows faster than surface area ($r^3$ vs $r^2$): a big cell can't import nutrients fast enough. Diffusion over 10 µm takes ~0.1 s; over 1 mm, minutes; that's why large organisms need circulatory systems. A typical human cell contains ~10⁹–10¹⁰ protein molecules.</p>
<h3>Seeing cells</h3>
<p>Light microscopy (~200 nm resolution), fluorescence microscopy with tagged proteins (GFP), confocal and light-sheet for 3D, super-resolution (~20 nm), electron microscopy (~1 nm; cryo-EM to atomic detail).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Trace the path of an antibody from gene to outside a B cell.</p><details><summary>Show solution</summary><p>Nucleus (transcription) → mRNA exported → ribosomes on rough ER → ER folding and assembly → vesicle → Golgi (glycosylation) → secretory vesicle → exocytosis.</p></details></div>
<div class="prob"><p>Which organelles have their own DNA, and why?</p><details><summary>Show solution</summary><p>Mitochondria and chloroplasts: they descend from endosymbiotic bacteria.</p></details></div>
<div class="prob"><p>Antibiotics like streptomycin target 70S ribosomes. Why don't they harm human cells much?</p><details><summary>Show solution</summary><p>Human cytosolic ribosomes are 80S and structurally different. (Mitochondrial ribosomes are bacterial-like, which explains some side effects.)</p></details></div>
</div>
''', ['d4-2'])

add('d4-4', 'Foundation', r'''
<p>The membrane decides what enters and leaves every cell and organelle. Transport across membranes underlies nerve impulses, nutrient uptake, kidney function, drug absorption and how antibiotics and toxins get in.</p>
<h2>Core ideas</h2>
<h3>Structure: the fluid mosaic</h3>
<p>A phospholipid bilayer (~5 nm thick) with hydrophilic heads facing water and hydrophobic tails inside, spontaneously formed by the hydrophobic effect. Proteins are embedded (integral) or attached (peripheral); cholesterol tunes fluidity; glycolipids and glycoproteins face outward. Components move laterally: it's a 2D fluid.</p>
<h3>Permeability</h3>
<p>Small non-polar molecules (O₂, CO₂, steroid hormones) diffuse straight through. Water crosses slowly (faster through aquaporins). Ions and large polar molecules (glucose) essentially can't without proteins. This selectivity lets cells maintain very different inside and outside compositions.</p>
<h3>Passive transport (downhill)</h3>
<ul><li><b>Simple diffusion</b> down a concentration gradient (Fick's law: flux ∝ gradient × permeability).</li>
<li><b>Facilitated diffusion</b> through channels (ion channels: fast, often gated by voltage or ligands) or carriers (GLUT glucose transporters: saturable, like enzymes).</li>
<li><b>Osmosis:</b> water moves toward higher solute concentration.</li></ul>
<h3>Active transport (uphill)</h3>
<ul><li><b>Primary:</b> uses ATP directly. The <b>Na⁺/K⁺-ATPase</b> pumps 3 Na⁺ out and 2 K⁺ in per ATP, consuming ~20–40% of a resting cell's energy (and more in neurons). ABC transporters pump drugs out of cancer cells (multidrug resistance).</li>
<li><b>Secondary:</b> uses an existing ion gradient. SGLT1 in the gut co-transports glucose with Na⁺ running down its gradient (the basis of oral rehydration therapy).</li></ul>
<h3>Bulk transport</h3>
<p>Endocytosis (including receptor-mediated uptake of LDL cholesterol, and how many viruses and nanoparticle drugs enter) and exocytosis (secretion, neurotransmitter release).</p>
<h3>Membrane potential</h3>
<p>Pumps plus selective K⁺ leak channels make the inside negative (~−70 mV). Each ion's equilibrium potential follows the Nernst equation $E=\frac{RT}{zF}\ln\frac{[\text{out}]}{[\text{in}]}$; the resting potential is a weighted mix (Goldman equation). Changing permeability changes voltage: that's how neurons signal.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>K⁺ is 140 mM inside, 5 mM outside. Nernst potential at 37 °C?</p><details><summary>Show solution</summary><p>$61.5\log(5/140)=-89$ mV.</p></details></div>
<div class="prob"><p>Why do red blood cells burst in pure water?</p><details><summary>Show solution</summary><p>Water enters by osmosis toward the higher internal solute concentration; with no cell wall, they swell and lyse.</p></details></div>
<div class="prob"><p>Ouabain blocks the Na⁺/K⁺ pump. What happens to secondary active glucose uptake by SGLT?</p><details><summary>Show solution</summary><p>The Na⁺ gradient runs down, so SGLT loses its driving force and glucose uptake falls.</p></details></div>
</div>
''', ['d4-3', 'd3-4'])

add('d4-5', 'Core', r'''
<p>Metabolism is the network of chemical reactions that keeps cells alive: extracting energy from food, building molecules, and disposing of waste. It's central to physiology, nutrition, cancer (which rewires metabolism), and metabolic engineering.</p>
<h2>Core ideas</h2>
<h3>Catabolism and anabolism</h3>
<p>Catabolic pathways break molecules down and release energy (captured as ATP and NADH). Anabolic pathways build complex molecules and consume energy (ATP and NADPH). They're linked through a few central hubs: glucose-6-phosphate, pyruvate, acetyl-CoA.</p>
<h3>Energy currencies</h3>
<ul><li><b>ATP:</b> hydrolysis to ADP releases ~−50 kJ/mol under cellular conditions; couples to unfavourable reactions. A person turns over roughly their body weight in ATP per day.</li>
<li><b>NADH / FADH₂:</b> carry high-energy electrons to the electron transport chain.</li>
<li><b>NADPH:</b> reducing power for biosynthesis and antioxidant defence.</li>
<li><b>Acetyl-CoA:</b> a two-carbon unit feeding the citric acid cycle and fat synthesis.</li></ul>
<h3>Pathway map (the main roads)</h3>
<ul><li><b>Glycolysis</b> (cytosol): glucose → 2 pyruvate, +2 ATP, +2 NADH. Works without oxygen.</li>
<li><b>Fermentation:</b> without O₂, pyruvate → lactate (muscle) or ethanol (yeast) to regenerate NAD⁺.</li>
<li><b>Pyruvate dehydrogenase → citric acid cycle → oxidative phosphorylation</b> (mitochondria): complete oxidation to CO₂, ~30 ATP per glucose.</li>
<li><b>Pentose phosphate pathway:</b> NADPH and ribose for nucleotides.</li>
<li><b>Gluconeogenesis:</b> making glucose from lactate, amino acids, glycerol (liver, during fasting).</li>
<li><b>Glycogen</b> synthesis and breakdown: short-term glucose storage.</li>
<li><b>Fatty acid</b> β-oxidation (energy) and synthesis (storage).</li>
<li><b>Amino acid</b> metabolism; nitrogen removed as urea.</li></ul>
<h3>Regulation</h3>
<p>Flux is controlled at committed, irreversible steps (phosphofructokinase-1 in glycolysis) by allosteric effectors (ATP inhibits, AMP activates PFK-1), covalent modification (phosphorylation), enzyme amounts (gene expression), and hormones (insulin promotes storage; glucagon and adrenaline mobilise fuel). Opposing pathways are regulated reciprocally to avoid futile cycles.</p>
<h3>Metabolic states</h3>
<p>Fed: glucose stored as glycogen and fat. Fasting: liver releases glucose from glycogen, then gluconeogenesis; fat is mobilised. Prolonged starvation: ketone bodies fuel the brain. Exercise: rapid ATP from phosphocreatine and glycolysis, then oxidative metabolism.</p>
<h3>In disease and research</h3>
<p>Diabetes (insulin signalling failure), inborn errors (phenylketonuria), cancer's <b>Warburg effect</b> (high glycolysis even with oxygen, detected by FDG-PET). Metabolomics measures hundreds of metabolites by mass spectrometry; flux balance analysis models whole-cell metabolism (see systems biology).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why must muscle convert pyruvate to lactate during intense exercise?</p><details><summary>Show solution</summary><p>Oxygen supply can't keep up, so NADH builds up; making lactate regenerates NAD⁺ so glycolysis can continue producing ATP.</p></details></div>
<div class="prob"><p>What would high ATP and citrate levels do to glycolysis?</p><details><summary>Show solution</summary><p>Inhibit PFK-1, slowing glycolysis: the cell has plenty of energy.</p></details></div>
<div class="prob"><p>Why can't humans convert fatty acids into glucose (net)?</p><details><summary>Show solution</summary><p>Fatty acids give acetyl-CoA, and pyruvate dehydrogenase is irreversible; the two carbons entering the citric acid cycle are lost as CO₂, so there's no net gain of oxaloacetate for gluconeogenesis.</p></details></div>
</div>
''', ['d3-23', 'd3-11'])

add('d4-6', 'Core', r'''
<p>Cellular respiration extracts the energy stored in food and saves it as ATP. Its final stage, oxidative phosphorylation, is one of the most elegant machines in biology: a proton-driven rotary motor.</p>
<h2>Core ideas</h2>
<h3>The overall reaction</h3>
$$\text{C}_6\text{H}_{12}\text{O}_6+6\,\text{O}_2\to6\,\text{CO}_2+6\,\text{H}_2\text{O},\qquad\Delta G^\circ{'}\approx-2870\text{ kJ/mol}$$
<p>Done in many small steps so energy can be captured rather than lost as heat.</p>
<h3>Stage 1: glycolysis (cytosol)</h3>
<p>Ten enzymatic steps. An investment phase spends 2 ATP to phosphorylate and split glucose into two 3-carbon sugars; a payoff phase makes 4 ATP (by substrate-level phosphorylation) and 2 NADH. Net: 2 pyruvate, 2 ATP, 2 NADH.</p>
<h3>Stage 2: pyruvate oxidation and the citric acid cycle (mitochondrial matrix)</h3>
<p>Pyruvate → acetyl-CoA + CO₂ + NADH. Each acetyl-CoA joins oxaloacetate to form citrate, which is oxidised around the cycle back to oxaloacetate, releasing 2 CO₂ and producing 3 NADH, 1 FADH₂, 1 GTP/ATP. Per glucose (two turns): 6 NADH, 2 FADH₂, 2 ATP from the cycle. The CO₂ you exhale comes from here.</p>
<h3>Stage 3: oxidative phosphorylation (inner mitochondrial membrane)</h3>
<p><b>Electron transport chain:</b> NADH gives electrons to Complex I, FADH₂ to Complex II; electrons pass via ubiquinone, Complex III, cytochrome c and Complex IV to O₂, forming water. Complexes I, III and IV use the energy released to pump protons into the intermembrane space.</p>
<p><b>Chemiosmosis</b> (Mitchell, Nobel 1978): the proton gradient (~−200 mV plus a pH difference, the proton-motive force) drives protons back through <b>ATP synthase</b>, a rotary motor whose spinning rotor makes ATP from ADP + Pᵢ (~3 protons per ATP plus transport costs).</p>
<h3>The yield</h3>
<p>Modern estimates: ~2.5 ATP per NADH, ~1.5 per FADH₂, so ~30–32 ATP per glucose in total, about 34% efficiency; the rest becomes body heat.</p>
<h3>Poisons and uncouplers</h3>
<p>Cyanide and carbon monoxide block Complex IV, halting respiration. Rotenone blocks Complex I. Uncouplers (DNP, and naturally thermogenin/UCP1 in brown fat) let protons leak back without making ATP, releasing energy as heat: how newborns and hibernating animals stay warm. Oligomycin blocks ATP synthase.</p>
<h3>Mitochondria beyond ATP</h3>
<p>Mitochondria also make reactive oxygen species (signals and damage), buffer calcium, synthesise haem and steroids, and trigger apoptosis by releasing cytochrome c. Mitochondrial DNA is inherited maternally; mutations cause mitochondrial diseases.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How many CO₂ molecules are produced per glucose, and where?</p><details><summary>Show solution</summary><p>6: 2 at pyruvate dehydrogenase, 4 in the citric acid cycle.</p></details></div>
<div class="prob"><p>Compute ATP per glucose from 10 NADH and 2 FADH₂ plus substrate-level ATP.</p><details><summary>Show solution</summary><p>$10(2.5)+2(1.5)+4=32$ (minus transport costs for cytosolic NADH, giving ~30).</p></details></div>
<div class="prob"><p>Why does DNP (an uncoupler) cause weight loss and dangerous fever?</p><details><summary>Show solution</summary><p>The proton gradient dissipates as heat without ATP synthesis, so the body burns fuel much faster to meet ATP needs, raising temperature uncontrollably.</p></details></div>
</div>
''', ['d4-5', 'd3-10'])

add('d4-7', 'Core', r'''
<p>Photosynthesis captures sunlight to make sugar from CO₂ and water, releasing oxygen. It supplies nearly all the energy in ecosystems, the oxygen in the air, and the carbon in your body; improving it is a major goal for food security and climate.</p>
<h2>Core ideas</h2>
<h3>Overall</h3>
$$6\,\text{CO}_2+6\,\text{H}_2\text{O}\xrightarrow{\text{light}}\text{C}_6\text{H}_{12}\text{O}_6+6\,\text{O}_2$$
<p>The reverse of respiration. It takes place in chloroplasts: thylakoid membranes (light reactions) and the stroma (carbon fixation).</p>
<h3>Light-dependent reactions (thylakoids)</h3>
<p>Pigments (chlorophyll a and b, carotenoids) in antenna complexes absorb red and blue light (green is reflected) and funnel energy to reaction centres.</p>
<ol><li><b>Photosystem II</b> uses light to excite electrons; it replaces them by splitting water (2H₂O → O₂ + 4H⁺ + 4e⁻). That's where the oxygen comes from.</li>
<li>Electrons flow through plastoquinone, cytochrome b₆f (pumping protons) and plastocyanin to</li>
<li><b>Photosystem I</b>, which re-excites them with light to reduce NADP⁺ to NADPH.</li>
<li>The proton gradient drives <b>ATP synthase</b>, just like in mitochondria.</li></ol>
<p>Products: ATP and NADPH (plus O₂).</p>
<h3>The Calvin cycle (stroma)</h3>
<p>The enzyme <b>RuBisCO</b> fixes CO₂ onto the 5-carbon sugar RuBP, giving two 3-carbon molecules, which are reduced using ATP and NADPH to glyceraldehyde-3-phosphate (G3P). Most G3P regenerates RuBP; some exports to make glucose, sucrose and starch. Fixing 1 CO₂ costs 3 ATP and 2 NADPH.</p>
<p>RuBisCO is probably the most abundant protein on Earth, partly because it's slow (~3 reactions per second) and sometimes grabs O₂ instead of CO₂ (photorespiration), wasting energy, especially when hot and dry.</p>
<h3>C₄ and CAM plants</h3>
<p>Adaptations that concentrate CO₂ around RuBisCO: <b>C₄</b> plants (maize, sugarcane) fix CO₂ first in mesophyll cells and deliver it to bundle-sheath cells; <b>CAM</b> plants (cacti, pineapple) open stomata only at night to save water. Engineering C₄ traits into rice is a major research project.</p>
<h3>Efficiency and limits</h3>
<p>Typical crops convert ~1–2% of sunlight into biomass (theoretical maximum ~4.6% for C₃, ~6% for C₄). Limiting factors: light, CO₂, temperature, water, nutrients.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>In an experiment with ¹⁸O-labelled water, where does the label end up?</p><details><summary>Show solution</summary><p>In the released O₂, since water is split by photosystem II.</p></details></div>
<div class="prob"><p>How many ATP and NADPH are needed to make one glucose?</p><details><summary>Show solution</summary><p>6 CO₂ fixed: 18 ATP and 12 NADPH.</p></details></div>
<div class="prob"><p>Why are leaves green?</p><details><summary>Show solution</summary><p>Chlorophyll absorbs strongly in blue and red but poorly in green, which is reflected and transmitted.</p></details></div>
</div>
''', ['d4-6'])

add('d4-8', 'Foundation', r'''
<p>DNA stores the instructions for building and running every organism. Its structure immediately suggested how it copies itself, and understanding replication underlies PCR, sequencing, cancer biology and how many chemotherapy drugs and antivirals work.</p>
<h2>Core ideas</h2>
<h3>Structure</h3>
<p>DNA is a polymer of <b>nucleotides</b>: a deoxyribose sugar, a phosphate, and one of four bases: adenine (A), guanine (G) (purines), cytosine (C), thymine (T) (pyrimidines). Phosphodiester bonds link the 3′ carbon of one sugar to the 5′ carbon of the next, giving each strand a direction (5′→3′).</p>
<p>Two strands wind into a right-handed <b>double helix</b> (Watson, Crick, Franklin, Wilkins, 1953): sugar–phosphate backbones outside, bases paired inside, A–T (2 hydrogen bonds) and G–C (3). Strands are <b>antiparallel</b> and <b>complementary</b>: one strand's sequence determines the other's. ~10.5 base pairs per turn, 3.4 Å between pairs, major and minor grooves where proteins read the sequence.</p>
<p>The human genome has ~3.1 billion base pairs per haploid set: about 2 m of DNA per cell nucleus.</p>
<h3>Replication: semi-conservative</h3>
<p>Each strand serves as a template; each new double helix has one old and one new strand (Meselson–Stahl experiment, 1958).</p>
<ol><li><b>Initiation</b> at origins (one in <i>E. coli</i>; thousands in human chromosomes). <b>Helicase</b> unwinds; single-strand binding proteins hold strands apart; <b>topoisomerases</b> relieve twisting ahead (targets of some antibiotics and anticancer drugs).</li>
<li><b>Primase</b> lays a short RNA primer, because DNA polymerase can't start from scratch.</li>
<li><b>DNA polymerase</b> adds nucleotides only to a 3′ end, so synthesis goes 5′→3′. The <b>leading strand</b> is made continuously; the <b>lagging strand</b> in short Okazaki fragments.</li>
<li>Primers are removed and replaced with DNA; <b>ligase</b> seals the gaps.</li></ol>
<h3>Fidelity</h3>
<p>Correct base pairing (~1 error in 10⁵), polymerase proofreading via 3′→5′ exonuclease (→ 10⁷), and mismatch repair (→ ~10⁹–10¹⁰ per base per division). Defects in mismatch repair cause Lynch syndrome (hereditary colon cancer).</p>
<h3>Ends of chromosomes</h3>
<p>The lagging strand can't be fully copied at the ends, so linear chromosomes shrink each division. <b>Telomeres</b> (TTAGGG repeats) buffer this; <b>telomerase</b> extends them in stem cells and most cancers.</p>
<h3>PCR: replication in a tube</h3>
<p>Heat to separate strands (95 °C), cool to let primers anneal (~55–65 °C), extend with heat-stable polymerase (72 °C). Each cycle doubles the target: 30 cycles give ~10⁹ copies. Quantitative PCR measures how many cycles it takes to cross a threshold.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Write the complementary strand of 5′-ATGCCGTA-3′.</p><details><summary>Show solution</summary><p>3′-TACGGCAT-5′. Sequences are conventionally written 5′→3′, so reverse it: 5′-TACGGCAT-3′ (here the reversed string happens to read the same). This is the "reverse complement".</p></details></div>
<div class="prob"><p>DNA is 30% A. What are the percentages of T, G and C?</p><details><summary>Show solution</summary><p>T 30% (Chargaff), G and C 20% each.</p></details></div>
<div class="prob"><p>In qPCR, sample A crosses threshold at cycle 20, sample B at 23. Relative amount of target?</p><details><summary>Show solution</summary><p>A has $2^3=8$ times more (assuming 100% efficiency).</p></details></div>
<div class="prob"><p>AZT (an HIV drug) lacks a 3′-OH. How does it work?</p><details><summary>Show solution</summary><p>When incorporated by reverse transcriptase, no further nucleotide can be added: chain termination.</p></details></div>
</div>
''', ['d3-23'])

add('d4-9', 'Foundation', r'''
<p>Transcription copies a gene's DNA into RNA, the first step in using genetic information. It's where most gene regulation happens, and RNA itself turns out to do far more than carry messages: catalysis, regulation, and the basis of mRNA vaccines and RNA-based drugs.</p>
<h2>Core ideas</h2>
<h3>RNA vs DNA</h3>
<p>Ribose instead of deoxyribose (the extra 2′-OH makes RNA less stable), uracil (U) instead of thymine, and usually single-stranded, so it folds into complex shapes through internal base pairing (hairpins, loops).</p>
<h3>Types of RNA</h3>
<ul><li><b>mRNA:</b> carries coding sequence to ribosomes.</li>
<li><b>rRNA:</b> the catalytic core of the ribosome (a ribozyme).</li>
<li><b>tRNA:</b> adaptors carrying amino acids.</li>
<li><b>Regulatory RNAs:</b> microRNAs, siRNAs (silence mRNAs), long non-coding RNAs (e.g. XIST inactivates one X chromosome).</li>
<li><b>snRNAs</b> (splicing), <b>snoRNAs</b> (RNA modification).</li></ul>
<h3>Transcription</h3>
<p><b>RNA polymerase</b> binds a <b>promoter</b> upstream of a gene, unwinds DNA, and synthesises RNA 5′→3′ using the template (antisense) strand, so the RNA matches the coding (sense) strand with U for T. It needs no primer. Stages: initiation, elongation (~20–80 nt/s), termination.</p>
<ul><li><b>Bacteria:</b> one RNA polymerase; a sigma factor recognises promoters (−10 TATAAT and −35 boxes). Transcription and translation are coupled.</li>
<li><b>Eukaryotes:</b> Pol I (rRNA), Pol II (mRNA, most regulatory RNAs), Pol III (tRNA, 5S rRNA). Pol II needs general transcription factors (TFIID binds the TATA box) and is regulated by enhancers bound by specific transcription factors and the Mediator complex.</li></ul>
<h3>mRNA processing in eukaryotes</h3>
<ol><li><b>5′ cap</b> (7-methylguanosine): protects and helps ribosome binding.</li>
<li><b>Splicing:</b> the spliceosome removes introns and joins exons. <b>Alternative splicing</b> lets ~20,000 human genes make many more protein variants. Splicing errors cause diseases (spinal muscular atrophy; drugs like nusinersen correct them).</li>
<li><b>3′ poly(A) tail</b> (~200 A's): stability and export.</li></ol>
<p>Then export through nuclear pores. mRNA half-lives range from minutes to days, another control point.</p>
<h3>Measuring transcription</h3>
<p>RT-qPCR, RNA-seq (whole-transcriptome; see the bioinformatics section), single-cell RNA-seq, in situ hybridisation to see where genes are expressed.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Template strand 3′-TACGGATTC-5′. What's the mRNA?</p><details><summary>Show solution</summary><p>5′-AUGCCUAAG-3′.</p></details></div>
<div class="prob"><p>A gene has 4 exons; exons 2 and 3 can each be included or skipped. How many mRNA isoforms are possible (exons 1 and 4 always included)?</p><details><summary>Show solution</summary><p>$2\times2=4$.</p></details></div>
<div class="prob"><p>Why can't you directly express a human gene from genomic DNA in bacteria?</p><details><summary>Show solution</summary><p>Bacteria can't splice introns. Use cDNA (reverse-transcribed from mature mRNA) instead.</p></details></div>
</div>
''', ['d4-8'])

add('d4-10', 'Foundation', r'''
<p>Translation turns the nucleotide language of mRNA into the amino-acid language of proteins. The genetic code, the ribosome and the machinery around them are targets of many antibiotics and the basis of protein engineering and mRNA therapeutics.</p>
<h2>Core ideas</h2>
<h3>The genetic code</h3>
<p>Codons of three nucleotides each specify an amino acid: $4^3=64$ codons for 20 amino acids plus stop signals.</p>
<ul><li><b>Start:</b> AUG (methionine).</li>
<li><b>Stop:</b> UAA, UAG, UGA.</li>
<li><b>Redundant (degenerate):</b> most amino acids have several codons, often differing in the third position ("wobble"), so many single mutations are silent.</li>
<li><b>Nearly universal</b> across life, with minor exceptions (e.g. mitochondria).</li></ul>
<p>The <b>reading frame</b> is set by the start codon; inserting or deleting a number of bases not divisible by 3 shifts it (frameshift), scrambling everything after.</p>
<h3>The players</h3>
<ul><li><b>Ribosome:</b> large and small subunits of rRNA and protein, with A (aminoacyl), P (peptidyl) and E (exit) sites. The peptide bond is catalysed by rRNA: the ribosome is a ribozyme.</li>
<li><b>tRNA:</b> an anticodon pairs with the codon; the matching amino acid is attached at the other end by an <b>aminoacyl-tRNA synthetase</b>, which actually implements the code (with proofreading).</li></ul>
<h3>Steps</h3>
<ol><li><b>Initiation:</b> the small subunit binds the mRNA (eukaryotes: at the 5′ cap, scanning to the first AUG in good context; bacteria: at the Shine–Dalgarno sequence); initiator Met-tRNA pairs with AUG; the large subunit joins.</li>
<li><b>Elongation:</b> a charged tRNA enters the A site; the peptide is transferred onto it; the ribosome moves one codon (translocation), using GTP. ~5–20 amino acids per second.</li>
<li><b>Termination:</b> a release factor recognises the stop codon; the protein is released.</li></ol>
<p>Many ribosomes translate one mRNA at once (polysomes).</p>
<h3>After translation</h3>
<p>Proteins fold (helped by chaperones), are targeted by signal sequences (ER, mitochondria, nucleus), and are modified: phosphorylation, glycosylation, ubiquitination (a tag for destruction by the proteasome), cleavage (insulin from proinsulin), disulfide bonds. Over 400 types of post-translational modification are known.</p>
<h3>Antibiotics and therapeutics</h3>
<p>Tetracyclines block the A site, aminoglycosides cause misreading, macrolides block the exit tunnel, chloramphenicol blocks peptidyl transfer: all exploit bacteria–human ribosome differences. mRNA vaccines deliver an engineered mRNA (with modified uridines to avoid immune detection; Nobel 2023) that cells translate into the antigen.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Translate 5′-AUG GCU UGG AAA UAG-3′ (Ala = GCU, Trp = UGG, Lys = AAA).</p><details><summary>Show solution</summary><p>Met–Ala–Trp–Lys–stop.</p></details></div>
<div class="prob"><p>A mutation changes UGG to UGA. Type and likely effect?</p><details><summary>Show solution</summary><p>Nonsense mutation: premature stop, truncated protein (often degraded via nonsense-mediated decay).</p></details></div>
<div class="prob"><p>How many nucleotides of coding sequence encode a 300-amino-acid protein?</p><details><summary>Show solution</summary><p>903 including the stop codon.</p></details></div>
</div>
''', ['d4-9'])
