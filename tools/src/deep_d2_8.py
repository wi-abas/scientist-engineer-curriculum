L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-8', 'Foundation', r'''
<p>In 1583, the story goes, a young Galileo sat in Pisa cathedral watching a lamp swing on its chain. Timing it against his pulse, he noticed something odd: as the swings died down, each one still took the same time. Big swing or small, the period was the same. That property makes pendulums good clocks, and it turns out to be shared by a huge range of systems: a mass on a spring, a quartz crystal in a watch, atoms vibrating in a solid, the bonds in a molecule, the current in a radio's tuning circuit, a skyscraper swaying in the wind. They all obey the same equation, for the same reason: almost <em>anything</em> pushed slightly away from a stable equilibrium is pulled back by a force proportional to how far it moved. The result is <b>simple harmonic motion</b>, the most important vibration in physics.</p>

<h2>Core ideas</h2>

<h3>1. The equation and its solution</h3>
<p>A mass $m$ on a spring of stiffness $k$ feels $F=-kx$: pull it out and it's pulled back; push it in and it's pushed out, always toward equilibrium and in proportion to the displacement. Newton's second law gives $m\ddot x=-kx$, or</p>
$$\ddot x=-\omega_0^2x,\qquad\omega_0=\sqrt{\frac km}.$$
<p>We need a function whose second derivative is minus a constant times itself. Sine and cosine do exactly that: $\frac{d^2}{dt^2}\cos\omega_0t=-\omega_0^2\cos\omega_0t$. So the motion is</p>
$$x(t)=A\cos(\omega_0t+\phi),$$
<p>with amplitude $A$ and phase $\phi$ fixed by how it starts. The period is $T=\frac{2\pi}{\omega_0}=2\pi\sqrt{\frac mk}$, and the frequency $f=\frac1T$.</p>
<p><b>Why the period doesn't depend on amplitude.</b> Pull the mass twice as far and the restoring force doubles, so it accelerates twice as hard and covers the doubled distance in the same time. That proportionality is exactly the linear force law, and it is what Galileo noticed. <b>Why $\sqrt{k/m}$:</b> a stiffer spring pulls harder, giving faster oscillation; a heavier mass responds more sluggishly, giving slower oscillation.</p>

<h3>2. Energy sloshing back and forth</h3>
<p>The total energy $E=\frac12mv^2+\frac12kx^2$ stays constant. At the extremes, $x=\pm A$, the mass is momentarily at rest and all the energy is in the spring: $E=\frac12kA^2$. Passing through the centre, the spring is relaxed and all the energy is kinetic, so the speed is greatest: $v_{\max}=A\omega_0$. The acceleration is greatest at the extremes, $a_{\max}=A\omega_0^2$, where the spring is most stretched. Energy flows back and forth between kinetic and potential twice per cycle.</p>

<h3>3. Why it's everywhere</h3>
<p>Take <em>any</em> smooth potential energy $U(x)$ with a minimum at $x_0$, and expand it as a Taylor series near the minimum:</p>
$$U(x)\approx U(x_0)+U'(x_0)(x-x_0)+\tfrac12U''(x_0)(x-x_0)^2+\cdots$$
<p>At a minimum $U'(x_0)=0$, so the linear term vanishes. For small displacements the quadratic term dominates, and that is exactly a spring's energy $\frac12kx^2$ with effective stiffness $k=U''(x_0)$. So <b>every stable equilibrium, for small enough disturbances, is a harmonic oscillator.</b> This is why molecules vibrate at definite frequencies (infrared spectroscopy measures them to identify chemical bonds), why sound travels through crystals as lattice vibrations, and why the quantum harmonic oscillator is one of the first problems every physicist solves.</p>

<h3>4. The pendulum</h3>
<p>A pendulum of length $\ell$ at angle $\theta$ feels a restoring force $-mg\sin\theta$ along its arc. That's not exactly proportional to the displacement $\ell\theta$, but for small angles $\sin\theta\approx\theta$ (in radians), which gives $\ddot\theta=-\frac g\ell\theta$: simple harmonic motion with</p>
$$T=2\pi\sqrt{\frac\ell g}.$$
<p>The mass cancels (heavier bobs feel more gravity but are equally harder to accelerate). A pendulum about 1 m long ticks once per second each way. At large amplitudes $\sin\theta&lt;\theta$, the restoring force is a little weaker than the linear law, and the period grows: about 4% longer at $45^\circ$. Galileo's observation holds only for small swings, which is why precision pendulum clocks keep the swing small.</p>
<!--fig-->

<h3>5. Damping: oscillations die away</h3>
<p>Real oscillators lose energy to friction and air resistance. A force proportional to velocity, $-c\dot x$, gives</p>
$$\ddot x+2\zeta\omega_0\dot x+\omega_0^2x=0,$$
<p>where the <b>damping ratio</b> $\zeta=\frac c{2\sqrt{mk}}$ measures damping against the system's natural stiffness. Solving with $x=e^{rt}$ (as in the ODE lesson) gives three regimes. For $\zeta&lt;1$ (<b>underdamped</b>), it oscillates while the amplitude decays exponentially. For $\zeta=1$ (<b>critically damped</b>), it returns to rest as fast as possible without overshooting: what car shock absorbers and measuring instruments aim for. For $\zeta&gt;1$ (<b>overdamped</b>), it creeps back slowly, like a door closer.</p>
<p>The <b>quality factor</b> $Q\approx\frac1{2\zeta}$ counts roughly how many radians of oscillation the system makes before its energy has fallen by a factor of $e$. A car suspension has $Q$ around 1; a guitar string, hundreds; a quartz watch crystal, $10^4$ to $10^5$, which is why it keeps such good time.</p>
<div class="viz" data-viz="oscillator"></div>

<h3>6. Driving and resonance</h3>
<p>Now push the oscillator periodically, with force $F_0\cos\omega t$. After the initial transients die out, it oscillates at the <em>driving</em> frequency $\omega$, with an amplitude that depends on how close $\omega$ is to $\omega_0$. Far below $\omega_0$, it just follows the force. Far above, it can't keep up and barely moves. Near $\omega_0$, each push arrives at just the right moment to add energy, like pushing a child on a swing, and the amplitude builds up until damping removes energy as fast as the driving adds it. At resonance the amplitude is about $Q$ times what the same force would produce if applied steadily. A high-$Q$ system responds hugely but only in a narrow band of frequencies (of width about $\frac{\omega_0}Q$).</p>
<!--fig-->
<p>Resonance is used deliberately in radio tuners, MRI machines, musical instruments and atomic clocks. It is avoided carefully in bridges, aircraft wings, engine mounts and buildings near earthquake faults, where a structure's natural frequency matching a periodic force can be catastrophic.</p>

<h3>7. Coupled oscillators and normal modes</h3>
<p>Join two identical pendulums with a weak spring. Start one swinging and its motion gradually passes to the other, then back again. The underlying simplicity: there are two <b>normal modes</b>, special patterns in which everything oscillates at a single frequency. In one mode they swing together (the spring is never stretched, so the frequency is the plain pendulum's). In the other they swing opposite (the spring adds stiffness, so the frequency is higher). Any motion is a mix of the two, and the slow energy exchange is the beat between their slightly different frequencies. Finding normal modes is an eigenvalue problem: the eigenvectors are the mode shapes and the eigenvalues give the frequencies squared. The same mathematics describes the vibrations of molecules, sound in crystals and the modes of a bridge.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a mass on a spring</b><p>A 0.5 kg mass on a spring with $k=200$ N/m is pulled 4 cm and released. Find the period, maximum speed and maximum acceleration.</p>
<p>$\omega_0=\sqrt{\frac{200}{0.5}}=20$ rad/s, so $T=\frac{2\pi}{20}=0.314$ s. $v_{\max}=A\omega_0=0.04\times20=0.8$ m/s. $a_{\max}=A\omega_0^2=0.04\times400=16$ m/s², about $1.6g$.</p></div>

<div class="ex"><b>Example 2: a vibrating molecule</b><p>A chemical bond behaves like a spring with $k=500$ N/m between atoms with reduced mass $1.6\times10^{-27}$ kg. Find its vibration frequency.</p>
<p>$f=\frac1{2\pi}\sqrt{\frac k\mu}=\frac1{2\pi}\sqrt{3.1\times10^{29}}=8.9\times10^{13}$ Hz. Light at that frequency has a wavelength of about 3.4 µm, in the infrared, which is why molecules absorb infrared light at characteristic wavelengths.</p></div>

<div class="ex"><b>Example 3: reading Q from a decay</b><p>An oscillator's amplitude halves every 10 cycles. Estimate its Q.</p>
<p>The amplitude decays as $e^{-\zeta\omega_0t}$. Over $n$ cycles, $\omega_0t=2\pi n$, so the factor is $e^{-2\pi n\zeta}=e^{-\pi n/Q}$. Setting $e^{-10\pi/Q}=0.5$: $Q=\frac{10\pi}{\ln2}\approx45$.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Using degrees in $\sin\theta\approx\theta$.</b> The small-angle approximation needs radians.</p>
<p><b>Confusing $\omega$ and $f$.</b> $\omega=2\pi f$; $T=\frac1f=\frac{2\pi}\omega$.</p>
<p><b>Thinking the period depends on amplitude</b> for a linear spring. It doesn't; for a pendulum, only at large angles.</p>
<p><b>Expecting maximum speed and maximum acceleration together.</b> Speed peaks at the centre, acceleration at the extremes.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does doubling the amplitude not change the period?</li>
<li>Use a Taylor expansion to explain why small oscillations about any minimum are harmonic.</li>
<li>What do the three damping regimes look like, and which is used in a car suspension?</li>
<li>Why does a high-Q system respond strongly only in a narrow frequency band?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How long must a pendulum be to have a 2 s period?</p><details><summary>Show solution</summary><p>$\ell=g\left(\frac T{2\pi}\right)^2=0.994$ m.</p></details></div>
<div class="prob"><p>If you double the mass on a spring, what happens to the period?</p><details><summary>Show solution</summary><p>It is multiplied by $\sqrt2$.</p></details></div>
<div class="prob"><p>An oscillator's amplitude halves every 10 cycles. Roughly what is its Q?</p><details><summary>Show solution</summary><p>$Q=\frac{10\pi}{\ln2}\approx45$.</p></details></div>
<div class="prob"><p>A bond acts like a spring with $k=500$ N/m and reduced mass $1.6\times10^{-27}$ kg. Vibration frequency?</p><details><summary>Show solution</summary><p>$f=\frac1{2\pi}\sqrt{k/\mu}=8.9\times10^{13}$ Hz, in the infrared.</p></details></div>
<div class="prob"><p>A pendulum clock keeps perfect time on Earth. Taken to the Moon ($g=1.62$ m/s²), how does it run?</p><details><summary>Show solution</summary><p>$T\propto\frac1{\sqrt g}$: the period is $\sqrt{9.81/1.62}=2.46$ times longer, so the clock runs 2.46 times slow.</p></details></div>
<div class="prob"><p>A 1200 kg car sinks 3 cm when a 80 kg driver gets in. Estimate the bouncing frequency of the loaded car (treat it as one spring).</p><details><summary>Show solution</summary><p>$k=\frac{80\times9.81}{0.03}=26{,}200$ N/m. $f=\frac1{2\pi}\sqrt{\frac{26{,}200}{1280}}=0.72$ Hz.</p></details></div>
<div class="prob"><p>For an oscillator with $m=1$ kg, $k=100$ N/m, what damping constant $c$ gives critical damping?</p><details><summary>Show solution</summary><p>$\zeta=1$: $c=2\sqrt{mk}=20$ N·s/m.</p></details></div>
<div class="prob"><p>A mass on a spring has amplitude 5 cm and total energy 0.5 J. What is $k$? What is the kinetic energy when $x=3$ cm?</p><details><summary>Show solution</summary><p>$\frac12k(0.05)^2=0.5$, $k=400$ N/m. At $x=0.03$: $U=\frac12(400)(0.0009)=0.18$ J, so $KE=0.32$ J.</p></details></div>
</div>
''', ['d2-3', 'd1-32'])
