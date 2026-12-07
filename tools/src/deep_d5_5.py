L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-5', 'Core', r'''
<p>A laboratory phones a doctor: a patient's blood potassium is 7.0 millimoles per litre (mmol/L). The normal range is about 3.5 to 5.0, and a level of 7 can stop the heart. Yet the patient is sitting up, chatting and feels fine, and an ECG of the heart's rhythm looks normal. Who is right, the lab or the patient? Most likely the patient. The blood sample was difficult to draw through a narrow needle and some red cells burst, spilling their potassium, which is about 25 times more concentrated inside cells than in plasma, into the sample. The analyser measured the tube correctly, but the tube no longer represented the patient. <b>Clinical biochemistry</b> (also called chemical pathology) measures chemicals in blood, urine and other fluids to diagnose and monitor disease. Most medical decisions involve its results, so it matters to know what each test physically reflects, how it can mislead, and how to read numbers that come with natural variation.</p>

<h2>Core ideas</h2>

<h3>1. Why a chemical in blood tells you about an organ</h3>
<p>A blood test is useful when the level of a substance depends on one organ's job. Three mechanisms cover most tests. Some substances are <b>cleared</b> by an organ, so they build up when it fails (creatinine and the kidney). Some are <b>leaked</b> from inside cells when those cells are damaged (liver enzymes, cardiac troponin). Some are <b>made</b> by an organ, so they fall when it fails (albumin and clotting factors from the liver) or rise when it is overactive (hormones). Knowing which mechanism a test uses tells you what it can and cannot show.</p>
<table><tr><th>Panel</th><th>Tests</th><th>What they reflect</th></tr>
<tr><td>Electrolytes</td><td>Na⁺, K⁺, Cl⁻, HCO₃⁻ (bicarbonate)</td><td>water balance, acid–base, kidney and adrenal function</td></tr>
<tr><td>Kidney</td><td>creatinine, urea, eGFR, urine albumin</td><td>filtration; creatinine also depends on muscle mass</td></tr>
<tr><td>Liver</td><td>ALT, AST (liver-cell damage); ALP, GGT (bile ducts); bilirubin; albumin, INR (synthetic function)</td><td>pattern of injury versus remaining function</td></tr>
<tr><td>Heart</td><td>high-sensitivity troponin, BNP</td><td>heart-muscle injury; heart failure (stretched heart)</td></tr>
<tr><td>Glucose</td><td>fasting glucose, HbA1c</td><td>diabetes diagnosis and long-term control</td></tr>
<tr><td>Lipids</td><td>LDL and HDL cholesterol, triglycerides</td><td>cardiovascular risk</td></tr>
<tr><td>Bone</td><td>calcium, phosphate, PTH, vitamin D</td><td>calcium balance</td></tr>
<tr><td>Endocrine</td><td>TSH, free T₄, cortisol</td><td>gland function</td></tr>
<tr><td>Inflammation</td><td>CRP, procalcitonin</td><td>inflammation; bacterial infection</td></tr></table>

<h3>2. Creatinine: a clearance marker derived from a balance</h3>
<p><b>Creatinine</b> is a waste product of creatine, a molecule muscles use to store energy. A person makes it at a nearly constant rate set by their muscle mass, and the kidneys remove it almost entirely by filtration. At steady state, what goes in must come out:</p>
$$\text{production}=\text{GFR}\times[\text{creatinine}]\quad\Rightarrow\quad[\text{creatinine}]=\frac{\text{production}}{\text{GFR}},$$
<p>where GFR, the <b>glomerular filtration rate</b>, is the volume of plasma the kidneys filter per unit time. Put in numbers: a 70 kg man makes about 13 mmol (1.5 g) of creatinine a day, and a GFR of 125 mL/min is 180 L/day, so the steady level is about $13{,}000\ \mu\text{mol}/180\ \text{L}\approx72\ \mu$mol/L, right in the normal range.</p>
<p>The formula has two important consequences. First, creatinine is inversely proportional to GFR, so the curve is a hyperbola: halving GFR from 120 to 60 mL/min only raises creatinine from about 70 to 140, still close to the upper limit of normal for some people, while halving again from 30 to 15 doubles it from 280 to 560. Early kidney damage hides in a nearly normal creatinine. Second, creatinine depends on muscle mass: a frail elderly woman with little muscle can have a "normal" creatinine with seriously reduced kidney function. That is why labs report an <b>eGFR</b> (estimated GFR), calculated from creatinine with age and sex to correct roughly for typical muscle mass. Also, the level takes a day or more to rise after the kidneys suddenly fail, because it has to accumulate.</p>

<h3>3. Leak markers and patterns: the liver and heart</h3>
<p><b>ALT</b> and <b>AST</b> are enzymes inside liver cells (AST is also in muscle). When liver cells are damaged, their membranes leak and the enzymes appear in blood, so these tests measure <i>injury</i>, not function. <b>ALP</b> and <b>GGT</b> are made in larger amounts by cells lining bile ducts when bile flow is blocked (<b>cholestasis</b>). <b>Bilirubin</b>, the yellow breakdown product of haemoglobin, builds up when the liver cannot process it or bile cannot drain, causing jaundice. <b>Albumin</b> and the clotting test <b>INR</b> reflect what the liver still makes, so they show <i>function</i>.</p>
<p>The pattern is more informative than any single number. ALT in the thousands with only mildly raised ALP suggests acute injury to liver cells, for example viral hepatitis, paracetamol (acetaminophen) poisoning or loss of blood supply. Raised ALP and GGT with high bilirubin suggests a blocked bile duct, for example by a gallstone. A patient with advanced cirrhosis may have nearly normal ALT, because few working cells are left to leak, but low albumin and a prolonged INR. Similarly, <b>troponin</b> is a protein of the contraction machinery found only in heart muscle; when heart cells die in a heart attack it leaks into blood, so a rising troponin is a specific sign of heart muscle injury.</p>

<h3>4. HbA1c: a built-in averaging device</h3>
<p>Glucose in blood reacts slowly and spontaneously with haemoglobin inside red cells, attaching to it permanently. The fraction of haemoglobin with glucose attached, <b>HbA1c</b>, therefore grows at a rate proportional to the average glucose level. A red cell lives about 120 days, so the blood at any moment contains cells of all ages up to four months, and HbA1c reflects glucose averaged over roughly the past two to three months, weighted toward recent weeks. That makes it ideal for long-term control and diagnosis (48 mmol/mol, or 6.5%, is the usual diabetes threshold), but it misleads whenever red-cell lifespan is abnormal: after blood loss or in haemolysis, cells are younger than usual and HbA1c reads falsely low.</p>

<h3>5. Acid–base and the anion gap</h3>
<p>Blood must stay electrically neutral, so the positive charges (mostly Na⁺) equal the negative ones. Labs measure the main ones; the <b>anion gap</b> is the difference</p>
$$\text{anion gap}=[\text{Na}^+]-([\text{Cl}^-]+[\text{HCO}_3^-]),$$
<p>normally about 8 to 12 mmol/L, made up of unmeasured negative ions such as albumin and phosphate. Bicarbonate is the main buffer: when an acid is added, it neutralises the H⁺ and is used up. If the acid's negative partner is an unmeasured ion (ketones in uncontrolled diabetes, lactate in shock, or toxic alcohols), bicarbonate falls but chloride does not rise, so the gap widens. If the bicarbonate is lost directly, for example in severe diarrhoea, the kidney retains chloride instead and the gap stays normal. A simple subtraction thus divides acid problems into two groups with different causes.</p>

<h3>6. Most errors happen before the analyser</h3>
<p>Modern analysers are very accurate; most lab errors are <b>pre-analytical</b>, happening while the sample is collected, transported or labelled. Burst red cells (<b>haemolysis</b>) release potassium. The arithmetic shows why a little haemolysis matters: red cells contain about 100 mmol/L K⁺ versus about 4 in plasma. A litre of blood holds roughly 0.45 L of cells and 0.55 L of plasma; if just 1% of the cells burst, 4.5 mL of cell fluid releases 0.45 mmol of K⁺ into 0.55 L, raising plasma K⁺ by about 0.8 mmol/L. Samples left unspun for hours or chilled also leak potassium. The wrong tube matters: a purple-top tube contains EDTA, which grabs calcium and, if it contaminates another sample, gives falsely low calcium and high potassium (it is made as a potassium salt). Blood drawn from the arm with an intravenous drip is diluted by the drip, giving odd results such as very high glucose. Mislabelled samples give another patient's results. The rule: a result that does not fit the patient should be repeated before acting on it, unless it might be real and dangerous, in which case it is acted on and repeated at once.</p>

<h3>7. Reading numbers: reference intervals and real changes</h3>
<p>A <b>reference interval</b> ("normal range") is usually the central 95% of values in healthy people. By definition, 5% of healthy people fall outside it for each test. Order 20 independent tests on a healthy person and the chance that all are "normal" is $0.95^{20}\approx0.36$: most healthy people will have at least one flagged result. "Abnormal" means "unusual", not "diseased". Separately, <b>critical values</b>, such as potassium above about 6.5 mmol/L, trigger an immediate phone call.</p>
<p>When a test is repeated, how big must a change be to be real? Two sources of noise add up: <b>analytical variation</b> (the method's imprecision, coefficient of variation CVa) and <b>biological variation</b> (the person's own day-to-day fluctuation, CVi). The <b>reference change value</b> at 95% confidence is</p>
$$\text{RCV}=\sqrt2\times1.96\times\sqrt{CV_a^2+CV_i^2}.$$
<p>The $\sqrt2$ appears because both results carry noise; the variances add. For creatinine, with CVa about 3% and CVi about 5%, RCV is $2.77\times5.8\approx16\%$: a rise from 80 to 88 µmol/L (10%) may be noise, while 80 to 100 (25%) is probably real. Heart attack protocols use the same idea, looking for a significant <i>rise</i> in troponin over 1 to 3 hours rather than a single value.</p>
<p>Finally, units. Many countries report in SI units (mmol/L), others in mass units (mg/dL). To convert glucose from mg/dL to mmol/L, multiply by 10 to get mg/L and divide by glucose's molar mass, 180 g/mol: overall, divide by 18. For creatinine (molar mass 113), µmol/L divided by 88.4 gives mg/dL. Mixing units is a real source of error, especially when data from different countries are combined.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: creatinine and filtration</b>
<p>A patient's creatinine rises over months from 80 to 240 µmol/L with stable muscle mass. Estimate the change in GFR.</p>
<p>At steady state creatinine is inversely proportional to GFR, so GFR has fallen to $80/240=1/3$ of its earlier value, for example from 105 to about 35 mL/min.</p></div>
<div class="ex"><b>Example 2: the anion gap</b>
<p>A young person with type 1 diabetes is unwell: Na⁺ 136, Cl⁻ 98, HCO₃⁻ 8 mmol/L. Calculate the anion gap and interpret.</p>
<p>$136-(98+8)=30$ mmol/L, far above 8 to 12. Bicarbonate has been used up by an acid whose anion is unmeasured; with diabetes, ketones are the obvious suspect: diabetic ketoacidosis.</p></div>
<div class="ex"><b>Example 3: is the change real?</b>
<p>A test has CVa 2% and CVi 6%. A value goes from 50 to 56. Significant?</p>
<p>RCV $=2.77\times\sqrt{4+36}=2.77\times6.3\approx17.5\%$. The change is 12%, within the noise, so it should not be treated as a real change.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Acting on a single implausible result</b> without considering haemolysis, delayed processing, contamination or mislabelling.</li>
<li><b>Reading creatinine without muscle mass.</b> A "normal" creatinine can hide poor kidney function in a small, frail person.</li>
<li><b>Treating liver enzymes as liver function.</b> ALT measures injury; albumin and INR measure function.</li>
<li><b>Equating "outside the reference range" with disease.</b> One healthy person in twenty is outside each range.</li>
<li><b>Mixing mg/dL and mmol/L</b>, especially in pooled data.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Derive why creatinine doubles when GFR halves.</li>
<li>Why is a small amount of haemolysis enough to raise potassium noticeably?</li>
<li>Why does HbA1c reflect roughly three months of glucose?</li>
<li>What makes the anion gap widen in ketoacidosis but not in diarrhoea?</li>
<li>Why does the reference change value include a factor of $\sqrt2$?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>K⁺ 6.8 mmol/L in a well patient with a haemolysed sample. Next step?</p><details><summary>Show solution</summary><p>Suspect artefactual hyperkalaemia from haemolysis and repeat urgently with a careful draw, checking an ECG if there is any doubt.</p></details></div>
<div class="prob"><p>Convert a glucose of 126 mg/dL to mmol/L.</p><details><summary>Show solution</summary><p>$126/18=7.0$ mmol/L (the fasting diabetes threshold).</p></details></div>
<div class="prob"><p>ALT 1800 U/L, ALP mildly raised. What pattern is this?</p><details><summary>Show solution</summary><p>Hepatocellular: acute liver-cell injury (for example viral hepatitis, paracetamol toxicity or loss of blood supply).</p></details></div>
<div class="prob"><p>Convert a creatinine of 1.5 mg/dL to µmol/L.</p><details><summary>Show solution</summary><p>$1.5\times88.4\approx133$ µmol/L.</p></details></div>
<div class="prob"><p>A bodybuilder has creatinine slightly above the reference range but otherwise healthy kidneys. Why?</p><details><summary>Show solution</summary><p>Creatinine production scales with muscle mass (and creatine supplements). Higher production at a normal GFR gives a higher steady level.</p></details></div>
<div class="prob"><p>A patient has bled heavily and received transfusions; their HbA1c is unexpectedly low. Why might it mislead?</p><details><summary>Show solution</summary><p>Lost cells were replaced by young or transfused red cells that have had little time to glycate, so HbA1c no longer reflects the patient's average glucose.</p></details></div>
<div class="prob"><p>Na⁺ 140, Cl⁻ 115, HCO₃⁻ 14. Calculate the anion gap and suggest a type of cause.</p><details><summary>Show solution</summary><p>$140-129=11$: normal gap with low bicarbonate, so bicarbonate has been lost (for example diarrhoea) with chloride retained, rather than an unmeasured acid added.</p></details></div>
<div class="prob"><p>A healthy person has 10 independent tests, each with a 95% reference interval. What is the chance at least one is flagged?</p><details><summary>Show solution</summary><p>$1-0.95^{10}\approx0.40$, about 40%.</p></details></div>
</div>
''', ['d5-3', 'd3-21'])
