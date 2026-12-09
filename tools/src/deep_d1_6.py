L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-6', 'Foundation', r'''
<p>You stand 50 m from a tall building, tilt your head back, and measure that the top is $38^\circ$ above the horizontal. How tall is it? You cannot climb it and you do not have a 40-metre tape. Yet the answer is about 39 m, and you can get it from a single multiplication. Why should the <em>angle</em> alone tell you how height relates to distance? The answer, similar triangles, is the seed of trigonometry. From it grows a second, bigger idea: the same two functions that solve triangles also describe <em>anything that repeats</em>, such as sound, light, alternating current, a swinging pendulum and the seasons. This lesson builds both from scratch and derives the key formulas rather than asking you to memorise them.</p>

<h2>Core ideas</h2>

<h3>1. Why an angle fixes a ratio</h3>
<p>Draw a right triangle with a $38^\circ$ angle. Make it small (base 5 cm) and measure the height: about 3.9 cm. Draw a bigger one (base 50 cm): the height is 39 cm. Doubling the base doubles the height. Triangles with the same angles are <b>similar</b>: same shape, different scale, so all their corresponding sides are in the same ratios. Therefore the ratio $\frac{\text{height}}{\text{base}}$ is a property of the <em>angle</em>, not of how big you drew the triangle.</p>
<p>Because these ratios are so useful, the three main ones are named. For an angle $\theta$ in a right triangle, with sides measured relative to $\theta$ (<b>opposite</b> is across from it, <b>adjacent</b> is next to it, <b>hypotenuse</b> is the longest side):</p>
$$\sin\theta=\frac{\text{opposite}}{\text{hypotenuse}},\qquad \cos\theta=\frac{\text{adjacent}}{\text{hypotenuse}},\qquad \tan\theta=\frac{\text{opposite}}{\text{adjacent}}=\frac{\sin\theta}{\cos\theta}.$$
<p>The building: $\tan38^\circ\approx0.78$, so the height is $50\times0.78\approx39$ m. A calculator button just stores a table of these ratios, measured once and for all.</p>

<h3>2. Exact values from two shapes you already know</h3>
<p>Some ratios can be found exactly with geometry alone.</p>
<p><b>$45^\circ$.</b> Cut a square along its diagonal. You get a right triangle with two equal angles of $45^\circ$ and two equal legs, say 1 and 1. Pythagoras gives the hypotenuse $\sqrt{1^2+1^2}=\sqrt2$. So $\sin45^\circ=\cos45^\circ=\frac1{\sqrt2}=\frac{\sqrt2}2$ and $\tan45^\circ=1$.</p>
<p><b>$30^\circ$ and $60^\circ$.</b> Cut an equilateral triangle of side 2 in half straight down the middle. Each half is a right triangle with hypotenuse 2, a short leg 1 (half the base), and a tall leg $\sqrt{2^2-1^2}=\sqrt3$. The angles are $30^\circ$ (at the top) and $60^\circ$ (at the base). So $\sin30^\circ=\frac12$, $\cos30^\circ=\frac{\sqrt3}2$, $\sin60^\circ=\frac{\sqrt3}2$, $\cos60^\circ=\frac12$.</p>
<table>
<tr><th>Angle</th><th>$0^\circ$</th><th>$30^\circ$</th><th>$45^\circ$</th><th>$60^\circ$</th><th>$90^\circ$</th></tr>
<tr><td>$\sin$</td><td>$0$</td><td>$\frac12$</td><td>$\frac{\sqrt2}2$</td><td>$\frac{\sqrt3}2$</td><td>$1$</td></tr>
<tr><td>$\cos$</td><td>$1$</td><td>$\frac{\sqrt3}2$</td><td>$\frac{\sqrt2}2$</td><td>$\frac12$</td><td>$0$</td></tr>
</table>
<p>You do not need to memorise this: sketch the two triangles and read it off. The pattern ($\sqrt0/2,\sqrt1/2,\sqrt2/2,\sqrt3/2,\sqrt4/2$ for sine) is a handy check.</p>
<!--fig-->

<h3>3. Radians: measuring angles by arc length</h3>
<p>Degrees are an accident of history (360 is convenient to divide). A more natural measure uses the circle itself. Stand at the centre of a circle of radius $r$ and look at an arc of length $s$ on the edge. The <b>angle in radians</b> is $\theta=\frac sr$, the arc divided by the radius. One radian is the angle whose arc is exactly one radius long. The full circle has arc $2\pi r$, so a full turn is $2\pi$ radians, and</p>
$$\pi\text{ rad}=180^\circ,\qquad 1\text{ rad}\approx57.3^\circ.$$
<p>Why bother? Arc length becomes simply $s=r\theta$, and sector area $\tfrac12r^2\theta$. An angle in radians is a pure number (length divided by length), which is why formulas in physics and calculus come out clean. For example, $\sin\theta\approx\theta$ for small $\theta$ is only true in radians, and the derivative of $\sin x$ is $\cos x$ only in radians.</p>

<h3>4. The unit circle: extending beyond $90^\circ$</h3>
<p>A right triangle has no room for a $120^\circ$ angle, or $-30^\circ$. To extend the definitions, put the triangle inside a circle of radius 1 centred at the origin. Take a point $P$ on the circle at angle $\theta$ measured anticlockwise from the positive $x$-axis. Drop a vertical line from $P$ to the $x$-axis. This makes a right triangle with hypotenuse 1 (the radius), so</p>
$$\cos\theta=\frac{\text{adjacent}}{1}=x\text{-coordinate of }P,\qquad \sin\theta=\frac{\text{opposite}}{1}=y\text{-coordinate of }P.$$
<p>That is the definition now: $P=(\cos\theta,\sin\theta)$. It works for every angle, however big or negative, because a point can go round the circle as many times as you like. In the second quadrant ($90^\circ$ to $180^\circ$) the point is left of the axis, so cosine is negative; in the third both are negative; and so on. The unit circle shows the symmetries at once: reflecting $P$ across the $x$-axis turns $\theta$ into $-\theta$, so $\cos(-\theta)=\cos\theta$ and $\sin(-\theta)=-\sin\theta$.</p>
<div class="viz" data-viz="unitcircle"></div>
<p>The graph of $\sin\theta$ is nothing more than the height of $P$ plotted against the angle as the point goes round. After a full turn the point is back where it started, so $\sin(\theta+2\pi)=\sin\theta$: the function <b>repeats every $2\pi$</b>. This is why sine and cosine describe periodic things. A pendulum's swing, a wheel's rim, the tides and the voltage from a wall socket all follow this circular motion, viewed edge-on.</p>

<h3>5. The key identity, from Pythagoras</h3>
<p>The point $P=(\cos\theta,\sin\theta)$ is on the circle $x^2+y^2=1$, so automatically</p>
$$\sin^2\theta+\cos^2\theta=1.$$
<p>This is just Pythagoras, restated. Divide by $\cos^2\theta$ and you get $\tan^2\theta+1=\frac1{\cos^2\theta}$ as well. If you know $\sin\theta=0.6$, you know $\cos\theta=\pm0.8$, and the quadrant decides the sign.</p>

<h3>6. The addition formulas, derived</h3>
<p>Can we find $\cos(a-b)$ from the values at $a$ and $b$? Place two points on the unit circle: $P=(\cos a,\sin a)$ and $Q=(\cos b,\sin b)$. The angle between the radii $OP$ and $OQ$ is $a-b$. We will compute the squared distance $PQ^2$ in two ways.</p>
<p><b>By coordinates</b> (distance formula):</p>
$$PQ^2=(\cos a-\cos b)^2+(\sin a-\sin b)^2=\underbrace{(\cos^2a+\sin^2a)}_{1}+\underbrace{(\cos^2b+\sin^2b)}_{1}-2(\cos a\cos b+\sin a\sin b).$$
<p><b>By the law of cosines</b> in triangle $OPQ$ with two sides of length 1 and angle $a-b$ between them: $PQ^2=1+1-2\cos(a-b)$.</p>
<p>Equate the two: $2-2\cos(a-b)=2-2(\cos a\cos b+\sin a\sin b)$. Hence</p>
$$\cos(a-b)=\cos a\cos b+\sin a\sin b.$$
<!--fig-->
<p>Everything else follows by substitution. Replace $b$ with $-b$ and use $\cos(-b)=\cos b$, $\sin(-b)=-\sin b$:</p>
$$\cos(a+b)=\cos a\cos b-\sin a\sin b.$$
<p>For sine, use the fact that a sine is a shifted cosine: $\sin x=\cos(\tfrac\pi2-x)$. Then</p>
$$\sin(a+b)=\cos\big((\tfrac\pi2-a)-b\big)=\sin a\cos b+\cos a\sin b.$$
<p>Setting $b=a$ gives the <b>double-angle formulas</b>: $\sin2a=2\sin a\cos a$ and $\cos2a=\cos^2a-\sin^2a=1-2\sin^2a=2\cos^2a-1$ (the last two forms use $\sin^2+\cos^2=1$). These identities let you rewrite products of waves as sums, which is the foundation of how radio signals are mixed and how Fourier analysis works.</p>

<h3>7. Triangles that are not right-angled</h3>
<p><b>Law of cosines.</b> Put vertex $C$ at the origin with side $b$ along the $x$-axis, so $A=(b,0)$. Side $a$ goes at angle $C$, so $B=(a\cos C,\;a\sin C)$. The third side $c=AB$ has</p>
$$c^2=(a\cos C-b)^2+(a\sin C)^2=a^2(\cos^2C+\sin^2C)-2ab\cos C+b^2=a^2+b^2-2ab\cos C.$$
<p>This is Pythagoras with a correction: when $C=90^\circ$ the cosine is 0 and you recover $c^2=a^2+b^2$. For an acute angle the correction shortens $c$; for an obtuse angle it lengthens it.</p>
<p><b>Area and the law of sines.</b> With side $b$ as the base, the height is $a\sin C$, so the area is $\tfrac12ab\sin C$. The same area can be written starting from any other pair of sides: $\tfrac12bc\sin A=\tfrac12ab\sin C$. Divide by $\tfrac12abc$: $\frac{\sin A}{a}=\frac{\sin C}{c}$. That is the <b>law of sines</b>: $\frac a{\sin A}=\frac b{\sin B}=\frac c{\sin C}$. Use the law of cosines when you know two sides and the angle between them (or three sides); use the law of sines when you know an angle and its opposite side.</p>

<h3>8. Waves</h3>
<p>Imagine a point going round a circle of radius $A$ at a steady rate, and look at its height. At time $t$ the angle is $\omega t$ ($\omega$ is the <b>angular frequency</b>, in radians per second), so the height is $A\sin(\omega t)$. Add a starting angle $\phi$ (the <b>phase</b>) and a baseline $D$, and you have the general wave</p>
$$y=A\sin(\omega t+\phi)+D.$$
<p>The <b>amplitude</b> $A$ is the peak height above the baseline. The <b>period</b> is the time for one full turn: $\omega T=2\pi$, so $T=\frac{2\pi}\omega$. The <b>frequency</b> $f=\frac1T$ is the number of cycles per second, so $\omega=2\pi f$. A cosine is the same wave shifted by a quarter turn.</p>
<div class="viz" data-viz="sinewave"></div>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: two measurements, no tape</b><p>You can't get close to the base of a tower. From one spot the top is at $30^\circ$ elevation. You walk 40 m towards it and it is at $45^\circ$. How tall is it?</p>
<p>Let $h$ be the height and $d$ the new distance from the base. At $45^\circ$: $\tan45^\circ=1=\frac hd$, so $d=h$. At the first spot the distance was $d+40=h+40$: $\tan30^\circ=\frac1{\sqrt3}=\frac h{h+40}$.</p>
<p>Cross-multiply: $h+40=\sqrt3\,h$, so $h(\sqrt3-1)=40$ and $h=\frac{40}{\sqrt3-1}=20(\sqrt3+1)\approx54.6$ m.</p></div>
<!--fig-->

<div class="ex"><b>Example 2: combining two forces</b><p>Forces of 30 N and 40 N pull on one point, with $60^\circ$ between them. Find the resultant.</p>
<p>Draw the forces head to tail. The triangle's sides are 30, 40 and the resultant $R$. The angle <em>inside</em> the triangle between the 30 and 40 sides is $180^\circ-60^\circ=120^\circ$ (the exterior angle is $60^\circ$). Law of cosines:</p>
<p>$R^2=30^2+40^2-2(30)(40)\cos120^\circ=900+1600-2400(-\tfrac12)=3700$. So $R\approx60.8$ N.</p>
<p>Check: if the forces were aligned the resultant would be 70 N, and if opposite, 10 N. At $60^\circ$ apart we land in between, closer to 70. It makes sense.</p></div>

<div class="ex"><b>Example 3: solving a trig equation</b><p>Solve $2\cos^2x-\cos x-1=0$ for $0\le x&lt;2\pi$.</p>
<p>Treat $c=\cos x$ as the unknown: $2c^2-c-1=0$ factors as $(2c+1)(c-1)=0$, so $\cos x=-\tfrac12$ or $\cos x=1$.</p>
<p>$\cos x=1$: the point is at $(1,0)$, so $x=0$. $\cos x=-\tfrac12$: the point has $x$-coordinate $-\tfrac12$. There are two such points on the circle, in the second and third quadrants, both with reference angle $\frac\pi3$: $x=\frac{2\pi}3$ and $x=\frac{4\pi}3$.</p>
<p>The unit circle is what tells you there are <em>two</em> answers. A calculator's $\arccos$ gives only the first.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Wrong mode.</b> A calculator in degrees when the problem uses radians (or the reverse) is the most common source of nonsense answers. $\sin(30)$ is 0.5 in degrees and $-0.99$ in radians.</p>
<p><b>$\sin^{-1}x$ is not $\frac1{\sin x}$.</b> It means $\arcsin x$, the inverse function. The reciprocal is $\csc x$.</p>
<p><b>Missing solutions.</b> $\arcsin$ returns only angles between $-\frac\pi2$ and $\frac\pi2$. Other solutions come from the symmetry of the unit circle, as in Example 3.</p>
<p><b>Distributing a sine.</b> $\sin(a+b)\ne\sin a+\sin b$. Try $a=b=90^\circ$: the left is 0, the right is 2.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Explain why the ratio opposite/adjacent depends on the angle but not the size of the triangle.</li>
<li>Sketch the equilateral triangle cut in half and read off $\sin30^\circ$, $\cos30^\circ$ and $\tan30^\circ$.</li>
<li>Using the unit circle, explain why $\sin(\pi-\theta)=\sin\theta$ and $\cos(\pi-\theta)=-\cos\theta$.</li>
<li>Why is a radian "natural"? Where does $s=r\theta$ come from?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Convert $225^\circ$ to radians and find its sine and cosine exactly.</p><details><summary>Show solution</summary><p>$225\times\frac\pi{180}=\frac{5\pi}4$. This is in the third quadrant with reference angle $45^\circ$, where both coordinates are negative: $\sin=\cos=-\frac{\sqrt2}2$.</p></details></div>
<div class="prob"><p>Solve $2\sin x=1$ for $0\le x&lt;2\pi$.</p><details><summary>Show solution</summary><p>$\sin x=\tfrac12$. The height $\frac12$ occurs at the reference angle $\frac\pi6$ and its mirror in the second quadrant: $x=\frac\pi6$ and $x=\frac{5\pi}6$.</p></details></div>
<div class="prob"><p>Prove $\dfrac{1-\cos2x}{\sin2x}=\tan x$.</p><details><summary>Show solution</summary><p>Use $1-\cos2x=2\sin^2x$ and $\sin2x=2\sin x\cos x$: $\frac{2\sin^2x}{2\sin x\cos x}=\frac{\sin x}{\cos x}=\tan x$.</p></details></div>
<div class="prob"><p>Find $\cos75^\circ$ exactly.</p><details><summary>Show solution</summary><p>$\cos(45^\circ+30^\circ)=\cos45\cos30-\sin45\sin30=\frac{\sqrt2}2\cdot\frac{\sqrt3}2-\frac{\sqrt2}2\cdot\frac12=\frac{\sqrt6-\sqrt2}4\approx0.259$.</p></details></div>
<div class="prob"><p>Mains electricity in Europe is $v(t)=325\sin(2\pi\cdot50\,t)$ volts, with $t$ in seconds. Give the amplitude, frequency and period, and the voltage at $t=0.005$ s.</p><details><summary>Show solution</summary><p>Amplitude 325 V, frequency 50 Hz, period $\frac1{50}=0.02$ s. At $t=0.005$ s (a quarter period): $\sin(2\pi\cdot50\cdot0.005)=\sin\frac\pi2=1$, so $v=325$ V, the peak.</p></details></div>
<div class="prob"><p>A ladder 6 m long leans against a wall at $70^\circ$ to the ground. How high up the wall does it reach, and how far is its foot from the wall?</p><details><summary>Show solution</summary><p>Height $=6\sin70^\circ\approx5.64$ m. Foot distance $=6\cos70^\circ\approx2.05$ m. Check: $5.64^2+2.05^2\approx36$ ✓.</p></details></div>
<div class="prob"><p>In triangle $ABC$, $a=7$, $b=9$ and $C=50^\circ$. Find $c$ and the area.</p><details><summary>Show solution</summary><p>$c^2=49+81-2(7)(9)\cos50^\circ=130-126(0.6428)=49.0$, so $c\approx7.0$. Area $=\tfrac12(7)(9)\sin50^\circ=31.5(0.766)\approx24.1$.</p></details></div>
<div class="prob"><p>Show that $\sin3x=3\sin x-4\sin^3x$.</p><details><summary>Show solution</summary><p>$\sin3x=\sin(2x+x)=\sin2x\cos x+\cos2x\sin x=2\sin x\cos^2x+(1-2\sin^2x)\sin x$. Replace $\cos^2x=1-\sin^2x$: $2\sin x-2\sin^3x+\sin x-2\sin^3x=3\sin x-4\sin^3x$.</p></details></div>
</div>
''', ['d1-5', 'd1-3'])
