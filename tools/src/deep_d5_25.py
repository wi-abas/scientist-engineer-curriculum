L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-25', 'Advanced', r'''
<p>A machine-learning model was built to predict which hospital patients would develop sepsis, and it was deployed in hundreds of hospitals. When independent researchers evaluated it on their own patients in 2021, it identified only a small minority of the sepsis cases that its users had been led to expect, while generating alerts on a large number of patients who never became septic. Part of the explanation is instructive: models trained on hospital records can learn the clinicians' own behaviour rather than the biology. If a doctor who suspects sepsis orders a lactate test, then "a lactate test was ordered" predicts sepsis beautifully, and tells you nothing you did not already know. <b>Clinical decision support</b> (CDS) gives clinicians patient-specific information at the point of care: drug interaction alerts, risk scores, guideline reminders, diagnostic suggestions and increasingly machine-learning predictions and large language models. It can improve care, and it fails in a small number of predictable ways that are worth knowing in advance.</p>

<h2>Core ideas</h2>

<h3>1. The four kinds of decision support</h3>
<ul>
<li><b>Knowledge-based rules</b> encode guidelines explicitly: if kidney function is below a threshold, warn that this drug needs a different dose. They are transparent and easy to audit, but brittle, since every situation must be anticipated.</li>
<li><b>Validated scores</b> turn a few variables into a number: CHA₂DS₂-VASc for stroke risk in atrial fibrillation, the Wells score for the probability of a clot, NEWS2 for detecting deterioration from vital signs. They are simple and interpretable, and their performance is known from the studies that produced them.</li>
<li><b>Predictive models</b> learn from large amounts of health-record data to predict sepsis, readmission or deterioration, and image models read scans. They can use far more variables than a human can weigh, and they inherit every peculiarity of the data they learned from.</li>
<li><b>Generative AI</b> summarises notes, drafts letters and answers questions. Its characteristic failure is different again: fluent, confident text that is wrong.</li>
</ul>
<p>All of them advise; the clinician remains responsible for the decision, as the figure below shows.</p>

<h3>2. Why decision support fails</h3>
<p><b>Alert fatigue.</b> This is the commonest failure and it is arithmetic. Suppose a condition occurs in 1 in 500 patients and a rule flags it with 90% sensitivity and 95% specificity. Per 10,000 patients, there are 20 real cases, of which 18 are flagged, and 9,980 others, of which about 499 are flagged. Only about 3.5% of alerts are useful. Clinicians who see a hundred alerts a day override most of them, often over 90%, and once overriding becomes a reflex, the important alerts are dismissed along with the rest. The fix is to reduce the number of alerts, not to insist more loudly: remove low-value rules, tier by severity, and make only the serious ones interruptive and actionable.</p>
<p><b>Poor workflow fit.</b> Advice that arrives at the wrong moment, to the wrong person, or in a place that requires leaving the current screen, is ignored however good it is.</p>
<p><b>Dataset shift.</b> A model learns the relationships present in its training data; when practice, patient mix, coding or even laboratory methods change, those relationships change too and performance quietly degrades. Performance also drops when a model is moved to a different hospital.</p>
<p><b>Shortcut learning and label leakage.</b> Models latch onto whatever predicts the label most easily, which may not be the signal you wanted. The lactate example above is label leakage, where information reflecting the clinician's existing suspicion, or even the treatment, leaks into the inputs. In imaging, models have learned to detect scanner type, hospital-specific markers burned into images, or the chest drains that treated pneumothoraces carry, which means they identify patients already diagnosed rather than those who still need diagnosing.</p>
<p><b>Bias.</b> Performance can differ systematically between groups, and the choice of target variable can embed inequity. A widely used algorithm ranked patients for extra care using predicted healthcare <i>costs</i> as a stand-in for medical <i>need</i>. Because less was historically spent on Black patients at the same level of illness, the algorithm systematically underestimated their need, so at a given score they were sicker than white patients.</p>
<p><b>Automation bias.</b> People over-trust confident systems and stop checking independently, so a wrong suggestion can propagate; after a few visible errors the same people may ignore a system that is usually right. Both failures reduce the combination of human and machine below either alone. Related problems are <b>calibration drift</b>, where predicted probabilities stop matching observed rates over time, and unclear accountability when a recommendation turns out to be wrong.</p>

<h3>3. Doing it well</h3>
<p>Start from the decision, not the data: name the decision the tool should change, and the action it should trigger. Involve clinicians in design, and aim for the "five rights", getting the right information to the right person in the right format through the right channel at the right time. Validate <b>externally</b> (on other sites) and <b>prospectively</b> (on future patients, not a held-out slice of the past), and check both discrimination and <b>calibration</b>, plus performance in subgroups. Run a <b>silent-mode</b> pilot, in which the model runs on live data and its outputs are recorded but not shown, to measure real performance and the alert burden before anyone can be harmed. Then evaluate the effect on patient outcomes, ideally in a randomised comparison, because a model that predicts well may still change nothing. After deployment, monitor continuously for drift and plan updates. Present uncertainty and reasons rather than a bare verdict, and keep humans in the loop for consequential decisions. Regulators treat such tools as software as a medical device (EU MDR, US FDA), and the EU AI Act classifies most medical AI as high-risk, with corresponding obligations.</p>

<h3>4. Large language models in the clinic</h3>
<p>Large language models can answer medical examination questions well, which is a poor guide to clinical safety: examinations present tidy, complete descriptions with one defensible answer, while clinical work involves incomplete and contradictory information and the need to know when not to answer. These models produce fluent text whether or not they have the facts, can invent plausible references, may miss rare but critical possibilities, and can be swayed by how a question is phrased. Safer use means grounding answers in verified sources, defining a narrow scope, requiring human review of anything consequential, keeping an audit trail, protecting patient data, and evaluating on real tasks with real notes rather than on examination benchmarks.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the alert arithmetic</b>
<p>A rule has 95% sensitivity and 90% specificity for an event occurring in 1 in 200 patients. Out of 10,000 patients, how many alerts are useful?</p>
<p>50 events, of which about 48 are flagged; 9,950 non-events, of which about 995 are flagged. Total alerts 1,043, useful 48: about 4.6%. Raising specificity to 99% would give 48 true and about 100 false alerts, 32% useful. Specificity, not sensitivity, determines whether an alert system is tolerable.</p></div>
<div class="ex"><b>Example 2: spotting leakage</b>
<p>A model predicting deterioration includes "transferred to intensive care" and "number of nurse observations in the last hour" as inputs. What is wrong?</p>
<p>Both reflect that clinicians already recognised the patient was deteriorating; one is arguably part of the outcome itself. The model will appear highly accurate and add nothing at the moment when a warning would be useful. Inputs must be restricted to information available before the decision point.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Judging an alert system by sensitivity.</b> With rare events, specificity governs the false-alert burden.</li>
<li><b>Validating only on held-out data from the same hospital.</b> That measures fit, not transferability.</li>
<li><b>Assuming a good AUC means clinical benefit.</b> The tool must change actions and improve outcomes.</li>
<li><b>Choosing a convenient target variable.</b> Predicting cost, or a clinician's action, is not predicting need or disease.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a rare outcome make most alerts false even with high sensitivity?</li>
<li>What is label leakage, and why does it make a model look excellent and be useless?</li>
<li>Why is silent-mode piloting worth the delay?</li>
<li>Why is passing medical examinations weak evidence that a language model is clinically safe?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A drug interaction module fires 200 alerts a day and clinicians override 95%. What is the risk, and the fix?</p><details><summary>Show solution</summary><p>Alert fatigue: overriding becomes automatic, so critical alerts are dismissed too. Tier alerts by severity, remove low-value rules, and make only high-severity alerts interruptive and actionable.</p></details></div>
<div class="prob"><p>A chest X-ray model detects pneumothorax mostly by spotting chest drains. Name the problem.</p><details><summary>Show solution</summary><p>Shortcut learning: it has learned a spurious correlate (the treatment), so it detects already-treated cases rather than the untreated ones where a warning is needed.</p></details></div>
<div class="prob"><p>Why run a new prediction model in "silent mode" first?</p><details><summary>Show solution</summary><p>To measure real-world performance, calibration and alert burden on live data without affecting patient care or exposing anyone to its errors.</p></details></div>
<div class="prob"><p>An event occurs in 1 in 1,000 patients. A rule has 99% sensitivity and 98% specificity. What fraction of alerts are true?</p><details><summary>Show solution</summary><p>Per 100,000: 100 events, 99 flagged; 99,900 non-events, about 1,998 flagged. $99/2{,}097\approx4.7\%$.</p></details></div>
<div class="prob"><p>A model is well calibrated at launch but two years later over-predicts risk. Give a likely reason.</p><details><summary>Show solution</summary><p>Dataset shift: treatment has improved, the patient mix or coding practices have changed, or a measurement method altered, so the relationships the model learned no longer hold. Models need monitoring and periodic recalibration.</p></details></div>
<div class="prob"><p>Why is predicting healthcare costs a poor stand-in for predicting medical need?</p><details><summary>Show solution</summary><p>Spending reflects access to care as well as illness. Where less has historically been spent on some groups at the same level of illness, a cost-based model underestimates their need and under-refers them for extra care.</p></details></div>
</div>
''', ['d5-23', 'd5-24'])
