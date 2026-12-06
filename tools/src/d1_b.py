L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-9', 'Core', r'''
<p>A sequence is an ordered list of numbers; a series is what you get when you add them up. Series let you build complicated functions out of simple pieces, and they're how calculators actually compute $\sin$, $e^x$ and $\ln$.</p>

<h2>Core ideas</h2>
<h3>Sequences</h3>
<p>A sequence $a_1,a_2,a_3,\dots$ can be given by a formula ($a_n=\frac{1}{n^2}$) or recursively ($a_{n+1}=2a_n+1$). Two families matter most:</p>
<ul><li><b>Arithmetic:</b> add a constant $d$ each step. $a_n=a_1+(n-1)d$. Sum of the first $n$ terms: $S_n=\frac{n}{2}(a_1+a_n)$. (Pair the first with the last, the second with the second-last, and so on.)</li>
<li><b>Geometric:</b> multiply by a constant $r$ each step. $a_n=a_1r^{n-1}$. Sum: $S_n=a_1\frac{1-r^n}{1-r}$.</li></ul>
<p>A sequence <b>converges</b> to $L$ if its terms get and stay arbitrarily close to $L$. $\frac1n\to0$; $(-1)^n$ doesn't converge; $\left(1+\frac1n\right)^n\to e$.</p>

<h3>Infinite series</h3>
<p>$\sum_{n=1}^\infty a_n$ means the limit of the partial sums $S_N=a_1+\dots+a_N$. If that limit exists, the series converges. The geometric series is the model case:</p>
$$\sum_{n=0}^{\infty}r^n=\frac{1}{1-r}\quad\text{if }|r|&lt;1.$$
<div class="viz" data-viz="series"></div>
<p>Terms going to zero is <b>necessary but not sufficient</b>. The harmonic series $1+\frac12+\frac13+\dots$ has terms going to zero but diverges: group the terms as $1+\frac12+(\frac13+\frac14)+(\frac15+\dots+\frac18)+\dots$ and each group is at least $\frac12$. Meanwhile $\sum\frac{1}{n^2}=\frac{\pi^2}{6}$ converges.</p>

<h3>Convergence tests (the toolkit)</h3>
<ul><li><b>Divergence test:</b> if $a_n\not\to0$, the series diverges.</li>
<li><b>$p$-series:</b> $\sum\frac{1}{n^p}$ converges iff $p&gt;1$.</li>
<li><b>Comparison:</b> if $0\le a_n\le b_n$ and $\sum b_n$ converges, so does $\sum a_n$.</li>
<li><b>Ratio test:</b> if $\left|\frac{a_{n+1}}{a_n}\right|\to L$: converges if $L&lt;1$, diverges if $L&gt;1$. Best for factorials and exponentials.</li>
<li><b>Alternating series:</b> $\sum(-1)^nb_n$ with $b_n$ decreasing to 0 converges.</li></ul>

<h3>Power series and Taylor series</h3>
<p>A power series is an "infinite polynomial" $\sum c_n(x-a)^n$. The Taylor series of a smooth function matches all its derivatives at a point $a$:</p>
$$f(x)=\sum_{n=0}^\infty\frac{f^{(n)}(a)}{n!}(x-a)^n$$
<p>The ones to know (around $a=0$):</p>
$$e^x=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\cdots\qquad\sin x=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots\qquad\cos x=1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots$$
$$\ln(1+x)=x-\frac{x^2}{2}+\frac{x^3}{3}-\cdots\qquad\frac{1}{1-x}=1+x+x^2+\cdots\;(|x|&lt;1)$$
<p>Plug $ix$ into the series for $e^x$, separate real and imaginary terms, and you get exactly $\cos x+i\sin x$: that's the proof of Euler's formula.</p>
<p>In physics, the first one or two terms are used constantly as approximations: $\sin\theta\approx\theta$ for small angles (pendulums), $(1+x)^n\approx1+nx$ for small $x$, $e^x\approx1+x$. Taylor expansion is also the basis of Newton's method and most numerical algorithms.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A ball dropped from 10 m bounces back to 60% of its height each time. Total distance travelled?</p>
<p>Down 10, then up and down $2\times(6+3.6+2.16+\cdots)$. That's $10+2\cdot\frac{6}{1-0.6}=10+30=40$ m.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Sum of $3+7+11+\dots+99$.</p><details><summary>Show solution</summary><p>$a_n=3+4(n-1)=99\Rightarrow n=25$. $S=\frac{25}{2}(3+99)=1275$.</p></details></div>
<div class="prob"><p>Write $0.\overline{27}$ as a fraction using a geometric series.</p><details><summary>Show solution</summary><p>$0.27+0.0027+\dots=\frac{0.27}{1-0.01}=\frac{27}{99}=\frac{3}{11}$.</p></details></div>
<div class="prob"><p>Does $\sum\frac{n!}{10^n}$ converge?</p><details><summary>Show solution</summary><p>Ratio $=\frac{n+1}{10}\to\infty$. Diverges.</p></details></div>
<div class="prob"><p>Use the first two nonzero terms of the series for $\cos x$ to estimate $\cos(0.2)$.</p><details><summary>Show solution</summary><p>$1-0.02=0.98$. True value $0.980067$.</p></details></div>
<div class="prob"><p>Find the Taylor series of $e^{-x^2}$ around 0.</p><details><summary>Show solution</summary><p>Substitute $-x^2$ into $e^u$: $1-x^2+\frac{x^4}{2}-\frac{x^6}{6}+\cdots$. (This is how the normal distribution's integral is computed.)</p></details></div>
</div>
''', ['d1-7'])

add('d1-10', 'Core', r'''
<p>Calculus rests on one idea: what happens to a quantity as something gets <em>arbitrarily close</em> to a value, without having to get there. That's a limit. Derivatives and integrals are both defined as limits.</p>

<h2>Core ideas</h2>
<h3>Intuition</h3>
<p>$\lim_{x\to a}f(x)=L$ means: you can make $f(x)$ as close to $L$ as you like by taking $x$ close enough to $a$ (but not equal to it). The value $f(a)$ itself is irrelevant; it may not even exist.</p>
<div class="viz" data-viz="limit"></div>

<h3>Computing limits</h3>
<ol><li><b>Plug in.</b> If $f$ is continuous at $a$, the limit is $f(a)$.</li>
<li><b>If you get $\frac00$, simplify.</b> Factor and cancel: $\lim_{x\to2}\frac{x^2-4}{x-2}=\lim_{x\to2}(x+2)=4$. Or multiply by a conjugate for square roots.</li>
<li><b>Know the special limits:</b> $\lim_{x\to0}\frac{\sin x}{x}=1$, $\lim_{x\to0}\frac{e^x-1}{x}=1$, $\lim_{n\to\infty}(1+\frac1n)^n=e$.</li>
<li><b>At infinity:</b> divide by the highest power. $\lim_{x\to\infty}\frac{3x^2+1}{5x^2-x}=\frac35$.</li>
<li><b>L'Hôpital's rule</b> (once you know derivatives): for $\frac00$ or $\frac\infty\infty$, $\lim\frac fg=\lim\frac{f'}{g'}$.</li></ol>
<p>One-sided limits $x\to a^-$ and $x\to a^+$ can differ; then the two-sided limit doesn't exist. $\lim_{x\to0}\frac{|x|}{x}$ is $-1$ from the left and $+1$ from the right.</p>

<h3>The precise definition</h3>
<p>The $\varepsilon$–$\delta$ definition turns "arbitrarily close" into logic: for every $\varepsilon&gt;0$ there exists $\delta&gt;0$ such that $0&lt;|x-a|&lt;\delta\Rightarrow|f(x)-L|&lt;\varepsilon$. Read it as a game: you challenge me with a tolerance $\varepsilon$ on the output; I must find a tolerance $\delta$ on the input that guarantees it. You'll use this seriously in real analysis.</p>

<h3>Continuity</h3>
<p>$f$ is continuous at $a$ if $\lim_{x\to a}f(x)=f(a)$: no jumps, holes or blow-ups. Polynomials, exponentials, $\sin$, $\cos$ are continuous everywhere; rational functions everywhere their denominator isn't zero. Sums, products and compositions of continuous functions are continuous.</p>
<p><b>Intermediate value theorem:</b> if $f$ is continuous on $[a,b]$ and $f(a)$, $f(b)$ have opposite signs, then $f$ has a root in between. This guarantees the <em>bisection method</em> works: halve the interval, keep the half where the sign changes, repeat.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Find $\lim_{x\to0}\dfrac{\sqrt{x+9}-3}{x}$.</p>
<p>Multiply by the conjugate: $\frac{(x+9)-9}{x(\sqrt{x+9}+3)}=\frac{1}{\sqrt{x+9}+3}\to\frac16$.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>$\lim_{x\to3}\dfrac{x^2-x-6}{x^2-9}$</p><details><summary>Show solution</summary><p>$\frac{(x-3)(x+2)}{(x-3)(x+3)}\to\frac56$.</p></details></div>
<div class="prob"><p>$\lim_{x\to0}\dfrac{\sin5x}{x}$</p><details><summary>Show solution</summary><p>$5\cdot\frac{\sin5x}{5x}\to5$.</p></details></div>
<div class="prob"><p>$\lim_{x\to\infty}\left(\sqrt{x^2+x}-x\right)$</p><details><summary>Show solution</summary><p>Conjugate: $\frac{x}{\sqrt{x^2+x}+x}=\frac{1}{\sqrt{1+1/x}+1}\to\frac12$.</p></details></div>
<div class="prob"><p>For which $c$ is $f(x)=\begin{cases}cx+1&amp;x&lt;2\\x^2&amp;x\ge2\end{cases}$ continuous?</p><details><summary>Show solution</summary><p>Need $2c+1=4$, so $c=3/2$.</p></details></div>
<div class="prob"><p>Show $x^3+x-1=0$ has a root between 0 and 1.</p><details><summary>Show solution</summary><p>$f(0)=-1&lt;0$, $f(1)=1&gt;0$, $f$ continuous, so by the IVT there's a root.</p></details></div>
</div>
''', ['d1-3', 'd1-9'])

add('d1-12', 'Core', r'''
<p>Integration is accumulation: add up infinitely many infinitely thin pieces. It turns a rate into a total (velocity into distance, power into energy, flow rate into volume) and computes areas, volumes, averages, probabilities and centres of mass.</p>

<h2>Core ideas</h2>
<h3>The definite integral as a limit of sums</h3>
<p>Split $[a,b]$ into $n$ strips of width $\Delta x$, build a rectangle on each, add their areas, and let $n\to\infty$:</p>
$$\int_a^bf(x)\,dx=\lim_{n\to\infty}\sum_{i=1}^nf(x_i)\,\Delta x$$
<div class="viz" data-viz="riemann"></div>
<p>The $\int$ is a stretched S for "sum" and $dx$ is the limit of $\Delta x$. Area below the axis counts as negative.</p>

<h3>The indefinite integral (antiderivative)</h3>
<p>$\int f(x)\,dx=F(x)+C$ means $F'=f$. Every differentiation rule run backwards gives an integration rule:</p>
$$\int x^n\,dx=\frac{x^{n+1}}{n+1}+C\;(n\ne-1)\quad\int\frac1x\,dx=\ln|x|+C\quad\int e^x\,dx=e^x+C\quad\int\cos x\,dx=\sin x+C$$
<p>The $+C$ matters: infinitely many functions share a derivative. In physics, $C$ is fixed by an initial condition.</p>
<p>How the two connect, so you can evaluate definite integrals by antiderivatives, is the next lesson, the fundamental theorem of calculus: $\int_a^bf\,dx=F(b)-F(a)$.</p>

<h3>Techniques</h3>
<p><b>Substitution</b> undoes the chain rule. If you see a function and its derivative, set $u$ to the inner function:</p>
$$\int2x\cos(x^2)\,dx\;\xrightarrow{u=x^2,\;du=2x\,dx}\;\int\cos u\,du=\sin(x^2)+C.$$
<p><b>Integration by parts</b> undoes the product rule: $\int u\,dv=uv-\int v\,du$. Choose $u$ to be the factor that gets simpler when differentiated (logs, polynomials):</p>
$$\int xe^x\,dx=xe^x-\int e^x\,dx=e^x(x-1)+C.$$
<p><b>Partial fractions</b> split rational functions: $\frac{1}{x(x+1)}=\frac1x-\frac{1}{x+1}$. <b>Trig substitution</b> handles $\sqrt{a^2-x^2}$ via $x=a\sin\theta$.</p>
<p>Many integrals have no closed form at all (e.g. $\int e^{-x^2}dx$). Then you integrate <b>numerically</b>: trapezoid rule, Simpson's rule, or library routines like <code>scipy.integrate.quad</code>.</p>

<h3>Improper integrals</h3>
<p>Integrals over infinite ranges are limits: $\int_1^\infty\frac{1}{x^2}dx=\lim_{b\to\infty}\left(1-\frac1b\right)=1$, but $\int_1^\infty\frac1x\,dx$ diverges. This mirrors the $p$-series test.</p>

<h3>Applications</h3>
<ul><li>Area between curves: $\int_a^b(\text{top}-\text{bottom})\,dx$.</li>
<li>Volume of revolution: $\int\pi[f(x)]^2dx$ (stack discs).</li>
<li>Average value: $\frac{1}{b-a}\int_a^bf\,dx$.</li>
<li>Work: $W=\int F\,dx$. Probability: $P(a\le X\le b)=\int_a^bp(x)\,dx$.</li></ul>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A car's velocity is $v(t)=3t^2-12t+9$ m/s. How far does it travel from $t=0$ to $t=3$?</p>
<p>Displacement $=\int_0^3v\,dt=[t^3-6t^2+9t]_0^3=0$. But $v=3(t-1)(t-3)$ is negative on $(1,3)$, so distance $=\int_0^1v\,dt-\int_1^3v\,dt=4-(-4)=8$ m. Displacement and distance differ when velocity changes sign.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>$\int(4x^3-\frac{2}{x}+e^{3x})\,dx$</p><details><summary>Show solution</summary><p>$x^4-2\ln|x|+\frac13e^{3x}+C$.</p></details></div>
<div class="prob"><p>$\int\frac{x}{x^2+1}\,dx$</p><details><summary>Show solution</summary><p>$u=x^2+1$: $\frac12\ln(x^2+1)+C$.</p></details></div>
<div class="prob"><p>$\int x\ln x\,dx$</p><details><summary>Show solution</summary><p>$u=\ln x$, $dv=x\,dx$: $\frac{x^2}{2}\ln x-\int\frac{x}{2}dx=\frac{x^2}{2}\ln x-\frac{x^2}{4}+C$.</p></details></div>
<div class="prob"><p>Area between $y=x^2$ and $y=x$.</p><details><summary>Show solution</summary><p>They meet at 0 and 1; $x$ is on top: $\int_0^1(x-x^2)dx=\frac12-\frac13=\frac16$.</p></details></div>
<div class="prob"><p>Volume of the solid from rotating $y=\sqrt{x}$, $0\le x\le4$, around the $x$-axis.</p><details><summary>Show solution</summary><p>$\int_0^4\pi x\,dx=8\pi$.</p></details></div>
<div class="prob"><p>$\int\frac{dx}{x^2-1}$</p><details><summary>Show solution</summary><p>$\frac{1}{x^2-1}=\frac12\left(\frac{1}{x-1}-\frac{1}{x+1}\right)$, so $\frac12\ln\left|\frac{x-1}{x+1}\right|+C$.</p></details></div>
</div>
''', ['d1-11'])

add('d1-13', 'Core', r'''
<p>The fundamental theorem of calculus (FTC) says differentiation and integration are inverse operations. It's what makes integrals computable: instead of summing infinitely many rectangles, you find an antiderivative and subtract.</p>

<h2>Core ideas</h2>
<h3>Part 1: the accumulation function</h3>
<p>Define $A(x)=\int_a^xf(t)\,dt$, the area under $f$ from $a$ up to a moving right edge $x$. Then</p>
$$A'(x)=f(x).$$
<p><b>Why:</b> nudge $x$ by $h$. The extra area is a thin strip of width $h$ and height about $f(x)$, so $A(x+h)-A(x)\approx f(x)h$. Divide by $h$ and let $h\to0$. The rate at which area accumulates equals the height of the curve. That's the entire idea.</p>

<h3>Part 2: evaluating integrals</h3>
<p>If $F'=f$ on $[a,b]$, then</p>
$$\int_a^bf(x)\,dx=F(b)-F(a).$$
<p>Proof sketch: $A$ and $F$ have the same derivative, so they differ by a constant; $A(a)=0$ fixes it.</p>
<p>Physically: if $f$ is a rate of change of $F$, then integrating the rate over an interval gives the net change. $\int_{t_1}^{t_2}v\,dt=x(t_2)-x(t_1)$. $\int P\,dt=$ energy. $\int(\text{inflow rate})\,dt=$ volume added.</p>

<h3>Consequences</h3>
<ul><li><b>Differentiating integrals with variable limits</b> (with the chain rule): $\frac{d}{dx}\int_a^{g(x)}f(t)\,dt=f(g(x))\,g'(x)$.</li>
<li><b>New functions defined by integrals.</b> $\ln x=\int_1^x\frac{dt}{t}$ is a valid definition of the logarithm. The error function $\text{erf}(x)=\frac{2}{\sqrt\pi}\int_0^xe^{-t^2}dt$, used for normal-distribution probabilities, has no elementary formula but is perfectly well defined.</li>
<li><b>Mean value theorem for integrals:</b> a continuous $f$ hits its average value somewhere on the interval.</li></ul>

<h3>The big picture</h3>
<p>Before Newton and Leibniz, tangent problems and area problems were separate, hard, and solved case by case. The FTC unified them, and that unification is why calculus became the language of physics. The same pattern recurs at higher levels: Green's, Stokes' and the divergence theorem in vector calculus are all generalisations of "integrating a derivative over a region gives the values on its boundary".</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Find $\frac{d}{dx}\int_0^{x^2}\sin(t^2)\,dt$.</p>
<p>By the chain rule version of FTC: $\sin\!\big((x^2)^2\big)\cdot2x=2x\sin(x^4)$. You never needed an antiderivative of $\sin(t^2)$, which doesn't exist in closed form.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>$\int_0^{\pi}\sin x\,dx$</p><details><summary>Show solution</summary><p>$[-\cos x]_0^\pi=1+1=2$.</p></details></div>
<div class="prob"><p>$\frac{d}{dx}\int_1^xe^{t^3}dt$</p><details><summary>Show solution</summary><p>$e^{x^3}$.</p></details></div>
<div class="prob"><p>$\frac{d}{dx}\int_{x}^{3x}\frac{1}{t}\,dt$. Explain the answer.</p><details><summary>Show solution</summary><p>$\frac{1}{3x}\cdot3-\frac1x=0$. Indeed the integral is $\ln3x-\ln x=\ln3$, a constant.</p></details></div>
<div class="prob"><p>Water flows into a tank at $r(t)=20e^{-0.1t}$ L/min. How much enters in the first 10 minutes?</p><details><summary>Show solution</summary><p>$\int_0^{10}20e^{-0.1t}dt=200(1-e^{-1})\approx126.4$ L.</p></details></div>
<div class="prob"><p>Find $f$ if $\int_0^xf(t)\,dt=x^2\cos x$.</p><details><summary>Show solution</summary><p>Differentiate: $f(x)=2x\cos x-x^2\sin x$.</p></details></div>
</div>
''', ['d1-12'])

add('d1-14', 'Core', r'''
<p>The real world has more than one input. Temperature depends on position and time; a robot arm's position on several joint angles; a neural network's loss on millions of weights. Multivariable calculus extends derivatives and integrals to functions of several variables.</p>

<h2>Core ideas</h2>
<h3>Functions of several variables</h3>
<p>$f(x,y)$ assigns a number to each point of the plane. Visualise it as a surface $z=f(x,y)$, or as a contour map where each curve $f(x,y)=c$ is a level set, like elevation lines on a hiking map. Isotherms on a weather map and equipotentials in electrostatics are level sets.</p>
<p>Vector-valued functions are the other half: a curve $\mathbf r(t)=(x(t),y(t),z(t))$ describes a path, with velocity $\mathbf r'(t)$ and acceleration $\mathbf r''(t)$. A vector field $\mathbf F(x,y,z)$ attaches a vector to every point: wind velocity, gravitational or electric force.</p>

<h3>Limits and continuity in several variables</h3>
<p>Now you can approach a point from infinitely many directions, and the limit must agree along all of them. $\frac{xy}{x^2+y^2}$ approaches 0 along the axes but $\frac12$ along $y=x$, so it has no limit at the origin.</p>

<h3>The main tools (each has its own lesson next)</h3>
<ul><li><b>Partial derivatives and gradients</b>: rates of change in each direction, and the direction of steepest ascent.</li>
<li><b>Multiple integrals</b>: integrating over areas and volumes, for mass, probability and moments.</li>
<li><b>Vector calculus</b>: divergence, curl, line and surface integrals; the language of fluids and electromagnetism.</li></ul>

<h3>Linear approximation and the tangent plane</h3>
<p>Near a point, a smooth surface looks like a plane:</p>
$$f(x,y)\approx f(a,b)+f_x(a,b)(x-a)+f_y(a,b)(y-b).$$
<p>In vector form, $f(\mathbf x)\approx f(\mathbf a)+\nabla f(\mathbf a)\cdot(\mathbf x-\mathbf a)$. This is the multivariable version of the tangent line, and it's the reasoning behind gradient descent: locally, the function is a plane, so step downhill along it.</p>

<h3>Optimisation</h3>
<p>Critical points are where all partials are zero ($\nabla f=\mathbf0$). Classify them with the <b>Hessian</b> matrix of second derivatives: positive definite means a minimum, negative definite a maximum, mixed signs a saddle (up in one direction, down in another, like a Pringle). In 2D, with $D=f_{xx}f_{yy}-f_{xy}^2$: $D&gt;0,\,f_{xx}&gt;0$ is a min; $D&gt;0,\,f_{xx}&lt;0$ a max; $D&lt;0$ a saddle.</p>
<p>For <b>constrained</b> optimisation ("maximise $f$ subject to $g=c$"), use Lagrange multipliers: at the optimum, $\nabla f=\lambda\nabla g$, meaning the level curve of $f$ just touches the constraint curve.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Find the rectangle of largest area with perimeter 40, using Lagrange multipliers.</p>
<p>Maximise $f=xy$ subject to $g=2x+2y=40$. $\nabla f=(y,x)$, $\nabla g=(2,2)$. So $y=2\lambda$, $x=2\lambda$, giving $x=y=10$. A square, area 100.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Describe the level curves of $f(x,y)=x^2+4y^2$.</p><details><summary>Show solution</summary><p>Ellipses $x^2+4y^2=c$, stretched along the $x$-axis, shrinking to the origin as $c\to0$.</p></details></div>
<div class="prob"><p>A particle moves along $\mathbf r(t)=(\cos t,\sin t,t)$. Find its velocity and speed.</p><details><summary>Show solution</summary><p>$\mathbf r'=(-\sin t,\cos t,1)$, speed $\sqrt{2}$. It's a helix climbing at constant speed.</p></details></div>
<div class="prob"><p>Find and classify the critical points of $f=x^2-y^2$.</p><details><summary>Show solution</summary><p>$\nabla f=(2x,-2y)=0$ at the origin. $D=(2)(-2)-0=-4&lt;0$: saddle.</p></details></div>
<div class="prob"><p>Find the minimum of $f=x^2+y^2$ on the line $x+2y=5$.</p><details><summary>Show solution</summary><p>$(2x,2y)=\lambda(1,2)\Rightarrow y=2x$. Then $5x=5$: point $(1,2)$, minimum value 5.</p></details></div>
<div class="prob"><p>Use the tangent plane of $f=\sqrt{x^2+y^2}$ at $(3,4)$ to estimate $f(3.1,3.9)$.</p><details><summary>Show solution</summary><p>$f=5$, $f_x=3/5$, $f_y=4/5$. $5+0.6(0.1)+0.8(-0.1)=4.98$. (True: 4.9819.)</p></details></div>
</div>
''', ['d1-11', 'd1-12', 'd1-4'])

add('d1-15', 'Core', r'''
<p>A partial derivative is an ordinary derivative taken while holding all other variables fixed. Put all the partials together into one vector and you get the gradient, the single most important object in optimisation and machine learning.</p>

<h2>Core ideas</h2>
<h3>Partial derivatives</h3>
<p>For $f(x,y)=x^2y+\sin y$: treat $y$ as a constant to get $\frac{\partial f}{\partial x}=2xy$; treat $x$ as constant to get $\frac{\partial f}{\partial y}=x^2+\cos y$. Geometrically, $f_x$ is the slope of the surface when you walk in the $x$-direction.</p>
<p>Second partials: $f_{xx}$, $f_{yy}$, and mixed $f_{xy}$. For smooth functions the order doesn't matter: $f_{xy}=f_{yx}$ (Clairaut's theorem).</p>

<h3>The gradient</h3>
$$\nabla f=\left(\frac{\partial f}{\partial x_1},\dots,\frac{\partial f}{\partial x_n}\right)$$
<p>Three facts make it powerful:</p>
<ol><li>The rate of change in any unit direction $\mathbf u$ (the <b>directional derivative</b>) is $D_\mathbf uf=\nabla f\cdot\mathbf u$.</li>
<li>So $\nabla f$ points in the direction of <b>steepest ascent</b>, and its length is that steepest rate. ($\nabla f\cdot\mathbf u$ is largest when $\mathbf u$ is parallel to $\nabla f$.)</li>
<li>$\nabla f$ is <b>perpendicular to level curves</b> (moving along a contour, $f$ doesn't change, so $\nabla f\cdot\mathbf u=0$).</li></ol>

<h3>Gradient descent</h3>
<p>To minimise $f$, repeatedly step against the gradient: $\mathbf x\leftarrow\mathbf x-\eta\nabla f(\mathbf x)$. The step size $\eta$ is the learning rate. Too small and progress is slow; too large and you overshoot and diverge. Training a neural network is this loop, with $f$ the loss and $\mathbf x$ the weights.</p>
<div class="viz" data-viz="gradient"></div>
<p>Notice how the path zig-zags when the contours are stretched. That's poor <em>conditioning</em>, and it's why optimisers like momentum and Adam exist.</p>

<h3>The multivariable chain rule</h3>
<p>If $z=f(x,y)$ and $x$, $y$ depend on $t$: $\frac{dz}{dt}=f_x\frac{dx}{dt}+f_y\frac{dy}{dt}=\nabla f\cdot\mathbf r'(t)$. Each path of dependence contributes, and you add them. In general, the derivative of a composition is a product of <b>Jacobian</b> matrices (the matrix of all first partials of a vector function). Backpropagation multiplies Jacobians from the output backwards.</p>

<h3>The Jacobian and Hessian</h3>
<p>For $\mathbf F:\mathbb R^n\to\mathbb R^m$, the Jacobian $J_{ij}=\frac{\partial F_i}{\partial x_j}$ is the best linear approximation of $\mathbf F$. Its determinant measures how $\mathbf F$ scales volume, which matters for changing variables in integrals. The Hessian $H_{ij}=\frac{\partial^2f}{\partial x_i\partial x_j}$ describes curvature and is used in Newton's method for optimisation.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Temperature on a plate is $T(x,y)=100-x^2-2y^2$. At $(3,1)$, in which direction does it increase fastest, and how fast? What's the rate toward $(4,2)$?</p>
<p>$\nabla T=(-2x,-4y)=(-6,-4)$. Fastest increase along $(-6,-4)$, rate $\sqrt{52}\approx7.21$ °/unit. Toward $(4,2)$: $\mathbf u=(1,1)/\sqrt2$, so $D_\mathbf uT=(-6-4)/\sqrt2\approx-7.07$: it gets colder that way.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find all first partials of $f=xe^{yz}$.</p><details><summary>Show solution</summary><p>$f_x=e^{yz}$, $f_y=xze^{yz}$, $f_z=xye^{yz}$.</p></details></div>
<div class="prob"><p>Verify $f_{xy}=f_{yx}$ for $f=x^3y^2+\ln(xy)$.</p><details><summary>Show solution</summary><p>$f_x=3x^2y^2+\frac1x$, $f_{xy}=6x^2y$. $f_y=2x^3y+\frac1y$, $f_{yx}=6x^2y$.</p></details></div>
<div class="prob"><p>Find the gradient of the loss $L(w,b)=(wx+b-y)^2$ for a single data point.</p><details><summary>Show solution</summary><p>$\partial_wL=2(wx+b-y)x$, $\partial_bL=2(wx+b-y)$. This is exactly what linear regression training computes.</p></details></div>
<div class="prob"><p>Find a normal vector to the surface $x^2+y^2+z^2=9$ at $(1,2,2)$.</p><details><summary>Show solution</summary><p>$\nabla(x^2+y^2+z^2)=(2,4,4)$, parallel to the radius $(1,2,2)$, as expected for a sphere.</p></details></div>
<div class="prob"><p>For $f=x^2+3y^2$, starting at $(2,1)$ with $\eta=0.1$, do one gradient-descent step.</p><details><summary>Show solution</summary><p>$\nabla f=(4,6)$. New point $(2-0.4,\;1-0.6)=(1.6,\;0.4)$; $f$ went from 7 to 3.04.</p></details></div>
</div>
''', ['d1-14'])

add('d1-16', 'Core', r'''
<p>Multiple integrals add up a quantity over a 2D region or 3D volume: total mass from density, total charge, probability over a region, the moment of inertia of a rotor. They're the natural extension of single integrals once your problem has more than one dimension.</p>

<h2>Core ideas</h2>
<h3>Double integrals</h3>
<p>$\iint_Rf(x,y)\,dA$ is the limit of sums $\sum f(x_i,y_i)\Delta A$ over tiny rectangles covering $R$. If $f$ is a height, it's the volume under the surface; if $f$ is a density, it's total mass.</p>
<p><b>Fubini's theorem</b> says you compute it as iterated single integrals, from inside out:</p>
$$\int_0^1\!\!\int_0^2xy^2\,dy\,dx=\int_0^1x\left[\frac{y^3}{3}\right]_0^2dx=\int_0^1\frac{8x}{3}dx=\frac43.$$

<h3>Non-rectangular regions</h3>
<p>Sketch the region first. For the triangle under $y=x$ from $x=0$ to $1$: $\int_0^1\int_0^xf\,dy\,dx$. You can also slice the other way, $\int_0^1\int_y^1f\,dx\,dy$. Swapping the order sometimes turns an impossible integral into an easy one.</p>

<h3>Change of variables</h3>
<p>Use coordinates that fit the shape. In <b>polar</b> coordinates $x=r\cos\theta$, $y=r\sin\theta$, and the area element becomes</p>
$$dA=r\,dr\,d\theta.$$
<p>The extra $r$ is the Jacobian determinant: a small polar "rectangle" gets wider as you move outward. In 3D:</p>
<ul><li><b>Cylindrical:</b> $dV=r\,dr\,d\theta\,dz$</li>
<li><b>Spherical:</b> $dV=\rho^2\sin\phi\,d\rho\,d\phi\,d\theta$</li></ul>
<p>In general, $dA=|\det J|\,du\,dv$ for any change $(u,v)\to(x,y)$.</p>

<h3>The Gaussian integral</h3>
<p>The famous trick: $I=\int_{-\infty}^\infty e^{-x^2}dx$ has no antiderivative, but</p>
$$I^2=\iint e^{-(x^2+y^2)}dx\,dy=\int_0^{2\pi}\!\!\int_0^\infty e^{-r^2}r\,dr\,d\theta=2\pi\cdot\tfrac12=\pi,$$
<p>so $I=\sqrt\pi$. That's where the $\sqrt{2\pi}$ in the normal distribution comes from.</p>

<h3>Applications</h3>
<ul><li>Mass $M=\iiint\rho\,dV$; centre of mass $\bar x=\frac1M\iiint x\rho\,dV$.</li>
<li>Moment of inertia $I=\iiint r_\perp^2\rho\,dV$ (resistance to rotation).</li>
<li>Joint probability: $P((X,Y)\in R)=\iint_Rp(x,y)\,dA$.</li>
<li>In high dimensions (statistical mechanics, Bayesian inference), grid-based integration is hopeless, so we use <b>Monte Carlo</b>: average $f$ at random points. Its error shrinks as $1/\sqrt N$ regardless of dimension.</li></ul>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Find the volume of a sphere of radius $R$ with spherical coordinates.</p>
<p>$\int_0^{2\pi}\int_0^\pi\int_0^R\rho^2\sin\phi\,d\rho\,d\phi\,d\theta=2\pi\cdot2\cdot\frac{R^3}{3}=\frac43\pi R^3$.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>$\iint_R(x+y)\,dA$ over $R=[0,2]\times[0,3]$.</p><details><summary>Show solution</summary><p>$\int_0^2\int_0^3(x+y)dy\,dx=\int_0^2(3x+4.5)dx=6+9=15$.</p></details></div>
<div class="prob"><p>Reverse the order: $\int_0^1\int_x^1e^{y^2}dy\,dx$, then evaluate.</p><details><summary>Show solution</summary><p>Region: $0\le x\le y\le1$. $\int_0^1\int_0^ye^{y^2}dx\,dy=\int_0^1ye^{y^2}dy=\frac12(e-1)$.</p></details></div>
<div class="prob"><p>Area of a disc of radius $a$ using polar coordinates.</p><details><summary>Show solution</summary><p>$\int_0^{2\pi}\int_0^ar\,dr\,d\theta=\pi a^2$.</p></details></div>
<div class="prob"><p>A thin plate occupies $0\le x\le1,\,0\le y\le1$ with density $\rho=x$. Find its mass and centre of mass.</p><details><summary>Show solution</summary><p>$M=\frac12$. $\bar x=\frac{1}{M}\iint x^2\,dA=2\cdot\frac13=\frac23$; $\bar y=2\iint xy\,dA=2\cdot\frac14=\frac12$.</p></details></div>
<div class="prob"><p>Moment of inertia of a uniform disc (mass $M$, radius $R$) about its axis.</p><details><summary>Show solution</summary><p>$\rho=M/(\pi R^2)$. $I=\int_0^{2\pi}\int_0^R r^2\rho\,r\,dr\,d\theta=\rho\cdot2\pi\cdot\frac{R^4}{4}=\frac12MR^2$.</p></details></div>
</div>
''', ['d1-14', 'd1-13'])

add('d1-17', 'Advanced', r'''
<p>Vector calculus is the mathematics of fields: fluid flow, heat flux, gravity, electric and magnetic fields. It gives you two local measurements of a vector field (divergence and curl) and theorems that connect what happens inside a region to what happens on its boundary. Maxwell's equations are written entirely in this language.</p>

<h2>Prerequisites in one breath</h2>
<p>You need dot and cross products, partial derivatives and multiple integrals. The operator $\nabla=\left(\frac{\partial}{\partial x},\frac{\partial}{\partial y},\frac{\partial}{\partial z}\right)$ will be treated like a vector you can dot and cross with.</p>

<h2>Core ideas</h2>
<h3>Vector fields</h3>
<p>$\mathbf F(x,y,z)=(P,Q,R)$ assigns a vector to every point. Picture water velocity in a river. A field is <b>conservative</b> if $\mathbf F=\nabla\phi$ for some scalar potential $\phi$, like gravity, where $\phi$ is potential energy (up to sign).</p>

<h3>Divergence: sources and sinks</h3>
$$\nabla\cdot\mathbf F=\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}$$
<p>Divergence measures net outflow per unit volume at a point. Positive means a source (fluid appearing, a positive charge); negative means a sink; zero means whatever flows in flows out (incompressible fluid). Example: $\mathbf F=(x,y,z)$ has divergence 3 everywhere: everything spreads outward.</p>

<h3>Curl: local rotation</h3>
$$\nabla\times\mathbf F=\left(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z},\;\frac{\partial P}{\partial z}-\frac{\partial R}{\partial x},\;\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right)$$
<p>Curl measures how much a tiny paddle wheel placed in the flow would spin, and about which axis. $\mathbf F=(-y,x,0)$ (rigid rotation) has curl $(0,0,2)$. Conservative fields have zero curl, because $\nabla\times\nabla\phi=\mathbf0$ always. And $\nabla\cdot(\nabla\times\mathbf F)=0$ always: a curl field has no sources.</p>

<h3>The Laplacian</h3>
<p>$\nabla^2\phi=\nabla\cdot\nabla\phi=\phi_{xx}+\phi_{yy}+\phi_{zz}$ compares a value with the average of its neighbours. It appears in the heat equation, wave equation, Schrödinger equation and electrostatics ($\nabla^2V=-\rho/\varepsilon_0$).</p>

<h3>Line integrals</h3>
<p>For a curve $C$ parametrised by $\mathbf r(t)$, $a\le t\le b$:</p>
$$\int_C\mathbf F\cdot d\mathbf r=\int_a^b\mathbf F(\mathbf r(t))\cdot\mathbf r'(t)\,dt.$$
<p>This is the <b>work</b> done by a force along a path, or the circulation of a flow. For a conservative field, the <b>fundamental theorem for line integrals</b> says $\int_C\nabla\phi\cdot d\mathbf r=\phi(\text{end})-\phi(\text{start})$: path doesn't matter, and the integral around any closed loop is zero. That's why potential energy exists.</p>

<h3>Surface integrals and flux</h3>
<p>$\iint_S\mathbf F\cdot d\mathbf S=\iint_S\mathbf F\cdot\mathbf n\,dS$ measures how much of the field passes through a surface: fluid volume per second through a net, or electric flux through a closed surface.</p>

<h3>The three big theorems</h3>
<p>Each says: integrating a derivative over a region equals integrating the field over the region's boundary. They are the FTC in higher dimensions.</p>
<table>
<tr><th>Theorem</th><th>Statement</th><th>Meaning</th></tr>
<tr><td>Green (2D)</td><td>$\oint_C(P\,dx+Q\,dy)=\iint_D(Q_x-P_y)\,dA$</td><td>circulation around a loop = total spin inside</td></tr>
<tr><td>Stokes</td><td>$\oint_{\partial S}\mathbf F\cdot d\mathbf r=\iint_S(\nabla\times\mathbf F)\cdot d\mathbf S$</td><td>the same, on a curved surface</td></tr>
<tr><td>Divergence (Gauss)</td><td>$\oiint_{\partial V}\mathbf F\cdot d\mathbf S=\iiint_V\nabla\cdot\mathbf F\,dV$</td><td>net outflow through the skin = total sources inside</td></tr></table>
<p>Applied to electricity: Gauss's law $\oiint\mathbf E\cdot d\mathbf S=Q/\varepsilon_0$ becomes $\nabla\cdot\mathbf E=\rho/\varepsilon_0$ via the divergence theorem. Applied to fluids: conservation of mass becomes the continuity equation $\frac{\partial\rho}{\partial t}+\nabla\cdot(\rho\mathbf v)=0$. These local "differential" forms are what you put into simulations.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Compute the flux of $\mathbf F=(x,y,z)$ out of a sphere of radius $R$ two ways.</p>
<p><b>Directly:</b> on the sphere $\mathbf n=\mathbf r/R$, so $\mathbf F\cdot\mathbf n=R$. Flux $=R\cdot4\pi R^2=4\pi R^3$.</p>
<p><b>Divergence theorem:</b> $\nabla\cdot\mathbf F=3$, so flux $=3\cdot\frac43\pi R^3=4\pi R^3$. Same answer.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><p>Forgetting orientation: reversing a curve or surface normal flips the sign. Applying the path-independence shortcut to a field that isn't conservative. Mixing up which theorem needs a closed surface (divergence) versus a surface with boundary (Stokes).</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find div and curl of $\mathbf F=(x^2y,\;yz,\;xz^2)$.</p><details><summary>Show solution</summary><p>div $=2xy+z+2xz$. curl $=(0-y,\;0-z^2,\;0-x^2)=(-y,-z^2,-x^2)$.</p></details></div>
<div class="prob"><p>Is $\mathbf F=(2xy,\;x^2+3y^2)$ conservative? If so, find $\phi$.</p><details><summary>Show solution</summary><p>$Q_x=2x=P_y$, so yes. $\phi=x^2y+y^3$.</p></details></div>
<div class="prob"><p>Work done by $\mathbf F=(-y,x)$ around the unit circle counterclockwise.</p><details><summary>Show solution</summary><p>$\mathbf r=(\cos t,\sin t)$, $\mathbf F\cdot\mathbf r'=\sin^2t+\cos^2t=1$. Work $=2\pi$. Check with Green: $Q_x-P_y=2$, times area $\pi$ = $2\pi$.</p></details></div>
<div class="prob"><p>Use Green's theorem to show the area of a region is $\frac12\oint(x\,dy-y\,dx)$.</p><details><summary>Show solution</summary><p>With $P=-y/2$, $Q=x/2$: $Q_x-P_y=1$, so the right side is $\iint1\,dA$. Planimeters, mechanical area-measuring devices, work on exactly this.</p></details></div>
<div class="prob"><p>Show that $\nabla\times(\nabla\phi)=\mathbf0$ for any smooth $\phi$.</p><details><summary>Show solution</summary><p>The $z$-component is $\phi_{yx}-\phi_{xy}=0$ by Clairaut; same for the others.</p></details></div>
</div>
''', ['d1-15', 'd1-16'])
