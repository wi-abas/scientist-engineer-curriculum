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
