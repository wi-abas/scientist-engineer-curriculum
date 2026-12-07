L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d11-4', 'Core', r'''
<p>Two labs measure the same chemical's concentration. One reports 12.4 mg/L, the other 12.9 mg/L. Do they disagree? It is impossible to say from those numbers alone. If each value is good to ±0.1, they clearly disagree and one lab has a problem. If each is good to ±0.5, they agree perfectly well. A measurement without an uncertainty cannot be compared with anything: not with another lab, not with a theory, not with a safety limit. This lesson explains where measurement uncertainty comes from, how to estimate each part, how to combine the parts and carry them through a calculation, and how to report the result so that someone else can use it. It also covers two questions that come before any number: is the instrument measuring the right thing, and does it give the same answer twice?</p>

<h2>Core ideas</h2>

<h3>1. A measurement is an estimate with a spread</h3>
<p>Every measured value is the true value plus some error we cannot know exactly. If we knew the error we would subtract it. What we can do is estimate how large it is likely to be. The <b>standard uncertainty</b> $u$ is that estimate, expressed as a standard deviation: the typical size of the error. A result is written as a value and its uncertainty, for example $g=9.81\pm0.03$ m/s², with a statement of what the ± means.</p>
<p>Errors come in two kinds. <b>Random errors</b> differ from one reading to the next: electrical noise, a hand that shakes, a reading judged slightly differently each time. They scatter results around a centre and shrink when you average. <b>Systematic errors</b> push every reading the same way: a scale that reads 2 g heavy, a thermometer calibrated wrongly, a sample that evaporates while it waits. They do not show up as scatter and do not average away. A measurement can be <b>precise</b> (tightly clustered) without being <b>accurate</b> (centred on the truth). Accuracy needs both small random and small systematic error.</p>

<h3>2. Validity and reliability: the questions before the numbers</h3>
<p><b>Validity</b> asks whether you are measuring the quantity you intend. A questionnaire about "stress" may actually measure tiredness; a blood test may respond to a similar molecule as well as the target. <b>Reliability</b> asks whether repeated measurements of the same thing agree: the same instrument on different days (test–retest), different operators (inter-rater), or different items of a questionnaire that should measure the same trait (internal consistency). A reliable but invalid method is precisely wrong; an unreliable method cannot be valid, because its answers are mostly noise.</p>
<p>To compare two measurement methods, do not use the correlation between them. Correlation measures whether they rise and fall together, not whether they agree: a method that always reads exactly twice the other correlates perfectly while disagreeing completely. A <b>Bland–Altman plot</b> instead plots the difference between the two methods against their average for each sample. The mean difference shows any systematic offset (bias), and the <b>limits of agreement</b>, mean difference ± 1.96 SD of the differences, show how far apart they can be for an individual sample. Then you ask whether that much disagreement matters for the purpose.</p>

<h3>3. Calibration and traceability</h3>
<p>An instrument turns a physical quantity into a reading through some response, ideally a straight line through zero. Real instruments have an <b>offset</b> (a non-zero reading at zero input), a <b>gain error</b> (the wrong slope), some <b>nonlinearity</b>, and <b>drift</b> as components age or temperature changes. <b>Calibration</b> measures known reference standards across the working range, fits the response, and uses that fit to correct future readings. Repeating it at intervals catches drift.</p>
<p>The reference standards were themselves calibrated against better ones, and so on, back to the definitions of the SI units maintained by national metrology institutes. This unbroken chain, each link with its own stated uncertainty, is <b>traceability</b>. It is what makes a kilogram in one country match a kilogram in another.</p>

<h3>4. Type A uncertainty: from repeated readings</h3>
<p>The international guide to expressing uncertainty (the GUM) sorts uncertainty components by how they are estimated, not by whether they are random or systematic. <b>Type A</b> components are estimated statistically from repeated observations. Take $n$ readings with mean $\bar x$ and sample standard deviation $s$. Your result is the mean, so its uncertainty is the standard error of the mean:</p>
$$u_A=\frac s{\sqrt n}.$$
<p>The same $\frac1{\sqrt n}$ law as before: ten readings give about three times less uncertainty than one. But averaging only reduces the random part. Repeating a reading 1000 times on a scale that reads 2 g heavy gives a very precise wrong answer.</p>

<h3>5. Type B uncertainty: from everything else</h3>
<p><b>Type B</b> components come from other information: a calibration certificate, the manufacturer's specification, the resolution of a display, published data for a constant, or experience. You must turn this information into a standard deviation, and that depends on what you know about the shape of the possible error.</p>
<p>The common case: you only know the error lies somewhere within $\pm a$, with no reason to favour any value. Model it as a <b>uniform</b> (rectangular) distribution from $-a$ to $a$. Its variance is $\frac{(2a)^2}{12}=\frac{a^2}3$, so</p>
$$u_B=\frac a{\sqrt3}.$$
<p>For example, a digital display reading to 0.01 g rounds the true value to the nearest 0.01, so the rounding error lies within $\pm0.005$ g: $u=\frac{0.005}{\sqrt3}=0.0029$ g. If a certificate states an expanded uncertainty with $k=2$ (see below), divide by 2 to get the standard uncertainty.</p>

<h3>6. Combining components and propagating through calculations</h3>
<p>Independent errors partly cancel: one may be positive while another is negative. As we saw for random variables, variances of independent quantities add, so standard uncertainties combine <b>in quadrature</b>:</p>
$$u_c=\sqrt{u_1^2+u_2^2+\dots}.$$
<p>A consequence: the largest component dominates. Components of 3 and 1 combine to $\sqrt{10}=3.2$, so halving the small one achieves almost nothing. Work on the biggest source of uncertainty first. Listing all components with their sizes is called an <b>uncertainty budget</b>.</p>
<p>Usually the final result is calculated from several measured inputs, $y=f(x_1,\dots,x_n)$. A small error $\delta x_i$ in one input changes $y$ by about $\frac{\partial f}{\partial x_i}\delta x_i$ (a first-order Taylor approximation). Each input's uncertainty is scaled by how sensitive $y$ is to it, and the results combine in quadrature:</p>
$$u_y^2=\sum_i\left(\frac{\partial f}{\partial x_i}\right)^2u_i^2.$$
<p>Two shortcuts follow. For sums and differences, absolute uncertainties combine in quadrature. For products and quotients, <em>relative</em> uncertainties do: if $y=\frac{ab}c$, then $\left(\frac{u_y}y\right)^2=\left(\frac{u_a}a\right)^2+\left(\frac{u_b}b\right)^2+\left(\frac{u_c}c\right)^2$. For a power $y=x^n$, the relative uncertainty is multiplied by $|n|$. If inputs are correlated (for example, two masses weighed on the same miscalibrated balance), covariance terms must be added. When the function is strongly nonlinear or the inputs are not normal, use <b>Monte Carlo</b> propagation: draw thousands of random input values from their distributions, compute $y$ for each, and look at the spread.</p>

<h3>7. Reporting: coverage, digits and detection limits</h3>
<p>The combined standard uncertainty is about one standard deviation, covering roughly 68% of plausible values. For reports, it is usually multiplied by a <b>coverage factor</b> $k=2$, giving an <b>expanded uncertainty</b> $U=2u_c$ that covers about 95%. Always say which: "$m=12.345\pm0.012$ g ($k=2$)".</p>
<p>Uncertainties are themselves uncertain, so quote them to one or two significant figures, and round the value to the same decimal place. "$9.8123\pm0.0312$" should be "$9.81\pm0.03$". Do not confuse <b>resolution</b> (the smallest step a display shows) with accuracy: a thermometer reading to 0.01 °C may only be accurate to 0.5 °C.</p>
<p>At the bottom of an instrument's range, the signal becomes comparable to the noise of a blank sample. The <b>limit of detection</b> (often taken as about 3 SD of blank readings above the blank mean) is the smallest amount reliably distinguished from zero; the <b>limit of quantification</b> (often about 10 SD) is the smallest amount measured with useful precision. Below these, report "&lt; LOD" rather than a number that is mostly noise.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: an uncertainty budget for a mass</b><p>Ten weighings give mean 20.413 g with SD 0.006 g. The balance certificate gives ±0.002 g (rectangular), and the display resolution is 0.001 g.</p>
<p>Type A: $\frac{0.006}{\sqrt{10}}=0.0019$ g. Calibration: $\frac{0.002}{\sqrt3}=0.0012$ g. Resolution: $\frac{0.0005}{\sqrt3}=0.0003$ g. Combined: $\sqrt{0.0019^2+0.0012^2+0.0003^2}=0.0023$ g. Expanded ($k=2$): 0.005 g. Report $20.413\pm0.005$ g ($k=2$). The repeatability term dominates, so more weighings would help more than a better balance.</p></div>

<div class="ex"><b>Example 2: propagating into a density</b><p>A metal cylinder has mass $m=50.0\pm0.1$ g, diameter $d=2.00\pm0.01$ cm and length $L=5.00\pm0.02$ cm (standard uncertainties). Find its density and uncertainty.</p>
<p>$\rho=\frac{4m}{\pi d^2L}=\frac{200}{\pi\times4\times5}=3.183$ g/cm³. Relative uncertainties: $m$: 0.2%; $d$: 0.5%, doubled for $d^2$ to 1.0%; $L$: 0.4%. Combined: $\sqrt{0.2^2+1.0^2+0.4^2}=1.1\%$, so $u_\rho=0.035$ g/cm³. Result: $3.18\pm0.04$ g/cm³ (standard uncertainty). The diameter dominates because it is squared; measure it more carefully first.</p></div>

<div class="ex"><b>Example 3: do two labs agree?</b><p>Lab A: $12.4\pm0.2$ mg/L, lab B: $12.9\pm0.2$ mg/L (standard uncertainties). Are they consistent?</p>
<p>The difference is 0.5 with uncertainty $\sqrt{0.2^2+0.2^2}=0.28$. The ratio is $\frac{0.5}{0.28}=1.8$ standard uncertainties, within 2: consistent, though worth watching. Had each claimed ±0.05, the ratio would be 7: a real discrepancy, pointing to an unaccounted systematic error in at least one lab.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Quoting only the scatter of repeated readings.</b> Type A misses systematic effects; include calibration and other Type B components.</p>
<p><b>Adding uncertainties linearly</b> for independent components. Combine in quadrature (unless they are correlated).</p>
<p><b>Using absolute uncertainties for products,</b> or forgetting to multiply by the power for squared quantities.</p>
<p><b>Too many digits.</b> "$3.18294\pm0.0351$" claims a precision the uncertainty itself does not have.</p>
<p><b>Not saying what the ± means.</b> State whether it is a standard uncertainty or expanded, and the coverage factor.</p>
<p><b>Using correlation to show two methods agree.</b> Use a Bland–Altman analysis.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>What is the difference between precision and accuracy, and which kind of error affects each?</li>
<li>Why does a uniform distribution of half-width $a$ give a standard uncertainty of $\frac a{\sqrt3}$?</li>
<li>Why do independent uncertainties combine in quadrature rather than adding directly?</li>
<li>Why do relative uncertainties combine for products and quotients?</li>
<li>What does traceability mean, and why does it matter?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Ten readings have mean 20.4 and SD 0.6. What is the Type A standard uncertainty of the mean?</p><details><summary>Show solution</summary><p>$\frac{0.6}{\sqrt{10}}=0.19$.</p></details></div>
<div class="prob"><p>A balance's certificate gives ±0.002 g (rectangular distribution). What is the standard uncertainty?</p><details><summary>Show solution</summary><p>$\frac{0.002}{\sqrt3}=0.0012$ g.</p></details></div>
<div class="prob"><p>Why report Bland–Altman limits of agreement rather than the correlation between two methods?</p><details><summary>Show solution</summary><p>Correlation measures association, not agreement: a method reading double another correlates perfectly while disagreeing completely.</p></details></div>
<div class="prob"><p>Components of 0.4, 0.3 and 0.1 units are independent. Find the combined standard uncertainty. What happens if the 0.1 is removed entirely?</p><details><summary>Show solution</summary><p>$\sqrt{0.16+0.09+0.01}=0.51$. Without it: $\sqrt{0.25}=0.50$. Almost no change; the small term barely matters.</p></details></div>
<div class="prob"><p>A pendulum gives $g=\frac{4\pi^2L}{T^2}$ with $L=1.000\pm0.002$ m and $T=2.006\pm0.004$ s. Find the relative uncertainty in $g$.</p><details><summary>Show solution</summary><p>$L$: 0.2%. $T$: 0.2%, doubled for $T^2$: 0.4%. Combined $\sqrt{0.2^2+0.4^2}=0.45\%$. ($g=9.81\pm0.04$ m/s².)</p></details></div>
<div class="prob"><p>Round correctly: $v=342.817$ m/s with $u=1.364$ m/s.</p><details><summary>Show solution</summary><p>$342.8\pm1.4$ m/s (two significant figures in $u$), or $343\pm1$ m/s.</p></details></div>
<div class="prob"><p>Blank readings have mean 0.010 and SD 0.002 absorbance units. Estimate the limit of detection in absorbance, and the LOD in concentration if the calibration slope is 0.050 per µM.</p><details><summary>Show solution</summary><p>About $3\times0.002=0.006$ above the blank. In concentration: $\frac{0.006}{0.050}=0.12$ µM.</p></details></div>
<div class="prob"><p>Two masses are weighed on the same balance, which has a calibration offset uncertainty of 0.01 g. Is the uncertainty in their difference from this offset larger or smaller than if they were independent?</p><details><summary>Show solution</summary><p>Smaller: the same offset affects both and cancels in the difference. The errors are fully correlated, so treating them as independent ($\sqrt2\times0.01$) would overstate the uncertainty. Measuring differences is a standard way to cancel systematic errors.</p></details></div>
</div>
''', ['d2-1', 'd1-27'])
