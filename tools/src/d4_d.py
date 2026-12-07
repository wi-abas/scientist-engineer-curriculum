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

