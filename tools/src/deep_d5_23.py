L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-23', 'Core', r'''
<p>A woman in her fifties has a routine screening mammogram, and it is positive. Among women like her, about 1% have breast cancer. The test detects about 90% of cancers, and about 9% of women without cancer also get a positive result. What is the chance she has cancer? When the psychologist Gerd Gigerenzer put this question to experienced doctors, many answered around 80 or 90%. The correct answer is about 9%. Think of 1,000 women: 10 have cancer and 9 of them test positive; 990 do not, and about 89 of them test positive too. Of the 98 positives, only 9 have cancer. The test is good, but in a population where the disease is rare, most positives are false alarms. No test is perfect. Diagnostic accuracy statistics describe how often a test is right, and Bayesian reasoning turns them into the probability that a particular patient has the disease. The same ideas apply to blood tests, scans, clinical signs and AI classifiers.</p>

<h2>Core ideas</h2>

<h3>1. The 2×2 table, sensitivity and specificity</h3>
<p>Compare a test's results with the truth, as established by a <b>reference standard</b> (the best available way of knowing, such as a biopsy or long-term follow-up). Each person falls into one of four cells.</p>
<table><tr><th></th><th>Disease present</th><th>Disease absent</th></tr>
<tr><td>Test positive</td><td>true positive (TP)</td><td>false positive (FP)</td></tr>
<tr><td>Test negative</td><td>false negative (FN)</td><td>true negative (TN)</td></tr></table>
<p>Two properties describe the test itself, reading down the columns:</p>
<ul>
<li><b>Sensitivity</b> $=\text{TP}/(\text{TP}+\text{FN})$: of people with the disease, the fraction the test catches.</li>
<li><b>Specificity</b> $=\text{TN}/(\text{TN}+\text{FP})$: of people without the disease, the fraction the test correctly clears.</li>
</ul>
<p>A very sensitive test rarely misses disease, so a <i>negative</i> result is reassuring: it helps rule a disease out (remembered as "SnNout"). A very specific test rarely flags healthy people, so a <i>positive</i> result is convincing: it helps rule a disease in ("SpPin"). Because both are computed within the diseased or non-diseased group, they do not depend on how common the disease is, at least in principle (see Section 6).</p>

<h3>2. Predictive values depend on prevalence</h3>
<p>Patients and doctors want to read across the rows instead: given this result, how likely is disease?</p>
<ul>
<li><b>Positive predictive value</b> (PPV) $=\text{TP}/(\text{TP}+\text{FP})$.</li>
<li><b>Negative predictive value</b> (NPV) $=\text{TN}/(\text{TN}+\text{FN})$.</li>
</ul>
<p>These depend strongly on the <b>prevalence</b> (or, for an individual, the <b>pre-test probability</b>) of disease. With prevalence $p$, sensitivity Se and specificity Sp, the true positives are a fraction $p\cdot\text{Se}$ of everyone tested and the false positives a fraction $(1-p)(1-\text{Sp})$, so by Bayes' theorem</p>
$$\text{PPV}=\frac{p\,\text{Se}}{p\,\text{Se}+(1-p)(1-\text{Sp})}.$$
<p>When $p$ is small, the false-positive term $(1-p)(1-\text{Sp})$ dominates even if $1-\text{Sp}$ is small, because it is multiplied by nearly everyone. That is the mammography puzzle. The same test applied to women referred with a breast lump, where the pre-test probability might be 20%, gives a PPV of $0.18/(0.18+0.072)\approx71\%$. A test's meaning depends on who is being tested. The easiest way to avoid errors is to translate percentages into <b>natural frequencies</b>: imagine 1,000 people and count them into the four cells.</p>

<h3>3. Likelihood ratios: updating odds</h3>
<p>Bayes' theorem becomes very simple in terms of <b>odds</b>, where odds $=p/(1-p)$. The <b>likelihood ratio</b> of a result is how much more likely that result is in people with the disease than in people without:</p>
$$\text{LR}^+=\frac{\text{Se}}{1-\text{Sp}},\qquad\text{LR}^-=\frac{1-\text{Se}}{\text{Sp}}.$$
<p>Then</p>
$$\text{post-test odds}=\text{pre-test odds}\times\text{LR}.$$
<p>Why? Write the odds of disease after a positive result as $P(D\mid+)/P(\bar D\mid+)$. By Bayes, each is proportional to the prior times the probability of a positive result, so the ratio is $\frac{P(D)}{P(\bar D)}\times\frac{P(+\mid D)}{P(+\mid\bar D)}$, which is the pre-test odds times LR⁺. Likelihood ratios are useful because they are a single number per result, they work for any pre-test probability, and they can be chained: if two tests are independent given disease status, multiply both LRs. As a rough guide, LR⁺ above 10 or LR⁻ below 0.1 shift probabilities a lot; LRs between 0.5 and 2 barely change anything. For the mammogram, LR⁺ $=0.9/0.09=10$: pre-test odds $1/99$ become $10/99$, a probability of about 9%, as before.</p>

<h3>4. Thresholds and the ROC curve</h3>
<p>Most tests give a number, such as a troponin level, a PSA level or an AI risk score, and a <b>threshold</b> turns it into positive or negative. Because the values in diseased and healthy people overlap, moving the threshold trades one error for the other: lowering it catches more disease (higher sensitivity) but flags more healthy people (lower specificity). The <b>receiver operating characteristic</b> (ROC) curve plots sensitivity against $1-\text{specificity}$ for every possible threshold. A useless test lies on the diagonal; a perfect one hugs the top-left corner.</p>
<div class="viz" data-viz="roc"></div>
<p>The <b>area under the curve</b> (AUC) summarises <b>discrimination</b>: it equals the probability that a randomly chosen person with the disease scores higher than a randomly chosen person without it. An AUC of 0.5 is a coin toss; 0.7 to 0.8 is acceptable; above 0.9 is excellent. But the AUC does not tell you which threshold to use. That depends on consequences: for a dangerous but treatable disease, where missing a case is worse than a false alarm, choose a threshold with high sensitivity; when a positive result leads to risky surgery or harmful treatment, favour specificity. Often two thresholds are used: below one, the disease is ruled out; above the other, it is ruled in; in between, further testing follows.</p>

<h3>5. Calibration and usefulness</h3>
<p>A test or model that outputs a probability must be <b>calibrated</b>: among patients given a 30% risk, about 30% should actually have the outcome. A model can discriminate well (rank patients correctly, high AUC) yet be badly calibrated, for example if it was developed where the disease was common and is used where it is rare, so that all its probabilities are too high. Calibration is checked by grouping patients by predicted risk and comparing predicted with observed rates, and it can often be fixed by recalibrating on local data.</p>
<p>Even an accurate, calibrated test may not help patients. <b>Clinical utility</b> asks whether using the test changes decisions and improves outcomes. <b>Decision curve analysis</b> compares the "net benefit" of acting on the test with treating everyone or no one, across a range of thresholds at which a clinician would act. The strongest evidence is a randomised trial of testing strategies.</p>

<h3>6. Validation: why accuracy figures shrink</h3>
<p>Published accuracy often turns out lower in practice, for predictable reasons. <b>Spectrum bias</b>: a test evaluated on obvious, advanced cases versus healthy volunteers looks far better than it will in real patients, whose disease is earlier and whose "non-disease" includes look-alike conditions. So sensitivity and specificity are not truly fixed properties; they depend on the mix of patients. <b>Verification bias</b>: if only people who test positive go on to the reference standard (for example biopsy), missed cases among test negatives are never found and sensitivity is overestimated. <b>Incorporation bias</b>: if the test result is part of the reference standard, agreement is guaranteed. <b>Overfitting</b>: a prediction model with many variables, tuned on one dataset, learns that dataset's noise and performs worse elsewhere. The remedy is <b>external validation</b> in new patients, ideally at different sites and times, reporting both discrimination and calibration, following the STARD (diagnostic accuracy) or TRIPOD (prediction models, including AI) checklists.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: predictive values from natural frequencies</b>
<p>Sensitivity 90%, specificity 80%, prevalence 10%. Find PPV and NPV.</p>
<p>Per 1,000 people: 100 diseased (90 TP, 10 FN), 900 healthy (720 TN, 180 FP). PPV $=90/270\approx33\%$. NPV $=720/730\approx98.6\%$. A negative is very reassuring; a positive means one chance in three.</p></div>
<div class="ex"><b>Example 2: chaining likelihood ratios</b>
<p>A patient's pre-test probability of a blood clot in the lung is 20%. A scan has LR⁺ 15 and LR⁻ 0.05. What is the probability after a positive scan? After a negative one?</p>
<p>Pre-test odds $=0.2/0.8=0.25$. Positive: $0.25\times15=3.75$, probability $3.75/4.75\approx79\%$. Negative: $0.25\times0.05=0.0125$, probability about 1.2%. The negative result is nearly decisive; the positive still leaves about one chance in five that there is no clot.</p></div>
<div class="ex"><b>Example 3: the same test in two settings</b>
<p>A rapid test has sensitivity 95% and specificity 98%. Compare PPV when prevalence is 0.5% (screening) and 30% (symptomatic clinic).</p>
<p>Screening, per 10,000: 50 diseased, 47.5 TP; 9,950 healthy, 199 FP. PPV $=47.5/246.5\approx19\%$. Clinic, per 1,000: 300 diseased, 285 TP; 700 healthy, 14 FP. PPV $=285/299\approx95\%$. Same test, five times different meaning.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Confusing sensitivity with PPV.</b> "90% of cancers test positive" is not "90% of positives have cancer".</li>
<li><b>Ignoring the pre-test probability.</b> The same result means very different things in screening and in symptomatic patients.</li>
<li><b>Choosing a threshold by AUC alone.</b> The AUC summarises ranking; the threshold should reflect the costs of each kind of error.</li>
<li><b>Trusting accuracy measured on extreme cases or a single dataset.</b> Demand external validation and calibration.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a positive screening test for a rare disease usually mean a false alarm?</li>
<li>Derive "post-test odds = pre-test odds × LR" from Bayes' theorem.</li>
<li>What does an AUC of 0.85 mean in terms of pairs of patients?</li>
<li>Why can a model with a high AUC still give misleading probabilities?</li>
<li>How does spectrum bias inflate published accuracy?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Sensitivity 90%, specificity 80%, prevalence 10%. What are the PPV and NPV?</p><details><summary>Show solution</summary><p>Per 1,000: TP 90, FN 10, FP 180, TN 720. PPV $=90/270\approx33\%$; NPV $=720/730\approx98.6\%$.</p></details></div>
<div class="prob"><p>What is LR⁺ for that test? With a pre-test probability of 30%, what is the post-test probability after a positive?</p><details><summary>Show solution</summary><p>LR⁺ $=0.9/0.2=4.5$. Pre-test odds $0.3/0.7\approx0.43$; times 4.5 $\approx1.93$; probability $1.93/2.93\approx66\%$.</p></details></div>
<div class="prob"><p>An AI model has AUC 0.92 in the hospital where it was developed, but its predicted 30% risks correspond to 60% observed risk elsewhere. What is the problem?</p><details><summary>Show solution</summary><p>Poor calibration on external data (it may still rank patients well). It needs recalibration and local validation before its probabilities are used.</p></details></div>
<div class="prob"><p>Calculate LR⁻ for a test with sensitivity 98% and specificity 60%. Is a negative result useful for ruling out?</p><details><summary>Show solution</summary><p>LR⁻ $=0.02/0.6\approx0.033$, well below 0.1: a negative result strongly lowers the probability, so the test is good for ruling out despite its modest specificity.</p></details></div>
<div class="prob"><p>A screening test with sensitivity 99% and specificity 99% is used for a disease with prevalence 1 in 1,000. What fraction of positives are true?</p><details><summary>Show solution</summary><p>Per 100,000: 100 diseased, 99 TP; 99,900 healthy, 999 FP. PPV $=99/1{,}098\approx9\%$.</p></details></div>
<div class="prob"><p>Lowering a troponin threshold raises sensitivity from 90% to 98% and lowers specificity from 90% to 80%. When might this be the right choice?</p><details><summary>Show solution</summary><p>When missing a heart attack is much more harmful than extra investigation of false positives, as when the test is used to decide who can safely go home from an emergency department.</p></details></div>
<div class="prob"><p>In a validation study, only patients with a positive test underwent biopsy; negatives were assumed disease-free. Which bias, and which way does it push sensitivity?</p><details><summary>Show solution</summary><p>Verification bias. Cancers among test negatives are never found, so false negatives are undercounted and sensitivity is overestimated.</p></details></div>
<div class="prob"><p>Two independent tests have LR⁺ of 4 and 5. Pre-test probability is 10%. What is the probability after both are positive?</p><details><summary>Show solution</summary><p>Pre-test odds $1/9\approx0.111$; times $4\times5=20$ gives 2.22; probability $2.22/3.22\approx69\%$.</p></details></div>
</div>
''', ['d1-24', 'd5-22'])
