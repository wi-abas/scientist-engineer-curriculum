L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-13', 'Core', r'''
<p>In the last lesson, finding the exact area under $v=t^2$ from 0 to 3 took a page: a sum of rectangles, a formula for $\sum i^2$, and a limit. Then, almost as an afterthought, we checked that $\frac{t^3}3$ evaluated at 3 minus at 0 gives the same 9 in one line. Why on earth should that work? Areas are about adding up; antiderivatives are about undoing slopes. These look like completely different problems. For two thousand years they <em>were</em> different problems, each solved by special tricks, case by case. Then Newton and Leibniz, independently, saw that they are two sides of one coin. That discovery, the <b>fundamental theorem of calculus</b>, is what turned calculus from a bag of tricks into the language of physics. Think of a car: the speedometer shows a rate, the odometer shows a total. Each one can be computed from the other. This lesson shows why.</p>

<h2>Core ideas</h2>

<h3>1. The area-so-far function</h3>
<p>Fix a starting point $a$ and let the right-hand edge move. Define the <b>accumulation function</b></p>
$$A(x)=\int_a^xf(t)\,dt,$$
<p>the area under $f$ from $a$ up to $x$: the odometer reading at time $x$, if $f$ is the speed. (The letter $t$ inside is just a placeholder for the variable being summed over; $x$ is the moving edge.) Try a simple case: $f(t)=2t$ from $a=0$. The region from 0 to $x$ is a triangle with base $x$ and height $2x$, so $A(x)=\frac12\cdot x\cdot2x=x^2$. Look at that: the derivative of $A(x)=x^2$ is $2x$, which is the original $f$. Coincidence? No.</p>

<h3>2. Part 1: the rate of accumulation is the height</h3>
<p>The claim is that for any continuous $f$,</p>
$$A'(x)=f(x).$$
<p><b>Why.</b> Nudge the right edge from $x$ to $x+h$. The area grows by a thin strip between $x$ and $x+h$:</p>
$$A(x+h)-A(x)=\int_x^{x+h}f(t)\,dt.$$
<p>The strip has width $h$ and a height that varies a little across it, between the smallest value $m_h$ and largest value $M_h$ of $f$ on $[x,x+h]$. So its area is between $m_hh$ and $M_hh$. Divide by $h$:</p>
$$m_h\le\frac{A(x+h)-A(x)}h\le M_h.$$
<p>As $h\to0$, the strip narrows to the single point $x$, and because $f$ is continuous both $m_h$ and $M_h$ squeeze in on $f(x)$. The middle is the difference quotient defining $A'(x)$, so $A'(x)=f(x)$.</p>
<p>In words: <b>the rate at which area piles up equals the height of the curve at the edge</b>. If the curve is tall, each small step to the right adds a lot of area; if it's at zero, adding a step adds nothing. The odometer's rate of change is the speedometer reading. Differentiation undoes integration.</p>

<h3>3. Part 2: computing integrals with antiderivatives</h3>
<p>Now suppose you have <em>any</em> antiderivative $F$ of $f$, found by reversing derivative rules. Both $F$ and $A$ have derivative $f$, so $(F-A)'=0$. A function whose derivative is zero everywhere on an interval is constant (its graph is flat everywhere; this follows from the mean value theorem). So $F(x)=A(x)+C$ for some constant $C$. Then</p>
$$F(b)-F(a)=\big(A(b)+C\big)-\big(A(a)+C\big)=A(b)-A(a)=A(b),$$
<p>since $A(a)$, the area from $a$ to $a$, is zero. And $A(b)$ is exactly the integral we wanted. So:</p>
$$\int_a^bf(x)\,dx=F(b)-F(a)\qquad\text{for any }F\text{ with }F'=f.$$
<p>We write $F(b)-F(a)$ as $\big[F(x)\big]_a^b$. This is why the shortcut worked: $\int_0^3t^2\,dt=\left[\frac{t^3}3\right]_0^3=9$. The constant $C$ cancels, which is why definite integrals don't carry a $+C$.</p>

<h3>4. Net change: what the theorem says physically</h3>
<p>Turn Part 2 around. If $F$ is any changing quantity and $F'$ its rate of change, then</p>
$$\int_a^bF'(t)\,dt=F(b)-F(a):$$
<p><b>integrating a rate over an interval gives the total change</b>. That is the speedometer-to-odometer link, and it appears everywhere:</p>
<ul>
<li>$\int_{t_1}^{t_2}v\,dt=x(t_2)-x(t_1)$: velocity integrates to change in position.</li>
<li>$\int P\,dt=$ energy used, if $P$ is power (energy per second). A power meter's kWh reading is this integral.</li>
<li>$\int(\text{inflow}-\text{outflow})\,dt=$ change in the amount in a tank, or of a drug in the blood, or of a population.</li>
<li>$\int(\text{marginal cost})\,dq=$ change in total cost.</li>
</ul>

<h3>5. Derivatives of integrals with moving limits</h3>
<p>Part 1 handles a moving upper limit $x$. If the upper limit is a function $g(x)$, combine it with the chain rule: $\int_a^{g(x)}f(t)\,dt=A(g(x))$, so</p>
$$\frac d{dx}\int_a^{g(x)}f(t)\,dt=f(g(x))\,g'(x).$$
<p>A moving <em>lower</em> limit enters with a minus sign, since $\int_{h(x)}^bf=-\int_b^{h(x)}f$. Note that you never need an antiderivative of $f$ for this, which matters because often there isn't one in closed form.</p>

<h3>6. New functions from integrals</h3>
<p>Part 1 says $\int_a^xf(t)\,dt$ is always an antiderivative of $f$, even when no formula for it exists. So integrals can <em>define</em> functions.</p>
<p><b>The logarithm.</b> Define $L(x)=\int_1^x\frac{dt}t$ for $x&gt;0$. Then $L'(x)=\frac1x$ and $L(1)=0$. Watch it obey the log law: $L(ab)=\int_1^{ab}\frac{dt}t=\int_1^a\frac{dt}t+\int_a^{ab}\frac{dt}t$. In the second piece substitute $t=as$ ($dt=a\,ds$, limits $1$ to $b$): it becomes $\int_1^b\frac{a\,ds}{as}=L(b)$. So $L(ab)=L(a)+L(b)$, and in fact $L$ is exactly $\ln$. The logarithm is "the area under $\frac1t$".</p>
<p><b>The error function.</b> The bell curve $e^{-t^2}$ has no elementary antiderivative, but $\text{erf}(x)=\frac2{\sqrt\pi}\int_0^xe^{-t^2}dt$ is a perfectly good function, tabulated and built into every statistics library. Every probability you read off a normal distribution is a value of it.</p>

<h3>7. The average value is attained</h3>
<p>The average of $f$ over $[a,b]$ is $\bar f=\frac1{b-a}\int_a^bf\,dx$: the height of the rectangle with the same area. If $f$ is continuous, the <b>mean value theorem for integrals</b> says $f$ equals its average at some point $c$ in the interval. (It lies between the minimum and maximum of $f$, and a continuous function takes every value in between.) If your average speed on a trip was 60 km/h, at some instant the speedometer read exactly 60.</p>

<h3>8. The big picture</h3>
<p>Before 1670, finding tangents (slopes) and finding areas were separate arts, each problem needing its own ingenious argument. Archimedes found the area under a parabola by a clever infinite sum, nearly two millennia earlier, but nobody could do the same for $y=x^{10}$ without new cleverness. After the fundamental theorem, both became routine: one problem is the other run backwards. The same pattern returns at higher levels. Green's theorem, Stokes' theorem and the divergence theorem in vector calculus all say: integrating a derivative over a region equals adding up the original function on the region's boundary. The fundamental theorem is the one-dimensional case, where the "boundary" of $[a,b]$ is just the two endpoints.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: differentiating an integral you can't compute</b><p>Find $\dfrac d{dx}\displaystyle\int_0^{x^2}\sin(t^2)\,dt$.</p>
<p>The upper limit is $g(x)=x^2$. By the chain-rule form: $\sin\!\big((x^2)^2\big)\cdot2x=2x\sin(x^4)$. There is no closed-form antiderivative of $\sin(t^2)$, and we didn't need one.</p></div>

<div class="ex"><b>Example 2: filling a tank</b><p>Water flows into a tank at $r(t)=20e^{-0.1t}$ litres per minute. How much enters in the first 10 minutes? How much would enter if it flowed forever?</p>
<p>Net change is the integral of the rate. An antiderivative of $20e^{-0.1t}$ is $-200e^{-0.1t}$. So $\int_0^{10}r\,dt=\big[-200e^{-0.1t}\big]_0^{10}=-200e^{-1}+200=200(1-e^{-1})\approx126.4$ L.</p>
<p>Forever: $\int_0^\infty r\,dt=\lim_{b\to\infty}200(1-e^{-0.1b})=200$ L. The flow slows so fast that the total stays finite.</p></div>

<div class="ex"><b>Example 3: area under one arch of a sine wave</b><p>Find $\int_0^\pi\sin x\,dx$, and the average value of $\sin x$ over $[0,\pi]$.</p>
<p>An antiderivative of $\sin x$ is $-\cos x$. $\big[-\cos x\big]_0^\pi=-\cos\pi+\cos0=1+1=2$. The average is $\frac2\pi\approx0.637$. That is why the average of a rectified AC voltage is about 64% of its peak.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Forgetting the chain-rule factor</b> when the upper limit is a function: $\frac d{dx}\int_0^{x^2}f=f(x^2)\cdot2x$, not $f(x^2)$.</p>
<p><b>Using Part 2 across a blow-up.</b> $\int_{-1}^1\frac1{x^2}dx$ is not $\left[-\frac1x\right]_{-1}^1=-2$ (an area of a positive function can't be negative). The integrand is not continuous at 0; the integral diverges.</p>
<p><b>Mixing up the variable of integration and the limit.</b> In $\int_a^xf(t)\,dt$ the answer depends on $x$, not $t$.</p>
<p><b>Sign of a moving lower limit.</b> $\frac d{dx}\int_x^bf(t)\,dt=-f(x)$.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Explain in words, with a picture, why $A'(x)=f(x)$.</li>
<li>Why does any antiderivative $F$ give the same value of $F(b)-F(a)$?</li>
<li>Give two physical examples of "integrating a rate gives the total change".</li>
<li>Show from the definition $\ln x=\int_1^x\frac{dt}t$ that $\ln(ab)=\ln a+\ln b$.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>$\int_0^{\pi}\sin x\,dx$ and $\int_0^{2\pi}\sin x\,dx$. Explain the difference.</p><details><summary>Show solution</summary><p>$[-\cos x]_0^\pi=2$. Over $[0,2\pi]$: $-\cos2\pi+\cos0=0$. The second arch is below the axis and cancels the first.</p></details></div>
<div class="prob"><p>$\dfrac d{dx}\displaystyle\int_1^xe^{t^3}dt$</p><details><summary>Show solution</summary><p>$e^{x^3}$, by Part 1 directly.</p></details></div>
<div class="prob"><p>$\dfrac d{dx}\displaystyle\int_x^{3x}\frac1t\,dt$. Explain the answer.</p><details><summary>Show solution</summary><p>Upper limit: $\frac1{3x}\cdot3$; lower limit: $-\frac1x$. Total 0. Indeed the integral is $\ln3x-\ln x=\ln3$, a constant.</p></details></div>
<div class="prob"><p>Water flows into a tank at $r(t)=20e^{-0.1t}$ L/min. How much enters in the first 10 minutes?</p><details><summary>Show solution</summary><p>$\int_0^{10}20e^{-0.1t}dt=200(1-e^{-1})\approx126.4$ L.</p></details></div>
<div class="prob"><p>Find $f$ if $\int_0^xf(t)\,dt=x^2\cos x$.</p><details><summary>Show solution</summary><p>Differentiate both sides (Part 1): $f(x)=2x\cos x-x^2\sin x$.</p></details></div>
<div class="prob"><p>A particle's velocity is $v(t)=6t-t^2$ m/s and it starts at $x=5$ m. Where is it at $t=6$ s?</p><details><summary>Show solution</summary><p>Net change $=\int_0^6(6t-t^2)\,dt=\left[3t^2-\frac{t^3}3\right]_0^6=108-72=36$. Position $5+36=41$ m.</p></details></div>
<div class="prob"><p>Find the average value of $f(x)=x^2$ on $[0,3]$, and the point where $f$ equals it.</p><details><summary>Show solution</summary><p>$\frac13\int_0^3x^2dx=\frac13\cdot9=3$. $x^2=3$ at $x=\sqrt3\approx1.73$, inside the interval as the mean value theorem promises.</p></details></div>
<div class="prob"><p>A device draws power $P(t)=100+50\sin\left(\frac{\pi t}{12}\right)$ watts, with $t$ in hours. How much energy (in watt-hours) does it use in 24 hours?</p><details><summary>Show solution</summary><p>$\int_0^{24}P\,dt=100\cdot24+50\left[-\frac{12}\pi\cos\frac{\pi t}{12}\right]_0^{24}=2400+50\cdot\frac{12}\pi(-1+1)=2400$ Wh. The sine part averages to zero over a full period.</p></details></div>
</div>
''', ['d1-12'])
