L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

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

