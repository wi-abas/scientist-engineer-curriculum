L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d5-1', 'Foundation', r'''
<p>Medicine has its own language, built mostly from Greek and Latin parts. Once you know a few hundred roots, prefixes and suffixes, most unfamiliar terms decode themselves, and papers, clinical notes and drug labels become readable.</p>
<h2>Core ideas</h2>
<h3>Word anatomy</h3>
<p>Most terms are <b>prefix + root + suffix</b>. <i>Peri-card-itis</i>: around + heart + inflammation. <i>Hyper-glyc-aemia</i>: excess + sugar + blood condition. <i>Gastr-ectomy</i>: stomach + removal.</p>
<table><tr><th>Roots</th><th></th><th>Prefixes</th><th></th><th>Suffixes</th><th></th></tr>
<tr><td>cardi-</td><td>heart</td><td>hyper-</td><td>above, excess</td><td>-itis</td><td>inflammation</td></tr>
<tr><td>hepat-</td><td>liver</td><td>hypo-</td><td>below, deficient</td><td>-ectomy</td><td>surgical removal</td></tr>
<tr><td>nephr-, ren-</td><td>kidney</td><td>brady-</td><td>slow</td><td>-otomy</td><td>cutting into</td></tr>
<tr><td>pulmon-, pneum-</td><td>lung</td><td>tachy-</td><td>fast</td><td>-ostomy</td><td>surgical opening</td></tr>
<tr><td>neur-</td><td>nerve</td><td>dys-</td><td>abnormal, difficult</td><td>-algia</td><td>pain</td></tr>
<tr><td>gastr-, enter-</td><td>stomach, intestine</td><td>a-, an-</td><td>without</td><td>-emia/-aemia</td><td>blood condition</td></tr>
<tr><td>haem-/hem-</td><td>blood</td><td>endo-</td><td>within</td><td>-oma</td><td>tumour, mass</td></tr>
<tr><td>oste-</td><td>bone</td><td>peri-</td><td>around</td><td>-pathy</td><td>disease</td></tr>
<tr><td>derm-</td><td>skin</td><td>poly-</td><td>many</td><td>-plasia</td><td>formation, growth</td></tr>
<tr><td>angi-, vas-</td><td>vessel</td><td>leuk-/erythr-</td><td>white/red</td><td>-scopy</td><td>looking inside</td></tr></table>
<h3>Clinical vocabulary</h3>
<ul><li><b>Sign</b> (observed: fever, rash) vs <b>symptom</b> (reported: pain, nausea).</li>
<li><b>Acute</b> (sudden, short) vs <b>chronic</b> (long-lasting).</li>
<li><b>Aetiology</b> (cause), <b>pathogenesis</b> (mechanism), <b>prognosis</b> (likely outcome), <b>differential diagnosis</b> (list of possible causes), <b>idiopathic</b> (unknown cause), <b>iatrogenic</b> (caused by treatment).</li>
<li><b>Benign</b> vs <b>malignant</b>; <b>primary</b> vs <b>secondary</b> (metastatic).</li>
<li><b>Morbidity</b> (illness) vs <b>mortality</b> (death); <b>incidence</b> (new cases per time) vs <b>prevalence</b> (existing cases at a time).</li></ul>
<h3>Abbreviations and coding</h3>
<p>Notes are full of abbreviations (BP, HR, SOB, Hx, Dx, Rx, PRN, BID). They're ambiguous and a known source of errors. For data work, diagnoses are coded in <b>ICD-10/11</b>, lab tests in <b>LOINC</b>, clinical concepts in <b>SNOMED CT</b>, drugs in <b>RxNorm</b> or ATC. These vocabularies are how electronic health records become analysable.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Decode: nephrolithiasis, bradycardia, hepatosplenomegaly.</p><details><summary>Show solution</summary><p>Kidney stones; slow heart rate; enlarged liver and spleen.</p></details></div>
<div class="prob"><p>Build the term for "inflammation of the joints" and "removal of the gallbladder".</p><details><summary>Show solution</summary><p>Arthritis; cholecystectomy.</p></details></div>
<div class="prob"><p>A disease has 500 new cases per year in a city of 1 million and lasts on average 4 years. Incidence and approximate prevalence?</p><details><summary>Show solution</summary><p>Incidence 50 per 100,000 per year. Prevalence ≈ incidence × duration = 2000 cases (0.2%).</p></details></div>
</div>
''')

add('d5-2', 'Core', r'''
<p>Gross anatomy is what you see with the naked eye; histology is tissue structure under the microscope. Pathologists diagnose most cancers by histology, and imaging, surgery and biomedical device design all depend on anatomy. Read the biology anatomy lesson first for the system overview.</p>
<h2>Core ideas</h2>
<h3>Learning gross anatomy regionally</h3>
<p>Clinicians learn by region (thorax, abdomen, pelvis, limbs, head and neck) because injuries and operations are regional. For each region: bones and landmarks, muscles (origin, insertion, action, nerve supply), vessels, nerves, lymphatics, and the organs and their relations. Surface anatomy links outside landmarks to inside structures (the apex beat at the 5th intercostal space, McBurney's point for the appendix).</p>
<h3>Tissue preparation</h3>
<p>Fix (formalin crosslinks proteins), embed in paraffin, cut ~4 µm sections, stain. <b>H&amp;E</b> is the standard: haematoxylin stains nuclei (acidic DNA) blue-purple; eosin stains cytoplasm and collagen pink. Special stains (trichrome for collagen, PAS for glycogen and mucin) and <b>immunohistochemistry</b> (antibodies detect specific proteins, e.g. HER2, Ki-67) add information. Frozen sections give quick answers during surgery.</p>
<h3>The four tissues under the microscope</h3>
<ul><li><b>Epithelium:</b> classified by layers (simple, stratified, pseudostratified) and shape (squamous, cuboidal, columnar). Skin is stratified squamous keratinised; gut is simple columnar; alveoli are simple squamous. Sits on a basement membrane. ~85–90% of cancers (carcinomas) arise here; invasion through the basement membrane separates carcinoma in situ from invasive cancer.</li>
<li><b>Connective tissue:</b> cells in an extracellular matrix of collagen, elastin and ground substance: loose, dense, cartilage, bone, adipose, blood. Cancers: sarcomas.</li>
<li><b>Muscle:</b> skeletal (striated, multinucleated, peripheral nuclei), cardiac (striated, branched, intercalated discs, central nucleus), smooth (spindle-shaped, no striations).</li>
<li><b>Nervous:</b> neurons and glia; grey matter (cell bodies) and white matter (myelinated axons).</li></ul>
<h3>Organ histology highlights</h3>
<p>Liver lobules with portal triads; kidney glomeruli and tubules; lung alveoli; gut wall layers (mucosa, submucosa, muscularis, serosa); lymph node follicles. Recognising normal is the prerequisite for recognising disease.</p>
<h3>Digital pathology</h3>
<p>Whole-slide scanners produce gigapixel images; deep learning now grades tumours, counts mitoses and predicts mutations from H&amp;E, with regulatory-approved tools in clinical use.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>On H&amp;E, why are nuclei purple and cytoplasm pink?</p><details><summary>Show solution</summary><p>Haematoxylin (basic dye complex) binds acidic nucleic acids; eosin (acidic) binds basic cytoplasmic proteins.</p></details></div>
<div class="prob"><p>Which epithelium lines the trachea and why?</p><details><summary>Show solution</summary><p>Pseudostratified ciliated columnar with goblet cells: mucus traps particles and cilia sweep it upward.</p></details></div>
<div class="prob"><p>What histological feature distinguishes invasive carcinoma from carcinoma in situ?</p><details><summary>Show solution</summary><p>Tumour cells breaching the basement membrane into underlying stroma.</p></details></div>
</div>
''', ['d4-28'])

add('d5-3', 'Core', r'''
<p>Medical physiology is physiology seen through a clinical lens: the normal values, control loops and reserves that, when they fail, produce symptoms. The biology physiology lesson covers mechanisms; this one focuses on what clinicians measure and how deviations are interpreted.</p>
<h2>Core ideas</h2>
<h3>Vital signs and normal ranges (adult, approximate)</h3>
<table><tr><th>Measure</th><th>Typical range</th></tr>
<tr><td>Heart rate</td><td>60–100 /min</td></tr><tr><td>Blood pressure</td><td>~120/80 mmHg (hypertension ≥ 130/80 or 140/90 by guideline)</td></tr>
<tr><td>Respiratory rate</td><td>12–20 /min</td></tr><tr><td>Oxygen saturation (SpO₂)</td><td>95–100%</td></tr>
<tr><td>Temperature</td><td>36.1–37.2 °C</td></tr><tr><td>Plasma Na⁺, K⁺</td><td>135–145, 3.5–5.0 mmol/L</td></tr>
<tr><td>Fasting glucose</td><td>3.9–5.5 mmol/L</td></tr><tr><td>Arterial pH, PaCO₂, PaO₂</td><td>7.35–7.45, 35–45 mmHg, 75–100 mmHg</td></tr></table>
<p>Reference ranges usually cover the central 95% of healthy people, so 1 in 20 healthy people falls outside any given range by definition.</p>
<h3>Body fluids</h3>
<p>~60% of body weight is water: two-thirds intracellular, one-third extracellular (plasma ~5% of body weight, interstitial fluid the rest). Sodium sets extracellular volume; water follows osmolality. Dehydration, oedema and electrolyte disturbances are disorders of these compartments. Plasma osmolality ≈ 2[Na⁺] + glucose + urea (mmol/L) ≈ 285–295.</p>
<h3>Oxygen delivery</h3>
<p>DO₂ = cardiac output × arterial O₂ content, where content ≈ 1.34 × Hb × SaO₂ (+ a little dissolved O₂). So oxygen delivery falls with low cardiac output, anaemia or low saturation: three different causes of tissue hypoxia, three different treatments.</p>
<h3>Acid–base interpretation</h3>
<p>Henderson–Hasselbalch for bicarbonate: $\text{pH}=6.1+\log\frac{[\text{HCO}_3^-]}{0.03\,P\text{CO}_2}$. Primary respiratory disorders change PCO₂ (lungs); metabolic disorders change HCO₃⁻; the other system compensates. The <b>anion gap</b> Na⁺ − (Cl⁻ + HCO₃⁻), normally ~8–12, separates metabolic acidoses: raised in lactic acidosis, ketoacidosis, kidney failure and some poisonings.</p>
<h3>Reserve and failure</h3>
<p>Organs have large reserves (you can lose a kidney or most of the liver's function before tests become abnormal), which is why disease is often silent until advanced, and why stress tests (exercise ECG, glucose tolerance) unmask it.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>pH 7.30, PaCO₂ 30 mmHg, HCO₃⁻ 14. Primary disorder?</p><details><summary>Show solution</summary><p>Acidaemia with low bicarbonate: metabolic acidosis, with respiratory compensation (low PCO₂).</p></details></div>
<div class="prob"><p>Na⁺ 140, Cl⁻ 100, HCO₃⁻ 12. Anion gap?</p><details><summary>Show solution</summary><p>28: high anion-gap acidosis (e.g. ketoacidosis or lactic acidosis).</p></details></div>
<div class="prob"><p>Hb falls from 15 to 7.5 g/dL with other factors unchanged. Effect on O₂ delivery?</p><details><summary>Show solution</summary><p>Halved, unless cardiac output rises to compensate (which is why anaemic patients are tachycardic).</p></details></div>
</div>
''', ['d4-29'])

add('d5-4', 'Core', r'''
<p>Pathology is the study of disease: its causes, the mechanisms that produce damage, and the structural and functional changes that result. A handful of general processes (cell injury, inflammation, repair, haemodynamic disorders, neoplasia) explain most of what goes wrong in any organ.</p>
<h2>Core ideas</h2>
<h3>Cell injury and adaptation</h3>
<p>Cells adapt to stress: <b>hypertrophy</b> (bigger cells: athlete's or hypertensive heart), <b>hyperplasia</b> (more cells), <b>atrophy</b> (shrinkage), <b>metaplasia</b> (one cell type replaced by another: smokers' bronchial epithelium becoming squamous; Barrett's oesophagus). Beyond adaptation comes reversible injury (swelling, fatty change), then irreversible injury and death by <b>necrosis</b> (coagulative in infarcts, liquefactive in brain and abscesses, caseous in tuberculosis) or apoptosis. Causes: hypoxia (most common), toxins, infection, immune reactions, genetic defects, nutritional imbalance, physical agents.</p>
<h3>Inflammation</h3>
<p><b>Acute:</b> vasodilation and leaky vessels (redness, heat, swelling), neutrophil recruitment, mediators (histamine, prostaglandins, cytokines). Outcomes: resolution, abscess, scarring, or chronic inflammation. <b>Chronic:</b> lymphocytes, macrophages, tissue destruction and fibrosis happening together; granulomas in tuberculosis and sarcoidosis. Systemic effects: fever, raised CRP and white count; in sepsis, a dysregulated response damages organs.</p>
<h3>Repair</h3>
<p>Regeneration where cells can divide; otherwise scarring (granulation tissue → collagen). Excess fibrosis destroys organ function: cirrhosis, pulmonary fibrosis, kidney scarring.</p>
<h3>Haemodynamic disorders</h3>
<p>Oedema (Starling forces), haemorrhage, <b>thrombosis</b> (Virchow's triad: endothelial injury, abnormal flow, hypercoagulability), <b>embolism</b> (pulmonary embolism from leg vein thrombi), <b>infarction</b> (tissue death from blocked supply: heart attack, stroke), and <b>shock</b> (inadequate tissue perfusion: hypovolaemic, cardiogenic, distributive/septic, obstructive). Atherosclerosis underlies most heart attacks and strokes, the leading causes of death worldwide.</p>
<h3>Neoplasia, genetic and immune disease</h3>
<p>Covered in the oncology, medical genetics and immunopathology lessons.</p>
<h3>Thinking like a pathologist</h3>
<p>For any disease ask: aetiology → pathogenesis → morphological changes → functional consequences → clinical features. Example, type 1 myocardial infarction: plaque rupture → thrombus → ischaemia → coagulative necrosis of myocytes (visible after ~4–12 h) → loss of contraction, troponin release, arrhythmia risk → chest pain, ECG changes.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A long-term smoker's bronchial biopsy shows squamous epithelium. Name the change and its significance.</p><details><summary>Show solution</summary><p>Squamous metaplasia: an adaptation that loses mucociliary clearance and can progress to dysplasia and carcinoma.</p></details></div>
<div class="prob"><p>Why does a deep vein thrombosis after long immobility fit Virchow's triad?</p><details><summary>Show solution</summary><p>Stasis of flow (immobility), possibly endothelial injury (surgery) and hypercoagulability (e.g. pregnancy, cancer, oral contraceptives).</p></details></div>
<div class="prob"><p>Which type of necrosis is typical of tuberculosis?</p><details><summary>Show solution</summary><p>Caseous necrosis within granulomas.</p></details></div>
</div>
''', ['d4-21', 'd4-27'])

add('d5-9', 'Core', r'''
<p>Pharmacology is the study of how drugs act on the body and how the body handles drugs. It underpins safe prescribing, drug development and understanding side effects and interactions.</p>
<h2>Core ideas</h2>
<h3>Drug targets</h3>
<p>Most drugs act on proteins: receptors (GPCRs, ion channels, kinases, nuclear receptors), enzymes, transporters, and structural proteins. Biologics (antibodies) target extracellular proteins; some drugs act on DNA or RNA.</p>
<h3>Agonists and antagonists</h3>
<ul><li><b>Agonist:</b> binds and activates (morphine at μ-opioid receptors, salbutamol at β₂).</li>
<li><b>Partial agonist:</b> activates submaximally even at full occupancy (buprenorphine).</li>
<li><b>Antagonist:</b> binds without activating, blocking agonists. Competitive antagonists shift the dose–response curve right (naloxone reverses opioid overdose); non-competitive reduce the maximum.</li>
<li><b>Inverse agonist</b> reduces constitutive activity; <b>allosteric modulators</b> tune responses (benzodiazepines at GABA-A).</li></ul>
<h3>Dose–response</h3>
<p>Response vs log dose is sigmoidal. <b>Potency</b> (EC₅₀: concentration for half-maximal effect) differs from <b>efficacy</b> (maximum achievable effect). Quantal dose–response gives ED₅₀ and TD₅₀; the <b>therapeutic index</b> TD₅₀/ED₅₀ measures safety margin (narrow for digoxin, lithium, warfarin, aminoglycosides: these need monitoring).</p>
<h3>Major drug classes by system</h3>
<p>Cardiovascular (ACE inhibitors, β-blockers, statins, diuretics, anticoagulants), CNS (SSRIs, antipsychotics, antiepileptics, opioids, anaesthetics), anti-infectives, anti-inflammatory (NSAIDs, steroids), endocrine (insulin, metformin, GLP-1 agonists, levothyroxine), oncology, immunology. Learn a class's mechanism and you know most of its members' effects and side effects.</p>
<h3>Adverse effects and interactions</h3>
<p>Type A: predictable from pharmacology, dose-related (bleeding on anticoagulants). Type B: idiosyncratic (allergy, rare liver injury), some linked to genes (HLA-B*57:01 with abacavir hypersensitivity). Interactions are pharmacodynamic (two drugs that both prolong the QT interval) or pharmacokinetic (enzyme inhibitors raising other drugs' levels). Elderly patients on many drugs (polypharmacy) are most at risk.</p>
<h3>Drug development and regulation</h3>
<p>Preclinical studies → phase I (safety, dosing in small groups) → phase II (efficacy signals) → phase III (large randomised trials) → regulatory approval (EMA, FDA) → phase IV (post-marketing surveillance, rare harms).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Drug A has EC₅₀ 1 nM and max effect 50%; drug B has EC₅₀ 100 nM and max effect 100%. Which is more potent? More efficacious?</p><details><summary>Show solution</summary><p>A is more potent; B is more efficacious.</p></details></div>
<div class="prob"><p>Why does naloxone reverse an opioid overdose, and why may the patient relapse into respiratory depression?</p><details><summary>Show solution</summary><p>It's a competitive μ-receptor antagonist that displaces the opioid. Its effect wears off (short half-life) before long-acting opioids are cleared, so repeated doses and monitoring are needed.</p></details></div>
<div class="prob"><p>Why is a non-selective β-blocker risky in asthma?</p><details><summary>Show solution</summary><p>Blocking β₂ receptors in the airways can cause bronchoconstriction.</p></details></div>
</div>
''', ['d4-19', 'd3-24'])

add('d5-10', 'Core', r'''
<p>Pharmacokinetics (PK) is what the body does to a drug: absorption, distribution, metabolism and excretion. Pharmacodynamics (PD) is what the drug does to the body. Together they determine the right dose, how often to give it, and why patients respond differently.</p>
<h2>Core ideas</h2>
<h3>ADME</h3>
<ul><li><b>Absorption:</b> route matters (IV is 100% bioavailable; oral bioavailability $F$ is reduced by incomplete absorption and <b>first-pass metabolism</b> in gut wall and liver).</li>
<li><b>Distribution:</b> into tissues, depending on lipophilicity, protein binding and barriers (blood–brain barrier). The <b>volume of distribution</b> $V_d=\frac{\text{amount in body}}{\text{plasma concentration}}$ is apparent, not physical: drugs stored in tissues can have $V_d$ of thousands of litres.</li>
<li><b>Metabolism:</b> mostly liver. Phase I (oxidation by cytochrome P450s, especially CYP3A4, 2D6, 2C9, 2C19) and phase II (conjugation: glucuronidation, sulfation).</li>
<li><b>Excretion:</b> mostly kidneys (dose adjustment in kidney failure), also bile.</li></ul>
<h3>Key equations (one-compartment, first order)</h3>
$$C(t)=C_0e^{-kt},\qquad t_{1/2}=\frac{\ln2}{k}=\frac{0.693\,V_d}{CL},\qquad\text{AUC}=\frac{F\cdot\text{Dose}}{CL}$$
<p><b>Clearance</b> $CL$ (volume of plasma cleared per time) determines the maintenance dose: at steady state, dosing rate $=CL\times C_{ss}$. A <b>loading dose</b> $=V_d\times C_{target}$ reaches the target immediately. With repeated dosing, steady state is reached after about 4–5 half-lives regardless of dose.</p>
<div class="viz" data-viz="pk"></div>
<h3>Variability</h3>
<p>Age, weight, kidney and liver function, interactions (CYP inhibitors like clarithromycin and grapefruit raise levels; inducers like rifampicin and St John's wort lower them), and <b>pharmacogenomics</b>: CYP2D6 poor metabolisers get no pain relief from codeine (needs activation to morphine) while ultrarapid metabolisers risk toxicity; CYP2C19 and clopidogrel; TPMT and thiopurines.</p>
<h3>Pharmacodynamics</h3>
<p>The $E_{max}$ model $E=\frac{E_{max}C}{EC_{50}+C}$ links concentration to effect. Effects may lag behind plasma levels (effect compartment), and tolerance or sensitisation can develop. PK/PD modelling predicts dosing for trials, children and special populations.</p>
<h3>Therapeutic drug monitoring</h3>
<p>Measuring levels for narrow-window drugs: vancomycin, gentamicin, lithium, digoxin, some antiepileptics, tacrolimus.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>$V_d=40$ L, target 10 mg/L. Loading dose (IV)?</p><details><summary>Show solution</summary><p>400 mg.</p></details></div>
<div class="prob"><p>$CL=5$ L/h, target average steady-state concentration 4 mg/L, oral $F=0.5$. Daily dose?</p><details><summary>Show solution</summary><p>Rate $=5\times4=20$ mg/h of absorbed drug = 480 mg/day; divide by $F$: 960 mg/day.</p></details></div>
<div class="prob"><p>A drug with a 24-hour half-life is started without a loading dose. When is steady state roughly reached?</p><details><summary>Show solution</summary><p>About 4–5 days.</p></details></div>
</div>
''', ['d5-9', 'd1-7', 'd1-32'])

add('d5-11', 'Core', r'''
<p>Toxicology studies the harmful effects of chemicals, drugs and physical agents on living things: how they cause damage, at what doses, and how to assess and manage risk. "The dose makes the poison" (Paracelsus) is its founding idea.</p>
<h2>Core ideas</h2>
<h3>Dose–response and thresholds</h3>
<p>Toxicity depends on dose, route, duration and individual susceptibility. Measures: LD₅₀ (historically), NOAEL (no-observed-adverse-effect level) and LOAEL from animal studies, benchmark doses. Regulators derive safe exposure limits (acceptable daily intake) by dividing NOAEL by uncertainty factors (typically 10 for animal-to-human × 10 for human variability). For genotoxic carcinogens, no safe threshold is assumed; risk is estimated per unit exposure.</p>
<h3>Toxicokinetics</h3>
<p>The same ADME principles as pharmacology. Some chemicals are made toxic by metabolism (<b>bioactivation</b>): paracetamol in overdose saturates normal pathways and its reactive metabolite NAPQI depletes glutathione, killing liver cells; acetylcysteine replenishes glutathione and is the antidote. Lipophilic persistent pollutants accumulate in fat (bioaccumulation) and biomagnify up food chains.</p>
<h3>Mechanisms of toxicity</h3>
<p>Covalent binding to proteins and DNA, oxidative stress, enzyme inhibition (organophosphates inhibit acetylcholinesterase; carbon monoxide and cyanide block oxygen use), receptor effects, disruption of ion channels (cardiac QT prolongation), immune reactions, and endocrine disruption.</p>
<h3>Target organs</h3>
<p>Liver (first exposure, metabolic activation), kidneys (concentrate toxins: aminoglycosides, heavy metals), lungs (inhaled agents: asbestos, silica), nervous system (lead in children, solvents), heart, bone marrow (benzene), skin, reproduction and development (teratogens).</p>
<h3>Clinical toxicology</h3>
<p>Management principles: resuscitate (airway, breathing, circulation), identify the agent and timing, decontaminate when appropriate, give specific antidotes where they exist (naloxone, acetylcysteine, atropine and oximes, hydroxocobalamin, fomepizole, chelators), enhance elimination in selected cases (haemodialysis), and supportive care. Poison centres advise.</p>
<h3>Safety assessment in drug development</h3>
<p>Genotoxicity tests (Ames test), repeated-dose toxicity in two species, safety pharmacology (hERG, cardiovascular, CNS, respiratory), reproductive toxicity, carcinogenicity. New approach methods (organ-on-chip, in silico models) aim to reduce animal testing.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>An animal NOAEL is 50 mg/kg/day. Using standard 100× uncertainty factors, what's the acceptable daily intake for a 70 kg person?</p><details><summary>Show solution</summary><p>0.5 mg/kg/day × 70 = 35 mg/day.</p></details></div>
<div class="prob"><p>Why does alcohol use or fasting increase the risk of liver injury from paracetamol?</p><details><summary>Show solution</summary><p>Chronic alcohol induces CYP2E1 (more NAPQI) and both reduce glutathione stores that detoxify it.</p></details></div>
<div class="prob"><p>What does the Ames test detect?</p><details><summary>Show solution</summary><p>Mutagenicity: whether a chemical (with or without liver enzyme activation) causes reversion mutations in bacteria.</p></details></div>
</div>
''', ['d5-10'])

add('d5-12', 'Core', r'''
<p>Medical genetics applies genetics to diagnosing, predicting and managing disease in patients and families. Genomic sequencing is now routine for rare diseases, cancer and some common conditions, so interpreting genetic results is a core clinical skill.</p>
<h2>Core ideas</h2>
<h3>Categories of genetic disease</h3>
<ul><li><b>Chromosomal:</b> trisomies (21, 18, 13), sex chromosome aneuploidies (Turner 45,X; Klinefelter 47,XXY), microdeletions (22q11.2).</li>
<li><b>Monogenic (Mendelian):</b> cystic fibrosis, sickle cell disease, Huntington's, Duchenne muscular dystrophy, familial hypercholesterolaemia. Individually rare, collectively common (~7,000 rare diseases, ~5% of people).</li>
<li><b>Mitochondrial</b> and <b>imprinting</b> disorders.</li>
<li><b>Multifactorial:</b> common diseases (diabetes, heart disease, schizophrenia) with many variants plus environment.</li>
<li><b>Somatic:</b> cancer genetics.</li></ul>
<h3>Testing</h3>
<p>Karyotype; chromosomal microarray (copy-number variants); targeted single-gene tests and gene panels; <b>exome</b> and <b>genome sequencing</b> (diagnostic yield ~25–40% in suspected rare disease); newborn screening (blood spots for treatable conditions like phenylketonuria); carrier screening; prenatal testing (cell-free DNA screening, then confirmatory diagnostic testing); pharmacogenomic testing.</p>
<h3>Variant interpretation</h3>
<p>The ACMG/AMP framework classifies variants as pathogenic, likely pathogenic, uncertain significance (VUS), likely benign or benign, using population frequency (gnomAD: too common to cause a rare disease?), segregation in the family, de novo status, computational predictions, functional studies, and databases (ClinVar). A VUS should not drive clinical decisions; it may be reclassified as evidence accumulates.</p>
<h3>Penetrance and risk</h3>
<p>Many variants raise risk without guaranteeing disease: BRCA1 carriers have a lifetime breast cancer risk around 60–70%, not 100%. Polygenic risk scores add modest information for common diseases and transfer poorly across ancestries because most data come from European-ancestry cohorts.</p>
<h3>Genetic counselling and ethics</h3>
<p>Pre- and post-test counselling, implications for relatives, incidental findings, consent, privacy and the right not to know. Results can affect insurance (protections vary by country).</p>
<h3>Treatments</h3>
<p>Dietary management (PKU), enzyme replacement, splicing modulators (nusinersen), small-molecule correctors (CFTR modulators transformed cystic fibrosis), gene therapy (AAV for SMA and inherited retinal disease), gene editing (CRISPR therapy for sickle cell disease).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A missense variant is found in 1% of the general population. Could it cause a severe dominant childhood disease with prevalence 1 in 50,000?</p><details><summary>Show solution</summary><p>Very unlikely: it's far too common to be a fully penetrant cause of such a rare disease.</p></details></div>
<div class="prob"><p>A child's exome shows a de novo loss-of-function variant in a gene known for the child's syndrome. How strong is that evidence?</p><details><summary>Show solution</summary><p>Strong: de novo occurrence with confirmed parentage plus a matching phenotype and known disease mechanism supports a pathogenic classification.</p></details></div>
<div class="prob"><p>Why should a VUS not be used to decide on preventive surgery?</p><details><summary>Show solution</summary><p>Its effect is unknown; most VUSs are later reclassified as benign.</p></details></div>
</div>
''', ['d4-12', 'd4-14'])

add('d5-13', 'Advanced', r'''
<p>Oncology is the clinical discipline of cancer: diagnosis, staging, treatment and survivorship. It builds on cancer biology but adds the practical questions of how a specific patient's cancer is classified, what treatment offers the best balance of benefit and harm, and how outcomes are measured.</p>
<h2>Core ideas</h2>
<h3>Diagnosis</h3>
<p>Symptoms, screening, or incidental imaging findings lead to a <b>biopsy</b>: histology gives the cancer type and grade (how abnormal cells look); immunohistochemistry and molecular tests give subtype and targetable alterations (HER2, EGFR, ALK, BRAF, MSI, PD-L1). Imaging (CT, MRI, PET) and sometimes blood markers complete the picture.</p>
<h3>Staging</h3>
<p>The <b>TNM</b> system: Tumour size/extent, Nodes involved, Metastasis. Combined into stages I–IV, which strongly predict prognosis and guide treatment. Haematological cancers use other systems.</p>
<h3>Treatment modalities</h3>
<ul><li><b>Surgery:</b> cures many localised solid tumours.</li>
<li><b>Radiotherapy:</b> external beam (IMRT, stereotactic, proton) or brachytherapy; delivered in fractions to let normal tissue recover.</li>
<li><b>Systemic therapy:</b> chemotherapy, hormone therapy (tamoxifen, aromatase inhibitors, androgen deprivation), targeted therapy, immunotherapy, antibody–drug conjugates, cell therapy.</li></ul>
<p>Intent: <b>curative</b> (often combined: neoadjuvant before surgery to shrink, adjuvant after to kill micrometastases) or <b>palliative</b> (prolong life, control symptoms). Decisions are made by multidisciplinary tumour boards.</p>
<h3>Measuring benefit</h3>
<p>Overall survival (gold standard), progression-free survival, response rate (RECIST criteria for tumour shrinkage), quality of life. Five-year survival varies hugely: &gt;90% for early breast and prostate, &lt;15% for pancreatic cancer. Hazard ratios from randomised trials quantify relative benefit; absolute benefit matters more to patients.</p>
<h3>Screening and prevention</h3>
<p>Proven screening: cervical (HPV testing), colorectal (FIT, colonoscopy), breast (mammography), lung (low-dose CT in heavy smokers). Screening has harms: overdiagnosis of indolent cancers, false positives. Prevention: tobacco control (largest single cause), HPV and hepatitis B vaccination, alcohol reduction, sun protection, weight and activity.</p>
<h3>Toxicity and supportive care</h3>
<p>Chemotherapy: nausea, hair loss, low blood counts (febrile neutropenia is an emergency), neuropathy. Immunotherapy: immune-related inflammation of any organ. Palliative care alongside treatment improves quality of life and sometimes survival.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A trial reports a hazard ratio of 0.75 for death. What does that mean?</p><details><summary>Show solution</summary><p>At any time, patients on the new treatment had a 25% lower instantaneous risk of dying than controls (assuming proportional hazards). Absolute benefit depends on baseline risk.</p></details></div>
<div class="prob"><p>Why does a chemotherapy patient with fever need urgent assessment?</p><details><summary>Show solution</summary><p>Possible febrile neutropenia: infections can progress to sepsis rapidly without neutrophils; immediate antibiotics are needed.</p></details></div>
<div class="prob"><p>What is overdiagnosis in screening?</p><details><summary>Show solution</summary><p>Detecting cancers that would never have caused symptoms or death, leading to unnecessary treatment.</p></details></div>
</div>
''', ['d4-33', 'd5-4'])
