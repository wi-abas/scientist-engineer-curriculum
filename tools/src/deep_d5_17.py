L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-17', 'Core', r'''
<p>A teenager with undiagnosed type 1 diabetes arrives in hospital breathing deeply and rapidly, as if after a sprint, although she has been lying still. Her lungs are healthy. The problem is in her blood: without insulin, her body is burning fat into acidic ketones, and her blood pH has fallen from the normal 7.4 to about 7.1. Her deep breathing is not a symptom of lung disease but a rescue attempt: by blowing off carbon dioxide, which forms acid in blood, her lungs are partly cancelling the acid her metabolism is making. Later, as treatment works, her kidneys will take over, excreting acid and rebuilding the blood's buffer over days. The lungs and kidneys are the body's two main regulators of blood chemistry: the lungs control oxygen and carbon dioxide within seconds; the kidneys control water, salts, acid and wastes over hours to days. Their physiology explains breathlessness and respiratory failure, acid–base disorders, fluid and salt problems, and how many drugs are dosed.</p>

<h2>Core ideas</h2>

<h3>1. Ventilation: getting air to where it counts</h3>
<p>Breathing in is driven by the diaphragm and chest muscles enlarging the chest, so that pressure in the lungs falls slightly below atmospheric and air flows in. Two physical properties determine how hard this is. <b>Compliance</b> is how easily the lungs stretch; it falls when lung tissue is scarred (fibrosis), making the lungs stiff and small. <b>Airway resistance</b> rises when airways narrow, as in asthma and chronic obstructive pulmonary disease (COPD); because resistance scales as $1/r^4$, small narrowing has large effects, and it is worst when breathing out, when airways are squeezed.</p>
<p><b>Spirometry</b> measures these effects: the patient breathes in fully and blows out as hard and fast as possible. The total volume blown out is the <b>forced vital capacity</b> (FVC); the volume blown out in the first second is the <b>FEV₁</b>. Narrow airways slow the outflow, so in <b>obstructive</b> disease FEV₁ falls more than FVC and the ratio FEV₁/FVC drops below 0.7. Stiff lungs hold less air but empty quickly, so in <b>restrictive</b> disease both volumes fall and the ratio is normal or high.</p>
<p>Not all the air you breathe reaches the alveoli, the air sacs where gas exchange happens. About 150 mL of each breath fills the airways (trachea and bronchi) and is breathed out again unused; this is the <b>dead space</b>. So the useful <b>alveolar ventilation</b> is</p>
$$\dot V_A=(\text{tidal volume}-\text{dead space})\times\text{breathing rate}.$$
<p>At 500 mL per breath and 12 breaths per minute, that is $350\times12=4.2$ L/min. Rapid shallow breathing is wasteful: 250 mL at 24 breaths per minute moves the same 6 L/min in total but only $100\times24=2.4$ L/min reaches the alveoli.</p>

<h3>2. CO₂ is set by ventilation</h3>
<p>The body produces CO₂ at a steady rate (about 200 mL/min at rest), and all of it must leave through alveolar ventilation. At steady state the CO₂ concentration in alveolar gas is production divided by the ventilation removing it, so the arterial partial pressure of CO₂ is</p>
$$P_a\text{CO}_2\propto\frac{\dot V_{CO_2}}{\dot V_A}.$$
<p>Normally $P_a\text{CO}_2$ is about 40 mmHg. Halve alveolar ventilation and it doubles to 80; double ventilation and it halves to 20. CO₂ is the most direct measure of whether someone is breathing enough. An opioid overdose, which suppresses the brainstem's breathing drive, raises $P_a\text{CO}_2$; anxiety and hyperventilation lower it.</p>

<h3>3. Oxygen: the alveolar gas equation and the A–a gradient</h3>
<p>Oxygen in the alveoli is what is left after the inspired gas is humidified and CO₂ has been added. Air is 21% oxygen. At sea level, atmospheric pressure is 760 mmHg, and water vapour in the warm airways takes up 47 mmHg, so inspired oxygen has a partial pressure of $0.21\times(760-47)\approx150$ mmHg. In the alveoli, CO₂ displaces some oxygen; because the body consumes slightly more O₂ than it makes CO₂ (the ratio is about 0.8), the drop is $P_a\text{CO}_2/0.8$:</p>
$$P_A\text{O}_2=F_i\text{O}_2(P_{atm}-P_{H_2O})-\frac{P_a\text{CO}_2}{0.8}\approx150-\frac{40}{0.8}=100\ \text{mmHg}.$$
<p>Arterial oxygen ($P_a\text{O}_2$) is normally a little lower, about 90 to 100 mmHg in a young adult. The difference, the <b>A–a gradient</b>, is normally small (under about 10 to 15 mmHg, rising with age). It answers a key question: is low oxygen caused by not breathing enough, or by a problem in the lungs? If someone simply hypoventilates, CO₂ rises and alveolar O₂ falls by the equation, but the lungs transfer what is there normally, so the A–a gradient stays normal. If the lungs themselves are diseased, the gradient widens.</p>
<p>Within the lungs, the main problems are: <b>ventilation–perfusion mismatch</b>, the most common, where some regions get blood but too little air (pneumonia, COPD) or air but too little blood (a clot in a lung artery, pulmonary embolism); <b>shunt</b>, blood passing through lung regions that get no air at all, which is why extra oxygen helps little (no amount of oxygen in the inhaled air reaches blood flowing past collapsed or fluid-filled alveoli); and <b>diffusion limitation</b>, a thickened barrier, as in fibrosis. <b>Type 1 respiratory failure</b> is low O₂ with normal or low CO₂ (a lung problem); <b>type 2</b> is high CO₂, meaning ventilation itself is failing, as in severe COPD, overdose, or diseases of the breathing muscles.</p>

<h3>4. The kidney: clearance and filtration</h3>
<p>The kidneys filter plasma in about a million <b>glomeruli</b>, tiny knots of capillaries, each feeding a tubule called a <b>nephron</b>. The total filtration rate, the <b>glomerular filtration rate</b> (GFR), is normally about 90 to 125 mL/min, and is the key measure of kidney function. Chronic kidney disease is staged by GFR and by albumin leaking into the urine.</p>
<p>How do you measure GFR? Use the idea of <b>clearance</b>: the volume of plasma completely cleared of a substance per minute. What leaves in urine per minute equals urine concentration $U$ times urine flow $V$; dividing by plasma concentration $P$ gives the volume of plasma that would contain that amount:</p>
$$C=\frac{U\times V}{P}.$$
<p>For a substance that is filtered freely and neither reabsorbed nor secreted, every bit filtered ends up in urine, so its clearance equals GFR exactly. The plant sugar <b>inulin</b> behaves this way and is the gold standard; <b>creatinine</b>, made by muscle, is close enough (a little is secreted) to be used routinely. A substance with clearance below GFR must be reabsorbed (glucose's clearance is normally zero); one above GFR must be secreted.</p>

<h3>5. The tubule: reclaim, fine-tune, concentrate</h3>
<p>The scale of reabsorption is striking. At a GFR of 180 L/day and plasma sodium of 140 mmol/L, the kidneys filter about 25,000 mmol of sodium a day, roughly 1.5 kg of salt, yet excrete only about 150 mmol, the amount eaten. More than 99% is reclaimed. Each segment of the nephron does a share.</p>
<ul>
<li>The <b>proximal tubule</b> reabsorbs about two-thirds of filtered sodium and water, and normally all the glucose and amino acids, plus most bicarbonate.</li>
<li>The <b>loop of Henle</b> dips into the kidney's inner zone (medulla). Its ascending limb pumps salt out but is impermeable to water, so the surrounding tissue becomes salty, up to about 1,200 mOsm/kg, four times plasma. This <b>countercurrent multiplier</b> creates the gradient later used to concentrate urine. Loop diuretics such as furosemide block the salt transporter here (NKCC2); because so much sodium is handled in this segment, they are very powerful.</li>
<li>The <b>distal tubule</b> reabsorbs a smaller amount of salt via another transporter (NCC), the target of thiazide diuretics, which are milder.</li>
<li>The <b>collecting duct</b> fine-tunes. <b>Aldosterone</b> increases sodium reabsorption here in exchange for potassium secretion. <b>Antidiuretic hormone</b> (ADH) inserts water channels (aquaporin-2), letting water flow out into the salty medulla, concentrating the urine.</li>
</ul>
<p>The range of urine concentration sets the range of urine volume. The body must excrete about 600 mOsm of solutes a day. With maximal ADH, urine can reach about 1,200 mOsm/kg, so the minimum daily urine volume is $600/1{,}200=0.5$ L. Without ADH, urine can be as dilute as about 50 mOsm/kg, allowing up to $600/50=12$ L/day. Lack of ADH or of the kidney's response to it (diabetes insipidus) produces many litres of dilute urine.</p>

<h3>6. Acid–base: two organs, one buffer</h3>
<p>Blood pH is set by the bicarbonate buffer. CO₂ dissolves and forms carbonic acid, which releases H⁺ and bicarbonate: $\text{CO}_2+\text{H}_2\text{O}\rightleftharpoons\text{H}^++\text{HCO}_3^-$. The <b>Henderson–Hasselbalch</b> equation gives</p>
$$\text{pH}=6.1+\log_{10}\frac{[\text{HCO}_3^-]}{0.03\times P_a\text{CO}_2}.$$
<p>With normal bicarbonate 24 mmol/L and $P_a\text{CO}_2$ 40 mmHg, the ratio is $24/1.2=20$, and $6.1+\log_{10}20=7.40$. The pH depends only on the <i>ratio</i>, which is the key to compensation. The kidneys control the numerator (by excreting acid and regenerating bicarbonate), the lungs the denominator. If metabolism adds acid, bicarbonate falls (<b>metabolic acidosis</b>); the brainstem senses the low pH and increases ventilation, lowering $P_a\text{CO}_2$ to restore the ratio. That is the deep breathing in the opening case, and it acts within minutes. If the lungs retain CO₂ (<b>respiratory acidosis</b>), the kidneys respond by retaining bicarbonate, but this takes days. So the pattern of numbers reveals both the primary problem and how long it has been going on.</p>
<p>Kidney failure upsets all of this. <b>Acute kidney injury</b> is classed as <b>pre-renal</b> (too little blood reaching the kidney, as in dehydration or shock), <b>intrinsic</b> (damage to tubules or glomeruli) or <b>post-renal</b> (blocked outflow, such as an enlarged prostate). Chronic failure causes fluid overload, high potassium, acidosis, anaemia (less erythropoietin) and bone disease, and is treated ultimately by dialysis or transplantation. Doses of drugs cleared by the kidneys are adjusted to GFR.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: is this hypoventilation or lung disease?</b>
<p>A patient breathing room air has $P_a\text{CO}_2=60$ and $P_a\text{O}_2=55$ mmHg. Calculate the A–a gradient.</p>
<p>$P_A\text{O}_2=150-60/0.8=75$ mmHg. Gradient $=75-55=20$ mmHg, mildly raised. The high CO₂ shows hypoventilation, and the raised gradient suggests some lung disease too, as in an exacerbation of COPD. With a gradient of 5, pure hypoventilation (such as an overdose) would be more likely.</p></div>
<div class="ex"><b>Example 2: reading a blood gas</b>
<p>pH 7.25, $P_a\text{CO}_2$ 28 mmHg, HCO₃⁻ 12 mmol/L. What is going on?</p>
<p>Low pH: acidosis. Low bicarbonate: metabolic. Low CO₂: the lungs are compensating. Check: $6.1+\log_{10}(12/(0.03\times28))=6.1+\log_{10}14.3=6.1+1.16=7.26$. Consistent. A metabolic acidosis with respiratory compensation, as in ketoacidosis.</p></div>
<div class="ex"><b>Example 3: clearance tells you how the tubule treats a substance</b>
<p>GFR is 120 mL/min. Substance X has $U=30$ mmol/L, $V=2$ mL/min and $P=0.25$ mmol/L. Is X reabsorbed or secreted?</p>
<p>Clearance $=30\times2/0.25=240$ mL/min, twice GFR. More appears in urine than was filtered, so X must also be secreted by the tubule.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Using total ventilation instead of alveolar ventilation.</b> Rapid shallow breathing can move plenty of air and still let CO₂ rise.</li>
<li><b>Assuming low oxygen always means lung disease.</b> Check CO₂ and the A–a gradient; hypoventilation alone lowers oxygen.</li>
<li><b>Expecting extra oxygen to fix a shunt.</b> Blood bypassing ventilated alveoli never meets the extra oxygen.</li>
<li><b>Thinking compensation returns pH fully to normal.</b> It usually brings pH back toward, but not entirely to, 7.4.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does halving alveolar ventilation double arterial CO₂?</li>
<li>Derive the normal alveolar oxygen of about 100 mmHg.</li>
<li>How does the A–a gradient separate hypoventilation from lung disease?</li>
<li>Why does a substance's clearance equal GFR only if it is neither reabsorbed nor secreted?</li>
<li>Why can the lungs compensate for metabolic acidosis in minutes, while the kidneys take days to compensate for respiratory acidosis?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>FEV₁ 1.5 L, FVC 3.5 L. Which pattern?</p><details><summary>Show solution</summary><p>Ratio 0.43, below 0.7: obstructive (COPD or asthma).</p></details></div>
<div class="prob"><p>Urine creatinine 10 mmol/L, urine flow 1 mL/min, plasma creatinine 0.1 mmol/L. What is the creatinine clearance?</p><details><summary>Show solution</summary><p>$10\times1/0.1=100$ mL/min.</p></details></div>
<div class="prob"><p>An opioid overdose causes slow, shallow breathing. What happens to $P_a\text{CO}_2$ and the A–a gradient?</p><details><summary>Show solution</summary><p>$P_a\text{CO}_2$ rises (hypoventilation); the A–a gradient stays normal because the lungs themselves are healthy.</p></details></div>
<div class="prob"><p>Tidal volume 400 mL, dead space 150 mL, rate 16 per minute. What is the alveolar ventilation?</p><details><summary>Show solution</summary><p>$(400-150)\times16=4.0$ L/min.</p></details></div>
<div class="prob"><p>With normal CO₂ production, alveolar ventilation falls from 4 to 3 L/min. Estimate the new $P_a\text{CO}_2$ from 40 mmHg.</p><details><summary>Show solution</summary><p>$40\times4/3\approx53$ mmHg.</p></details></div>
<div class="prob"><p>Calculate pH for HCO₃⁻ 36 mmol/L and $P_a\text{CO}_2$ 60 mmHg. What does this suggest?</p><details><summary>Show solution</summary><p>$6.1+\log_{10}(36/1.8)=6.1+1.30=7.40$. A chronic respiratory acidosis fully compensated by kidney bicarbonate retention (or a mixed disorder), as in long-standing severe COPD.</p></details></div>
<div class="prob"><p>A person's urine can be concentrated to at most 600 mOsm/kg. With 600 mOsm of solute to excrete daily, what is their minimum urine volume?</p><details><summary>Show solution</summary><p>$600/600=1$ L/day, twice the normal minimum, so they become dehydrated more easily when water is scarce.</p></details></div>
<div class="prob"><p>Why do loop diuretics cause much more urine than thiazides?</p><details><summary>Show solution</summary><p>The loop of Henle reabsorbs about a quarter of filtered sodium, the distal tubule only about 5%. Blocking the loop transporter leaves far more salt (and water) in the tubule, and also weakens the medullary gradient used to concentrate urine.</p></details></div>
</div>
''', ['d4-29', 'd5-3'])
