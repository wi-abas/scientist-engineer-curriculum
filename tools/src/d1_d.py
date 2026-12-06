L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-23', 'Core', r'''
<p>Probability is the mathematics of uncertainty. Science is built on noisy measurements, biology on random mutations, physics at small scales on intrinsically random events, and machine learning on predicting likely outcomes. Probability is the common language.</p>

<h2>Core ideas</h2>
<h3>Sample spaces and events</h3>
<p>The <b>sample space</b> $\Omega$ is the set of all possible outcomes; an <b>event</b> is a subset. Roll a die: $\Omega=\{1,\dots,6\}$, "even" $=\{2,4,6\}$.</p>

<h3>The axioms (Kolmogorov)</h3>
<ol><li>$P(A)\ge0$</li><li>$P(\Omega)=1$</li><li>For mutually exclusive events, $P(A\cup B)=P(A)+P(B)$.</li></ol>
<p>Everything else is derived: $P(A^c)=1-P(A)$; $P(A\cup B)=P(A)+P(B)-P(A\cap B)$ (inclusion–exclusion, subtract the double-counted overlap).</p>

<h3>Counting</h3>
<p>When outcomes are equally likely, $P(A)=\frac{|A|}{|\Omega|}$, so probability becomes counting. Ordered selections of $k$ from $n$: $\frac{n!}{(n-k)!}$. Unordered: $\binom nk=\frac{n!}{k!(n-k)!}$. (Full treatment in the combinatorics lesson.)</p>

<h3>Independence</h3>
<p>$A$ and $B$ are independent if $P(A\cap B)=P(A)P(B)$: knowing one tells you nothing about the other. Independence is an assumption you must justify. Many famous errors (the 2008 mortgage crisis, the Sally Clark court case) came from multiplying probabilities of events that weren't independent.</p>

<h3>The complement trick</h3>
<p>"At least one" problems are almost always easier as $1-P(\text{none})$. Chance of at least one six in four rolls: $1-(5/6)^4\approx0.518$.</p>

<h3>Interpretations</h3>
<p><b>Frequentist:</b> probability is the long-run frequency in repeated trials. <b>Bayesian:</b> probability is a degree of belief, updated by evidence. The maths is the same; the interpretation changes how you do statistics. Both are used in science.</p>

<h3>Law of large numbers</h3>
<p>The average of many independent trials converges to the expected value. That's why casinos always win, why insurance works, and why Monte Carlo simulation works: estimate a probability by simulating it many times and counting.</p>

<h3>The birthday problem: intuition is bad at this</h3>
<p>With 23 people, the chance two share a birthday is over 50%. $P(\text{all different})=\frac{365}{365}\cdot\frac{364}{365}\cdots\frac{343}{365}\approx0.493$. There are $\binom{23}{2}=253$ pairs, each a chance for a match. This is also why hash collisions happen sooner than you'd expect.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A system has three independent components that each fail with probability 0.1. It works if at least two work. Probability it works?</p>
<p>All three work: $0.9^3=0.729$. Exactly two: $3\times0.9^2\times0.1=0.243$. Total $0.972$. (Triple redundancy cut the failure rate from 10% to 2.8%.)</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Two dice: probability the sum is 7? At least 10?</p><details><summary>Show solution</summary><p>6/36 = 1/6. Sums 10, 11, 12: 3 + 2 + 1 = 6 outcomes, 1/6.</p></details></div>
<div class="prob"><p>$P(A)=0.5$, $P(B)=0.4$, $P(A\cup B)=0.7$. Are $A$ and $B$ independent?</p><details><summary>Show solution</summary><p>$P(A\cap B)=0.5+0.4-0.7=0.2=0.5\times0.4$. Yes.</p></details></div>
<div class="prob"><p>A 5-card hand from 52. Probability of exactly 2 aces?</p><details><summary>Show solution</summary><p>$\binom42\binom{48}{3}/\binom{52}{5}=6\cdot17296/2598960\approx0.040$.</p></details></div>
<div class="prob"><p>A test has a 1% false-alarm rate. Run on 200 independent healthy samples, what's the chance of at least one false alarm?</p><details><summary>Show solution</summary><p>$1-0.99^{200}\approx0.866$. This is the multiple-comparisons problem in miniature.</p></details></div>
<div class="prob"><p>How many people do you need for a >50% chance that someone shares <em>your</em> birthday?</p><details><summary>Show solution</summary><p>$1-(364/365)^n&gt;0.5\Rightarrow n&gt;\ln0.5/\ln(364/365)\approx253$.</p></details></div>
</div>
''', ['d1-1'])

add('d1-24', 'Core', r'''
<p>Conditional probability is how you update on information. Bayes' theorem is the rule for reversing a conditional, from "probability of the evidence given the cause" to "probability of the cause given the evidence". It's the basis of medical diagnosis, spam filters, scientific inference and much of machine learning.</p>

<h2>Core ideas</h2>
<h3>Conditional probability</h3>
$$P(A\mid B)=\frac{P(A\cap B)}{P(B)}$$
<p>Read it as: restrict the world to cases where $B$ happened, and ask what fraction of those also have $A$. Rearranged, it's the multiplication rule: $P(A\cap B)=P(A\mid B)P(B)$.</p>
<p>$P(A\mid B)$ and $P(B\mid A)$ are different. The probability that a person is a basketball player given they're 2 m tall is high; the probability that a basketball player is 2 m tall is much lower. Confusing them is called the <b>prosecutor's fallacy</b>.</p>

<h3>The law of total probability</h3>
<p>If $B_1,\dots,B_n$ partition the space: $P(A)=\sum_iP(A\mid B_i)P(B_i)$. Split by cases, then add.</p>

<h3>Bayes' theorem</h3>
$$P(H\mid E)=\frac{P(E\mid H)\,P(H)}{P(E)}$$
<p>Vocabulary: $P(H)$ is the <b>prior</b> (belief before evidence), $P(E\mid H)$ the <b>likelihood</b> (how well the hypothesis predicts the evidence), $P(H\mid E)$ the <b>posterior</b>. $P(E)$ normalises, computed with total probability.</p>
<p>The odds form is easier to use in your head: posterior odds = prior odds × likelihood ratio.</p>

<h3>Base rates matter enormously</h3>
<p>Below, a disease affects 1% of people and a test is 95% sensitive and 95% specific. Of 1000 people, about 10 are sick (9–10 test positive) and 990 healthy (about 50 test positive by mistake). So a positive result means only about a 16% chance of disease. Move the sliders to see how the base rate dominates:</p>
<div class="viz" data-viz="bayes"></div>
<p>This is why screening tests for rare conditions are followed by a confirmatory test, why rare-event detectors (fraud, terrorism) are flooded with false positives, and why a single "significant" result from a low-prior hypothesis is weak evidence.</p>

<h3>Sequential updating</h3>
<p>Today's posterior becomes tomorrow's prior. A second independent positive test: prior odds $\frac{0.161}{0.839}$, times likelihood ratio $\frac{0.95}{0.05}=19$, gives odds 3.65, probability 78%.</p>

<h3>Where you'll meet it</h3>
<ul><li><b>Naive Bayes</b> classifiers: multiply likelihoods of each word given "spam".</li>
<li><b>Bayesian statistics:</b> compute a full posterior distribution over parameters.</li>
<li><b>Kalman filters</b> in robotics and GPS: Bayes' rule for Gaussian beliefs, updated every timestep.</li>
<li><b>Variant calling</b> in genomics: is this base a real mutation or a sequencing error?</li></ul>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Factory A makes 60% of parts with a 2% defect rate; factory B makes 40% with a 5% rate. A part is defective. Probability it came from B?</p>
<p>$P(D)=0.6(0.02)+0.4(0.05)=0.032$. $P(B\mid D)=\frac{0.4\times0.05}{0.032}=0.625$.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A family has two children, at least one a girl. Probability both are girls?</p><details><summary>Show solution</summary><p>Equally likely: GG, GB, BG (BB excluded). 1/3.</p></details></div>
<div class="prob"><p>A spam filter: 30% of email is spam. "Free" appears in 40% of spam and 5% of normal email. An email contains "free". Probability it's spam?</p><details><summary>Show solution</summary><p>$\frac{0.3\times0.4}{0.3\times0.4+0.7\times0.05}=\frac{0.12}{0.155}\approx0.774$.</p></details></div>
<div class="prob"><p>Show that if $A$ and $B$ are independent, $P(A\mid B)=P(A)$.</p><details><summary>Show solution</summary><p>$P(A\mid B)=\frac{P(A)P(B)}{P(B)}=P(A)$.</p></details></div>
<div class="prob"><p>A rare disease (1 in 10,000) has a test with 99% sensitivity and 99% specificity. Posterior after a positive?</p><details><summary>Show solution</summary><p>$\frac{0.99\times0.0001}{0.99\times0.0001+0.01\times0.9999}\approx0.0098$. Under 1%.</p></details></div>
<div class="prob"><p>Monty Hall: you pick door 1; the host, who knows where the car is, opens door 3 showing a goat. Should you switch?</p><details><summary>Show solution</summary><p>Yes. If the car is behind 1 (prob 1/3), the host opens 2 or 3 at random; if behind 2 (1/3), he must open 3. $P(\text{car at }2\mid\text{opens }3)=\frac{1/3\cdot1}{1/3\cdot1/2+1/3\cdot1}=\frac23$.</p></details></div>
</div>
''', ['d1-23'])

add('d1-25', 'Core', r'''
<p>A random variable turns random outcomes into numbers, and its distribution describes how likely each value is. Knowing a handful of standard distributions, and when each one arises, lets you model radioactive decay, gene expression counts, measurement noise, waiting times and much more.</p>

<h2>Core ideas</h2>
<h3>Discrete and continuous</h3>
<p>A <b>discrete</b> random variable has a probability mass function $p(x)=P(X=x)$. A <b>continuous</b> one has a probability density $f(x)$, with $P(a\le X\le b)=\int_a^bf(x)\,dx$. A density isn't a probability; it can exceed 1. The <b>CDF</b> $F(x)=P(X\le x)$ works for both.</p>

<h3>Expectation and variance</h3>
$$E[X]=\sum xp(x)\;\text{or}\;\int xf(x)\,dx\qquad\text{Var}(X)=E[(X-\mu)^2]=E[X^2]-(E[X])^2$$
<p>The mean is the balance point; the standard deviation $\sigma=\sqrt{\text{Var}}$ is the typical spread in the same units as $X$. Rules: $E[aX+b]=aE[X]+b$; $E[X+Y]=E[X]+E[Y]$ always; $\text{Var}(aX+b)=a^2\text{Var}(X)$; $\text{Var}(X+Y)=\text{Var}X+\text{Var}Y$ if independent.</p>

<h3>The distributions to know</h3>
<table><tr><th>Distribution</th><th>Models</th><th>Mean, variance</th></tr>
<tr><td>Bernoulli($p$)</td><td>one yes/no trial</td><td>$p$, $p(1-p)$</td></tr>
<tr><td>Binomial($n,p$)</td><td>successes in $n$ independent trials: $\binom nkp^k(1-p)^{n-k}$</td><td>$np$, $np(1-p)$</td></tr>
<tr><td>Poisson($\lambda$)</td><td>counts of rare events in a fixed interval: $\frac{\lambda^ke^{-\lambda}}{k!}$. Mutations, decays per second, photons</td><td>$\lambda$, $\lambda$</td></tr>
<tr><td>Geometric</td><td>trials until first success</td><td>$1/p$</td></tr>
<tr><td>Uniform($a,b$)</td><td>"equally likely anywhere"</td><td>$\frac{a+b}2$, $\frac{(b-a)^2}{12}$</td></tr>
<tr><td>Exponential($\lambda$)</td><td>waiting time between Poisson events; memoryless</td><td>$1/\lambda$, $1/\lambda^2$</td></tr>
<tr><td>Normal($\mu,\sigma^2$)</td><td>sums of many small effects; measurement noise</td><td>$\mu$, $\sigma^2$</td></tr>
<tr><td>Negative binomial</td><td>overdispersed counts (variance &gt; mean), e.g. RNA-seq reads</td><td></td></tr>
<tr><td>Log-normal</td><td>products of many factors: incomes, cell sizes</td><td></td></tr></table>

<h3>The normal distribution and the central limit theorem</h3>
$$f(x)=\frac{1}{\sigma\sqrt{2\pi}}e^{-\frac{(x-\mu)^2}{2\sigma^2}}$$
<p>The <b>central limit theorem</b>: the sum (or average) of many independent random variables with finite variance is approximately normal, whatever their own distributions. That's why the bell curve is everywhere, and why averages of measurements have Gaussian error bars. The average of $n$ samples has standard deviation $\sigma/\sqrt n$: to halve your error, take four times as much data.</p>
<div class="viz" data-viz="normal"></div>
<p>Standardise with $z=\frac{x-\mu}{\sigma}$. The 68–95–99.7 rule: within 1, 2, 3 standard deviations. Particle physics demands "5 sigma" (a 1 in 3.5 million chance under the null) to claim a discovery.</p>

<h3>Joint distributions, covariance and correlation</h3>
<p>$\text{Cov}(X,Y)=E[(X-\mu_X)(Y-\mu_Y)]$; correlation $\rho=\frac{\text{Cov}}{\sigma_X\sigma_Y}\in[-1,1]$ measures linear association. Independent implies uncorrelated, but not the reverse: $Y=X^2$ with symmetric $X$ is uncorrelated but completely dependent.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A Geiger counter records on average 3 counts per second. Probability of zero counts in a second? Of more than 5?</p>
<p>Poisson(3): $P(0)=e^{-3}\approx0.050$. $P(\le5)=e^{-3}(1+3+4.5+4.5+3.375+2.025)=0.916$, so $P(&gt;5)\approx0.084$.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A fair coin is flipped 10 times. $P(\text{exactly 7 heads})$?</p><details><summary>Show solution</summary><p>$\binom{10}{7}/2^{10}=120/1024\approx0.117$.</p></details></div>
<div class="prob"><p>$X\sim N(100,15^2)$. Find $P(X&gt;130)$.</p><details><summary>Show solution</summary><p>$z=2$; $P\approx0.0228$.</p></details></div>
<div class="prob"><p>Compute $E[X]$ and $\text{Var}(X)$ for a fair die.</p><details><summary>Show solution</summary><p>$E=3.5$. $E[X^2]=91/6$, so $\text{Var}=91/6-12.25=35/12\approx2.92$.</p></details></div>
<div class="prob"><p>Light bulbs last Exponential with mean 1000 h. Given one has lasted 500 h, probability it lasts another 1000?</p><details><summary>Show solution</summary><p>Memoryless: $e^{-1}\approx0.368$, the same as a new bulb.</p></details></div>
<div class="prob"><p>You average 25 independent measurements, each with $\sigma=2$ mm. What's the standard error of the average?</p><details><summary>Show solution</summary><p>$2/\sqrt{25}=0.4$ mm.</p></details></div>
</div>
''', ['d1-24', 'd1-12'])

add('d1-26', 'Core', r'''
<p>Descriptive statistics summarises the data you have. Inferential statistics uses that sample to draw conclusions about a larger population, with an honest statement of uncertainty. Every experimental paper you read depends on both.</p>

<h2>Core ideas</h2>
<h3>Describing data</h3>
<ul><li><b>Centre:</b> mean (sensitive to outliers), median (robust), mode.</li>
<li><b>Spread:</b> standard deviation $s=\sqrt{\frac{1}{n-1}\sum(x_i-\bar x)^2}$, interquartile range (robust).</li>
<li><b>Shape:</b> skewness, heavy tails, multiple peaks.</li></ul>
<p>The $n-1$ ("Bessel's correction") fixes the fact that deviations from the sample mean are slightly smaller than deviations from the true mean.</p>
<p><b>Always plot first.</b> Histograms, box plots, scatter plots. Anscombe's quartet is four datasets with identical means, variances, correlations and regression lines that look completely different when plotted.</p>
<p>Mean vs median tells a story: mean household income is pulled up by billionaires; the median is the "typical" household. For skewed data (gene expression, incomes, reaction times), report medians or work on a log scale.</p>

<h3>Populations, samples, and sampling distributions</h3>
<p>A <b>parameter</b> (like the population mean $\mu$) is fixed but unknown. A <b>statistic</b> (like $\bar x$) is computed from a sample and varies from sample to sample. Its distribution across hypothetical repeated samples is the <b>sampling distribution</b>. By the central limit theorem, $\bar x$ is approximately normal with standard deviation $\sigma/\sqrt n$, the <b>standard error</b>.</p>
<p>Good inference requires a <b>representative</b> sample, ideally random. Biased sampling can't be fixed by large $n$: a huge biased poll is precisely wrong.</p>

<h3>Estimation</h3>
<p>A point estimate gives one number; an interval estimate says how uncertain it is (next lesson covers confidence intervals). Good estimators are <b>unbiased</b> (right on average) and have low <b>variance</b>. Often you trade one against the other: the <b>bias–variance trade-off</b> reappears in machine learning.</p>
<p><b>Maximum likelihood estimation</b> picks the parameter values that make the observed data most probable. For normal data, the MLE of $\mu$ is $\bar x$. Most ML loss functions are negative log-likelihoods in disguise: squared error ↔ Gaussian noise; cross-entropy ↔ categorical outcomes.</p>

<h3>The bootstrap</h3>
<p>When there's no formula for a standard error, resample your data with replacement thousands of times, recompute the statistic each time, and look at the spread. Simple, general, and a natural use of Python.</p>

<h3>Correlation is not causation</h3>
<p>Ice cream sales correlate with drownings (both caused by summer). Confounders, reverse causation and selection effects all create correlations without causation. Only randomised experiments, or careful causal-inference methods, establish cause.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Reaction times (ms): 220, 245, 230, 260, 235, 900.</p>
<p>Mean $=348.3$, median $=240$. The 900 (a distracted trial) drags the mean far from any typical value. Report the median, or investigate and justify excluding the outlier <em>before</em> looking at results.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Compute the mean and sample SD of 4, 8, 6, 5, 7.</p><details><summary>Show solution</summary><p>Mean 6. Squared deviations 4,4,0,1,1 = 10; $s=\sqrt{10/4}\approx1.58$.</p></details></div>
<div class="prob"><p>A population has $\sigma=12$. How large a sample gives a standard error of 1?</p><details><summary>Show solution</summary><p>$12/\sqrt n=1\Rightarrow n=144$.</p></details></div>
<div class="prob"><p>For coin flips with $k$ heads in $n$ tosses, find the MLE of $p$.</p><details><summary>Show solution</summary><p>Maximise $\ell(p)=k\ln p+(n-k)\ln(1-p)$: $\frac kp-\frac{n-k}{1-p}=0\Rightarrow\hat p=k/n$.</p></details></div>
<div class="prob"><p>Countries with more Nobel laureates per capita eat more chocolate. Name three explanations other than "chocolate makes geniuses".</p><details><summary>Show solution</summary><p>Wealth confounds both; reverse causation is implausible but in general possible; sampling/ecological fallacy (country-level correlation says nothing about individuals); chance among many tested correlations.</p></details></div>
</div>
''', ['d1-25'])

add('d1-27', 'Core', r'''
<p>Hypothesis tests and confidence intervals are the formal machinery for asking "is this effect real or just noise?" and "how big is it, give or take?" They're used, and misused, in nearly every scientific paper.</p>

<h2>Core ideas</h2>
<h3>The logic of a hypothesis test</h3>
<ol><li>State a <b>null hypothesis</b> $H_0$ (no effect, no difference) and an alternative $H_1$.</li>
<li>Choose a test statistic that measures how far the data are from what $H_0$ predicts.</li>
<li>Compute the <b>p-value</b>: the probability, <em>assuming $H_0$ is true</em>, of a result at least as extreme as the one observed.</li>
<li>If $p&lt;\alpha$ (often 0.05), reject $H_0$.</li></ol>
<p>It's proof by contradiction with uncertainty: "if there were no effect, data this extreme would be very surprising."</p>

<h3>What a p-value is not</h3>
<div class="callout warn"><p>It is <b>not</b> the probability that $H_0$ is true, and $1-p$ is not the probability your hypothesis is right (that would require Bayes and a prior). It doesn't measure effect size: a huge sample makes trivial effects "significant". And $p=0.06$ isn't evidence of no effect.</p></div>

<h3>Errors and power</h3>
<table><tr><th></th><th>$H_0$ true</th><th>$H_0$ false</th></tr>
<tr><td>Reject</td><td>Type I error (false positive), rate $\alpha$</td><td>Correct: power $=1-\beta$</td></tr>
<tr><td>Don't reject</td><td>Correct</td><td>Type II error (false negative), rate $\beta$</td></tr></table>
<p>Power depends on effect size, noise, sample size and $\alpha$. Underpowered studies miss real effects and, when they do find something, exaggerate it.</p>

<h3>Common tests</h3>
<ul><li><b>t-test:</b> compare a mean to a value, or two group means. Statistic $t=\frac{\bar x_1-\bar x_2}{\text{SE}}$. Use Welch's version when variances differ; paired t-test for before/after on the same subjects.</li>
<li><b>Chi-squared:</b> categorical counts versus expected counts.</li>
<li><b>ANOVA:</b> more than two group means.</li>
<li><b>Non-parametric</b> (Mann–Whitney, Wilcoxon): rank-based, fewer assumptions.</li>
<li><b>Permutation test:</b> shuffle group labels many times to build the null distribution directly. Assumption-light and easy to code.</li></ul>

<h3>Confidence intervals</h3>
$$\bar x\pm t^*\frac{s}{\sqrt n}\quad(\approx\bar x\pm1.96\,\text{SE for large }n)$$
<p>Meaning of a 95% CI: if you repeated the whole experiment many times, 95% of the intervals built this way would contain the true value. It's a property of the procedure. A CI shows both the size of the effect and its uncertainty, so it's more informative than a p-value alone. If the 95% CI for a difference excludes 0, the two-sided test at $\alpha=0.05$ rejects.</p>

<h3>Multiple comparisons</h3>
<p>Test 20 true null hypotheses at $\alpha=0.05$ and you expect one false positive. Genomics tests 20,000 genes at once. Fixes: <b>Bonferroni</b> (use $\alpha/m$, conservative) or control the <b>false discovery rate</b> with Benjamini–Hochberg (standard in differential expression). p-hacking (trying analyses until one gives $p&lt;0.05$) is the same problem, hidden.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A drug lowers blood pressure in 16 patients by a mean of 6 mmHg with SD 10. Is it effective?</p>
<p>$\text{SE}=10/\sqrt{16}=2.5$; $t=6/2.5=2.4$ with 15 degrees of freedom, two-sided $p\approx0.03$. 95% CI: $6\pm2.13\times2.5=(0.7,\;11.3)$ mmHg. Likely a real effect, but the interval is wide: anywhere from negligible to substantial.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A coin gives 60 heads in 100 flips. Test fairness (normal approximation).</p><details><summary>Show solution</summary><p>Under $H_0$: mean 50, SD 5. $z=2$, two-sided $p\approx0.046$. Borderline evidence of bias.</p></details></div>
<div class="prob"><p>Sample of 36, mean 52, SD 6. Give an approximate 95% CI for $\mu$.</p><details><summary>Show solution</summary><p>$52\pm1.96\times1=(50.0,\;54.0)$.</p></details></div>
<div class="prob"><p>You test 1000 genes, none of which truly change. At $\alpha=0.05$, how many "hits" do you expect? With Bonferroni?</p><details><summary>Show solution</summary><p>About 50. With $\alpha=0.00005$, about 0.05, so most likely none.</p></details></div>
<div class="prob"><p>Study A: $n=20$, $p=0.04$. Study B: $n=20{,}000$, $p=0.04$. Which effect is likely larger?</p><details><summary>Show solution</summary><p>A. Reaching the same p-value with a far smaller sample needs a much bigger effect. B may be statistically significant but practically tiny.</p></details></div>
<div class="prob"><p>Explain why "the 95% CI is (2, 8), so there's a 95% probability $\mu$ is between 2 and 8" is technically wrong in frequentist terms.</p><details><summary>Show solution</summary><p>$\mu$ is fixed; this particular interval either contains it or not. The 95% describes how often the method captures $\mu$ over repetitions. (A Bayesian credible interval does make the probability statement.)</p></details></div>
</div>
''', ['d1-26'])

add('d1-28', 'Core', r'''
<p>Regression models how an outcome depends on predictors. It answers "how much does $y$ change when $x$ changes?" with uncertainty, and it's the starting point for nearly all of statistical modelling and machine learning.</p>

<h2>Core ideas</h2>
<h3>Simple linear regression</h3>
<p>Model: $y_i=\beta_0+\beta_1x_i+\varepsilon_i$, with noise $\varepsilon_i$. Choose $\beta_0,\beta_1$ to minimise the sum of squared residuals (vertical distances from points to the line). Try it by hand:</p>
<div class="viz" data-viz="regression"></div>
<p>Setting the derivatives to zero gives</p>
$$\hat\beta_1=\frac{\sum(x_i-\bar x)(y_i-\bar y)}{\sum(x_i-\bar x)^2}=r\frac{s_y}{s_x},\qquad\hat\beta_0=\bar y-\hat\beta_1\bar x.$$
<p>Why squared error? It's smooth (easy calculus), it gives the maximum-likelihood answer if noise is Gaussian, and it has the clean geometry of projection.</p>

<h3>Multiple regression</h3>
<p>$\mathbf y=X\boldsymbol\beta+\boldsymbol\varepsilon$, with each column of $X$ a predictor. Solution: $\hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\mathbf y$ (the normal equations from linear algebra). Each coefficient is the effect of that predictor <b>holding the others fixed</b>, which is how regression "controls for" confounders you've measured.</p>
<p>"Linear" means linear in the parameters, not in $x$. You can include $x^2$, $\log x$, interactions $x_1x_2$, or dummy variables for categories.</p>

<h3>Assessing a fit</h3>
<ul><li>$R^2$: fraction of variance explained. High $R^2$ doesn't mean the model is right or causal.</li>
<li><b>Residual plots:</b> residuals vs fitted values should look like patternless noise. A curve means you're missing a nonlinear term; a funnel means non-constant variance.</li>
<li>Standard errors, t-tests and CIs on each coefficient.</li>
<li><b>Outliers and leverage:</b> one extreme point can swing the line.</li></ul>

<h3>Generalised linear models</h3>
<p>When $y$ isn't continuous and Gaussian, transform the mean through a <b>link function</b>:</p>
<ul><li><b>Logistic regression</b> for yes/no outcomes: $P(y=1)=\sigma(\beta_0+\beta_1x)$ where $\sigma(z)=\frac{1}{1+e^{-z}}$. Coefficients are log-odds ratios.</li>
<li><b>Poisson / negative binomial regression</b> for counts (DESeq2 for RNA-seq is a negative binomial GLM).</li></ul>

<h3>Overfitting and regularisation</h3>
<p>With many predictors, the model can fit noise. <b>Ridge</b> adds a penalty $\lambda\sum\beta_j^2$ (shrinks coefficients); <b>lasso</b> adds $\lambda\sum|\beta_j|$ (sets many to exactly zero, selecting features). Choose $\lambda$ by cross-validation. These ideas carry directly into machine learning.</p>

<h3>Regression to the mean</h3>
<p>Extreme measurements tend to be followed by less extreme ones, purely from noise. Patients enrolled because their symptoms are at a peak improve even on placebo. This is why control groups are essential.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Fit a line to $(1,1),(2,3),(3,2),(4,5)$.</p>
<p>$\bar x=2.5$, $\bar y=2.75$. $\sum(x-\bar x)(y-\bar y)=(-1.5)(-1.75)+(-0.5)(0.25)+(0.5)(-0.75)+(1.5)(2.25)=2.625-0.125-0.375+3.375=5.5$. $\sum(x-\bar x)^2=5$. $\hat\beta_1=1.1$, $\hat\beta_0=2.75-2.75=0$. Line: $y=1.1x$.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>If $r=0.8$, $s_x=2$, $s_y=10$, $\bar x=5$, $\bar y=50$, find the regression line.</p><details><summary>Show solution</summary><p>$\beta_1=0.8\times5=4$, $\beta_0=50-20=30$: $y=30+4x$.</p></details></div>
<div class="prob"><p>A logistic model gives $\log\text{odds}=-3+0.5x$. At $x=6$, what is $P(y=1)$? What does a one-unit increase in $x$ do to the odds?</p><details><summary>Show solution</summary><p>Log-odds 0, so $P=0.5$. Odds multiply by $e^{0.5}\approx1.65$ per unit.</p></details></div>
<div class="prob"><p>Residuals form a U-shape against fitted values. What should you try?</p><details><summary>Show solution</summary><p>Add a quadratic term or transform a variable (e.g. log). The linear model misses curvature.</p></details></div>
<div class="prob"><p>Why does adding more predictors never decrease $R^2$, and what's the fix?</p><details><summary>Show solution</summary><p>Least squares can always set the new coefficient to 0, so the fit can't get worse on training data. Use adjusted $R^2$, AIC/BIC, or cross-validated error.</p></details></div>
</div>
''', ['d1-27', 'd1-21'])
