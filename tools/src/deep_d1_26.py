L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-26', 'Core', r'''
<p>In 1936 the <em>Literary Digest</em> magazine polled 2.4 million Americans and predicted a landslide defeat for President Roosevelt. A young pollster named George Gallup asked about 50,000 people and predicted Roosevelt would win. Roosevelt won 46 of 48 states. How can 50,000 answers beat 2.4 million? Because the Digest drew its sample from telephone directories and car registrations, which in the Depression meant wealthier voters. Statistics has two jobs, and this story touches both: <b>describing</b> the data you have honestly, and <b>inferring</b> what it says about the larger world you did not measure, with a fair statement of how uncertain that is. This lesson builds the ideas behind both, and explains why the size of a sample matters less than how it was drawn.</p>

<h2>Core ideas</h2>

<h3>1. Describing the centre: mean versus median</h3>
<p>The <b>mean</b> $\bar x=\frac1n\sum x_i$ is the balance point of the data: the sum of deviations $\sum(x_i-\bar x)$ is exactly zero. The <b>median</b> is the middle value when the data are sorted (the average of the two middle values if $n$ is even). Both describe a "typical" value, but they react very differently to extreme points.</p>
<p>Take reaction times of 220, 230, 235, 245, 260 ms. Mean 238, median 235: similar. Now add a trial where the subject was distracted, 900 ms. The median moves only to 240, but the mean jumps to 348, higher than five of the six values. Why? The mean must balance every deviation, so one point far out drags it a long way. The median only cares about which value is in the middle, not how far away the extremes are. We say the median is <b>robust</b> (resistant to outliers).</p>
<p>The same thing happens in skewed data, where one tail is much longer than the other. Mean household income is pulled up by a few very rich households, so it is well above the median; the median is closer to what an ordinary household earns. For skewed quantities (incomes, reaction times, gene expression levels) report the median, or work on a log scale where the data are more symmetric.</p>

<h3>2. Describing spread, and why we divide by $n-1$</h3>
<p>The <b>sample standard deviation</b> measures the typical distance from the mean:</p>
$$s=\sqrt{\frac1{n-1}\sum_{i=1}^n(x_i-\bar x)^2}.$$
<p>Why $n-1$ and not $n$? What we really want is the spread around the true population mean $\mu$, which we do not know, so we use $\bar x$ instead. But $\bar x$ is computed from these very data, so it sits in the middle of them: the sum of squared deviations from $\bar x$ is the smallest possible sum over any centre, smaller on average than the sum around $\mu$. Dividing by $n-1$ instead of $n$ (<b>Bessel's correction</b>) exactly compensates on average. Another way to see it: once you know $\bar x$ and $n-1$ of the deviations, the last deviation is forced (they sum to zero), so only $n-1$ deviations carry independent information. Statisticians say there are $n-1$ <b>degrees of freedom</b>.</p>
<p>The robust alternative is the <b>interquartile range</b> (IQR): the spread of the middle half of the data, from the 25th to the 75th percentile. A box plot draws exactly this, with the median marked inside the box.</p>

<h3>3. Always plot the data first</h3>
<p>Summary numbers hide shape. In 1973 the statistician Francis Anscombe built four small datasets with the same means, variances, correlation and best-fit line. Plotted, one is a clean linear trend, one is a smooth curve, one is a perfect line with a single outlier, and one is a vertical stack of points plus one far-off point that creates the whole "trend". Look at a histogram for one variable, a scatter plot for two, and box plots to compare groups, before computing anything. Plots reveal skew, multiple peaks (perhaps two populations mixed together), outliers and data-entry errors that no single number would show.</p>

<h3>4. Populations, samples and the sampling distribution</h3>
<p>Now inference. The <b>population</b> is everything you want to know about: all voters, all patients with a condition, every possible measurement of a constant. A <b>parameter</b>, such as the population mean $\mu$, is a fixed but unknown number describing it. A <b>sample</b> is the part you actually measure, and a <b>statistic</b>, such as $\bar x$, is computed from it. Draw a different sample and you get a different $\bar x$.</p>
<p>The key idea of inference is to imagine repeating the whole study many times. The statistic would vary from sample to sample, and its distribution over those imaginary repeats is the <b>sampling distribution</b>. We showed in the previous lesson that the mean of $n$ independent measurements has standard deviation $\frac\sigma{\sqrt n}$, and by the central limit theorem it is approximately normal. That standard deviation of a statistic has its own name, the <b>standard error</b>:</p>
$$\mathrm{SE}(\bar x)=\frac\sigma{\sqrt n}\approx\frac s{\sqrt n}.$$
<p>Distinguish the two: $s$ describes how much individual measurements vary; SE describes how much the <em>average</em> would vary between studies. With more data, $s$ stays about the same but SE shrinks.</p>

<h3>5. Bias beats size</h3>
<p>The standard error measures only <b>random</b> error, the scatter that comes from which individuals happened to be sampled. It shrinks with $n$. <b>Bias</b> is a systematic error, where the sampling method favours some kinds of individuals, and it does not shrink at all. The <em>Literary Digest</em> had a tiny standard error and a huge bias: a precise estimate of the wrong thing. That is why good studies sample at random, so that every member of the population has a known chance of selection, and why volunteers, convenience samples and online polls need great care.</p>

<h3>6. Estimators and maximum likelihood</h3>
<p>An <b>estimator</b> is a recipe for guessing a parameter from data. A good one is <b>unbiased</b> (right on average over repeated samples) and has small <b>variance</b> (does not jump around much). These can conflict: a slightly biased estimator with much less variance can be closer to the truth on average. This <b>bias–variance trade-off</b> returns in machine learning.</p>
<p>A general way to build estimators is <b>maximum likelihood</b>: choose the parameter value under which the data you actually saw would have been most probable. Suppose 7 of 10 coin flips are heads. The probability of that particular sequence is $p^7(1-p)^3$. Taking logs to turn the product into a sum, $\ell(p)=7\ln p+3\ln(1-p)$. Setting the derivative to zero: $\frac7p-\frac3{1-p}=0$, so $\hat p=0.7$. The intuitive answer, now justified. For normally distributed data, maximum likelihood gives $\hat\mu=\bar x$, and maximising a Gaussian likelihood is the same as minimising squared error. Most loss functions in machine learning are negative log-likelihoods in disguise.</p>

<h3>7. The bootstrap: resampling when there is no formula</h3>
<p>For a mean we have the formula $\frac s{\sqrt n}$. For a median, a ratio or a correlation, the formula may be messy or unknown. The <b>bootstrap</b> (Bradley Efron, 1979) uses the sample itself as a stand-in for the population. Draw $n$ values from your data <em>with replacement</em> (some appear twice, some not at all), compute the statistic, and repeat thousands of times. The spread of those recomputed values estimates the standard error. It works because a random sample looks, in miniature, like the population it came from, so resampling from it imitates "running the study again". A few lines of Python do it.</p>

<h3>8. Correlation is not causation</h3>
<p>Ice cream sales and drownings rise and fall together. Ice cream does not cause drowning: hot weather drives both. A third variable that influences both is a <b>confounder</b>. Correlations also arise from <b>reverse causation</b> (does exercise improve health, or do healthy people exercise more?), from <b>selection</b> (studying only hospital patients can create links between diseases that do not exist in the population), and from pure chance when many pairs are examined. A <b>randomised experiment</b> breaks all of these, because random assignment makes the groups alike in every respect, measured or not, except the treatment. Without randomisation, causal claims need careful causal-inference methods and should be treated with caution.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: computing summaries</b><p>Find the mean, median and sample SD of 4, 8, 6, 5, 7.</p>
<p>Mean $\frac{30}5=6$. Sorted 4, 5, 6, 7, 8: median 6. Deviations $-2,2,0,-1,1$ (they sum to 0 ✓), squares 4, 4, 0, 1, 1, total 10. $s=\sqrt{\frac{10}4}\approx1.58$.</p></div>

<div class="ex"><b>Example 2: planning a sample size</b><p>Blood pressure varies between people with $\sigma\approx12$ mmHg. How many people must you measure to estimate the mean to within a standard error of 1 mmHg? Of 0.5?</p>
<p>$\frac{12}{\sqrt n}=1\Rightarrow n=144$. For 0.5: $n=576$. Halving the uncertainty costs four times the data, because SE goes as $\frac1{\sqrt n}$.</p></div>

<div class="ex"><b>Example 3: a bootstrap by hand</b><p>Data: 2, 4, 9. One bootstrap resample might be 4, 4, 9 (median 4), another 2, 2, 9 (median 2), another 9, 4, 9 (median 9). Repeat this many times and look at the spread of medians.</p>
<p>With only 3 points the bootstrap medians can only be 2, 4 or 9, a crude estimate of uncertainty. With 50 or more points the resampled values form a smooth distribution, whose standard deviation is the bootstrap standard error and whose middle 95% gives an approximate confidence interval. The bootstrap needs a reasonable sample to work well.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Confusing SD and SE.</b> SD describes individual values; SE describes the uncertainty of an estimate. Error bars must say which they show.</p>
<p><b>Reporting a mean for heavily skewed data</b> without saying so. Give the median, or use a log scale.</p>
<p><b>Deleting outliers after seeing the result.</b> Decide exclusion rules before the analysis, and investigate outliers rather than hiding them.</p>
<p><b>Thinking a big sample cures bias.</b> It only reduces random error.</p>
<p><b>Inferring cause from correlation.</b> Ask: confounder, reverse causation, selection, or chance?</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does one outlier move the mean much more than the median?</li>
<li>Give the intuition for dividing by $n-1$ in the sample variance.</li>
<li>What is the difference between a parameter and a statistic, and between SD and SE?</li>
<li>Why does a random sample of 1000 beat a biased sample of a million?</li>
<li>How does the bootstrap imitate repeating the experiment?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Reaction times (ms): 220, 245, 230, 260, 235, 900. Find the mean and median. Which is the better summary?</p><details><summary>Show solution</summary><p>Mean $\frac{2090}6\approx348$, median $\frac{235+245}2=240$. The median: the 900 ms trial drags the mean far from any typical value.</p></details></div>
<div class="prob"><p>A population has $\sigma=12$. How large a sample gives a standard error of 1?</p><details><summary>Show solution</summary><p>$\frac{12}{\sqrt n}=1\Rightarrow n=144$.</p></details></div>
<div class="prob"><p>$k$ heads in $n$ tosses. Find the maximum likelihood estimate of $p$.</p><details><summary>Show solution</summary><p>$\ell(p)=k\ln p+(n-k)\ln(1-p)$. $\frac kp-\frac{n-k}{1-p}=0\Rightarrow\hat p=\frac kn$.</p></details></div>
<div class="prob"><p>Countries with more Nobel laureates per head eat more chocolate. Give three explanations other than "chocolate makes geniuses".</p><details><summary>Show solution</summary><p>Wealth is a confounder (rich countries fund research and buy chocolate); the ecological fallacy (a country-level pattern says nothing about individuals); chance, given how many pairs of national statistics one could compare.</p></details></div>
<div class="prob"><p>Every value in a dataset is multiplied by 10 and then 3 is added. What happens to the mean, median, SD and IQR?</p><details><summary>Show solution</summary><p>Mean and median: $\times10$ then $+3$. SD and IQR: $\times10$ only; a shift does not change spread.</p></details></div>
<div class="prob"><p>A website asks visitors to rate it; 92% of responses are positive. Why is this a poor estimate of satisfaction among all visitors?</p><details><summary>Show solution</summary><p>Self-selection bias: people who choose to respond are not representative (often very happy or very unhappy, and loyal users respond more). No sample size fixes this.</p></details></div>
<div class="prob"><p>An experiment's error bars are SE bars with $n=4$. What would SD bars look like?</p><details><summary>Show solution</summary><p>SD $=\mathrm{SE}\times\sqrt n=2\times\mathrm{SE}$, so twice as long. Readers must know which is shown to judge the data.</p></details></div>
<div class="prob"><p>Show that $\sum(x_i-\bar x)=0$ for any data set.</p><details><summary>Show solution</summary><p>$\sum x_i-n\bar x=\sum x_i-n\cdot\frac1n\sum x_i=0$.</p></details></div>
</div>
''', ['d1-25'])
