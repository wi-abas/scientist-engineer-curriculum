L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-29', 'Core', r'''
<p>In 2011 the OPERA experiment announced that neutrinos had travelled from Geneva to central Italy slightly faster than light. If true, it would overturn relativity. The team had checked their analysis for months and asked other physicists to find the flaw. Months later it was found: a fibre-optic cable in the timing system was not screwed in properly, adding 73 nanoseconds of delay. The lesson is not that the team was careless; they were careful, and they published their doubts. The lesson is that every measurement passes through a chain of instruments, each of which can shift, blur or distort the number, and that experimental skill is largely the craft of finding those effects before nature finds them for you. This lesson covers how to design a measurement, where noise comes from physically, and how to judge a fit to data.</p>

<h2>Core ideas</h2>

<h3>1. Accuracy, precision and the error budget</h3>
<p>Repeated measurements scatter around some centre. <b>Precision</b> is how tightly they cluster, set by random errors. <b>Accuracy</b> is how close the centre is to the true value, spoiled by systematic errors. The figure shows the difference with a target.</p>
<p>Design starts from the question: which quantity, and how precisely do you need it? Before building anything, list every source of error you can think of and estimate how big each is: an <b>error budget</b>. Because independent errors combine in quadrature, the largest one dominates, so the budget tells you where effort pays. A powerful design trick is to measure <b>differences or ratios</b> rather than absolute values. An offset that affects two readings equally cancels in their difference, which is why balances compare against reference masses and why many instruments measure a sample and a reference side by side.</p>

<h3>2. The measurement chain</h3>
<p>A physical quantity becomes a number in steps: a <b>sensor</b> converts it into an electrical signal (a thermocouple turns temperature into voltage, a photodiode turns light into current), <b>signal conditioning</b> amplifies and filters it, an <b>analogue-to-digital converter</b> (ADC) turns the voltage into an integer, and software stores and analyses it. Each stage can add offset, gain error, nonlinearity, noise and limited speed (bandwidth). An $n$-bit ADC divides its input range $R$ into $2^n$ steps, so it cannot resolve anything smaller than $\frac R{2^n}$; matching the signal to the range with an amplifier uses those steps well.</p>
<p>Calibration ties the chain to reality: measure known standards across the range you will use, fit the response, correct readings with the fit, and repeat periodically to catch drift.</p>

<h3>3. Where noise comes from, physically</h3>
<p><b>Thermal (Johnson) noise.</b> The electrons in any resistor jiggle with thermal energy, producing a random voltage. Its size follows from the equipartition of energy: each frequency band gets an equal share of thermal energy $k_BT$, so the noise power grows with temperature and with the width $\Delta f$ of the frequency band you measure over: $V_{\text{rms}}=\sqrt{4k_BTR\,\Delta f}$. To reduce it, cool the electronics or, more often, narrow the bandwidth by filtering out frequencies where the signal is not.</p>
<p><b>Shot noise.</b> Current and light arrive as discrete electrons and photons, at random times. Counting $N$ independent random arrivals gives a Poisson count, whose standard deviation is $\sqrt N$. So the relative uncertainty is $\frac{\sqrt N}N=\frac1{\sqrt N}$: to halve it you must count four times as many. This sets the fundamental limit for counting experiments, from astronomy to fluorescence microscopy.</p>
<p><b>Flicker ($\frac1f$) noise.</b> Many systems show slow wandering that grows at low frequencies: drifting temperature, ageing components, surface effects in semiconductors. It means that averaging longer stops helping beyond a point, because the baseline itself moves. The standard cure is <b>modulation</b>: switch the signal on and off at a higher frequency (chop a light beam, for example) and measure only at that frequency. A <b>lock-in amplifier</b> multiplies the input by a reference at the chopping frequency and averages, so only the component in step with the chopper survives. This is how signals thousands of times smaller than the noise can be measured.</p>
<p><b>Interference.</b> Mains wiring radiates at 50 or 60 Hz, and loops in ground wiring pick it up. Shielding, twisted-pair cables and a single ground point reduce it.</p>
<p>Averaging $N$ independent readings reduces random noise by $\sqrt N$, but leaves every systematic error untouched.</p>

<h3>4. Fitting data and judging the fit</h3>
<p>When measurements $y_i$ have different uncertainties $\sigma_i$, a fit should trust precise points more. Minimise</p>
$$\chi^2=\sum_i\frac{\big(y_i-f(x_i)\big)^2}{\sigma_i^2},$$
<p>which counts each residual in units of its own uncertainty. If the model is right and the $\sigma_i$ are honest, each term is about 1 on average, so $\chi^2$ is about the number of degrees of freedom $\nu$ (data points minus fitted parameters). The <b>reduced chi-squared</b> $\chi^2_\nu=\frac{\chi^2}\nu$ should therefore be near 1. Much larger means the model is wrong or the uncertainties are underestimated; much smaller means the uncertainties are overestimated (or the data were overfitted). Always look at the residuals as well: a pattern in them shows what the model is missing. For high-stakes results, physicists use <b>blind analysis</b>: the analysis is finalised with the key number hidden or shifted, so expectations cannot steer the choices.</p>

<h3>5. Records</h3>
<p>Write down everything as you go, in a dated notebook (paper or electronic): settings, instrument serial numbers, room conditions, sample IDs, and what went wrong. Keep raw data unaltered and separate from processed data. An experiment that someone else cannot reproduce from your records is unfinished, and in the OPERA case it was the careful records that let the loose cable be traced.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: thermal noise in an amplifier input</b><p>A 1 MΩ resistor at 300 K is measured over a 10 kHz bandwidth. What is the thermal noise? What if the bandwidth is cut to 100 Hz?</p>
<p>$V=\sqrt{4\times1.38\times10^{-23}\times300\times10^6\times10^4}=\sqrt{1.66\times10^{-10}}=12.9$ µV rms. Cutting the bandwidth by 100 cuts the noise by $\sqrt{100}=10$, to 1.3 µV. If the signal changes slowly, filtering is the cheapest noise reduction available.</p></div>

<div class="ex"><b>Example 2: how long to count</b><p>A detector records 400 photons per second from a faint source. How long must you count for a 1% measurement of the rate?</p>
<p>Relative uncertainty $\frac1{\sqrt N}=0.01$ needs $N=10{,}000$ counts: 25 seconds. A 0.1% measurement needs a million counts, 2500 seconds. Each extra digit of precision costs 100 times the time.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Averaging to remove a systematic error.</b> It only reduces random error.</p>
<p><b>Using more bandwidth than the signal needs,</b> which admits extra noise for nothing.</p>
<p><b>Ignoring a reduced $\chi^2$ far from 1.</b> It is telling you something about the model or the error bars.</p>
<p><b>Changing raw data files.</b> Keep originals untouched; process copies with scripts.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why do measurements of differences cancel some systematic errors?</li>
<li>Why does counting noise give a relative uncertainty of $\frac1{\sqrt N}$?</li>
<li>How does a lock-in amplifier beat $\frac1f$ noise?</li>
<li>What should reduced $\chi^2$ be for a good fit with honest error bars, and why?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 12-bit ADC spans 0–5 V. What is the smallest voltage step?</p><details><summary>Show solution</summary><p>$\frac5{4096}=1.22$ mV.</p></details></div>
<div class="prob"><p>A signal from a sensor spans only 0–50 mV, fed to that ADC. What is wrong, and how do you fix it?</p><details><summary>Show solution</summary><p>It uses only about 41 of the 4096 steps, so resolution is poor. Amplify by about 100 before the ADC.</p></details></div>
<div class="prob"><p>Find the thermal noise of a 1 MΩ resistor at 300 K over 10 kHz.</p><details><summary>Show solution</summary><p>$\sqrt{4\times1.38\times10^{-23}\times300\times10^6\times10^4}=12.9$ µV rms.</p></details></div>
<div class="prob"><p>A photon-counting detector records 400 counts. What is the relative uncertainty? How many counts give 1%?</p><details><summary>Show solution</summary><p>$\frac{\sqrt{400}}{400}=5\%$. 10,000 counts.</p></details></div>
<div class="prob"><p>A fit gives reduced $\chi^2=8$. What could it mean?</p><details><summary>Show solution</summary><p>The model is wrong, or the uncertainties are underestimated (unaccounted systematic errors, correlated noise).</p></details></div>
<div class="prob"><p>A fit gives reduced $\chi^2=0.1$ with 30 degrees of freedom. What is suspicious?</p><details><summary>Show solution</summary><p>The residuals are far smaller than the stated uncertainties, which are probably overestimated (or the points are not independent). The parameter uncertainties from the fit will be too large.</p></details></div>
<div class="prob"><p>Averaging 100 readings reduced the scatter from 2.0 to 0.2 units, but the result still disagrees with a reference by 1.5 units. What kind of error remains, and what would you do?</p><details><summary>Show solution</summary><p>Systematic. More averaging will not help. Recalibrate against standards, measure relative to a reference, and look for offsets in the measurement chain.</p></details></div>
<div class="prob"><p>Why does chopping a light beam at 1 kHz help measure a weak optical signal?</p><details><summary>Show solution</summary><p>It moves the signal from near zero frequency, where $\frac1f$ noise and drift are large, to 1 kHz, where noise is lower; a lock-in amplifier then picks out only the 1 kHz component in step with the chopper.</p></details></div>
</div>
''', ['d2-1', 'd1-27'])
