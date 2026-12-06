L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d10-11', 'Advanced', r'''
<p>Protein engineering creates proteins with new or improved properties: enzymes that work at high temperature, antibodies that bind a chosen target, biosensors, and entirely new proteins that don't exist in nature. It combines structural biology, evolution and, increasingly, deep learning.</p>
<h2>Core ideas</h2>
<h3>Directed evolution</h3>
<p>Mimic natural selection in the lab: (1) create a library of variants (error-prone PCR, DNA shuffling, site-saturation mutagenesis at chosen positions); (2) screen or select for the desired property; (3) use the best variants as parents for the next round. Selection (survival linked to function) handles far larger libraries than screening (measure each variant). Display technologies link genotype to phenotype: phage display, yeast and mRNA display, with FACS sorting. Nobel Prize 2018 (Arnold, Smith, Winter).</p>
<h3>Rational and semi-rational design</h3>
<p>Use structure and mechanism to choose mutations: stabilise with disulfides or proline substitutions, redesign active-site residues, graft loops, fuse domains. <b>Consensus design</b> (take the most common amino acid at each position across homologs) often raises thermostability. Computational tools: Rosetta, FoldX for stability predictions.</p>
<h3>Machine learning and generative design</h3>
<p>Protein language models score variants zero-shot; supervised models trained on deep mutational scanning data guide "ML-assisted directed evolution", cutting the number of experiments. Generative design: RFdiffusion creates new backbones for a desired function (binders, scaffolds for active sites), and ProteinMPNN designs sequences that fold into them; successes include de novo binders validated experimentally. Nobel Prize 2024 (Baker, Hassabis, Jumper).</p>
<h3>Applications</h3>
<p>Industrial enzymes (detergents, biofuels, food), green chemistry catalysts for drug synthesis, therapeutic antibodies and engineered enzymes, improved CRISPR and base editors, biosensors (fluorescent indicators like GCaMP), vaccine antigens (stabilised prefusion spike proteins used in COVID-19 vaccines), plastic-degrading enzymes.</p>
<h3>Practical loop</h3>
<p>Design → synthesise genes → express (usually in <i>E. coli</i> or yeast) → purify → assay function and stability → sequence the winners → feed data back into models.</p>
''' + P(('Why does selection allow larger libraries than screening?', 'Selection couples function to survival or capture, so billions of variants are filtered in parallel; screening measures variants one at a time.'),
('What is consensus design and why does it often stabilise proteins?', 'Choosing the most frequent residue at each aligned position across homologs; frequent residues are usually favourable, so the consensus is near a stability optimum.'),
('How might a protein language model pick mutations without any experimental data?', 'Score mutant sequences by likelihood relative to wild type; higher-likelihood substitutions are more compatible with evolutionary constraints.')), ['d4-17', 'd8-17', 'd4-24'])

add('d10-12', 'Advanced', r'''
<p>Metabolic engineering rewires the metabolism of cells (bacteria, yeast, algae, plants, mammalian cells) to produce useful chemicals: medicines, fuels, materials, food ingredients. It's how insulin, artemisinin precursors and many industrial chemicals are made.</p>
<h2>Core ideas</h2>
<h3>The design cycle</h3>
<p>Choose a product and host → design a pathway (often assembled from enzymes across species) → build it with DNA assembly → test production (titre, rate, yield) → learn and iterate. Yield is often expressed as grams of product per gram of substrate, against a theoretical maximum from stoichiometry.</p>
<h3>Computational tools</h3>
<ul><li><b>Genome-scale metabolic models</b> and <b>flux balance analysis</b>: predict growth and production for gene knockouts or overexpression; strain-design algorithms (OptKnock) find interventions that couple product formation to growth.</li>
<li><b>13C metabolic flux analysis:</b> feed labelled substrate and measure label patterns to infer actual fluxes.</li>
<li>Retrobiosynthesis tools propose enzyme routes to a target molecule.</li></ul>
<h3>Engineering strategies</h3>
<ul><li>Increase flux into the pathway (overexpress limiting enzymes, improve precursor supply, balance cofactors NADH/NADPH and ATP).</li>
<li>Delete competing pathways and feedback inhibition.</li>
<li>Balance expression to avoid accumulating toxic intermediates and wasting resources (promoter and ribosome binding site libraries, dynamic control with biosensors).</li>
<li>Improve enzymes by protein engineering; use compartments and scaffolds.</li>
<li>Tolerance engineering: products like ethanol and terpenes are toxic to the host.</li></ul>
<h3>Scale-up</h3>
<p>Bioreactors (stirred tank, fed-batch, continuous): control oxygen transfer, mixing, pH, temperature and feeding; genetic stability over many generations; downstream processing (separation, purification) often dominates cost. Economics drives everything: feedstock cost, titre–rate–yield, and competing petrochemical routes.</p>
<h3>Examples</h3>
<p>Insulin and other biologics in <i>E. coli</i> and CHO cells, semi-synthetic artemisinin in yeast, 1,3-propanediol, farnesene, heme protein for plant-based meat, cultured dairy proteins, engineered plants with improved nutrition.</p>
''' + P(('Why balance expression levels rather than maximising every enzyme?', 'Overexpression wastes resources and can accumulate toxic intermediates; the pathway runs best when steps are matched.'),
('What does flux balance analysis need, and what does it not need?', 'It needs the stoichiometric network, flux bounds and an objective; it doesn\'t need kinetic parameters.'),
('Why is downstream processing often the biggest cost?', 'Products are dilute in complex broth; separation and purification at scale are energy- and equipment-intensive.')), ['d4-35', 'd4-5', 'd10-11'])

add('d10-13', 'Advanced', r'''
<p>Synthetic genomics designs and builds genomes, from redesigned bacterial chromosomes to synthetic yeast. It tests what genomes minimally need, creates organisms with new capabilities, and pushes DNA synthesis technology forward.</p>
<h2>Core ideas</h2>
<h3>Writing DNA</h3>
<p>Chemical synthesis makes oligonucleotides (~200 bases) that are assembled into genes and larger constructs (Gibson assembly, Golden Gate, yeast homologous recombination). Costs have fallen but writing is still far more expensive than reading. Enzymatic DNA synthesis promises longer, cheaper, greener synthesis. Error correction and sequence verification are essential.</p>
<h3>Landmarks</h3>
<ul><li>Synthetic poliovirus genome (2002) and bacteriophage φX174, showing viral genomes could be built from scratch.</li>
<li><b>JCVI-syn1.0</b> (2010): a chemically synthesised <i>Mycoplasma</i> genome transplanted into a recipient cell. <b>JCVI-syn3.0</b> (2016): a minimal cell with 473 genes, ~a third of unknown function.</li>
<li><b>Sc2.0:</b> the synthetic yeast genome project, all 16 chromosomes redesigned (loxPsym sites allow "SCRaMbLE" rapid genome rearrangement for evolution experiments).</li>
<li><b>Recoded <i>E. coli</i></b>: genomes with reduced codon sets (Syn61) freeing codons for non-standard amino acids and conferring resistance to viruses.</li></ul>
<h3>Why recode genomes</h3>
<p>Freed codons let cells incorporate <b>non-canonical amino acids</b>, enabling new chemistries and biocontainment (organisms that die without a synthetic amino acid). Removing viral entry points yields phage-resistant production strains.</p>
<h3>Tools</h3>
<p>Genome-scale editing (MAGE, CRISPR), chromosome transplantation, and design software for codon optimisation, removing restriction sites and adding watermarks.</p>
<h3>Biosafety and governance</h3>
<p>Synthesis screening of orders against lists of sequences of concern, know-your-customer practices, institutional review, and international norms. Benefits (vaccines, materials, understanding life) are weighed against misuse risks; screening and oversight of synthesis are the main technical safeguards, and AI-assisted design has intensified attention to them.</p>
''' + P(('What did the minimal cell JCVI-syn3.0 reveal about our knowledge of biology?', 'Roughly a third of its essential genes had no known function, showing basic gaps in understanding even a minimal organism.'),
('Why does freeing a codon allow non-canonical amino acids?', 'The freed codon and its tRNA/synthetase pair can be reassigned to a new amino acid without disrupting normal translation.'),
('Name a technical safeguard used by DNA synthesis providers.', 'Screening ordered sequences against databases of sequences of concern and verifying customer legitimacy.')), ['d8-5', 'd4-10'])

add('d10-14', 'Advanced', r'''
<p>Nanotechnology engineers matter at the 1–100 nm scale, where quantum effects and surface area dominate. Nanomedicine applies it to diagnosis and therapy: drug delivery, imaging agents, vaccines and biosensors.</p>
<h2>Core ideas</h2>
<h3>Nanomaterials</h3>
<p>Liposomes and <b>lipid nanoparticles</b> (the delivery system of mRNA vaccines), polymeric nanoparticles (PLGA), micelles, dendrimers, gold nanoparticles (plasmonic heating, lateral-flow tests), iron oxide (MRI contrast, hyperthermia), quantum dots (imaging), silica, carbon nanotubes and graphene, DNA origami (programmable nanostructures).</p>
<h3>Why nanoscale helps in medicine</h3>
<ul><li>Carry poorly soluble drugs and protect fragile cargo (mRNA, siRNA) from degradation.</li>
<li>Change biodistribution: circulate longer (PEGylation), accumulate in leaky tumour vasculature (the EPR effect, which works better in mice than in humans), cross barriers.</li>
<li>Targeting ligands (antibodies, peptides, aptamers) for cell-specific delivery; in practice, organ tropism is driven largely by particle composition and the protein corona.</li>
<li>Controlled or triggered release (pH, enzymes, heat, light).</li>
<li>Multifunctionality: imaging plus therapy.</li></ul>
<h3>Biological barriers</h3>
<p>Within minutes, serum proteins coat particles (<b>protein corona</b>), changing what cells see. The mononuclear phagocyte system (liver, spleen) clears most particles; kidneys filter those below ~6 nm. Size, charge, shape and surface chemistry determine fate. Most injected nanoparticles end up in the liver.</p>
<h3>Characterisation</h3>
<p>Size and dispersity (dynamic light scattering, nanoparticle tracking), zeta potential (surface charge), electron microscopy, encapsulation efficiency, release kinetics, stability.</p>
<h3>Successes and reality check</h3>
<p>Approved products: liposomal doxorubicin and amphotericin, nab-paclitaxel, iron supplements, mRNA vaccines, patisiran (siRNA). Many other nanomedicines failed in trials despite impressive mouse data. Safety: long-term fate, immunogenicity (including anti-PEG antibodies), and nanomaterial toxicology.</p>
''' + P(('Why does PEGylation extend a nanoparticle\'s circulation time?', 'The hydrophilic polymer layer reduces protein adsorption and recognition by phagocytes.'),
('Why do mRNA vaccines need lipid nanoparticles?', 'Naked mRNA is rapidly degraded and can\'t cross cell membranes; LNPs protect it and deliver it into the cytoplasm.'),
('Why does strong tumour accumulation in mice often fail to translate to patients?', 'The EPR effect is far more pronounced in fast-growing mouse tumours than in heterogeneous human tumours.')), ['d3-28', 'd5-10'])

add('d10-15', 'Advanced', r'''
<p>Quantum information science studies how information behaves when carried by quantum systems. Its rules differ from classical information theory, enabling secure communication, more sensitive measurements and, potentially, computers that solve certain problems far faster.</p>
<h2>Prerequisites</h2>
<p>Quantum mechanics (states, superposition, measurement), linear algebra (complex vectors, unitary matrices, eigenvalues), probability.</p>
<h2>Core ideas</h2>
<h3>Qubits</h3>
<p>A qubit's state is $|\psi\rangle=\alpha|0\rangle+\beta|1\rangle$ with $|\alpha|^2+|\beta|^2=1$. Unlike a classical bit, it has a continuum of states (visualised on the <b>Bloch sphere</b>), but measurement in the computational basis yields 0 or 1 with probabilities $|\alpha|^2$ and $|\beta|^2$ and collapses the state: you can't read out $\alpha$ and $\beta$ from one copy.</p>
<h3>Operations</h3>
<p>Quantum gates are unitary matrices (reversible): X (bit flip), Z (phase flip), H (Hadamard: creates superposition), phase gates, and two-qubit entangling gates like CNOT. $n$ qubits have a state in a $2^n$-dimensional space: 50 qubits need $2^{50}$ complex amplitudes to describe classically.</p>
<h3>Entanglement</h3>
<p>States like the Bell state $\frac{1}{\sqrt2}(|00\rangle+|11\rangle)$ can't be written as a product of individual states. Measuring one qubit instantly determines the correlation with the other, but no information travels faster than light (the <b>no-communication theorem</b>). Bell inequality violations rule out local hidden variables (Nobel 2022). Entanglement is a resource measured in "ebits".</p>
<h3>Fundamental theorems</h3>
<ul><li><b>No-cloning:</b> you can't copy an unknown quantum state, which protects quantum cryptography and complicates error correction.</li>
<li><b>Holevo bound:</b> $n$ qubits can deliver at most $n$ classical bits of information.</li>
<li><b>Superdense coding</b> (2 bits via 1 qubit using shared entanglement) and <b>teleportation</b> (transfer a state using entanglement plus 2 classical bits).</li></ul>
<h3>Applications beyond computing</h3>
<p><b>Quantum key distribution</b> (BB84): eavesdropping disturbs the states and is detectable, giving information-theoretic security; deployed over fibre and satellites. <b>Quantum sensing and metrology:</b> atomic clocks, NV-centre magnetometers (sensing single-neuron magnetic fields and MRI at the nanoscale), squeezed light in LIGO, quantum-enhanced imaging. <b>Quantum networks</b> and repeaters are in development.</p>
''' + P(('A qubit is $\\frac{1}{\\sqrt3}|0\\rangle+\\sqrt{\\frac23}|1\\rangle$. Measurement probabilities?', '1/3 for 0, 2/3 for 1.'),
('Why does no-cloning matter for quantum cryptography?', 'An eavesdropper can\'t copy qubits to measure later without disturbing them, so interception is detectable.'),
('How many complex amplitudes describe 40 qubits?', '$2^{40}\\approx1.1\\times10^{12}$: about 17.6 TB at 16 bytes each.')), ['d2-21', 'd1-36'])

add('d10-16', 'Advanced', r'''
<p>Quantum computers manipulate qubits to run algorithms that exploit superposition and interference. For a few important problems they promise large speedups, especially simulating quantum systems like molecules and materials.</p>
<h2>Core ideas</h2>
<h3>How quantum speedup works</h3>
<p>Not by "trying all answers at once": measurement gives only one outcome. Algorithms arrange <b>interference</b> so that amplitudes of wrong answers cancel and the right answer's amplitude is amplified.</p>
<h3>Key algorithms</h3>
<ul><li><b>Shor's algorithm:</b> factors integers in polynomial time (using the quantum Fourier transform to find periods), breaking RSA and elliptic-curve cryptography when large fault-tolerant machines exist. Hence the migration to post-quantum cryptography now.</li>
<li><b>Grover's search:</b> finds a marked item among $N$ in $O(\sqrt N)$ steps: a quadratic, not exponential, speedup.</li>
<li><b>Quantum simulation:</b> the most promising application. Simulating strongly correlated molecules and materials (catalysts, nitrogenase, superconductors) is exponentially hard classically but natural for qubits.</li>
<li><b>Variational algorithms</b> (VQE, QAOA) run on today's noisy devices with a classical optimiser; whether they offer practical advantage is unsettled.</li></ul>
<h3>Hardware platforms</h3>
<p>Superconducting circuits (Google, IBM: fast gates, cryogenic), trapped ions (high fidelity, slower, all-to-all connectivity), neutral atoms in optical tweezers (scalable arrays), photonics, spin qubits in silicon, topological qubits (early research). Metrics: qubit count, gate fidelity (99.9%+ needed), coherence time, connectivity, speed.</p>
<h3>Noise and error correction</h3>
<p>Qubits decohere and gates are imperfect. <b>Quantum error correction</b> encodes one logical qubit in many physical ones (surface codes need roughly 1000:1 at current error rates) and corrects errors without measuring the data directly. Below a threshold error rate, logical errors fall exponentially with code size. Recent milestones demonstrated logical qubits beating their physical components. Useful fault-tolerant computing likely needs millions of physical qubits; estimates for timelines vary widely.</p>
<h3>Realistic expectations</h3>
<p>Current devices ("NISQ") have hundreds to thousands of noisy qubits. Claims of "quantum advantage" so far involve contrived sampling tasks, several later matched by improved classical algorithms. Quantum computers won't replace classical ones; they'll be accelerators for specific problems. For most machine learning, no clear advantage has been demonstrated.</p>
''' + P(('Grover search over $10^{12}$ items: roughly how many quantum steps?', '$\\sqrt{10^{12}}=10^6$.'),
('Why does Shor\'s algorithm threaten RSA but not AES-256 badly?', 'It solves factoring and discrete logs efficiently (breaking RSA/ECC), while Grover only halves AES\'s effective key length (256 → 128 bits), still secure.'),
('Why is quantum simulation of chemistry considered the most natural application?', 'Molecular wavefunctions live in exponentially large Hilbert spaces; qubits represent them natively instead of approximating them classically.')), ['d10-15', 'd3-26', 'd1-31'])

add('d10-17', 'Advanced', r'''
<p>Space systems engineering designs spacecraft and missions: satellites, probes, landers and space stations, which must work autonomously for years in vacuum, radiation and extreme temperatures with no repairs.</p>
<h2>Core ideas</h2>
<h3>Mission design</h3>
<p>Start with objectives and measurements, then choose orbit, payload, spacecraft bus, launch vehicle, ground segment and operations concept. Everything is driven by <b>mass and power budgets</b> and by launch cost (now a few thousand dollars per kg to low Earth orbit, down an order of magnitude with reusable rockets).</p>
<h3>Spacecraft subsystems</h3>
<ul><li><b>Structure:</b> survive launch loads (several g plus intense vibration and acoustics).</li>
<li><b>Power:</b> solar arrays (degrade with radiation) plus batteries for eclipse; radioisotope generators for deep space.</li>
<li><b>Thermal:</b> no convection; radiators, multilayer insulation, heaters, coatings; temperature swings of hundreds of degrees.</li>
<li><b>Attitude determination and control:</b> star trackers, sun sensors, gyros; reaction wheels, magnetorquers, thrusters.</li>
<li><b>Propulsion:</b> chemical (high thrust) or electric (ion/Hall thrusters: high specific impulse, low thrust; the rocket equation $\Delta v=I_{sp}g_0\ln\frac{m_0}{m_f}$ governs everything).</li>
<li><b>Communications:</b> link budget with antenna gains, path loss, data rate; the Deep Space Network for far missions.</li>
<li><b>Command and data handling:</b> radiation-tolerant computers with error-correcting memory and watchdogs.</li></ul>
<h3>Environment</h3>
<p>Vacuum (outgassing, cold welding), radiation (total dose, single-event upsets from cosmic rays), atomic oxygen in low orbits, micrometeoroids and debris, thermal cycling. Components are radiation-hardened and extensively tested (thermal vacuum, vibration, EMC).</p>
<h3>Reliability and operations</h3>
<p>No repairs: redundancy, derating, fault protection and safe modes, rigorous verification. Small satellites (CubeSats) accept more risk for far lower cost, which has opened space to universities and startups. Space debris mitigation and end-of-life disposal are now required practice.</p>
''' + P(('A satellite needs 500 W. Solar cells are 30% efficient; solar flux near Earth is 1361 W/m². Array area (ignoring angles and losses)?', '$500/(0.3\\times1361)\\approx1.2$ m², more in practice after degradation and pointing losses.'),
('Why do deep-space probes use radioisotope generators?', 'Sunlight is too weak far from the Sun (flux falls as $1/r^2$), so solar arrays become impractical.'),
('A thruster has $I_{sp}=300$ s and the mission needs Δv = 2 km/s. Propellant mass fraction?', '$1-e^{-2000/(300\\times9.81)}=1-e^{-0.68}\\approx49\\%$.')), ['d9-29', 'd2-7', 'd10-1'])

add('d10-18', 'Advanced', r'''
<p>Orbital mechanics (astrodynamics) describes how spacecraft move under gravity and how to change their orbits efficiently. It determines mission possibilities, launch windows and fuel budgets.</p>
<h2>Core ideas</h2>
<h3>The two-body problem</h3>
<p>Orbits are conic sections (ellipse, parabola, hyperbola) with the central body at a focus. Six <b>orbital elements</b> specify an orbit: semi-major axis $a$, eccentricity $e$, inclination $i$, right ascension of the ascending node, argument of perigee, and true anomaly (position along the orbit). Period $T=2\pi\sqrt{a^3/\mu}$ with $\mu=GM$ (398,600 km³/s² for Earth). Vis-viva: $v^2=\mu\left(\frac2r-\frac1a\right)$. Specific energy $-\mu/2a$ and angular momentum are conserved.</p>
<h3>Common orbits</h3>
<p>Low Earth orbit (~400–1000 km, ~90 min period, Starlink and the ISS), sun-synchronous (near-polar, precesses so it crosses the equator at the same local time: Earth observation), geostationary (35,786 km, 24 h, fixed over the equator: communications), Molniya (highly elliptical for high latitudes), Lagrange points (L2 hosts JWST).</p>
<h3>Manoeuvres</h3>
<ul><li><b>Hohmann transfer:</b> the fuel-efficient two-burn transfer between circular coplanar orbits via an ellipse touching both.</li>
<li><b>Plane changes</b> are expensive: $\Delta v=2v\sin(\Delta i/2)$, which is why launch latitude and inclination matter.</li>
<li><b>Gravity assists:</b> steal momentum from a planet to gain speed for free (Voyager, Cassini, Parker Solar Probe).</li>
<li><b>Rendezvous and docking</b>: counterintuitive relative motion (thrusting forward raises your orbit and makes you fall behind), handled by Clohessy–Wiltshire equations.</li>
<li>Low-thrust electric propulsion spirals rather than impulsive burns.</li></ul>
<h3>Perturbations</h3>
<p>Earth's oblateness (J2) precesses orbits (used deliberately for sun-synchronous orbits), atmospheric drag (decays low orbits), solar radiation pressure, third-body gravity from the Moon and Sun. Orbit determination uses tracking data and filters (Kalman) to estimate and predict states, including conjunction (collision) assessment.</p>
''' + P(('Circular orbit speed at 400 km altitude (r = 6778 km)?', '$\\sqrt{398600/6778}\\approx7.67$ km/s.'),
('Why is a plane change at high altitude cheaper than at low altitude?', 'Δv scales with orbital speed, which is lower far from Earth.'),
('A spacecraft wants to catch another one ahead in the same circular orbit. Should it thrust forward?', 'No: thrusting forward raises the orbit, increasing the period and falling further behind. It should slow down to drop into a lower, faster orbit, then re-raise.')), ['d2-7', 'd10-17'])

add('d10-19', 'Advanced', r'''
<p>Remote sensing measures the Earth (or other planets) from a distance, usually from satellites or aircraft, to map land, oceans, atmosphere, crops, disasters and climate change. It turns photons into quantitative geophysical data.</p>
<h2>Core ideas</h2>
<h3>Passive vs active sensors</h3>
<ul><li><b>Passive:</b> measure reflected sunlight or emitted thermal radiation (optical and multispectral imagers like Landsat and Sentinel-2, hyperspectral sensors with hundreds of narrow bands, thermal infrared, microwave radiometers).</li>
<li><b>Active:</b> send their own signal: <b>radar</b> (SAR: synthetic aperture radar works through clouds and at night; interferometry (InSAR) measures ground movement to millimetres), <b>LiDAR</b> (3D structure, forest canopy height, terrain), altimeters (sea level, ice sheets).</li></ul>
<h3>Resolution trade-offs</h3>
<p>Spatial (pixel size: sub-metre commercial to kilometres), spectral (how many and how narrow the bands), temporal (revisit time), radiometric (bit depth). Improving one usually costs another; constellations of small satellites improve revisit times.</p>
<h3>Physics of the measurement</h3>
<p>Surfaces have characteristic <b>spectral signatures</b>: vegetation reflects strongly in the near infrared and absorbs red, giving the normalised difference vegetation index $NDVI=\frac{NIR-Red}{NIR+Red}$, which tracks plant health and biomass. Water absorbs infrared; minerals have diagnostic absorption features. Atmospheric correction converts top-of-atmosphere radiance to surface reflectance, accounting for scattering and absorption. Calibration and validation against ground measurements are essential.</p>
<h3>Processing and analysis</h3>
<p>Georeferencing and orthorectification, cloud masking, mosaicking, time-series analysis (change detection, trends), classification (land cover) with machine learning, data fusion across sensors. Platforms: Google Earth Engine, Copernicus Data Space; formats: GeoTIFF, Cloud-Optimised GeoTIFF, STAC catalogues; tools: GDAL, rasterio, xarray, QGIS. Earth-observation foundation models are emerging.</p>
<h3>Applications</h3>
<p>Crop monitoring and yield forecasting, deforestation alerts, flood and fire mapping, urban growth, methane plume detection, glacier and sea-ice monitoring, subsidence and earthquake deformation (InSAR), ocean colour and phytoplankton, air quality, disease vector habitat mapping.</p>
''' + P(('A pixel has NIR = 0.45 and red = 0.05 reflectance. NDVI and likely cover?', '$(0.45-0.05)/0.5=0.8$: dense healthy vegetation.'),
('Why is SAR useful for flood mapping in storms?', 'Microwaves penetrate clouds and rain and work day or night; smooth water appears dark due to specular reflection.'),
('A satellite in sun-synchronous orbit crosses the equator at the same local solar time each pass. Why does that help?', 'Consistent illumination conditions make images comparable over time.')), ['d10-18', 'd2-17', 'd7-13'])

add('d10-20', 'Advanced', r'''
<p>Autonomous systems perceive their environment, decide and act without continuous human control: self-driving cars, drones, warehouse robots, autonomous labs and spacecraft. They integrate sensing, estimation, planning, control and machine learning with strict safety requirements.</p>
<h2>Core ideas</h2>
<h3>The autonomy stack</h3>
<ol><li><b>Perception:</b> cameras, LiDAR, radar, IMU; object detection, segmentation, tracking; sensor fusion across modalities.</li>
<li><b>Localisation and mapping:</b> where am I? GNSS plus inertial navigation, SLAM, map matching with prior HD maps.</li>
<li><b>Prediction:</b> what will other agents do? Trajectory forecasting for pedestrians and vehicles.</li>
<li><b>Planning:</b> route (global), behaviour (change lane, yield), and motion (a smooth, feasible, collision-free trajectory).</li>
<li><b>Control:</b> follow the trajectory (PID, MPC).</li>
<li><b>Monitoring and fallback:</b> detect failures and degrade safely.</li></ol>
<p>End-to-end learned systems (sensors straight to actions) are an alternative, increasingly competitive but harder to verify.</p>
<h3>Estimation</h3>
<p>Kalman filters (linear), extended and unscented variants, particle filters, and factor graph optimisation fuse noisy sensors with motion models to track state with uncertainty. Good uncertainty estimates matter as much as good point estimates.</p>
<h3>Levels of autonomy</h3>
<p>SAE levels 0–5 for driving: from driver assistance to full autonomy without a driver. Most deployed "self-driving" is level 2 (human responsible) or level 4 within a geofenced operational design domain.</p>
<h3>Safety and assurance</h3>
<p>Hazard analysis (ISO 26262 functional safety, ISO 21448 for performance limitations: a system can fail without any component breaking, simply by misperceiving), redundancy and diversity, simulation at massive scale plus closed-course and on-road testing, scenario coverage, statistical arguments about miles per incident, remote assistance, and incident investigation. Edge cases ("the long tail") dominate the difficulty: rare situations are endless.</p>
<h3>Other domains</h3>
<p>Drones (inspection, delivery, agriculture), autonomous laboratories (self-driving labs combining robotics with active learning to run experiments), warehouse and agricultural robots, autonomous ships and spacecraft. Human factors: handover problems, automation complacency, trust calibration, and accountability.</p>
''' + P(('Why fuse radar with cameras?', 'Radar measures range and velocity directly and works in fog and darkness; cameras give rich classification. Their failure modes differ, so fusion is more robust.'),
('What is an operational design domain?', 'The specific conditions (geography, weather, speed, road types) under which an autonomous system is designed and validated to operate.'),
('Why isn\'t "performs well on average" enough for autonomous vehicles?', 'Safety is determined by rare edge cases; tail risks and systematic failure modes matter more than average performance.')), ['d9-24', 'd7-13', 'd9-21'])
