L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d10-1', 'Advanced', r'''
<p>Systems engineering manages the design of complex systems (spacecraft, hospitals' device ecosystems, autonomous vehicles, large research instruments) whose parts are built by different teams and must work together. Its job is to make sure the whole works, not just each part.</p>
<h2>Core ideas</h2>
<h3>The V-model</h3>
<p>Left side, going down: stakeholder needs → system requirements → architecture → subsystem requirements → component design. Bottom: implementation. Right side, going up: component tests → subsystem integration and verification → system verification → validation with users. Each level on the right verifies the matching level on the left. Agile and iterative variants run many small V's.</p>
<h3>Requirements engineering</h3>
<p>Capture needs from all stakeholders (users, operators, maintainers, regulators). Good requirements are necessary, unambiguous, testable, feasible and traceable. Distinguish functional ("shall measure heart rate") from non-functional (accuracy, reliability, safety, cost, mass, power). <b>Traceability</b> links each requirement to design elements and tests. Requirements creep and ambiguity are top causes of project failure.</p>
<h3>Architecture and interfaces</h3>
<p>Decompose functions and allocate them to subsystems. Define <b>interfaces</b> (mechanical, electrical, data, thermal) precisely in interface control documents: most integration failures happen at interfaces (the Mars Climate Orbiter was lost to a units mismatch between teams). Model-based systems engineering (SysML) keeps a single consistent system model.</p>
<h3>Trade studies and budgets</h3>
<p>Compare alternatives against weighted criteria. Track budgets (mass, power, data rate, cost, error) with margins that shrink as design matures.</p>
<h3>Risk and life cycle</h3>
<p>Risk matrices (likelihood × consequence), mitigation plans, technology readiness levels (TRL 1–9), design reviews (SRR, PDR, CDR), configuration management (controlled change of baselined designs), and thinking across the whole life cycle: manufacturing, operation, maintenance, disposal.</p>
''' + P(('Rewrite "the system should be fast" as a verifiable requirement.', 'E.g. "The system shall return a result within 2 s for 95% of requests under a load of 100 requests per second."'),
('Why do integration problems cluster at interfaces?', 'Each team optimises its own subsystem with assumptions about the other side; mismatched units, timing, tolerances or protocols surface only when connected.'),
('What does TRL 4 vs TRL 9 mean roughly?', 'TRL 4: component validated in the lab. TRL 9: system proven in successful operational use.')), ['d9-2'])

add('d10-2', 'Advanced', r'''
<p>Complex systems are made of many interacting parts whose collective behaviour can't be understood by studying parts alone: ecosystems, brains, economies, the internet, cells. Network science provides tools to analyse their connection structure.</p>
<h2>Core ideas</h2>
<h3>Hallmarks of complex systems</h3>
<p>Emergence (flocking, consciousness, traffic jams), nonlinearity and feedback, self-organisation, adaptation, tipping points and phase transitions, heavy-tailed distributions (power laws), and sensitivity to initial conditions (chaos).</p>
<h3>Network measures</h3>
<ul><li><b>Degree distribution:</b> many real networks are heavy-tailed: a few hubs, many sparsely connected nodes.</li>
<li><b>Path length:</b> "small world": any two nodes are typically few steps apart.</li>
<li><b>Clustering coefficient:</b> friends of friends are friends.</li>
<li><b>Centrality:</b> degree, betweenness (bridges), closeness, eigenvector/PageRank (connected to important nodes).</li>
<li><b>Communities/modules:</b> densely connected groups (modularity, Louvain/Leiden).</li>
<li><b>Assortativity:</b> do hubs connect to hubs?</li></ul>
<h3>Network models</h3>
<ul><li><b>Erdős–Rényi random graphs:</b> edges independent; Poisson degrees; a giant component emerges suddenly when mean degree exceeds 1.</li>
<li><b>Watts–Strogatz:</b> a few random shortcuts in a lattice create small worlds.</li>
<li><b>Barabási–Albert:</b> growth plus preferential attachment ("rich get richer") gives scale-free degree distributions.</li>
<li>Stochastic block models for communities.</li></ul>
<h3>Dynamics on networks</h3>
<p>Epidemics spread faster through hubs (and vaccinating hubs is efficient); robustness: scale-free networks survive random failures but are fragile to targeted hub attacks; cascading failures (power grids); synchronisation (fireflies, neurons); opinion dynamics.</p>
<h3>In biology and medicine</h3>
<p>Protein interaction networks (disease genes cluster in modules), metabolic networks, gene regulatory networks, connectomes, drug–target networks, contact networks in epidemiology. Tools: NetworkX, igraph, graph-tool, Cytoscape, Gephi.</p>
''' + P(('In a network of 1000 nodes with 3000 edges, average degree?', '$2\\times3000/1000=6$.'),
('Why might immunising the most-connected individuals stop an epidemic more efficiently than random vaccination?', 'Hubs drive most transmission chains; removing them fragments the contact network.'),
('What does high betweenness centrality signal about a protein?', 'It lies on many shortest paths between others, bridging modules, so disrupting it may have broad effects.')), ['d1-30', 'd4-35'])

add('d10-3', 'Advanced', r'''
<p>Systems neuroscience studies how populations of neurons and brain circuits produce perception, action, memory and decisions. It bridges cellular neuroscience and behaviour.</p>
<h2>Core ideas</h2>
<h3>Circuits and pathways</h3>
<ul><li><b>Vision:</b> retina → thalamus (LGN) → primary visual cortex (V1: orientation-tuned cells) → ventral "what" stream (object recognition in inferotemporal cortex) and dorsal "where/how" stream (motion, spatial action). Deep CNNs trained on images predict ventral-stream responses surprisingly well.</li>
<li><b>Motor:</b> motor cortex, basal ganglia (action selection; dopamine), cerebellum (timing, error-correction), spinal circuits.</li>
<li><b>Memory:</b> hippocampus (episodic memory, place cells, grid cells in entorhinal cortex: Nobel 2014), consolidation into cortex during sleep.</li>
<li><b>Reward and learning:</b> dopamine neurons signal reward prediction errors, the same quantity used in reinforcement learning (temporal-difference learning).</li>
<li><b>Decision making:</b> parietal and prefrontal neurons accumulate evidence to a threshold (drift–diffusion models).</li></ul>
<h3>Coding principles</h3>
<p>Rate and timing codes; tuning curves; population codes (information distributed across many neurons, decoded by weighted combinations); neural manifolds (population activity lies on low-dimensional surfaces); sparse coding; normalisation; prediction and predictive coding; oscillations (theta, gamma) coordinating regions.</p>
<h3>Methods</h3>
<p>Large-scale electrophysiology (Neuropixels probes record thousands of neurons), two-photon calcium imaging, optogenetics and chemogenetics for causal manipulation, fMRI and EEG/MEG in humans, lesion studies, and behavioural tasks in animals (mice, monkeys) and humans. Dimensionality reduction and decoding analyses are central.</p>
<h3>Clinical links</h3>
<p>Parkinson's disease (basal ganglia circuit dysfunction; deep brain stimulation), epilepsy (network hyperexcitability), depression and addiction (reward circuits), stroke recovery (plasticity).</p>
''' + P(('What does a reward prediction error signal encode?', 'The difference between received and expected reward: positive for surprisingly good outcomes, negative for worse than expected.'),
('Why record from many neurons simultaneously rather than one at a time?', 'Population structure, correlations and trial-by-trial dynamics are only visible jointly; single neurons miss the collective code.'),
('A place cell fires when an animal is in one location. Which brain region?', 'Hippocampus (CA1/CA3).')), ['d4-31'])

add('d10-4', 'Advanced', r'''
<p>Computational neuroscience builds mathematical and computational models of the nervous system, from ion channels to cognition, to explain data and generate predictions. It also feeds ideas to and from artificial intelligence.</p>
<h2>Core ideas</h2>
<h3>Single-neuron models</h3>
<ul><li><b>Hodgkin–Huxley:</b> membrane as capacitor with voltage-gated Na⁺ and K⁺ conductances: $C\frac{dV}{dt}=-g_{Na}m^3h(V-E_{Na})-g_Kn^4(V-E_K)-g_L(V-E_L)+I$, with gating variables obeying first-order kinetics. Reproduces action potentials quantitatively.</li>
<li><b>Leaky integrate-and-fire:</b> $\tau\frac{dV}{dt}=-(V-V_{rest})+RI$; spike and reset at threshold. Cheap; used for large networks.</li>
<li>Izhikevich, FitzHugh–Nagumo (phase-plane analysis), multi-compartment dendritic models.</li></ul>
<h3>Networks and dynamics</h3>
<p>Excitatory–inhibitory balanced networks, attractor networks (Hopfield networks store memories as stable states; ring attractors for head direction), firing-rate models $\tau\dot{\mathbf r}=-\mathbf r+f(W\mathbf r+\mathbf I)$, oscillations from E–I loops. Mean-field theory links spiking networks to rate dynamics.</p>
<h3>Learning rules</h3>
<p>Hebbian learning, spike-timing-dependent plasticity (strengthen if pre fires just before post), homeostatic plasticity, reinforcement learning with dopamine as the error signal. The question of how brains perform credit assignment (is there biological backprop?) is open.</p>
<h3>Normative and statistical models</h3>
<p>Efficient coding (neurons maximise information under constraints), Bayesian brain (perception as inference combining priors and noisy evidence), drift–diffusion models of decisions. Statistical models of data: generalised linear models of spiking, latent dynamical systems (LFADS), decoders for BCIs.</p>
<h3>Deep learning as models of the brain</h3>
<p>Task-trained neural networks reproduce representations in visual, auditory and language areas; recurrent networks trained on tasks reveal plausible circuit mechanisms. Tools: Brian2, NEST, NEURON simulators.</p>
''' + P(('A LIF neuron has τ = 20 ms, threshold 15 mV above rest, constant input RI = 20 mV. Time to first spike from rest?', '$V(t)=20(1-e^{-t/20})=15\\Rightarrow t=20\\ln4\\approx27.7$ ms.'),
('What does a Hopfield network do?', 'Stores patterns as attractors; given a partial or noisy pattern it settles to the closest stored one (content-addressable memory).'),
('In STDP, what happens if the presynaptic spike comes just after the postsynaptic one?', 'The synapse is typically weakened (depression).')), ['d10-3', 'd1-32', 'd2-14'])

add('d10-5', 'Advanced', r'''
<p>Neural engineering designs technology that interfaces with the nervous system to measure, repair, replace or enhance its function: cochlear implants, deep brain stimulators, neuroprosthetics, spinal cord stimulators and brain–computer interfaces.</p>
<h2>Core ideas</h2>
<h3>Recording</h3>
<p>Spatial and temporal resolution trade off against invasiveness: scalp EEG (non-invasive, cm resolution), ECoG (electrodes on the cortex surface), intracortical microelectrode arrays (single neurons; Utah arrays, flexible polymer probes), peripheral nerve cuffs, EMG. Electrode–tissue interface: impedance, noise, the foreign-body response (glial scarring degrades signals over months), biocompatible and flexible materials (platinum-iridium, iridium oxide, PEDOT, polyimide, parylene).</p>
<h3>Stimulation</h3>
<p>Electrical current depolarises neurons. Safe stimulation uses charge-balanced biphasic pulses below charge-density limits to avoid tissue and electrode damage. Applications:</p>
<ul><li><b>Cochlear implants:</b> the most successful neuroprosthesis (over a million users); electrode arrays stimulate the auditory nerve by frequency.</li>
<li><b>Deep brain stimulation:</b> Parkinson's tremor, dystonia, OCD, epilepsy; closed-loop "adaptive" DBS senses beta oscillations and adjusts.</li>
<li><b>Spinal cord stimulation:</b> chronic pain; targeted epidural stimulation helped people with paralysis walk with assistance.</li>
<li><b>Vagus nerve stimulation</b>, retinal prostheses, sacral nerve stimulation.</li>
<li>Non-invasive: TMS, tDCS, focused ultrasound.</li></ul>
<h3>Engineering constraints</h3>
<p>Power (wireless inductive powering, batteries), heat (tissue heating limit ~1–2 °C), hermetic packaging, long-term reliability, MRI compatibility, miniaturisation, low-noise amplifiers, data bandwidth, and surgical access. Regulation as class III medical devices.</p>
<h3>Optogenetics and beyond</h3>
<p>Light-sensitive channels expressed in specific neurons allow cell-type-specific control in research; translation to humans is being explored (vision restoration). Ultrasound neuromodulation and magnetic methods are emerging.</p>
''' + P(('Why are stimulation pulses charge-balanced?', 'Net DC charge drives irreversible electrochemical reactions that damage tissue and corrode electrodes.'),
('Why do recording quality of intracortical arrays often decline over months?', 'The foreign-body response forms glial scar tissue around the electrodes, increasing distance and impedance to neurons.'),
('Which neuroprosthesis is most widely used?', 'The cochlear implant.')), ['d10-3', 'd9-19'])

add('d10-6', 'Advanced', r'''
<p>A brain–computer interface (BCI) decodes brain activity to control external devices (cursors, keyboards, robotic arms, speech synthesisers) and sometimes encodes information back into the brain. BCIs are restoring communication and movement to people with paralysis.</p>
<h2>Core ideas</h2>
<h3>Signal sources</h3>
<ul><li><b>Non-invasive EEG:</b> safe, cheap; low bandwidth. Paradigms: P300 (attention to flashing symbols), SSVEP (looking at flickering targets), motor imagery (mu/beta rhythm changes).</li>
<li><b>ECoG and stereo-EEG:</b> higher signal quality; often in epilepsy patients.</li>
<li><b>Intracortical arrays:</b> single-neuron activity from motor or speech areas; highest performance. Endovascular electrodes (via blood vessels) are a less invasive middle ground.</li></ul>
<h3>Decoding pipeline</h3>
<ol><li>Acquire and preprocess (filter, detect spikes or extract band power, remove artefacts).</li>
<li>Extract features.</li>
<li>Decode intent: linear filters and Kalman filters mapping neural activity to velocity, classifiers for discrete choices, recurrent neural networks for handwriting and speech.</li>
<li>Control the device, with feedback (visual, sometimes sensory stimulation).</li>
<li>Recalibrate as signals drift; closed-loop co-adaptation between user and decoder.</li></ol>
<h3>Milestones</h3>
<p>Intracortical BCIs let people with tetraplegia control robotic arms, type by imagining handwriting (~90 characters per minute), and decode attempted speech into text and synthesised voice at conversational rates (2023–2024 studies). Sensory feedback via stimulation of somatosensory cortex adds a sense of touch. Commercial implanted systems are in clinical trials.</p>
<h3>Challenges and ethics</h3>
<p>Long-term stability, surgery risks, wireless high-bandwidth data, decoder robustness, user training burden, cost and access, and neuroethics: privacy of neural data, consent, identity and agency, and responsibilities when devices are discontinued.</p>
''' + P(('Why do intracortical BCIs outperform EEG for fine control?', 'They record individual neurons with high spatial and temporal resolution; EEG blurs activity through the skull.'),
('What is the role of a Kalman filter in a cursor BCI?', 'It combines a model of how intended velocity evolves with noisy neural observations to estimate smooth cursor velocity.'),
('Name one neuroethical concern specific to BCIs.', 'Privacy of neural data, which could reveal intentions or health information, among others.')), ['d10-5', 'd7-3'])

add('d10-7', 'Advanced', r'''
<p>Molecular dynamics (MD) simulates the motion of atoms in biomolecules over time using physics. It shows how proteins flex, bind ligands, open channels and fold, complementing static structures from experiments or prediction.</p>
<h2>Core ideas</h2>
<h3>How MD works</h3>
<ol><li>Start from a structure; add solvent (water box), ions, and a membrane if needed.</li>
<li>Choose a <b>force field</b> (AMBER, CHARMM, OPLS) giving energy as bonds + angles + torsions + Lennard-Jones + Coulomb terms.</li>
<li>Minimise energy, then equilibrate at target temperature and pressure (thermostats, barostats).</li>
<li>Integrate Newton's equations with velocity Verlet at 1–2 fs steps (constraining bonds to hydrogen), using periodic boundary conditions and particle-mesh Ewald for long-range electrostatics.</li>
<li>Run production for ns to µs; analyse trajectories.</li></ol>
<p>Software: GROMACS, AMBER, OpenMM, NAMD; GPUs make microseconds routine for moderate systems; special-purpose machines (Anton) reach milliseconds.</p>
<h3>Analysis</h3>
<p>RMSD and RMSF (flexibility per residue), hydrogen bonds, contacts, principal component analysis of motions, clustering conformations, Markov state models (kinetics between states), free energy landscapes.</p>
<h3>The sampling problem</h3>
<p>Many biological events (folding, large conformational changes, slow unbinding) take ms–s, beyond direct simulation. <b>Enhanced sampling:</b> replica exchange, metadynamics (bias collective variables to escape minima), umbrella sampling, accelerated MD, and alchemical free energy methods. Coarse-grained models (Martini) reach larger systems and longer times by merging atoms into beads.</p>
<h3>Accuracy and validation</h3>
<p>Force fields are approximations; water models, protonation states and starting structures matter. Compare with experiments (NMR order parameters, HDX, SAXS). Machine-learned potentials trained on quantum data improve accuracy for small molecules and materials.</p>
''' + P(('Why is the time step limited to ~2 fs?', 'Hydrogen bond vibrations have ~10 fs periods; larger steps make integration unstable (constraining them allows 2 fs; hydrogen mass repartitioning allows 4 fs).'),
('A 100 ns simulation shows a ligand never leaves its pocket. Can you conclude it binds tightly?', 'No: real unbinding may take seconds or longer; use free energy methods or enhanced sampling.'),
('What does high RMSF in a loop indicate?', 'That region is flexible and fluctuates a lot around its average position.')), ['d4-37', 'd2-28', 'd8-18'])

add('d10-8', 'Advanced', r'''
<p>Systems pharmacology models how drugs act across the whole body and its networks, combining pharmacokinetics, mechanistic biology and patient variability to predict efficacy and toxicity. Quantitative systems pharmacology (QSP) models are used by regulators and drug developers to choose doses and design trials.</p>
<h2>Core ideas</h2>
<h3>From one target to networks</h3>
<p>Drugs rarely act on a single target in isolation: networks have redundancy and feedback, so blocking one node can be compensated (e.g. MAPK pathway reactivation after BRAF inhibition). Network analysis identifies combination targets and predicts side effects from off-target binding.</p>
<h3>Model types</h3>
<ul><li><b>Population PK/PD:</b> nonlinear mixed-effects models (NONMEM, Monolix, nlmixr) describe typical drug behaviour and between-patient variability with covariates (weight, kidney function, genotype). The standard for dose selection.</li>
<li><b>Physiologically based PK (PBPK):</b> compartments for real organs with blood flows and tissue partitioning; predicts drug interactions, children's doses and organ impairment effects (Simcyp, PK-Sim).</li>
<li><b>QSP:</b> mechanistic ODE models of disease biology plus drug action (e.g. glucose–insulin systems, tumour–immune interactions, bone remodelling).</li>
<li>Exposure–response models linking drug levels to efficacy and adverse events.</li></ul>
<h3>Uses</h3>
<p>First-in-human dose selection, choosing regimens for trials, virtual populations and in-silico trials, extrapolation to paediatrics, predicting drug–drug interactions (regulators accept PBPK in place of some clinical studies), and understanding why drugs fail.</p>
<h3>Good practice</h3>
<p>Fit to data, quantify parameter uncertainty and identifiability (many parameters, few measurements), validate against independent data, sensitivity analysis, and document assumptions transparently (model-informed drug development guidance).</p>
''' + P(('Why include body weight as a covariate in a population PK model?', 'Clearance and volume often scale with size; accounting for it explains variability and supports weight-based dosing.'),
('What advantage does PBPK have for predicting a drug\'s levels in children?', 'It encodes organ sizes, blood flows and enzyme maturation, allowing mechanistic extrapolation where data are scarce.'),
('Why might inhibiting one kinase lose efficacy over time even without mutations?', 'Network feedback and compensatory pathways reactivate downstream signalling.')), ['d5-10', 'd4-35'])

add('d10-9', 'Advanced', r'''
<p>Computational immunology uses data analysis and modelling to understand the immune system: predicting which peptides T cells see, analysing immune repertoires, modelling infection and vaccine responses, and designing immunotherapies.</p>
<h2>Core ideas</h2>
<h3>Epitope prediction</h3>
<p>T cells recognise peptides presented by MHC (HLA) molecules. Models predict peptide–MHC binding and presentation from sequence (NetMHCpan, MHCflurry), trained on binding assays and mass-spectrometry immunopeptidomics. HLA diversity means predictions are allele-specific. Uses: vaccine design, neoantigen prediction for personalised cancer vaccines. Predicting T-cell receptor recognition itself remains much harder.</p>
<h3>Immune repertoire sequencing</h3>
<p>Sequencing B-cell and T-cell receptor genes (AIRR-seq) reveals clonal diversity and expansion. Analyses: V(D)J gene usage, CDR3 sequences, clonotype frequencies, diversity indices, clonal lineages and somatic hypermutation trees for B cells, and searching for public clonotypes shared across people responding to the same antigen. Single-cell methods pair receptor sequences with gene expression.</p>
<h3>Antibody informatics</h3>
<p>Structure prediction for antibodies (CDR loops, especially H3, are hard), developability prediction (aggregation, viscosity), humanisation, and ML-guided affinity optimisation using antibody language models.</p>
<h3>Mechanistic models</h3>
<p>ODE models of within-host viral dynamics (target cells, infected cells, virus) estimate viral half-lives and drug efficacy (HIV models revealed rapid turnover, motivating combination therapy); models of germinal centre selection; T-cell population dynamics; epidemiological models linking immunity to transmission.</p>
<h3>Systems immunology</h3>
<p>High-dimensional profiling (flow and mass cytometry, single-cell RNA-seq, serology) with clustering and signatures predicting vaccine responses or disease severity.</p>
''' + P(('Why must epitope predictions be HLA-allele specific?', 'Each HLA allele has a different binding groove preferring different peptide motifs.'),
('A T-cell clonotype rises from 0.01% to 5% of the repertoire after vaccination. Interpretation?', 'Clonal expansion, likely a vaccine-specific response (to be confirmed with antigen-specific assays).'),
('In a basic viral dynamics model, what does a rapid fall in viral load after starting a drug tell you?', 'The virus and infected cells turn over quickly (short half-lives) and the drug blocks new infection effectively.')), ['d4-27', 'd8-4'])
