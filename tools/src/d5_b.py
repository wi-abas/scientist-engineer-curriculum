L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d5-14', 'Core', r'''
<p>Cardiovascular disease is the world's leading cause of death. Cardiovascular medicine covers the heart and vessels: atherosclerosis, heart attacks, heart failure, arrhythmias, valve disease and hypertension, and the drugs, devices and procedures that treat them.</p>
<h2>Core ideas</h2>
<h3>Atherosclerosis</h3>
<p>Lipid (LDL cholesterol) accumulates in artery walls, triggering chronic inflammation and plaque formation. Risk factors: high LDL, hypertension, smoking, diabetes, age, male sex, family history, obesity, inactivity, lipoprotein(a). Plaques narrow arteries (stable angina) or rupture and trigger thrombosis (heart attack, stroke). Risk calculators (SCORE2, pooled cohort equations) estimate 10-year risk to guide prevention.</p>
<h3>Acute coronary syndromes</h3>
<p>Chest pain plus ECG and troponin. <b>STEMI</b> (ST elevation: complete occlusion) needs immediate reperfusion, preferably primary PCI (balloon and stent) within ~90–120 minutes; "time is muscle". NSTEMI and unstable angina: antiplatelets, anticoagulation, angiography. Afterwards: aspirin plus a P2Y12 inhibitor, high-intensity statin, β-blocker, ACE inhibitor, rehabilitation.</p>
<h3>Heart failure</h3>
<p>The heart can't pump enough to meet needs at normal filling pressures. Reduced ejection fraction (HFrEF, EF &lt; 40%) or preserved (HFpEF). Symptoms: breathlessness, fatigue, oedema. Treatment of HFrEF has four pillars that each reduce mortality: ACE inhibitor/ARB/ARNI (sacubitril–valsartan), β-blocker, mineralocorticoid antagonist, SGLT2 inhibitor; plus diuretics for congestion and devices (ICD, cardiac resynchronisation).</p>
<h3>Arrhythmias</h3>
<p>The ECG records the heart's electrical activity: P wave (atrial depolarisation), QRS (ventricular), T (repolarisation). <b>Atrial fibrillation</b>, the most common sustained arrhythmia, raises stroke risk ~5-fold; anticoagulate according to risk (CHA₂DS₂-VASc), control rate or rhythm, consider ablation. Ventricular fibrillation causes cardiac arrest: immediate CPR and defibrillation. Bradycardias may need pacemakers.</p>
<h3>Hypertension</h3>
<p>Very common, usually silent, damages heart, brain, kidneys and eyes. Lifestyle (salt reduction, weight, exercise, alcohol), then drugs: ACE inhibitors/ARBs, calcium channel blockers, thiazide-like diuretics. Each 10 mmHg reduction in systolic pressure cuts major cardiovascular events by roughly 20%.</p>
<h3>Valves and investigations</h3>
<p>Aortic stenosis (now often treated by transcatheter valve replacement, TAVI), mitral regurgitation. Tools: ECG, echocardiography (structure, function, valves), stress testing, CT coronary angiography, invasive angiography, cardiac MRI, wearable rhythm monitors (smartwatch AF detection).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why is primary PCI time-critical in STEMI?</p><details><summary>Show solution</summary><p>Myocardium dies progressively after occlusion; restoring flow earlier saves more muscle and reduces death and heart failure.</p></details></div>
<div class="prob"><p>Why are patients with atrial fibrillation anticoagulated?</p><details><summary>Show solution</summary><p>Blood stagnates in the fibrillating left atrial appendage and forms clots that can embolise to the brain.</p></details></div>
<div class="prob"><p>Ejection fraction = stroke volume / end-diastolic volume. EDV 160 mL, ESV 120 mL. EF?</p><details><summary>Show solution</summary><p>SV 40 mL; EF 25%: severely reduced.</p></details></div>
</div>
''', ['d5-3', 'd5-4'])

add('d5-15', 'Core', r'''
<p>Neurology deals with disorders of the brain, spinal cord, nerves and muscles: stroke, epilepsy, dementia, Parkinson's disease, multiple sclerosis, migraine, neuropathies and more. Its central skill is localisation: working out where in the nervous system a problem lies from symptoms and examination.</p>
<h2>Core ideas</h2>
<h3>Localisation</h3>
<p>Upper motor neuron lesions (brain, spinal cord) give weakness with spasticity, brisk reflexes and an upgoing plantar response; lower motor neuron lesions (anterior horn, nerve) give weakness with wasting, low tone, reduced reflexes, fasciculations. Sensory patterns (a "glove and stocking" neuropathy vs a level on the trunk from a cord lesion), cranial nerve findings, and laterality pin down the site. Time course suggests the cause: sudden (vascular), over days (inflammatory, infection), over months to years (degenerative, tumour).</p>
<h3>Stroke</h3>
<p>~85% ischaemic (blocked artery), ~15% haemorrhagic. Sudden focal deficit (face droop, arm weakness, speech problems: "FAST"). CT excludes bleeding; then thrombolysis (alteplase/tenecteplase within ~4.5 hours) and mechanical thrombectomy for large-vessel occlusions (up to 24 hours in selected patients). About 1.9 million neurons die per minute untreated. Secondary prevention: antiplatelets, statins, blood pressure control, anticoagulation for AF.</p>
<h3>Epilepsy</h3>
<p>Recurrent unprovoked seizures from abnormal synchronous neuronal firing. Focal or generalised. Diagnosis by history, EEG and MRI. About two-thirds become seizure-free on antiseizure medication; surgery or neuromodulation for drug-resistant cases.</p>
<h3>Neurodegeneration</h3>
<ul><li><b>Alzheimer's disease:</b> most common dementia; amyloid plaques and tau tangles; memory loss first. Anti-amyloid antibodies (lecanemab, donanemab) modestly slow early disease; blood biomarkers (p-tau217) are transforming diagnosis.</li>
<li><b>Parkinson's disease:</b> loss of dopamine neurons; tremor, rigidity, slowness; α-synuclein aggregates. Levodopa, dopamine agonists, deep brain stimulation.</li>
<li><b>ALS:</b> upper and lower motor neuron degeneration.</li></ul>
<h3>Inflammatory and other</h3>
<p>Multiple sclerosis (autoimmune demyelination; lesions separated in time and space; many disease-modifying therapies), migraine (CGRP-targeting drugs), peripheral neuropathy (diabetes is the leading cause), Guillain–Barré, myasthenia gravis, CNS infections.</p>
<h3>Investigations</h3>
<p>MRI, CT, EEG, nerve conduction studies and EMG, lumbar puncture (CSF analysis), genetic testing.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Left arm and leg weakness with brisk reflexes and slurred speech, sudden onset. Where and what?</p><details><summary>Show solution</summary><p>Right hemisphere (contralateral), upper motor neuron pattern, sudden onset: likely stroke.</p></details></div>
<div class="prob"><p>Wasting and fasciculations in the hand with absent reflexes in that arm. UMN or LMN?</p><details><summary>Show solution</summary><p>Lower motor neuron.</p></details></div>
<div class="prob"><p>Why must haemorrhage be excluded before thrombolysis?</p><details><summary>Show solution</summary><p>Clot-dissolving drugs would worsen bleeding into the brain.</p></details></div>
</div>
''', ['d4-31', 'd5-4'])

add('d5-16', 'Core', r'''
<p>Endocrinology and metabolism in the clinic covers diabetes, obesity, thyroid, adrenal, pituitary, bone and lipid disorders. Diabetes and obesity alone affect hundreds of millions of people and drive cardiovascular, kidney and eye disease.</p>
<h2>Core ideas</h2>
<h3>Diabetes mellitus</h3>
<p>Diagnosis: fasting glucose ≥ 7.0 mmol/L, HbA1c ≥ 48 mmol/mol (6.5%), or 2-hour glucose ≥ 11.1 on tolerance testing.</p>
<ul><li><b>Type 1:</b> autoimmune β-cell loss, needs insulin (basal–bolus injections or pumps; continuous glucose monitors; hybrid closed-loop "artificial pancreas" systems). Risk of diabetic ketoacidosis.</li>
<li><b>Type 2:</b> ~90% of cases; insulin resistance plus declining β-cell function, linked to obesity and genetics. Lifestyle and weight loss (can induce remission), metformin, SGLT2 inhibitors and GLP-1 receptor agonists (both reduce cardiovascular and kidney events), insulin when needed.</li></ul>
<p>Complications: microvascular (retinopathy, nephropathy, neuropathy, causing blindness, kidney failure and amputations) and macrovascular (heart attack, stroke). Control glucose, blood pressure and lipids; screen eyes, kidneys and feet.</p>
<h3>Obesity</h3>
<p>BMI ≥ 30 kg/m² (an imperfect measure; waist circumference adds information). A chronic disease with strong genetic and environmental components and biological defence of body weight. Treatments: lifestyle, GLP-1 and dual GIP/GLP-1 agonists (semaglutide, tirzepatide: ~15–20% weight loss), bariatric surgery.</p>
<h3>Thyroid</h3>
<p>Hypothyroidism (fatigue, weight gain, cold; usually Hashimoto's; high TSH, low T₄; treat with levothyroxine). Hyperthyroidism (weight loss, tremor, palpitations; Graves', toxic nodules; low TSH; antithyroid drugs, radioiodine, surgery). Thyroid nodules are common and mostly benign; ultrasound and fine-needle aspiration assess them.</p>
<h3>Adrenal and pituitary</h3>
<p>Cushing's syndrome (cortisol excess, most often from steroid medication), Addison's disease (adrenal failure; a crisis is an emergency), primary aldosteronism (a common, under-diagnosed cause of hypertension), phaeochromocytoma; pituitary tumours causing hormone excess (prolactinoma, acromegaly) or deficiency.</p>
<h3>Bone and calcium; lipids</h3>
<p>Osteoporosis (DEXA scan T-score ≤ −2.5; bisphosphonates, denosumab), hyperparathyroidism. Dyslipidaemia: statins first-line, then ezetimibe, PCSK9 inhibitors; familial hypercholesterolaemia (~1 in 250) needs early treatment.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>TSH low, free T₄ high. Interpretation?</p><details><summary>Show solution</summary><p>Primary hyperthyroidism (thyroid overactive, suppressing pituitary TSH).</p></details></div>
<div class="prob"><p>Why do SGLT2 inhibitors lower blood glucose?</p><details><summary>Show solution</summary><p>They block glucose reabsorption in the kidney's proximal tubule, so glucose is excreted in urine.</p></details></div>
<div class="prob"><p>A patient weighs 102 kg and is 1.75 m tall. BMI?</p><details><summary>Show solution</summary><p>$102/1.75^2=33.3$ kg/m²: obesity class I.</p></details></div>
</div>
''', ['d4-30', 'd5-5'])

add('d5-17', 'Core', r'''
<p>The kidneys and lungs are the body's two main regulators of internal chemistry: the lungs control CO₂ and O₂ within seconds, the kidneys control water, salts, acid and wastes over hours. Their physiology explains respiratory failure, acid–base disorders, fluid problems and how many drugs are dosed.</p>
<h2>Core ideas</h2>
<h3>Respiratory mechanics</h3>
<p>Ventilation requires pressure gradients created by the diaphragm. <b>Compliance</b> (how easily lungs stretch) falls in fibrosis; <b>airway resistance</b> rises in asthma and COPD. Spirometry measures FEV₁ and FVC: an obstructive pattern has FEV₁/FVC &lt; 0.7; a restrictive pattern has reduced volumes with a normal or high ratio. Minute ventilation = tidal volume × rate; alveolar ventilation excludes dead space and determines PaCO₂: $P_a\text{CO}_2\propto\frac{\dot V_{CO_2}}{\dot V_A}$.</p>
<h3>Gas exchange</h3>
<p>Alveolar gas equation: $P_A\text{O}_2=F_i\text{O}_2(P_{atm}-P_{H_2O})-\frac{P_a\text{CO}_2}{0.8}$, about 100 mmHg breathing room air at sea level. The A–a gradient distinguishes hypoventilation (normal gradient) from lung problems: ventilation–perfusion mismatch (most common: pneumonia, embolism), shunt (blood bypassing ventilated lung; doesn't correct with oxygen), diffusion limitation. Type 1 respiratory failure: low O₂, normal/low CO₂. Type 2: high CO₂ (ventilatory failure, as in severe COPD or neuromuscular disease).</p>
<h3>Renal function</h3>
<p>Glomerular filtration rate (~90–125 mL/min/1.73m² normally) is the key measure; chronic kidney disease is staged by eGFR and albuminuria. The <b>clearance</b> concept: $C=\frac{U\times V}{P}$ (urine concentration × urine flow ÷ plasma concentration). Inulin clearance equals GFR; creatinine approximates it.</p>
<h3>Tubular handling</h3>
<p>Proximal tubule reabsorbs ~65% of filtered sodium and water, all glucose and amino acids, and bicarbonate. Loop of Henle creates the medullary gradient (loop diuretics like furosemide block NKCC2 here: powerful). Distal tubule (thiazides block NCC). Collecting duct: aldosterone controls Na⁺/K⁺; ADH controls water via aquaporin-2.</p>
<h3>Integration in disease</h3>
<p>Acid–base: lungs compensate metabolic disorders in minutes; kidneys compensate respiratory ones over days. Acute kidney injury: pre-renal (low perfusion), intrinsic (tubular necrosis, glomerulonephritis), post-renal (obstruction). Kidney failure causes fluid overload, hyperkalaemia, acidosis, anaemia and bone disease; treated by dialysis or transplant. Drug doses must be reduced for renally cleared drugs.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>FEV₁ 1.5 L, FVC 3.5 L. Pattern?</p><details><summary>Show solution</summary><p>Ratio 0.43: obstructive (COPD or asthma).</p></details></div>
<div class="prob"><p>Urine creatinine 10 mmol/L, urine flow 1 mL/min, plasma creatinine 0.1 mmol/L. Creatinine clearance?</p><details><summary>Show solution</summary><p>$10\times1/0.1=100$ mL/min.</p></details></div>
<div class="prob"><p>An opioid overdose causes slow shallow breathing. What happens to PaCO₂ and the A–a gradient?</p><details><summary>Show solution</summary><p>PaCO₂ rises (hypoventilation); the A–a gradient stays normal because the lungs themselves are healthy.</p></details></div>
</div>
''', ['d4-29', 'd5-3'])

add('d5-18', 'Core', r'''
<p>Medical imaging lets clinicians see inside the body without surgery. Each modality exploits different physics and so shows different things. Understanding the physics explains image contrast, artefacts, radiation risk and where AI image analysis fits.</p>
<h2>Core ideas</h2>
<h3>X-ray radiography</h3>
<p>X-rays pass through the body and are attenuated by tissue: $I=I_0e^{-\mu x}$. Attenuation rises steeply with atomic number and density, so bone (calcium) appears white, air black, soft tissue grey. Fast, cheap, low dose (~0.02–0.1 mSv for a chest X-ray). A 2D projection: structures overlap. Fluoroscopy is real-time X-ray; mammography uses low-energy X-rays for soft-tissue contrast.</p>
<h3>Computed tomography (CT)</h3>
<p>X-ray projections from many angles reconstructed into cross-sectional slices (filtered back-projection, now iterative and deep-learning reconstruction): the Radon transform inverted. Values in <b>Hounsfield units</b>: water 0, air −1000, fat ~−100, bone +400 to +1000. "Windowing" maps a range of HU to grey levels to show lung, soft tissue or bone. Contrast agents (iodine) highlight vessels and organs. Doses ~2–10 mSv: weigh benefit against small cancer risk, especially in children.</p>
<h3>Magnetic resonance imaging (MRI)</h3>
<p>Protons in a strong field (1.5–3 T) precess at the Larmor frequency $f=\frac{\gamma}{2\pi}B$ (42.58 MHz/T for ¹H). A radiofrequency pulse tips them; as they relax, they emit signals. Contrast comes from relaxation times: <b>T1</b> (fat bright; anatomy) and <b>T2</b> (fluid bright; pathology, oedema). Gradients encode position; the raw data (k-space) are Fourier-transformed into images. Excellent soft-tissue contrast, no ionising radiation; slow, expensive, loud; metal implants may be unsafe. Variants: diffusion (early stroke), functional MRI (blood oxygen), MR angiography, gadolinium contrast.</p>
<h3>Ultrasound</h3>
<p>High-frequency sound (2–15 MHz) reflects at tissue boundaries with different acoustic impedance; echo timing gives depth ($d=ct/2$ with $c\approx1540$ m/s). Real-time, portable, cheap, no radiation; operator-dependent and blocked by bone and air. Doppler measures blood flow. Higher frequency gives better resolution but less penetration.</p>
<h3>Nuclear medicine</h3>
<p>Radioactive tracers show function: PET (positron emitters such as ¹⁸F-FDG show glucose uptake in tumours; two 511 keV photons detected in coincidence), SPECT (single photons: bone scans, myocardial perfusion). Often fused with CT or MRI.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Larmor frequency of protons at 3 T?</p><details><summary>Show solution</summary><p>$42.58\times3=127.7$ MHz.</p></details></div>
<div class="prob"><p>An ultrasound echo returns after 65 µs. Depth of the reflector?</p><details><summary>Show solution</summary><p>$1540\times65\times10^{-6}/2=5.0$ cm.</p></details></div>
<div class="prob"><p>Which modality for suspected bleeding in the brain in an emergency, and why?</p><details><summary>Show solution</summary><p>Non-contrast CT: fast, widely available, sensitive to acute blood (bright).</p></details></div>
</div>
''', ['d2-17', 'd2-23', 'd2-9', 'd1-37'])

add('d5-19', 'Core', r'''
<p>Radiology is the medical specialty that chooses, performs and interprets imaging. This lesson covers the practical fundamentals: choosing the right test, reading images systematically, radiation protection and how radiology workflows (and AI) operate.</p>
<h2>Core ideas</h2>
<h3>Choosing the test</h3>
<p>The right test depends on the clinical question, availability, radiation, contrast risks, cost and patient factors (pregnancy, kidney function, implants). Appropriateness criteria (e.g. ACR, ESR iGuide) codify this. Examples: suspected kidney stone → low-dose CT; gallstones → ultrasound; suspected acute stroke → CT plus CT angiography; spinal cord compression → MRI; pulmonary embolism → CT pulmonary angiography.</p>
<h3>Systematic reading</h3>
<p>Check patient, date and projection first. Then use a checklist so you don't stop at the first finding ("satisfaction of search"). Chest X-ray: airway, breathing (lungs, pleura), cardiac (size: cardiothoracic ratio &gt; 0.5 on a PA film suggests enlargement), diaphragm, everything else (bones, soft tissues, lines and tubes), plus review areas (apices, behind the heart, below the diaphragm). Compare with previous images: change over time is often the key finding.</p>
<h3>Image appearance vocabulary</h3>
<p>Radiographs: opacity (white) and lucency (black). CT: hyperdense and hypodense. MRI: hyperintense and hypointense on each sequence. Ultrasound: hyperechoic and hypoechoic, anechoic (fluid), acoustic shadowing (stones).</p>
<h3>Radiation protection</h3>
<p>ALARA: as low as reasonably achievable. Justify each exam, optimise protocols (dose varies a lot between scanners and settings), shield where it helps, use non-ionising options (ultrasound, MRI) when equally good, especially in children and pregnancy. Effective dose (mSv) allows comparisons; background radiation is ~2–3 mSv per year.</p>
<h3>Contrast safety</h3>
<p>Iodinated contrast: allergic-like reactions (rare, mostly mild) and possible kidney effects in at-risk patients. Gadolinium: rare nephrogenic systemic fibrosis with older agents in severe kidney failure; deposition questions with linear agents.</p>
<h3>Workflow and informatics</h3>
<p>Images are stored as <b>DICOM</b> files in a PACS; requests and reports flow through the RIS/EHR. Reports state findings and an impression answering the clinical question. Incidental findings follow management guidelines. AI tools assist with triage (flagging bleeds or pneumothorax), detection (lung nodules, fractures, mammography), segmentation and measurements; they're validated on specific tasks and populations and can fail on data unlike their training.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>On a PA chest X-ray, the heart is 16 cm wide and the chest 30 cm. Interpretation?</p><details><summary>Show solution</summary><p>Ratio 0.53: suggests cardiomegaly.</p></details></div>
<div class="prob"><p>A pregnant woman with suspected appendicitis: first imaging test?</p><details><summary>Show solution</summary><p>Ultrasound, then MRI if inconclusive, avoiding ionising radiation.</p></details></div>
<div class="prob"><p>Why compare with prior images?</p><details><summary>Show solution</summary><p>A stable finding over years is likely benign; new or growing findings need action.</p></details></div>
</div>
''', ['d5-18'])

add('d5-20', 'Core', r'''
<p>Clinical laboratory methods are the techniques that turn patient samples into reliable results: immunoassays, chemistry analysers, microscopy, culture, flow cytometry and molecular tests. Knowing how they work and fail helps you trust (or question) a number.</p>
<h2>Core ideas</h2>
<h3>The total testing process</h3>
<p>Pre-analytical (ordering, patient preparation, collection, tube type, transport, labelling) → analytical (measurement, calibration, quality control) → post-analytical (reporting, interpretation, communication). Most errors occur pre- and post-analytically.</p>
<h3>Core methods</h3>
<ul><li><b>Spectrophotometry:</b> colour-producing reactions read by absorbance (Beer–Lambert); enzymatic assays for glucose, creatinine, cholesterol.</li>
<li><b>Ion-selective electrodes:</b> Na⁺, K⁺, Cl⁻; blood gas analysers measure pH, PCO₂, PO₂.</li>
<li><b>Immunoassays:</b> antibodies capture analytes (hormones, troponin, drugs, infection markers). Sandwich ELISA for large molecules; competitive formats for small ones. Interferences: heterophile antibodies, biotin supplements, the "hook effect" (very high concentrations giving falsely low results).</li>
<li><b>Mass spectrometry (LC-MS/MS):</b> steroids, vitamin D, drug levels, newborn screening; specific and multiplexed.</li>
<li><b>Haematology analysers:</b> impedance and flow-based cell counting; blood film microscopy.</li>
<li><b>Flow cytometry:</b> cells labelled with fluorescent antibodies counted by laser; leukaemia and lymphoma typing, CD4 counts.</li>
<li><b>Microbiology:</b> culture, Gram stain, MALDI-TOF identification, antimicrobial susceptibility testing.</li>
<li><b>Molecular diagnostics:</b> PCR and RT-PCR (pathogens, mutations), next-generation sequencing panels, digital PCR for rare variants and liquid biopsy.</li>
<li><b>Point-of-care tests:</b> glucose meters, lateral flow (pregnancy, COVID), portable blood gases: fast but often less precise.</li></ul>
<h3>Quality</h3>
<p>Internal quality control (control samples each run, Levey–Jennings charts and Westgard rules to detect drift and shifts), external quality assessment (proficiency testing between labs), method validation (accuracy, precision, linearity, limit of detection, interference), traceable calibration, and accreditation (ISO 15189).</p>
<h3>Analytical vs biological variation</h3>
<p>Every result has analytical imprecision (CV%) plus within-person biological variation. Together they set how big a change between two results must be to be meaningful.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A prolactin immunoassay reads normal in a patient with a huge pituitary tumour. What artefact might explain it?</p><details><summary>Show solution</summary><p>The hook effect: extreme concentrations saturate both antibodies; repeat on a diluted sample.</p></details></div>
<div class="prob"><p>A QC value falls more than 3 SD from its mean. What should the lab do?</p><details><summary>Show solution</summary><p>Reject the run (Westgard 1₃s rule), investigate, fix, rerun QC, and repeat affected patient samples.</p></details></div>
<div class="prob"><p>Why might biotin supplements distort thyroid tests?</p><details><summary>Show solution</summary><p>Many immunoassays use biotin–streptavidin capture; excess biotin interferes, giving falsely high or low results depending on format.</p></details></div>
</div>
''', ['d5-5', 'd3-21'])

add('d5-21', 'Core', r'''
<p>Evidence-based medicine (EBM) integrates the best research evidence with clinical expertise and patient values. It's the discipline of asking whether a treatment or test actually helps, how much, and for whom, rather than relying on tradition, mechanism or authority.</p>
<h2>Core ideas</h2>
<h3>The five steps</h3>
<ol><li><b>Ask</b> an answerable question in PICO format: Population, Intervention, Comparison, Outcome. ("In adults with type 2 diabetes (P), do SGLT2 inhibitors (I) compared with placebo (C) reduce hospitalisation for heart failure (O)?")</li>
<li><b>Acquire</b> evidence: guidelines, systematic reviews (Cochrane), databases (PubMed).</li>
<li><b>Appraise</b> it for validity, size of effect and applicability.</li>
<li><b>Apply</b> it with the patient's circumstances and preferences.</li>
<li><b>Assess</b> the outcome.</li></ol>
<h3>The hierarchy of evidence</h3>
<p>Roughly: systematic reviews and meta-analyses of randomised trials &gt; randomised controlled trials &gt; cohort studies &gt; case–control studies &gt; case series &gt; expert opinion and mechanistic reasoning. The <b>GRADE</b> system rates certainty (high to very low), downgrading for risk of bias, inconsistency, indirectness, imprecision and publication bias. Mechanistic plausibility has misled medicine before: antiarrhythmic drugs that suppressed abnormal beats after heart attacks increased deaths (CAST trial).</p>
<h3>Measures of effect</h3>
<p>If 10% of controls and 7.5% of treated patients have the outcome:</p>
<ul><li>Absolute risk reduction ARR = 2.5 percentage points.</li>
<li>Relative risk = 0.75; relative risk reduction = 25%.</li>
<li><b>Number needed to treat</b> NNT = 1/ARR = 40 patients to prevent one event.</li></ul>
<p>Relative effects sound bigger; absolute effects and NNT (and number needed to harm) are what patients need. The same relative reduction means very different absolute benefit for high- and low-risk patients.</p>
<h3>Surrogate vs patient-important outcomes</h3>
<p>Lowering a lab value (blood glucose, tumour size, arrhythmia counts) doesn't always improve survival or quality of life. Prefer hard outcomes; validate surrogates.</p>
<h3>Clinical guidelines and limits</h3>
<p>Guidelines synthesise evidence into recommendations but may be outdated, conflicted or based on populations unlike your patient (older, multimorbid, under-represented groups). Shared decision-making combines evidence with what matters to the person.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A drug reduces stroke risk from 4% to 3% over 5 years. RRR, ARR and NNT?</p><details><summary>Show solution</summary><p>RRR 25%, ARR 1 percentage point, NNT 100 over 5 years.</p></details></div>
<div class="prob"><p>Write a PICO question about exercise and depression.</p><details><summary>Show solution</summary><p>In adults with mild-to-moderate depression (P), does supervised aerobic exercise (I) compared with usual care (C) reduce depressive symptom scores at 12 weeks (O)?</p></details></div>
<div class="prob"><p>Why might a meta-analysis overestimate a treatment effect?</p><details><summary>Show solution</summary><p>Publication bias: small negative studies go unpublished; also included studies may be biased.</p></details></div>
</div>
''', ['d1-27'])

add('d5-22', 'Core', r'''
<p>Clinical research uses specific designs and statistical methods to answer questions about diagnosis, prognosis, causes and treatments in people. Knowing them lets you design studies, read papers critically and avoid the classic traps.</p>
<h2>Core ideas</h2>
<h3>Study designs</h3>
<table><tr><th>Design</th><th>Strengths</th><th>Weaknesses</th></tr>
<tr><td>Randomised controlled trial</td><td>randomisation balances known and unknown confounders: causal</td><td>expensive, selected populations, ethics limits</td></tr>
<tr><td>Cohort (prospective/retrospective)</td><td>incidence, multiple outcomes, temporal order</td><td>confounding, loss to follow-up</td></tr>
<tr><td>Case–control</td><td>efficient for rare diseases (odds ratios)</td><td>recall and selection bias</td></tr>
<tr><td>Cross-sectional</td><td>prevalence, quick</td><td>no temporal order</td></tr>
<tr><td>Case series / reports</td><td>new signals</td><td>no comparison</td></tr></table>
<p>Trial features: allocation concealment, blinding (participants, clinicians, outcome assessors), pre-registered primary outcome, <b>intention-to-treat analysis</b> (analyse as randomised, preserving balance), adequate follow-up. Variants: cluster, crossover, non-inferiority, adaptive, platform trials (RECOVERY in COVID-19).</p>
<h3>Bias and confounding</h3>
<p>Selection bias, information (measurement) bias, confounding (a third factor related to both exposure and outcome), confounding by indication (sicker patients get the drug), immortal time bias, reverse causation. Observational methods to reduce confounding: multivariable adjustment, propensity scores, instrumental variables (Mendelian randomisation uses genetic variants), target-trial emulation.</p>
<h3>Key biostatistics</h3>
<ul><li><b>Risk, odds, rate</b>; relative risk, odds ratio (approximates RR when outcomes are rare), hazard ratio.</li>
<li><b>Survival analysis:</b> Kaplan–Meier curves handle censoring (patients followed for different times); log-rank test; Cox proportional hazards regression.</li>
<li><b>Logistic regression</b> for binary outcomes; linear and mixed models for repeated measures.</li>
<li><b>Sample size</b> from effect size, variability, α and power (typically 80–90%).</li>
<li>Multiplicity, subgroup analyses (exploratory, often spurious), missing data handling (multiple imputation).</li></ul>
<h3>Reporting standards</h3>
<p>CONSORT (trials), STROBE (observational), PRISMA (systematic reviews), STARD (diagnostic), TRIPOD (prediction models, including AI). Trial registration (ClinicalTrials.gov, EU CTR) combats selective reporting.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>An observational study finds hormone therapy users have fewer heart attacks; RCTs later found no benefit. Likely explanation?</p><details><summary>Show solution</summary><p>Confounding ("healthy user" effect): women choosing therapy were healthier and wealthier.</p></details></div>
<div class="prob"><p>Why analyse by intention to treat?</p><details><summary>Show solution</summary><p>Excluding non-adherent patients breaks randomisation; those who stop treatment differ systematically.</p></details></div>
<div class="prob"><p>In a case–control study, 40/100 cases and 20/100 controls were exposed. Odds ratio?</p><details><summary>Show solution</summary><p>$(40/60)/(20/80)=2.67$.</p></details></div>
</div>
''', ['d5-21', 'd1-28'])

add('d5-23', 'Core', r'''
<p>No test is perfect. Diagnostic accuracy statistics describe how often a test is right, and Bayesian reasoning turns them into the probability a particular patient has the disease. These ideas apply equally to lab tests, imaging and AI classifiers.</p>
<h2>Core ideas</h2>
<h3>The 2×2 table</h3>
<table><tr><th></th><th>Disease present</th><th>Disease absent</th></tr>
<tr><td>Test positive</td><td>TP</td><td>FP</td></tr><tr><td>Test negative</td><td>FN</td><td>TN</td></tr></table>
<ul><li><b>Sensitivity</b> = TP/(TP+FN): fraction of diseased detected. A highly sensitive test, when negative, rules out ("SnNout").</li>
<li><b>Specificity</b> = TN/(TN+FP): fraction of healthy correctly negative. Highly specific, when positive, rules in ("SpPin").</li>
<li><b>Positive predictive value</b> = TP/(TP+FP), <b>negative predictive value</b> = TN/(TN+FN): depend strongly on prevalence.</li>
<li><b>Likelihood ratios:</b> LR+ = sens/(1−spec), LR− = (1−sens)/spec. Post-test odds = pre-test odds × LR. LR+ &gt; 10 or LR− &lt; 0.1 are strong.</li></ul>
<h3>Thresholds and ROC curves</h3>
<p>Most tests give a continuous value; the cut-off trades sensitivity against specificity. The ROC curve plots sensitivity vs 1 − specificity across all thresholds; the area under it (AUC) summarises discrimination (0.5 = coin flip, 1 = perfect).</p>
<div class="viz" data-viz="roc"></div>
<p>Choose the threshold by the consequences: screening for a dangerous, treatable disease favours sensitivity; a test triggering risky surgery favours specificity.</p>
<h3>Validation</h3>
<p>Accuracy must be measured against a good reference standard in patients like those who'll be tested (spectrum bias: testing obvious cases against healthy volunteers inflates accuracy). Watch for verification bias, incorporation bias, and overfitting in model development. External validation in new sites, <b>calibration</b> (do predicted probabilities match observed rates?) and clinical utility (does using the test improve outcomes? decision curve analysis) matter as much as AUC. Report with STARD or TRIPOD.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Sensitivity 90%, specificity 80%, prevalence 10%. PPV and NPV?</p><details><summary>Show solution</summary><p>Per 1000: TP 90, FN 10, FP 180, TN 720. PPV = 90/270 = 33%; NPV = 720/730 = 98.6%.</p></details></div>
<div class="prob"><p>LR+ for that test? Pre-test probability 30%: post-test probability after a positive?</p><details><summary>Show solution</summary><p>LR+ = 0.9/0.2 = 4.5. Pre-test odds 0.43 × 4.5 = 1.93 → 66%.</p></details></div>
<div class="prob"><p>An AI model has AUC 0.92 in the developing hospital but its predicted 30% risks correspond to 60% observed elsewhere. What's the problem?</p><details><summary>Show solution</summary><p>Poor calibration on external data (it may still discriminate); it needs recalibration and local validation.</p></details></div>
</div>
''', ['d1-24', 'd5-22'])

add('d5-24', 'Core', r'''
<p>Medicine handles people at their most vulnerable and data at its most sensitive. Medical ethics provides principles for decisions about care, research and technology; privacy law governs health data. Anyone building health tools or doing biomedical research must work within both.</p>
<h2>Core ideas</h2>
<h3>Four principles</h3>
<ul><li><b>Autonomy:</b> respect people's informed, voluntary decisions, including refusal.</li>
<li><b>Beneficence:</b> act in the patient's best interest.</li>
<li><b>Non-maleficence:</b> avoid harm, weighing risks against benefits.</li>
<li><b>Justice:</b> fair distribution of benefits, risks and resources.</li></ul>
<p>They often conflict; ethical reasoning means weighing them in context, alongside duties of honesty and confidentiality.</p>
<h3>Informed consent</h3>
<p>Valid consent needs capacity (understand, retain, weigh, communicate), adequate information (nature, purpose, risks, benefits, alternatives, including doing nothing), and voluntariness. For people lacking capacity, decisions follow best interests or advance directives under the law. Children's assent matters alongside parental consent.</p>
<h3>Research ethics</h3>
<p>Shaped by abuses (Nazi experiments → Nuremberg Code; Tuskegee syphilis study → Belmont Report). The Declaration of Helsinki and Good Clinical Practice require ethics committee review, informed consent, favourable risk–benefit balance, protection of vulnerable groups, and equipoise (genuine uncertainty about which arm is better) in trials.</p>
<h3>Privacy and data protection</h3>
<p>Confidentiality is a professional duty with limited exceptions (serious risk to others, legal requirements). Law: <b>GDPR</b> in the EU treats health and genetic data as special categories requiring a lawful basis and extra safeguards; the European Health Data Space regulation sets rules for secondary use; <b>HIPAA</b> in the US. Principles: data minimisation, purpose limitation, security, access controls, audit trails.</p>
<p><b>De-identification is hard:</b> removing names isn't enough; combinations of age, postcode and dates can re-identify people, and genomes are inherently identifying (and reveal information about relatives). Techniques: pseudonymisation, aggregation, k-anonymity, differential privacy, federated analysis (bringing code to data), trusted research environments.</p>
<h3>Ethics of health technology and AI</h3>
<p>Bias (models trained on unrepresentative data perform worse for some groups; pulse oximeters overestimate oxygen in darker skin), transparency, accountability when tools err, consent for data reuse, and avoiding automation that erodes clinical judgement.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A competent adult refuses a blood transfusion for religious reasons. What should the team do?</p><details><summary>Show solution</summary><p>Respect the informed refusal (autonomy), ensure understanding, document, and offer alternatives (e.g. cell salvage, iron).</p></details></div>
<div class="prob"><p>A dataset has names removed but keeps date of birth, sex and full postcode. Is it anonymous?</p><details><summary>Show solution</summary><p>No: that combination can uniquely identify most people. It's at best pseudonymised personal data.</p></details></div>
<div class="prob"><p>What is clinical equipoise?</p><details><summary>Show solution</summary><p>Genuine uncertainty in the expert community about which treatment is better, which makes randomising patients ethical.</p></details></div>
</div>
''')

add('d5-25', 'Advanced', r'''
<p>Clinical decision support (CDS) systems give clinicians patient-specific information at the point of care: drug interaction alerts, risk scores, guideline reminders, diagnostic suggestions and, increasingly, machine-learning predictions and large language models. They can improve care, but many fail or cause harm in predictable ways.</p>
<h2>Core ideas</h2>
<h3>Types</h3>
<ul><li><b>Knowledge-based:</b> rules and guidelines (if creatinine clearance &lt; 30, warn about this drug's dose).</li>
<li><b>Scores:</b> validated calculators (CHA₂DS₂-VASc, Wells, NEWS2 for deterioration).</li>
<li><b>Predictive models:</b> ML on EHR data (sepsis, readmission, deterioration), image AI.</li>
<li><b>Generative AI:</b> summarising notes, drafting letters, answering questions; useful, but prone to fluent errors.</li></ul>
<h3>Why CDS often fails</h3>
<ul><li><b>Alert fatigue:</b> too many low-value alerts get overridden (often over 90%), including the important ones.</li>
<li><b>Poor workflow fit:</b> advice at the wrong time, to the wrong person, in the wrong place.</li>
<li><b>Dataset shift:</b> performance drops when practice, populations or coding change. A widely deployed sepsis model performed much worse in external validation than advertised.</li>
<li><b>Label leakage and shortcut learning:</b> models learn clinicians' actions (an ordered lactate test predicts sepsis because doctors already suspected it) or artefacts (scanner type, hospital markers on images).</li>
<li><b>Bias:</b> unequal performance across groups; proxies that encode inequity (using healthcare costs as a proxy for need underestimated illness in Black patients).</li>
<li><b>Automation bias:</b> people over-trust confident systems and stop checking; or under-trust after errors.</li>
<li><b>Calibration drift</b> and unclear accountability.</li></ul>
<h3>Doing it well</h3>
<p>Define the decision and the action it should change; involve clinicians in design (the "five rights": right information, person, format, channel, time). Validate externally and prospectively, check calibration and subgroup performance, run silent-mode pilots, then evaluate impact on outcomes (ideally randomised). Monitor after deployment and plan updates. Present uncertainty and reasons, keep humans in the loop for consequential decisions. Regulation: software as a medical device (EU MDR, FDA), plus the EU AI Act classifying most medical AI as high-risk.</p>
<h3>Large language models in the clinic</h3>
<p>Can pass exam questions yet hallucinate references, miss rare but critical facts, and be swayed by how a question is phrased. Safe use: grounding in verified sources, clear scope, human review, auditability, privacy-preserving deployment, and evaluation on real tasks rather than exam benchmarks.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A drug interaction module fires 200 alerts a day and clinicians override 95%. What's the risk and the fix?</p><details><summary>Show solution</summary><p>Alert fatigue causing critical alerts to be ignored. Tier alerts by severity, remove low-value ones, make high-severity ones interruptive and actionable.</p></details></div>
<div class="prob"><p>A chest X-ray model detects pneumothorax mostly by spotting chest drains. Name the problem.</p><details><summary>Show solution</summary><p>Shortcut learning (spurious correlation): it detects treated cases, not untreated ones where it's needed.</p></details></div>
<div class="prob"><p>Why run a new prediction model in "silent mode" first?</p><details><summary>Show solution</summary><p>To measure real-world performance and alert burden on live data without affecting patient care.</p></details></div>
</div>
''', ['d5-23', 'd5-24'])
