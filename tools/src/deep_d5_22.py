L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-22', 'Core', r'''
<p>Through the 1980s and 1990s, large observational studies following tens of thousands of women found that those who took hormone replacement therapy after menopause had roughly 40 to 50% fewer heart attacks than those who did not. Millions of women were prescribed it partly for that reason. Then, in 2002, the Women's Health Initiative randomised over 16,000 women to hormones or placebo. The hormones did not prevent heart disease; early on, the hormone group actually had slightly more heart attacks, and more strokes and blood clots. Both kinds of study were large and carefully done. Why did they disagree? Because the women who chose hormone therapy were, on average, healthier, wealthier and more health-conscious than those who did not, and those differences, not the hormones, explained their lower risk. The design of a study determines which questions it can answer and which traps it can fall into. <b>Clinical study design and biostatistics</b> are the methods for answering questions about diagnosis, prognosis, causes and treatments in people; knowing them lets you design studies, read papers critically and avoid the classic traps.</p>

<h2>Core ideas</h2>

<h3>1. Everything starts as a 2×2 table</h3>
<p>Most clinical questions reduce to counting people in a table with two rows and two columns: exposed or not (or treated or not, or test positive or not) against outcome present or not. The same layout serves a diagnostic test, as below, and an exposure study, and the design of a study decides which numbers in the table you are allowed to interpret.</p>
<p>Suppose $a$ exposed people get the disease and $b$ do not, and $c$ unexposed people get it and $d$ do not. The <b>risk</b> in the exposed is $a/(a+b)$ and in the unexposed $c/(c+d)$; their ratio is the <b>relative risk</b> (RR). The <b>odds</b> of disease are the number with it divided by the number without: $a/b$ and $c/d$; their ratio is the <b>odds ratio</b>,</p>
$$\text{OR}=\frac{a/b}{c/d}=\frac{ad}{bc}.$$
<p>When the disease is rare, $b\approx a+b$ and $d\approx c+d$, so the odds ratio is close to the relative risk. When it is common, the OR exaggerates the RR. A <b>rate</b> divides events by person-time (events per 1,000 person-years) and is used when people are followed for different lengths of time.</p>

<h3>2. The main study designs</h3>
<table><tr><th>Design</th><th>How it works</th><th>Strengths</th><th>Weaknesses</th></tr>
<tr><td>Randomised controlled trial</td><td>Chance assigns treatment; follow outcomes</td><td>balances known and unknown confounders, so supports causal conclusions</td><td>expensive; selected patients; some questions cannot ethically be randomised</td></tr>
<tr><td>Cohort (prospective or retrospective)</td><td>Follow exposed and unexposed people forward</td><td>measures incidence; many outcomes; exposure comes before outcome</td><td>confounding; loss to follow-up; slow for rare outcomes</td></tr>
<tr><td>Case–control</td><td>Start from people with and without the disease; look back at exposures</td><td>efficient for rare diseases</td><td>recall and selection bias; gives only odds ratios</td></tr>
<tr><td>Cross-sectional</td><td>Measure exposure and disease at one moment</td><td>prevalence; quick</td><td>cannot tell which came first</td></tr>
<tr><td>Case series or report</td><td>Describe patients</td><td>first signals of new diseases or side effects</td><td>no comparison group</td></tr></table>
<p>Why does a case–control study give only an odds ratio? Because the investigator chooses how many cases and controls to include (say 100 of each), so the proportion with disease is set by design and absolute risks cannot be calculated. The odds of <i>exposure</i> among cases versus controls can still be compared, and algebra shows that this exposure odds ratio equals the disease odds ratio, $ad/bc$ either way. For a rare disease, that is approximately the relative risk, which is why case–control studies were able to show the link between smoking and lung cancer in the 1950s using only a few thousand people.</p>

<h3>3. Confounding and other biases</h3>
<p>A <b>confounder</b> is a third factor linked to both the exposure and the outcome that creates or hides an association. In the hormone story, health-consciousness was linked to taking hormones and, independently, to fewer heart attacks. A special case is <b>confounding by indication</b>: sicker patients are more likely to receive a drug, so the drug can look harmful. Confounding can even reverse an association, as Example 2 shows.</p>
<p>Other biases: <b>selection bias</b> (the people studied differ systematically from the target population, or are lost to follow-up unevenly); <b>information bias</b> (exposures or outcomes are measured inaccurately or differently between groups, for example cases recalling past exposures more carefully than controls); <b>reverse causation</b> (early, undiagnosed disease changes behaviour, such as weight loss before a cancer is found); and <b>immortal time bias</b>, where a period during which the outcome could not have occurred is counted in the treated group. For instance, if "treated" means "received a drug within a year of diagnosis", people who died in the first month could never be classed as treated, which flatters the treatment.</p>
<p>Observational studies try to reduce confounding by <b>multivariable adjustment</b> (statistical models including measured confounders), <b>propensity scores</b> (comparing treated and untreated people who had the same estimated probability of being treated), <b>instrumental variables</b>, and <b>target trial emulation</b> (designing the analysis of existing data to mimic a trial, with a clear start time for everyone). <b>Mendelian randomisation</b> uses gene variants that affect an exposure (such as LDL cholesterol) as natural experiments: because genes are allocated at conception, roughly at random, they are largely free of lifestyle confounding. None of these methods fixes confounders that were never measured, which is why randomisation remains the strongest design for treatment questions.</p>

<h3>4. Making a trial trustworthy</h3>
<p>Randomisation only works if it is protected. <b>Allocation concealment</b> means no one enrolling patients can know or influence the next assignment. <b>Blinding</b> of participants, clinicians and outcome assessors stops expectations changing behaviour or measurements. A <b>pre-registered primary outcome</b> stops investigators choosing, after the fact, whichever outcome looks best.</p>
<p>Analysis should be by <b>intention to treat</b> (ITT): everyone is analysed in the group they were randomised to, whether or not they took the treatment. Why? Because people who stop a treatment differ from those who continue: they may have had side effects, felt worse, or been less healthy to begin with. Dropping them, or moving them to the other group, rebuilds exactly the kind of unfair comparison randomisation was meant to prevent. ITT answers the practical question, "what happens if we offer this treatment?". Variants of the basic trial include <b>cluster</b> trials (randomising hospitals or villages), <b>crossover</b> trials (each patient receives both treatments in turn), <b>non-inferiority</b> trials (showing a new treatment is not meaningfully worse, perhaps because it is cheaper or safer), and <b>platform</b> trials, which test several treatments against a shared control and add or drop them as results arrive. The RECOVERY platform trial found in 2020 that the cheap steroid dexamethasone reduced deaths in patients with severe COVID-19 who needed oxygen.</p>

<h3>5. Time-to-event data: survival analysis</h3>
<p>Many outcomes are times: time to death, relapse or recovery. People join a study at different times and some are still event-free when it ends, or move away. Their observation is <b>censored</b>: we know they survived at least this long, but not how much longer. Discarding them wastes information and biases results; counting them as survivors to the end overstates survival.</p>
<p>The <b>Kaplan–Meier</b> method handles censoring by working through the event times in order. At each time an event happens, the fraction surviving that moment is (number at risk minus number of events) divided by number at risk, and overall survival is the running product of these fractions. A censored person counts in the "at risk" number until they leave, then drops out without counting as an event. The <b>log-rank test</b> compares two curves, and <b>Cox proportional hazards regression</b> estimates a <b>hazard ratio</b>, the ratio of instantaneous event rates between groups, while adjusting for other variables.</p>

<h3>6. How many patients? Power and sample size</h3>
<p>A trial can make two kinds of error. A <b>type I error</b> is concluding there is an effect when there is none; its probability is $\alpha$, usually 0.05. A <b>type II error</b> is missing a real effect; its probability is $\beta$, and <b>power</b> $=1-\beta$, usually 80 to 90%. To compare two proportions $p_1$ and $p_2$, the number per group is approximately</p>
$$n\approx\frac{(z_{\alpha/2}+z_\beta)^2\,[p_1(1-p_1)+p_2(1-p_2)]}{(p_1-p_2)^2},$$
<p>with $z_{\alpha/2}=1.96$ for $\alpha=0.05$ and $z_\beta=0.84$ for 80% power. The difference appears squared in the denominator, so halving the effect you hope to detect quadruples the sample size. This is why trials of treatments with modest effects on common diseases need thousands of patients, and why small trials that "found no effect" often simply lacked power.</p>
<p>Other analysis tools: <b>logistic regression</b> models binary outcomes (yes/no) and gives adjusted odds ratios; linear and mixed models handle continuous and repeated measurements; and <b>multiple imputation</b> fills in missing data by modelling it, rather than discarding incomplete records. Analyses of many subgroups or outcomes inflate false positives and must be planned or adjusted for.</p>
<p>Finally, reporting checklists improve transparency: <b>CONSORT</b> for trials, <b>STROBE</b> for observational studies, <b>PRISMA</b> for systematic reviews, <b>STARD</b> for diagnostic accuracy, and <b>TRIPOD</b> for prediction models, including AI. Registration on sites such as ClinicalTrials.gov before a trial starts discourages selective reporting.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: odds ratio from a case–control study</b>
<p>Of 100 cases, 40 were exposed; of 100 controls, 20 were exposed. Find the odds ratio.</p>
<p>Odds of exposure: cases $40/60$, controls $20/80$. OR $=(40/60)/(20/80)=0.667/0.25\approx2.67$. If the disease is rare, exposed people have roughly 2.7 times the risk.</p></div>
<div class="ex"><b>Example 2: confounding reverses an association</b>
<p>A hospital audit of 1,600 patients finds mortality of 15.5% with drug X (124 of 800) and 10% without (80 of 800). Split by severity: among mild cases, drug X 4 of 200 (2%) versus none 30 of 600 (5%); among severe cases, drug X 120 of 600 (20%) versus none 50 of 200 (25%). Is drug X harmful?</p>
<p>Within each severity group, drug X has <i>lower</i> mortality. It looks harmful overall only because doctors gave it mostly to severe cases (600 of its 800), who die more often whatever they receive. Severity is a confounder linked to both treatment and death, and here it reverses the crude association (an example of Simpson's paradox). Comparing within strata, or adjusting for severity, removes this particular confounding, though not confounding by factors nobody recorded.</p></div>
<div class="ex"><b>Example 3: sample size</b>
<p>A treatment is expected to lower an event rate from 10% to 7.5%. How many patients per group for 80% power at $\alpha=0.05$?</p>
<p>$(1.96+0.84)^2=7.84$. Variance term: $0.1\times0.9+0.075\times0.925=0.159$. Difference squared: $0.025^2=0.000625$. $n\approx7.84\times0.159/0.000625\approx2{,}000$ per group, about 4,000 in total.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Reading an association in observational data as causation.</b> Ask what confounders could produce it.</li>
<li><b>Analysing "per protocol" only.</b> Excluding non-adherent patients breaks randomisation.</li>
<li><b>Treating an odds ratio as a relative risk</b> when the outcome is common.</li>
<li><b>Concluding "no effect" from an underpowered trial.</b> Look at the confidence interval.</li>
<li><b>Ignoring censoring</b> by dropping people with incomplete follow-up.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why did observational studies and the randomised trial of hormone therapy disagree?</li>
<li>Why can a case–control study estimate an odds ratio but not a risk?</li>
<li>Why does intention-to-treat analysis protect randomisation?</li>
<li>How does Kaplan–Meier use people who were censored?</li>
<li>Why does halving the expected effect quadruple the required sample size?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>An observational study finds hormone therapy users have fewer heart attacks; RCTs later found no benefit. Likely explanation?</p><details><summary>Show solution</summary><p>Confounding (the "healthy user" effect): women who chose hormone therapy were healthier, wealthier and more health-conscious.</p></details></div>
<div class="prob"><p>Why analyse by intention to treat?</p><details><summary>Show solution</summary><p>Excluding non-adherent patients breaks randomisation, because those who stop treatment differ systematically from those who continue.</p></details></div>
<div class="prob"><p>In a case–control study, 40 of 100 cases and 20 of 100 controls were exposed. What is the odds ratio?</p><details><summary>Show solution</summary><p>$(40/60)/(20/80)\approx2.67$.</p></details></div>
<div class="prob"><p>In a cohort, 30 of 100 exposed and 15 of 100 unexposed people develop the outcome. Calculate RR and OR. Why do they differ?</p><details><summary>Show solution</summary><p>RR $=0.30/0.15=2.0$. OR $=(30/70)/(15/85)\approx2.43$. The outcome is common, so odds and risks diverge and the OR exaggerates the RR.</p></details></div>
<div class="prob"><p>Ten patients are followed. Deaths occur at months 2 and 5; one patient is censored at month 3; the rest survive to month 6. What is Kaplan–Meier survival at month 6?</p><details><summary>Show solution</summary><p>Month 2: 10 at risk, 1 death, $9/10$. Month 3: one censored, 8 remain at risk. Month 5: 8 at risk, 1 death, $7/8$. Survival $=0.9\times0.875=0.7875\approx79\%$.</p></details></div>
<div class="prob"><p>A study compares people "who received a statin within a year of a heart attack" with those who did not, counting from the day of the heart attack. What bias threatens it?</p><details><summary>Show solution</summary><p>Immortal time bias: to be in the statin group, a patient had to survive until starting the drug, so early deaths fall into the non-statin group, flattering the statin.</p></details></div>
<div class="prob"><p>A planned trial assumed the event rate would fall from 20% to 10%. If the true effect is 20% to 15%, roughly how much bigger must the trial be?</p><details><summary>Show solution</summary><p>The difference halves (0.10 to 0.05), so about 4 times larger (somewhat more, since the variance term rises slightly: $0.16+0.1275=0.2875$ vs $0.16+0.09=0.25$).</p></details></div>
<div class="prob"><p>Why is Mendelian randomisation less vulnerable to lifestyle confounding than an ordinary observational study?</p><details><summary>Show solution</summary><p>Gene variants are allocated randomly at conception and fixed for life, so they are largely unrelated to lifestyle and social factors, and cannot be caused by the disease (no reverse causation).</p></details></div>
</div>
''', ['d5-21', 'd1-28'])
