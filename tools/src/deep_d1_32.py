L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-32', 'Core', r'''
<p>A cup of coffee at 90 °C is put down in a 20 °C room. Ten minutes later it is 70 °C. When will it be drinkable at 40 °C? Nobody gave you a formula for the temperature over time. What you know is a <em>rule about how fast it changes</em>: hot coffee cools faster than warm coffee, in proportion to how much hotter it is than the room. That kind of rule, relating a quantity to its own rate of change, is a <b>differential equation</b>, and it is how nature's laws are written. Newton's second law says how velocity changes; radioactive decay, chemical reaction rates, the charge on a capacitor, the spread of an epidemic and a drug's level in the blood are all stated as rates. Solving the equation turns "how it changes" into "what it will be". This lesson covers equations with one independent variable (usually time), called <b>ordinary differential equations</b> (ODEs): how to read them, solve the important ones exactly, understand the rest qualitatively, and simulate anything.</p>

<h2>Core ideas</h2>

<h3>1. An ODE is a slope at every point</h3>
<p>The equation $\frac{dy}{dt}=f(t,y)$ says: if at time $t$ the quantity has value $y$, then it is changing at rate $f(t,y)$. Draw that slope as a short tick at every point of the $(t,y)$ plane: a <b>slope field</b>. A solution is a curve that follows the ticks everywhere, like a leaf floating on a stream. Infinitely many curves do this; an <b>initial condition</b> $y(0)=y_0$ picks out one. Explore the slope field and drop in starting points:</p>
<div class="viz" data-viz="ode"></div>
<p>If $f$ is smooth, exactly one solution passes through each starting point (the <b>existence and uniqueness theorem</b>). So solution curves never cross: if two did, the crossing point would have two different futures. The present state determines the future.</p>

<h3>2. Exponential growth and decay: the simplest ODE</h3>
<p>$\frac{dy}{dt}=ky$: the rate of change is proportional to the amount. More bacteria make more bacteria; more radioactive atoms produce more decays. Separate the variables, putting all $y$ on one side and $t$ on the other, and integrate:</p>
$$\frac{dy}y=k\,dt\;\Rightarrow\;\ln|y|=kt+C\;\Rightarrow\;y=y_0e^{kt}.$$
<p>Check: the derivative of $y_0e^{kt}$ is $ky_0e^{kt}=ky$ ✓. This is why $e$ appears throughout science: $e^{kt}$ is the function whose rate of change is proportional to itself. This method, <b>separation of variables</b>, works for any $\frac{dy}{dt}=g(t)h(y)$: $\int\frac{dy}{h(y)}=\int g(t)\,dt$.</p>
<p>Newton's law of cooling, $\frac{dT}{dt}=-k(T-T_{\text{room}})$, is the same equation for the difference $T-T_{\text{room}}$: the temperature gap decays exponentially (Example 1).</p>

<h3>3. Linear first-order equations: the integrating factor</h3>
<p>$y'+p(t)y=q(t)$ describes, for example, a tank with an inflow $q$ and a drain proportional to the contents, or a capacitor charging through a resistor. The left side looks almost like a product-rule derivative. Multiply through by $\mu=e^{\int p\,dt}$, chosen so that $\mu'=p\mu$. Then $\mu y'+\mu py=\mu y'+\mu'y=(\mu y)'$, so</p>
$$(\mu y)'=\mu q\;\Rightarrow\;\mu y=\int\mu q\,dt.$$
<p>For $y'+2y=4$: $\mu=e^{2t}$, $(e^{2t}y)'=4e^{2t}$, $e^{2t}y=2e^{2t}+C$, $y=2+Ce^{-2t}$. Whatever the start, $y$ approaches the steady state 2, where inflow balances outflow, with the gap shrinking like $e^{-2t}$. The <b>time constant</b> $\frac1{2}$ says how quickly: after one time constant the gap is down to $e^{-1}\approx37\%$.</p>

<h3>4. Logistic growth: growth that saturates</h3>
<p>Exponential growth can't go on forever: food, space or susceptible people run out. The <b>logistic equation</b> slows growth as the population $y$ approaches a carrying capacity $K$:</p>
$$\frac{dy}{dt}=ry\left(1-\frac yK\right).$$
<p>When $y$ is small, the bracket is about 1 and growth is exponential. As $y$ nears $K$, the bracket goes to 0 and growth stops. The result is an S-shaped curve, fastest at $y=\frac K2$. It describes bacterial cultures, tumours, the early spread of an epidemic, and the adoption of new technologies.</p>

<h3>5. Second-order equations: springs, circuits and the characteristic equation</h3>
<p>Newton's law $F=ma$ involves the <em>second</em> derivative of position. A mass on a spring with friction obeys</p>
$$m\ddot x+c\dot x+kx=0$$
<p>(spring force $-kx$, damping force $-c\dot x$). The same equation, letter for letter, describes an RLC circuit, $L\ddot q+R\dot q+\frac qC=0$. Since differentiating an exponential gives back a multiple of it, try $x=e^{rt}$: each derivative brings down a factor $r$, giving $(mr^2+cr+k)e^{rt}=0$. So $r$ must solve the <b>characteristic equation</b> $mr^2+cr+k=0$. The three kinds of roots give the three behaviours:</p>
<ul>
<li><b>Two real roots</b> (heavy damping, $c^2&gt;4mk$): $x=c_1e^{r_1t}+c_2e^{r_2t}$, both negative. The mass oozes back to rest without oscillating: <b>overdamped</b>.</li>
<li><b>A repeated root</b> ($c^2=4mk$): $x=(c_1+c_2t)e^{rt}$. The fastest return to rest without overshooting: <b>critically damped</b>, the target for car suspensions, door closers and measuring instruments.</li>
<li><b>Complex roots</b> $\alpha\pm i\omega$ (light damping): using $e^{i\omega t}=\cos\omega t+i\sin\omega t$, $x=e^{\alpha t}(c_1\cos\omega t+c_2\sin\omega t)$. A <b>damped oscillation</b>: it swings at angular frequency $\omega$ while the envelope $e^{\alpha t}$ decays.</li>
</ul>
<p>With no damping, the mass oscillates forever at the <b>natural frequency</b> $\omega_0=\sqrt{\frac km}$: stiffer springs and lighter masses vibrate faster.</p>

<h3>6. Forcing and resonance</h3>
<p>Now push the system with an external force $F(t)$. The general solution is <b>(the unforced solution) + (any one particular solution)</b>. That works because the equation is linear: the difference of two solutions of the forced equation solves the unforced one. The unforced part dies away through damping, leaving the particular solution, the <b>steady-state response</b>. For a periodic push $F_0\cos\omega t$, the response oscillates at the driving frequency, and its amplitude becomes very large when $\omega$ is close to $\omega_0$ and damping is small. This is <b>resonance</b>: pushing a swing in time with its natural rhythm. It is what radios use to select one station, what MRI exploits to excite atomic nuclei, and what engineers must avoid in bridges and engine mounts.</p>

<h3>7. Systems, phase portraits and stability</h3>
<p>Any higher-order ODE can be rewritten as a first-order system. For the spring, use the state $\mathbf x=(x,v)$ with $x'=v$ and $v'=-\frac kmx-\frac cmv$. For linear systems, $\mathbf x'=A\mathbf x$, the eigenvalues of $A$ decide everything (as in the eigenvalue lesson): negative real parts mean stable, any positive real part means unstable, and imaginary parts mean oscillation. Plotting trajectories in the state plane gives a <b>phase portrait</b>: a stable node (straight in), a stable spiral (spiralling in), a saddle (in along one direction, out along another), or a centre (closed loops).</p>
<p>Nonlinear systems, such as predator and prey populations, the SIR epidemic model or a pendulum swinging through large angles, usually can't be solved by formula. But you can still find their <b>equilibria</b> (where all rates are zero) and decide whether each is stable by linearising there: compute the Jacobian matrix at the equilibrium and read its eigenvalues.</p>

<h3>8. When solutions can't be written down: numerical methods and chaos</h3>
<p>Most ODEs have no formula, so we step forward in time. <b>Euler's method</b> follows the current slope for a short step:</p>
$$y_{n+1}=y_n+\Delta t\,f(t_n,y_n).$$
<p>It is simple but crude: the slope changes during the step, and the error after a fixed time is proportional to $\Delta t$ (halving the step only halves the error). <b>Runge–Kutta 4</b> samples the slope at four points within each step and averages them, giving error proportional to $\Delta t^4$: halving the step cuts the error 16-fold. In Python, <code>scipy.integrate.solve_ivp</code> adjusts the step size automatically. Systems mixing very fast and very slow processes, common in chemical kinetics, are called <b>stiff</b> and need implicit methods (<code>method='BDF'</code>), or explicit methods will need absurdly tiny steps.</p>
<p>Even a deterministic system with three or more variables can be <b>chaotic</b>: tiny differences in the starting state grow exponentially, so long-term prediction is impossible in practice. The Lorenz equations, a simple convection model, were the first famous example, and they are why weather forecasts lose accuracy after about two weeks.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the coffee</b><p>Coffee at 90 °C in a 20 °C room cools to 70 °C in 10 minutes. When will it reach 40 °C?</p>
<p>The gap $T-20$ obeys exponential decay: $T-20=70e^{-kt}$. At $t=10$: $50=70e^{-10k}$, so $k=\frac{\ln1.4}{10}\approx0.0336$ per minute. For 40 °C: $20=70e^{-kt}$, so $t=\frac{\ln3.5}{0.0336}\approx37.2$ minutes. Note the slowdown: the first 20 °C took 10 minutes, the next 30 °C about 27 more.</p></div>

<div class="ex"><b>Example 2: choosing the damping</b><p>A 1 kg mass on a spring with $k=4$ N/m. What damping $c$ makes it critically damped? Describe the motion for $c=1$.</p>
<p>Critical damping when the characteristic equation $r^2+cr+4=0$ has a repeated root: $c^2=16$, so $c=4$ N·s/m. For $c=1$: $r=\frac{-1\pm\sqrt{1-16}}2=-0.5\pm1.94i$. The mass oscillates with angular frequency 1.94 rad/s (period about 3.2 s), and the amplitude decays like $e^{-0.5t}$: halving every $\frac{\ln2}{0.5}\approx1.4$ s.</p></div>

<div class="ex"><b>Example 3: Euler versus the truth</b><p>Use Euler's method on $y'=y$, $y(0)=1$ to estimate $y(1)$ with $\Delta t=0.5$, then $\Delta t=0.25$.</p>
<p>With $\Delta t=0.5$: each step multiplies by 1.5, so $y(1)\approx1.5^2=2.25$. With $\Delta t=0.25$: $1.25^4\approx2.44$. The exact value is $e\approx2.718$. Errors 0.47 and 0.28: halving the step roughly halves the error, as expected for a first-order method. Euler underestimates because the true curve bends upward during each step while Euler follows the slope at the step's start.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Forgetting the constant of integration</b>, or applying the initial condition before it appears.</p>
<p><b>Dividing by zero when separating.</b> Dividing by $h(y)$ loses any solution with $h(y)=0$ (for $y'=ky$, the solution $y=0$).</p>
<p><b>Using Euler with large steps</b> and trusting the answer. Always check by halving the step.</p>
<p><b>Adding a particular solution of the wrong form.</b> If the forcing frequency equals the natural frequency, the usual guess fails and you need an extra factor of $t$.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why can't two solution curves of $y'=f(t,y)$ cross?</li>
<li>Why does trying $x=e^{rt}$ turn a second-order ODE into a quadratic equation?</li>
<li>Explain what each kind of root of the characteristic equation means physically.</li>
<li>Why is general solution = unforced solution + one particular solution?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Solve $y'=ty^2$ with $y(0)=1$.</p><details><summary>Show solution</summary><p>Separate: $\int y^{-2}dy=\int t\,dt$, so $-\frac1y=\frac{t^2}2+C$, and $C=-1$. $y=\frac2{2-t^2}$. It blows up at $t=\sqrt2$: nonlinear equations can reach infinity in finite time.</p></details></div>
<div class="prob"><p>Solve $y'+2y=4$ with $y(0)=0$.</p><details><summary>Show solution</summary><p>$\mu=e^{2t}$: $(e^{2t}y)'=4e^{2t}$, so $e^{2t}y=2e^{2t}+C$, $C=-2$. $y=2(1-e^{-2t})$, rising to the steady state 2.</p></details></div>
<div class="prob"><p>Solve $y''+4y'+13y=0$ and describe the motion.</p><details><summary>Show solution</summary><p>$r^2+4r+13=0$, $r=-2\pm3i$. $y=e^{-2t}(c_1\cos3t+c_2\sin3t)$: a damped oscillation at angular frequency 3.</p></details></div>
<div class="prob"><p>For $m\ddot x+c\dot x+kx=0$ with $m=1$, $k=4$, what $c$ gives critical damping?</p><details><summary>Show solution</summary><p>Discriminant zero: $c^2=4mk=16$, $c=4$.</p></details></div>
<div class="prob"><p>Do two Euler steps of $y'=y$, $y(0)=1$ with $\Delta t=0.5$ and compare with the exact $y(1)$.</p><details><summary>Show solution</summary><p>$1\to1.5\to2.25$. Exact $e\approx2.718$. Euler underestimates a curve that bends upward.</p></details></div>
<div class="prob"><p>A radioactive isotope has a half-life of 5730 years. What fraction remains after 10,000 years?</p><details><summary>Show solution</summary><p>$N=N_0e^{-kt}$ with $k=\frac{\ln2}{5730}\approx1.21\times10^{-4}$ per year. $e^{-1.21}\approx0.30$: about 30% remains. (This is carbon-14, the basis of radiocarbon dating.)</p></details></div>
<div class="prob"><p>For the logistic equation $y'=0.5y(1-\frac y{100})$, find the equilibria and say which is stable.</p><details><summary>Show solution</summary><p>$y'=0$ at $y=0$ and $y=100$. Just above 0, $y'&gt;0$ so $y$ moves away: unstable. Just below 100, $y'&gt;0$ (moves up toward 100); just above, $y'&lt;0$ (moves down): stable.</p></details></div>
<div class="prob"><p>Write $\ddot x+3\dot x+2x=0$ as a first-order system and use eigenvalues to classify the origin.</p><details><summary>Show solution</summary><p>With $v=\dot x$: $\begin{pmatrix}x\\v\end{pmatrix}'=\begin{pmatrix}0&amp;1\\-2&amp;-3\end{pmatrix}\begin{pmatrix}x\\v\end{pmatrix}$. Eigenvalues $-1$ and $-2$ (the same as the roots of $r^2+3r+2=0$): a stable node, overdamped.</p></details></div>
</div>
''', ['d1-12', 'd1-20'])
