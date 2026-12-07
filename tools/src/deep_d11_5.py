L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d11-5', 'Core', r'''
<p>A team tests a promising treatment on 20 patients per group and finds no significant effect. They conclude it does not work, and the idea is dropped. But suppose the treatment really does help, by a modest but valuable amount. How likely was a study of that size to notice? If the answer is "about one chance in four", then the study was nearly hopeless from the start: the "negative" result told us almost nothing, and the patients' time was largely wasted. That chance is the study's <b>power</b>. This lesson derives where power comes from, how to calculate the sample size a study needs before running it, why underpowered studies also produce exaggerated positive results, and how to gain power without simply recruiting more people.</p>

<h2>Core ideas</h2>

<h3>1. Two worlds, two curves</h3>
<p>Picture the estimate your study will produce, for example the difference between two group means. Because of sampling noise it will not be exactly the true difference; it will land somewhere on a bell curve centred on the truth, with a spread equal to its standard error. Now imagine two worlds. In the null world the true difference is zero, so the estimate's curve is centred on zero. In the effect world the true difference is $\delta$, so the curve is centred on $\delta$. The figure shows both curves.</p>
<p>The test sets a cut-off: reject the null if the estimate is more than about 1.96 standard errors from zero (for $\alpha=0.05$, two-sided). In the null world, the area beyond the cut-off is $\alpha$, the false-positive rate. In the effect world, the area beyond the cut-off is the <b>power</b>, $1-\beta$: the probability of a significant result when the effect is real. The rest, $\beta$, is the chance of a false negative (Type II error).</p>
<p>Power is high when the two curves are well separated. Two things separate them: a bigger true effect (moving the effect curve further right) and a smaller standard error (making both curves narrower). Since $\mathrm{SE}\propto\frac\sigma{\sqrt n}$, narrower curves come from more data or less noise.</p>

<h3>2. Deriving the sample-size formula</h3>
<p>Take two groups of $n$ each, with outcome standard deviation $\sigma$ in both. The difference of means has $\mathrm{SE}=\sqrt{\frac{\sigma^2}n+\frac{\sigma^2}n}=\sigma\sqrt{\frac2n}$. The cut-off is at $z_{1-\alpha/2}\,\mathrm{SE}$ (1.96 SE for $\alpha=0.05$). For power $1-\beta$, the effect curve must have a fraction $1-\beta$ of its area beyond the cut-off, so its centre $\delta$ must sit a further $z_{1-\beta}$ standard errors past the cut-off (0.84 SE for 80% power, since 80% of a normal curve lies above $-0.84$ SD). So we need</p>
$$\delta=(z_{1-\alpha/2}+z_{1-\beta})\,\sigma\sqrt{\frac2n}.$$
<p>Write the effect in units of the noise, the <b>standardised effect size</b> $d=\frac\delta\sigma$, and solve for $n$:</p>
$$n=\frac{2(z_{1-\alpha/2}+z_{1-\beta})^2}{d^2}\approx\frac{2(1.96+0.84)^2}{d^2}\approx\frac{16}{d^2}\quad\text{per group}.$$
<p>This "16 over $d$ squared" rule (for $\alpha=0.05$ two-sided, 80% power) is worth remembering. A large effect, $d=0.8$, needs about 25 per group. A medium effect, $d=0.5$, needs about 64. A small effect, $d=0.2$, needs about 400. Because $n$ goes as $\frac1{d^2}$, halving the effect you want to detect quadruples the sample size. For small samples the t distribution adds a few more subjects, and software (G*Power, <code>statsmodels</code>) does the exact calculation.</p>

<h3>3. The four linked quantities</h3>
<p>The formula links four things: the significance level $\alpha$, the power $1-\beta$, the effect size $d$, and the sample size $n$. Fix any three and the fourth is determined. Before a study, you usually fix $\alpha$ (0.05), power (0.8 or 0.9) and $d$, and solve for $n$. If $n$ is limited by budget or the number of available patients, turn it round: fix $n$ and ask what effect could be detected. That <b>sensitivity analysis</b> is often the most honest form of the calculation.</p>

<h3>4. Which effect size to plan for</h3>
<p>The tempting answer is the effect you hope for, or the effect a small pilot study found. Both are traps. Hopes are optimistic, and pilot estimates are very noisy; selecting the promising pilots to follow up makes them biased upward too. Plan for the <b>smallest effect of interest</b>: the smallest difference that would change a decision, matter to patients, or be worth publishing. If a 5 mmHg fall in blood pressure would matter clinically, plan to detect 5, not the 10 you hope for. If the resulting sample size is unaffordable, that is valuable to know before starting.</p>

<h3>5. Why low power also distorts positive results</h3>
<p>It seems that low power only causes missed effects. It does worse. In a low-powered study, the effect curve mostly lies below the cut-off; only estimates that happened to land far to the right, through lucky noise, become significant. So <em>among significant results</em>, the estimates are systematically too large. This is the <b>winner's curse</b>: an exaggeration called a Type M (magnitude) error. With very low power, a significant estimate can even have the wrong sign (a Type S error).</p>
<p>Combine this with publication bias (significant results get published, others do not) and the published literature in a field of small studies is full of inflated effects. When later, larger studies measure the same thing, the effects shrink or vanish. This is a major cause of the replication crisis in psychology, medicine and biology.</p>

<h3>6. Getting more power without more subjects</h3>
<p>Since power depends on $\frac\delta{\mathrm{SE}}$, anything that reduces noise helps as much as recruiting more people.</p>
<ul>
<li><b>Measure better.</b> Measurement error adds to $\sigma$. Averaging several readings per subject or using a more reliable instrument shrinks it.</li>
<li><b>Compare within subjects.</b> In a paired or crossover design, each person is their own control, so person-to-person differences cancel. If most of the variation is between people, this can cut the required sample several-fold.</li>
<li><b>Block and adjust.</b> Group subjects by known sources of variation (a batch, a site, a litter) and compare within groups, or adjust for strong predictors of the outcome measured at baseline (analysis of covariance).</li>
<li><b>Keep outcomes continuous.</b> Splitting a continuous measurement into "high" and "low" throws away information about how high and how low; dividing at the median typically costs the equivalent of about a third of the sample.</li>
<li><b>Strengthen the contrast.</b> A larger dose, longer exposure or better-targeted population increases $\delta$, if that is scientifically sensible.</li>
</ul>

<h3>7. After the study: confidence intervals, not "observed power"</h3>
<p>After a non-significant result, it is tempting to compute power using the effect actually observed. This "observed power" adds nothing: it is a fixed function of the p-value, always low when $p$ is large. The informative summary is the <b>confidence interval</b>. It shows which effect sizes remain compatible with the data. An interval of $(-1,+1)$ around a negligible effect is reassuring evidence of no important effect; an interval of $(-2,+18)$ says the study simply could not tell.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: planning a trial</b><p>A diet is expected to lower cholesterol by 0.3 mmol/L. Between-person SD is 0.9 mmol/L. How many per group for 80% power at $\alpha=0.05$? For 90% power?</p>
<p>$d=\frac{0.3}{0.9}=0.33$. 80% power: $n\approx\frac{16}{0.111}\approx144$ per group. For 90% power, $z_{1-\beta}=1.28$: $n=\frac{2(1.96+1.28)^2}{0.111}=\frac{21.0}{0.111}\approx189$ per group. Going from 80% to 90% power costs about 30% more subjects.</p></div>

<div class="ex"><b>Example 2: what can a fixed sample detect?</b><p>Only 30 animals per group are available. What standardised effect can be detected with 80% power?</p>
<p>$d=\sqrt{\frac{16}{30}}\approx0.73$. Only large effects. If the plausible effect is $d\approx0.4$, power is about $\Phi\left(0.4\sqrt{15}-1.96\right)=\Phi(-0.41)\approx0.34$: the study would usually miss it. Better to redesign (within-animal comparisons, more precise measurement) than to run it as planned.</p></div>

<div class="ex"><b>Example 3: the gain from pairing</b><p>An outcome has total SD 10, of which most is stable between-person variation: the SD of within-person changes is 4. Compare the sample sizes needed to detect a 3-unit effect with a two-group design versus a paired design.</p>
<p>Two groups: $d=0.3$, $n\approx\frac{16}{0.09}=178$ per group, 356 people. Paired: the test works on differences, one-sample, so $n\approx\frac{(1.96+0.84)^2}{(3/4)^2}=\frac{7.84}{0.5625}\approx14$ people, each measured twice. Removing between-person variation transformed the study.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Treating a non-significant result from a small study as evidence of no effect.</b> Look at the confidence interval.</p>
<p><b>Planning with the hoped-for or pilot effect size.</b> Use the smallest effect that matters.</p>
<p><b>Reporting "observed power" after the fact.</b> It is just the p-value in disguise.</p>
<p><b>Forgetting dropouts.</b> Inflate the planned sample by the expected loss rate.</p>
<p><b>Dichotomising continuous outcomes.</b> It silently throws away a large share of your sample's information.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Describe power using the picture of two bell curves and a cut-off.</li>
<li>Derive why $n$ is proportional to $\frac1{d^2}$.</li>
<li>Why do significant results from underpowered studies tend to overestimate effects?</li>
<li>Name three ways to increase power without recruiting more subjects.</li>
<li>Why is a confidence interval more useful than "observed power" after a null result?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How many per group to detect $d=0.4$ at 80% power, $\alpha=0.05$ two-sided?</p><details><summary>Show solution</summary><p>$\frac{16}{0.16}=100$ per group.</p></details></div>
<div class="prob"><p>A trial is non-significant with a 95% CI for the difference of $(-2\%,+18\%)$. What do you conclude?</p><details><summary>Show solution</summary><p>Inconclusive, not "no effect": a clinically important benefit remains compatible with the data.</p></details></div>
<div class="prob"><p>Why does dichotomising a continuous outcome at the median reduce power?</p><details><summary>Show solution</summary><p>It discards information about magnitude; a value just above the median counts the same as an extreme one. It typically costs the equivalent of about a third of the sample.</p></details></div>
<div class="prob"><p>A study planned for $d=0.5$ with 64 per group. The true effect is $d=0.25$. Roughly what is its power?</p><details><summary>Show solution</summary><p>$\frac{\delta}{\mathrm{SE}}=0.25\sqrt{32}=1.41$. Power $\approx\Phi(1.41-1.96)=\Phi(-0.55)\approx0.29$.</p></details></div>
<div class="prob"><p>You want to detect half the effect you originally planned for. How does the sample size change?</p><details><summary>Show solution</summary><p>$n\propto\frac1{d^2}$: four times larger.</p></details></div>
<div class="prob"><p>A trial needs 120 per group, and 20% of participants are expected to drop out. How many should be enrolled?</p><details><summary>Show solution</summary><p>$\frac{120}{0.8}=150$ per group.</p></details></div>
<div class="prob"><p>Ten small studies, each with 20% power, test a real effect. How many are expected to be significant, and how will their estimates compare with the truth?</p><details><summary>Show solution</summary><p>About 2. Those two will typically overestimate the effect, since only unusually large estimates cross the threshold (winner's curse).</p></details></div>
<div class="prob"><p>Show that the formula with $z_{1-\alpha/2}=1.96$ and $z_{1-\beta}=0.84$ gives about 16 in the numerator.</p><details><summary>Show solution</summary><p>$2(1.96+0.84)^2=2\times2.8^2=2\times7.84=15.7\approx16$.</p></details></div>
</div>
''', ['d1-27', 'd11-2'])
