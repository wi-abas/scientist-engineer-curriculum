L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-25', 'Core', r'''
<p>Two AI models are tested on a famous benchmark: one scores 88.4%, the other 87.9%. Which should your hospital use to summarise patient notes? Possibly neither, and the scores barely help you decide. The difference may be within the noise. The benchmark's questions may have leaked into one model's training data. And multiple-choice science questions are not patient notes. Evaluation tells you whether a model is good enough <em>for its purpose</em>; benchmarks let people compare models on a shared task. Both are easy to misread and easy to game. Designing evaluations that actually predict real-world performance is one of the most important and most underrated skills in applied AI.</p>

<h2>Core ideas</h2>

<h3>1. Start from the use case, not the leaderboard</h3>
<p>Before building anything, write down the task, who will use it, what inputs it will really see, which failures are tolerable and which are dangerous, and what "good enough" means. Then collect a set of realistic examples, including hard cases and edge cases, with the correct answers or a grading rubric. This <b>evaluation set</b> is your most valuable asset: keep it versioned, and keep it separate from anything used for training or for tuning prompts, or it stops measuring anything.</p>

<h3>2. Ways to score outputs</h3>
<ul>
<li><b>Automatic exact metrics:</b> accuracy, F1, exact match for maths answers, and <b>pass@k</b> for code (the fraction of problems where at least one of $k$ generated programs passes the unit tests). Cheap and objective, but only possible when answers can be checked mechanically.</li>
<li><b>Overlap metrics</b> such as BLEU and ROUGE count shared words between a generated text and a reference. They are weak proxies: a correct paraphrase scores low, and a fluent text with one crucial error scores high.</li>
<li><b>Model-graded evaluation:</b> a strong language model grades outputs against a rubric. Scalable, but judges have biases: they tend to prefer longer answers, the answer shown first, and text in their own style. Validate the judge against human ratings on a sample, compare pairs rather than score in isolation, and swap the order to cancel position bias.</li>
<li><b>Human evaluation:</b> experts rate outputs or choose between pairs. Slow and costly, but needed for anything subtle, and the reference that other methods are checked against.</li>
<li><b>Online evaluation:</b> after deployment, A/B tests and real outcomes (did users accept the suggestion? did the error rate fall?).</li>
</ul>

<h3>3. Public benchmarks and what they measure</h3>
<p>Benchmarks are shared test sets for comparing models: broad knowledge (MMLU-style multiple choice), hard graduate-level science (GPQA), competition maths, real software engineering (SWE-bench: fix actual GitHub issues so that the tests pass), and agentic tasks that require many steps with tools or a computer. In vision, ImageNet and COCO; in biology, CASP for protein structure prediction. <b>Arena</b>-style leaderboards rank models by crowdsourced pairwise preferences between anonymous responses. Each benchmark measures something narrow; a model's profile across several says more than any single number.</p>

<h3>4. How benchmark numbers mislead</h3>
<ul>
<li><b>Contamination.</b> Benchmark questions published on the internet can end up in training data, so the model may have memorised answers. Signs: the model completes questions word for word, or does much better on the original questions than on freshly written equivalents.</li>
<li><b>Saturation.</b> When top models all score 90% or more, the remaining errors are often mislabelled items, and differences stop meaning anything.</li>
<li><b>Goodhart's law:</b> "when a measure becomes a target, it ceases to be a good measure". Tuning heavily for a benchmark improves the benchmark more than the underlying skill.</li>
<li><b>Prompt and setting sensitivity.</b> Scores can shift several points with formatting, the number of examples given, or sampling settings. Comparisons are only fair under identical, reported settings.</li>
<li><b>Mismatch.</b> The benchmark's tasks and data rarely match your use case.</li>
</ul>

<h3>5. Is the difference real? Statistics of small test sets</h3>
<p>A score on $n$ items is an estimate. For accuracy $p$, its standard error is $\sqrt{p(1-p)/n}$, and a 95% interval is about two standard errors either side. On 200 questions at 82%, that is $\pm5.4$ points, so 82% versus 85% is not a demonstrated difference. Ways to tighten comparisons: use more items; compare two models on the <em>same</em> items (a paired comparison, counting only the items where they disagree, removes much of the noise); and for randomly sampled outputs, run several times and report the spread.</p>

<h3>6. Beyond accuracy</h3>
<p>A model good enough on average may still fail where it matters. Also evaluate: <b>calibration</b> (do stated confidences match reality?); <b>robustness</b> to typos, rephrasing and distribution shift; <b>fairness</b>, meaning performance broken down by subgroup (age, sex, language, site), because an average can hide a group the model fails; <b>latency and cost</b>; <b>safety</b> (declining harmful requests without refusing harmless ones); and <b>consistency</b> across repeated runs.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a confidence interval</b>
<p>A model scores 82% on a 200-question test. 95% interval?</p>
<p>SE $=\sqrt{0.82\times0.18/200}=0.027$, so about $82\pm5.4$%: 77% to 87%. A rival at 85% is within the noise.</p></div>
<div class="ex"><b>Example 2: paired comparison</b>
<p>On 500 shared questions, models A and B agree on 460. Of the 40 disagreements, A is right on 26 and B on 14. Is A better?</p>
<p>Under "no difference", each disagreement is a coin flip: expected 20 each, standard deviation $\sqrt{40\times0.25}=3.2$. A's 26 is 1.9 standard deviations above 20, borderline at the usual 5% threshold. More items are needed before claiming a difference, even though the paired view is far more sensitive than comparing two separate 95% intervals.</p></div>
<div class="ex"><b>Example 3: subgroup breakdown</b>
<p>A skin-lesion model has 90% accuracy overall: 93% on 900 light-skin images and 63% on 100 dark-skin images. What does the average hide?</p>
<p>Overall $=\frac{0.93\times900+0.63\times100}{1000}=0.90$. The small group's much worse performance barely moves the average. Always report results per subgroup, and collect more data for underrepresented groups.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Choosing a model by leaderboard rank</b> without testing on your own task.</li>
<li><b>Tuning prompts on the evaluation set,</b> then reporting results on it.</li>
<li><b>Trusting an LLM judge without checking it</b> against human ratings.</li>
<li><b>Reporting one number</b> with no interval, no settings and no subgroup breakdown.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why should the evaluation set be built before the system?</li>
<li>What biases do LLM judges have, and how can you reduce them?</li>
<li>What is benchmark contamination, and how can you detect it?</li>
<li>Why is a paired comparison more sensitive than two separate scores?</li>
<li>Why can a good average hide a serious failure?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A model scores 82% on a 200-question test. Approximate 95% interval?</p><details><summary>Show solution</summary><p>SE $=\sqrt{0.82\times0.18/200}=0.027$: about 77% to 87%.</p></details></div>
<div class="prob"><p>An LLM judge prefers longer answers regardless of quality. How might you detect and reduce this?</p><details><summary>Show solution</summary><p>Compare judge scores with human labels across answer lengths; add rubric guidance, use length-controlled comparisons, or penalise verbosity.</p></details></div>
<div class="prob"><p>How can you test for benchmark contamination?</p><details><summary>Show solution</summary><p>Search training data for test items; compare performance on the original items with freshly written or perturbed equivalents; check whether the model completes test questions word for word.</p></details></div>
<div class="prob"><p>How many test items do you need for a 95% interval of $\pm2$ points at about 80% accuracy?</p><details><summary>Show solution</summary><p>$n=\frac{1.96^2\times0.8\times0.2}{0.02^2}\approx1{,}537$.</p></details></div>
<div class="prob"><p>A code model generates 10 solutions per problem; on 30% of problems at least one passes the tests. What metric is this, and why is it optimistic for real use?</p><details><summary>Show solution</summary><p>pass@10 = 30%. In use you usually get one attempt (or need a way to pick the right one), so pass@1 is more realistic.</p></details></div>
<div class="prob"><p>Why does a top-model score of 98% on an old benchmark tell you little?</p><details><summary>Show solution</summary><p>The benchmark is saturated: remaining errors may be label noise, differences are within the noise, and contamination is likely after years online.</p></details></div>
</div>
''', ['d7-7'])
