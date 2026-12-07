import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d2-8', 'Foundation', r'''
<p>Anything pulled back toward equilibrium by a force proportional to its displacement oscillates sinusoidally. That covers pendulums, springs, atoms in crystals, molecular vibrations, LC circuits, MEMS sensors, building sways and, approximately, almost any system near a stable equilibrium.</p>
<h2>Core ideas</h2>
<h3>Simple harmonic motion</h3>
<p>$F=-kx$ gives $m\ddot x=-kx$, i.e. $\ddot x+\omega_0^2x=0$ with $\omega_0=\sqrt{k/m}$. Solution: $x(t)=A\cos(\omega_0t+\phi)$. Period $T=2\pi\sqrt{m/k}$, independent of amplitude (isochronism).</p>
<p>Energy sloshes between kinetic and potential: $E=\frac12kA^2$ constant. Speed is greatest at the centre, zero at the extremes.</p>
<h3>Why it's everywhere</h3>
<p>Expand any potential around a minimum: $U(x)\approx U(x_0)+\frac12U''(x_0)(x-x_0)^2$. The linear term vanishes at a minimum, so small oscillations always feel an effective spring with $k=U''(x_0)$. That's why SHM describes vibrating molecules (infrared spectroscopy measures these frequencies) and why quantum mechanics spends so much time on the harmonic oscillator.</p>
<h3>Pendulum</h3>
<p>For small angles, $\sin\theta\approx\theta$, so $\ddot\theta+\frac{g}{\ell}\theta=0$ and $T=2\pi\sqrt{\ell/g}$. At large amplitudes the period grows (about 7% longer at 45°).</p>
<h3>Damping and driving</h3>
<p>Add friction ∝ velocity: $\ddot x+2\zeta\omega_0\dot x+\omega_0^2x=\frac{F}{m}\cos\omega t$. The damping ratio $\zeta$ sets the character: $\zeta&lt;1$ decays while oscillating, $\zeta=1$ returns fastest without overshoot, $\zeta&gt;1$ creeps back. Driven near $\omega_0$ with light damping, the amplitude grows large: <b>resonance</b>. The quality factor $Q\approx\frac{1}{2\zeta}$ measures sharpness: a quartz watch crystal has $Q\sim10^4$–$10^5$.</p>
<div class="viz" data-viz="oscillator"></div>
<h3>Coupled oscillators and normal modes</h3>
<p>Two pendulums joined by a spring have two <b>normal modes</b>: swinging together, and swinging opposite. Any motion is a mix. Finding normal modes is an eigenvalue problem, and the same maths describes molecular vibrations, phonons in solids and the modes of a bridge.</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A 0.5 kg mass on a spring ($k=200$ N/m) is pulled 4 cm and released. Period, max speed, max acceleration?</p>
<p>$\omega_0=20$ rad/s, $T=0.314$ s. $v_{max}=A\omega_0=0.8$ m/s. $a_{max}=A\omega_0^2=16$ m/s².</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How long must a pendulum be to have a 2 s period?</p><details><summary>Show solution</summary><p>$\ell=g(T/2\pi)^2=0.994$ m.</p></details></div>
<div class="prob"><p>If you double the mass on a spring, what happens to the period?</p><details><summary>Show solution</summary><p>Multiplied by $\sqrt2$.</p></details></div>
<div class="prob"><p>An oscillator's amplitude halves every 10 cycles. Roughly what's its Q?</p><details><summary>Show solution</summary><p>Amplitude decays as $e^{-\pi n/Q}$ over $n$ cycles: $e^{-10\pi/Q}=0.5\Rightarrow Q=10\pi/\ln2\approx45$.</p></details></div>
<div class="prob"><p>A molecule's bond acts like a spring with $k=500$ N/m and reduced mass $1.6\times10^{-27}$ kg. Vibration frequency?</p><details><summary>Show solution</summary><p>$f=\frac{1}{2\pi}\sqrt{k/\mu}=8.9\times10^{13}$ Hz, in the infrared.</p></details></div>
</div>
''', ['d2-3', 'd1-32'])

add('d2-9', 'Core', r'''
<p>A wave carries energy and information without carrying matter: ripples, sound, seismic waves, vibrations in a guitar string. Acoustics is the physics of sound, important for ultrasound imaging, sonar, noise control and audio engineering.</p>
<h2>Core ideas</h2>
<h3>Describing waves</h3>
<p>A travelling sinusoidal wave: $y(x,t)=A\sin(kx-\omega t)$, with wavenumber $k=2\pi/\lambda$ and angular frequency $\omega=2\pi f$. Wave speed $v=f\lambda=\omega/k$. Transverse waves (string, light) oscillate perpendicular to travel; longitudinal waves (sound) oscillate along it.</p>
<p>All of them obey the wave equation $\frac{\partial^2y}{\partial t^2}=v^2\frac{\partial^2y}{\partial x^2}$. Speed depends on the medium: $v=\sqrt{T/\mu}$ on a string, $v=\sqrt{B/\rho}$ for sound (bulk modulus over density): ~343 m/s in air, ~1480 m/s in water, ~5000 m/s in steel.</p>
<h3>Superposition and interference</h3>
<p>Waves add. In phase: constructive (louder); half a wavelength out: destructive (quieter). Noise-cancelling headphones play the inverted sound. Two slightly different frequencies make <b>beats</b> at the difference frequency, used to tune instruments.</p>
<h3>Standing waves</h3>
<p>Waves reflecting between fixed ends interfere to form standing waves with fixed nodes. Only certain wavelengths fit: $\lambda_n=2L/n$, giving harmonics $f_n=nv/2L$. This quantisation by boundary conditions is the same idea that quantises electron energies in atoms.</p>
<div class="viz" data-viz="standing"></div>
<h3>Sound</h3>
<p>Sound is a pressure wave. Intensity $I$ (W/m²) is measured in decibels: $\beta=10\log_{10}(I/I_0)$, $I_0=10^{-12}$ W/m². Every +10 dB is 10× the intensity; the ear perceives roughly +10 dB as "twice as loud". Pitch is frequency (humans hear ~20 Hz–20 kHz); timbre comes from the mix of harmonics.</p>
<h3>Doppler effect</h3>
<p>A moving source or observer shifts the frequency: $f'=f\frac{v+v_o}{v-v_s}$ (signs for approaching). Used in Doppler ultrasound (blood flow), radar speed guns, and measuring the expansion of the universe (with light).</p>
<h3>Reflection, impedance and ultrasound</h3>
<p>At a boundary between media, part of a wave reflects. The reflected fraction depends on the mismatch in <b>acoustic impedance</b> $Z=\rho v$: $R=\left(\frac{Z_2-Z_1}{Z_2+Z_1}\right)^2$. Ultrasound imaging times echoes from tissue boundaries; gel removes the air gap (air–skin mismatch would reflect almost everything).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 440 Hz tone in air: wavelength?</p><details><summary>Show solution</summary><p>$343/440=0.78$ m.</p></details></div>
<div class="prob"><p>A 0.65 m guitar string has fundamental 196 Hz. Wave speed? Frequency of the third harmonic?</p><details><summary>Show solution</summary><p>$v=2Lf=255$ m/s. $588$ Hz.</p></details></div>
<div class="prob"><p>How many times more intense is 90 dB than 60 dB?</p><details><summary>Show solution</summary><p>$10^3=1000$ times.</p></details></div>
<div class="prob"><p>An ambulance siren at 700 Hz approaches at 25 m/s. What frequency do you hear?</p><details><summary>Show solution</summary><p>$700\times\frac{343}{343-25}=755$ Hz.</p></details></div>
<div class="prob"><p>Two tuning forks, 440 and 444 Hz. Beat frequency?</p><details><summary>Show solution</summary><p>4 Hz.</p></details></div>
</div>
''', ['d2-8', 'd1-33'])

add('d2-10', 'Core', r'''
<p>Fluids (liquids and gases) flow, and their behaviour governs blood circulation, aircraft lift, pipelines, weather, drug delivery, microfluidic lab-on-a-chip devices and cooling systems.</p>
<h2>Core ideas</h2>
<h3>Fluid statics</h3>
<p>Pressure is force per area, $P=F/A$, and acts equally in all directions. In a fluid at rest, pressure grows with depth: $P=P_0+\rho gh$ (every 10 m of water adds about 1 atm). <b>Pascal's principle:</b> pressure applied to an enclosed fluid transmits everywhere, which is how hydraulic jacks multiply force. <b>Archimedes:</b> the buoyant force equals the weight of fluid displaced.</p>
<h3>Continuity</h3>
<p>For incompressible flow, what goes in must come out: $A_1v_1=A_2v_2$. Narrow a pipe and the fluid speeds up (thumb over a hose).</p>
<h3>Bernoulli's equation</h3>
<p>Along a streamline in steady, incompressible, frictionless flow:</p>
$$P+\tfrac12\rho v^2+\rho gh=\text{constant}$$
<p>It's energy conservation per unit volume: where flow is faster, pressure is lower. Applications: Venturi flowmeters, carburettors, pitot tubes measuring airspeed. (Airplane lift is better explained by the wing deflecting air downward; Bernoulli describes the pressure field consistently with that.)</p>
<h3>Viscosity and the Reynolds number</h3>
<p>Viscosity $\mu$ is internal friction. In a pipe with viscous laminar flow, <b>Poiseuille's law</b>: $Q=\frac{\pi r^4\Delta P}{8\mu L}$. The $r^4$ is dramatic: narrowing an artery by 20% cuts flow by ~60% at the same pressure.</p>
<p>The <b>Reynolds number</b> $Re=\frac{\rho vL}{\mu}$ compares inertia to viscosity. Low $Re$ (≪ 1): smooth, reversible, viscosity-dominated flow, the world of bacteria and microfluidics, where coasting is impossible. High $Re$ (above ~2000–4000 in pipes): turbulence, with chaotic eddies and much more drag and mixing.</p>
<h3>Navier–Stokes</h3>
<p>The full equations: $\rho\left(\frac{\partial\mathbf v}{\partial t}+\mathbf v\cdot\nabla\mathbf v\right)=-\nabla P+\mu\nabla^2\mathbf v+\mathbf f$, with $\nabla\cdot\mathbf v=0$ for incompressible flow. Newton's second law for a fluid parcel. The nonlinear term $\mathbf v\cdot\nabla\mathbf v$ causes turbulence. Computational fluid dynamics (CFD) solves them numerically for engineering design.</p>
<h3>Drag</h3>
<p>At high $Re$: $F_D=\frac12\rho C_DAv^2$. At low $Re$, Stokes' law for a sphere: $F=6\pi\mu rv$, used to find terminal velocities of sedimenting cells and particles (centrifugation).</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Water flows at 2 m/s through a 4 cm pipe that narrows to 2 cm. Speed and pressure drop in the narrow section?</p>
<p>Area falls 4×, so $v_2=8$ m/s. $\Delta P=\frac12\rho(v_2^2-v_1^2)=\frac12(1000)(64-4)=30$ kPa.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Pressure at 30 m depth in seawater ($\rho=1025$)?</p><details><summary>Show solution</summary><p>$101+1025\times9.81\times30/1000\approx403$ kPa ≈ 4 atm.</p></details></div>
<div class="prob"><p>Reynolds number for a bacterium (1 µm, 30 µm/s) in water ($\mu=10^{-3}$ Pa·s)?</p><details><summary>Show solution</summary><p>$\frac{1000\times3\times10^{-5}\times10^{-6}}{10^{-3}}=3\times10^{-5}$. Deeply viscous.</p></details></div>
<div class="prob"><p>An ice cube (ρ = 917) floats in water. What fraction is submerged?</p><details><summary>Show solution</summary><p>917/1000 = 91.7%.</p></details></div>
<div class="prob"><p>By what factor does flow change if a vessel's radius drops by half (same pressure difference)?</p><details><summary>Show solution</summary><p>$(1/2)^4=1/16$.</p></details></div>
</div>
''', ['d2-4', 'd1-17'])
