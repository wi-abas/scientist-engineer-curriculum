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

