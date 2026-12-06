L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-1', 'Foundation', r'''
<p>Everything else in this curriculum is built from five operations on numbers. You already know how to do them; this lesson is about doing them <em>fluently</em> and seeing the structure behind them, because that structure comes back in algebra, chemistry, finance and machine learning.</p>

<h2>Core ideas</h2>
<h3>Fractions are division you haven't finished yet</h3>
<p>$\frac{a}{b}$ means "$a$ divided by $b$". The rules all follow from that:</p>
<ul>
<li><b>Multiply:</b> tops times tops, bottoms times bottoms. $\frac{2}{3}\cdot\frac{5}{7}=\frac{10}{21}$.</li>
<li><b>Divide:</b> multiply by the reciprocal. $\frac{2}{3}\div\frac{5}{7}=\frac{2}{3}\cdot\frac{7}{5}=\frac{14}{15}$.</li>
<li><b>Add:</b> you can only add pieces of the same size, so get a common denominator first. $\frac{1}{4}+\frac{1}{6}=\frac{3}{12}+\frac{2}{12}=\frac{5}{12}$.</li>
<li><b>Simplify</b> by dividing top and bottom by their greatest common factor: $\frac{18}{24}=\frac{3}{4}$.</li>
</ul>

<h3>Ratios and proportions</h3>
<p>A ratio $a:b$ compares two quantities. A proportion says two ratios are equal, $\frac{a}{b}=\frac{c}{d}$, which you solve by cross-multiplying: $ad=bc$. This is the single most used tool in chemistry (stoichiometry), recipe scaling, map scales and unit conversion.</p>

<h3>Percentages are multipliers</h3>
<p>"Percent" means "per hundred", so $p\%=\frac{p}{100}$. The habit that separates fluent people from everyone else: <b>treat a percent change as a multiplication</b>.</p>
$$\text{increase by }p\% \;\Rightarrow\; \times\left(1+\tfrac{p}{100}\right)\qquad \text{decrease by }p\% \;\Rightarrow\; \times\left(1-\tfrac{p}{100}\right)$$
<p>So a 25% rise then a 20% fall is $1.25\times0.80=1.00$: you're back where you started. Successive changes multiply; they do not add.</p>
<div class="viz" data-viz="percent"></div>

<h3>Exponents</h3>
<p>$a^n$ means $a$ multiplied by itself $n$ times. Every exponent rule comes from counting factors:</p>
$$a^m a^n=a^{m+n}\qquad \frac{a^m}{a^n}=a^{m-n}\qquad (a^m)^n=a^{mn}\qquad (ab)^n=a^nb^n$$
<p>Then the definitions that keep those rules consistent: $a^0=1$ (because $a^n/a^n=a^{0}$ must equal 1), $a^{-n}=\frac{1}{a^n}$, and $a^{1/n}=\sqrt[n]{a}$, so $a^{m/n}=\left(\sqrt[n]{a}\right)^m$.</p>
<h3>Scientific notation and orders of magnitude</h3>
<p>Science handles huge and tiny numbers as $m\times10^k$ with $1\le m&lt;10$. Avogadro's number is $6.022\times10^{23}$; an electron's mass is $9.11\times10^{-31}$ kg. Multiply by multiplying the $m$'s and adding the $k$'s. Thinking in powers of ten ("is this $10^3$ or $10^6$?") is how scientists sanity-check every answer.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b>
<p>A solution is 12% salt by mass. How many grams of salt are in 350 g of solution, and how much water must you add to dilute it to 8%?</p>
<p>Salt $=0.12\times350=42$ g. After dilution the salt is unchanged, but it must be 8% of the new total: $42=0.08\,T$, so $T=525$ g. Add $525-350=175$ g of water.</p></div>

<h2>Where it's used</h2>
<p>Unit conversions and dilutions in the lab, drug dosing in mg/kg, compound interest, growth rates of cell cultures, learning rates and percentages in ML papers, and every "back-of-the-envelope" estimate in engineering.</p>

<h2>Common mistakes</h2>
<div class="callout warn"><p>Adding percentages that should be multiplied. Writing $\frac{a+b}{c+d}$ for $\frac{a}{c}+\frac{b}{d}$. Thinking $(a+b)^2=a^2+b^2$ (it's $a^2+2ab+b^2$). Forgetting that $-3^2=-9$ but $(-3)^2=9$.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Compute $\frac{3}{8}+\frac{5}{12}$ and $\frac{3}{8}\div\frac{5}{12}$.</p><details><summary>Show solution</summary><p>LCD is 24: $\frac{9}{24}+\frac{10}{24}=\frac{19}{24}$. Division: $\frac{3}{8}\cdot\frac{12}{5}=\frac{36}{40}=\frac{9}{10}$.</p></details></div>
<div class="prob"><p>A price rises 10% then 10% again. What is the total percent increase?</p><details><summary>Show solution</summary><p>$1.1\times1.1=1.21$, so 21%, not 20%.</p></details></div>
<div class="prob"><p>Simplify $\dfrac{(2x^3)^2\,x^{-1}}{4x^{2}}$.</p><details><summary>Show solution</summary><p>$(2x^3)^2=4x^6$. Then $\frac{4x^6\cdot x^{-1}}{4x^2}=x^{6-1-2}=x^3$.</p></details></div>
<div class="prob"><p>Evaluate $27^{2/3}$ and $16^{-3/4}$ without a calculator.</p><details><summary>Show solution</summary><p>$27^{2/3}=(\sqrt[3]{27})^2=3^2=9$. $16^{-3/4}=1/(\sqrt[4]{16})^3=1/2^3=1/8$.</p></details></div>
<div class="prob"><p>A bacterial colony grows 8% per hour. Roughly how long does it take to double? (Hint: try multiplying $1.08$ by itself.)</p><details><summary>Show solution</summary><p>$1.08^9\approx1.999$, so about 9 hours. The "rule of 72" gives $72/8=9$ as a shortcut; you'll see why it works in the logarithms lesson.</p></details></div>
<div class="prob"><p>$(3.0\times10^{8})\times(2.5\times10^{-6})=?$</p><details><summary>Show solution</summary><p>$7.5\times10^{2}=750$.</p></details></div>
</div>
''')

add('d1-8', 'Core', r'''
<p>Complex numbers began as a trick for solving cubic equations and became indispensable. Quantum mechanics is written in them, AC circuit analysis runs on them, and Fourier transforms (the basis of signal processing and MRI) need them. They make rotations and oscillations algebraically simple.</p>

<h2>Core ideas</h2>
<h3>Definition</h3>
<p>Introduce a number $i$ with $i^2=-1$. A complex number is $z=a+bi$ with real part $a$ and imaginary part $b$. Arithmetic is ordinary algebra plus the rule $i^2=-1$:</p>
$$(2+3i)(1-4i)=2-8i+3i-12i^2=14-5i.$$
<p>The <b>conjugate</b> $\bar z=a-bi$ flips the sign of the imaginary part, and $z\bar z=a^2+b^2$ is real. That's how you divide: multiply top and bottom by the conjugate of the denominator.</p>

<h3>The complex plane</h3>
<p>Plot $a+bi$ as the point $(a,b)$. Now a complex number has a <b>modulus</b> $|z|=\sqrt{a^2+b^2}$ (length) and an <b>argument</b> $\arg z=\theta$ (angle from the positive real axis). So</p>
$$z=r(\cos\theta+i\sin\theta).$$
<p>Addition is vector addition. Multiplication is where it gets interesting: <b>multiply the lengths, add the angles</b>. Multiplying by $i$ is a $90^\circ$ rotation. Try it:</p>
<div class="viz" data-viz="complex"></div>

<h3>Euler's formula</h3>
$$e^{i\theta}=\cos\theta+i\sin\theta$$
<p>This is the most important formula in applied mathematics. It follows from the power series of $e^x$, $\sin x$ and $\cos x$ (you'll meet these in sequences and series). It means every complex number can be written $z=re^{i\theta}$, and then multiplication is just exponent rules: $r_1e^{i\theta_1}\cdot r_2e^{i\theta_2}=r_1r_2e^{i(\theta_1+\theta_2)}$. Setting $\theta=\pi$ gives $e^{i\pi}+1=0$.</p>
<p>It also proves your trig identities instantly: $e^{i(a+b)}=e^{ia}e^{ib}$, and expanding both sides and matching real and imaginary parts gives the addition formulas.</p>

<h3>De Moivre and roots</h3>
<p>$(re^{i\theta})^n=r^ne^{in\theta}$. The $n$-th roots of a number are $n$ points equally spaced around a circle. The cube roots of 1 are $1,\;e^{2\pi i/3},\;e^{4\pi i/3}$.</p>

<h3>Why complex numbers are "complete"</h3>
<p>The fundamental theorem of algebra: every polynomial of degree $n$ has exactly $n$ complex roots (counting repeats). Real-coefficient polynomials have non-real roots in conjugate pairs. So $x^2+1=0$ isn't "unsolvable", its roots are $\pm i$.</p>

<h3>Where you'll use them</h3>
<ul><li><b>Oscillations:</b> write $x(t)=\text{Re}(Ae^{i\omega t})$. Differentiating just multiplies by $i\omega$, so differential equations become algebra.</li>
<li><b>Circuits:</b> resistors, capacitors and inductors become complex impedances $R$, $\frac{1}{i\omega C}$, $i\omega L$, and AC circuits obey Ohm's law.</li>
<li><b>Quantum mechanics:</b> wavefunctions are complex; probabilities are $|\psi|^2$.</li>
<li><b>Fourier analysis:</b> any signal is a sum of $e^{i\omega t}$ terms.</li></ul>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Compute $(1+i)^{10}$.</p>
<p>$1+i=\sqrt2\,e^{i\pi/4}$. So $(1+i)^{10}=(\sqrt2)^{10}e^{i10\pi/4}=32\,e^{i5\pi/2}=32\,e^{i\pi/2}=32i$. Expanding with the binomial theorem would take far longer.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Compute $\dfrac{3+4i}{1-2i}$.</p><details><summary>Show solution</summary><p>$\frac{(3+4i)(1+2i)}{1+4}=\frac{3+6i+4i-8}{5}=-1+2i$.</p></details></div>
<div class="prob"><p>Find $|z|$ and $\arg z$ for $z=-1+\sqrt3 i$.</p><details><summary>Show solution</summary><p>$|z|=2$; second quadrant with reference angle $\pi/3$, so $\arg z=2\pi/3$.</p></details></div>
<div class="prob"><p>Solve $z^2+4z+13=0$.</p><details><summary>Show solution</summary><p>$z=\frac{-4\pm\sqrt{16-52}}{2}=-2\pm3i$.</p></details></div>
<div class="prob"><p>Find all cube roots of $8i$.</p><details><summary>Show solution</summary><p>$8i=8e^{i\pi/2}$. Roots: $2e^{i(\pi/6+2\pi k/3)}$ for $k=0,1,2$: $\sqrt3+i$, $-\sqrt3+i$, $-2i$.</p></details></div>
<div class="prob"><p>Use Euler's formula to show $\cos\theta=\dfrac{e^{i\theta}+e^{-i\theta}}{2}$.</p><details><summary>Show solution</summary><p>$e^{-i\theta}=\cos\theta-i\sin\theta$. Adding to $e^{i\theta}$ cancels the sines: $2\cos\theta$.</p></details></div>
</div>
''', ['d1-6', 'd1-7'])
