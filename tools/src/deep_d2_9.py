L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-9', 'Core', r'''
<p>Drop a pebble in a pond and a ripple spreads out to the bank. Water reaches the bank, but not the water from where the pebble landed: each bit of water just bobs up and down in place, passing the disturbance to its neighbour. What travels is a pattern carrying energy, not the material. That is a <b>wave</b>. Sound is a wave of pressure in air; an earthquake sends waves through rock; a guitar string carries waves that reflect back and forth from its ends. One equation describes them all, and a handful of ideas (superposition, interference, standing waves, the Doppler shift, reflection at boundaries) explain why a guitar plays only certain notes, why noise-cancelling headphones work, how ultrasound images a baby, and how a police radar measures your speed.</p>

<h2>Core ideas</h2>

<h3>1. Describing a travelling wave</h3>
<p>A sinusoidal wave moving in the $+x$ direction is $y(x,t)=A\sin(kx-\omega t)$. Freeze time and you see a sine curve in space, repeating every <b>wavelength</b> $\lambda$, so the <b>wavenumber</b> is $k=\frac{2\pi}\lambda$. Watch one point and it oscillates in time with angular frequency $\omega=2\pi f$. A crest is where $kx-\omega t$ is constant, so it moves at the <b>wave speed</b></p>
$$v=\frac\omega k=f\lambda.$$
<p>In one period the wave moves forward one wavelength: that's all $v=f\lambda$ says. In <b>transverse</b> waves (a string, light), the medium moves perpendicular to the direction of travel. In <b>longitudinal</b> waves (sound), it moves back and forth along it, in compressions and rarefactions.</p>

<h3>2. Why waves travel at a definite speed</h3>
<p>Look at a small piece of a string under tension $T$, with mass per length $\mu$. Where the string is curved, the tension pulls on its two ends in slightly different directions, leaving a net sideways force proportional to the curvature $\frac{\partial^2y}{\partial x^2}$. Newton's second law for the piece then gives the <b>wave equation</b>:</p>
$$\frac{\partial^2y}{\partial t^2}=v^2\frac{\partial^2y}{\partial x^2},\qquad v=\sqrt{\frac T\mu}.$$
<p>Every wave has this form: acceleration proportional to curvature. The speed is always a square root of (restoring stiffness) over (inertia). For sound, the stiffness is the medium's resistance to compression, the bulk modulus $B$, and the inertia is the density: $v=\sqrt{B/\rho}$. That gives about 343 m/s in air, 1480 m/s in water and around 5000 m/s in steel. Solids and liquids are far stiffer than gases, which more than makes up for being denser.</p>

<h3>3. Superposition and interference</h3>
<p>The wave equation is linear: if two waves each solve it, so does their sum. So when waves meet, they simply add, then pass through each other unchanged. Where two waves arrive in step (crest on crest), they add to a bigger wave: <b>constructive interference</b>. Where they arrive half a wavelength out of step (crest on trough), they cancel: <b>destructive interference</b>. Noise-cancelling headphones record the incoming noise and play the inverted signal, so the two cancel at your ear.</p>
<p>Two notes of slightly different frequencies $f_1$ and $f_2$ drift in and out of step, so the combined loudness rises and falls at the <b>beat frequency</b> $|f_1-f_2|$. Musicians tune by adjusting until the beats slow down and vanish.</p>
<!--fig-->

<h3>4. Standing waves: why a string plays only certain notes</h3>
<p>A wave on a guitar string reflects off the fixed ends and travels back. The forward and reflected waves superpose into a <b>standing wave</b>: a pattern that oscillates in place, with points that never move (<b>nodes</b>) between points of maximum motion (<b>antinodes</b>). Since both ends are fixed, they must be nodes, so a whole number of half-wavelengths must fit on the string: $L=n\frac\lambda2$. So only certain wavelengths, and therefore frequencies, are allowed:</p>
$$\lambda_n=\frac{2L}n,\qquad f_n=\frac{nv}{2L},\qquad n=1,2,3,\ldots$$
<p>The lowest, $f_1$, is the <b>fundamental</b>, and the others are its <b>harmonics</b>, whole-number multiples. Shorten the string (press a fret), tighten it or use a lighter string and the pitch rises. Pipes work the same way with pressure nodes and antinodes. Explore the first few modes:</p>
<div class="viz" data-viz="standing"></div>
<p>This idea, that <b>boundary conditions allow only certain wavelengths</b>, reaches far beyond music. In quantum mechanics, an electron confined in an atom behaves as a wave, and the same reasoning allows only certain energies. That is why atoms have discrete energy levels.</p>

<h3>5. Sound, loudness and pitch</h3>
<p>Sound waves carry energy; the <b>intensity</b> $I$ is the power per unit area (W/m²). The ear responds to an astonishing range, from $10^{-12}$ W/m² (the threshold of hearing) to about 1 W/m² (painful), a factor of a trillion. To handle that range we use a logarithmic scale, the <b>decibel</b>:</p>
$$\beta=10\log_{10}\frac I{I_0},\qquad I_0=10^{-12}\text{ W/m}^2.$$
<p>Every +10 dB is 10 times the intensity; +3 dB is double. Our perception is roughly logarithmic too: +10 dB sounds about "twice as loud". Pitch is frequency (humans hear about 20 Hz to 20 kHz). Timbre, what makes a violin sound different from a flute at the same pitch, comes from the different mix of harmonics.</p>

<h3>6. The Doppler effect</h3>
<p>When a source moves toward you, each wave crest is emitted a little closer than the last, so crests arrive bunched together: higher frequency. Moving away, they are spread out: lower. If you move toward the source, you meet crests more often. Together:</p>
$$f'=f\,\frac{v+v_o}{v-v_s},$$
<p>with $v$ the wave speed, $v_o$ the observer's speed toward the source and $v_s$ the source's speed toward the observer. That's the rising then falling pitch of a passing siren. Doppler ultrasound measures blood flow speed from the frequency shift of echoes off moving blood cells; radar guns measure car speeds; and the same effect with light, the redshift of distant galaxies, revealed that the universe is expanding.</p>
<!--fig-->

<h3>7. Reflection and impedance: how ultrasound sees inside</h3>
<p>When a wave reaches a boundary between two materials, part passes through and part reflects. How much reflects depends on the mismatch in <b>acoustic impedance</b> $Z=\rho v$ (density × speed). The fraction of intensity reflected is</p>
$$R=\left(\frac{Z_2-Z_1}{Z_2+Z_1}\right)^2.$$
<p>Similar materials reflect little; very different ones reflect almost everything. Ultrasound imaging sends short pulses into the body and times the echoes from boundaries between tissues; knowing the speed of sound, each echo's delay gives its depth. Air and skin differ in impedance by a factor of about 3500, so almost all the sound would bounce off the skin. That's why a gel is spread on first: it removes the air gap.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a guitar string</b><p>A 0.65 m guitar string has fundamental 196 Hz (the note G). Find the wave speed and the third harmonic.</p>
<p>$v=2Lf_1=2\times0.65\times196=255$ m/s. Third harmonic $3\times196=588$ Hz. To raise the fundamental by an octave (double it), press a fret at the halfway point, halving $L$.</p></div>

<div class="ex"><b>Example 2: a passing ambulance</b><p>A siren at 700 Hz approaches at 25 m/s, then moves away at the same speed. What pitches do you hear?</p>
<p>Approaching: $700\times\frac{343}{343-25}=755$ Hz. Receding: $700\times\frac{343}{343+25}=652$ Hz. The pitch drops by about 100 Hz as it passes, more than a musical tone.</p></div>

<div class="ex"><b>Example 3: decibels</b><p>A single machine makes 80 dB. What do ten identical machines make together?</p>
<p>Intensities add: ten times the intensity is $+10\log_{10}10=+10$ dB, so 90 dB. Ten machines sound only about twice as loud as one.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking the medium travels with the wave.</b> Only the disturbance and its energy move.</p>
<p><b>Adding decibels directly.</b> Two 80 dB sources make 83 dB, not 160 dB: convert to intensities first.</p>
<p><b>Thinking frequency changes at a boundary.</b> When a wave enters a new medium, its speed and wavelength change but its frequency stays the same.</p>
<p><b>Getting Doppler signs wrong.</b> Check the answer: approaching must raise the pitch.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a wave's speed depend on stiffness over inertia?</li>
<li>Explain why a string with fixed ends allows only certain frequencies.</li>
<li>Why does the Doppler shift raise the pitch of an approaching source?</li>
<li>Why is gel needed for ultrasound?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What is the wavelength of a 440 Hz tone in air?</p><details><summary>Show solution</summary><p>$\frac{343}{440}=0.78$ m.</p></details></div>
<div class="prob"><p>A 0.65 m string has fundamental 196 Hz. Wave speed? Third harmonic?</p><details><summary>Show solution</summary><p>$v=255$ m/s; 588 Hz.</p></details></div>
<div class="prob"><p>How many times more intense is 90 dB than 60 dB?</p><details><summary>Show solution</summary><p>$10^3=1000$ times.</p></details></div>
<div class="prob"><p>An ambulance siren at 700 Hz approaches at 25 m/s. What frequency do you hear?</p><details><summary>Show solution</summary><p>$700\times\frac{343}{318}=755$ Hz.</p></details></div>
<div class="prob"><p>Two tuning forks sound 440 and 444 Hz. What is the beat frequency?</p><details><summary>Show solution</summary><p>4 Hz.</p></details></div>
<div class="prob"><p>By what factor must you increase a string's tension to raise its pitch by an octave?</p><details><summary>Show solution</summary><p>$f\propto v\propto\sqrt T$: doubling $f$ needs 4 times the tension.</p></details></div>
<div class="prob"><p>An ultrasound echo returns 65 µs after the pulse. Sound travels at 1540 m/s in tissue. How deep is the boundary?</p><details><summary>Show solution</summary><p>The pulse goes there and back: depth $=\frac{1540\times65\times10^{-6}}2=5.0$ cm.</p></details></div>
<div class="prob"><p>What fraction of sound intensity reflects at a boundary between water ($Z=1.48\times10^6$) and air ($Z=415$, in kg/(m²·s))?</p><details><summary>Show solution</summary><p>$\left(\frac{1.48\times10^6-415}{1.48\times10^6+415}\right)^2\approx0.9989$: 99.9% reflects. That's why you hear little underwater of what is said above it.</p></details></div>
</div>
''', ['d2-8', 'd1-33'])
