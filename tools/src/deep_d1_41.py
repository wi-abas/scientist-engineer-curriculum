L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-41', 'Advanced', r'''
<p>Try to compute $\int_{-\infty}^{\infty}\frac{\cos x}{1+x^2}\,dx$. The integrand is a gentle, wiggling, decaying curve, and the integral obviously converges, but no antiderivative made of elementary functions exists. Substitutions and integration by parts go nowhere. Yet the answer is exactly $\frac{\pi}{e}\approx1.156$, and you can get it in three lines by stepping off the real line into the complex plane, walking around a semicircle, and picking up a single number at the point $z=i$. Why on earth should a detour through imaginary numbers compute a real area? Because functions that can be differentiated in the complex sense are astonishingly rigid: their values along a closed loop are almost entirely determined by a few special points inside it. This lesson derives that rigidity from one definition and turns it into a tool for integrals, stability analysis and 2D physics.</p>

<h2>Core ideas</h2>

<h3>1. Complex differentiability is a strong demand</h3>
<p>Write $z=x+iy$ and $f(z)=u(x,y)+iv(x,y)$ with $u,v$ real. We call $f$ <b>holomorphic</b> (or analytic) at $z_0$ if $f'(z_0)=\lim_{h\to0}\frac{f(z_0+h)-f(z_0)}{h}$ exists, where the complex number $h$ may shrink to zero from <em>any</em> direction in the plane, and must always give the same answer. In real calculus $h$ approaches only from left or right; here there are infinitely many directions, so the condition is far stronger.</p>
<p>Test two directions. Along the real axis ($h$ real), the quotient becomes $u_x+iv_x$. Along the imaginary axis ($h=ik$, $k$ real), it becomes $\frac{u_y+iv_y}{i}=v_y-iu_y$. For these to agree, real and imaginary parts must match:</p>
$$u_x=v_y,\qquad u_y=-v_x.$$
<p>These are the <b>Cauchy–Riemann equations</b>. Check $f=z^2=(x^2-y^2)+i(2xy)$: $u_x=2x=v_y$ and $u_y=-2y=-v_x$. It passes, as do polynomials, $e^z$, $\sin z$ and $\log z$ away from its branch cut. Now try $f=\bar z=x-iy$: $u_x=1$ but $v_y=-1$. It fails everywhere, even though it is a perfectly smooth map of the plane. Complex differentiability is not just smoothness.</p>

<h3>2. What the rigidity buys</h3>
<p><b>Harmonic parts.</b> Differentiate the first equation by $x$ and the second by $y$: $u_{xx}=v_{yx}$ and $u_{yy}=-v_{xy}$. Adding, and using that mixed partials are equal, gives $u_{xx}+u_{yy}=0$. The same holds for $v$. So the real and imaginary parts of every holomorphic function solve Laplace's equation: they are ready-made solutions for 2D steady heat flow, electrostatics and ideal fluid flow.</p>
<p><b>Angles are preserved.</b> Near $z_0$, $f(z_0+h)\approx f(z_0)+f'(z_0)h$. Multiplying a small displacement $h$ by the complex number $f'(z_0)$ scales it by $|f'(z_0)|$ and rotates it by $\arg f'(z_0)$, the same for every direction. So tiny shapes keep their angles: the map is <b>conformal</b>. For $f=z^2$ at $z_0=1+i$, $f'=2+2i$: every small arrow is stretched by $2\sqrt2\approx2.83$ and turned by 45°. Engineers use conformal maps to turn awkward regions into simple ones; the Joukowski map $z+\frac1z$ turns a circle into an aerofoil.</p>

<h3>3. Contour integrals and the one integral that matters</h3>
<p>To integrate along a path $\gamma(t)$ for $a\le t\le b$, substitute $z=\gamma(t)$, $dz=\gamma'(t)dt$: $\int_\gamma f\,dz=\int_a^bf(\gamma(t))\gamma'(t)\,dt$. Take the unit circle, $z=e^{i\theta}$ with $dz=ie^{i\theta}d\theta$, and integrate $z^n$ for an integer $n$:</p>
$$\oint z^n\,dz=\int_0^{2\pi}e^{in\theta}\,ie^{i\theta}\,d\theta=i\int_0^{2\pi}e^{i(n+1)\theta}\,d\theta.$$
<p>If $n+1\neq0$, the integrand is a full number of turns of $\cos+i\sin$ and integrates to zero. If $n=-1$, the integrand is 1 and the result is $2\pi i$. So among all powers, <b>only $\frac1z$ survives a loop</b>, giving $2\pi i$. Everything below is this one computation in disguise.</p>

<h3>4. Cauchy's theorem: why loops give zero</h3>
<p>Expand $\oint f\,dz=\oint(u+iv)(dx+i\,dy)=\oint(u\,dx-v\,dy)+i\oint(v\,dx+u\,dy)$. Green's theorem converts each loop integral into an area integral over the enclosed region $D$: $\oint P\,dx+Q\,dy=\iint_D(Q_x-P_y)\,dA$. This gives $\iint(-v_x-u_y)\,dA+i\iint(u_x-v_y)\,dA$. Both integrands vanish by Cauchy–Riemann. So:</p>
<p><b>Cauchy's theorem.</b> If $f$ is holomorphic on and inside a closed curve, $\oint f\,dz=0$.</p>
<p>The practical consequence: you can deform a contour freely, without changing the integral, as long as you do not drag it across a point where $f$ misbehaves. Integrals are determined by the <em>singularities</em> enclosed, not by the detailed path.</p>
<p>Compare this with idea 3. For $n\ge0$, $z^n$ is holomorphic everywhere, so Cauchy's theorem predicts zero, as we found. For negative $n$ there is a singularity at 0, so the theorem says nothing, and indeed $\frac1z$ gives $2\pi i$. But $\frac1{z^2}$ also gives zero: it has an antiderivative, $-\frac1z$, which returns to the same value after a full loop. $\frac1z$ does not, because its antiderivative $\log z$ gains $2\pi i$ each time you circle the origin (the angle increases by $2\pi$). That extra $2\pi i$ is the whole of residue theory.</p>

<h3>5. Residues: the one number that survives</h3>
<p>Near an isolated singularity $z_0$, a holomorphic function can be written as a <b>Laurent series</b>, a power series that also allows negative powers: $f=\sum_{n=-\infty}^{\infty}a_n(z-z_0)^n$. Shrink a loop down around $z_0$ (allowed by Cauchy's theorem) and integrate term by term. By idea 3 every term gives zero except $a_{-1}(z-z_0)^{-1}$, which gives $2\pi i\,a_{-1}$. The coefficient $a_{-1}$ is the <b>residue</b>. With several singularities inside a loop, deform the loop into small circles around each one:</p>
$$\oint_\gamma f\,dz=2\pi i\sum_k\text{Res}(f,z_k).$$
<p>For a <b>simple pole</b> (where $f$ behaves like $\frac{c}{z-z_0}$), multiply by $(z-z_0)$ and take the limit: $\text{Res}=\lim_{z\to z_0}(z-z_0)f(z)$. If $f=\frac{g}{h}$ with $h(z_0)=0$, this becomes $\frac{g(z_0)}{h'(z_0)}$. For higher-order poles, read $a_{-1}$ from the series: $\frac{e^z}{z^2}=\frac{1+z+\frac{z^2}2+\dots}{z^2}=\frac1{z^2}+\frac1z+\frac12+\dots$, so the residue at 0 is 1.</p>

<h3>6. Cauchy's integral formula: the boundary knows the inside</h3>
<p>If $f$ is holomorphic, then $\frac{f(z)}{z-z_0}$ has a simple pole at $z_0$ with residue $f(z_0)$. The residue theorem then gives</p>
$$f(z_0)=\frac{1}{2\pi i}\oint\frac{f(z)}{z-z_0}\,dz.$$
<p>The values on a loop fix every value inside. Differentiating under the integral sign as many times as you like shows $f$ has derivatives of every order, so one complex derivative guarantees infinitely many, and $f$ equals its Taylor series. Another consequence, <b>Liouville's theorem</b>: a function holomorphic on the whole plane and bounded is constant. Apply it to $\frac1{p(z)}$ for a polynomial $p$ with no roots: it would be bounded and entire, hence constant, which is absurd. So every non-constant polynomial has a complex root: the fundamental theorem of algebra.</p>

<h3>7. Real integrals by a complex detour</h3>
<p>Take $I=\int_{-\infty}^\infty\frac{dx}{1+x^2}$. Integrate $f=\frac1{1+z^2}$ along the real axis from $-R$ to $R$, then back around the upper semicircle of radius $R$. On the arc $|1+z^2|\ge R^2-1$, so the arc integral is at most (length)×(max size) $=\frac{\pi R}{R^2-1}\to0$ as $R\to\infty$. So $I$ equals the whole closed-loop integral. The only pole inside is $z=i$ (since $1+z^2=(z-i)(z+i)$), with residue $\frac{1}{2i}$. Hence $I=2\pi i\cdot\frac1{2i}=\pi$, which matches $[\arctan x]_{-\infty}^{\infty}=\pi$.</p>
<p>Now the opening puzzle. Use $f=\frac{e^{iz}}{1+z^2}$, whose real part on the real axis is $\frac{\cos x}{1+x^2}$. On the upper arc, $|e^{iz}|=e^{-y}\le1$, so the arc still vanishes. The residue at $i$ is $\frac{e^{i\cdot i}}{2i}=\frac{e^{-1}}{2i}$. So the integral is $2\pi i\cdot\frac{e^{-1}}{2i}=\frac{\pi}{e}$. It is real, so it is exactly $\int\frac{\cos x}{1+x^2}dx$, and the $\sin$ part integrates to zero, as symmetry demands.</p>

<h3>8. Where else this appears</h3>
<p>Counting: $\frac{1}{2\pi i}\oint\frac{f'}{f}dz$ equals (number of zeros) minus (number of poles) inside the loop, because each zero of order $m$ makes $\frac{f'}{f}$ look like $\frac{m}{z-z_0}$. This <b>argument principle</b> is the basis of the Nyquist stability criterion in control theory. Inverse Laplace and Fourier transforms are contour integrals evaluated by residues. <b>Analytic continuation</b> (extending a holomorphic function uniquely beyond where its formula converges) defines the Riemann zeta function everywhere and sets up the Riemann hypothesis. In physics, the poles of a response function are the resonances of the system.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: two poles</b><p>Evaluate $\int_{-\infty}^\infty\frac{dx}{(x^2+1)(x^2+4)}$.</p>
<p>Close in the upper half-plane; poles at $i$ and $2i$. At $i$: $\frac{1}{(z+i)(z^2+4)}\big|_{z=i}=\frac{1}{2i\cdot3}=\frac{1}{6i}$. At $2i$: $\frac{1}{(z^2+1)(z+2i)}\big|_{z=2i}=\frac{1}{(-3)(4i)}=-\frac1{12i}$. Sum: $\frac{1}{12i}$. Integral $=2\pi i\cdot\frac1{12i}=\frac\pi6\approx0.524$.</p></div>

<div class="ex"><b>Example 2: a loop that encloses different poles</b><p>Compute $\oint\frac{dz}{z(z-1)}$ around $|z|=2$ and around $|z|=\frac12$.</p>
<p>Residues: at 0, $\frac{1}{0-1}=-1$; at 1, $\frac1{1}=1$. The circle $|z|=2$ encloses both: $2\pi i(-1+1)=0$. The circle $|z|=\frac12$ encloses only 0: $-2\pi i$. Same function, different answer, because different singularities are enclosed.</p></div>

<div class="ex"><b>Example 3: a trigonometric integral</b><p>Evaluate $\int_0^{2\pi}\frac{d\theta}{2+\cos\theta}$.</p>
<p>Put $z=e^{i\theta}$, so $\cos\theta=\frac12(z+\frac1z)$ and $d\theta=\frac{dz}{iz}$. The integrand becomes $\frac{2}{i(z^2+4z+1)}$. Its poles are $z=-2\pm\sqrt3$; only $-2+\sqrt3\approx-0.268$ lies inside the unit circle. Residue: $\frac{2}{i(2z+4)}=\frac{2}{i\cdot2\sqrt3}=\frac{1}{i\sqrt3}$. Integral $=2\pi i\cdot\frac{1}{i\sqrt3}=\frac{2\pi}{\sqrt3}\approx3.63$.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Checking only one direction.</b> A function can have partial derivatives everywhere and still not be holomorphic; you need Cauchy–Riemann.</p>
<p><b>Counting poles outside the contour.</b> Only enclosed singularities contribute. Draw the contour.</p>
<p><b>Assuming the arc vanishes.</b> Always bound it. For $\frac{e^{iz}}{1+z^2}$ close upward (where $e^{iz}$ decays); for $e^{-iz}$ close downward.</p>
<p><b>Missing the orientation.</b> The residue theorem assumes anticlockwise loops; clockwise gives a minus sign.</p>
<p><b>Using the simple-pole formula on a double pole.</b> For $\frac{e^z}{z^2}$, $\lim z\,f(z)$ diverges; expand the series instead.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Derive the Cauchy–Riemann equations by approaching along two directions.</li>
<li>Why does $\oint z^n\,dz$ vanish for every integer $n$ except $-1$?</li>
<li>Use Green's theorem to explain Cauchy's theorem.</li>
<li>Why is the residue the only Laurent coefficient that matters for a loop integral?</li>
<li>When evaluating a real integral, how do you justify ignoring the large arc?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Check Cauchy–Riemann for $f(z)=e^z=e^x\cos y+ie^x\sin y$.</p><details><summary>Show solution</summary><p>$u_x=e^x\cos y=v_y$; $u_y=-e^x\sin y=-v_x$. ✓ Holomorphic everywhere.</p></details></div>
<div class="prob"><p>Is $f(z)=|z|^2$ holomorphic anywhere?</p><details><summary>Show solution</summary><p>$u=x^2+y^2$, $v=0$. Cauchy–Riemann needs $2x=0$ and $2y=0$: only at the origin, and not in any neighbourhood, so it is holomorphic nowhere.</p></details></div>
<div class="prob"><p>Find the residue of $\frac{e^z}{z^2}$ at 0 and of $\frac{z}{z^2+9}$ at $3i$.</p><details><summary>Show solution</summary><p>1 (from the series). For the second, $\frac{g}{h'}=\frac{3i}{6i}=\frac12$.</p></details></div>
<div class="prob"><p>Compute $\oint_{|z|=1}\frac{\cos z}{z}\,dz$.</p><details><summary>Show solution</summary><p>Simple pole at 0 with residue $\cos0=1$: $2\pi i$.</p></details></div>
<div class="prob"><p>Evaluate $\int_{-\infty}^\infty\frac{dx}{x^2+2x+2}$.</p><details><summary>Show solution</summary><p>Poles at $-1\pm i$; upper one $-1+i$, residue $\frac{1}{2i}$. Integral $=\pi$. (Check: it is $\int\frac{dx}{(x+1)^2+1}$, a shifted version of the first example.)</p></details></div>
<div class="prob"><p>Evaluate $\int_{-\infty}^\infty\frac{\cos2x}{x^2+1}dx$.</p><details><summary>Show solution</summary><p>Use $\frac{e^{2iz}}{z^2+1}$, residue at $i$: $\frac{e^{-2}}{2i}$. Integral $=\frac{\pi}{e^2}\approx0.425$. Faster oscillation, more cancellation, smaller integral.</p></details></div>
<div class="prob"><p>Show $u=x^2-y^2$ is harmonic and find a $v$ making $u+iv$ holomorphic.</p><details><summary>Show solution</summary><p>$u_{xx}+u_{yy}=2-2=0$. Need $v_y=u_x=2x$, so $v=2xy+g(x)$; and $v_x=-u_y=2y$ gives $g'=0$. So $v=2xy$ and $u+iv=z^2$.</p></details></div>
<div class="prob"><p>By what factor and angle does $f(z)=z^3$ stretch and rotate small shapes near $z=i$?</p><details><summary>Show solution</summary><p>$f'=3z^2=3i^2=-3$: stretched by 3 and rotated by 180°.</p></details></div>
</div>
''', ['d1-8', 'd1-17', 'd1-9'])
