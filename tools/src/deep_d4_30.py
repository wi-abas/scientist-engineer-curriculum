L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-30', 'Core', r'''
<p>A hundred years ago, in inland regions such as the Alps and the American Great Lakes, a large share of people had a <b>goitre</b>: a thyroid gland so swollen it bulged from the neck. The cause turned out to be too little iodine in the diet, and adding iodine to table salt from the 1920s onwards largely made it disappear. But that raises a puzzle. Iodine is a raw material for thyroid hormone. With too little raw material, why would the gland grow <i>bigger</i>, not smaller? The answer is that the thyroid sits inside a feedback loop. When it cannot make enough hormone, the brain notices the shortfall and keeps telling the gland to work harder and grow. The goitre is the visible sign of a control system pushing as hard as it can. <b>Endocrinology</b> is the study of hormones, the chemical messengers carried in the blood, and of these control loops. Its disorders, such as diabetes and thyroid disease, are among the most common in medicine, and the logic of the loops is how doctors work out where a problem lies.</p>

<h2>Core ideas</h2>

<h3>1. Broadcasting by blood</h3>
<p>The nervous system sends signals along wires to specific targets in milliseconds. The <b>endocrine system</b> works more like a radio broadcast: a gland releases a <b>hormone</b> into the blood, it reaches every tissue within about a minute, and only cells that have a matching <b>receptor</b> respond. That is how a single hormone such as adrenaline can make the heart beat faster, the liver release glucose and the airways widen at once.</p>
<p>Hormones circulate at tiny concentrations, typically from nanomoles down to picomoles per litre, a few molecules among billions of others. They still have strong effects because receptors bind them very tightly and because the signal is amplified inside the cell. When one adrenaline molecule activates a surface receptor, the receptor activates many G proteins, each switching on an enzyme that makes many molecules of the messenger cAMP, which activate kinases that each modify many target proteins. Several stages of roughly hundredfold amplification turn one hormone molecule into millions of altered molecules.</p>

<h3>2. Two chemical families, two ways of acting</h3>
<p>Whether a hormone can cross a cell membrane determines how it works. A membrane is a fatty (lipid) layer, so water-soluble molecules cannot pass through but fat-soluble ones can.</p>
<ul>
<li><b>Peptide and protein hormones</b> (insulin, glucagon, growth hormone, antidiuretic hormone) and the amine adrenaline are water-soluble. They dissolve freely in blood but cannot enter cells, so they bind receptors on the cell surface, which trigger signalling cascades that change existing proteins within seconds to minutes. They are cleared quickly, with half-lives of minutes: about 5 minutes for insulin. Being proteins, they are digested in the gut, which is why insulin has to be injected.</li>
<li><b>Steroid hormones</b> (cortisol, aldosterone, oestrogen, testosterone), made from cholesterol, and <b>thyroid hormones</b> (T₄ and T₃, made from the amino acid tyrosine plus iodine) are fat-soluble. They travel mostly bound to carrier proteins in blood, which slows their clearance (cortisol lasts about an hour; T₄ about a week). They cross the membrane and bind receptors inside the cell that act as <b>transcription factors</b>, switching genes on or off. Their effects take hours to days to appear but persist.</li>
</ul>
<p>The half-life sets how quickly hormone levels can change. With secretion at a constant rate and elimination proportional to concentration, a level approaches its steady value after about 4 to 5 half-lives, because each half-life closes half the remaining gap: $1-\frac12^{4}\approx94\%$, $1-\frac12^{5}\approx97\%$. Insulin can rise and fall within a meal; a change in T₄ production takes several weeks to settle, which is why thyroid tests are repeated after weeks, not days.</p>

<h3>3. The hypothalamic–pituitary axes: a three-level control loop</h3>
<p>Many glands are run by a chain of command in the head. The <b>hypothalamus</b>, a small region at the base of the brain that integrates signals about temperature, stress, time of day and blood chemistry, releases a <b>releasing hormone</b> into a tiny private network of vessels leading to the <b>anterior pituitary</b> gland just below it. The pituitary responds with a <b>stimulating hormone</b> into the general circulation, which tells a target gland to make the final hormone. The final hormone then acts on body cells and also feeds back to suppress both the hypothalamus and pituitary, which is the negative feedback that holds the level steady.</p>
<table><tr><th>Hypothalamus</th><th>Pituitary</th><th>Target gland → final hormone</th></tr>
<tr><td>CRH</td><td>ACTH</td><td>adrenal cortex → cortisol</td></tr>
<tr><td>TRH</td><td>TSH</td><td>thyroid → T₄, T₃</td></tr>
<tr><td>GnRH</td><td>LH, FSH</td><td>ovaries or testes → sex steroids</td></tr>
<tr><td>GHRH (stimulates), somatostatin (inhibits)</td><td>growth hormone</td><td>liver → IGF-1</td></tr></table>
<p>The <b>posterior pituitary</b> is different: it is an extension of the hypothalamus itself and releases two hormones made by its neurons, antidiuretic hormone (ADH, which makes the kidneys retain water) and oxytocin (birth and milk let-down).</p>
<p>Now the goitre makes sense. Without iodine, the thyroid makes little T₄. Low T₄ means less feedback, so the pituitary releases more TSH. TSH not only orders more hormone but also makes thyroid cells multiply and grow. The gland enlarges trying to capture every scrap of iodine.</p>

<h3>4. Using the loop to find the fault</h3>
<p>Because the levels in an axis depend on each other, measuring two of them shows which level is broken. The rule: if the final hormone is wrong <i>and</i> the pituitary hormone has moved the opposite way, the pituitary is reacting correctly and the gland itself is at fault (a <b>primary</b> disorder). If both have moved the same way, the problem is upstream, in the pituitary or hypothalamus (a <b>secondary</b> disorder).</p>
<ul>
<li>Low T₄, high TSH: the thyroid is failing and the pituitary is shouting at it. Primary hypothyroidism, most often autoimmune.</li>
<li>Low T₄, low TSH: the pituitary is not asking. Secondary hypothyroidism, for example a pituitary tumour.</li>
<li>High T₄, low TSH: the thyroid is overactive on its own and the pituitary has gone quiet. In Graves' disease, autoantibodies mimic TSH and stimulate the gland, so it also enlarges.</li>
</ul>
<p>Feedback also explains a classic drug hazard. Glucocorticoid drugs such as prednisone resemble cortisol, so long-term use suppresses CRH and ACTH. Without ACTH the adrenal cortex shrinks and loses capacity. If the drug is stopped suddenly, the body has neither the drug nor its own cortisol, which can cause a dangerous adrenal crisis; this is why such treatment is withdrawn gradually under medical supervision.</p>

<h3>5. Glucose: two hormones pulling in opposite directions</h3>
<p>Blood glucose is controlled by a pair of hormones from the <b>islets</b> of the pancreas, clusters of endocrine cells scattered through the gland. When glucose rises after a meal, <b>β cells</b> take up more glucose, make more ATP, and that closes potassium channels, depolarises the cell and triggers insulin release. So the β cell's own metabolism is its glucose sensor. <b>Insulin</b> tells muscle and fat cells to move glucose transporters (GLUT4) to their surface, and tells the liver to store glucose as glycogen and fat and to stop making new glucose. When glucose falls, <b>α cells</b> release <b>glucagon</b>, which tells the liver to break down glycogen and make new glucose from amino acids and other precursors (<b>gluconeogenesis</b>). Gut hormones such as GLP-1, released when food arrives, boost insulin release in anticipation, which is why glucose taken by mouth triggers more insulin than the same glucose injected (the <b>incretin effect</b>).</p>
<p><b>Diabetes mellitus</b> means chronically high blood glucose. In <b>type 1</b>, the immune system destroys β cells, so there is no insulin and it must be replaced. In <b>type 2</b>, far more common, tissues respond weakly to insulin (<b>insulin resistance</b>, linked to excess fat around organs), and β cells eventually cannot keep up. Drug mechanisms map onto the physiology: metformin mainly reduces glucose output from the liver; SGLT2 inhibitors block the kidney's glucose transporter so excess glucose leaves in urine; GLP-1 receptor agonists mimic the gut hormone, boosting insulin when glucose is high, slowing stomach emptying and reducing appetite, which also makes them powerful weight-loss drugs.</p>

<h3>6. Stress, salt, calcium and rhythms</h3>
<p><b>Cortisol</b>, the main stress hormone, raises blood glucose and suppresses inflammation and immune activity; that is why synthetic glucocorticoids are used as anti-inflammatory drugs. It peaks in the early morning and falls through the day, so when it is measured matters. <b>Adrenaline</b>, from the adrenal medulla, drives the fast fight-or-flight response in seconds. <b>Aldosterone</b> makes the kidney retain sodium (and with it water), raising blood volume and pressure. <b>Parathyroid hormone</b> and active <b>vitamin D</b> keep blood calcium steady by releasing it from bone and increasing its absorption from food. <b>Leptin</b> from fat cells reports energy stores to the brain, and <b>melatonin</b> from the pineal gland signals darkness.</p>
<p>Hormones are measured by immunoassays (antibodies that bind the hormone) or by mass spectrometry. Because many are released in pulses or daily rhythms, a single value can mislead, so doctors also use <b>dynamic tests</b> that probe the loop: give glucose and watch insulin and glucose respond, or give a cortisol-like drug and check whether the body's own cortisol falls as feedback predicts.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: locating a cortisol problem</b>
<p>A patient has high cortisol. Case A: ACTH is high. Case B: ACTH is very low. Where is the fault in each?</p>
<p>Case A: cortisol and ACTH have moved the same way, so the drive is coming from above: a pituitary tumour secreting ACTH (or a tumour elsewhere making ACTH). Case B: ACTH has been suppressed by the high cortisol, so the pituitary is behaving correctly; the adrenal gland itself, for example an adrenal tumour, is making cortisol independently.</p></div>
<div class="ex"><b>Example 2: how fast does a hormone level settle?</b>
<p>A hormone has a half-life of 7 days. Its production rate doubles and then stays constant. Roughly how long until the blood level is within 10% of its new steady value?</p>
<p>The gap to the new steady level halves every 7 days: after 1, 2, 3 and 4 half-lives it is 50%, 25%, 12.5% and 6.25% of the original gap. Within 10% after about 3.3 half-lives, about 23 days. Measuring after one week would show only half the eventual change.</p></div>
<div class="ex"><b>Example 3: amplification</b>
<p>A signalling cascade has three stages, each amplifying the signal 100-fold. How many target molecules can one hormone molecule affect?</p>
<p>$100^3=10^6$. A blood level of a few picomoles per litre can therefore change the behaviour of every target cell.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Reading a hormone level without the controlling hormone.</b> A normal-looking T₄ with an abnormal TSH, or a low cortisol with a high ACTH, only makes sense as a pair.</li>
<li><b>Expecting steroid and peptide hormones to act on the same timescale.</b> Peptides act in minutes through surface receptors; steroids and thyroid hormones act over hours to days by changing gene expression.</li>
<li><b>Thinking type 1 and type 2 diabetes differ only in severity.</b> Type 1 is loss of insulin production; type 2 starts as resistance to insulin.</li>
<li><b>Assuming more stimulation always shrinks a deficiency.</b> In iodine deficiency the extra TSH enlarges the gland without fixing the shortage.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does iodine deficiency enlarge the thyroid?</li>
<li>Why can peptide hormones not enter cells, and how do they act instead?</li>
<li>State the rule for telling a primary from a secondary endocrine disorder.</li>
<li>Why does stopping long-term glucocorticoid treatment abruptly carry a risk?</li>
<li>Why does oral glucose produce more insulin than injected glucose?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A patient has high cortisol and low ACTH. Where is the problem likely to be?</p><details><summary>Show solution</summary><p>In the adrenal gland itself (for example an adrenal tumour), which is overproducing cortisol and suppressing ACTH by feedback.</p></details></div>
<div class="prob"><p>Why must insulin usually be injected rather than swallowed?</p><details><summary>Show solution</summary><p>It is a protein: gut proteases digest it and it is poorly absorbed intact.</p></details></div>
<div class="prob"><p>Long-term glucocorticoid therapy is stopped suddenly. Why is that dangerous?</p><details><summary>Show solution</summary><p>Prolonged feedback suppression of CRH and ACTH has shrunk the adrenal cortex, so it cannot make enough cortisol at once. Abrupt withdrawal can cause adrenal crisis; treatment is reduced gradually.</p></details></div>
<div class="prob"><p>Interpret: TSH high, T₄ low.</p><details><summary>Show solution</summary><p>Primary hypothyroidism: the thyroid is failing and the pituitary is raising TSH in response.</p></details></div>
<div class="prob"><p>Interpret: TSH low, T₄ low.</p><details><summary>Show solution</summary><p>Secondary (central) hypothyroidism: the pituitary or hypothalamus is not driving the thyroid.</p></details></div>
<div class="prob"><p>Insulin has a half-life of about 5 minutes. If secretion stopped completely, what fraction would remain after 20 minutes?</p><details><summary>Show solution</summary><p>4 half-lives: $(1/2)^4=1/16\approx6\%$.</p></details></div>
<div class="prob"><p>Why does an SGLT2 inhibitor lower blood glucose, and what would you expect to find in the urine?</p><details><summary>Show solution</summary><p>It blocks the kidney transporter that reabsorbs filtered glucose, so more glucose stays in the tubule and leaves in urine. Urine glucose rises even though blood glucose falls.</p></details></div>
<div class="prob"><p>In Graves' disease the thyroid is enlarged and overactive while TSH is very low. How can the gland grow without TSH?</p><details><summary>Show solution</summary><p>Autoantibodies bind and activate the TSH receptor, mimicking TSH. They are not subject to feedback, so the gland is driven to grow and secrete even though the pituitary has shut off TSH.</p></details></div>
</div>
''', ['d4-19', 'd4-29'])
