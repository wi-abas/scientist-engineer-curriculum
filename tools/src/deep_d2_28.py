L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-28', 'Core', r'''
<p>Write the simplest possible program to simulate a planet orbiting a star: at each small time step, update the position using the current velocity, and the velocity using the current gravitational pull. Use 628 steps per orbit, which sounds generous. After ten orbits the planet is 65% farther from the star than it started and its orbital energy has risen by 40%, out of nowhere, on a path that should be a perfect circle forever. Now change two lines so that the velocity update uses the average of the old and new accelerations. With the same step size, after ten orbits the radius is still 1.0000000 and the energy has not budged in its seventh decimal place. Same physics, same step, wildly different answers. <b>Computational physics</b> is the craft of turning equations into trustworthy numbers, and the planet example shows why it is a craft: how you discretise matters as much as what you discretise. Simulation is now a third pillar of science next to theory and experiment, used for weather, materials, drug binding, galaxies and engineering design.</p>

<h2>Core ideas</h2>

<h3>1. Discretising: replacing a derivative with a step</h3>
<p>Almost no realistic equation has a formula for its solution, so we compute it step by step. Take $\frac{dy}{dt}=-y$ with $y(0)=1$, whose exact solution is $y=e^{-t}$. The slope at the start of a step tells you roughly where you will be after a small time $h$: $y_{n+1}=y_n+h\,f(y_n)$. This is <b>Euler's method</b>. With $h=0.5$, each step multiplies $y$ by $1-0.5=0.5$, while the true solution falls by $e^{-0.5}=0.61$ per half-unit of time. After two steps, Euler says $y(1)=0.25$; the truth is 0.368.</p>
<p>How does the error shrink as steps get smaller? For $y(1)$: with $h=0.5$ the error is 0.118; $h=0.25$, 0.051; $h=0.1$, 0.019; $h=0.05$, 0.009. Halving the step roughly halves the error. Euler is a <b>first-order</b> method: global error $\propto h$. The reason is that each step is wrong by about $h^2$ (it ignores the curvature of the solution over the step), and there are $\frac1h$ steps, so errors add up to about $h$. A method of order $p$ has error $\propto h^p$, so higher order pays off quickly.</p>

<h3>2. A better recipe: Runge–Kutta</h3>
<p>Euler uses only the slope at the start of each step. The classic fourth-order Runge–Kutta method (RK4) samples the slope four times (at the start, twice at the middle, and at the end) and takes a weighted average, $\frac16(k_1+2k_2+2k_3+k_4)$. The weights are chosen so the result matches the Taylor expansion of the true solution up to the $h^4$ term. On $\frac{dy}{dt}=-y$ with just two steps of $h=0.5$, RK4 gives $y(1)=0.36817$, an error of $3\times10^{-4}$, four hundred times smaller than Euler's. Halving $h$ cuts the error by about 16. RK4 is the default general-purpose ODE solver for smooth problems; adaptive versions change $h$ on the fly to hold the error at a set tolerance.</p>

<h3>3. Stability: when errors grow instead of shrink</h3>
<p>Apply Euler to $\frac{dy}{dt}=-\lambda y$: each step multiplies $y$ by $1-\lambda h$. The true solution decays, but if $\lambda h&gt;2$ the factor's magnitude exceeds 1, and the numerical answer oscillates with growing amplitude. The method is <b>unstable</b>: no amount of patience fixes it, only a smaller step. Problems mixing fast and slow processes (a chemical reaction with rates differing by $10^6$) are called <b>stiff</b>: the fastest rate forces a tiny step even after that process has finished. <b>Implicit</b> methods evaluate the slope at the end of the step: $y_{n+1}=y_n-h\lambda y_{n+1}$, so $y_{n+1}=\frac{y_n}{1+\lambda h}$, which decays for every positive $h$. The price is solving an equation (often a large linear system) at each step.</p>
<p>For waves and fluids, the analogous rule is the <b>CFL condition</b>: in one time step, information must not travel more than one grid cell, $\frac{v\Delta t}{\Delta x}\le1$. Physically, the numerical method cannot let something cross a cell it never "looked at".</p>

<h3>4. Why Euler makes planets spiral out</h3>
<p>Take the simplest oscillator, $\dot x=v$, $\dot v=-x$ (a mass on a spring, with energy $\frac12(x^2+v^2)$). Euler gives $x_{n+1}=x_n+hv_n$ and $v_{n+1}=v_n-hx_n$. Compute the new energy:</p>
$$x_{n+1}^2+v_{n+1}^2=x_n^2+2hx_nv_n+h^2v_n^2+v_n^2-2hv_nx_n+h^2x_n^2=(1+h^2)(x_n^2+v_n^2).$$
<p>Every step multiplies the energy by $1+h^2$, no matter what. With $h=0.1$, one period takes 63 steps, and the energy grows by $1.01^{63}=1.87$ per orbit. This is not random error; it is a systematic bias built into the method. The orbit in the opening suffers exactly this.</p>
<p>The cure is to respect the structure of mechanics. Newton's equations preserve areas in the space of positions and velocities (Liouville's theorem), and methods that also preserve them exactly are called <b>symplectic</b>. They do not conserve energy perfectly, but they conserve a slightly modified energy exactly, so the error oscillates within a band instead of drifting. The workhorse is <b>velocity Verlet</b>: move using the current velocity and acceleration, compute the new acceleration, then update the velocity using the average of old and new accelerations. It is second-order, time-reversible and symplectic, and it is used for essentially all molecular dynamics and long orbital integrations.</p>
<pre><code>import numpy as np
def verlet(x, v, accel, dt, steps):
    a = accel(x)
    traj = [x.copy()]
    for _ in range(steps):
        x = x + v*dt + 0.5*a*dt**2
        a_new = accel(x)
        v = v + 0.5*(a + a_new)*dt
        a = a_new
        traj.append(x.copy())
    return np.array(traj), v

# Kepler orbit (GM = 1): energy should stay constant
accel = lambda r: -r / np.linalg.norm(r)**3
traj, v = verlet(np.array([1.0, 0.0]), np.array([0.0, 1.1]), accel, 0.01, 5000)</code></pre>

<h3>5. Choosing the time step from the physics</h3>
<p>A time step must resolve the fastest motion in the system. In molecular dynamics, the fastest motion is a bond to hydrogen vibrating at about 3000 cm⁻¹, a period of $\frac{1}{3\times10^{10}\text{ cm/s}\times3000\text{ cm}^{-1}}=11$ fs. To follow it you need about ten steps per period, so MD uses steps of 1–2 fs. A microsecond of protein motion then takes $10^9$ steps, each evaluating forces on perhaps $10^5$ atoms, which is why such simulations need GPUs or special-purpose machines. Freezing the hydrogen bond lengths lets the step double. Always ask which physical process sets the limit; it is rarely the one you care about.</p>

<h3>6. The main method families</h3>
<table><tr><th>Method</th><th>For</th></tr>
<tr><td>ODE integrators (RK4, Verlet, implicit)</td><td>orbits, circuits, kinetics</td></tr>
<tr><td>Finite differences / elements / volumes</td><td>PDEs: heat, elasticity, fluids, electromagnetism</td></tr>
<tr><td>Spectral methods (FFT)</td><td>smooth periodic problems, turbulence</td></tr>
<tr><td>Molecular dynamics</td><td>atoms with force fields: proteins, materials</td></tr>
<tr><td>Monte Carlo (Metropolis, kinetic MC)</td><td>statistical mechanics, radiation transport</td></tr>
<tr><td>N-body (Barnes–Hut, fast multipole)</td><td>gravity, electrostatics with $O(N\log N)$ instead of $O(N^2)$</td></tr>
<tr><td>Quantum solvers (DFT, exact diagonalisation)</td><td>electronic structure</td></tr></table>
<p>Cost scaling often decides what is possible. Direct gravity between $N$ bodies needs $\frac{N(N-1)}2$ pair forces per step: $5\times10^{17}$ for $10^9$ particles. Tree codes group distant particles into single "super-particles" (their total mass at their centre of mass), cutting the cost to about $N\log N$, a saving of tens of millions. Monte Carlo methods converge slowly but predictably: the statistical error falls as $\frac1{\sqrt N}$ samples. Estimating $\pi$ by throwing $10^4$ random points into a square and counting those inside the inscribed circle gives an error of about $4\sqrt{\frac{0.785\times0.215}{10^4}}=0.016$; a hundred times more points gives one more digit.</p>

<h3>7. Verification and validation</h3>
<p>A simulation is only as good as the evidence that it is right. Two different questions:</p>
<ul><li><b>Verification</b>: am I solving the equations correctly? Compare with an analytic solution (a circular orbit, a decaying exponential). Check conservation laws (energy, momentum, total mass). Run a <b>convergence study</b>: halve $h$ or $\Delta x$ and check that the answer changes by the factor the method's order predicts (half for first order, a quarter for second, a sixteenth for fourth). If it does not, there is a bug.</li>
<li><b>Validation</b>: am I solving the right equations? Compare with experiment, and quantify the uncertainty from model choices and parameters.</li></ul>
<p>The general workflow: choose the physics and approximations; non-dimensionalise to find the key parameters; discretise and choose an algorithm; verify; validate; then use. Increasingly, machine learning enters this loop: neural network potentials give near-quantum accuracy at molecular-dynamics speed, and trained emulators replace expensive simulations when thousands of runs are needed.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the planet, quantified</b><p>A circular orbit with $GM=1$, $r=1$, $v=1$ (energy $-0.5$, period $2\pi$) is integrated for 10 orbits with $h=0.01$. Compare Euler and Verlet.</p>
<p>Euler: final energy $-0.297$, radius 1.65. The 40% energy gain matches the predicted bias. Verlet: energy $-0.5000000$, radius 1.0000000. Making Euler's step 10 times smaller would only shrink its drift by about 10; Verlet's error stays bounded for millions of orbits.</p></div>

<div class="ex"><b>Example 2: finding a stability limit</b><p>A reaction intermediate decays with rate $\lambda=2000$ s⁻¹. What is the largest stable explicit Euler step, and how many steps does 10 s of simulation need?</p>
<p>Stable if $|1-\lambda h|\le1$, so $h\le\frac2\lambda=1$ ms. Ten seconds needs 10,000 steps, even though the intermediate has vanished after a few milliseconds. Implicit Euler could take 0.1 s steps: 100 steps. This is what "stiff" means in practice.</p></div>

<div class="ex"><b>Example 3: a convergence check</b><p>A second-order code gives 1.5300 with $\Delta x=0.02$ and 1.5180 with $\Delta x=0.01$. Estimate the converged answer.</p>
<p>For second order, error $\approx Ch^2$, so halving $h$ quarters the error. The difference $0.0120$ is $\frac34$ of the coarse error, so the coarse error is 0.0160 and the fine one 0.0040. Converged answer $\approx1.5180-0.0040=1.5140$ (this extrapolation is called Richardson extrapolation). If a third run at $\Delta x=0.005$ gave about 1.5150, that would confirm second-order behaviour.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Trusting a single run.</b> Without a convergence study you cannot tell discretisation error from physics.</p>
<p><b>Using Euler for long-time dynamics.</b> Its energy bias accumulates; use a symplectic method for mechanics.</p>
<p><b>Picking a time step for the process you care about.</b> The fastest process in the system sets the limit for explicit methods.</p>
<p><b>Confusing verification with validation.</b> Agreement with experiment can hide two errors that cancel; check the numerics separately.</p>
<p><b>Ignoring cost scaling.</b> An $O(N^2)$ algorithm that is fine for 1,000 particles is hopeless for a billion.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is Euler's method first order, given that each step has an error of order $h^2$?</li>
<li>Show that Euler multiplies the energy of $\dot x=v$, $\dot v=-x$ by $1+h^2$ per step.</li>
<li>What makes a problem stiff, and how do implicit methods help?</li>
<li>Why does molecular dynamics use femtosecond steps?</li>
<li>How does a convergence study reveal a bug?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why does explicit Euler make a planet spiral outward?</p><details><summary>Show solution</summary><p>It is not symplectic: for rotational motion each step uses the old velocity and pushes the body slightly outward, multiplying the energy by a factor greater than 1 every step.</p></details></div>
<div class="prob"><p>An explicit fluid solver has flow speed $v=10$ m/s and $\Delta x=1$ cm. What is the largest time step allowed by CFL?</p><details><summary>Show solution</summary><p>$\Delta t\le\frac{\Delta x}{v}=1$ ms.</p></details></div>
<div class="prob"><p>Why is direct N-body gravity infeasible for $10^9$ particles, and what fixes it?</p><details><summary>Show solution</summary><p>$N^2/2\approx5\times10^{17}$ pairs per step. Tree codes group distant particles ($O(N\log N)$), and particle-mesh methods use FFTs.</p></details></div>
<div class="prob"><p>Euler with $h=0.1$ gives $y(1)=0.3487$ for $y'=-y$. What do you expect with $h=0.05$? With RK4 and $h=0.2$, roughly how big is the error compared with $h=0.4$?</p><details><summary>Show solution</summary><p>Euler error 0.019 should halve to about 0.0095, giving about 0.3584 (actual 0.3585). RK4 error should shrink by $2^4=16$.</p></details></div>
<div class="prob"><p>Apply implicit Euler to $\dot y=-\lambda y$ with $\lambda h=10$. What happens, and how does it compare with explicit Euler?</p><details><summary>Show solution</summary><p>Implicit: factor $\frac{1}{1+10}=0.09$ per step, decaying (too fast in detail, but stable). Explicit: factor $1-10=-9$, exploding with alternating sign.</p></details></div>
<div class="prob"><p>A Monte Carlo estimate with 10,000 samples has a standard error of 0.02. How many samples for 0.002?</p><details><summary>Show solution</summary><p>Error $\propto\frac1{\sqrt N}$: 10 times smaller needs 100 times more samples, $10^6$.</p></details></div>
<div class="prob"><p>An O–H bond vibrates at 3600 cm⁻¹. Estimate its period and a safe MD time step.</p><details><summary>Show solution</summary><p>Period $\frac{1}{3\times10^{10}\times3600}=9.3$ fs. About a tenth of that: roughly 1 fs.</p></details></div>
<div class="prob"><p>You halve the grid spacing of a 3D explicit heat simulation. By how much does the cost rise?</p><details><summary>Show solution</summary><p>8 times more grid points, and the stability limit $\Delta t\propto\Delta x^2$ needs 4 times more steps: 32 times the cost.</p></details></div>
</div>
''', ['d1-34', 'd1-32', 'd6-27'])
