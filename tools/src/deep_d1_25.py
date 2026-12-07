L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-25', 'Core', r'''
<p>A Geiger counter next to a weak radioactive source clicks on average 3 times a second. Some seconds have no clicks at all, some have 7. How often will a second be silent? A cell biologist counting mutations, a call centre planning staff and an astronomer counting photons all face the same question, and all get the same answer from the same formula. The trick is to stop thinking about individual outcomes and start thinking about the <em>number</em> attached to each outcome and the pattern of probabilities over all possible numbers: its distribution. A small family of standard distributions, each arising from a simple mechanism you can derive, covers a huge share of real science.</p>

<h2>Core ideas</h2>

<h3>1. Random variables: numbers from chance</h3>
<p>A <b>random variable</b> is a rule that assigns a number to each outcome of an experiment. Flip three coins: the outcome is a sequence like HTH, and the random variable $X$ = "number of heads" turns it into 2. We write capital $X$ for the variable and lower-case $x$ for a particular value it can take.</p>
<p>A <b>discrete</b> random variable takes separate values you can list (0, 1, 2, ...). Its <b>probability mass function</b> is $p(x)=P(X=x)$, and the values add up to 1. For three fair coins there are 8 equally likely sequences; exactly one has 0 heads, three have 1, three have 2, one has 3. So $p(0)=\frac18$, $p(1)=\frac38$, $p(2)=\frac38$, $p(3)=\frac18$.</p>
<p>A <b>continuous</b> random variable, like a measured length or a waiting time, can take any value in a range. The chance of hitting any exact value such as 2.000000... is zero, so instead we use a <b>probability density</b> $f(x)$: probability is the area under it, $P(a\le X\le b)=\int_a^bf(x)\,dx$. A density is probability <em>per unit of $x$</em>, so it can exceed 1 (a variable spread uniformly over $[0,0.5]$ has density 2). The <b>cumulative distribution function</b> $F(x)=P(X\le x)$ works for both kinds.</p>

<h3>2. Expectation: the long-run average</h3>
<p>If you repeat the experiment many times, value $x$ turns up in a fraction $p(x)$ of trials. So the long-run average of $X$ is each value weighted by how often it occurs:</p>
$$E[X]=\sum_xx\,p(x)\qquad\text{or}\qquad E[X]=\int x\,f(x)\,dx.$$
<p>This is the <b>expected value</b> or mean, $\mu$. It is the balance point of the distribution: put the probabilities as weights on a ruler and $\mu$ is where it balances. For three coins, $E[X]=0\cdot\frac18+1\cdot\frac38+2\cdot\frac38+3\cdot\frac18=1.5$. A value nobody can observe, which is fine: it is an average.</p>
<p><b>Linearity.</b> Because expectation is a weighted sum, $E[aX+b]=aE[X]+b$ and $E[X+Y]=E[X]+E[Y]$, <em>always</em>, whether or not $X$ and $Y$ are independent. This is a powerful shortcut. Three coins are three separate 0-or-1 variables each with mean $\frac12$, so the total has mean $\frac32$ without listing any outcomes.</p>

<h3>3. Variance: the typical spread</h3>
<p>Two distributions can share a mean but differ wildly in spread. To measure spread, look at how far $X$ falls from $\mu$. The average deviation $E[X-\mu]$ is always zero (positives and negatives cancel), so square the deviations first:</p>
$$\mathrm{Var}(X)=E[(X-\mu)^2]=E[X^2]-\mu^2.$$
<p>The second form comes from expanding: $E[X^2-2\mu X+\mu^2]=E[X^2]-2\mu^2+\mu^2$. The <b>standard deviation</b> $\sigma=\sqrt{\mathrm{Var}(X)}$ undoes the squaring and has the same units as $X$: it is the typical size of a deviation.</p>
<p>Two rules follow. Shifting doesn't change spread and scaling multiplies deviations, so $\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)$. And for <b>independent</b> $X,Y$, $\mathrm{Var}(X+Y)=\mathrm{Var}(X)+\mathrm{Var}(Y)$: expanding $(X-\mu_X+Y-\mu_Y)^2$ gives a cross term whose average is zero when the variables are independent. Variances add; standard deviations do not.</p>

<h3>4. Distributions built from yes/no trials</h3>
<p><b>Bernoulli($p$).</b> One trial: 1 with probability $p$, 0 otherwise. $E=p$, and since $X^2=X$, $\mathrm{Var}=p-p^2=p(1-p)$.</p>
<p><b>Binomial($n,p$).</b> The number of successes in $n$ independent trials. A particular sequence with $k$ successes has probability $p^k(1-p)^{n-k}$, and there are $\binom nk$ such sequences (choose which trials succeed), so</p>
$$P(X=k)=\binom nkp^k(1-p)^{n-k}.$$
<p>$X$ is a sum of $n$ independent Bernoullis, so by linearity and the variance rule, $E=np$ and $\mathrm{Var}=np(1-p)$, no algebra needed.</p>
<p><b>Geometric($p$).</b> The number of trials up to and including the first success: $P(X=k)=(1-p)^{k-1}p$ ($k-1$ failures then a success). Its mean is $\frac1p$: if 1 in 6 rolls is a six, you wait 6 rolls on average.</p>

<h3>5. Poisson and exponential: events scattered in time</h3>
<p>Now the Geiger counter. Split one second into $n$ tiny slices, so small that each holds at most one click, with probability $\frac\lambda n$ ($\lambda=3$ is the average rate). The count is Binomial($n,\frac\lambda n$). Let $n\to\infty$: $\binom nk\left(\frac\lambda n\right)^k\to\frac{\lambda^k}{k!}$ and $\left(1-\frac\lambda n\right)^{n-k}\to e^{-\lambda}$. The limit is the <b>Poisson distribution</b>:</p>
$$P(X=k)=\frac{\lambda^ke^{-\lambda}}{k!},\qquad E[X]=\mathrm{Var}(X)=\lambda.$$
<p>It describes counts of independent rare events at a steady rate: decays per second, mutations per genome, photons per pixel, typos per page. So $P(\text{silent second})=e^{-3}\approx0.050$. The equal mean and variance give a quick check on real data: counts whose variance is much larger than their mean (common for RNA-sequencing reads, where genes vary in activity between samples) are <b>overdispersed</b>, and a <b>negative binomial</b> distribution fits better.</p>
<p>The <b>waiting time</b> $T$ until the next event: $T&gt;t$ means zero events in time $t$, which has Poisson probability $e^{-\lambda t}$. So $P(T&gt;t)=e^{-\lambda t}$, the <b>exponential distribution</b>, with density $\lambda e^{-\lambda t}$ and mean $\frac1\lambda$. It is <b>memoryless</b>: $P(T&gt;s+t\mid T&gt;s)=\frac{e^{-\lambda(s+t)}}{e^{-\lambda s}}=e^{-\lambda t}$. An atom that has not decayed yet is as good as new; it does not "age".</p>

<h3>6. The normal distribution and why it is everywhere</h3>
<p>The <b>normal</b> (Gaussian) distribution has the bell-shaped density</p>
$$f(x)=\frac1{\sigma\sqrt{2\pi}}\,e^{-\frac{(x-\mu)^2}{2\sigma^2}},$$
<p>centred at $\mu$ with spread $\sigma$. The exponent is a parabola, so the density falls off extremely fast far from the mean. Its importance comes from the <b>central limit theorem</b>: add up many independent random contributions with finite variance and the total is approximately normal, whatever the shapes of the individual pieces. Measurement error is the sum of many small disturbances (vibration, temperature, electronics), and height is the sum of many genetic and environmental effects, so both come out roughly bell-shaped. Try it below.</p>
<div class="viz" data-viz="normal"></div>
<p>Averages inherit this. The mean of $n$ independent measurements, each with standard deviation $\sigma$, has variance $\frac{n\sigma^2}{n^2}=\frac{\sigma^2}n$, so standard deviation $\frac\sigma{\sqrt n}$, and it is close to normal. To halve your error bars you need four times as much data.</p>
<p>Any normal variable can be <b>standardised</b> with $z=\frac{x-\mu}\sigma$, counting standard deviations from the mean. About 68% of values fall within 1 $\sigma$, 95% within 2 (1.96 exactly), and 99.7% within 3. Particle physicists require "5 sigma" before claiming a discovery: a fluctuation that large happens by chance about once in 3.5 million times.</p>
<p>Multiply many independent positive factors instead of adding them, and the logarithm is a sum, so it is normal: the variable is <b>log-normal</b>. Cell sizes, incomes and particle sizes often look like this, with a long right tail.</p>

<h3>7. Two variables at once: covariance and correlation</h3>
<p>To see whether $X$ and $Y$ move together, multiply their deviations: when both are above (or both below) their means the product is positive, when they move oppositely it is negative. Averaging gives the <b>covariance</b> $\mathrm{Cov}(X,Y)=E[(X-\mu_X)(Y-\mu_Y)]$. Dividing by both standard deviations removes the units and gives the <b>correlation</b> $\rho=\frac{\mathrm{Cov}(X,Y)}{\sigma_X\sigma_Y}$, always between $-1$ and $1$. It measures <em>linear</em> association only. Independent variables have zero correlation, but the reverse fails: if $X$ is symmetric about 0 and $Y=X^2$, then $Y$ is completely determined by $X$ yet $\rho=0$. For dependent variables, $\mathrm{Var}(X+Y)=\mathrm{Var}X+\mathrm{Var}Y+2\mathrm{Cov}(X,Y)$.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the Geiger counter</b><p>Clicks arrive at 3 per second. Find the probability of no clicks in a second, and of more than 5.</p>
<p>Poisson(3). $P(0)=e^{-3}\approx0.050$. $P(\le5)=e^{-3}\left(1+3+\frac92+\frac{27}6+\frac{81}{24}+\frac{243}{120}\right)=e^{-3}(18.4)\approx0.916$, so $P(&gt;5)\approx0.084$. And the chance of waiting more than 1 s for the next click is also $e^{-3}$: the same event seen two ways.</p></div>

<div class="ex"><b>Example 2: a fair die</b><p>Find the mean and variance of one roll.</p>
<p>$E[X]=\frac{1+2+\dots+6}6=3.5$. $E[X^2]=\frac{1+4+9+16+25+36}6=\frac{91}6$. $\mathrm{Var}=\frac{91}6-3.5^2=\frac{35}{12}\approx2.92$, $\sigma\approx1.71$. For the sum of 10 rolls: mean 35, variance $\frac{350}{12}\approx29.2$, $\sigma\approx5.4$; by the central limit theorem, about 95% of such sums lie in $35\pm10.6$.</p></div>

<div class="ex"><b>Example 3: quality control with the normal</b><p>Bolt lengths are normal with mean 50.0 mm and SD 0.2 mm. Bolts outside 49.6–50.4 mm are rejected. What fraction is rejected?</p>
<p>The limits are at $z=\pm2$. About 95.4% lie within 2 $\sigma$, so about 4.6% are rejected. If the process is improved to SD 0.1 mm, the limits become $z=\pm4$ and rejections fall to about 0.006%. Halving the spread cut waste by a factor of about 700, because the normal's tails fall off so fast.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Reading a density as a probability.</b> $f(x)$ can exceed 1; only areas under it are probabilities.</p>
<p><b>Adding standard deviations.</b> For independent variables, variances add. Two independent errors of 3 and 4 combine to 5, not 7.</p>
<p><b>Assuming independence for $\mathrm{Var}(X+Y)$.</b> Correlated errors need the covariance term.</p>
<p><b>Using a Poisson model for overdispersed counts.</b> Check whether variance ≈ mean before trusting it.</p>
<p><b>Assuming everything is normal.</b> The central limit theorem needs many independent contributions with finite variance. Multiplicative processes give skewed, log-normal data; some phenomena (earthquake sizes, city sizes) have heavy tails where extremes are far more common than a bell curve predicts.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the mean of a Binomial($n,p$) equal to $np$ without any algebra?</li>
<li>Why does the variance use squared deviations, and why does it scale as $a^2$?</li>
<li>Derive the Poisson distribution as a limit of the binomial in words.</li>
<li>Why does the standard deviation of an average shrink as $\frac1{\sqrt n}$?</li>
<li>Give an example of two variables that are dependent but uncorrelated.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A fair coin is flipped 10 times. What is $P(\text{exactly 7 heads})$?</p><details><summary>Show solution</summary><p>$\binom{10}7/2^{10}=\frac{120}{1024}\approx0.117$.</p></details></div>
<div class="prob"><p>IQ scores are $N(100,15^2)$. Find $P(X&gt;130)$.</p><details><summary>Show solution</summary><p>$z=2$; the upper tail beyond 2 $\sigma$ is about 0.023.</p></details></div>
<div class="prob"><p>Bulb lifetimes are exponential with mean 1000 h. Given a bulb has lasted 500 h, what is the probability it lasts another 1000 h?</p><details><summary>Show solution</summary><p>Memoryless: $e^{-1000/1000}=e^{-1}\approx0.368$, the same as a new bulb.</p></details></div>
<div class="prob"><p>You average 25 independent measurements, each with $\sigma=2$ mm. What is the standard deviation of the average?</p><details><summary>Show solution</summary><p>$\frac2{\sqrt{25}}=0.4$ mm.</p></details></div>
<div class="prob"><p>A genome of $3\times10^9$ bases copies with an error rate of $10^{-9}$ per base. What is the probability a copy has no errors? At least 5?</p><details><summary>Show solution</summary><p>Poisson with $\lambda=3$. $P(0)=e^{-3}\approx0.05$. $P(\ge5)=1-0.815=0.185$ (sum $P(0)$ to $P(4)$: $e^{-3}(1+3+4.5+4.5+3.375)\approx0.815$).</p></details></div>
<div class="prob"><p>$X$ has mean 10 and SD 2; $Y=3X-5$. Find the mean and SD of $Y$.</p><details><summary>Show solution</summary><p>Mean $3\times10-5=25$. SD $|3|\times2=6$ (the shift does nothing to spread).</p></details></div>
<div class="prob"><p>Two independent length errors have SDs 0.3 mm and 0.4 mm. What is the SD of their sum? Of their difference?</p><details><summary>Show solution</summary><p>Both $\sqrt{0.09+0.16}=0.5$ mm. Subtracting still adds variances, because $\mathrm{Var}(-Y)=\mathrm{Var}(Y)$.</p></details></div>
<div class="prob"><p>On average you need 4 attempts to get a successful transfection. Assuming independent attempts, what is the success probability per attempt, and the chance of needing more than 6?</p><details><summary>Show solution</summary><p>Geometric with mean $\frac1p=4$, so $p=0.25$. More than 6 means the first 6 all fail: $0.75^6\approx0.178$.</p></details></div>
</div>
''', ['d1-24', 'd1-12'])
