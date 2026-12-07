L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-3', 'Core', r'''
<p>A young man is brought in after a car crash. His blood pressure is a perfectly normal 118/76 mmHg, but his heart rate is 120 beats per minute and his hands are cold and pale. An experienced doctor is alarmed: he may have lost a litre of blood internally. How can blood pressure be normal after losing a fifth of the blood volume? Because the body defends blood pressure fiercely: it speeds the heart and squeezes blood vessels in the skin and gut to keep pressure up for the brain and heart. Blood pressure falls only when those reserves are exhausted, often suddenly. The fast pulse and cold hands are the compensation showing. <b>Medical physiology</b> is physiology seen through a clinical lens: the normal values, control loops and reserves that, when they fail, produce the symptoms and measurements clinicians see. The biology lesson on physiology covers the mechanisms; this one focuses on what is measured at the bedside and how deviations are interpreted.</p>

<h2>Core ideas</h2>

<h3>1. Vital signs and normal ranges</h3>
<p>A handful of numbers, recorded at nearly every patient contact, summarise whether the body's main control systems are coping. Typical adult values are shown in the table and the figure below.</p>
<table><tr><th>Measure</th><th>Typical adult range</th></tr>
<tr><td>Heart rate</td><td>60–100 per minute</td></tr>
<tr><td>Blood pressure</td><td>about 120/80 mmHg (hypertension is defined from 130/80 or 140/90, depending on the guideline)</td></tr>
<tr><td>Respiratory rate</td><td>12–20 per minute</td></tr>
<tr><td>Oxygen saturation (SpO₂)</td><td>95–100%</td></tr>
<tr><td>Temperature</td><td>36.1–37.2 °C</td></tr>
<tr><td>Plasma Na⁺, K⁺</td><td>135–145, 3.5–5.0 mmol/L</td></tr>
<tr><td>Fasting glucose</td><td>3.9–5.5 mmol/L</td></tr>
<tr><td>Arterial pH, PaCO₂, PaO₂</td><td>7.35–7.45; 35–45 mmHg; 75–100 mmHg</td></tr></table>
<p>Two points about interpreting them. A <b>reference range</b> usually covers the central 95% of healthy people, so by definition 1 in 20 healthy people falls outside any given range. And a single value matters less than its context and trend: the respiratory rate is one of the earliest signs that a patient is deteriorating, because breathing speeds up to compensate for acid build-up or low oxygen long before other numbers change. Early-warning scores used in hospitals combine several vital signs for this reason.</p>

<h3>2. Body fluids: where water and salt go</h3>
<p>About 60% of an adult man's body weight is water (somewhat less in women and older people, because fat holds little water). For a 70 kg man that is about 42 L, divided between two main compartments by cell membranes: about two-thirds (28 L) <b>inside cells</b>, and one-third (14 L) <b>outside cells</b>. The extracellular fluid splits again into <b>plasma</b> (about 3.5 L, the fluid part of blood) and the <b>interstitial fluid</b> bathing cells (about 10.5 L).</p>
<p>Water moves freely across cell membranes by osmosis until the concentration of dissolved particles, the <b>osmolality</b>, is equal on both sides. Sodium, by contrast, is pumped out of cells and stays mainly outside them. So the amount of sodium in the body sets the volume of the extracellular fluid, and water distributes to equalise osmolality. Plasma osmolality can be estimated from the main solutes:</p>
$$\text{osmolality}\approx2[\text{Na}^+]+[\text{glucose}]+[\text{urea}]\ \ (\text{mmol/L}),$$
<p>where sodium is doubled to count its accompanying negative ions. With Na⁺ 140, glucose 5 and urea 5, this gives 290 mOsm/kg, in the normal range of about 285 to 295.</p>
<p>This explains why the choice of intravenous fluid matters. A litre of <b>normal saline</b> (salt solution at about the same concentration as plasma) stays outside cells, because its sodium cannot enter them, and spreads over the 14 L of extracellular fluid; a quarter of it, about 250 mL, stays in the plasma. A litre of <b>5% glucose</b> is effectively pure water once the glucose is taken up by cells, so it spreads over all 42 L of body water and only about $3.5/42\times1000\approx83$ mL stays in the plasma. To restore blood volume, salt-containing fluid (or blood) is used; to replace a water deficit, glucose solution. Dehydration, oedema and abnormal sodium levels are disorders of these compartments.</p>

<h3>3. Oxygen delivery: three ways to fail</h3>
<p>Tissues need oxygen delivered, not just oxygen in the lungs. The rate of delivery, DO₂, is the blood flow times the oxygen carried per litre of blood:</p>
$$\text{DO}_2=\text{cardiac output}\times\text{CaO}_2,\qquad\text{CaO}_2\approx1.34\times\text{Hb}\times\text{SaO}_2+0.003\times\text{PaO}_2,$$
<p>where CaO₂ is arterial oxygen content in mL per decilitre, Hb is haemoglobin in g/dL, 1.34 mL is the oxygen each gram of haemoglobin can carry, SaO₂ is the fraction of haemoglobin saturated with oxygen, and the last term is the small amount dissolved in plasma. With Hb 15 g/dL and saturation 98%, CaO₂ is about 19.7 mL/dL, or 197 mL per litre; at a cardiac output of 5 L/min, about 1 litre of oxygen is delivered each minute, roughly four times the resting requirement of 250 mL/min.</p>
<p>The formula shows three independent ways to starve tissues: low <b>cardiac output</b> (heart failure, blood loss, shock), low <b>haemoglobin</b> (anaemia), or low <b>saturation</b> (lung disease, high altitude). Each has a different treatment: support the circulation, transfuse, or give oxygen and treat the lungs. Notice that a saturation of 90%, which sounds alarming, cuts delivery by only about 8%, while halving haemoglobin halves it. Because of the S-shaped haemoglobin binding curve, though, saturation falls steeply below about 90%, which is why that value is a warning threshold.</p>

<h3>4. Acid–base at the bedside</h3>
<p>Blood pH is set by the ratio of bicarbonate (controlled by the kidneys) to carbon dioxide (controlled by the lungs):</p>
$$\text{pH}=6.1+\log_{10}\frac{[\text{HCO}_3^-]}{0.03\,P_a\text{CO}_2}.$$
<p>A <b>primary respiratory</b> disorder changes PaCO₂; a <b>primary metabolic</b> disorder changes bicarbonate; the other system <b>compensates</b> by moving its variable in the same direction, to restore the ratio. To read a blood gas: decide whether the pH is low (acidaemia) or high (alkalaemia); see whether bicarbonate or CO₂ explains the direction; then check whether the other has moved to compensate. In a metabolic acidosis, the <b>anion gap</b>, Na⁺ − (Cl⁻ + HCO₃⁻), normally about 8 to 12 mmol/L, separates acid gained (raised gap: lactic acidosis, ketoacidosis, kidney failure, some poisonings) from bicarbonate lost (normal gap: diarrhoea).</p>

<h3>5. Reserve, compensation and failure</h3>
<p>Organs have large reserves. You can donate a kidney, and the remaining one increases its filtration so that blood tests stay normal; much of the liver can be lost before its tests change. Disease is therefore often silent until advanced, and normal resting tests do not prove normal function. <b>Stress tests</b> unmask limited reserve by increasing demand: an exercise ECG reveals coronary narrowing that is invisible at rest; a glucose tolerance test reveals a pancreas that copes with fasting but not with a sugar load.</p>
<p>Compensation also hides failure, as in the opening case. As blood is lost, heart rate rises and vessels constrict first; blood pressure is maintained until about a third of the blood volume is lost, then falls quickly. A fast heart rate, cold skin, fast breathing and reduced urine output are the early signs; a low blood pressure is a late one.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: interpreting a blood gas</b>
<p>pH 7.30, PaCO₂ 30 mmHg, HCO₃⁻ 14 mmol/L. What is the primary disorder?</p>
<p>pH low: acidaemia. Bicarbonate low, which would lower pH: metabolic acidosis. PaCO₂ is also low, which would raise pH, so it is the lungs compensating by breathing harder. Check: $6.1+\log_{10}(14/0.9)=6.1+1.19=7.29$. Consistent.</p></div>
<div class="ex"><b>Example 2: oxygen delivery</b>
<p>A patient has Hb 8 g/dL, SaO₂ 97% and cardiac output 6 L/min. Compare oxygen delivery with a healthy person (Hb 15, SaO₂ 98%, 5 L/min).</p>
<p>Patient: CaO₂ $\approx1.34\times8\times0.97\approx10.4$ mL/dL $=104$ mL/L; DO₂ $\approx624$ mL/min. Healthy: about 985 mL/min. Even with the heart pumping faster, the anaemic patient delivers about 37% less oxygen, so exertion quickly causes breathlessness and fatigue.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Being reassured by a normal blood pressure in a bleeding patient.</b> Pressure is defended until late; heart rate and perfusion change first.</li>
<li><b>Treating all intravenous fluids as equivalent.</b> Saline mainly expands extracellular volume; glucose solution spreads through all body water.</li>
<li><b>Equating good oxygen saturation with good oxygen delivery.</b> Anaemia and low cardiac output starve tissues despite normal saturation.</li>
<li><b>Reading one abnormal value in isolation.</b> Trends and patterns carry the information.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does blood pressure stay normal early in blood loss?</li>
<li>Why does a litre of saline expand plasma about three times more than a litre of 5% glucose?</li>
<li>Name the three factors in oxygen delivery and one cause of failure for each.</li>
<li>Why can a kidney donor have normal kidney blood tests?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>pH 7.30, PaCO₂ 30 mmHg, HCO₃⁻ 14 mmol/L. What is the primary disorder?</p><details><summary>Show solution</summary><p>Acidaemia with low bicarbonate: metabolic acidosis, with respiratory compensation (low PaCO₂).</p></details></div>
<div class="prob"><p>Na⁺ 140, Cl⁻ 100, HCO₃⁻ 12. What is the anion gap?</p><details><summary>Show solution</summary><p>$140-112=28$: a high anion-gap acidosis (for example ketoacidosis or lactic acidosis).</p></details></div>
<div class="prob"><p>Haemoglobin falls from 15 to 7.5 g/dL with other factors unchanged. What happens to oxygen delivery?</p><details><summary>Show solution</summary><p>It halves, unless cardiac output rises to compensate, which is why anaemic patients have a fast heart rate.</p></details></div>
<div class="prob"><p>Estimate plasma osmolality with Na⁺ 130, glucose 30 and urea 10 mmol/L.</p><details><summary>Show solution</summary><p>$2\times130+30+10=300$ mOsm/kg. The very high glucose (as in uncontrolled diabetes) raises osmolality even though sodium is low.</p></details></div>
<div class="prob"><p>A 60 kg woman's body water is about 50% of her weight. Estimate her extracellular fluid and plasma volumes.</p><details><summary>Show solution</summary><p>Water 30 L; extracellular one-third, 10 L; plasma about a quarter of that, 2.5 L.</p></details></div>
<div class="prob"><p>Why is a rising respiratory rate often the earliest sign of a patient deteriorating?</p><details><summary>Show solution</summary><p>Breathing responds quickly to rising acid (for example lactate from poorly perfused tissue) and to low oxygen, compensating before pH, oxygen saturation or blood pressure become abnormal.</p></details></div>
</div>
''', ['d4-29'])
