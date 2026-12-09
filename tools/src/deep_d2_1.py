L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-1', 'Foundation', r'''
<p>In 1999 NASA lost the Mars Climate Orbiter, a 125-million-dollar spacecraft, because one team's software reported thruster impulse in pound-force seconds and the other team's software read the numbers as newton seconds. Each number was right in its own units, but the two teams had not agreed on which units they were using, so the spacecraft flew too low and burned up in the Martian atmosphere. A number without units means nothing, and a number without an uncertainty is incomplete: "the reaction yield went up from 71% to 74%" is a discovery if the measurement is good to 0.5%, and noise if it is good to 5%. This lesson builds the habits that catch most errors in physics, chemistry and engineering: tracking units, checking dimensions, and saying how sure you are.</p>

<h2>Core ideas</h2>

<h3>1. SI units: seven bases, everything else built from them</h3>
<p>The International System (SI) has seven <b>base units</b>: metre (m, length), kilogram (kg, mass), second (s, time), ampere (A, current), kelvin (K, temperature), mole (mol, amount of substance) and candela (cd, luminous intensity). Every other unit is a combination. A newton is the force that accelerates 1 kg at 1 m/s², so $\text{N}=\text{kg·m/s}^2$. A joule is a newton pushing through a metre, $\text{J}=\text{N·m}$. A watt is a joule per second, a pascal is a newton per square metre, a volt is a joule per coulomb. Since 2019 the base units are defined by fixing the values of constants of nature (the speed of light fixes the metre, Planck's constant fixes the kilogram), so anyone with a good enough laboratory can reproduce them.</p>
<p>Prefixes scale by powers of ten: n ($10^{-9}$), µ ($10^{-6}$), m ($10^{-3}$), k ($10^3$), M ($10^6$), G ($10^9$). Physics spans an enormous range of scales, from the size of a proton to the size of the observable universe, so scientific notation and prefixes are essential rather than optional.</p>
<p><b>Units are algebra.</b> Treat them like variables that multiply and cancel. To convert 72 km/h to m/s, multiply by fractions equal to 1: $72\,\frac{\text{km}}{\text{h}}\times\frac{1000\text{ m}}{1\text{ km}}\times\frac{1\text{ h}}{3600\text{ s}}=20$ m/s. If the units don't cancel to what you want, the setup is wrong.</p>

<h3>2. Dimensional analysis: equations must balance</h3>
<p>Every quantity has <b>dimensions</b> built from mass [M], length [L], time [T] and a few others. Speed is [L T⁻¹], force [M L T⁻²], energy [M L² T⁻²]. Two rules follow from the fact that the laws of nature can't depend on our arbitrary choice of units:</p>
<ul>
<li>You can only add or compare quantities with the same dimensions. Metres plus seconds is meaningless.</li>
<li>Both sides of a correct equation have the same dimensions. Functions like $e^x$, $\sin x$ and $\ln x$ need a dimensionless argument.</li>
</ul>
<p>This catches mistakes instantly. If you derive that a stopping distance is $\frac{v}{2a}$, check: [L T⁻¹]/[L T⁻²] = [T]. That's a time, not a distance, so something is wrong (the right answer is $\frac{v^2}{2a}$).</p>
<p>It can even <em>derive</em> formulas. How does a pendulum's period $T$ depend on its length $\ell$, mass $m$ and gravity $g$? Suppose $T=k\,\ell^am^bg^c$ with $k$ a pure number. Dimensions: $[T]=[L]^a[M]^b[L T^{-2}]^c$. Matching powers of M: $b=0$. Of T: $-2c=1$, so $c=-\frac12$. Of L: $a+c=0$, so $a=\frac12$. Therefore $T=k\sqrt{\ell/g}$. Without any physics we learned that mass doesn't matter and that a pendulum four times as long swings half as fast. (The full theory gives $k=2\pi$.)</p>
<p>The <b>Buckingham Π theorem</b> generalises this: any physical law can be written in terms of dimensionless combinations of its variables, such as the Reynolds number in fluid flow. Two situations with the same dimensionless numbers behave the same way, which is why a small model in a wind tunnel tells you about a full-size aircraft.</p>

<h3>3. Orders of magnitude and significant figures</h3>
<p>Before computing precisely, estimate roughly. A <b>Fermi estimate</b> breaks a question into factors you can guess to within a factor of a few, and the errors partly cancel. Heartbeats in a lifetime: about 70 a minute × 60 × 24 × 365 × 80 years ≈ $3\times10^9$. If a careful calculation later gives $3\times10^{12}$, you know to look for the mistake.</p>
<p><b>Report only the digits you trust.</b> If your stopwatch reading is good to a tenth of a second, writing $g=9.8132764$ m/s² claims a precision you don't have. Write $9.81\pm0.02$ m/s²: the uncertainty, usually rounded to one or two significant figures, decides how many digits the value gets.</p>

<h3>4. Two kinds of error</h3>
<p><b>Random errors</b> scatter readings above and below the true value: reaction time with a stopwatch, electrical noise. Averaging helps, because the scatter partly cancels. If single readings scatter with standard deviation $\sigma$, the mean of $N$ readings has uncertainty</p>
$$\sigma_{\text{mean}}=\frac{\sigma}{\sqrt N}.$$
<p>(Why the square root: the random deviations add up like a random walk, growing as $\sqrt N$, while the sum itself grows as $N$; dividing gives $\frac1{\sqrt N}$.) So four times as many readings halve the uncertainty, and 100 times as many cut it tenfold. This diminishing return is why precision measurements are expensive.</p>
<!--fig-->
<p><b>Systematic errors</b> shift every reading the same way: a miscalibrated balance, a thermometer that reads 0.5 °C high, a clock that runs slow. Averaging does nothing to them. They are found only by calibration against a known standard, or by measuring the same thing a completely different way. <b>Precision</b> means readings agree with each other (small random error); <b>accuracy</b> means they agree with the truth (small total error). A tight cluster of darts far from the bullseye is precise but not accurate.</p>

<h3>5. How uncertainties combine</h3>
<p>You measure $x$ and $y$ and compute $f$ from them. How uncertain is $f$? For small errors, use the tangent-line idea: a small change $\delta x$ changes $f$ by about $\frac{\partial f}{\partial x}\delta x$. If the errors in different inputs are independent, they won't all push the same way. Like perpendicular sides of a triangle, they combine <b>in quadrature</b> (square, add, square-root):</p>
$$\delta f=\sqrt{\left(\frac{\partial f}{\partial x}\delta x\right)^2+\left(\frac{\partial f}{\partial y}\delta y\right)^2+\cdots}$$
<p>Three useful special cases follow:</p>
<ul>
<li><b>Sums and differences</b> $f=x\pm y$: absolute uncertainties combine, $\delta f=\sqrt{\delta x^2+\delta y^2}$.</li>
<li><b>Products and quotients</b> $f=xy$ or $\frac xy$: relative (percentage) uncertainties combine, $\frac{\delta f}{|f|}=\sqrt{\left(\frac{\delta x}x\right)^2+\left(\frac{\delta y}y\right)^2}$.</li>
<li><b>Powers</b> $f=x^n$: the relative uncertainty is multiplied by $|n|$. Cubing a length triples its percentage error.</li>
</ul>
<p>Two practical lessons. First, the largest contribution dominates: halving a small error barely helps, so improve the worst measurement. Second, subtracting two nearly equal numbers is dangerous: $10.0\pm0.1$ minus $9.8\pm0.1$ is $0.2\pm0.14$, a 70% uncertainty. For complicated formulas, a <b>Monte Carlo</b> approach is often simplest: simulate many random sets of inputs according to their uncertainties, compute $f$ for each, and look at the spread.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: volume of a sphere</b><p>A ball bearing's diameter is $d=2.00\pm0.02$ cm. Find its volume with uncertainty.</p>
<p>$V=\frac\pi6d^3=4.19$ cm³. The relative uncertainty in $d$ is 1%, so in $V=\frac\pi6d^3$ it is $3\times1\%=3\%$, i.e. $0.13$ cm³. Answer: $V=4.19\pm0.13$ cm³.</p></div>

<div class="ex"><b>Example 2: measuring $g$ with a pendulum</b><p>$g=\frac{4\pi^2\ell}{T^2}$, with $\ell=1.000\pm0.002$ m and $T=2.006\pm0.010$ s. Find $g$ and its uncertainty, and say how to improve it.</p>
<p>$g=\frac{39.48\times1.000}{4.024}=9.81$ m/s². Relative uncertainties: length 0.2%, period 0.5%, but the period is squared, so it contributes 1.0%. Combined: $\sqrt{0.2^2+1.0^2}\approx1.02\%$, so $g=9.81\pm0.10$ m/s². The timing dominates. Improve it by timing 20 swings and dividing by 20: the reaction-time error is spread over 20 periods.</p></div>
<!--fig-->

<div class="ex"><b>Example 3: speed of a wave on a string, by dimensions</b><p>How does the wave speed $v$ on a string depend on the tension $F$ (newtons) and the linear density $\mu$ (kg/m)?</p>
<p>Try $v=F^a\mu^b$. Dimensions: $[L T^{-1}]=[M L T^{-2}]^a[M L^{-1}]^b$. M: $a+b=0$. T: $-2a=-1$, so $a=\frac12$ and $b=-\frac12$. L: $a-b=1$ ✓. So $v=\sqrt{F/\mu}$ (the constant turns out to be 1). Tighter strings carry waves faster; heavier strings, slower. That is how a guitarist tunes.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Dropping units mid-calculation.</b> Carry them through; they are a free check.</p>
<p><b>Adding uncertainties in a straight line</b> for independent errors. Use quadrature, unless the errors are correlated.</p>
<p><b>Too many digits.</b> Round the result to match the uncertainty.</p>
<p><b>Thinking averaging cures everything.</b> It reduces random error only; systematic errors stay.</p>
<p><b>Mixing degrees and radians, or °C and K,</b> in formulas. Temperature ratios and gas laws need kelvin.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why must both sides of an equation have the same dimensions?</li>
<li>Derive how a pendulum's period depends on length using dimensions alone.</li>
<li>Why does averaging $N$ readings reduce the uncertainty by $\sqrt N$ rather than $N$?</li>
<li>When does a percentage uncertainty get multiplied rather than combined in quadrature?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Express 1 kWh in joules.</p><details><summary>Show solution</summary><p>$1000\text{ W}\times3600\text{ s}=3.6\times10^6$ J.</p></details></div>
<div class="prob"><p>Use dimensions to find how the wave speed on a string depends on tension $F$ and linear density $\mu$.</p><details><summary>Show solution</summary><p>$v=\sqrt{F/\mu}$ (see Example 3).</p></details></div>
<div class="prob"><p>$g=\frac{4\pi^2\ell}{T^2}$ with $\ell=1.000\pm0.002$ m, $T=2.006\pm0.010$ s. Find $g$ and $\delta g$.</p><details><summary>Show solution</summary><p>$g=9.81$ m/s², relative uncertainty $\sqrt{0.2^2+(2\times0.5)^2}\%\approx1.02\%$, so $\delta g\approx0.10$ m/s².</p></details></div>
<div class="prob"><p>Estimate the number of heartbeats in a human lifetime.</p><details><summary>Show solution</summary><p>$70\times60\times24\times365\times80\approx3\times10^9$.</p></details></div>
<div class="prob"><p>A student claims the time for an object to fall a height $h$ is $t=\frac{2h}g$. Check it with dimensions.</p><details><summary>Show solution</summary><p>[L]/[L T⁻²] = [T²], a time squared. Wrong; the correct formula is $t=\sqrt{2h/g}$.</p></details></div>
<div class="prob"><p>Ten readings of a period have standard deviation 0.05 s. What is the uncertainty of their mean? How many readings would halve it?</p><details><summary>Show solution</summary><p>$0.05/\sqrt{10}\approx0.016$ s. Halving needs four times as many: 40 readings.</p></details></div>
<div class="prob"><p>A rectangle measures $12.0\pm0.1$ cm by $5.0\pm0.1$ cm. Find its area with uncertainty.</p><details><summary>Show solution</summary><p>$A=60$ cm². Relative: $\sqrt{0.83^2+2.0^2}\%\approx2.2\%$, so $A=60\pm1.3$ cm². The short side dominates.</p></details></div>
<div class="prob"><p>A balance always reads 0.3 g too high. You weigh a sample 50 times and average. Is the average now accurate?</p><details><summary>Show solution</summary><p>No. It is very precise but still 0.3 g too high: a systematic error doesn't average away. Calibrate with a known mass and subtract the offset.</p></details></div>
</div>
''', ['d1-1'])
