L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-7', 'Core', r'''
<p>Why doesn't the Moon fall down? In a sense it does: it falls toward the Earth all the time. But it is also moving sideways at about 1 km/s, so fast that by the time it has fallen a little, the Earth's curved surface has curved away beneath it. It keeps falling and keeps missing. Newton realised that the force pulling an apple from a tree is the same force holding the Moon in its orbit, weakened by distance. With one law of gravity plus his laws of motion, he explained the patterns Kepler had found in the planets' orbits decades earlier. The same physics tells us the mass of the Sun, why astronauts float, why the tides come twice a day, and how much fuel it takes to reach Mars.</p>

<h2>Core ideas</h2>

<h3>1. Newton's law of gravitation</h3>
<p>Every mass attracts every other mass with a force proportional to both masses and inversely proportional to the square of the distance between them: $F=\frac{GMm}{r^2}$, with $G=6.674\times10^{-11}$ N·m²/kg².</p>
<p><b>Why inverse square?</b> Picture the gravitational influence of a mass spreading out evenly in all directions. At distance $r$ it is spread over a sphere of area $4\pi r^2$, so its strength per unit area falls as $\frac1{r^2}$. (The same geometry gives the inverse-square law for light, sound and electric charge.) $G$ is tiny: two 1 kg masses 1 m apart attract with less than a ten-billionth of a newton. Gravity matters only because planets and stars are enormous.</p>
<p>A remarkable fact, proved by Newton with calculus: a spherically symmetric body attracts outside objects exactly as if all its mass were at its centre. So at Earth's surface, $g=\frac{GM_E}{R_E^2}\approx9.81$ m/s². Two times further from the centre, $g$ is four times weaker. The gravitational potential energy is $U=-\frac{GMm}r$: zero far away, negative when close, so a bound object needs energy added to escape.</p>

<h3>2. Circular orbits: falling and missing</h3>
<p>For a circular orbit, gravity supplies exactly the centripetal force needed:</p>
$$\frac{GMm}{r^2}=\frac{mv^2}r\quad\Rightarrow\quad v=\sqrt{\frac{GM}r}.$$
<p>The satellite's own mass cancels: a space station and a spanner dropped by an astronaut follow the same orbit. Just above the atmosphere, this gives about 7.8 km/s and a lap every 90 minutes. Farther out, orbits are slower.</p>
<p><b>Why astronauts float.</b> Gravity on the International Space Station, 400 km up, is still about 90% as strong as on the ground. Astronauts float because they and their station are falling together, in continuous free fall, so nothing presses on anything. That is "weightlessness": not absence of gravity, but absence of support.</p>
<p><b>Escape speed.</b> To leave for good, kinetic energy must at least cancel the negative potential energy: $\frac12mv^2=\frac{GMm}r$, so $v_{\text{esc}}=\sqrt{\frac{2GM}r}=\sqrt2\,v_{\text{circ}}$. From Earth's surface, 11.2 km/s.</p>
<div class="viz" data-viz="orbit"></div>

<h3>3. Kepler's three laws, explained</h3>
<p>Kepler found three rules by fitting years of careful observations of Mars. Newton's mechanics explains each one.</p>
<ul>
<li><b>Orbits are ellipses with the Sun at one focus.</b> Solving the equation of motion for an inverse-square force gives conic sections: ellipses for bound orbits, parabolas and hyperbolas for objects that escape. (An inverse-cube force would not give closed orbits at all.)</li>
<li><b>A line from the Sun to a planet sweeps out equal areas in equal times.</b> Gravity points straight at the Sun, so it exerts no torque about the Sun, and the planet's angular momentum is conserved. The area swept per second turns out to be $\frac{L}{2m}$: constant. So a planet moves fastest when nearest the Sun and slowest when farthest.</li>
<li><b>The square of the period is proportional to the cube of the orbit's size:</b> $T^2=\frac{4\pi^2}{GM}a^3$, with $a$ the semi-major axis (half the long axis of the ellipse). For a circle this follows directly: $T=\frac{2\pi r}v$, and substituting $v=\sqrt{GM/r}$ gives $T^2=\frac{4\pi^2r^3}{GM}$.</li>
</ul>
<p>The third law is how we <b>weigh things in the sky</b>. Measure the size and period of any orbit and you know the mass of the body at the centre. That is how we know the mass of the Sun, of stars that host exoplanets, and of the black hole at the centre of our galaxy, about 4 million solar masses, found by tracking stars orbiting an invisible object.</p>
<!--fig-->

<h3>4. Orbital energy: bound or free</h3>
<p>The energy per unit mass of an orbiting body is</p>
$$\varepsilon=\frac{v^2}2-\frac{GM}r=-\frac{GM}{2a}.$$
<p>Negative energy means bound: an ellipse. Zero: just escaping, a parabola. Positive: a hyperbolic flyby that never returns, like a comet from outside the Solar System. Rearranged, this gives the <b>vis-viva equation</b>, the speed anywhere on an orbit: $v^2=GM\left(\frac2r-\frac1a\right)$. Mission planners use it constantly. To go from a low orbit to a higher one, the cheapest route is a <b>Hohmann transfer</b>: a burn that stretches the orbit into an ellipse reaching the target height, then a second burn there to circularise. Strangely, to catch up with something ahead of you in the same orbit, you slow down: you drop to a lower, faster orbit.</p>

<h3>5. Tides and beyond Newton</h3>
<p>The Moon pulls harder on the side of the Earth facing it than on the centre, and harder on the centre than on the far side. Relative to the centre, the near ocean is pulled toward the Moon and the far ocean is "left behind". So there are two bulges, on opposite sides, and as the Earth turns, most coasts see two high tides a day. Tidal forces depend on the <em>difference</em> in pull across an object, which falls off as $\frac1{r^3}$; that's why the nearby Moon beats the much more massive but distant Sun.</p>
<p>Newton's gravity is extremely accurate for most purposes, but Einstein's general relativity replaces the idea of a force with curved spacetime. The differences are small but real: GPS satellites' clocks would drift by about 38 microseconds a day (about 10 km of position error) if relativity were ignored, and black holes and gravitational waves have no Newtonian explanation.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the geostationary orbit</b><p>At what altitude does a satellite orbit once per sidereal day (23.93 h), so it hovers over one spot?</p>
<p>$r^3=\frac{GM_ET^2}{4\pi^2}=\frac{(3.986\times10^{14})(86{,}164)^2}{39.48}=7.50\times10^{22}$ m³, so $r=42{,}164$ km. Subtracting Earth's radius: altitude $\approx35{,}786$ km. Every geostationary communications and weather satellite is at this height, above the equator.</p></div>
<!--fig-->

<div class="ex"><b>Example 2: weighing the Earth with the Moon</b><p>The Moon orbits at 384,000 km with period 27.3 days. Estimate Earth's mass.</p>
<p>$M=\frac{4\pi^2r^3}{GT^2}$. $r^3=5.66\times10^{25}$ m³, $T=2.36\times10^6$ s, $T^2=5.56\times10^{12}$ s². $M=\frac{39.48\times5.66\times10^{25}}{6.674\times10^{-11}\times5.56\times10^{12}}\approx6.0\times10^{24}$ kg ✓.</p></div>

<div class="ex"><b>Example 3: escaping the Moon</b><p>Find the escape speed from the Moon ($M=7.35\times10^{22}$ kg, $R=1737$ km).</p>
<p>$v=\sqrt{\frac{2GM}R}=\sqrt{\frac{2\times6.674\times10^{-11}\times7.35\times10^{22}}{1.737\times10^6}}=2.38$ km/s, about a fifth of Earth's. That's why the Apollo lunar module could take off with a small engine, and why the Moon has almost no atmosphere: fast gas molecules escape.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Measuring $r$ from the surface.</b> In $\frac{GMm}{r^2}$, $r$ is from the centre: altitude plus planet radius.</p>
<p><b>Thinking there's no gravity in orbit.</b> Orbiting is free fall.</p>
<p><b>Thinking a faster burn always gets you there sooner.</b> Speeding up raises your orbit and can make you lap more slowly.</p>
<p><b>Using a 24 h day for geostationary orbits.</b> The Earth turns once relative to the stars in 23.93 h.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a force that spreads out over spheres fall off as $\frac1{r^2}$?</li>
<li>Derive the orbital speed and Kepler's third law for a circular orbit.</li>
<li>Which conservation law explains Kepler's second law, and why does it apply?</li>
<li>Why are there two tidal bulges, not one?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>The Moon orbits at 384,000 km with period 27.3 days. Estimate Earth's mass.</p><details><summary>Show solution</summary><p>$M=\frac{4\pi^2r^3}{GT^2}\approx6.0\times10^{24}$ kg.</p></details></div>
<div class="prob"><p>How does $g$ at 2 Earth radii from the centre compare with the surface?</p><details><summary>Show solution</summary><p>$\frac14$, about 2.45 m/s².</p></details></div>
<div class="prob"><p>Mars is 1.52 AU from the Sun. How long is its year?</p><details><summary>Show solution</summary><p>$T\propto a^{3/2}$: $1.52^{1.5}=1.87$ Earth years.</p></details></div>
<div class="prob"><p>Find the escape speed from the Moon ($M=7.35\times10^{22}$ kg, $R=1737$ km).</p><details><summary>Show solution</summary><p>$\sqrt{2GM/R}=2.38$ km/s.</p></details></div>
<div class="prob"><p>What is the orbital speed of the ISS at 400 km altitude? ($GM_E=3.986\times10^{14}$ m³/s², $R_E=6371$ km.)</p><details><summary>Show solution</summary><p>$r=6.771\times10^6$ m; $v=\sqrt{GM/r}=7.67$ km/s. Period $\frac{2\pi r}v=5545$ s ≈ 92 min.</p></details></div>
<div class="prob"><p>A comet's closest approach to the Sun is 0.5 AU and farthest is 35 AU. What is its period?</p><details><summary>Show solution</summary><p>$a=\frac{0.5+35}2=17.75$ AU; $T=17.75^{1.5}\approx75$ years (this is roughly Halley's comet).</p></details></div>
<div class="prob"><p>On the comet above, how much faster does it move at closest approach than at its farthest point?</p><details><summary>Show solution</summary><p>Angular momentum: $r_1v_1=r_2v_2$ at the ends of the ellipse, so $\frac{v_1}{v_2}=\frac{35}{0.5}=70$ times faster.</p></details></div>
<div class="prob"><p>By what factor does the Moon's tidal effect on Earth change if the Moon were twice as far away?</p><details><summary>Show solution</summary><p>Tidal force $\propto\frac1{r^3}$: $\frac18$ as strong.</p></details></div>
</div>
''', ['d2-6', 'd2-4'])
