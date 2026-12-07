L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-27', 'Core', r'''
<p>A new drug is given to 16 patients and their blood pressure falls by an average of 6 mmHg. Does the drug work? Blood pressure jumps around by several mmHg from day to day anyway, so perhaps these 16 people just happened to have good days. To decide, you need to know how big a fall chance alone would typically produce, and then judge whether 6 mmHg is out of the ordinary. That is the whole idea of a hypothesis test. A confidence interval asks the companion question: given the noise, what range of true effects is compatible with what we saw? These two tools appear in nearly every experimental paper, and they are misread so often that understanding exactly what they say, and what they do not, is one of the most useful things a scientist can learn.</p>

<h2>Core ideas</h2>

<h3>1. The logic: assume no effect, then measure the surprise</h3>
<p>A hypothesis test is an argument by contradiction, with uncertainty instead of certainty. You set up a <b>null hypothesis</b> $H_0$, the boring explanation: the drug does nothing, the coin is fair, the two groups are the same. The <b>alternative</b> $H_1$ is that there is an effect. Then you ask: if $H_0$ were true, how surprising would data like mine be? If the answer is "very surprising", that counts against $H_0$.</p>
<p>The steps are:</p>
<ol>
<li>Choose a <b>test statistic</b>: a number measuring how far the data are from what $H_0$ predicts, in units of the expected noise.</li>
<li>Work out its distribution assuming $H_0$ is true (the <b>null distribution</b>).</li>
<li>Compute the <b>p-value</b>: the probability, under $H_0$, of a statistic at least as extreme as the one observed.</li>
<li>If $p$ is below a threshold $\alpha$ chosen in advance (often 0.05), <b>reject</b> $H_0$; otherwise you "fail to reject" it.</li>
</ol>

<h3>2. Building a test statistic from scratch: is the coin fair?</h3>
<p>Flip a coin 100 times and get 60 heads. Under $H_0$ ($p=0.5$), the number of heads is Binomial(100, 0.5), with mean $np=50$ and SD $\sqrt{np(1-p)}=5$. By the central limit theorem it is close to normal. So the observed 60 is</p>
$$z=\frac{60-50}5=2$$
<p>standard deviations above what $H_0$ predicts. How often would a fair coin land 2 or more SDs from 50 in <em>either</em> direction? About 4.6% of the time (the two tails beyond $\pm2$). So $p\approx0.046$. Just under 0.05: modest evidence against fairness. The pattern "(observed − expected) ÷ standard error" is the template for most tests.</p>

<h3>3. The t-test: when you must estimate the noise too</h3>
<p>For the drug, the null says the true mean change is $\mu=0$. The statistic is the observed mean divided by its standard error, $\mathrm{SE}=\frac s{\sqrt n}$. With mean fall 6 mmHg and SD 10 in 16 patients: $\mathrm{SE}=\frac{10}4=2.5$ and $t=\frac6{2.5}=2.4$.</p>
<p>Why "$t$" rather than $z$? We used the sample SD $s$, which is itself uncertain with only 16 people. Sometimes $s$ comes out too small by chance, making $t$ too large. William Gosset (writing as "Student" at the Guinness brewery, 1908) worked out the exact distribution of $t$ under $H_0$: the <b>t distribution</b>, a bell curve with heavier tails than the normal, depending on the degrees of freedom $n-1$. With 15 degrees of freedom, the two-sided p-value for $t=2.4$ is about 0.03. With large samples, $s$ is reliable and the t distribution becomes the normal.</p>
<p>Variants follow the same template. A <b>two-sample t-test</b> compares two group means: $t=\frac{\bar x_1-\bar x_2}{\mathrm{SE}}$ with $\mathrm{SE}=\sqrt{\frac{s_1^2}{n_1}+\frac{s_2^2}{n_2}}$ (variances of independent quantities add). Welch's version does not assume equal variances and is the safe default. A <b>paired t-test</b>, for before/after measurements on the same people, works on the differences, removing person-to-person variation and gaining a lot of power.</p>

<h3>4. Permutation tests: the null distribution by brute force</h3>
<p>If $H_0$ says treatment makes no difference, then the labels "treatment" and "control" are arbitrary: any patient's value would have been the same under either label. So shuffle the labels at random, recompute the difference in means, and repeat 10,000 times. The shuffled differences show exactly what chance produces. The p-value is the fraction of shuffles at least as extreme as the real one. This makes the logic of testing concrete, needs almost no assumptions, and takes a few lines of code. Rank-based tests (Mann–Whitney, Wilcoxon) and the chi-squared test for counts in categories are other standard tools built on the same idea.</p>

<h3>5. What a p-value is not</h3>
<p>The p-value is $P(\text{data this extreme}\mid H_0)$. It is <b>not</b> $P(H_0\mid\text{data})$, the probability that the null is true. That is the same conditional swap as in Bayes' theorem, and getting from one to the other needs a prior. If you test many long-shot hypotheses, most "significant" results can be false even at $p&lt;0.05$, just as most positive tests for a rare disease can be false.</p>
<p>A p-value also does not measure the <b>size</b> of an effect. With 100,000 patients, a fall of 0.2 mmHg could give $p=0.001$: real, but medically useless. And $p=0.07$ is not evidence that there is no effect; it may just mean the study was too small to tell. The 0.05 threshold is a convention, not a law of nature.</p>

<h3>6. Two kinds of error, and power</h3>
<p>A test can go wrong in two ways. A <b>Type I error</b> (false positive) rejects a true $H_0$; by design it happens with probability $\alpha$. A <b>Type II error</b> (false negative) fails to detect a real effect; its probability is $\beta$. The <b>power</b>, $1-\beta$, is the chance of detecting an effect that is really there.</p>
<p>Power grows with the effect size, with the sample size (since SE shrinks as $\frac1{\sqrt n}$) and with lower noise, and shrinks if you make $\alpha$ stricter. Plan sample size before the experiment so that power is high (often 80%) for the smallest effect you care about. Underpowered studies are doubly bad: they usually miss real effects, and when they do cross the threshold it is often because noise happened to inflate the estimate, so published effects from small studies tend to be exaggerated.</p>

<h3>7. Confidence intervals: the range of plausible values</h3>
<p>Since $\bar x$ is approximately normal around $\mu$ with SD equal to SE, it lands within 1.96 SE of $\mu$ in 95% of studies. Turn that around: in 95% of studies, $\mu$ lies within 1.96 SE of $\bar x$. So the interval</p>
$$\bar x\pm t^*\,\mathrm{SE}\qquad(t^*\approx1.96\text{ for large }n)$$
<p>is a <b>95% confidence interval</b>. For small samples, $t^*$ comes from the t distribution (2.13 for 15 degrees of freedom). For the drug: $6\pm2.13\times2.5=(0.7,\;11.3)$ mmHg.</p>
<p>What does "95%" mean? The procedure captures the true value in 95% of repeated studies. Any particular interval either contains $\mu$ or does not; the 95% describes the method's track record. An interval is more informative than a p-value: it shows the size of the effect and the uncertainty together. The drug's interval says the effect is probably real (0 is outside) but could be anywhere from negligible to large. And the two tools agree: a 95% interval excludes 0 exactly when the two-sided test rejects at $\alpha=0.05$.</p>

<h3>8. Many tests at once</h3>
<p>Test 20 true null hypotheses at $\alpha=0.05$ and you expect one false positive. A genomics study testing 20,000 genes would produce about 1000 false "hits" from chance alone. Two standard fixes: the <b>Bonferroni correction</b> tests each at $\frac\alpha m$ for $m$ tests, which guarantees a low chance of <em>any</em> false positive but sacrifices power; and the <b>Benjamini–Hochberg</b> procedure controls the <b>false discovery rate</b>, the expected fraction of hits that are false, which is the standard in gene expression studies. <b>p-hacking</b>, trying different analyses, subgroups or outcome measures until one gives $p&lt;0.05$, is the same problem hidden from view. Preregistering the analysis plan prevents it.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the drug trial</b><p>16 patients, mean fall 6 mmHg, SD 10. Test $H_0:\mu=0$ and give a 95% interval.</p>
<p>$\mathrm{SE}=\frac{10}{\sqrt{16}}=2.5$, $t=2.4$, 15 degrees of freedom, two-sided $p\approx0.03$. Reject at 0.05. 95% CI: $6\pm2.13\times2.5=(0.7,\;11.3)$ mmHg. Without a control group, though, the fall could also reflect regression to the mean or a placebo effect; the test only rules out pure chance.</p></div>

<div class="ex"><b>Example 2: comparing two groups</b><p>Plants with fertiliser ($n=25$): mean height 32 cm, SD 5. Without ($n=25$): 29 cm, SD 5. Is the difference significant?</p>
<p>$\mathrm{SE}=\sqrt{\frac{25}{25}+\frac{25}{25}}=\sqrt2\approx1.41$. $t=\frac3{1.41}\approx2.1$, roughly 48 degrees of freedom, $p\approx0.04$. 95% CI for the difference: $3\pm2.01\times1.41=(0.2,\;5.8)$ cm.</p></div>

<div class="ex"><b>Example 3: how big a sample?</b><p>In Example 2, how many plants per group would give an SE for the difference of 0.75 cm, so that a 3 cm effect gives $t\approx4$?</p>
<p>$\mathrm{SE}=\sqrt{\frac{2\times25}n}=0.75\Rightarrow\frac{50}n=0.5625\Rightarrow n\approx89$ per group. Doubling $t$ needed nearly 4 times the sample size, again the $\frac1{\sqrt n}$ law.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>"p = 0.03 means a 3% chance the null is true."</b> No: it is the chance of data this extreme <em>if</em> the null is true.</p>
<p><b>Equating significance with importance.</b> Always report the effect size and its interval.</p>
<p><b>"Not significant, so no effect."</b> Absence of evidence is not evidence of absence, especially in small studies.</p>
<p><b>Using an unpaired test for paired data.</b> It throws away the within-subject comparison and loses power.</p>
<p><b>Testing many things and reporting the winner.</b> Correct for multiple comparisons, and decide the analysis in advance.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Describe the logic of a hypothesis test as a proof by contradiction.</li>
<li>Why does using the sample SD lead to the t distribution instead of the normal?</li>
<li>Why is a p-value not the probability that the null hypothesis is true?</li>
<li>What four things determine a test's power?</li>
<li>What exactly does the "95%" in a 95% confidence interval refer to?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A coin gives 60 heads in 100 flips. Test fairness with the normal approximation.</p><details><summary>Show solution</summary><p>Under $H_0$: mean 50, SD 5. $z=2$, two-sided $p\approx0.046$. Borderline evidence of bias.</p></details></div>
<div class="prob"><p>A sample of 36 has mean 52 and SD 6. Give an approximate 95% CI for $\mu$.</p><details><summary>Show solution</summary><p>$\mathrm{SE}=1$. $52\pm1.96\approx(50.0,\;54.0)$.</p></details></div>
<div class="prob"><p>You test 1000 genes, none truly changed, at $\alpha=0.05$. How many hits do you expect? With Bonferroni?</p><details><summary>Show solution</summary><p>About 50. Bonferroni uses $\alpha=0.00005$ per test, giving about 0.05 expected hits, so most likely none.</p></details></div>
<div class="prob"><p>Study A: $n=20$, $p=0.04$. Study B: $n=20{,}000$, $p=0.04$. Which effect is likely larger?</p><details><summary>Show solution</summary><p>A. Reaching the same p-value with a far smaller sample requires a much bigger effect. B may be statistically significant but practically tiny.</p></details></div>
<div class="prob"><p>Why is "the 95% CI is (2, 8), so there is a 95% probability $\mu$ is between 2 and 8" technically wrong in frequentist terms?</p><details><summary>Show solution</summary><p>$\mu$ is fixed; this interval either contains it or not. The 95% describes how often the method captures $\mu$ over repeated studies. (A Bayesian credible interval does make the probability statement, given a prior.)</p></details></div>
<div class="prob"><p>Ten people's reaction time is measured before and after coffee. The differences have mean $-15$ ms and SD 20 ms. Compute $t$ for a paired test.</p><details><summary>Show solution</summary><p>$\mathrm{SE}=\frac{20}{\sqrt{10}}\approx6.3$, $t\approx-2.37$ with 9 degrees of freedom, $p\approx0.04$.</p></details></div>
<div class="prob"><p>A study has 50% power for the true effect. If it is repeated, what is the chance that it reaches significance both times?</p><details><summary>Show solution</summary><p>$0.5\times0.5=0.25$. Low power makes results hard to replicate even when the effect is real.</p></details></div>
<div class="prob"><p>A researcher measures 10 outcomes and reports the one with $p=0.03$. What is the chance of at least one $p&lt;0.05$ if all nulls are true and outcomes independent?</p><details><summary>Show solution</summary><p>$1-0.95^{10}\approx0.40$. The reported p-value badly overstates the evidence.</p></details></div>
</div>
''', ['d1-26'])
