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

