L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-38', 'Advanced', r'''
<p>A car's suspension is a mass on a spring with a shock absorber. At time zero the wheel rolls onto a kerb and the road suddenly sits 1 unit higher. How does the body move: does it creep up, overshoot and bounce, or oscillate forever? You could solve the differential equation the classical way: find the general homogeneous solution, guess a particular solution for the step, then fit constants to the starting position and velocity. That works, but it is three separate jobs, and it gets painful when inputs switch on and off. The <b>Laplace transform</b> turns the whole problem, equation, input and starting conditions together, into ordinary algebra on fractions. Control engineers and circuit designers live in this "$s$-domain" because it also reveals at a glance whether a system is stable and how fast it responds. This lesson builds the transform from its definition and derives every rule you will use.</p>

<h2>Core ideas</h2>

<h3>1. The definition, and computing transforms from scratch</h3>
<p>The Laplace transform takes a function of time $f(t)$, defined for $t\ge0$, and produces a new function $F(s)$ of a variable $s$. It does this by weighting $f$ with a decaying exponential and integrating.</p>
<p>In symbols:</p>
$$F(s)=\mathcal L\{f\}=\int_0^\infty f(t)e^{-st}\,dt.$$
<p>The factor $e^{-st}$ is a weight that fades the far future; for each $s$ you get one number, the weighted area under $f$. Start with the simplest input, a constant 1 switched on at $t=0$ (the <b>unit step</b>). Then $F(s)=\int_0^\infty e^{-st}dt=\left[-\frac{e^{-st}}{s}\right]_0^\infty=\frac1s$, valid for $s&gt;0$ so that the upper limit vanishes. At $s=2$ this is 0.5, which is the area under $e^{-2t}$.</p>
<p>Next an exponential, $f=e^{at}$: $\int_0^\infty e^{at}e^{-st}dt=\int_0^\infty e^{-(s-a)t}dt=\frac{1}{s-a}$ for $s&gt;a$. Every other entry in the standard table follows from these two. Since $\cos\omega t=\frac12(e^{i\omega t}+e^{-i\omega t})$ and the transform is linear (the integral of a sum is the sum of integrals),</p>
$$\mathcal L\{\cos\omega t\}=\frac12\left(\frac1{s-i\omega}+\frac1{s+i\omega}\right)=\frac{s}{s^2+\omega^2},\qquad\mathcal L\{\sin\omega t\}=\frac{\omega}{s^2+\omega^2}.$$
<p>Integration by parts gives $\mathcal L\{t\}=\frac1{s^2}$ and in general $\mathcal L\{t^n\}=\frac{n!}{s^{n+1}}$. The idea is now visible: <b>an exponential $e^{at}$ in time becomes a simple pole $\frac1{s-a}$</b>, a place where $F$ blows up, located exactly at the exponent $a$. Growth rates and oscillation frequencies are encoded as positions in the complex $s$-plane.</p>

<h3>2. Why derivatives become multiplication by $s$</h3>
<p>This is the property that makes the transform useful. Integrate by parts with $u=e^{-st}$ and $dv=f'(t)dt$:</p>
$$\mathcal L\{f'\}=\int_0^\infty f'e^{-st}dt=\Big[fe^{-st}\Big]_0^\infty+s\int_0^\infty fe^{-st}dt=sF(s)-f(0).$$
<p>The boundary term at infinity vanishes for large enough $s$, and the one at zero leaves $-f(0)$. Apply it twice: $\mathcal L\{f''\}=s\,\mathcal L\{f'\}-f'(0)=s^2F-sf(0)-f'(0)$. Differentiation turns into multiplication by $s$, and the initial conditions drop in automatically. A linear differential equation with constant coefficients therefore becomes a linear algebraic equation for $F(s)$.</p>
<p>The reverse also holds. If $g(t)=\int_0^tf(\tau)\,d\tau$, then $g'=f$ and $g(0)=0$, so $sG(s)=F(s)$ and $G=\frac{F}{s}$: <b>integration becomes division by $s$</b>. That is why the unit step, the running integral of an impulse, has transform $\frac1s$, and the ramp $t$, the integral of the step, has $\frac1{s^2}$. In circuit language, an inductor (voltage proportional to the derivative of current) has impedance $Ls$ and a capacitor (voltage proportional to the integral of current) has impedance $\frac{1}{Cs}$, so whole circuits can be analysed with the same rules as resistor networks.</p>

<h3>3. The recipe on a real equation</h3>
<p>Solve $y''+3y'+2y=0$ with $y(0)=1$, $y'(0)=0$ (a heavily damped system released from rest at 1).</p>
<p><b>Transform:</b> $[s^2Y-s\cdot1-0]+3[sY-1]+2Y=0$. <b>Solve the algebra:</b> $(s^2+3s+2)Y=s+3$, so $Y=\frac{s+3}{(s+1)(s+2)}$. <b>Split into partial fractions</b> $\frac{A}{s+1}+\frac{B}{s+2}$. To find $A$, multiply through by $(s+1)$ and set $s=-1$: $A=\frac{-1+3}{-1+2}=2$. Likewise $B=\frac{-2+3}{-2+1}=-1$ (the "cover-up" trick). <b>Invert</b> each piece using $\frac1{s-a}\leftrightarrow e^{at}$:</p>
$$y(t)=2e^{-t}-e^{-2t}.$$
<p>Check: $y(0)=2-1=1$ and $y'(0)=-2+2=0$. The two terms decay at rates 1 and 2, the roots of $s^2+3s+2$, which are the same numbers the classical characteristic equation would give. The transform did all three classical jobs at once.</p>

<h3>4. Shifts and delays</h3>
<p>Two more rules follow straight from the definition. <b>Frequency shift:</b> $\mathcal L\{e^{at}f(t)\}=\int fe^{-(s-a)t}dt=F(s-a)$. So a damped oscillation $e^{-2t}\sin4t$ has transform $\frac{4}{(s+2)^2+16}$: multiplying by a decaying exponential slides the poles left. <b>Time delay:</b> if $f$ is switched on only at $t=a$, written $f(t-a)u(t-a)$ with $u$ the unit step, substitute $\tau=t-a$ to get $e^{-as}F(s)$. A delay of $a$ seconds is a factor $e^{-as}$. Finally, the <b>impulse</b> $\delta(t)$, an infinitely short kick of total area 1, has $\mathcal L\{\delta\}=\int\delta(t)e^{-st}dt=e^0=1$.</p>

<h3>5. Transfer functions: the system as one fraction</h3>
<p>For a mass–spring–damper, $my''+cy'+ky=u(t)$ with input force $u$, start from rest ($y(0)=y'(0)=0$). Transforming gives $(ms^2+cs+k)Y=U$, so</p>
$$Y(s)=G(s)U(s),\qquad G(s)=\frac{1}{ms^2+cs+k}.$$
<p>$G$ is the <b>transfer function</b>: it depends only on the system, not on the input. Feed in an impulse ($U=1$) and $Y=G$, so $G$ is the transform of the <b>impulse response</b>. Multiplication in $s$ corresponds to a convolution in time, which is why the output for any input is the impulse response "smeared" by the input. Systems in series simply multiply: two filters $G_1$ and $G_2$ in a chain have $G_1G_2$.</p>

<h3>6. Poles decide stability</h3>
<p>After partial fractions, each pole $p$ of $Y(s)$ contributes a term proportional to $e^{pt}$. Writing $p=\sigma+i\omega$, $e^{pt}=e^{\sigma t}(\cos\omega t+i\sin\omega t)$: the real part sets growth or decay, the imaginary part sets oscillation. So:</p>
<ul><li>All poles with $\text{Re}\,p&lt;0$ (the left half-plane): every term decays. The system is <b>stable</b>.</li>
<li>Any pole with $\text{Re}\,p&gt;0$: a growing term. <b>Unstable.</b></li>
<li>Poles on the imaginary axis: sustained oscillation, marginal.</li></ul>
<p>Example: $G=\frac1{s^2+2s+5}$. The roots of $s^2+2s+5$ are $-1\pm2i$. Completing the square, $s^2+2s+5=(s+1)^2+4$, and by the shift rule $\frac{2}{(s+1)^2+4}\leftrightarrow e^{-t}\sin2t$. So the impulse response is $\frac12e^{-t}\sin2t$: oscillation at 2 rad/s inside an envelope that halves every $\ln2\approx0.69$ s. You can read the response from the pole positions without inverting anything: distance left of the axis is decay rate, height above it is frequency.</p>

<h3>7. Feedback is algebra</h3>
<p>A controller measures the output $Y$, compares it with a target $R$ and drives the plant $G$ with the error, possibly through a sensor $H$: $Y=G(R-HY)$. Solve for $Y$: $Y(1+GH)=GR$, so</p>
$$\frac{Y}{R}=\frac{G}{1+GH}.$$
<p>For a plant $G=\frac{K}{s+1}$ with $H=1$: $\frac{Y}{R}=\frac{K/(s+1)}{1+K/(s+1)}=\frac{K}{s+1+K}$. The open-loop pole at $-1$ has moved to $-(1+K)$: more gain gives a faster response. Whole block diagrams reduce to fractions this way.</p>

<h3>8. Final values, and the link to frequency response</h3>
<p>Often you want only where the output ends up. Integrate $f'$ from 0 to ∞: $\int_0^\infty f'dt=f(\infty)-f(0)$. The left side is $\mathcal L\{f'\}$ at $s=0$, which is $sF(s)-f(0)$ as $s\to0$. Cancel $f(0)$:</p>
$$\lim_{t\to\infty}f(t)=\lim_{s\to0}sF(s),$$
<p>the <b>final value theorem</b>, valid when the limit exists (all poles of $sF$ in the left half-plane). For the feedback loop above with a unit step target ($R=\frac1s$): $y(\infty)=\lim_{s\to0}s\cdot\frac{K}{s+1+K}\cdot\frac1s=\frac{K}{1+K}$. With $K=9$ the output settles at 0.9: a 10% steady-state error, which is why controllers add integral action. Setting $s=i\omega$ in $G$ gives the <b>frequency response</b>: $|G(i\omega)|$ is the gain for a sine input of frequency $\omega$, the basis of Bode plots. The Fourier transform is the Laplace transform evaluated on the imaginary axis.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: charging an RC circuit</b><p>A capacitor voltage obeys $RC\,y'+y=v_{in}$. With $RC=0.2$ s, $y(0)=0$, and a 1 V step input, find $y(t)$.</p>
<p>Transform: $0.2sY+Y=\frac1s$, so $Y=\frac{1}{s(0.2s+1)}=\frac{5}{s(s+5)}$. Cover-up: at $s=0$, $\frac{5}{5}=1$; at $s=-5$, $\frac{5}{-5}=-1$. So $Y=\frac1s-\frac1{s+5}$ and $y=1-e^{-5t}$. It reaches 63% at $t=0.2$ s (one time constant) and 99% after about 1 s.</p></div>

<div class="ex"><b>Example 2: the kerb</b><p>A suspension obeys $y''+2y'+5y=5u(t)$ (a unit step in road height), starting at rest. Find $y(t)$ and the overshoot.</p>
<p>$Y=\frac{5}{s(s^2+2s+5)}$. Write $\frac{A}{s}+\frac{Bs+C}{s^2+2s+5}$. Cover-up gives $A=\frac55=1$. Then $5=(s^2+2s+5)+(Bs+C)s$; matching $s^2$: $B=-1$; matching $s$: $C=-2$. So $Y=\frac1s-\frac{s+2}{(s+1)^2+4}=\frac1s-\frac{s+1}{(s+1)^2+4}-\frac12\cdot\frac{2}{(s+1)^2+4}$, giving</p>
<p>$$y=1-e^{-t}\cos2t-\tfrac12e^{-t}\sin2t.$$ Differentiating, $y'=\frac52e^{-t}\sin2t$, which first returns to zero at $t=\frac\pi2$, where $y=1+e^{-\pi/2}=1.21$. The body overshoots the kerb by 21%, then settles to 1 (final value: $\lim_{s\to0}sY=\frac55=1$).</p></div>

<div class="ex"><b>Example 3: an unstable design</b><p>Is $G(s)=\frac{1}{s^2-s+4}$ stable?</p>
<p>Poles: $s=\frac{1\pm\sqrt{1-16}}{2}=\frac12\pm\frac{\sqrt{15}}2i$. The real part is $+\frac12$, so the impulse response grows like $e^{t/2}$ while oscillating at $\frac{\sqrt{15}}2\approx1.94$ rad/s. The negative damping coefficient (the $-s$) pumps energy in each cycle: unstable.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Dropping the initial conditions.</b> $\mathcal L\{y'\}$ is $sY-y(0)$, not $sY$. Transfer functions assume zero initial conditions; general problems do not.</p>
<p><b>Using the final value theorem on an unstable system.</b> For $F=\frac1{s-1}$ it predicts $\lim sF=0$, but $e^t$ grows forever. Check the poles first.</p>
<p><b>Inverting before simplifying.</b> Complete the square for complex roots; otherwise the shift rule cannot be applied.</p>
<p><b>Confusing $\frac{1}{s+a}$ with $e^{at}$.</b> The pole at $s=-a$ gives $e^{-at}$; the sign follows the pole's position.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Derive $\mathcal L\{e^{at}\}$ and $\mathcal L\{f'\}$ from the definition.</li>
<li>Why does each pole of $Y(s)$ correspond to an exponential in $y(t)$?</li>
<li>How do you read decay rate and oscillation frequency from a pole position?</li>
<li>Derive the closed-loop transfer function $\frac{G}{1+GH}$.</li>
<li>When does the final value theorem fail, and why?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find $\mathcal L\{3e^{-2t}\sin4t\}$.</p><details><summary>Show solution</summary><p>$\mathcal L\{\sin4t\}=\frac4{s^2+16}$; shift $s\to s+2$ and multiply by 3: $\frac{12}{(s+2)^2+16}$.</p></details></div>
<div class="prob"><p>Invert $\frac{5}{s(s+5)}$.</p><details><summary>Show solution</summary><p>$\frac1s-\frac{1}{s+5}$, so $1-e^{-5t}$: the step response of a first-order system with time constant 0.2.</p></details></div>
<div class="prob"><p>Solve $y'+2y=0$, $y(0)=3$ with Laplace transforms.</p><details><summary>Show solution</summary><p>$sY-3+2Y=0$, $Y=\frac{3}{s+2}$, $y=3e^{-2t}$.</p></details></div>
<div class="prob"><p>Find $\mathcal L\{te^{-3t}\}$ and $\mathcal L\{u(t-2)\}$ (a step switched on at $t=2$).</p><details><summary>Show solution</summary><p>$\mathcal L\{t\}=\frac1{s^2}$, shifted: $\frac{1}{(s+3)^2}$. The delayed step: $\frac{e^{-2s}}{s}$.</p></details></div>
<div class="prob"><p>An RC low-pass filter has $G(s)=\frac{1}{RCs+1}$. What is its steady output for a unit step, and its gain for a sine at $\omega=1/RC$?</p><details><summary>Show solution</summary><p>Final value $\lim_{s\to0}s\cdot\frac1s G=1$. At $s=i\omega$ with $\omega RC=1$: $|G|=\frac{1}{|1+i|}=\frac1{\sqrt2}\approx0.707$, the −3 dB cut-off.</p></details></div>
<div class="prob"><p>A unity-feedback loop has plant $G=\frac{K}{s+1}$. Find the closed-loop pole and the steady-state error for a unit step with $K=4$.</p><details><summary>Show solution</summary><p>Closed loop $\frac{K}{s+1+K}$, pole at $-5$. Final output $\frac{K}{1+K}=0.8$, so the error is 0.2 (20%).</p></details></div>
<div class="prob"><p>Find the poles of $\frac{1}{s^2+4s+13}$ and describe the impulse response.</p><details><summary>Show solution</summary><p>$s=-2\pm3i$. $(s+2)^2+9$, so the response is $\frac13e^{-2t}\sin3t$: oscillation at 3 rad/s decaying with rate 2.</p></details></div>
<div class="prob"><p>Use the definition to show $\mathcal L\{t\}=\frac1{s^2}$.</p><details><summary>Show solution</summary><p>By parts with $u=t$, $dv=e^{-st}dt$: $\left[-\frac{te^{-st}}{s}\right]_0^\infty+\frac1s\int_0^\infty e^{-st}dt=0+\frac1s\cdot\frac1s=\frac1{s^2}$.</p></details></div>
</div>
''', ['d1-32', 'd1-37'])
