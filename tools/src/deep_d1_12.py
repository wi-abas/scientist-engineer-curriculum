L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-12', 'Core', r'''
<p>Your car's odometer is broken, but a data logger recorded the speedometer every second of a journey. How far did you travel? If the speed were constant, you'd multiply speed by time. But the speed changed all the time. The way out is to chop the trip into short pieces, pretend the speed is constant on each, multiply, and add up. The shorter the pieces, the better the answer, and in the limit of infinitely many infinitely short pieces you get the exact distance. That limit is an <b>integral</b>. It is the general tool for turning a <em>rate</em> into a <em>total</em>: speed into distance, power into energy, flow rate into volume, a probability density into a probability. It also computes areas, volumes, averages and centres of mass. This lesson builds the integral from sums, then develops the techniques for computing it.</p>

<h2>Core ideas</h2>

<h3>1. Adding up rectangles</h3>
<p>Suppose a car's speed is $v(t)=t^2$ m/s for $0\le t\le3$ s. Split the 3 seconds into 3 one-second pieces and use the speed at the <em>end</em> of each piece as if it held throughout: $1\cdot1+4\cdot1+9\cdot1=14$ m. Using the speed at the <em>start</em> of each piece instead gives $0+1+4=5$ m. The car speeds up, so the first is an overestimate and the second an underestimate. The true distance is between 5 and 14.</p>
<p>Use 6 half-second pieces and the estimates tighten: end-speeds give $0.5(0.25+1+2.25+4+6.25+9)=11.375$; start-speeds give $6.875$. On a graph of $v$ against $t$, each term (speed × time) is the area of a thin rectangle, and the total is the area of a staircase hugging the curve. As the pieces get thinner, both staircases close in on the <b>area under the curve</b>.</p>
<p>We can push this to the limit exactly. With $n$ pieces of width $\frac3n$, the end of piece $i$ is at $t_i=\frac{3i}n$, so the end-speed sum is</p>
$$\sum_{i=1}^n\left(\frac{3i}n\right)^2\frac3n=\frac{27}{n^3}\sum_{i=1}^ni^2=\frac{27}{n^3}\cdot\frac{n(n+1)(2n+1)}6=\frac92\left(1+\frac1n\right)\left(2+\frac1n\right).$$
<p>(The formula for $\sum i^2$ can be proved by induction.) As $n\to\infty$, this goes to $\frac92\cdot1\cdot2=9$. The car travelled exactly 9 m.</p>

<h3>2. The definite integral</h3>
<p>Do the same for any function $f$ on any interval $[a,b]$: split it into $n$ strips of width $\Delta x=\frac{b-a}n$, pick a point $x_i$ in each strip, add up the rectangle areas, and take the limit:</p>
$$\int_a^bf(x)\,dx=\lim_{n\to\infty}\sum_{i=1}^nf(x_i)\,\Delta x.$$
<p>For any continuous $f$ the limit exists and doesn't depend on which point of each strip you chose. The notation remembers where it came from: $\int$ is a stretched S for "sum", $f(x)\,dx$ is "height × tiny width". Where $f$ is below the axis the rectangles have negative height, so that area counts as <b>negative</b>: the integral is a <em>signed</em> area. For a velocity, that is exactly right: time spent going backwards subtracts from your displacement. Increase the number of strips and watch the sum converge:</p>
<div class="viz" data-viz="riemann"></div>

<h3>3. Basic properties</h3>
<p>These follow directly from the sums:</p>
<ul>
<li><b>Linearity:</b> $\int_a^b(cf+g)\,dx=c\int_a^bf\,dx+\int_a^bg\,dx$. Sums of rectangles split the same way.</li>
<li><b>Joining intervals:</b> $\int_a^bf\,dx+\int_b^cf\,dx=\int_a^cf\,dx$. Distance in the first hour plus the second hour is the distance over two hours.</li>
<li><b>Reversing limits flips the sign:</b> $\int_b^af\,dx=-\int_a^bf\,dx$, and $\int_a^af\,dx=0$.</li>
</ul>

<h3>4. Antiderivatives: running derivatives backwards</h3>
<p>Computing every integral as a limit of sums would be exhausting. The shortcut comes from asking the reverse of the derivative question: <em>which function has $f$ as its derivative?</em> Such a function $F$, with $F'=f$, is an <b>antiderivative</b> of $f$. Since $(x^3)'=3x^2$, an antiderivative of $3x^2$ is $x^3$. But so is $x^3+5$, or $x^3-2$: a constant has zero derivative, so adding one changes nothing. We write all of them at once as the <b>indefinite integral</b></p>
$$\int f(x)\,dx=F(x)+C.$$
<p>Every derivative rule, read backwards, gives an integration rule:</p>
<table><tr><th>Integral</th><th>Because</th></tr>
<tr><td>$\int x^n\,dx=\frac{x^{n+1}}{n+1}+C\;\;(n\ne-1)$</td><td>$\left(\frac{x^{n+1}}{n+1}\right)'=x^n$</td></tr>
<tr><td>$\int\frac1x\,dx=\ln|x|+C$</td><td>$(\ln|x|)'=\frac1x$ (fills the $n=-1$ gap)</td></tr>
<tr><td>$\int e^{kx}\,dx=\frac1ke^{kx}+C$</td><td>$(e^{kx})'=ke^{kx}$</td></tr>
<tr><td>$\int\cos x\,dx=\sin x+C$, $\int\sin x\,dx=-\cos x+C$</td><td>derivatives of sine and cosine</td></tr></table>
<p>The link between the two kinds of integral is the <b>fundamental theorem of calculus</b>, proved in the next lesson: if $F'=f$ then $\int_a^bf(x)\,dx=F(b)-F(a)$. Check it on the car: $F(t)=\frac{t^3}3$ is an antiderivative of $t^2$, and $F(3)-F(0)=9$, matching the limit of sums. We use it freely below. In physics the $+C$ is fixed by a starting condition: if you know the position at $t=0$, you know which antiderivative of the velocity is the position.</p>

<h3>5. Substitution: the chain rule backwards</h3>
<p>The chain rule says $\frac d{dx}F(g(x))=F'(g(x))\,g'(x)$. So whenever an integrand has the shape "a function of $g(x)$, times $g'(x)$", it is the derivative of a composition, and we can undo it. In practice: set $u=g(x)$, so $du=g'(x)\,dx$, and rewrite everything in $u$:</p>
$$\int2x\cos(x^2)\,dx\;\xrightarrow{\;u=x^2,\;du=2x\,dx\;}\;\int\cos u\,du=\sin u+C=\sin(x^2)+C.$$
<p>Check by differentiating: $(\sin x^2)'=\cos(x^2)\cdot2x$ ✓. The sign to look for: an inner function whose derivative is also present (up to a constant factor). For a definite integral, change the limits to $u$-values too.</p>

<h3>6. Integration by parts: the product rule backwards</h3>
<p>The product rule $(uv)'=u'v+uv'$ integrates to $uv=\int u'v\,dx+\int uv'\,dx$. Rearranged:</p>
$$\int u\,dv=uv-\int v\,du.$$
<p>This trades one integral for another. It helps when $u$ gets simpler when differentiated and $dv$ is easy to integrate. For $\int xe^x\,dx$ take $u=x$ (becomes 1) and $dv=e^x\,dx$ (so $v=e^x$):</p>
$$\int xe^x\,dx=xe^x-\int e^x\,dx=xe^x-e^x+C=e^x(x-1)+C.$$
<p>A rule of thumb for choosing $u$: logs first, then powers of $x$, then exponentials and trig functions.</p>

<h3>7. Partial fractions, and when there is no formula</h3>
<p>A ratio of polynomials can be split into simpler pieces. $\frac1{x(x+1)}=\frac1x-\frac1{x+1}$ (combine the right side to check), and each piece integrates to a logarithm: $\ln|x|-\ln|x+1|+C$.</p>
<p>Many integrals, though, have no formula in terms of familiar functions at all, however clever you are. $\int e^{-x^2}\,dx$ (the bell curve) and $\int\frac{\sin x}x\,dx$ are famous examples. Then you compute the number directly. The <b>trapezoid rule</b> joins neighbouring points with straight lines instead of flat tops, $\int_a^bf\,dx\approx\Delta x\big(\frac12f_0+f_1+\cdots+f_{n-1}+\frac12f_n\big)$; Simpson's rule uses parabolas and is far more accurate. Libraries such as <code>scipy.integrate.quad</code> choose strip sizes adaptively.</p>

<h3>8. Improper integrals: infinite ranges</h3>
<p>An integral over an infinite range is defined as a limit: integrate to $b$ and let $b\to\infty$. $\int_1^\infty\frac1{x^2}\,dx=\lim_{b\to\infty}\left[-\frac1x\right]_1^b=\lim_{b\to\infty}\left(1-\frac1b\right)=1$. An infinitely long region can have finite area. But $\int_1^\infty\frac1x\,dx=\lim_{b\to\infty}\ln b=\infty$ diverges, just as the harmonic series diverges while $\sum\frac1{n^2}$ converges.</p>

<h3>9. The same idea, many uses</h3>
<p>The recipe is always: slice the quantity into small pieces, approximate each piece, add, take the limit.</p>
<ul>
<li><b>Area between curves:</b> slices of height (top − bottom) and width $dx$: $\int_a^b(\text{top}-\text{bottom})\,dx$.</li>
<li><b>Volume of revolution:</b> spin $y=f(x)$ about the $x$-axis; each slice is a thin disc of volume $\pi f(x)^2\,dx$, so $V=\int_a^b\pi f(x)^2\,dx$.</li>
<li><b>Average value:</b> $\frac1{b-a}\int_a^bf\,dx$, the height of the rectangle with the same area.</li>
<li><b>Work:</b> force × distance in each small step: $W=\int F(x)\,dx$.</li>
<li><b>Probability:</b> for a continuous random quantity with density $p(x)$, $P(a\le X\le b)=\int_a^bp(x)\,dx$.</li>
</ul>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: displacement versus distance</b><p>A car's velocity is $v(t)=3t^2-12t+9$ m/s. How far does it travel from $t=0$ to $t=3$?</p>
<p>Antiderivative: $t^3-6t^2+9t$. Displacement $=\int_0^3v\,dt=(27-54+27)-0=0$. It ends where it started.</p>
<p>But $v=3(t-1)(t-3)$ is negative between $t=1$ and $t=3$: the car reversed. Distance travelled adds the sizes of both legs: $\int_0^1v\,dt=1-6+9=4$ m forward, and $\int_1^3v\,dt=0-4=-4$, i.e. 4 m back. Distance $=8$ m. When the rate changes sign, the integral nets the pieces off against each other.</p></div>

<div class="ex"><b>Example 2: by parts with a logarithm</b><p>Find $\int x\ln x\,dx$.</p>
<p>The log gets simpler when differentiated, so $u=\ln x$ ($du=\frac1xdx$) and $dv=x\,dx$ ($v=\frac{x^2}2$). Then</p>
$$\int x\ln x\,dx=\frac{x^2}2\ln x-\int\frac{x^2}2\cdot\frac1x\,dx=\frac{x^2}2\ln x-\frac{x^2}4+C.$$
<p>Check: $\left(\frac{x^2}2\ln x\right)'=x\ln x+\frac x2$, and subtracting $\left(\frac{x^2}4\right)'=\frac x2$ leaves $x\ln x$ ✓.</p></div>

<div class="ex"><b>Example 3: the volume of a sphere</b><p>Derive the volume of a sphere of radius $r$.</p>
<p>Spin the semicircle $y=\sqrt{r^2-x^2}$, $-r\le x\le r$, about the $x$-axis. Each slice is a disc of area $\pi(r^2-x^2)$ and thickness $dx$:</p>
$$V=\int_{-r}^r\pi(r^2-x^2)\,dx=\pi\left[r^2x-\frac{x^3}3\right]_{-r}^r=\pi\left(\frac{2r^3}3+\frac{2r^3}3\right)=\frac43\pi r^3.$$
<p>The formula you memorised in geometry, derived in four lines.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Forgetting $+C$</b> on an indefinite integral, or adding it to a definite one (where it cancels).</p>
<p><b>Forgetting to change the limits</b> after a substitution in a definite integral.</p>
<p><b>Area versus signed integral.</b> For the geometric area, split where the function crosses the axis and add the absolute values.</p>
<p><b>$\int\frac1x\,dx$ is not $\frac{x^0}0$.</b> The power rule fails at $n=-1$; the answer is $\ln|x|+C$.</p>
<p><b>Integrating a product as the product of integrals.</b> $\int fg\ne\int f\cdot\int g$. Use substitution or parts.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Explain why the sum of (speed × time) over short intervals approximates distance, and why the approximation improves as the intervals shrink.</li>
<li>Why does every function with an antiderivative have infinitely many?</li>
<li>Derive the integration by parts formula from the product rule.</li>
<li>How would you set up an integral for the volume of a cone by slicing?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>$\int\left(4x^3-\frac2x+e^{3x}\right)dx$</p><details><summary>Show solution</summary><p>$x^4-2\ln|x|+\frac13e^{3x}+C$.</p></details></div>
<div class="prob"><p>$\int\frac{x}{x^2+1}\,dx$</p><details><summary>Show solution</summary><p>$u=x^2+1$, $du=2x\,dx$: $\frac12\int\frac{du}u=\frac12\ln(x^2+1)+C$.</p></details></div>
<div class="prob"><p>Estimate $\int_0^2x^2\,dx$ with 4 strips using right endpoints, then find the exact value.</p><details><summary>Show solution</summary><p>Width 0.5, heights at 0.5, 1, 1.5, 2: $0.5(0.25+1+2.25+4)=3.75$. Exact: $\left[\frac{x^3}3\right]_0^2=\frac83\approx2.67$. The right-endpoint sum overestimates an increasing function.</p></details></div>
<div class="prob"><p>Find the area between $y=x^2$ and $y=x$.</p><details><summary>Show solution</summary><p>They meet at $x=0$ and $x=1$, with $x$ on top: $\int_0^1(x-x^2)\,dx=\frac12-\frac13=\frac16$.</p></details></div>
<div class="prob"><p>Find the volume of the solid formed by rotating $y=\sqrt x$, $0\le x\le4$, about the $x$-axis.</p><details><summary>Show solution</summary><p>$\int_0^4\pi(\sqrt x)^2\,dx=\pi\int_0^4x\,dx=\pi\cdot8=8\pi$.</p></details></div>
<div class="prob"><p>$\int\frac{dx}{x^2-1}$</p><details><summary>Show solution</summary><p>$\frac1{x^2-1}=\frac12\left(\frac1{x-1}-\frac1{x+1}\right)$, so the integral is $\frac12\ln\left|\frac{x-1}{x+1}\right|+C$.</p></details></div>
<div class="prob"><p>$\int_0^{\pi/2}x\cos x\,dx$</p><details><summary>Show solution</summary><p>By parts, $u=x$, $dv=\cos x\,dx$: $[x\sin x]_0^{\pi/2}-\int_0^{\pi/2}\sin x\,dx=\frac\pi2-[-\cos x]_0^{\pi/2}=\frac\pi2-1\approx0.571$.</p></details></div>
<div class="prob"><p>Does $\int_0^1\frac1{\sqrt x}\,dx$ converge? (The function blows up at 0.)</p><details><summary>Show solution</summary><p>Integrate from $a$ to 1 and let $a\to0^+$: $\left[2\sqrt x\right]_a^1=2-2\sqrt a\to2$. It converges to 2, even though the integrand is unbounded.</p></details></div>
</div>
''', ['d1-11'])
