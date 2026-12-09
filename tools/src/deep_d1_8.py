L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-8', 'Core', r'''
<p>In 1572 the Italian engineer Rafael Bombelli was stuck on a cubic equation, $x^3=15x+4$. The answer is plainly $x=4$ (check: $64=60+4$). But the formula for solving cubics, published a few decades earlier, gave</p>
$$x=\sqrt[3]{2+\sqrt{-121}}+\sqrt[3]{2-\sqrt{-121}}.$$
<p>Square roots of negative numbers were considered meaningless. Yet the formula was right about every other cubic. Bombelli decided to calculate with $\sqrt{-1}$ as if it were an ordinary number, following the normal rules, and watched the impossible parts cancel to leave exactly 4. That was the birth of <b>complex numbers</b>: a "fake" number that gives real answers. Four centuries later, they are not fake at all. Quantum mechanics is written in them, electrical engineers design AC circuits with them, and every MRI scan and phone signal is processed with them. The reason is simple and beautiful: complex numbers turn <em>rotation</em> into <em>multiplication</em>. This lesson shows why.</p>

<h2>Core ideas</h2>

<h3>1. A new number, and its arithmetic</h3>
<p>Introduce a number $i$ with $i^2=-1$. A <b>complex number</b> is $z=a+bi$, with <b>real part</b> $a$ and <b>imaginary part</b> $b$ (both ordinary real numbers). The arithmetic is ordinary algebra, with $i^2$ replaced by $-1$ whenever it appears:</p>
$$(2+3i)+(1-4i)=3-i,\qquad(2+3i)(1-4i)=2-8i+3i-12i^2=2-5i+12=14-5i.$$
<p>Powers of $i$ cycle: $i^1=i$, $i^2=-1$, $i^3=-i$, $i^4=1$, then repeat.</p>
<p><b>Division.</b> The <b>conjugate</b> of $z=a+bi$ is $\bar z=a-bi$. Their product is always real: $(a+bi)(a-bi)=a^2-(bi)^2=a^2+b^2$. So to divide, multiply top and bottom by the conjugate of the bottom, which makes the denominator real:</p>
$$\frac{3+4i}{1-2i}=\frac{(3+4i)(1+2i)}{(1-2i)(1+2i)}=\frac{3+6i+4i-8}{1+4}=\frac{-5+10i}5=-1+2i.$$

<h3>2. The complex plane</h3>
<p>Real numbers live on a line. Complex numbers need two coordinates, so plot $a+bi$ as the point $(a,b)$: real part across, imaginary part up. Now each complex number is also an arrow from the origin, with a length and a direction:</p>
<ul>
<li>the <b>modulus</b> $|z|=\sqrt{a^2+b^2}$ (length, by Pythagoras; note $|z|^2=z\bar z$);</li>
<li>the <b>argument</b> $\arg z=\theta$, the angle from the positive real axis.</li>
</ul>
<p>From the unit circle, $a=r\cos\theta$ and $b=r\sin\theta$, so every complex number can be written in <b>polar form</b> $z=r(\cos\theta+i\sin\theta)$. Example: $1+i$ has $r=\sqrt2$ and $\theta=\frac\pi4$. Adding complex numbers adds the arrows head to tail, exactly like vectors.</p>

<h3>3. Why multiplying rotates</h3>
<p>Start with $i$. Multiply $3+2i$ by $i$: $(3+2i)i=3i+2i^2=-2+3i$. The point $(3,2)$ went to $(-2,3)$: that is a rotation by $90^\circ$ anticlockwise, with the length unchanged. Multiply by $i$ again and you rotate another $90^\circ$ to $(-3,-2)=-(3+2i)$. Two quarter turns make a half turn, which is multiplication by $-1$. So $i^2=-1$ is no longer mysterious: <b>$i$ is a quarter turn</b>, and doing it twice reverses direction.</p>
<!--fig-->
<p>In general, multiply two numbers in polar form and use the trigonometric addition formulas:</p>
$$r_1(\cos\alpha+i\sin\alpha)\cdot r_2(\cos\beta+i\sin\beta)=r_1r_2\big[(\cos\alpha\cos\beta-\sin\alpha\sin\beta)+i(\sin\alpha\cos\beta+\cos\alpha\sin\beta)\big]$$
$$=r_1r_2\big[\cos(\alpha+\beta)+i\sin(\alpha+\beta)\big].$$
<p><b>Multiplying complex numbers multiplies their lengths and adds their angles.</b> That is the whole reason they are useful: any rotation-and-scaling of the plane is just multiplication by one complex number. Try it:</p>
<div class="viz" data-viz="complex"></div>

<h3>4. Euler's formula</h3>
<p>"Add the angles when you multiply" is exactly how exponents behave: $e^a\cdot e^b=e^{a+b}$. That suggests $\cos\theta+i\sin\theta$ behaves like an exponential of $\theta$. It does:</p>
$$e^{i\theta}=\cos\theta+i\sin\theta.$$
<p><b>Why, via series.</b> Substitute $i\theta$ into the series for $e^x$ from the sequences and series lesson, and use $i^2=-1$, $i^3=-i$, $i^4=1$:</p>
$$e^{i\theta}=1+i\theta-\frac{\theta^2}{2!}-i\frac{\theta^3}{3!}+\frac{\theta^4}{4!}+\cdots=\Big(1-\frac{\theta^2}{2!}+\frac{\theta^4}{4!}-\cdots\Big)+i\Big(\theta-\frac{\theta^3}{3!}+\cdots\Big).$$
<p>The brackets are exactly the series for $\cos\theta$ and $\sin\theta$.</p>
<p><b>Why, via motion.</b> The rate of change of $e^{i\theta}$ as $\theta$ increases is $i\,e^{i\theta}$ (the derivative of $e^{kx}$ is $ke^{kx}$). Multiplying by $i$ is a quarter turn, so the velocity is always at right angles to the position, with the same length. A point whose velocity is always perpendicular to its position arrow, at unit speed, moves round a circle of radius 1. Starting at 1 when $\theta=0$, after "time" $\theta$ it has gone an arc $\theta$ round the unit circle: it is at $(\cos\theta,\sin\theta)$.</p>
<p>So every complex number is $z=re^{i\theta}$, and multiplication is exponent arithmetic: $r_1e^{i\alpha}\cdot r_2e^{i\beta}=r_1r_2e^{i(\alpha+\beta)}$. With $\theta=\pi$ (a half turn): $e^{i\pi}=-1$, i.e. $e^{i\pi}+1=0$, linking the five most important constants in mathematics.</p>
<p>A bonus: trig identities become automatic. $e^{i(a+b)}=e^{ia}e^{ib}$; expand both sides and match real and imaginary parts, and the addition formulas for $\cos(a+b)$ and $\sin(a+b)$ fall out.</p>

<h3>5. Powers and roots</h3>
<p>Raising to a power repeats the rotation: $(re^{i\theta})^n=r^ne^{in\theta}$ (<b>de Moivre's theorem</b>). Running it backwards gives roots. Which $z$ satisfy $z^n=1$? We need $r^n=1$, so $r=1$, and $n\theta$ must be a whole number of turns: $n\theta=2\pi k$. So $\theta=\frac{2\pi k}n$ for $k=0,1,\dots,n-1$: <b>$n$ points equally spaced around the unit circle</b>. The cube roots of 1 are $1$, $e^{2\pi i/3}=-\frac12+\frac{\sqrt3}2i$ and $e^{4\pi i/3}=-\frac12-\frac{\sqrt3}2i$: the corners of an equilateral triangle.</p>

<h3>6. Why the complex numbers are "complete"</h3>
<p>Over the reals, $x^2+1=0$ has no solution. Over the complex numbers it has two, $\pm i$. And it never gets worse: the <b>fundamental theorem of algebra</b> says every polynomial of degree $n$ has exactly $n$ complex roots, counting repeats. You never need to invent another kind of number to solve polynomial equations.</p>
<p>If a polynomial has <em>real</em> coefficients, its non-real roots come in <b>conjugate pairs</b>. Why: take the conjugate of the whole equation $p(z)=0$. Conjugation respects adding and multiplying, and leaves real coefficients alone, so $p(\bar z)=0$ too. That is why the quadratic formula gives $-2\pm3i$ as a pair.</p>

<h3>7. Where you will use them</h3>
<ul>
<li><b>Oscillations.</b> Write a vibration as $x(t)=\text{Re}(Ae^{i\omega t})$. Differentiating multiplies by $i\omega$ (a rotation plus scaling), so differential equations for springs and circuits become algebra.</li>
<li><b>AC circuits.</b> Resistors, capacitors and inductors become complex <b>impedances</b> $R$, $\frac1{i\omega C}$, $i\omega L$, and Ohm's law $V=IZ$ works for alternating current. The angle of $Z$ is the phase lag between voltage and current.</li>
<li><b>Quantum mechanics.</b> Wavefunctions are complex; probabilities are $|\psi|^2$. Interference, the heart of quantum behaviour, is the adding of complex arrows that can cancel.</li>
<li><b>Fourier analysis.</b> Any signal is a sum of rotating arrows $e^{i\omega t}$, the idea behind audio compression, MRI and radio.</li>
</ul>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: Bombelli's cubic, solved</b><p>Show that $\sqrt[3]{2+11i}+\sqrt[3]{2-11i}=4$. (Note $\sqrt{-121}=11i$.)</p>
<p>Guess that $\sqrt[3]{2+11i}=2+i$, and check by cubing: $(2+i)^2=4+4i+i^2=3+4i$, then $(3+4i)(2+i)=6+3i+8i+4i^2=2+11i$ ✓. Likewise $(2-i)^3=2-11i$. So the sum is $(2+i)+(2-i)=4$. The imaginary parts cancel, and the real root appears, exactly as Bombelli found.</p></div>

<div class="ex"><b>Example 2: a big power, done by rotation</b><p>Compute $(1+i)^{10}$.</p>
<p>$1+i=\sqrt2\,e^{i\pi/4}$. So $(1+i)^{10}=(\sqrt2)^{10}e^{i\cdot10\pi/4}=32\,e^{i5\pi/2}$. Since $\frac{5\pi}2=2\pi+\frac\pi2$ (a full turn plus a quarter), this is $32e^{i\pi/2}=32i$. Expanding $(1+i)^{10}$ with the binomial theorem would take eleven terms.</p></div>

<div class="ex"><b>Example 3: roots of a complex number</b><p>Find all cube roots of $8i$.</p>
<p>$8i=8e^{i\pi/2}$ (length 8, pointing straight up). A cube root has length $\sqrt[3]8=2$ and angle $\frac{\pi/2+2\pi k}3$: $\frac\pi6$, $\frac{5\pi}6$, $\frac{3\pi}2$. So the roots are $2e^{i\pi/6}=\sqrt3+i$, $2e^{i5\pi/6}=-\sqrt3+i$ and $2e^{i3\pi/2}=-2i$. Check the last: $(-2i)^3=-8i^3=-8(-i)=8i$ ✓.</p></div>
<!--fig-->

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Using $\sqrt a\sqrt b=\sqrt{ab}$ with negatives.</b> $\sqrt{-1}\sqrt{-1}=i\cdot i=-1$, not $\sqrt{1}=1$. Write square roots of negatives as multiples of $i$ first.</p>
<p><b>Wrong quadrant for the argument.</b> $\arctan\frac ba$ only gives angles between $-\frac\pi2$ and $\frac\pi2$; for $-1+\sqrt3i$ the angle is $\frac{2\pi}3$, not $-\frac\pi3$. Sketch the point.</p>
<p><b>Forgetting the other roots.</b> $z^n=w$ has $n$ solutions, not one.</p>
<p><b>Thinking "imaginary" means "not real-world".</b> The name is historical; complex numbers describe measurable things like phase and rotation.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Explain geometrically why $i^2=-1$.</li>
<li>Why does multiplying by the conjugate of the denominator make division possible?</li>
<li>Give two different reasons why $e^{i\theta}$ lies on the unit circle.</li>
<li>Why are the $n$th roots of 1 equally spaced around the circle?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Compute $\dfrac{3+4i}{1-2i}$ and $|3+4i|$.</p><details><summary>Show solution</summary><p>$\frac{(3+4i)(1+2i)}{5}=\frac{-5+10i}5=-1+2i$. $|3+4i|=\sqrt{9+16}=5$.</p></details></div>
<div class="prob"><p>Find $|z|$ and $\arg z$ for $z=-1+\sqrt3i$, and write it as $re^{i\theta}$.</p><details><summary>Show solution</summary><p>$|z|=\sqrt{1+3}=2$. The point is in the second quadrant with reference angle $\frac\pi3$, so $\arg z=\frac{2\pi}3$. $z=2e^{2\pi i/3}$.</p></details></div>
<div class="prob"><p>Solve $z^2+4z+13=0$.</p><details><summary>Show solution</summary><p>$z=\frac{-4\pm\sqrt{16-52}}2=\frac{-4\pm6i}2=-2\pm3i$, a conjugate pair.</p></details></div>
<div class="prob"><p>Find all cube roots of $8i$.</p><details><summary>Show solution</summary><p>$2e^{i(\pi/6+2\pi k/3)}$ for $k=0,1,2$: $\sqrt3+i$, $-\sqrt3+i$, $-2i$.</p></details></div>
<div class="prob"><p>Use Euler's formula to show $\cos\theta=\dfrac{e^{i\theta}+e^{-i\theta}}2$.</p><details><summary>Show solution</summary><p>$e^{-i\theta}=\cos\theta-i\sin\theta$ (since cosine is even and sine odd). Adding to $e^{i\theta}=\cos\theta+i\sin\theta$ cancels the sines, giving $2\cos\theta$.</p></details></div>
<div class="prob"><p>What single multiplication rotates the plane by $60^\circ$ and doubles all distances? Apply it to $1$.</p><details><summary>Show solution</summary><p>Multiply by $2e^{i\pi/3}=1+\sqrt3i$. Applied to 1 it gives $1+\sqrt3i$, which has length 2 and angle $60^\circ$ ✓.</p></details></div>
<div class="prob"><p>Derive the double-angle formulas from $(\cos\theta+i\sin\theta)^2=\cos2\theta+i\sin2\theta$.</p><details><summary>Show solution</summary><p>Expand the left: $\cos^2\theta-\sin^2\theta+2i\sin\theta\cos\theta$. Matching parts: $\cos2\theta=\cos^2\theta-\sin^2\theta$ and $\sin2\theta=2\sin\theta\cos\theta$.</p></details></div>
<div class="prob"><p>A circuit has a resistor $R=3\ \Omega$ and an inductor with $\omega L=4\ \Omega$ in series, so $Z=3+4i$. For a voltage of amplitude 10 V, find the current amplitude and the phase lag.</p><details><summary>Show solution</summary><p>$|Z|=5\ \Omega$, so the current amplitude is $\frac{10}5=2$ A. The phase lag is $\arg Z=\arctan\frac43\approx53^\circ$: the current lags the voltage by that angle.</p></details></div>
</div>
''', ['d1-6', 'd1-7'])
