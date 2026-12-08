L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-21', 'Core', r'''
<p>You step into an unfamiliar shower. The water is cold, so you turn the tap toward hot. Nothing happens, because hot water takes a few seconds to travel up the pipe, so you turn it further. Then scalding water arrives; you swing the tap back hard, overshoot into cold, and oscillate for a while before settling. You have just run a feedback controller, and discovered its two great enemies: delay and over-reaction. Thermostats, cruise control, drone stabilisers, insulin pumps, robot joints and your body's own temperature regulation all work the same way: measure what is happening, compare it with what you want, and adjust. <b>Control theory</b> is the mathematics of doing that well: fast, accurate, and without the oscillation.</p>

<h2>Core ideas</h2>
<p>Feedback is the idea of acting on the error, the difference between what you want and what you measure, rather than on a fixed plan. The sections below build up why it works, what each part of the standard PID controller contributes, and when feedback becomes unstable.</p>

<h3>1. Open loop versus closed loop</h3>
<p>An <b>open-loop</b> system applies a pre-computed input: a toaster runs for two minutes whatever the bread is doing. It works only if the model is exact and nothing disturbs it. A <b>closed-loop</b> system measures the output $y$, compares it with the setpoint $r$, and drives the actuator from the error $e=r-y$. Why is that so powerful? Suppose the plant (the thing being controlled) has gain $G$ and the controller gain $C$. Then $y=CG(r-y)$, which gives</p>
$$\frac{y}{r}=\frac{CG}{1+CG}.$$
<p>When $CG$ is large, this ratio is close to 1 whatever the exact value of $G$: a 20% error in your model of the plant produces only a small error in the output. A disturbance $d$ that adds to the output is similarly reduced by the factor $\frac1{1+CG}$. This is the same trick as the op-amp: plenty of gain, wrapped in feedback, buys accuracy and robustness. The price is that feedback can make a system oscillate or go unstable if done badly, as the shower showed.</p>

<h3>2. Proportional control and its offset</h3>
<p>Take a simple plant, a heater warming a tank, modelled as first-order: $\tau\frac{dy}{dt}+y=Ku$, where $u$ is heater power, $K$ the steady-state gain and $\tau$ the time constant. The simplest controller is <b>proportional</b>: $u=K_pe$. Substituting, in steady state $y=KK_p(r-y)$, so</p>
$$y=\frac{KK_p}{1+KK_p}\,r,\qquad\text{steady-state error}=\frac{r}{1+KK_p}.$$
<p>There is always some error left, because a proportional controller only produces heater power when there is an error to multiply; if the tank reached the setpoint exactly, the heater would switch off and the tank would cool. Raising $K_p$ shrinks the offset and also speeds things up: the closed-loop time constant becomes $\frac{\tau}{1+KK_p}$. But in real plants with delays and extra lags, high gain leads to overshoot and oscillation.</p>

<h3>3. Integral action: removing the offset</h3>
<p>Add a term that accumulates the error over time: $K_i\int e\,dt$. As long as any error persists, the integral keeps growing and pushes the actuator harder. The integral can only stop changing when $e=0$, so in any steady state the error <em>must</em> be zero, and the integral term itself supplies exactly the heater power needed to hold the setpoint. The cost: the integral remembers past error, so it tends to overshoot. A practical trap is <b>windup</b>: if the actuator saturates (heater at 100%), the error persists and the integral grows enormous; when the output finally arrives, the bloated integral drives a long overshoot. Anti-windup logic stops integrating while the actuator is saturated.</p>

<h3>4. Derivative action: damping</h3>
<p>Now control the position $x$ of a mass $m$ with force $u=-K_px$ (setpoint zero). Newton: $m\ddot x+K_px=0$, a spring with no damping, which oscillates forever. Add a term proportional to velocity, $u=-K_px-K_d\dot x$, giving $m\ddot x+K_d\dot x+K_px=0$: a mass, a spring and a damper. The derivative term anticipates: it reacts to how fast the error is changing and brakes before the target is reached. This standard second-order system has natural frequency $\omega_n=\sqrt{K_p/m}$ and damping ratio $\zeta=\frac{K_d}{2\sqrt{K_pm}}$. With $\zeta$ around 0.7 the response is quick with about 5% overshoot; below that it rings, above 1 it creeps. The step-response overshoot is $e^{-\pi\zeta/\sqrt{1-\zeta^2}}$. The derivative's weakness is that it amplifies noise, since noise changes rapidly, so it is usually low-pass filtered and applied to the measurement rather than the error (to avoid a "kick" when the setpoint jumps).</p>
<p>Together these make the <b>PID controller</b>:</p>
$$u(t)=K_pe(t)+K_i\int_0^te\,d\tau+K_d\frac{de}{dt}.$$
<p>Present error, accumulated past error, predicted future error. Try it below: raise P until the response is quick, add D to tame the overshoot, add I to remove the remaining offset.</p>
<div class="viz" data-viz="pid"></div>
<p>PID runs the vast majority of industrial loops. Tuning can be manual (as above), by rules such as Ziegler–Nichols (find the gain at which the loop just oscillates, then back off by set factors), or from a model of the plant.</p>

<h3>5. Stability: poles and delays</h3>
<p>Using Laplace transforms, a linear plant is described by a <b>transfer function</b> $G(s)$, the ratio of output to input transforms. With controller $C(s)$ in unity feedback the closed loop is $\frac{C(s)G(s)}{1+C(s)G(s)}$. Its <b>poles</b>, the values of $s$ that make the denominator zero, set the natural behaviour: each pole $p$ contributes a term $e^{pt}$ to the response. If every pole has a negative real part, all these terms die away: the system is <b>stable</b>. A pole with positive real part means a term that grows without limit. For the heater with P control, $G=\frac{K}{\tau s+1}$ and the closed-loop pole is at $s=-\frac{1+KK_p}{\tau}$: always stable, and faster with more gain, as found above.</p>
<p>Real loops contain <b>delays</b>, like the shower's pipe. A delay $T$ does not reduce a sine wave's size, but it shifts it by a phase of $\omega T$ radians, which grows with frequency. Feedback is meant to oppose the error; if at some frequency the loop's total phase lag reaches 180° while its gain is still at least 1, the "correction" arrives exactly in step with the error and reinforces it, and the loop oscillates. The <b>phase margin</b> is how far the phase is from −180° at the frequency where loop gain is 1; the <b>gain margin</b> is how much the gain could rise before instability. Typical designs aim for 45–60° of phase margin. Bode plots, root locus (how poles move as gain changes) and the Nyquist criterion are the tools for this analysis.</p>

<h3>6. Specifications, implementation and beyond PID</h3>
<p>Performance is specified by rise time, overshoot, settling time, steady-state error, disturbance rejection and sensitivity to noise and model error. They trade against each other: faster response usually means more overshoot and noise sensitivity. Controllers run digitally, sampled at a fixed rate; sample at least 10–20 times the closed-loop bandwidth, because sampling itself adds about half a sample period of delay.</p>
<p>For multi-variable systems, <b>state-space</b> models $\dot{\mathbf x}=A\mathbf x+B\mathbf u$ allow <b>state feedback</b> $\mathbf u=-K\mathbf x$ with the poles placed where you want them, or chosen optimally by <b>LQR</b> (minimising a weighted sum of error and effort). Unmeasured states are estimated by <b>observers</b> and <b>Kalman filters</b>. <b>Feedforward</b> acts on known disturbances or setpoint changes before they produce error. <b>Model predictive control</b> optimises future inputs over a horizon under constraints, re-solving at every step. Adaptive and robust control handle changing or uncertain plants, and reinforcement learning tackles systems too complex to model.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: P control of a heater</b>
<p>A tank has $K=2$ °C per % heater power and $\tau=10$ min. With $K_p=4$ %/°C, what fraction of a setpoint step is reached, and how fast?</p>
<p>$KK_p=8$: the tank reaches $8/9=89\%$ of the step, leaving an 11% offset. Closed-loop time constant $10/9=1.1$ min, nine times faster than open loop. To reach 99% would need $KK_p=99$, impractically high if the real tank has any delay, so add integral action.</p></div>
<div class="ex"><b>Example 2: choosing PD gains for a positioner</b>
<p>A 1 kg carriage is position-controlled. Choose $K_p$ and $K_d$ for $\omega_n=10$ rad/s and $\zeta=0.7$. Overshoot?</p>
<p>$K_p=m\omega_n^2=100$ N/m. $K_d=2\zeta\sqrt{K_pm}=2\times0.7\times10=14$ N·s/m. Overshoot $e^{-\pi\times0.7/0.714}=e^{-3.08}=4.6\%$.</p></div>
<div class="ex"><b>Example 3: what a delay does</b>
<p>A loop has unity gain at 1 rad/s with 45° phase margin. A sensor adds 0.5 s of delay. New margin?</p>
<p>Extra lag $\omega T=0.5$ rad $=28.6°$. Margin falls to about 16°: the response will ring badly, and a little more delay would make it oscillate. The fix is to reduce the delay or lower the gain (and accept a slower loop).</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Cranking up gain to fix everything.</b> Beyond a point it only brings overshoot and instability.</li>
<li><b>No anti-windup</b> on loops whose actuators saturate.</li>
<li><b>Unfiltered derivative action</b> that amplifies sensor noise into actuator chatter.</li>
<li><b>Ignoring delays</b>, including those from slow sampling, filtering and communication.</li>
<li><b>Tuning on a model and never testing disturbances</b> on the real system.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does feedback make the output insensitive to errors in the plant model?</li>
<li>Why does proportional control leave a steady-state error?</li>
<li>Why must the error be zero in steady state when integral action is present?</li>
<li>How does derivative action add damping?</li>
<li>Why do delays threaten stability even though they do not change the signal's size?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A P-controlled loop has $KK_p=19$. Steady-state error as a fraction of the setpoint step?</p><details><summary>Show solution</summary><p>$1/(1+19)=5\%$.</p></details></div>
<div class="prob"><p>With plant gain $K=2$, what $K_p$ gives 1% steady-state error?</p><details><summary>Show solution</summary><p>Need $1+KK_p=100$, so $K_p=49.5$.</p></details></div>
<div class="prob"><p>A 1 kg mass with $K_p=400$ and $K_d=20$. Natural frequency, damping ratio and overshoot?</p><details><summary>Show solution</summary><p>$\omega_n=20$ rad/s; $\zeta=20/(2\times20)=0.5$; overshoot $e^{-\pi\times0.5/0.866}=16\%$.</p></details></div>
<div class="prob"><p>Plant $G=\frac1{s+1}$ under P control $K$. Closed-loop transfer function and pole?</p><details><summary>Show solution</summary><p>$\frac{K}{s+1+K}$; pole at $s=-(1+K)$: stable for all $K&gt;-1$ and faster as $K$ grows.</p></details></div>
<div class="prob"><p>An unstable plant $G=\frac1{s-1}$ (like a balancing robot) is under P control $K$. What $K$ stabilises it?</p><details><summary>Show solution</summary><p>Closed loop $\frac{K}{s-1+K}$, pole at $1-K$: need $K&gt;1$.</p></details></div>
<div class="prob"><p>A 100 ms delay in a loop crossing over at 5 rad/s adds how much phase lag?</p><details><summary>Show solution</summary><p>$5\times0.1=0.5$ rad $=28.6°$.</p></details></div>
<div class="prob"><p>A motion loop needs 10 Hz closed-loop bandwidth. Sampling rate?</p><details><summary>Show solution</summary><p>At least 100–200 Hz; 1 kHz is common and leaves margin.</p></details></div>
<div class="prob"><p>An oven's heater is at 100% for 10 minutes while warming up, and the temperature then overshoots by 30 °C. Diagnosis and fix?</p><details><summary>Show solution</summary><p>Integral windup: the integral accumulated during saturation. Clamp or stop integrating while the output is saturated, or start integrating only near the setpoint.</p></details></div>
</div>
''', ['d1-38', 'd1-32'])
