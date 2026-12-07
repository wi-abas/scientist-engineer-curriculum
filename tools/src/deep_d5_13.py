L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-13', 'Advanced', r'''
<p>Two patients have lung cancers that look identical under the microscope. One is given a tablet that targets a specific mutated protein and her tumours shrink dramatically within weeks; the other receives the same tablet and nothing happens at all. The difference is not the appearance of the cells but a single genetic change present in one tumour and absent in the other. Fifty years ago cancer treatment was chosen almost entirely by where the tumour was and how far it had spread. Today it depends also on what the tumour's molecules look like, and the central practical question has become: for <i>this</i> patient's cancer, which treatment offers the best balance of benefit and harm? <b>Oncology</b> is the clinical discipline of cancer: diagnosis, staging, treatment and life after treatment. It builds on cancer biology but adds the practical problems of classification, treatment choice and measuring outcomes honestly.</p>

<h2>Core ideas</h2>

<h3>1. Diagnosis: three layers of information</h3>
<p>Cancer is suspected from symptoms, from a screening test, or incidentally on a scan done for another reason, and confirmed by a <b>biopsy</b>. The tissue then yields three layers of information, each answering a different question. <b>Histology</b> gives the cell type and the <b>grade</b>, how abnormal the cells look, which reflects how aggressively they behave. <b>Immunohistochemistry</b> detects particular proteins, confirming the subtype and revealing targets such as hormone receptors, HER2 or PD-L1. <b>Molecular testing</b> sequences the tumour for alterations that predict response to particular drugs: EGFR and ALK in lung cancer, BRAF in melanoma, or defects in DNA mismatch repair, which make a tumour unusually responsive to immunotherapy. Imaging (CT, MRI, PET) then shows how far the disease has spread.</p>

<h3>2. Staging: why TNM predicts so much</h3>
<p>The <b>TNM</b> system records three things, as the figure below shows: <b>T</b>, the size or local extent of the primary tumour; <b>N</b>, whether and how extensively lymph nodes are involved; <b>M</b>, whether there are distant <b>metastases</b>. These combine into stages I to IV.</p>
<p>Why do these three numbers carry so much information? Because they are proxies for how much the tumour has already demonstrated about its ability to spread. A tumour confined to its tissue of origin can usually be removed completely and cured. Once cells have reached lymph nodes, they have proved they can invade vessels and survive travel, so cells have probably also escaped to places nobody can see, which is why local treatment alone is often not enough. Stage IV, with established distant deposits, means the disease is systemic. So staging decides whether the aim is cure by local treatment, cure by local plus systemic treatment, or control of a disease that cannot be removed. Blood cancers, systemic from the start, use different staging systems.</p>

<h3>3. The treatment modalities and how they combine</h3>
<ul>
<li><b>Surgery</b> cures many localised solid tumours by removing the tumour with a margin of normal tissue.</li>
<li><b>Radiotherapy</b> damages DNA in a defined volume, as external beams (shaped by techniques such as IMRT, stereotactic radiotherapy or proton beams) or from implanted sources (brachytherapy). It is given in many small daily <b>fractions</b> rather than one large dose, because normal tissues repair sublethal damage between fractions better than tumours do.</li>
<li><b>Systemic therapy</b> reaches cells anywhere: chemotherapy; hormone therapy for cancers that depend on hormones (blocking oestrogen in breast cancer, or androgens in prostate cancer); targeted therapy against a specific molecular change; immunotherapy; antibody–drug conjugates, which use an antibody to carry a toxic payload to tumour cells; and cell therapies such as CAR-T.</li>
</ul>
<p>Treatment has an <b>intent</b>, and the words describe where systemic therapy sits relative to local treatment. <b>Neoadjuvant</b> therapy comes before surgery, to shrink the tumour and reveal whether it responds. <b>Adjuvant</b> therapy follows surgery to kill <b>micrometastases</b>, deposits too small to detect, which is why patients whose tumours were apparently removed completely are still offered chemotherapy. <b>Palliative</b> treatment prolongs life and controls symptoms when cure is impossible. Decisions are made by multidisciplinary tumour boards, because no single specialty sees the whole picture.</p>

<h3>4. Measuring benefit honestly</h3>
<p><b>Overall survival</b> is the standard that matters most. <b>Progression-free survival</b>, the time until the cancer grows or the patient dies, is used because it is reached sooner and needs fewer patients, but a drug can delay growth on scans without extending life. <b>Response rate</b> counts tumours that shrink by defined amounts (the RECIST criteria), and quality of life is measured with questionnaires.</p>
<p>Trials report relative effects as <b>hazard ratios</b>: a hazard ratio of 0.75 means that at any moment a treated patient's risk of the event is three-quarters that of a control patient. Relative effects alone can mislead, because the absolute gain depends on the baseline risk, so a large relative improvement in a good-prognosis group may be a small gain in months or percentage points. Five-year survival varies enormously, above 90% for early breast and prostate cancer and below 15% for pancreatic cancer, reflecting both biology and how early each is detected.</p>

<h3>5. Screening and its two-sided ledger</h3>
<p>Screening tests people without symptoms, and the programmes with the best evidence are cervical (HPV testing), colorectal (stool tests and colonoscopy), breast (mammography) and lung (low-dose CT in heavy smokers). Screening has real harms, and the most important is <b>overdiagnosis</b>: detecting cancers that would never have caused symptoms or death in that person's lifetime, either because they grow extremely slowly or because the person dies of something else first. Overdiagnosed patients are treated unnecessarily and can only be harmed. Two statistical traps also flatter screening: <b>lead-time bias</b>, where survival measured from diagnosis is longer simply because diagnosis came earlier, and <b>length bias</b>, where slow-growing cancers are likelier to be caught by a periodic test. Only randomised trials measuring deaths show whether screening truly helps. Prevention is more effective still: tobacco control (the largest single avoidable cause), HPV and hepatitis B vaccination, less alcohol, sun protection, and a healthy weight.</p>

<h3>6. Toxicity and supportive care</h3>
<p>Each treatment's side effects follow from its mechanism. Chemotherapy harms rapidly dividing normal tissues: hair follicles, the gut lining and the bone marrow. The most dangerous is <b>febrile neutropenia</b>, a fever when neutrophil counts are low, typically 7 to 14 days after a cycle: without neutrophils an infection can reach sepsis within hours, so it is an emergency. Immunotherapy instead inflames normal organs, because the brakes it releases also restrain self-reactive immune cells. Palliative care given alongside active treatment improves quality of life and in some trials was associated with longer survival.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: translating a hazard ratio</b>
<p>A trial reports a hazard ratio for death of 0.75, with 5-year survival rising from 60% to 68%. What does each number tell a patient?</p>
<p>The hazard ratio says the instantaneous risk of dying is 25% lower on treatment. The survival figures give the absolute benefit: 8 more people alive at 5 years per 100 treated, so about 12 patients must be treated for one extra survivor at that point. The second framing is what patients weigh against side effects.</p></div>
<div class="ex"><b>Example 2: why adjuvant therapy makes sense</b>
<p>After complete surgery for a stage II cancer, about 30% of patients relapse. Chemotherapy cuts relapse by a quarter in relative terms. What happens per 100 patients?</p>
<p>Relapses fall from 30 to about 22, so roughly 8 per 100 are spared. But 70 would never have relapsed and take the toxicity for nothing, and those who relapse anyway gain nothing either. Adjuvant treatment is unavoidably given to many to help a few, which is why predicting relapse risk better matters so much.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Treating longer survival from diagnosis as proof that screening works.</b> Lead-time bias produces exactly that without a single life saved.</li>
<li><b>Reading a hazard ratio as an absolute benefit.</b> Ask what it means in months or percentage points.</li>
<li><b>Assuming tumour shrinkage means longer life.</b> Response and progression-free survival do not always translate.</li>
<li><b>Dismissing fever after chemotherapy as minor.</b> It may be neutropenic sepsis and needs urgent treatment.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does lymph node involvement change treatment, not just prognosis?</li>
<li>Why is radiotherapy given in fractions?</li>
<li>What is overdiagnosis, and why can an overdiagnosed patient not benefit?</li>
<li>Why do histology, immunohistochemistry and sequencing each add something?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A trial reports a hazard ratio of 0.75 for death. What does that mean?</p><details><summary>Show solution</summary><p>At any given time, patients on the new treatment had a 25% lower instantaneous risk of dying than controls (assuming the ratio is constant over time). The absolute benefit depends on the baseline risk.</p></details></div>
<div class="prob"><p>Why does a patient on chemotherapy with a fever need urgent assessment?</p><details><summary>Show solution</summary><p>Possible febrile neutropenia: without neutrophils, infection can progress to sepsis within hours, so immediate antibiotics are needed.</p></details></div>
<div class="prob"><p>What is overdiagnosis in screening?</p><details><summary>Show solution</summary><p>Detecting cancers that would never have caused symptoms or death, so the person receives treatment with no possible benefit.</p></details></div>
<div class="prob"><p>Two lung cancers look identical histologically, but one responds to an EGFR inhibitor and the other does not. Explain.</p><details><summary>Show solution</summary><p>Targeted drugs work only where the tumour depends on the targeted alteration. One tumour carries an activating EGFR mutation and depends on that signalling; the other does not, so blocking EGFR changes nothing.</p></details></div>
<div class="prob"><p>Why is neoadjuvant chemotherapy sometimes preferred to giving the same drugs after surgery?</p><details><summary>Show solution</summary><p>It can shrink the tumour so that less tissue must be removed, and the response gives direct information about whether this cancer is sensitive to those drugs, which guides later treatment.</p></details></div>
<div class="prob"><p>A screening programme increases 5-year survival from 40% to 70% but the number of deaths from that cancer in the population is unchanged. What is happening?</p><details><summary>Show solution</summary><p>Lead-time bias (diagnosis is earlier, so survival measured from diagnosis is longer) plus overdiagnosis and length bias (slow-growing cancers are preferentially found). Mortality in the whole population, not survival from diagnosis, is the honest measure.</p></details></div>
</div>
''', ['d4-33', 'd5-4'])
