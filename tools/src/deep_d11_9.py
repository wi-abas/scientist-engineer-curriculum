L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d11-9', 'Core', r'''
<p>Hospitals that use a new monitoring device have 20% lower mortality. Should the device be bought? The number is real, the sample is large, and the conclusion is unsupportable, because hospitals that buy new devices also tend to be better funded, better staffed and better at everything else. No amount of extra data on the same design fixes this; you need a <em>different</em> design. That is what methodology is: not a checklist of procedures but the reasoning that connects a question to a conclusion it can actually bear, together with an explicit account of what could make that connection fail.</p>

<h2>Core ideas</h2>
<p>Start from the question, because the question determines the design, and the design determines the strongest claim you are entitled to make at the end.</p>
<table><tr><th>Question type</th><th>Typical approach</th><th>Strongest claim</th></tr>
<tr><td>What exists? How common?</td><td>descriptive and cross-sectional surveys</td><td>prevalence in the sampled population</td></tr>
<tr><td>Is A associated with B?</td><td>cohort, case–control, correlational analysis</td><td>association, with stated adjustments</td></tr>
<tr><td>Does A cause B?</td><td>randomised experiment, else quasi-experimental designs</td><td>causal effect in the studied population</td></tr>
<tr><td>How does it work?</td><td>mechanistic experiments, perturbation, modelling</td><td>mechanism under the tested conditions</td></tr>
<tr><td>How much? What parameters?</td><td>measurement studies, model fitting</td><td>estimates with uncertainty</td></tr>
<tr><td>Why do people act as they do?</td><td>qualitative and mixed methods</td><td>meanings and processes, transferable not generalisable</td></tr></table>

<h3>1. Why randomisation works</h3>
<p>Randomisation is often described as removing bias, which is true but unspecific. Its mechanism is that assigning treatment by a coin flip makes assignment <em>statistically independent of every pre-existing characteristic</em>, including those nobody measured or thought of. The only systematic difference between the groups at baseline is the treatment, so any difference in outcome is attributable to it, up to chance that the usual statistics quantify: confounding is not reduced, it is designed out. Allocation must also be <b>concealed</b> until assignment, or recruiters will steer sicker patients to one arm, and <b>blinding</b> protects the measurement of the outcome rather than the assignment. Randomisation does not fix everything, since differential dropout afterwards reintroduces bias, which is why analysis is by <b>intention to treat</b>.</p>

<h3>2. Four kinds of validity</h3>
<p>Ask four separate questions of any study. <b>Internal validity:</b> is the inference about <em>these</em> participants correct, or could confounding, selection or analytic choices explain it? <b>External validity:</b> does it transfer to other people, settings or doses? A trial in healthy 40-year-olds says little about frail 80-year-olds. <b>Construct validity:</b> does what you measured represent what you care about? Judging care by length of stay conflates efficiency with discharging people too early. <b>Statistical conclusion validity:</b> are the claims sound given sample size, assumptions, multiplicity and missing data? These trade off, since tight control maximises internal validity and often sacrifices external validity.</p>

<h3>3. Sampling, and why non-response is the silent killer</h3>
<p><b>Probability sampling</b> gives every member of the frame a known non-zero chance of selection, which licenses generalisation and makes standard errors meaningful. Clustering is cheaper but inflates variance, because cluster members resemble each other, by a design effect of about $1+(m-1)\text{ICC}$: with clusters of 20 and ICC $=0.05$ that is 1.95, so nearly twice the sample is needed. Then quantify non-response, because non-response bias does not shrink with sample size: a survey of a million volunteers can be far more biased than a random sample of a thousand. In the laboratory the same question is which cell lines, strains or batches you sampled.</p>

<h3>4. Causal inference without randomisation</h3>
<p>When an experiment is unethical or impractical, a family of designs exploits variation plausibly unrelated to the outcome's other causes. <b>Difference-in-differences</b> compares the change over time in a group that adopted something with the change in one that did not, removing any time-invariant difference; its parallel-trends assumption is testable beforehand. <b>Regression discontinuity</b> exploits a threshold rule, so units just either side are comparable. <b>Instrumental variables</b> use a factor affecting exposure with no other path to the outcome, as <b>Mendelian randomisation</b> does with genetic variants. Each rests on an assumption the data cannot verify, so state it and probe it with <b>sensitivity analysis</b>: how strong would an unmeasured confounder have to be to explain the result away? The E-value says exactly that, and 1.3 marks a fragile finding while 5 marks a robust one.</p>

<h3>5. Mixed methods, and the protocol</h3>
<p>Qualitative methods (interviews, focus groups, ethnography, thematic analysis) ask what something means and how a process unfolds, judged by their own demanding criteria: credibility, triangulation, transferability rather than statistical generalisation, reflexivity, and sampling until new interviews stop adding themes. They answer questions counting cannot, such as why a protocol that works in trials is not followed in practice. <b>Mixed methods</b> sequence the two deliberately.</p>
<p>Finally, write the protocol before collecting data: question, design, unit of analysis, sample size with justification, outcome definitions, and the analysis plan including missing data, outliers and stopping rules. The reason is not bureaucratic. Every analysis involves dozens of defensible choices, and made after seeing the data they drift, individually innocently, toward whatever looks publishable: this <b>garden of forking paths</b> generates false positives with nobody intending to cheat. Deviations are legitimate, so record them and report exploratory analyses separately.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: how big a sample?</b>
<p>To detect a difference $\delta$ between two means with standard deviation $\sigma$ at 5% significance and 80% power, the per-group size is</p>
<p>$$n\approx\frac{2(z_{\alpha/2}+z_\beta)^2\sigma^2}{\delta^2}=\frac{2(1.96+0.84)^2\sigma^2}{\delta^2}=\frac{15.7\,\sigma^2}{\delta^2}.$$</p>
<p>For $\delta/\sigma=0.5$ that is $n=63$ per group; for 0.25 it is 251, four times as many, because the requirement scales with the inverse square of the effect size. That is why small effects need large studies, and why a study powered for a large effect cannot be rescued by reading a null result as evidence of no effect.</p></div>
<div class="ex"><b>Example 2: rescuing the device question</b>
<p>First choice: cluster-randomise wards, with the ward as the unit of analysis and the design effect in the sample size. If adoption is already under way, use the staggered roll-out in a difference-in-differences analysis, checking that mortality trends ran parallel beforehand. If adoption followed a rule, say wards above a certain occupancy first, use regression discontinuity at that threshold. In every version, pre-specify the outcome, account for clustering, and report an E-value.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Writing causal conclusions from associational designs.</b> "Associated with" in the results and "reduces" in the abstract is the commonest sin in the literature.</li>
<li><b>Treating a large sample as a fix for bias.</b> Size shrinks random error only; it makes a biased estimate more precise.</li>
<li><b>Ignoring non-response.</b> Report the rate and compare respondents with non-respondents on whatever is known about both.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What exactly does randomisation guarantee that statistical adjustment cannot?</li>
<li>Why does non-response bias not shrink as the sample grows?</li>
<li>What assumption does difference-in-differences rest on, and how can you probe it?</li>
<li>Why does pre-specification matter even for a researcher with no intention to mislead?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>You observe that hospitals using a new device have lower mortality. What design would support a causal claim?</p><details><summary>Show solution</summary><p>A trial cluster-randomised by ward or hospital, since the device operates at that level, with the outcome pre-specified and clustering reflected in both the sample size and the analysis. Failing that, a quasi-experimental design exploiting staggered adoption or an adoption threshold, with its assumptions stated and tested.</p></details></div>
<div class="prob"><p>Compute the per-group sample size to detect a 0.3 standard deviation difference at 80% power, then at 90%.</p><details><summary>Show solution</summary><p>$n=15.7/0.09=175$ per group. At 90% power $z_\beta=1.28$, so the constant becomes $2(1.96+1.28)^2=21.0$ and $n=233$. The last 10% of power costs a third more participants, which is the usual reason 80% is chosen.</p></details></div>
<div class="prob"><p>A survey recruits volunteers from social media and finds 30% have a condition. What limits the conclusion, and what would help?</p><details><summary>Show solution</summary><p>Selection bias: people who see the post and choose to answer differ systematically, and those with the condition have more reason to respond, so prevalence is probably overestimated by an unknown amount. Helpful steps: a probability sample from a defined frame, weighting to known population margins, and reporting the response rate.</p></details></div>
<div class="prob"><p>A study of 500,000 people finds coffee drinkers have 8% lower mortality, adjusted for 20 covariates. How much should this move your beliefs?</p><details><summary>Show solution</summary><p>A little. The large sample makes the association precise but does nothing about confounding: coffee drinking correlates with income, smoking and health status in ways 20 covariates measure imperfectly, and residual confounding of 8% is entirely plausible. Reverse causation also threatens, since people who are already ill often stop. Useful next steps are an E-value (small here, so the finding is fragile), Mendelian randomisation using caffeine-metabolism variants, and checking whether the dose-response pattern makes mechanistic sense.</p></details></div>
<div class="prob"><p>A trial randomises 200 patients; 30 in the treatment arm stop taking the drug and are excluded from analysis. What is wrong?</p><details><summary>Show solution</summary><p>Excluding them breaks the randomisation, because people who stop are not a random subset: they usually stop for side effects or because they are deteriorating, so removing them flatters the treatment. The primary analysis must be intention to treat, analysing everyone as randomised, with a per-protocol analysis reported only as secondary and interpreted cautiously.</p></details></div>
<div class="prob"><p>Which design would you choose for (a) prevalence of burnout among nurses, (b) whether a rare exposure causes a rare disease, (c) why a safety checklist is not being used?</p><details><summary>Show solution</summary><p>(a) A cross-sectional survey with probability sampling from a defined frame, reporting the response rate. (b) A case–control study, far more efficient than a cohort for rare outcomes, with careful control selection and attention to recall bias; a genetic instrument would allow Mendelian randomisation. (c) Qualitative work: observation of practice plus semi-structured interviews, since the question concerns reasons, workflow and incentives, and no survey of pre-chosen options will find the explanation nobody thought to list.</p></details></div>
</div>
''', ['d11-2', 'd5-22'])
