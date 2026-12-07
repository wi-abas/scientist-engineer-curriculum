L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-21', 'Core', r'''
<p>In the 1980s, doctors knew that after a heart attack, patients whose ECGs showed frequent extra heartbeats were more likely to die suddenly. New drugs, encainide and flecainide, suppressed those extra beats very effectively. The reasoning seemed watertight: extra beats predict death, the drugs abolish extra beats, so the drugs should prevent death. They were widely prescribed. Then a randomised trial, the Cardiac Arrhythmia Suppression Trial (CAST), compared them with placebo. After about ten months, 7.7% of patients on the drugs had died, against 3.0% on placebo. The drugs had done exactly what they were designed to do to the ECG, and more than doubled the risk of death. Mechanism, expert opinion and a plausible story had all pointed the wrong way, and only a fair comparison revealed it. <b>Evidence-based medicine</b> (EBM) is the discipline built on lessons like this one: it combines the best research evidence with clinical expertise and the patient's own values, and it insists on asking whether a treatment or test actually helps, by how much, and for whom, rather than relying on tradition, mechanism or authority.</p>

<h2>Core ideas</h2>

<h3>1. Why we need fair comparisons</h3>
<p>Why can't doctors just give a treatment and see whether patients get better? Because patients get better (or worse) for many reasons besides the treatment, and our eyes cannot separate them. Three effects in particular fool careful observers.</p>
<p><b>Natural course.</b> Many illnesses, such as colds, back pain and many episodes of depression, improve by themselves. Any treatment given at the start gets credit for recovery that would have happened anyway.</p>
<p><b>Regression to the mean.</b> People usually seek treatment, or are enrolled in studies, when their symptoms or measurements are at their worst. Measurements fluctuate, so an extreme value tends to be followed by a less extreme one even if nothing is done. If blood pressure is measured once and the highest readers are given a pill, their next reading will be lower on average, pill or no pill.</p>
<p><b>Placebo and expectation effects.</b> Believing you are treated changes how you report symptoms like pain and nausea, and how observers rate you.</p>
<p>The cure for all three is a <b>control group</b> that is treated identically except for the treatment, so that the natural course, regression and expectation affect both groups equally and cancel when you compare them. The control group must also be similar in every other way, and that is where randomisation comes in.</p>

<h3>2. Why randomisation works</h3>
<p>If doctors choose who gets a new treatment, they may give it to patients who are younger, less ill, or more motivated, and those patients would have done better anyway. A factor linked to both the treatment and the outcome is a <b>confounder</b>, and it makes a comparison unfair. Adjusting statistically for known confounders helps but cannot fix the unknown ones.</p>
<p><b>Randomisation</b> lets chance decide who gets which treatment. Then any characteristic, measured or not, known or unknown, is equally likely to land in either group, so the groups differ only by chance, and chance differences shrink as trials get bigger: the typical imbalance in a proportion between two groups of size $n$ shrinks roughly like $1/\sqrt n$. Whatever difference in outcome remains is due to the treatment or to chance, and statistics can measure the second. This is why the <b>randomised controlled trial</b> (RCT) is the standard for judging treatments. Extra safeguards protect it: <b>allocation concealment</b> (no one can foresee or change the next assignment), <b>blinding</b> (patients, doctors and assessors do not know who got what) and a primary outcome declared in advance.</p>

<h3>3. The five steps of EBM</h3>
<ol>
<li><b>Ask</b> an answerable question, framed as <b>PICO</b>: Population, Intervention, Comparison, Outcome. For example: in adults with type 2 diabetes (P), do SGLT2 inhibitors (I) compared with placebo (C) reduce hospital admission for heart failure (O)?</li>
<li><b>Acquire</b> the evidence: clinical guidelines, systematic reviews (such as those of the Cochrane Collaboration), and databases such as PubMed.</li>
<li><b>Appraise</b> it: is it valid (free of major bias)? How large and precise is the effect? Does it apply to this patient?</li>
<li><b>Apply</b> it, together with the patient's circumstances and preferences.</li>
<li><b>Assess</b> how it worked out, and learn.</li>
</ol>

<h3>4. A hierarchy of evidence, and how to grade it</h3>
<p>Different kinds of study are differently vulnerable to bias, which gives the rough ranking shown in the pyramid figure earlier in this lesson. At the top are <b>systematic reviews and meta-analyses</b> of RCTs: a systematic review searches for all relevant studies by a predefined method, and a meta-analysis combines their results statistically. Below come single RCTs, then observational <b>cohort studies</b> (following groups with and without an exposure), <b>case–control studies</b> (comparing past exposures of people with and without a disease), <b>case series</b>, and at the bottom expert opinion and reasoning from mechanism, the level at which CAST's logic sat.</p>
<p>The hierarchy is a guide, not a law: a large, careful cohort study can be more trustworthy than a small, badly run trial. The <b>GRADE</b> system therefore rates the overall certainty of a body of evidence as high, moderate, low or very low. Evidence from RCTs starts high and is downgraded for risk of bias, inconsistency between studies, indirectness (studied in different patients, comparisons or outcomes from those you care about), imprecision (wide confidence intervals) and publication bias. Observational evidence starts low but can be upgraded, for example when an effect is very large or shows a dose–response relationship.</p>

<h3>5. Measuring how much a treatment helps</h3>
<p>Suppose 10% of patients on control and 7.5% on treatment have a stroke over five years. The same result can be described in several ways.</p>
<ul>
<li><b>Absolute risk reduction</b> (ARR): $10\%-7.5\%=2.5$ percentage points.</li>
<li><b>Relative risk</b> (RR): $7.5/10=0.75$; <b>relative risk reduction</b> (RRR): $1-0.75=25\%$.</li>
<li><b>Number needed to treat</b> (NNT): $1/\text{ARR}=1/0.025=40$. On average, 40 people must be treated for five years for one to avoid a stroke; the other 39 either would not have had one or have one anyway.</li>
</ul>
<p>Why does NNT equal 1/ARR? Treating 100 people prevents ARR × 100 events, here 2.5; so preventing one event takes $100/2.5=40$ people. The same logic applied to harms gives the <b>number needed to harm</b> (NNH). "Cuts stroke risk by 25%" sounds impressive; "40 people treated for five years to prevent one stroke" is the same fact, but it is what a patient needs to weigh against cost and side effects. Relative effects are often fairly constant across groups, but absolute effects depend on baseline risk: a 25% RRR for someone with a 2% risk is an ARR of 0.5 points and an NNT of 200.</p>

<h3>6. Chance, precision and multiplicity</h3>
<p>Every trial result has uncertainty from chance. A <b>95% confidence interval</b> gives a range of effect sizes compatible with the data; a narrow interval comes from a large trial. A <b>p-value</b> is the probability of seeing a difference at least this large if the treatment truly did nothing; by convention, below 0.05 is called "statistically significant". Two warnings follow. Statistical significance is not clinical importance: a huge trial can detect a reduction too small to matter. And testing many things makes false positives likely: if 20 independent subgroups are analysed and the treatment does nothing in all of them, the chance that at least one shows $p&lt;0.05$ is $1-0.95^{20}\approx64\%$. Subgroup findings ("works only in left-handed women") are therefore treated as ideas to test, not conclusions.</p>
<p><b>Publication bias</b> also distorts the evidence: studies with exciting positive results are more likely to be published, and published sooner, than null results. Meta-analyses of only published studies can then overestimate benefits. Requiring trials to be <b>registered</b> before they start, with their planned outcomes, makes missing results visible.</p>

<h3>7. Surrogates, guidelines and the individual patient</h3>
<p>Trials often measure a <b>surrogate outcome</b>, a lab value or scan finding expected to predict what matters, because it changes faster and needs fewer patients: blood glucose, tumour shrinkage, extra heartbeats, cholesterol levels. Patients care about <b>patient-important outcomes</b>: living longer, avoiding heart attacks and strokes, feeling and functioning better. Surrogates mislead when a drug changes them through a pathway unrelated to the outcome, or has other harmful effects. CAST is the classic example; another is torcetrapib, a drug that raised "good" HDL cholesterol substantially but increased deaths. Surrogates are trusted only when they have been validated, ideally by showing that treatments which change them also change real outcomes.</p>
<p><b>Clinical guidelines</b> condense evidence into recommendations, but they can be outdated, influenced by conflicts of interest, or based on trials of people unlike the patient in front of you: older patients, those with several diseases, and some ethnic groups are often under-represented. That is why the final steps of EBM involve judgement and <b>shared decision-making</b>, in which the clinician explains the options with absolute numbers and the patient weighs them by what matters to them.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: CAST in numbers</b>
<p>Using the rounded figures 7.7% deaths on the drugs and 3.0% on placebo, calculate the relative risk and the number needed to harm.</p>
<p>RR $=7.7/3.0\approx2.6$: more than double the risk of death. Absolute risk increase $=4.7$ points, so NNH $=1/0.047\approx21$: for about every 21 patients treated for ten months, one extra died.</p></div>
<div class="ex"><b>Example 2: same drug, different patients</b>
<p>A statin reduces major cardiovascular events by 25% (relative) over 10 years. Compare the NNT for patient A (baseline 10-year risk 20%) and patient B (4%).</p>
<p>A: ARR $=0.25\times20\%=5$ points, NNT 20. B: ARR $=0.25\times4\%=1$ point, NNT 100. The relative effect is the same; the benefit to the individual differs fivefold.</p></div>
<div class="ex"><b>Example 3: regression to the mean</b>
<p>Patients are enrolled in an uncontrolled study when their pain score is at least 8 out of 10. After a new treatment, the average falls from 8.6 to 6.9. Why is this not good evidence that the treatment works?</p>
<p>Patients were selected at a peak. Pain fluctuates, so their next scores would on average be lower even without treatment, and the natural course and expectation may also contribute. Only a randomised control group enrolled the same way can show how much of the 1.7-point fall is due to the treatment.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Trusting mechanism over outcomes.</b> A drug that fixes a lab value or an ECG can still harm patients.</li>
<li><b>Reporting only relative effects.</b> Always ask for the absolute difference and the NNT.</li>
<li><b>Believing improvement after treatment proves the treatment worked.</b> Natural course, regression to the mean and placebo effects all produce improvement.</li>
<li><b>Over-reading subgroups.</b> Many comparisons produce chance "findings".</li>
<li><b>Applying trial results blindly.</b> Check whether the trial's patients resemble yours.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why can't uncontrolled before–after comparisons show that a treatment works?</li>
<li>Why does randomisation balance even confounders nobody has measured?</li>
<li>Show why NNT equals 1/ARR.</li>
<li>Why are surrogate outcomes risky, and what would validate one?</li>
<li>What is publication bias, and how does trial registration help?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A drug reduces stroke risk from 4% to 3% over 5 years. What are the RRR, ARR and NNT?</p><details><summary>Show solution</summary><p>RRR 25%, ARR 1 percentage point, NNT 100 over 5 years.</p></details></div>
<div class="prob"><p>Write a PICO question about exercise and depression.</p><details><summary>Show solution</summary><p>In adults with mild-to-moderate depression (P), does supervised aerobic exercise (I) compared with usual care (C) reduce depressive symptom scores at 12 weeks (O)?</p></details></div>
<div class="prob"><p>Why might a meta-analysis overestimate a treatment effect?</p><details><summary>Show solution</summary><p>Publication bias: small negative studies often go unpublished, so the pooled studies are a biased sample. The included studies may also be biased individually.</p></details></div>
<div class="prob"><p>A treatment causes a serious side effect in 2% of patients versus 0.5% on placebo. What is the NNH?</p><details><summary>Show solution</summary><p>Absolute increase 1.5 points; NNH $=1/0.015\approx67$.</p></details></div>
<div class="prob"><p>A trial of 40,000 people finds a statistically significant 0.5 mmHg fall in blood pressure. Is this an important finding?</p><details><summary>Show solution</summary><p>Probably not clinically: with very large samples tiny effects become statistically significant. 0.5 mmHg has negligible effect on individual risk.</p></details></div>
<div class="prob"><p>A trial reports no overall benefit, but a benefit in one of 12 subgroups ($p=0.03$). How should you interpret this?</p><details><summary>Show solution</summary><p>Cautiously. With 12 comparisons the chance of at least one $p&lt;0.05$ by chance alone is about $1-0.95^{12}\approx46\%$. Treat it as a hypothesis for a new trial.</p></details></div>
<div class="prob"><p>Patients whose doctors chose to give them a new drug lived longer than those who did not get it. Name a likely bias and how a trial would avoid it.</p><details><summary>Show solution</summary><p>Confounding (by indication or by health status): doctors may give the drug to patients with better prospects, or withhold it from the frailest. Random allocation would make the groups comparable.</p></details></div>
<div class="prob"><p>An RCT finds a relative risk of 0.80 with a 95% confidence interval from 0.55 to 1.15. What can you conclude?</p><details><summary>Show solution</summary><p>The best estimate is a 20% reduction, but the data are compatible with anything from a 45% reduction to a 15% increase. The result is imprecise and inconclusive; it does not show the treatment is ineffective, only that the trial was too small to tell.</p></details></div>
</div>
''', ['d1-27'])
