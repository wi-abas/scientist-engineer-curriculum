L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-16', 'Core', r'''
<p>Two patients both have a blood glucose of 18 mmol/L, roughly three times normal. One is a thin 14-year-old who has lost 6 kg in a month, is breathing deeply and is close to collapse; the other is a 58-year-old with a large waist who feels tired and has had high readings for years without noticing. Both have diabetes, but they are almost opposite diseases: the first has essentially no insulin, the second has plenty of insulin that his tissues ignore. The same number means different things because the same end result, high blood sugar, can be reached from two directions. Clinical <b>endocrinology and metabolism</b> covers diabetes, obesity, thyroid, adrenal, pituitary, bone and lipid disorders. Diabetes and obesity alone affect hundreds of millions of people and drive much of the world's heart, kidney and eye disease.</p>

<h2>Core ideas</h2>

<h3>1. Diabetes: one measurement, two mechanisms</h3>
<p>Diabetes is diagnosed by a fasting glucose of 7.0 mmol/L or more, an HbA1c of 48 mmol/mol (6.5%) or more, or a glucose of 11.1 mmol/L or more two hours after a standard sugar drink. The two main types reach those numbers differently, as the figure below shows.</p>
<p><b>Type 1 diabetes</b> is autoimmune destruction of the insulin-producing β cells. Insulin must be replaced, because insulin does more than let glucose into cells: it also suppresses the breakdown of fat. With none at all, fat is broken down unchecked into <b>ketones</b>, which are acids, producing <b>diabetic ketoacidosis</b>, with deep rapid breathing as the lungs blow off CO₂ to compensate. Treatment combines long-acting (basal) and meal-time (bolus) insulin, now often with continuous glucose monitors and pumps that adjust delivery automatically ("hybrid closed-loop" systems).</p>
<p><b>Type 2 diabetes</b>, about 90% of cases, begins with <b>insulin resistance</b>: tissues respond weakly, so the pancreas compensates by making more insulin, and glucose stays normal for years. Diabetes appears only when β cells can no longer keep up. This explains two clinical facts. First, type 2 is silent for a long time and is often found on a routine test or after complications have begun. Second, because there is still some insulin, fat breakdown stays controlled and ketoacidosis is uncommon. Treatment starts with lifestyle change and weight loss, which can put the disease into remission if enough weight is lost early, then metformin, SGLT2 inhibitors and GLP-1 receptor agonists, the last two of which also reduce heart and kidney events, and insulin when needed.</p>
<p>Complications split by vessel size. <b>Microvascular</b> damage to the smallest vessels harms the retina, the kidney's filters and the nerves, causing blindness, kidney failure and the foot problems that lead to amputation. <b>Macrovascular</b> disease accelerates atherosclerosis, causing heart attacks and strokes. Since high glucose is only one of several drivers, good care controls glucose, blood pressure and cholesterol together, and screens eyes, kidneys and feet before symptoms appear.</p>

<h3>2. Obesity as a regulated system</h3>
<p>Obesity is usually defined by a <b>body mass index</b> (weight in kg divided by height in metres squared) of 30 or more. BMI is a crude measure: it does not distinguish muscle from fat or say where the fat sits, and fat around the organs is more metabolically harmful than fat under the skin, so waist circumference adds information.</p>
<p>The key insight is that body weight is defended. The brain senses energy stores, partly through the hormone <b>leptin</b> released by fat cells, and when weight falls it reduces energy expenditure and increases hunger, which is why most people regain weight lost by dieting alone. Modern drug treatments work on that control system rather than against it: GLP-1 receptor agonists and dual GIP/GLP-1 agonists mimic gut hormones that signal fullness and slow stomach emptying, and achieve roughly 15 to 20% weight loss. Bariatric surgery changes gut hormone signalling as well as capacity, and remains the most effective option for severe obesity.</p>

<h3>3. Reading thyroid, adrenal and pituitary disorders from feedback</h3>
<p>Most of this field becomes easy if you apply one rule from the hormonal axes: if the final hormone and the pituitary hormone have moved in <i>opposite</i> directions, the gland is at fault; if they moved the <i>same</i> way, the problem is in the pituitary or hypothalamus.</p>
<p><b>Hypothyroidism</b> (fatigue, weight gain, feeling cold, slow pulse) usually results from autoimmune destruction of the thyroid (Hashimoto's), giving low T₄ with high TSH; it is treated with levothyroxine, a synthetic T₄. <b>Hyperthyroidism</b> (weight loss despite eating, tremor, palpitations, heat intolerance) gives high T₄ with low TSH, most often from Graves' disease, in which antibodies activate the TSH receptor; options are anti-thyroid drugs, radioiodine or surgery. Thyroid nodules are common and mostly benign, assessed by ultrasound and a needle sample.</p>
<p>In the adrenal glands, cortisol excess is <b>Cushing's syndrome</b>, most often caused by glucocorticoid medication rather than disease. Adrenal failure is <b>Addison's disease</b>, where an acute crisis, with low blood pressure, low sodium and high potassium, is an emergency. <b>Primary aldosteronism</b>, excess aldosterone driving sodium retention, is a surprisingly common and often missed cause of high blood pressure. Pituitary tumours cause either hormone excess (prolactinoma, or acromegaly from growth hormone) or deficiency of several hormones at once.</p>

<h3>4. Bone and lipids</h3>
<p><b>Osteoporosis</b> is loss of bone density and structure, diagnosed by a DEXA scan T-score of −2.5 or below, meaning bone density 2.5 standard deviations below the young adult average. It is silent until a fracture occurs, and treatments (bisphosphonates, denosumab) slow the cells that resorb bone. Overactive parathyroid glands raise blood calcium by pulling it from bone.</p>
<p>In <b>dyslipidaemia</b>, lowering LDL cholesterol reduces cardiovascular events roughly in proportion to how much it falls, whatever the starting point. Statins come first, then ezetimibe and PCSK9 inhibitors, which make the liver clear more LDL. <b>Familial hypercholesterolaemia</b>, affecting about 1 in 250 people, raises LDL from birth, so the cumulative exposure is enormous by middle age and early treatment matters greatly.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: why only one type causes ketoacidosis</b>
<p>Explain why a patient with type 1 diabetes who misses insulin can develop ketoacidosis within hours, while most patients with type 2 do not.</p>
<p>Insulin suppresses the release and breakdown of fat. With no insulin at all, fatty acids flood the liver and are converted to ketone acids faster than they can be used, so blood pH falls. In type 2 there is still enough insulin to restrain fat breakdown, even though it is insufficient to control glucose.</p></div>
<div class="ex"><b>Example 2: using the feedback rule</b>
<p>Patient A: TSH 12 (high), free T₄ 8 (low). Patient B: TSH 0.2 (low), free T₄ 7 (low). Where is each problem?</p>
<p>A: moved in opposite directions, so the pituitary is working and shouting at a failing thyroid: primary hypothyroidism. B: both low, so the drive from above is missing: a pituitary or hypothalamic problem, which also warrants checking the other pituitary hormones.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Treating type 1 and type 2 as the same disease at different severities.</b> One is absent insulin, the other resistance to it.</li>
<li><b>Interpreting a thyroid hormone without its pituitary hormone.</b> The pair localises the fault.</li>
<li><b>Assuming BMI measures body fat.</b> It ignores muscle and fat distribution.</li>
<li><b>Treating only glucose in type 2 diabetes.</b> Most of the harm comes through blood vessels, so blood pressure and lipids matter as much.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is type 2 diabetes often silent for years?</li>
<li>Why does missing insulin cause an acid build-up, not just high glucose?</li>
<li>Why do people usually regain weight lost by dieting alone?</li>
<li>State the feedback rule for locating an endocrine fault.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>TSH low, free T₄ high. Interpretation?</p><details><summary>Show solution</summary><p>Primary hyperthyroidism: the thyroid is overactive and has suppressed pituitary TSH by feedback.</p></details></div>
<div class="prob"><p>Why do SGLT2 inhibitors lower blood glucose?</p><details><summary>Show solution</summary><p>They block the transporter that reabsorbs filtered glucose in the kidney's proximal tubule, so glucose is lost in the urine.</p></details></div>
<div class="prob"><p>A patient weighs 102 kg and is 1.75 m tall. What is the BMI?</p><details><summary>Show solution</summary><p>$102/1.75^2=33.3$ kg/m²: obesity class I.</p></details></div>
<div class="prob"><p>Why can type 2 diabetes have normal glucose for years before diagnosis, despite insulin resistance being present?</p><details><summary>Show solution</summary><p>The β cells compensate by secreting more insulin, keeping glucose normal. Glucose rises only when their capacity falls behind the demand.</p></details></div>
<div class="prob"><p>A person with familial hypercholesterolaemia has an LDL of 7 mmol/L from childhood. Why is early treatment so important?</p><details><summary>Show solution</summary><p>Atherosclerosis depends on cumulative exposure to LDL. A lifelong high level means plaques begin decades earlier, so events occur in early middle age unless LDL is lowered early.</p></details></div>
<div class="prob"><p>A patient on long-term glucocorticoid tablets develops features of cortisol excess. Would you expect their ACTH to be high or low?</p><details><summary>Show solution</summary><p>Low: the drug acts like cortisol and suppresses CRH and ACTH by negative feedback. (In a tumour secreting ACTH, it would be high.)</p></details></div>
</div>
''', ['d4-30', 'd5-5'])
