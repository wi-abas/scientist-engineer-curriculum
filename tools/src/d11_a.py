L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d11-1', 'Foundation', r'''
<p>Scientific reasoning is the discipline of forming beliefs that track reality. Its central move is making claims that could be shown wrong, then seriously trying to show they're wrong.</p>
<h2>Core ideas</h2>
<h3>Falsifiability</h3>
<p>Popper's criterion: a scientific hypothesis forbids something. "This drug reduces 30-day mortality in sepsis" forbids seeing no difference in a large trial. "Everything happens for a reason" forbids nothing and so explains nothing. Ask of any claim: <em>what observation would change my mind?</em> If none, the claim isn't doing scientific work.</p>
<p>In practice, theories aren't abandoned on one failed prediction (Duhem–Quine: you test a whole bundle of assumptions, including that your equipment works). But persistent unexplained failures, and a theory that survives only by adding excuses, are warning signs.</p>
<h3>Types of inference</h3>
<ul><li><b>Deduction:</b> conclusions follow necessarily from premises (mathematics).</li>
<li><b>Induction:</b> generalising from observations; never certain (all swans white, until Australia).</li>
<li><b>Abduction:</b> inference to the best explanation; generates hypotheses, which then need testing.</li></ul>
<h3>Strong inference</h3>
<p>Platt's recipe: devise <em>multiple</em> competing hypotheses, design experiments that discriminate between them (where each outcome rules something out), carry them out, and repeat. Much faster than accumulating support for one favoured idea.</p>
<h3>Bayesian updating</h3>
<p>Treat belief as probability: posterior odds = prior odds × likelihood ratio. Extraordinary claims (low prior) need strong evidence (high likelihood ratio). This formalises why a single surprising result rarely overturns a well-supported theory, and why a result that both your hypothesis and a mundane artefact predict is weak evidence.</p>
<h3>Cognitive traps</h3>
<p>Confirmation bias (seeking supportive evidence), motivated reasoning, hindsight bias, the texas-sharpshooter fallacy (drawing the target after shooting), HARKing (hypothesising after results are known), anecdote over data, correlation treated as causation, and overconfidence. Defences: pre-registration, blinding, adversarial collaboration, red-teaming your own idea, and asking a colleague to argue the opposite.</p>
''' + P(('Make this falsifiable: "Our compound improves cell health."', 'E.g. "10 µM compound X increases ATP levels in HepG2 cells by at least 20% versus vehicle at 24 h (n = 6, p &lt; 0.05)."'),
('A theory explains every possible outcome of your experiment. What does that tell you?', 'It makes no risky predictions, so the experiment cannot test it.'),
('Prior odds 1:100 for a surprising claim; an experiment with a likelihood ratio of 20 supports it. Posterior odds?', '20:100 = 1:5, still unlikely. A second independent result of similar strength would make it 4:1 in favour.')), [])

add('d11-2', 'Foundation', r'''
<p>Experimental design decides what you can conclude before you collect a single data point. A well-designed study with modest data beats a badly designed one with vast data, because no analysis can remove a confound built into the design.</p>
<h2>Core ideas</h2>
<h3>The three pillars (Fisher)</h3>
<ul><li><b>Randomisation:</b> assign treatments at random so unknown confounders are balanced on average. This is what licenses causal claims.</li>
<li><b>Replication:</b> independent experimental units let you estimate variability; without it you cannot separate effect from noise.</li>
<li><b>Blocking:</b> group similar units (same litter, same plate, same day) and randomise within blocks, removing nuisance variation from the comparison.</li></ul>
<p>Add <b>blinding</b> (who knows the assignment: participants, experimenters, analysts) and a pre-specified analysis plan.</p>
<h3>Controls</h3>
<p>Negative controls (no effect expected: vehicle, scrambled siRNA, non-targeting guide) detect artefacts; positive controls (known effect) prove the assay can detect one; sham procedures control for handling; internal standards control for processing. A study without controls usually cannot be interpreted.</p>
<h3>The experimental unit</h3>
<p>The smallest unit independently assigned to a treatment. If you treat a cage of five mice, the cage is the unit, not each mouse; if you split one cell culture into wells, the wells are technical replicates. Getting this wrong (pseudoreplication) is the most common statistical error in biology.</p>
<h3>Designs</h3>
<p>Completely randomised; randomised block; <b>factorial</b> (vary several factors at once: more efficient than one-at-a-time and reveals interactions); crossover (each subject gets both treatments in random order, removing between-subject variation; needs washout); split-plot; Latin squares; dose–response designs; for optimisation, response surface designs and Design of Experiments to tune many parameters with few runs.</p>
<h3>Threats</h3>
<p>Confounding (treatment coincides with batch, day, operator or plate position), selection bias, regression to the mean, order and carry-over effects, edge effects on plates, drift over time, and differential attrition. Randomise and balance these across groups; record every covariate you can.</p>
''' + P(('Three cages of mice: one cage control, one low dose, one high dose. What\'s wrong?', 'Cage is confounded with dose (n = 1 per group). Randomise animals to treatments across cages, or treat cage as a blocking factor with several cages per dose.'),
('Why is a 2×2 factorial better than testing two factors separately?', 'It uses all observations for both main effects (more power for the same n) and reveals interactions.'),
('You can only run 20 samples per day and have 60 samples in 3 groups. How do you schedule them?', 'Block by day: run a balanced mix of all three groups each day, randomising order within the day.')), ['d11-1'])

add('d11-3', 'Foundation', r'''
<p>Clear thinking about variables is the grammar of experiments: knowing what you're changing, what you're measuring, and what else could be moving at the same time.</p>
<h2>Core ideas</h2>
<h3>The main roles</h3>
<ul><li><b>Independent variable:</b> what you deliberately manipulate (dose, temperature, genotype). Its levels define your groups.</li>
<li><b>Dependent variable:</b> what you measure as the outcome (tumour volume, reaction rate, error rate).</li>
<li><b>Controlled variables:</b> held constant so they can't vary with treatment.</li>
<li><b>Confounder:</b> varies with the independent variable and also affects the outcome, so effects can't be separated.</li>
<li><b>Mediator:</b> lies on the causal path (treatment → mediator → outcome). Adjusting for it removes part of the effect you want to measure.</li>
<li><b>Moderator (effect modifier):</b> changes the size of the effect (a drug works better in younger patients): an interaction.</li>
<li><b>Covariate:</b> measured variable used to reduce noise or adjust for imbalance.</li></ul>
<h3>Causal diagrams</h3>
<p>Draw a directed acyclic graph of what causes what. Rules follow: block "back-door" paths (confounders) by adjusting for them; do <em>not</em> adjust for mediators if you want the total effect; do <em>not</em> adjust for <b>colliders</b> (variables caused by both exposure and outcome), because conditioning on them creates spurious associations. Collider bias explains many puzzling findings (selection into a study by multiple causes can invert an association).</p>
<h3>Measurement scales</h3>
<p>Nominal (categories), ordinal (ranked: pain score), interval (equal steps, arbitrary zero: °C), ratio (true zero: mass, concentration). The scale determines which statistics and plots are legitimate: you can't meaningfully average ordinal pain scores the way you average masses.</p>
<h3>Operationalisation</h3>
<p>Turn a concept ("inflammation", "cognitive load", "fitness") into a specific measurable quantity, and state it. Different operationalisations can disagree, which is why methods sections matter.</p>
''' + P(('Smoking → tar → lung cancer. Should you adjust for tar to estimate smoking\'s total effect?', 'No: tar is a mediator; adjusting for it removes the effect you want to measure.'),
('In a hospital-only sample, two unrelated diseases appear negatively correlated. Likely cause?', 'Collider bias: admission is caused by either disease, so conditioning on being admitted induces a spurious association.'),
('Classify: blood type, tumour grade I–IV, temperature in kelvin.', 'Nominal; ordinal; ratio.')), ['d11-2'])

add('d11-4', 'Core', r'''
<p>Every measurement is an estimate with uncertainty. Measurement theory covers how instruments relate numbers to reality, and how to state honestly how well you know a value.</p>
<h2>Core ideas</h2>
<h3>Validity and reliability</h3>
<p><b>Validity:</b> does the measurement capture the intended quantity? (Construct, content and criterion validity.) <b>Reliability:</b> does it give consistent results? (Test–retest, inter-rater, internal consistency.) A reliable but invalid measure is precisely wrong. Quantify agreement with intraclass correlation and Bland–Altman plots (differences against means, with limits of agreement) rather than correlation, which can be high even when two methods disagree systematically.</p>
<h3>Calibration and traceability</h3>
<p>Compare against known standards across the working range; correct offset and gain; repeat regularly to catch drift. Traceability chains your measurement to SI definitions through calibrated references.</p>
<h3>Types of uncertainty</h3>
<p>The GUM framework: <b>Type A</b> (evaluated statistically from repeated measurements: standard deviation of the mean) and <b>Type B</b> (from other information: calibration certificates, instrument specifications, judgement, often as a uniform distribution over a tolerance giving $a/\sqrt3$). Combine them in quadrature into a <b>combined standard uncertainty</b>, then multiply by a coverage factor (k = 2 for roughly 95%) to report an expanded uncertainty: $m=12.345\pm0.012$ g (k = 2).</p>
<h3>Propagation</h3>
<p>For $f(x_1,\dots,x_n)$ with independent inputs: $u_f^2=\sum\left(\frac{\partial f}{\partial x_i}\right)^2u_i^2$. Correlated inputs add covariance terms. For complex or nonlinear cases, Monte Carlo: sample inputs from their distributions and look at the spread of outputs.</p>
<h3>Resolution, significant figures and limits</h3>
<p>Resolution (smallest readable step) isn't accuracy. Report digits consistent with uncertainty (uncertainty to one or two significant figures, value rounded to match). Limit of detection and limit of quantification define the bottom of the usable range; report "&lt; LOD" rather than a meaningless number.</p>
''' + P(('Ten readings give mean 20.4 with SD 0.6. Type A standard uncertainty of the mean?', '$0.6/\\sqrt{10}=0.19$.'),
('A balance\'s certificate gives ±0.002 g (rectangular distribution). Standard uncertainty?', '$0.002/\\sqrt3=0.0012$ g.'),
('Why report Bland–Altman limits of agreement rather than the correlation between two methods?', 'Correlation measures association, not agreement: a method reading twice another correlates perfectly while disagreeing completely.')), ['d2-1', 'd1-27'])

add('d11-5', 'Core', r'''
<p>Statistical power is the probability of detecting a real effect. Underpowered studies waste resources, miss true effects and, when they do find something, exaggerate it. Planning sample size is an ethical as well as a scientific requirement.</p>
<h2>Core ideas</h2>
<h3>The four linked quantities</h3>
<p>Significance level $\alpha$ (false positive rate), power $1-\beta$ (typically 0.8 or 0.9), effect size, and sample size: fix any three and the fourth follows. For comparing two means with standardised effect size $d=\frac{\mu_1-\mu_2}{\sigma}$:</p>
$$n\approx\frac{2(z_{1-\alpha/2}+z_{1-\beta})^2}{d^2}\approx\frac{16}{d^2}\ \text{per group at }\alpha=0.05,\ 80\%\ \text{power}$$
<p>So $d=0.5$ needs ~64 per group; $d=0.2$ needs ~393. Power rises with $\sqrt n$: quadrupling the sample halves the detectable effect.</p>
<h3>Choosing the effect size</h3>
<p>Not "the effect we hope for" but the <b>smallest effect of interest</b>: the smallest difference that would change a decision or matter clinically. Pilot-study estimates are noisy and usually inflated; using them inflates optimism. Sensitivity analysis ("what effect could this n detect?") is often more honest than a guessed target.</p>
<h3>The winner's curse</h3>
<p>In low-powered studies, only large (often lucky) estimates pass the significance filter, so published effects are systematically exaggerated (Type M error) and can even have the wrong sign (Type S error). This, with publication bias, is a major driver of the replication crisis.</p>
<h3>Increasing power without more subjects</h3>
<p>Reduce measurement noise, use within-subject or paired designs, block on known sources of variability, adjust for prognostic covariates (ANCOVA), use continuous rather than dichotomised outcomes (never split a continuous variable at the median: it throws away information), improve the intervention's dose or duration, and use more efficient designs.</p>
<h3>Post-hoc "observed power"</h3>
<p>Computing power from your observed effect after a non-significant result is uninformative (it's a transformation of the p-value). Report confidence intervals instead: they show which effect sizes remain compatible with your data.</p>
''' + P(('How many per group to detect d = 0.4 at 80% power, α = 0.05 (two-sided)?', '$16/0.16=100$ per group.'),
('A trial is non-significant with a 95% CI for the difference of (−2%, +18%). Conclusion?', 'Inconclusive, not "no effect": a clinically important benefit remains compatible with the data.'),
('Why does dichotomising a continuous outcome at the median reduce power?', 'It discards information about magnitude, typically costing the equivalent of about a third of the sample.')), ['d1-27', 'd11-2'])

add('d11-6', 'Core', r'''
<p>A finding that can't be reproduced isn't yet knowledge. Large replication efforts in psychology, cancer biology and economics found that a substantial fraction of published results don't hold up, which changed how careful scientists work.</p>
<h2>Core ideas</h2>
<h3>Definitions</h3>
<ul><li><b>Reproducibility:</b> same data, same analysis → same results (a computational standard).</li>
<li><b>Replicability:</b> new data, same methods → consistent results.</li>
<li><b>Robustness:</b> same data, different reasonable analyses → same conclusion.</li>
<li><b>Generalisability:</b> does it hold in other populations, settings or species?</li></ul>
<h3>Why results fail to replicate</h3>
<p>Low power plus publication bias (positive results get published); <b>p-hacking</b> and researcher degrees of freedom (trying analyses, outcomes, exclusions and subgroups until something is significant: the "garden of forking paths"); HARKing; small samples with high variability; weak methods (unvalidated antibodies, misidentified or contaminated cell lines, batch effects); fraud (rare but damaging); and sometimes genuine biological context-dependence.</p>
<h3>Practices that help</h3>
<ul><li><b>Pre-registration</b> of hypotheses, outcomes and analysis plans; <b>registered reports</b> peer-reviewed before results exist, which removes publication bias on findings.</li>
<li>Adequate power; report effect sizes with confidence intervals rather than only p-values.</li>
<li>Open data, code and materials; version control and containers; reporting guidelines (ARRIVE for animals, CONSORT for trials, MIAME/MINSEQE for omics).</li>
<li>Validated reagents (antibody validation, cell line authentication by STR profiling), positive and negative controls, blinding and randomisation.</li>
<li>Multi-lab replication, internal replication of key findings before publishing, and specification curve or multiverse analyses showing results across reasonable analytic choices.</li></ul>
<h3>Interpreting a failed replication</h3>
<p>It doesn't automatically mean the original was wrong: differences in population, protocol or context can matter. But it shifts the burden of evidence, and pre-registered high-powered replications carry more weight than the original if the original was small and exploratory.</p>
''' + P(('A study reports p = 0.049 for the third subgroup analysed, with no pre-registration. How much weight?', 'Little: with multiple comparisons and analytic freedom, this is hypothesis-generating at best.'),
('Why do registered reports reduce publication bias?', 'Acceptance depends on the question and methods, before results are known, so null findings get published too.'),
('Your pipeline gives slightly different numbers when rerun. Name two likely causes.', 'Unseeded randomness and changed software versions (also non-deterministic parallelism or GPU operations).')), ['d11-5', 'd6-27'])

add('d11-7', 'Core', r'''
<p>Science advances by building on existing work, so finding and synthesising what's already known is a core skill. A good search prevents duplicated effort, reveals methods and pitfalls, and shows where the real gaps are.</p>
<h2>Core ideas</h2>
<h3>Types of review</h3>
<ul><li><b>Narrative review:</b> expert overview; readable but potentially selective.</li>
<li><b>Systematic review:</b> explicit question, pre-specified search strategy and inclusion criteria, systematic screening, risk-of-bias assessment, and synthesis. Reproducible by design; follows PRISMA reporting and is registered (PROSPERO).</li>
<li><b>Meta-analysis:</b> statistical pooling of effect sizes across studies, weighted by precision (fixed or random effects), with heterogeneity ($I^2$) and publication-bias checks (funnel plots, Egger's test).</li>
<li><b>Scoping review</b> (map the field) and <b>rapid review</b> (time-limited).</li></ul>
<h3>Searching effectively</h3>
<p>Translate your question into concepts (PICO works beyond clinical questions), then for each concept combine synonyms with OR and concepts with AND, using both free text and controlled vocabulary (MeSH in PubMed). Use truncation (<code>neuron*</code>), phrases and field tags. Search several databases (PubMed, Embase, Web of Science, Scopus, bioRxiv/arXiv, Google Scholar), plus <b>citation chaining</b>: follow references backward and citing papers forward (Semantic Scholar, Connected Papers). Record every query and date; save them for reproducibility.</p>
<h3>Screening and appraisal</h3>
<p>Screen titles and abstracts against criteria (ideally two independent reviewers), then full texts; record reasons for exclusion in a PRISMA flow diagram. Appraise quality with tools (RoB 2 for trials, ROBINS-I, QUADAS-2) and grade the overall certainty (GRADE). Extract data into a structured table.</p>
<h3>Tools and habits</h3>
<p>Reference managers (Zotero, Paperpile) with consistent tagging; alerts for new papers; a reading log with one-line summaries; screening tools (Rayyan); AI assistants for finding and summarising literature, used with verification of every citation and claim, since fabricated or mis-attributed references are a known failure mode.</p>
''' + P(('Build a PubMed query for exercise and depression in adults.', '("exercise"[MeSH] OR "physical activity" OR training) AND ("depressive disorder"[MeSH] OR depression) AND adult*, with filters for study type and date.'),
('A meta-analysis has $I^2=85\\%$. What does that mean for interpretation?', 'Most variation between studies exceeds chance: substantial heterogeneity, so a single pooled estimate may be misleading; explore sources (populations, doses, outcomes).'),
('An asymmetric funnel plot suggests what?', 'Possible publication bias (small negative studies missing), or genuine differences between small and large studies.')), ['d11-6'])

add('d11-8', 'Foundation', r'''
<p>Reading papers efficiently and critically is how you stay current and learn methods. Papers are written to persuade as well as inform, so active reading means separating what was done from what is claimed.</p>
<h2>Core ideas</h2>
<h3>A three-pass strategy</h3>
<ol><li><b>Five minutes:</b> title, abstract, figures and their captions, conclusions. Decide: is this relevant? What's the main claim?</li>
<li><b>Thirty minutes:</b> introduction (why), methods at a high level (what was done), results with figures (what was found), limitations. Note unfamiliar terms and techniques.</li>
<li><b>Deep read:</b> work through methods and statistics in detail, check supplementary material, try to reconstruct the analysis, and ask whether you could replicate it.</li></ol>
<h3>Questions to ask</h3>
<ul><li>What exactly was measured, in what system, with what controls? What's the sample size and experimental unit?</li>
<li>Does the design support a causal claim, or only association?</li>
<li>Are the statistics appropriate? Are effect sizes and uncertainty reported, or just p-values? Were comparisons pre-specified?</li>
<li>Do the figures show the data (points, distributions) or only summaries?</li>
<li>Does the abstract's claim match the results, or is it inflated ("may suggest" becoming "demonstrates")?</li>
<li>Who funded it; are there conflicts of interest? Are data and code available?</li></ul>
<h3>Reading figures first</h3>
<p>Figures carry the evidence. Check axes, units, error bars (what do they represent?), n, scales (log?), baselines and whether the comparison shown is the one claimed. A surprising conclusion with an unconvincing figure is usually the figure's fault.</p>
<h3>Context</h3>
<p>Check whether it's peer-reviewed or a preprint, the journal and its standards, how it fits with other literature (citing papers, corrections, retractions: check Retraction Watch and PubPeer for discussion), and whether anyone has replicated it. Build knowledge from bodies of evidence, not single papers.</p>
''' + P(('An abstract says a treatment "significantly improved outcomes"; the results show a 1.2% absolute difference with a 95% CI of (0.1%, 2.3%). Comment.', 'Statistically significant but small; whether it matters depends on costs, harms and baseline risk. Report absolute effects and NNT.'),
('Error bars are shown but not defined. Why does that matter?', 'SD, SEM and 95% CI differ by large factors; without knowing which, the figure can\'t be interpreted.'),
('Why read the figures before the discussion?', 'The discussion is interpretation; the figures are the evidence. Forming your own reading first avoids being anchored by the authors\' framing.')), ['d11-7'])

add('d11-9', 'Core', r'''
<p>Research methodology is the overall strategy linking a question to defensible conclusions: the choice of approach, design, sampling, measurement, analysis and interpretation, and the assumptions behind each.</p>
<h2>Core ideas</h2>
<h3>Matching method to question</h3>
<table><tr><th>Question type</th><th>Typical approach</th></tr>
<tr><td>What exists? How common?</td><td>descriptive studies, surveys, cross-sectional sampling</td></tr>
<tr><td>Is A associated with B?</td><td>cohort, case–control, correlational analysis</td></tr>
<tr><td>Does A cause B?</td><td>randomised experiment; otherwise quasi-experiments and causal inference</td></tr>
<tr><td>How does it work?</td><td>mechanistic experiments, perturbation, modelling</td></tr>
<tr><td>How much / what parameters?</td><td>measurement studies, model fitting</td></tr>
<tr><td>Why do people do X?</td><td>qualitative methods (interviews, ethnography), mixed methods</td></tr></table>
<h3>Quantitative, qualitative and mixed</h3>
<p>Quantitative methods measure and generalise; qualitative methods (semi-structured interviews, focus groups, thematic analysis) explore meaning, mechanism and context and are evaluated by different criteria (credibility, transferability, reflexivity, saturation). Mixed methods combine them: qualitative work to generate hypotheses and interpret surprising quantitative findings.</p>
<h3>Sampling</h3>
<p>Probability sampling (simple random, stratified, cluster, systematic) supports generalisation; convenience sampling limits it. Define the target population and the sampling frame; quantify non-response. In lab science, the equivalent questions are which cell lines, strains, donors or conditions you sample from, and whether conclusions generalise beyond them.</p>
<h3>Causal inference without randomisation</h3>
<p>Natural experiments, difference-in-differences, regression discontinuity, instrumental variables (including Mendelian randomisation), propensity scores, and target-trial emulation. Each rests on assumptions that should be stated and probed with sensitivity analyses (how strong would an unmeasured confounder need to be, an E-value?).</p>
<h3>Protocols</h3>
<p>Write the protocol before starting: question, hypotheses, design, units, sample size justification, procedures, outcome definitions, analysis plan (including handling of missing data and outliers), and stopping rules. Deviations happen; record them.</p>
''' + P(('You observe that hospitals using a new device have lower mortality. What design would support causation?', 'A randomised trial (or cluster-randomised by hospital); otherwise a quasi-experimental design such as difference-in-differences around staggered adoption, with careful confounder control.'),
('Why pre-specify how outliers will be handled?', 'Deciding after seeing the data lets the choice be driven by the desired result.'),
('A survey sampled volunteers from social media. What limits the conclusions?', 'Selection bias: respondents differ systematically from the target population, so prevalence estimates may be badly off.')), ['d11-2', 'd5-22'])

add('d11-10', 'Core', r'''
<p>Most of the time in data analysis goes on cleaning, and most analysis errors start there. Provenance, knowing where each number came from and what was done to it, is what makes results trustworthy and auditable.</p>
<h2>Core ideas</h2>
<h3>Cleaning workflow</h3>
<ol><li><b>Profile first:</b> row and column counts, types, ranges, distributions, missingness patterns, duplicates, unique values of categoricals.</li>
<li><b>Validate against expectations:</b> physically possible ranges (negative concentrations, ages over 120), referential integrity (every sample has a patient), unit consistency, date sanity, category spellings.</li>
<li><b>Fix systematically, not by hand:</b> write code for every correction so it's repeatable and reviewable. Never edit the raw file.</li>
<li><b>Handle missing data</b> deliberately (see the ML lesson): understand the mechanism, document the choice.</li>
<li><b>Outliers:</b> investigate before deleting; distinguish data-entry errors from real extreme values. Pre-specify rules.</li>
<li><b>Document decisions</b> and how many records each step affected.</li></ol>
<h3>Common traps</h3>
<p>Spreadsheet auto-conversion (gene symbols into dates; leading zeros lost), encoding problems, silent type coercion, mixed units (mg/dL and mmol/L), ambiguous date formats, duplicate IDs, merged cells and multi-row headers, and joins that silently duplicate or drop rows (always check row counts before and after a merge).</p>
<h3>Provenance</h3>
<p>Record the chain from instrument to figure: raw files with checksums, acquisition metadata, software and versions, parameters, random seeds, and who did what when. Keep raw data read-only, write derived data to separate files, and make every derived file reproducible by rerunning code (workflow managers help). Tools: validation libraries (Pandera, Great Expectations), data versioning (DVC), electronic lab notebooks, and standard metadata (FAIR principles: findable, accessible, interoperable, reusable).</p>
<h3>Tidy structure</h3>
<p>One variable per column, one observation per row, one table per unit type; consistent names (no spaces or special characters); explicit units in names or a data dictionary. A data dictionary describing every field is the single most useful document for a shared dataset.</p>
''' + P(('A merge of 1000 samples with a metadata table yields 1240 rows. What happened?', 'Duplicate keys in the metadata created a one-to-many join; deduplicate or fix the key.'),
('Why keep raw data read-only?', 'So any mistake in processing is recoverable and the full chain from raw to result can be rerun and audited.'),
('A column mixes "1.5", "1,5" and "&lt;0.1". How would you handle it?', 'Parse with explicit rules: normalise the decimal separator, and treat below-detection values as censored (flag them) rather than coercing to a number.')), ['d6-27', 'd11-6'])
