L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d4-21', 'Core', r'''
<p>Cells are programmed to die when they're damaged, infected, unneeded or dangerous. Controlled cell death sculpts embryos, removes immune cells that attack the body, and prevents cancer. Too little causes cancer and autoimmunity; too much, neurodegeneration and tissue damage.</p>
<h2>Core ideas</h2>
<h3>Apoptosis: tidy suicide</h3>
<p>The cell shrinks, chromatin condenses, DNA is cut into fragments, the membrane blebs, and the cell breaks into apoptotic bodies displaying "eat me" signals (phosphatidylserine flipped to the outer leaflet). Phagocytes clear them without inflammation. It's carried out by <b>caspases</b>, proteases activated in a cascade (initiators 8 and 9, then executioners 3 and 7).</p>
<h3>Two pathways</h3>
<ul><li><b>Intrinsic (mitochondrial):</b> internal stress (DNA damage via p53, growth factor withdrawal) tips the balance of <b>BCL-2 family</b> proteins: pro-apoptotic BAX/BAK permeabilise the mitochondrial outer membrane, releasing cytochrome c, which forms the apoptosome with APAF-1 and activates caspase-9. Anti-apoptotic BCL-2 and MCL-1 block this.</li>
<li><b>Extrinsic (death receptor):</b> ligands like FasL or TRAIL bind death receptors; caspase-8 activates directly. Used by cytotoxic T cells and NK cells (also via perforin and granzymes).</li></ul>
<h3>Other forms of regulated death</h3>
<ul><li><b>Necroptosis:</b> programmed but inflammatory (RIPK1/RIPK3/MLKL), a backup when caspases are blocked by viruses.</li>
<li><b>Pyroptosis:</b> inflammasome-triggered, gasdermin pores, very inflammatory; fights intracellular bacteria.</li>
<li><b>Ferroptosis:</b> iron-dependent lipid peroxidation.</li>
<li><b>Necrosis</b> (unregulated): swelling and bursting from injury; causes inflammation.</li>
<li><b>Autophagy:</b> self-digestion of components, mostly a survival mechanism during starvation (Nobel 2016).</li></ul>
<h3>In development and disease</h3>
<p>Apoptosis removes the webbing between fingers and about half of neurons formed during development, and eliminates self-reactive lymphocytes. Cancers evade it (overexpressed BCL-2 in lymphomas; mutant p53). <b>Venetoclax</b>, a BCL-2 inhibitor, restores apoptosis in chronic lymphocytic leukaemia. Excess apoptosis contributes to stroke and heart-attack damage and neurodegeneration.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why is apoptosis better for the body than necrosis when getting rid of a damaged cell?</p><details><summary>Show solution</summary><p>Contents stay packaged and are cleared quietly, avoiding inflammation and damage to neighbours.</p></details></div>
<div class="prob"><p>A tumour overexpresses BCL-2. Why might it resist chemotherapy, and what drug could help?</p><details><summary>Show solution</summary><p>Chemotherapy kills largely by triggering intrinsic apoptosis, which BCL-2 blocks. A BH3 mimetic such as venetoclax.</p></details></div>
<div class="prob"><p>Which assay detects early apoptosis by flow cytometry?</p><details><summary>Show solution</summary><p>Annexin V staining of exposed phosphatidylserine, combined with a viability dye (PI or 7-AAD) to separate early apoptotic from dead cells.</p></details></div>
</div>
''', ['d4-20', 'd4-19'])

add('d4-22', 'Core', r'''
<p>Stem cells can both renew themselves and give rise to specialised cell types. They build the embryo, maintain and repair adult tissues, and are the basis of regenerative medicine, organoids and disease modelling.</p>
<h2>Core ideas</h2>
<h3>Potency</h3>
<ul><li><b>Totipotent:</b> can make the whole organism plus placenta (zygote, early blastomeres).</li>
<li><b>Pluripotent:</b> can make every cell type of the body (embryonic stem cells from the blastocyst's inner cell mass; induced pluripotent stem cells).</li>
<li><b>Multipotent:</b> a family of related types (haematopoietic stem cells make all blood cells; mesenchymal stromal cells).</li>
<li><b>Unipotent:</b> one type (some muscle satellite cells).</li></ul>
<h3>Self-renewal and the niche</h3>
<p>Stem cells divide asymmetrically (one stem, one committed daughter) or symmetrically, balanced to maintain the pool. Their local environment, the <b>niche</b>, supplies signals (Wnt, Notch, BMP) that keep them stem-like. Intestinal crypts replace the gut lining every 3–5 days from Lgr5⁺ stem cells; bone-marrow niches house blood stem cells, which make ~10¹¹ new cells per day.</p>
<h3>Differentiation</h3>
<p>Progressive restriction driven by signals, transcription factor networks and epigenetic locking (Waddington's landscape: a ball rolling into ever-deeper valleys). Single-cell RNA-seq now maps these trajectories in detail.</p>
<h3>Induced pluripotency</h3>
<p>Yamanaka (2006) reprogrammed adult fibroblasts into iPSCs with four transcription factors. iPSCs from patients carry their exact genome, enabling disease modelling in a dish (patient neurons, heart cells), drug screening and, potentially, personalised cell therapy without ethical issues of embryos or immune rejection.</p>
<h3>Applications</h3>
<ul><li><b>Bone marrow (haematopoietic stem cell) transplants</b>: the established stem cell therapy for leukaemias and blood disorders.</li>
<li>Ex vivo gene therapy: edit patients' blood stem cells and return them (the first CRISPR therapy, approved 2023 for sickle cell disease and β-thalassaemia).</li>
<li><b>Organoids:</b> 3D mini-organs (gut, brain, kidney) grown from stem cells for research and drug testing.</li>
<li>Clinical trials of iPSC-derived retinal cells, dopamine neurons for Parkinson's, pancreatic islet cells for type 1 diabetes.</li></ul>
<p>Caution: unproven "stem cell clinics" sell treatments without evidence; risks include tumours and infection.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why are haematopoietic stem cells multipotent rather than pluripotent?</p><details><summary>Show solution</summary><p>They make all blood and immune cell types but not neurons, liver or other lineages.</p></details></div>
<div class="prob"><p>What's a key safety concern when transplanting cells derived from pluripotent stem cells?</p><details><summary>Show solution</summary><p>Residual undifferentiated cells can form teratomas (tumours).</p></details></div>
<div class="prob"><p>How would you study why a patient's mutation causes heart arrhythmia, without a biopsy?</p><details><summary>Show solution</summary><p>Make iPSCs from their skin or blood, differentiate into cardiomyocytes, and measure electrophysiology; correct the mutation with CRISPR as an isogenic control.</p></details></div>
</div>
''', ['d4-11', 'd4-15'])

add('d4-23', 'Advanced', r'''
<p>Developmental biology asks how a single fertilised egg becomes a complex organism with a body plan, organs and hundreds of cell types, in the right places at the right times. The same pathways, misused later in life, drive cancer and are harnessed in regenerative medicine.</p>
<h2>Core ideas</h2>
<h3>Stages of early development</h3>
<p>Fertilisation → <b>cleavage</b> (rapid divisions without growth) → blastula/blastocyst → <b>gastrulation</b> (cells move to form three germ layers) → neurulation and organogenesis. Lewis Wolpert: gastrulation, not birth or marriage, is "truly the most important time in your life".</p>
<table><tr><th>Germ layer</th><th>Gives rise to</th></tr>
<tr><td>Ectoderm</td><td>skin epidermis, nervous system, neural crest</td></tr>
<tr><td>Mesoderm</td><td>muscle, bone, heart, blood, kidneys, gonads</td></tr>
<tr><td>Endoderm</td><td>gut lining, liver, pancreas, lungs</td></tr></table>
<h3>How cells know where they are</h3>
<ul><li><b>Morphogen gradients:</b> a signal spreads from a source, and cells read its concentration to choose fates (French flag model). Bicoid in the fly embryo, Sonic hedgehog patterning the vertebrate limb and neural tube, BMP and Wnt for body axes.</li>
<li><b>Induction:</b> one tissue signals another to change fate (Spemann's organiser, Nobel 1935).</li>
<li><b>Lateral inhibition</b> via Notch: neighbours adopt different fates, producing salt-and-pepper patterns.</li>
<li><b>Self-organisation</b> and Turing reaction–diffusion patterns (digit spacing, skin patterns).</li></ul>
<h3>Gene regulatory hierarchies</h3>
<p>In <i>Drosophila</i>, a cascade of maternal → gap → pair-rule → segment-polarity genes divides the embryo into segments. <b>Hox genes</b>, arranged on the chromosome in the same order as the body regions they pattern (colinearity), give segments their identity; mutations transform body parts (legs growing from a fly's head). Hox genes are conserved from flies to humans: "evo-devo" shows animals share a deep genetic toolkit.</p>
<h3>Morphogenesis</h3>
<p>Shape emerges from cell behaviours: division orientation, migration (neural crest cells travel throughout the embryo), adhesion changes, apical constriction folding sheets (neural tube closure), convergent extension, programmed death. Mechanical forces feed back on gene expression.</p>
<h3>Relevance</h3>
<p>Birth defects (neural tube defects prevented by folic acid; thalidomide disrupted limb development), cancer (reactivation of Wnt, Hedgehog, Notch), organoids and tissue engineering (recapitulating development in vitro), and regeneration.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A morphogen has thresholds: high → fate A, medium → B, low → C. What happens if the source doubles its output?</p><details><summary>Show solution</summary><p>Thresholds are reached farther from the source, so the A and B domains expand and C shrinks (unless the system has scaling or feedback mechanisms).</p></details></div>
<div class="prob"><p>Which germ layer forms the pancreas? The spinal cord?</p><details><summary>Show solution</summary><p>Endoderm; ectoderm.</p></details></div>
<div class="prob"><p>Why is studying fly Hox genes relevant to humans?</p><details><summary>Show solution</summary><p>The genes, their order and their role in axial patterning are conserved; human HOX mutations cause limb and skeletal malformations.</p></details></div>
</div>
''', ['d4-11', 'd4-22', 'd4-19'])

add('d4-24', 'Core', r'''
<p>Evolutionary biology studies how populations and species change and diversify over time. It provides the explanatory framework for all of biology and practical tools for medicine (resistance, vaccine design), genomics and conservation.</p>
<h2>Core ideas</h2>
<h3>Mechanisms (recap and extension)</h3>
<p>Mutation, selection, drift, gene flow and recombination (population genetics lesson). Selection modes: directional (shifts the mean), stabilising (removes extremes; human birth weight), disruptive (favours both extremes), balancing (maintains variation: sickle-cell heterozygotes resist malaria), sexual selection (peacock tails), frequency-dependent selection.</p>
<h3>Adaptation and its limits</h3>
<p>Adaptations fit organisms to environments but are constrained by history, trade-offs, development and genetic correlations. Evolution tinkers with what exists: the vertebrate eye has a blind spot because its wiring sits in front of the photoreceptors.</p>
<h3>Speciation</h3>
<p>New species form when populations become reproductively isolated. <b>Allopatric</b> (geographic separation) is most common; <b>sympatric</b> occurs through polyploidy in plants or ecological specialisation. Isolation barriers: pre-zygotic (timing, behaviour, mechanics) and post-zygotic (hybrid sterility, like mules).</p>
<h3>Phylogenetics</h3>
<p>Trees of relatedness inferred from DNA or traits; groups defined by shared derived characters (clades). Molecular clocks estimate divergence times from mutation rates. Methods: parsimony, maximum likelihood, Bayesian (see the bioinformatics lesson).</p>
<h3>Macroevolution</h3>
<p>Patterns above the species level: adaptive radiation (Darwin's finches, cichlid fish, mammals after the dinosaurs), mass extinctions (five major; current biodiversity losses are sometimes called a sixth), convergent evolution (wings in birds, bats and insects), co-evolution (flowers and pollinators; hosts and parasites in an arms race), and major transitions (eukaryotes, multicellularity).</p>
<h3>Molecular evolution</h3>
<p>Most mutations are neutral or harmful (Kimura's neutral theory). The ratio of non-synonymous to synonymous changes (dN/dS) detects selection: &lt;1 purifying, &gt;1 positive. Gene duplication creates new functions. Horizontal gene transfer spreads antibiotic resistance among bacteria.</p>
<h3>Applied evolution</h3>
<ul><li><b>Medicine:</b> antibiotic, antiviral and chemotherapy resistance; influenza vaccine strain selection; tumour clonal evolution; evolutionary mismatch (modern diets and obesity).</li>
<li><b>Engineering:</b> directed evolution of enzymes and antibodies (Nobel 2018), genetic algorithms.</li>
<li><b>Conservation:</b> maintaining genetic diversity in small populations.</li></ul>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A gene has dN/dS = 0.1 across mammals. What does that suggest?</p><details><summary>Show solution</summary><p>Strong purifying selection: protein-changing mutations are usually removed, so the function is important and conserved.</p></details></div>
<div class="prob"><p>Why do combination therapies slow resistance in HIV and tuberculosis?</p><details><summary>Show solution</summary><p>A pathogen must acquire several resistance mutations at once to survive, which is far less likely than one.</p></details></div>
<div class="prob"><p>Are bat wings and bird wings homologous or analogous?</p><details><summary>Show solution</summary><p>As forelimbs, homologous (shared tetrapod ancestry); as wings, analogous (flight evolved independently).</p></details></div>
</div>
''', ['d4-13', 'd4-2'])

add('d4-25', 'Core', r'''
<p>Microbes, especially bacteria, are the most abundant and diverse life on Earth. They cause infections, but also make our oxygen and nutrients cycle, digest our food, produce antibiotics and insulin, and are the workhorses of molecular biology and biotechnology.</p>
<h2>Core ideas</h2>
<h3>Bacterial structure</h3>
<p>No nucleus; a circular chromosome; plasmids (extra DNA, often carrying resistance genes); 70S ribosomes; often flagella (motility) and pili (attachment, DNA transfer); sometimes a capsule (immune evasion) and endospores (extremely resistant: <i>Bacillus</i>, <i>Clostridium</i>).</p>
<p><b>Cell walls:</b> Gram-positive bacteria have a thick peptidoglycan layer (stain purple); Gram-negative have a thin layer plus an outer membrane containing lipopolysaccharide (LPS, endotoxin) and stain pink. The outer membrane blocks many antibiotics. Mycobacteria have waxy mycolic-acid walls (acid-fast stain).</p>
<h3>Growth</h3>
<p>Binary fission; <i>E. coli</i> doubles every ~20 minutes in rich media. Batch culture phases: lag, exponential (log), stationary, death. $N=N_02^{t/g}$. Measure by optical density (OD600) or colony-forming units (CFU) on plates. Requirements vary: aerobes, anaerobes, facultative; mesophiles to thermophiles.</p>
<h3>Genetics and gene transfer</h3>
<p>Bacteria exchange genes horizontally by <b>transformation</b> (taking up DNA), <b>transduction</b> (via phages) and <b>conjugation</b> (via pili, transferring plasmids). This is how resistance spreads across species. Bacterial immune systems against phages include restriction enzymes and CRISPR–Cas, both repurposed as molecular biology tools.</p>
<h3>Pathogenesis</h3>
<p>Adhesion, invasion, immune evasion, and toxins: exotoxins (cholera, diphtheria, botulinum, tetanus) and endotoxin (LPS triggers septic shock). Koch's postulates link a microbe to a disease. Biofilms (communities in a matrix, on catheters and implants) are far more tolerant to antibiotics. <b>Quorum sensing</b>: bacteria coordinate behaviour by sensing population density.</p>
<h3>Antibiotics and resistance</h3>
<table><tr><th>Target</th><th>Examples</th></tr>
<tr><td>Cell wall synthesis</td><td>β-lactams (penicillins, cephalosporins, carbapenems), vancomycin</td></tr>
<tr><td>Ribosome (protein synthesis)</td><td>aminoglycosides, tetracyclines, macrolides</td></tr>
<tr><td>DNA gyrase/topoisomerase</td><td>fluoroquinolones</td></tr>
<tr><td>Folate synthesis</td><td>sulfonamides, trimethoprim</td></tr>
<tr><td>Membranes</td><td>polymyxins (colistin)</td></tr></table>
<p>Resistance mechanisms: enzymes destroying the drug (β-lactamases), target modification (MRSA's altered penicillin-binding protein), efflux pumps, reduced permeability. Antimicrobial resistance kills over a million people a year directly; stewardship and new drugs (and phage therapy) are needed.</p>
<h3>Lab microbiology</h3>
<p>Sterile technique, streak plates for pure colonies, selective and differential media, Gram staining, MIC (minimum inhibitory concentration) testing, 16S rRNA sequencing and MALDI-TOF for identification.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>One <i>E. coli</i> doubling every 20 minutes: how many cells after 6 hours (unlimited resources)?</p><details><summary>Show solution</summary><p>18 doublings: $2^{18}\approx262{,}000$.</p></details></div>
<div class="prob"><p>Why is vancomycin ineffective against most Gram-negative bacteria?</p><details><summary>Show solution</summary><p>It's a large molecule that can't cross the outer membrane to reach peptidoglycan.</p></details></div>
<div class="prob"><p>A culture goes from OD 0.1 to 0.8 in 90 minutes during log phase. Doubling time?</p><details><summary>Show solution</summary><p>Three doublings in 90 min: 30 min.</p></details></div>
</div>
''', ['d4-3', 'd4-24'])

add('d4-26', 'Core', r'''
<p>Viruses are genetic parasites: genomes in protein shells that replicate only inside cells. They cause diseases from colds to COVID-19 and HIV, shape the evolution of every organism, and are used as tools for gene therapy, vaccines and cancer treatment.</p>
<h2>Core ideas</h2>
<h3>Structure</h3>
<p>A genome (DNA or RNA; single or double stranded; 2 kb to over 2 Mb) packaged in a protein <b>capsid</b> (often icosahedral or helical); some have a lipid <b>envelope</b> taken from the host membrane, studded with glycoproteins (spike, haemagglutinin). Enveloped viruses are easily destroyed by soap and alcohol. Size: ~20–300 nm (giant viruses larger).</p>
<h3>Classification (Baltimore)</h3>
<p>By how they make mRNA: dsDNA (herpesviruses, adenovirus), ssDNA (parvovirus), dsRNA (rotavirus), +ssRNA (genome is mRNA: coronaviruses, polio, hepatitis C), −ssRNA (needs its own polymerase: influenza, measles, Ebola), retroviruses (+ssRNA reverse-transcribed into DNA that integrates: HIV), and dsDNA-RT (hepatitis B).</p>
<h3>Replication cycle</h3>
<ol><li><b>Attachment</b> to specific receptors (SARS-CoV-2 spike → ACE2; HIV gp120 → CD4 and CCR5). Receptors determine which cells and species can be infected (tropism).</li>
<li><b>Entry</b> by membrane fusion or endocytosis; uncoating.</li>
<li><b>Genome replication and gene expression</b> using host machinery plus viral enzymes.</li>
<li><b>Assembly</b> and <b>release</b> (lysis or budding).</li></ol>
<p>Some establish <b>latency</b> (herpesviruses hide in neurons; HIV in a latent reservoir, the obstacle to a cure). Bacteriophages show lytic and lysogenic cycles.</p>
<h3>Evolution</h3>
<p>RNA viruses mutate fast (~10⁻⁴–10⁻⁶ per base per replication; coronaviruses have proofreading, so are slower). Combined with huge populations, this lets them escape immunity (antigenic drift in flu, SARS-CoV-2 variants). Segmented genomes can reassort (antigenic shift → flu pandemics). Most emerging diseases are zoonotic.</p>
<h3>Antivirals and vaccines</h3>
<p>Antivirals target viral-specific steps: reverse transcriptase and protease inhibitors (HIV combination therapy turned a fatal disease into a chronic one), polymerase inhibitors (sofosbuvir cures hepatitis C; remdesivir), neuraminidase inhibitors (oseltamivir), Mpro inhibitors (nirmatrelvir). Vaccines: live attenuated, inactivated, subunit, viral vector, mRNA.</p>
<h3>Viruses as tools</h3>
<p>AAV and lentiviral vectors deliver genes (approved gene therapies for spinal muscular atrophy, inherited blindness, haemophilia); lentiviruses make CAR-T cells; oncolytic viruses attack tumours; phage display evolves antibodies.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why does hand sanitiser inactivate SARS-CoV-2 but not norovirus well?</p><details><summary>Show solution</summary><p>SARS-CoV-2 has a lipid envelope that alcohol disrupts; norovirus is non-enveloped with a tough capsid.</p></details></div>
<div class="prob"><p>Why does HIV develop drug resistance quickly with single drugs?</p><details><summary>Show solution</summary><p>Error-prone reverse transcriptase plus ~10¹⁰ virions made daily means every single point mutation arises daily; resistant ones are selected. Three drugs require simultaneous multiple mutations.</p></details></div>
<div class="prob"><p>A +ssRNA virus's purified RNA, injected into a cell, can start an infection. Why can't a −ssRNA virus's?</p><details><summary>Show solution</summary><p>+ssRNA is directly translated as mRNA; −ssRNA must first be copied by the viral RNA polymerase packaged in the virion.</p></details></div>
</div>
''', ['d4-10', 'd4-25'])

add('d4-27', 'Core', r'''
<p>The immune system defends against pathogens and cancer while tolerating the body's own tissues. It's central to infection, vaccines, allergies, autoimmunity, transplantation and cancer immunotherapy, and immunology-based drugs (antibodies) are among the best-selling medicines.</p>
<h2>Core ideas</h2>
<h3>Innate immunity (fast, generic)</h3>
<p>Barriers (skin, mucus, antimicrobial peptides); cells: neutrophils, macrophages, dendritic cells, NK cells, mast cells; complement proteins that tag and lyse microbes. Pattern recognition receptors (Toll-like receptors, NOD-like, RIG-I, cGAS–STING) detect conserved microbial molecules (LPS, flagellin, viral RNA) and danger signals, triggering inflammation (cytokines like TNF, IL-1, IL-6, interferons): redness, heat, swelling, pain. Acts in minutes to hours.</p>
<h3>Adaptive immunity (slow, specific, memory)</h3>
<p><b>B cells</b> make antibodies; <b>T cells</b> kill infected cells or coordinate. Each lymphocyte has a unique receptor generated by <b>V(D)J recombination</b>, randomly cutting and joining gene segments, creating ~10¹¹+ possible specificities. Clonal selection: the few cells that recognise an antigen proliferate massively. After clearance, <b>memory</b> cells persist, making the second response faster and stronger (the basis of vaccines).</p>
<h3>Antigen presentation</h3>
<ul><li><b>MHC class I</b> (on all nucleated cells) shows fragments of internal proteins to <b>CD8⁺ cytotoxic T cells</b>, which kill infected or cancerous cells.</li>
<li><b>MHC class II</b> (on dendritic cells, macrophages, B cells) shows fragments of engulfed proteins to <b>CD4⁺ helper T cells</b>, which direct responses (Th1, Th2, Th17, T follicular helpers that help B cells) and regulatory T cells that dampen them.</li></ul>
<p>MHC (HLA in humans) genes are extremely polymorphic, which affects disease risk and transplant matching.</p>
<h3>Antibodies</h3>
<p>Y-shaped proteins: two heavy and two light chains; variable regions bind antigen, the constant (Fc) region recruits effector functions. Classes: IgM (first), IgG (main, crosses placenta), IgA (mucosal), IgE (allergy, parasites), IgD. Affinity maturation in germinal centres (somatic hypermutation and selection) improves binding over the response. Functions: neutralisation, opsonisation, complement activation, ADCC.</p>
<h3>Tolerance and when it fails</h3>
<p>Self-reactive cells are deleted in the thymus and bone marrow (central tolerance) or controlled peripherally (Tregs, anergy). Failures: autoimmunity (type 1 diabetes, rheumatoid arthritis, multiple sclerosis, lupus); allergy (IgE against harmless antigens); immunodeficiency (HIV destroys CD4⁺ T cells).</p>
<h3>Immunology in medicine</h3>
<p>Vaccines; monoclonal antibody drugs (anti-TNF, anti-HER2, anti-IL-6); immune checkpoint inhibitors (anti-PD-1, anti-CTLA-4; Nobel 2018) release brakes on T cells against cancer; CAR-T cells; immunosuppressants for transplants. Tools: flow cytometry, ELISA, single-cell immune repertoire sequencing.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why does a second infection with measles usually not cause disease?</p><details><summary>Show solution</summary><p>Memory B and T cells and long-lived plasma cells respond quickly with high-affinity antibodies, clearing the virus before illness.</p></details></div>
<div class="prob"><p>A virus downregulates MHC class I. Which cells might still kill infected cells?</p><details><summary>Show solution</summary><p>NK cells, which attack cells lacking MHC I ("missing self").</p></details></div>
<div class="prob"><p>Why do checkpoint inhibitors sometimes cause autoimmune side effects?</p><details><summary>Show solution</summary><p>PD-1 and CTLA-4 also restrain self-reactive T cells; blocking them can unleash attacks on normal tissues.</p></details></div>
</div>
''', ['d4-17', 'd4-19'])

add('d4-28', 'Foundation', r'''
<p>Anatomy is the structure of the body: what's where and how it's built. It's the map for physiology, medicine, medical imaging and biomedical engineering (designing implants, prosthetics or surgical robots requires knowing the terrain).</p>
<h2>Core ideas</h2>
<h3>Language of anatomy</h3>
<p>Anatomical position: standing, facing forward, palms forward. Directions: superior/inferior, anterior (ventral)/posterior (dorsal), medial/lateral, proximal/distal (limbs), superficial/deep. Planes: sagittal (left–right), coronal/frontal (front–back), transverse/axial (top–bottom), the same planes used in CT and MRI.</p>
<h3>Levels and tissues</h3>
<p>Four tissue types: <b>epithelial</b> (linings, glands), <b>connective</b> (bone, cartilage, blood, fat, tendons), <b>muscle</b> (skeletal, cardiac, smooth), <b>nervous</b> (neurons, glia). Organs combine tissues.</p>
<h3>Organ systems (overview)</h3>
<table><tr><th>System</th><th>Key structures</th><th>Main role</th></tr>
<tr><td>Integumentary</td><td>skin, hair, nails</td><td>barrier, temperature</td></tr>
<tr><td>Skeletal</td><td>206 bones, joints, cartilage</td><td>support, protection, blood formation, minerals</td></tr>
<tr><td>Muscular</td><td>~600 skeletal muscles</td><td>movement, posture, heat</td></tr>
<tr><td>Nervous</td><td>brain, spinal cord, nerves</td><td>control, sensation</td></tr>
<tr><td>Endocrine</td><td>pituitary, thyroid, adrenals, pancreas, gonads</td><td>hormonal control</td></tr>
<tr><td>Cardiovascular</td><td>heart, arteries, veins, capillaries</td><td>transport</td></tr>
<tr><td>Lymphatic/immune</td><td>lymph nodes, spleen, thymus</td><td>fluid return, defence</td></tr>
<tr><td>Respiratory</td><td>airways, lungs, diaphragm</td><td>gas exchange</td></tr>
<tr><td>Digestive</td><td>GI tract, liver, pancreas</td><td>digestion, absorption</td></tr>
<tr><td>Urinary</td><td>kidneys, ureters, bladder</td><td>filtration, fluid/electrolyte balance</td></tr>
<tr><td>Reproductive</td><td>gonads, tracts</td><td>reproduction</td></tr></table>
<h3>Key anatomy to know</h3>
<ul><li><b>Heart:</b> four chambers; right side pumps to lungs, left to body; valves (tricuspid, pulmonary, mitral, aortic) keep flow one way; coronary arteries supply the heart muscle.</li>
<li><b>Brain:</b> cerebrum (lobes: frontal, parietal, temporal, occipital), cerebellum (coordination), brainstem (vital functions); protected by skull, meninges and cerebrospinal fluid.</li>
<li><b>Lungs:</b> trachea → bronchi → bronchioles → ~300–500 million alveoli (~70 m² surface).</li>
<li><b>Kidneys:</b> ~1 million nephrons each.</li>
<li><b>Musculoskeletal mechanics:</b> muscles pull on bones across joints as levers; tendons attach muscle to bone, ligaments bone to bone.</li></ul>
<h3>How to learn it</h3>
<p>Learn by systems and regions, use 3D atlases and cross-sectional images (it prepares you to read CT and MRI), relate structure to function, and draw.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Is the wrist proximal or distal to the elbow?</p><details><summary>Show solution</summary><p>Distal.</p></details></div>
<div class="prob"><p>Trace a red blood cell from the right atrium to the aorta.</p><details><summary>Show solution</summary><p>Right atrium → tricuspid valve → right ventricle → pulmonary valve → pulmonary artery → lungs → pulmonary veins → left atrium → mitral valve → left ventricle → aortic valve → aorta.</p></details></div>
<div class="prob"><p>An axial MRI slice shows both eyes and the brainstem. Which plane is it?</p><details><summary>Show solution</summary><p>Transverse (axial), perpendicular to the body's long axis.</p></details></div>
</div>
''', ['d4-3'])

add('d4-29', 'Core', r'''
<p>Physiology is how the body works: how organs function and cooperate to keep internal conditions stable. It's the basis for understanding disease (pathophysiology), drug action, exercise science and biomedical device design.</p>
<h2>Core ideas</h2>
<h3>Homeostasis and control</h3>
<p>The body holds variables (temperature ~37 °C, blood glucose ~4–7 mM, blood pH 7.4, blood pressure, osmolality ~290 mOsm/kg) in narrow ranges using <b>negative feedback</b>: sensor → integrator → effector → opposing change. Positive feedback amplifies and is used for events that must finish (childbirth contractions, blood clotting, the action potential upstroke). It's control theory in biology.</p>
<h3>Cardiovascular system</h3>
<p>Cardiac output = heart rate × stroke volume (~5 L/min at rest, up to 25+ in athletes). Blood pressure = cardiac output × total peripheral resistance (like $V=IR$). Resistance is dominated by arterioles; flow ∝ $r^4$ (Poiseuille), so small diameter changes have big effects. The Frank–Starling law: more filling → stronger contraction. The baroreceptor reflex adjusts heart rate and vessel tone within seconds. Capillary exchange is governed by Starling forces (hydrostatic vs oncotic pressure).</p>
<h3>Respiratory system</h3>
<p>Ventilation moves air by pressure changes (diaphragm contracts, lungs expand, pressure falls, air flows in). Gas exchange by diffusion across thin alveolar walls, driven by partial-pressure differences. O₂ is carried by haemoglobin (sigmoidal binding; shifted right by CO₂, acid, heat: the Bohr effect, unloading O₂ in active tissues). CO₂ is carried mainly as bicarbonate. Breathing is driven mostly by CO₂/pH sensed in the brainstem.</p>
<h3>Renal system</h3>
<p>Kidneys filter ~180 L of plasma per day (glomerular filtration rate ~125 mL/min) and reabsorb ~99% of it. Nephron segments reabsorb glucose, sodium and water, secrete wastes and drugs, and adjust urine concentration (countercurrent multiplier, ADH controls water channels). They regulate blood pressure (renin–angiotensin–aldosterone), acid–base balance and red cell production (erythropoietin).</p>
<h3>Digestive system</h3>
<p>Mechanical and chemical breakdown, enzymatic digestion (amylase, proteases, lipases with bile emulsifying fats), absorption mostly in the small intestine (villi and microvilli give ~30 m² of surface), water absorption in the colon. Liver: metabolism, detoxification, bile, plasma proteins.</p>
<h3>Muscle</h3>
<p>Sliding filaments: myosin heads pull actin filaments using ATP; triggered by Ca²⁺ binding troponin after an action potential (excitation–contraction coupling). Skeletal muscle is voluntary; cardiac is rhythmic with electrical coupling; smooth lines vessels and organs.</p>
<h3>Integration</h3>
<p>During exercise: heart rate and stroke volume rise, blood is redirected to muscles, ventilation increases, glycogen and fat are mobilised, sweating cools. Systems are coupled through nerves and hormones.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Heart rate 70 bpm, stroke volume 70 mL. Cardiac output?</p><details><summary>Show solution</summary><p>4.9 L/min.</p></details></div>
<div class="prob"><p>If arterioles constrict to 80% of their radius, by how much does resistance change?</p><details><summary>Show solution</summary><p>$1/0.8^4\approx2.44$ times higher.</p></details></div>
<div class="prob"><p>Why does a person with uncontrolled diabetes produce lots of glucose-rich urine?</p><details><summary>Show solution</summary><p>Blood glucose exceeds the kidneys' reabsorption capacity (transport maximum); glucose stays in the filtrate and draws water osmotically.</p></details></div>
</div>
''', ['d4-28', 'd2-10'])

add('d4-30', 'Core', r'''
<p>The endocrine system controls the body through hormones: chemical messengers released into blood that act on distant targets. Hormones regulate metabolism, growth, stress, reproduction and fluid balance; their disorders (diabetes, thyroid disease) are among the most common in medicine.</p>
<h2>Core ideas</h2>
<h3>Hormone types</h3>
<ul><li><b>Peptides/proteins</b> (insulin, glucagon, growth hormone, ADH): water-soluble, act on surface receptors, fast, short half-lives.</li>
<li><b>Steroids</b> (cortisol, aldosterone, oestrogen, testosterone): from cholesterol, lipid-soluble, carried by proteins in blood, act on intracellular receptors that change transcription; slower, longer-lasting.</li>
<li><b>Amines</b> (adrenaline from tyrosine; thyroid hormones T₃/T₄, which act like steroids).</li></ul>
<h3>The hypothalamic–pituitary axes</h3>
<p>The hypothalamus releases hormones that control the anterior pituitary, which controls peripheral glands. Classic three-tier negative feedback:</p>
<table><tr><th>Hypothalamus</th><th>Pituitary</th><th>Gland → hormone</th></tr>
<tr><td>CRH</td><td>ACTH</td><td>adrenal cortex → cortisol</td></tr>
<tr><td>TRH</td><td>TSH</td><td>thyroid → T₄, T₃</td></tr>
<tr><td>GnRH</td><td>LH, FSH</td><td>gonads → sex steroids</td></tr>
<tr><td>GHRH (+, and somatostatin −)</td><td>GH</td><td>liver → IGF-1</td></tr></table>
<p>The posterior pituitary releases ADH (water retention) and oxytocin. End hormones feed back to suppress the hypothalamus and pituitary. Diagnosing where the problem lies uses this logic: high TSH with low T₄ means the thyroid is failing (primary hypothyroidism).</p>
<h3>Glucose regulation</h3>
<p>Pancreatic β cells release <b>insulin</b> when glucose rises: promotes uptake (GLUT4 in muscle and fat), glycogen and fat storage. α cells release <b>glucagon</b> when glucose falls: glycogen breakdown and gluconeogenesis in the liver. Gut hormones (GLP-1, GIP) amplify insulin after meals ("incretin effect"). <b>Type 1 diabetes:</b> autoimmune destruction of β cells, needs insulin. <b>Type 2:</b> insulin resistance plus β-cell failure; treated with lifestyle, metformin, SGLT2 inhibitors, GLP-1 receptor agonists (also powerful for weight loss).</p>
<h3>Stress and other systems</h3>
<p>Cortisol raises glucose, suppresses inflammation (why synthetic glucocorticoids are anti-inflammatory drugs) and follows a daily rhythm. Adrenaline gives the fast fight-or-flight response. Aldosterone retains sodium; parathyroid hormone and vitamin D control calcium; leptin signals fat stores; melatonin tracks darkness.</p>
<h3>Measuring hormones</h3>
<p>Immunoassays and LC-MS/MS; timing matters because of pulses and daily rhythms; dynamic tests (glucose tolerance, dexamethasone suppression) probe feedback.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A patient has high cortisol and low ACTH. Where is the problem likely?</p><details><summary>Show solution</summary><p>The adrenal gland itself (e.g. an adrenal tumour) is overproducing cortisol, suppressing ACTH by feedback.</p></details></div>
<div class="prob"><p>Why must insulin be injected rather than swallowed (mostly)?</p><details><summary>Show solution</summary><p>It's a protein, digested by gut proteases and poorly absorbed.</p></details></div>
<div class="prob"><p>Long-term high-dose prednisone is stopped suddenly. Why is that dangerous?</p><details><summary>Show solution</summary><p>Prolonged feedback suppression shrinks the adrenal cortex's ability to make cortisol; abrupt withdrawal can cause adrenal crisis. Taper gradually.</p></details></div>
</div>
''', ['d4-19', 'd4-29'])
