L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-33', 'Advanced', r'''
<p>Heat a thin metal rod unevenly so that its temperature along the length looks like a jagged saw blade riding on a broad hump. Wait a fraction of a second: the saw teeth have vanished, but the hump has barely changed. Wait minutes and the hump flattens too. Why does nature erase fine detail first? Pluck a guitar string into the same jagged shape, though, and the teeth do not fade; they run back and forth along the string. And a soap film stretched over a bent wire frame settles into one smooth shape with no memory of how it got there. These three behaviours (smoothing, travelling, settling) come from three equations built on the same operator, the Laplacian. This lesson derives all three from physical reasoning, shows why they behave so differently, and solves them.</p>

<h2>Core ideas</h2>

<h3>1. The Laplacian measures "neighbours minus me"</h3>
<p>A <b>partial differential equation</b> (PDE) relates the rates of change of a quantity $u$ with respect to several variables, typically position $x$ and time $t$. Subscripts denote partial derivatives: $u_t=\frac{\partial u}{\partial t}$, $u_{xx}=\frac{\partial^2u}{\partial x^2}$. The star operator is the Laplacian, $\nabla^2u=u_{xx}+u_{yy}+u_{zz}$ (just $u_{xx}$ in one dimension). To see what it means, sample a temperature at three points spaced $\Delta x$ apart.</p>
<p>Approximate the second derivative by the difference of two slopes: $u_{xx}\approx\frac{(u_{i+1}-u_i)-(u_i-u_{i-1})}{\Delta x^2}=\frac{u_{i+1}-2u_i+u_{i-1}}{\Delta x^2}=\frac{2}{\Delta x^2}\left(\frac{u_{i-1}+u_{i+1}}{2}-u_i\right)$. So $u_{xx}$ is proportional to <b>the average of the neighbours minus the value itself</b>. With temperatures 20, 30 and 50 °C, the neighbours average 35, the middle is 30, so $u_{xx}&gt;0$: the middle point is colder than its surroundings. Keep this picture; every result below follows from it.</p>

<h3>2. Deriving the heat equation: conservation plus a flow law</h3>
<p>Take a rod of cross-section $A$, density $\rho$ and specific heat $c$. The heat stored in a slice of length $\Delta x$ is $\rho cA\Delta x\,u$. Heat enters through the left face at rate $qA$ and leaves through the right at $q(x+\Delta x)A$, where $q$ is the heat flux (W/m²). Energy conservation says the stored heat changes at the net inflow rate:</p>
$$\rho cA\Delta x\,u_t=A[q(x)-q(x+\Delta x)]\approx-A\Delta x\,q_x.$$
<p>Now add <b>Fourier's law</b>: heat flows downhill in temperature, proportionally to the gradient, $q=-ku_x$ with conductivity $k$. Substituting and cancelling $A\Delta x$ gives</p>
$$u_t=\alpha u_{xx},\qquad\alpha=\frac{k}{\rho c}.$$
<p>Read it with idea 1: a point warms at a rate proportional to how much warmer its neighbours are on average. The same two-step recipe, a <b>conservation law plus a constitutive law</b>, gives diffusion of molecules (Fick's law, $D$ in place of $\alpha$), the spread of a random walker's probability, and the Black–Scholes equation of finance. For copper, $k=400$ W/m·K, $\rho=8960$ kg/m³, $c=385$ J/kg·K, so $\alpha=1.16\times10^{-4}$ m²/s.</p>
<p>Dimensional analysis gives the key time scale. $\alpha$ has units m²/s, so heat spreads a distance $L$ in a time of order $\frac{L^2}{\alpha}$: 0.86 s for 1 cm of copper, but 8600 s (2.4 hours) for 1 m. Doubling the distance quadruples the time. Fine features (small $L$) smooth out fast; broad ones slowly. That already answers the opening puzzle.</p>

<h3>3. Deriving the wave equation from a string</h3>
<p>A string under tension $T$ with mass per length $\mu$ has small sideways displacement $u(x,t)$. The tension pulls along the string, so its sideways component at each end of a short piece is $T$ times the slope. The net sideways force is $T[u_x(x+\Delta x)-u_x(x)]\approx Tu_{xx}\Delta x$. Newton's second law for the piece (mass $\mu\Delta x$) gives $\mu\Delta x\,u_{tt}=Tu_{xx}\Delta x$, so</p>
$$u_{tt}=c^2u_{xx},\qquad c=\sqrt{T/\mu}.$$
<p>The difference from heat is one extra time derivative, and it changes everything. A curved bit of string is <em>accelerated</em> toward its neighbours rather than simply drifting toward them, so it overshoots and oscillates. Any function of the form $u=f(x-ct)+g(x+ct)$ solves it (d'Alembert): two shapes sliding left and right at speed $c$ without changing form. That is why the saw-tooth on a guitar string travels instead of fading.</p>

<h3>4. Laplace's equation: the settled state</h3>
<p>If nothing changes in time, $u_t=0$ and the heat equation becomes $\nabla^2u=0$ (Laplace's equation), or $\nabla^2u=f$ with sources (Poisson's equation). By idea 1, every point then equals the average of its neighbours. Two consequences follow at once. First, there can be no interior hot spot or cold spot: a maximum would be larger than its neighbours' average. So the extreme values sit on the boundary (the <b>maximum principle</b>). Second, the solution is as smooth as possible, which is why soap films (whose height obeys Laplace's equation for small slopes) have no bumps. Steady heat flow, electrostatic potential in empty space and ideal fluid flow all obey it.</p>
<p>In one dimension, $u_{xx}=0$ means a straight line: a rod held at 10 °C at one end and 50 °C at the other settles to $u=10+40\frac xL$.</p>

<h3>5. Three types, three behaviours</h3>
<p>The three equations are the prototypes of the three classes of linear second-order PDE:</p>
<table><tr><th>Type</th><th>Prototype</th><th>Behaviour</th></tr>
<tr><td>Parabolic</td><td>$u_t=\alpha\nabla^2u$</td><td>smooths; a disturbance is felt everywhere at once, but faintly</td></tr>
<tr><td>Hyperbolic</td><td>$u_{tt}=c^2\nabla^2u$</td><td>propagates at finite speed $c$; sharp features persist</td></tr>
<tr><td>Elliptic</td><td>$\nabla^2u=f$</td><td>steady; each point depends on the whole boundary</td></tr></table>
<p>The names come from conic sections: for $au_{xx}+bu_{xy}+cu_{yy}+\dots=0$, the sign of $b^2-4ac$ decides the type (negative elliptic, zero parabolic, positive hyperbolic), just as it does for ellipses, parabolas and hyperbolas. The type tells you what information you need and how a numerical method must march.</p>

<h3>6. What a PDE needs to have one answer</h3>
<p>The equation alone has infinitely many solutions ($u=0$, $u=x$, $u=e^{-t}\sin x$ all solve the heat equation). You must add data. Time-dependent problems need <b>initial conditions</b>: the starting temperature for heat, and both starting shape and velocity for waves (two time derivatives, two pieces of data, as for Newton's law). Every problem needs <b>boundary conditions</b>: <b>Dirichlet</b> fixes the value (an end held in ice water at 0 °C), <b>Neumann</b> fixes the flux (an insulated end, $u_x=0$), and periodic conditions wrap around (a ring). A problem is <b>well posed</b> if a solution exists, is unique, and changes only a little when the data change a little.</p>

<h3>7. Separation of variables, step by step</h3>
<p>Solve $u_t=\alpha u_{xx}$ on $0&lt;x&lt;L$ with $u(0,t)=u(L,t)=0$. Guess a product $u=X(x)T(t)$. Then $XT'=\alpha X''T$; divide by $\alpha XT$:</p>
$$\frac{T'}{\alpha T}=\frac{X''}{X}.$$
<p>The left side depends only on $t$, the right only on $x$. If you vary $x$ with $t$ fixed, the left side cannot change, so the right side is a constant, call it $-\lambda$. Now $X''=-\lambda X$ with $X(0)=X(L)=0$. A positive $\lambda=k^2$ gives $X=\sin kx$, which vanishes at $x=L$ only if $kL=n\pi$. (Zero or negative $\lambda$ give straight lines or exponentials that cannot vanish at both ends unless identically zero.) So $X_n=\sin\frac{n\pi x}{L}$ and $\lambda_n=\left(\frac{n\pi}{L}\right)^2$. Then $T'=-\alpha\lambda_nT$ gives $T_n=e^{-\alpha\lambda_nt}$. Because the equation is linear, sums of solutions are solutions:</p>
$$u(x,t)=\sum_{n=1}^\infty b_n\sin\frac{n\pi x}{L}\,e^{-\alpha(n\pi/L)^2t},$$
<p>with $b_n$ the Fourier sine coefficients of the initial temperature. Mode $n$ decays with time constant $\frac{L^2}{\alpha\pi^2n^2}$, so mode 10 dies 100 times faster than mode 1. Smoothing is exactly this: the wiggly modes vanish first. For the wave equation the same steps give $T''=-c^2\lambda_nT$, so $T_n=\cos\frac{n\pi ct}{L}$ and $\sin\frac{n\pi ct}{L}$: modes oscillate forever at frequencies $f_n=\frac{nc}{2L}$, the harmonics of a string.</p>

<h3>8. Solving on a computer, and why the step size is limited</h3>
<p>Replace derivatives with differences on a grid: $u_i^{m}$ is the temperature at point $i$ and time step $m$. The explicit scheme is</p>
$$u_i^{m+1}=u_i^m+r\left(u_{i+1}^m-2u_i^m+u_{i-1}^m\right),\qquad r=\frac{\alpha\Delta t}{\Delta x^2}.$$
<p>Rearranged: $u_i^{m+1}=(1-2r)u_i^m+r\,u_{i+1}^m+r\,u_{i-1}^m$. If $r\le\frac12$ all three weights are non-negative and sum to 1, so the new value is a weighted average of old ones and can never overshoot: the scheme is stable. If $r&gt;\frac12$ the weight on $u_i$ is negative, a hot point becomes colder than its neighbours on the next step, and the error flips sign and grows every step until the numbers explode. So stability demands $\Delta t\le\frac{\Delta x^2}{2\alpha}$: halving the grid spacing forces four times as many time steps. Practical codes use <b>implicit</b> schemes (no step limit, but a linear system per step), <b>finite elements</b> (flexible meshes for complex shapes, standard in structural and thermal engineering), <b>finite volumes</b> (exact flux conservation, standard in fluid dynamics) or <b>spectral methods</b> (Fourier modes, very accurate for smooth periodic problems).</p>
<p>The same toolkit handles the other famous PDEs: the Schrödinger equation $i\hbar\psi_t=-\frac{\hbar^2}{2m}\nabla^2\psi+V\psi$ (a heat-like equation with an $i$ that turns decay into oscillation), Maxwell's equations (which combine into wave equations for light), reaction–diffusion $u_t=D\nabla^2u+f(u)$ (Turing patterns on animal coats, nerve impulses), and Navier–Stokes for fluids, nonlinear, whose smoothness in 3D is a million-dollar open problem.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: watching a rough profile smooth out</b><p>A rod of length $\pi$ with ends at 0 and $\alpha=1$ starts at $u(x,0)=\sin x+0.5\sin3x$. Find $u(x,t)$ and compare the modes at $t=0.5$.</p>
<p>The initial condition is already a sum of modes with $b_1=1$, $b_3=0.5$. With $L=\pi$, mode $n$ decays as $e^{-n^2t}$, so $u=e^{-t}\sin x+0.5e^{-9t}\sin3x$. At $t=0.5$: $e^{-0.5}=0.61$ while $e^{-4.5}=0.011$. The wiggle has shrunk to about 2% of its relative size; the rod now looks like a single smooth hump.</p></div>

<div class="ex"><b>Example 2: tuning a guitar string</b><p>A string 0.65 m long has tension 70 N and mass per length 0.44 g/m. Find the wave speed and fundamental frequency.</p>
<p>$c=\sqrt{T/\mu}=\sqrt{70/0.00044}=\sqrt{159{,}000}=399$ m/s. The fundamental mode $\sin\frac{\pi x}{L}$ oscillates at $f_1=\frac{c}{2L}=\frac{399}{1.30}=307$ Hz, close to the E above middle C (330 Hz); tightening to 80 N gives $f_1=\sqrt{80/70}\times307=328$ Hz. Harmonics sit at $2f_1,3f_1,\dots$ because the modes are $n$ half-wavelengths long.</p></div>

<div class="ex"><b>Example 3: choosing a stable time step</b><p>Simulate heat in steel ($\alpha=1.2\times10^{-5}$ m²/s) on a 0.5 mm grid with the explicit scheme. What is the largest stable time step, and how many steps to simulate 10 minutes?</p>
<p>$\Delta t\le\frac{\Delta x^2}{2\alpha}=\frac{(5\times10^{-4})^2}{2.4\times10^{-5}}=\frac{2.5\times10^{-7}}{2.4\times10^{-5}}=0.0104$ s. Ten minutes needs $600/0.0104\approx58{,}000$ steps. An implicit scheme could take steps of a second or more, which is why engineers use them for slow thermal problems.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Forgetting boundary or initial conditions.</b> Without them the PDE has infinitely many solutions; the conditions are half the problem.</p>
<p><b>Giving a wave equation only an initial shape.</b> It is second order in time, so it also needs the initial velocity.</p>
<p><b>Assuming the time step can be anything.</b> Explicit schemes for diffusion need $\alpha\Delta t/\Delta x^2\le\frac12$; violating it produces exploding, sign-flipping noise, not a slightly wrong answer.</p>
<p><b>Confusing diffusion time with distance.</b> Diffusion time grows as distance squared, not linearly.</p>
<p><b>Separating variables when the boundaries are not homogeneous.</b> Subtract the steady-state solution first (for example the straight line between two fixed end temperatures), then separate what remains.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is $u_{xx}$ proportional to "average of neighbours minus value"? Derive it from finite differences.</li>
<li>Derive the heat equation from energy conservation and Fourier's law.</li>
<li>Why does the extra time derivative in the wave equation stop it smoothing?</li>
<li>In separation of variables, why must both sides equal a constant?</li>
<li>Why does the explicit heat scheme become unstable when $r&gt;\frac12$?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Verify that $u=f(x-ct)+g(x+ct)$ solves $u_{tt}=c^2u_{xx}$.</p><details><summary>Show solution</summary><p>Chain rule: $u_t=-cf'+cg'$, $u_{tt}=c^2f''+c^2g''$; $u_{xx}=f''+g''$. So $u_{tt}=c^2u_{xx}$. Two shapes travelling at speed $c$ in opposite directions.</p></details></div>
<div class="prob"><p>A rod has $u(0)=10$ °C and $u(L)=50$ °C. What is the steady temperature profile, and what is it if instead the end at $L$ is insulated?</p><details><summary>Show solution</summary><p>Steady state means $u_{xx}=0$, a straight line: $u=10+40x/L$. With an insulated end, $u_x(L)=0$ forces slope zero, so $u=10$ everywhere.</p></details></div>
<div class="prob"><p>Classify $u_t=u_{xx}$, $u_{xx}+u_{yy}=0$, $u_{tt}=u_{xx}$, and $u_{xx}+4u_{xy}+u_{yy}=0$.</p><details><summary>Show solution</summary><p>Parabolic, elliptic, hyperbolic. The last has $b^2-4ac=16-4=12&gt;0$: hyperbolic.</p></details></div>
<div class="prob"><p>A guitar string of length 0.65 m has wave speed 400 m/s. Find its first three frequencies.</p><details><summary>Show solution</summary><p>$f_n=\frac{nc}{2L}$: 308, 615 and 923 Hz.</p></details></div>
<div class="prob"><p>For explicit finite differences with $\alpha=10^{-4}$ m²/s and $\Delta x=1$ mm, what is the largest stable time step? What if $\Delta x=0.5$ mm?</p><details><summary>Show solution</summary><p>$\Delta t\le\frac{\Delta x^2}{2\alpha}=\frac{10^{-6}}{2\times10^{-4}}=5$ ms. Halving $\Delta x$ quarters it: 1.25 ms.</p></details></div>
<div class="prob"><p>Roughly how long does heat take to diffuse through a 2 cm wall of brick ($\alpha=5\times10^{-7}$ m²/s)? Through 20 cm?</p><details><summary>Show solution</summary><p>$L^2/\alpha=4\times10^{-4}/5\times10^{-7}=800$ s ≈ 13 min. For 20 cm, 100 times longer: about 22 hours. That is why thick walls smooth out the day–night temperature cycle.</p></details></div>
<div class="prob"><p>A rod of length 1 m with $\alpha=10^{-4}$ m²/s and ends at 0 starts with temperature $\sin\pi x+\sin2\pi x$. After how long is the second mode half as large, relative to its start, as the first is?</p><details><summary>Show solution</summary><p>Ratio of modes is $e^{-\alpha\pi^2(4-1)t}=e^{-3\alpha\pi^2t}$. Set it to $\frac12$: $t=\frac{\ln2}{3\pi^2\times10^{-4}}\approx234$ s.</p></details></div>
<div class="prob"><p>Show that $u=e^{-\alpha k^2t}\sin kx$ solves the heat equation for any $k$, and say what this means physically.</p><details><summary>Show solution</summary><p>$u_t=-\alpha k^2u$ and $u_{xx}=-k^2u$, so $u_t=\alpha u_{xx}$. A sinusoidal ripple keeps its shape and shrinks at rate $\alpha k^2$: short wavelengths (large $k$) disappear fastest.</p></details></div>
</div>
''', ['d1-32', 'd1-17'])
