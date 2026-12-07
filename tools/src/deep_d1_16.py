L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-16', 'Core', r'''
<p>A surveyor has measured the depth of a lake at hundreds of points. How much water does it hold? Each small patch of lake holds about (depth × patch area), so you add up all the patches, and with smaller patches the answer improves. That is an integral, but over a two-dimensional region instead of an interval. Here is a stranger puzzle. The bell curve $e^{-x^2}$, the shape of the normal distribution, has no antiderivative that can be written with ordinary functions. Yet the total area under it is known exactly: $\sqrt\pi$. The way to find it is to step <em>up</em> a dimension, turning one hard integral into a two-dimensional one that is easy in the right coordinates. <b>Multiple integrals</b> add up quantities over areas and volumes: the mass of an object with varying density, the charge in a region, the probability that two random quantities land in a region, the resistance of a rotor to spinning. This lesson shows how to set them up and evaluate them.</p>

<h2>Core ideas</h2>

<h3>1. Adding up over a region</h3>
<p>Cover a region $R$ of the plane with small rectangles of area $\Delta A$. On each, pick a point and multiply the value of $f$ there by $\Delta A$. Add these up and let the rectangles shrink. The limit is the <b>double integral</b>, written $\iint_Rf(x,y)\,dA=\lim\sum f(x_i,y_i)\,\Delta A$.</p>
<p>If $f$ is a height (the depth of the lake), the integral is a volume. If $f$ is a density (kilograms per square metre of a metal sheet), it is a total mass. If $f=1$, it is simply the area of $R$. Everything you know about single integrals carries over: linearity, adding regions, signed values.</p>

<h3>2. Doing it one direction at a time</h3>
<p>To compute a double integral you don't need new techniques: you do two ordinary integrals, one inside the other. Think of the volume under a surface over a rectangle $a\le x\le b$, $c\le y\le d$. Slice the solid with a plane at a fixed $x$. The slice's area is $\int_c^df(x,y)\,dy$ (an ordinary integral, with $x$ held constant). Volume is the slice area integrated along $x$, as when we stacked discs for the volume of a sphere. So</p>
$$\iint_Rf\,dA=\int_a^b\left(\int_c^df(x,y)\,dy\right)dx.$$
<p>This is <b>Fubini's theorem</b>. You can slice the other way and integrate in the other order and get the same answer. Example:</p>
$$\int_0^1\!\!\int_0^2xy^2\,dy\,dx=\int_0^1x\left[\frac{y^3}3\right]_0^2dx=\int_0^1\frac{8x}3\,dx=\frac43.$$

<h3>3. Regions with curved edges</h3>
<p>For a non-rectangular region, the limits of the inner integral depend on the outer variable. <b>Always sketch the region first.</b> For the triangle with corners $(0,0)$, $(1,0)$, $(1,1)$ (under the line $y=x$): at each $x$ between 0 and 1, $y$ runs from 0 up to $x$. So $\iint_Rf\,dA=\int_0^1\int_0^xf\,dy\,dx$. Slicing the other way, at each $y$, $x$ runs from $y$ to 1: $\int_0^1\int_y^1f\,dx\,dy$.</p>
<p>Both orders give the same answer, but one can be far easier. $\int e^{y^2}dy$ has no formula, so $\int_0^1\int_x^1e^{y^2}dy\,dx$ is stuck as written. Swap the order (Example 2) and an extra factor of $y$ appears that makes it easy.</p>

<h3>4. Polar coordinates and the extra $r$</h3>
<p>For discs, rings and anything round, describe points by distance $r$ and angle $\theta$: $x=r\cos\theta$, $y=r\sin\theta$. Divide the region into small polar "rectangles": a step $dr$ outward and a step $d\theta$ round. That patch is not $dr\times d\theta$ in area. Its width is $dr$, but its length along the arc is $r\,d\theta$ (arc length = radius × angle). So</p>
$$dA=r\,dr\,d\theta.$$
<p>Patches far from the centre are bigger, and the factor $r$ accounts for it. The area of a disc of radius $a$ comes out at once: $\int_0^{2\pi}\int_0^ar\,dr\,d\theta=2\pi\cdot\frac{a^2}2=\pi a^2$. In general, for any change of variables $(u,v)\to(x,y)$, a small $du\times dv$ patch maps to a parallelogram of area $|\det J|\,du\,dv$, where $J$ is the Jacobian matrix: the determinant measures how area is stretched, exactly as in linear algebra. For polar coordinates, $\det J=r$.</p>

<h3>5. Three dimensions</h3>
<p>Triple integrals $\iiint_Vf\,dV$ add up over volumes, computed as three nested integrals. Two coordinate systems help with round shapes:</p>
<ul>
<li><b>Cylindrical</b> $(r,\theta,z)$: polar in the plane plus height. $dV=r\,dr\,d\theta\,dz$.</li>
<li><b>Spherical</b> $(\rho,\phi,\theta)$: distance from the origin $\rho$, angle down from the north pole $\phi$, angle round $\theta$. A small box has sides $d\rho$ (outward), $\rho\,d\phi$ (along a line of longitude) and $\rho\sin\phi\,d\theta$ (along a circle of latitude, whose radius is $\rho\sin\phi$). So $dV=\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$.</li>
</ul>

<h3>6. The Gaussian integral</h3>
<p>Now the bell curve. Let $I=\int_{-\infty}^\infty e^{-x^2}dx$. We can't do it directly, so compute $I^2$ instead, writing the second copy with a different letter:</p>
$$I^2=\int_{-\infty}^\infty e^{-x^2}dx\int_{-\infty}^\infty e^{-y^2}dy=\iint_{\mathbb R^2}e^{-(x^2+y^2)}\,dA.$$
<p>That is an integral over the whole plane of a function that depends only on distance from the origin, $x^2+y^2=r^2$. In polar coordinates the extra $r$ appears, and $re^{-r^2}$ <em>does</em> have an antiderivative, $-\frac12e^{-r^2}$:</p>
$$I^2=\int_0^{2\pi}\!\!\int_0^\infty e^{-r^2}r\,dr\,d\theta=2\pi\cdot\frac12=\pi,\qquad I=\sqrt\pi.$$
<p>That is where the $\sqrt{2\pi}$ in the formula for the normal distribution comes from.</p>

<h3>7. Mass, balance points and spin</h3>
<ul>
<li><b>Mass:</b> $M=\iiint\rho\,dV$, with $\rho$ the density.</li>
<li><b>Centre of mass</b> (the balance point): $\bar x=\frac1M\iiint x\,\rho\,dV$, a density-weighted average position, and likewise for $\bar y$, $\bar z$.</li>
<li><b>Moment of inertia</b>, the resistance to being spun about an axis: $I=\iiint r_\perp^2\,\rho\,dV$, where $r_\perp$ is the distance from the axis. Mass far from the axis counts much more (squared distance), which is why a figure skater spins faster by pulling in their arms.</li>
<li><b>Probability:</b> for two random quantities with joint density $p(x,y)$, $P\big((X,Y)\in R\big)=\iint_Rp\,dA$.</li>
</ul>

<h3>8. Many dimensions: Monte Carlo</h3>
<p>In statistical physics and Bayesian statistics, integrals run over hundreds or millions of dimensions. Grids are hopeless: 10 points per axis in 100 dimensions means $10^{100}$ evaluations. Instead, <b>Monte Carlo integration</b> averages $f$ at random points and multiplies by the volume. The error shrinks like $\frac1{\sqrt N}$ for $N$ random points, <em>whatever the dimension</em>: quadrupling the samples halves the error. That makes it the method of choice in high dimensions.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: volume of a sphere, three ways round</b><p>Find the volume of a sphere of radius $R$ with spherical coordinates.</p>
<p>The sphere is $0\le\rho\le R$, $0\le\phi\le\pi$, $0\le\theta\le2\pi$. Because the limits are constants and $dV$ factors, the integral splits:</p>
$$\int_0^{2\pi}\!d\theta\int_0^\pi\!\sin\phi\,d\phi\int_0^R\!\rho^2\,d\rho=2\pi\cdot2\cdot\frac{R^3}3=\frac43\pi R^3.$$</div>

<div class="ex"><b>Example 2: swapping the order</b><p>Evaluate $\int_0^1\int_x^1e^{y^2}\,dy\,dx$.</p>
<p>The inner integral has no formula. Sketch the region: $0\le x\le1$ and $x\le y\le1$, the triangle above the line $y=x$. Described the other way: $0\le y\le1$ and $0\le x\le y$. So</p>
$$\int_0^1\!\!\int_0^ye^{y^2}dx\,dy=\int_0^1ye^{y^2}dy=\left[\tfrac12e^{y^2}\right]_0^1=\tfrac12(e-1)\approx0.859.$$</div>

<div class="ex"><b>Example 3: why a disc is easier to spin than a ring</b><p>Find the moment of inertia of a uniform disc of mass $M$ and radius $R$ about its axis.</p>
<p>Density per unit area $\rho=\frac M{\pi R^2}$. In polar coordinates the distance from the axis is $r$:</p>
$$I=\int_0^{2\pi}\!\!\int_0^Rr^2\cdot\rho\cdot r\,dr\,d\theta=\rho\cdot2\pi\cdot\frac{R^4}4=\frac12MR^2.$$
<p>A thin ring of the same mass has all its mass at distance $R$: $I=MR^2$, twice as much. A disc rolls down a ramp faster than a hoop for exactly this reason.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Forgetting the Jacobian factor:</b> $r$ in polar, $\rho^2\sin\phi$ in spherical. Without it, the area of a disc comes out as $2\pi a$.</p>
<p><b>Putting a variable in the outer limits.</b> The outermost limits must be constants; only inner limits may depend on outer variables.</p>
<p><b>Swapping the order without redrawing the region.</b> The limits change completely; derive them from the sketch.</p>
<p><b>Mixing up the angles in spherical coordinates.</b> Conventions differ between maths and physics; check which angle runs $0$ to $\pi$.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Explain Fubini's theorem as "slice, find each slice's area, then add up the slices".</li>
<li>Why is the area of a small polar patch $r\,dr\,d\theta$ and not $dr\,d\theta$?</li>
<li>Walk through the trick that gives $\int e^{-x^2}dx=\sqrt\pi$.</li>
<li>Why does Monte Carlo beat grids in high dimensions?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>$\iint_R(x+y)\,dA$ over $R=[0,2]\times[0,3]$.</p><details><summary>Show solution</summary><p>$\int_0^2\int_0^3(x+y)\,dy\,dx=\int_0^2(3x+4.5)\,dx=6+9=15$.</p></details></div>
<div class="prob"><p>Reverse the order of $\int_0^1\int_x^1e^{y^2}dy\,dx$, then evaluate.</p><details><summary>Show solution</summary><p>Region $0\le x\le y\le1$: $\int_0^1\int_0^ye^{y^2}dx\,dy=\int_0^1ye^{y^2}dy=\frac12(e-1)$.</p></details></div>
<div class="prob"><p>Find the area of a disc of radius $a$ using polar coordinates.</p><details><summary>Show solution</summary><p>$\int_0^{2\pi}\int_0^ar\,dr\,d\theta=2\pi\cdot\frac{a^2}2=\pi a^2$.</p></details></div>
<div class="prob"><p>A thin plate occupies $0\le x\le1$, $0\le y\le1$ with density $\rho=x$. Find its mass and centre of mass.</p><details><summary>Show solution</summary><p>$M=\iint x\,dA=\frac12$. $\bar x=\frac1M\iint x^2\,dA=2\cdot\frac13=\frac23$; $\bar y=\frac1M\iint xy\,dA=2\cdot\frac14=\frac12$. The balance point shifts toward the heavy side ($x=1$).</p></details></div>
<div class="prob"><p>Find the moment of inertia of a uniform disc (mass $M$, radius $R$) about its axis.</p><details><summary>Show solution</summary><p>$\rho=\frac M{\pi R^2}$; $I=\int_0^{2\pi}\int_0^Rr^2\rho\,r\,dr\,d\theta=\rho\cdot2\pi\cdot\frac{R^4}4=\frac12MR^2$.</p></details></div>
<div class="prob"><p>Find the volume under $z=4-x^2-y^2$ and above the $xy$-plane.</p><details><summary>Show solution</summary><p>The region is the disc $r\le2$. In polar: $\int_0^{2\pi}\int_0^2(4-r^2)r\,dr\,d\theta=2\pi\left[2r^2-\frac{r^4}4\right]_0^2=2\pi(8-4)=8\pi$.</p></details></div>
<div class="prob"><p>Find the area of the region between $y=x^2$ and $y=2x$ as a double integral.</p><details><summary>Show solution</summary><p>They meet at $x=0$ and $x=2$, with $2x$ on top. $\int_0^2\int_{x^2}^{2x}1\,dy\,dx=\int_0^2(2x-x^2)\,dx=4-\frac83=\frac43$.</p></details></div>
<div class="prob"><p>You estimate an integral by Monte Carlo with 10,000 points and get an error of about 0.02. Roughly how many points do you need for an error of 0.002?</p><details><summary>Show solution</summary><p>Error scales as $\frac1{\sqrt N}$. Ten times smaller error needs $10^2=100$ times more points: about a million.</p></details></div>
</div>
''', ['d1-14', 'd1-13'])
