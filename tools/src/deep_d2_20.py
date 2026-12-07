L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-20', 'Advanced', r'''
<p>In 2010, physicists at the US National Institute of Standards and Technology placed two ultra-precise optical clocks one above the other, then raised one of them by just 33 cm. The higher clock ran faster, by about four parts in $10^{17}$, exactly as predicted. Nothing pushed on the clocks or changed their mechanism. Time itself passes at different rates at different heights. The same effect, scaled up, means the clocks on GPS satellites gain about 45 microseconds a day on clocks on the ground, and without correcting for it your phone's position would drift by kilometres within a day. Why should gravity affect time at all? Einstein's answer, <b>general relativity</b> (1915), is that gravity is not a force in the usual sense but the curvature of spacetime by mass and energy. This lesson builds that idea from a single observation about falling objects, derives the clock effect from it, and then follows it to black holes and gravitational waves.</p>

<h2>Core ideas</h2>

<h3>1. The equivalence principle</h3>
<p>Drop a hammer and a feather on the Moon and they land together, as Apollo 15 astronaut David Scott showed in 1971. In Newton's theory this is a coincidence: the gravitational force is proportional to "gravitational mass", the resistance to acceleration is "inertial mass", and these happen to be equal, so they cancel. Experiments confirm the equality to about one part in $10^{15}$.</p>
<p>Einstein took the coincidence seriously. Imagine waking in a windowless lift. If you float and objects float beside you, you might be in deep space, or you might be falling freely in a lift shaft: no experiment inside can tell. If you are pressed to the floor at 9.81 m/s², you might be standing on Earth, or in a rocket accelerating at $g$. Again no local experiment can tell. This is the <b>equivalence principle</b>: in a small enough region, the effects of gravity are identical to those of acceleration, and a freely falling frame is locally an inertial frame. Gravity can be "switched off" by falling with it, which no ordinary force allows.</p>

<h3>2. Gravity bends light</h3>
<p>Shine a torch horizontally across a rocket cabin 3 m wide while the rocket accelerates upward at $g$. The light takes $t=\frac{3}{3\times10^8}=10^{-8}$ s to cross, and in that time the floor rises by $\frac12gt^2=4.9\times10^{-16}$ m. To the people inside, the beam curves downward. By the equivalence principle, light must also bend in a gravitational field. The effect is minuscule on Earth, but grazing the Sun the full theory predicts a deflection of $\frac{4GM_\odot}{c^2R_\odot}=1.75$ arcseconds, twice what a naive Newtonian calculation gives. Eddington's eclipse expedition of 1919 measured it, and today <b>gravitational lensing</b> by galaxy clusters is used to map dark matter.</p>

<h3>3. Gravity slows clocks: deriving the effect</h3>
<p>Put two clocks in the rocket, one on the floor and one on the ceiling a height $h$ above. The ceiling clock sends light pulses down at frequency $f$. The light takes about $\frac hc$ to arrive, during which the floor gains speed $\Delta v=g\frac hc$ toward the incoming light. Moving toward a source raises the received frequency by the Doppler factor $\frac{\Delta v}{c}$. So the floor clock receives pulses at</p>
$$f_{\text{received}}=f\left(1+\frac{gh}{c^2}\right).$$
<p>Pulses cannot pile up between the clocks forever, so the floor observer concludes the ceiling clock genuinely ticks faster, by the fraction $\frac{gh}{c^2}$. By equivalence, the same must hold on Earth: a clock higher in a gravitational field runs faster. In general, the fractional rate difference is $\frac{\Delta\Phi}{c^2}$, where $\Phi$ is the gravitational potential (energy per unit mass).</p>
<p>Check the numbers. For the 33 cm lift: $\frac{9.81\times0.33}{9\times10^{16}}=3.6\times10^{-17}$. Pound and Rebka measured the shift of gamma rays sent up a 22.5 m tower at Harvard in 1959: predicted $2.5\times10^{-15}$, confirmed within 1%. On a mountain 8.8 km high, your clock gains about 30 µs per year relative to sea level.</p>

<h3>4. From forces to geometry</h3>
<p>Why call this curvature? Drop two balls side by side from a great height. Both fall toward Earth's centre, so their paths converge slightly as they fall. Each ball, falling freely, feels no force. Yet their separation changes. On a flat sheet of paper, two straight lines that start parallel stay parallel. On a sphere, two "straightest possible" lines, like two meridians leaving the equator northward, start parallel and meet at the pole. Their convergence is the signature of curvature, not of a force between them.</p>
<p>General relativity says exactly this. Freely falling objects follow the straightest possible paths, called <b>geodesics</b>, through four-dimensional spacetime. The apparent "force" of gravity is the curvature of that spacetime, and the convergence of neighbouring geodesics is the tidal effect. Distances and times are given by the <b>metric</b> $g_{\mu\nu}$, through $ds^2=g_{\mu\nu}dx^\mu dx^\nu$ (summed over the four coordinates). In flat spacetime it is the Minkowski metric of special relativity, $ds^2=-c^2dt^2+dx^2+dy^2+dz^2$. Near a mass, the time part becomes approximately $-\left(1+\frac{2\Phi}{c^2}\right)c^2dt^2$. With $\Phi=-\frac{GM}{r}$, clocks deeper in the potential tick slower, exactly the result of idea 3. In fact, for slowly moving objects, almost all of Newtonian gravity comes from this one warping of time. Wheeler's summary: "Spacetime tells matter how to move; matter tells spacetime how to curve."</p>

<h3>5. Einstein's field equations</h3>
<p>What decides the curvature? Einstein's field equations:</p>
$$G_{\mu\nu}+\Lambda g_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}.$$
<p>On the left, the <b>Einstein tensor</b> $G_{\mu\nu}$ is built from the curvature of the metric (second derivatives of $g_{\mu\nu}$, through the Riemann tensor). On the right, the <b>stress–energy tensor</b> $T_{\mu\nu}$ describes the density and flow of energy and momentum, including pressure. $\Lambda$ is the cosmological constant, now identified with dark energy. These are ten coupled, nonlinear partial differential equations. For weak fields and slow motions they reduce to Newton's $\nabla^2\Phi=4\pi G\rho$; the factor $\frac{8\pi G}{c^4}$ is fixed by demanding that limit. The coupling is tiny: curving spacetime noticeably takes enormous concentrations of mass-energy.</p>

<h3>6. The Schwarzschild solution and black holes</h3>
<p>Outside any spherical, non-rotating mass, the solution (found by Karl Schwarzschild in 1916) is</p>
$$ds^2=-\left(1-\frac{r_s}{r}\right)c^2dt^2+\left(1-\frac{r_s}{r}\right)^{-1}dr^2+r^2d\Omega^2,\qquad r_s=\frac{2GM}{c^2},$$
<p>where $d\Omega^2$ covers the angular directions. A clock at rest at radius $r$ ticks at $\sqrt{1-\frac{r_s}{r}}$ times the rate of one far away. The quantity $r_s$ is the <b>Schwarzschild radius</b>. For the Sun, $\frac{GM}{c^2}=1.48$ km, so $r_s=2.95$ km; for Earth, 8.9 mm. Ordinary bodies are far larger than their $r_s$, so the correction is small. (By coincidence, $r_s$ is also where the Newtonian escape speed $\sqrt{2GM/r}$ would equal $c$.)</p>
<p>If an object is compressed inside its Schwarzschild radius, it becomes a <b>black hole</b>. At $r=r_s$ the time factor goes to zero: a distant observer sees clocks there freeze and light from there redshifted to nothing. The surface $r=r_s$ is the <b>event horizon</b>, a one-way boundary: inside it, all future-directed paths lead inward. A neutron star of 1.4 solar masses and radius 12 km has $r_s=4.1$ km and surface clocks running at $\sqrt{1-4.1/12}=0.81$ of the distant rate: not a black hole, but strongly relativistic.</p>

<h3>7. The predictions, confirmed</h3>
<ul><li><b>GPS.</b> Satellites orbit at radius 26,560 km. The gravitational speed-up is $\frac{GM_E}{c^2}\left(\frac1{R_E}-\frac1r\right)=4.43\times10^{-3}\text{ m}\times(1.570-0.377)\times10^{-7}\text{ m}^{-1}=5.3\times10^{-10}$, which is 46 µs per day. Their orbital speed (3.9 km/s) slows them by 7 µs per day (special relativity). Net: about 38 µs per day fast. Light travels 11 km in 38 µs, so uncorrected positions would drift about 11 km per day. The satellite clocks are deliberately tuned slow before launch.</li>
<li><b>Mercury's orbit.</b> Its closest point to the Sun shifts by 43 arcseconds per century more than Newtonian gravity from the other planets explains. GR predicts exactly 43″.</li>
<li><b>Gravitational waves.</b> Accelerating masses send ripples of curvature outward at the speed of light. In 2015 LIGO detected waves from two merging black holes 1.3 billion light-years away. The strain was about $10^{-21}$: its 4 km arms changed length by about $4\times10^{-18}$ m, a few thousandths of a proton's width.</li>
<li><b>Black hole images.</b> The Event Horizon Telescope imaged the shadows of M87* (2019) and Sagittarius A* (2022), with the sizes GR predicts.</li>
<li><b>The expanding universe.</b> Applied to a uniform universe, the field equations give the Friedmann equations of cosmology.</li></ul>

<h3>8. What is still unknown</h3>
<p>General relativity predicts its own breakdown: at the centre of a black hole and at the Big Bang, curvature becomes infinite. At those scales quantum effects must matter, and no one yet has a tested theory of quantum gravity. String theory and loop quantum gravity are leading candidates; none has made a confirmed prediction.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a black hole's size</b><p>What is the Schwarzschild radius of a 10-solar-mass black hole ($M_\odot=2\times10^{30}$ kg)?</p>
<p>$r_s=\frac{2GM}{c^2}=\frac{2\times6.67\times10^{-11}\times2\times10^{31}}{9\times10^{16}}=2.96\times10^4$ m $\approx30$ km. Equivalently, $2.95$ km per solar mass times 10. The black hole at the centre of our galaxy (4 million solar masses) has $r_s\approx12$ million km, about 17 times the Sun's radius.</p></div>

<div class="ex"><b>Example 2: the GPS clock budget</b><p>Estimate, per day, the net drift of a GPS satellite clock relative to the ground.</p>
<p>Gravitational: $+5.3\times10^{-10}\times86{,}400\text{ s}=+46$ µs. Velocity: $-\frac{v^2}{2c^2}\times86{,}400=-\frac{(3870)^2}{2\times9\times10^{16}}\times86{,}400=-7.2$ µs. Net $\approx+38$ µs per day. Positions are computed from light-travel times, so the error is $38\times10^{-6}\times3\times10^8\approx11$ km per day.</p></div>

<div class="ex"><b>Example 3: a lift experiment</b><p>Light falls 100 m down a lift shaft. By what fraction is its frequency shifted, and in which direction?</p>
<p>$\frac{gh}{c^2}=\frac{9.81\times100}{9\times10^{16}}=1.1\times10^{-14}$. Light falling into the field is blueshifted (higher frequency at the bottom), because the clocks at the bottom tick slower and so count more cycles per tick.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking gravity is absent in orbit.</b> Orbiting astronauts are in free fall; the equivalence principle says that is locally indistinguishable from no gravity, but tides remain.</p>
<p><b>Getting the sign of the clock effect backwards.</b> Clocks deeper in a gravitational potential (lower) run slower.</p>
<p><b>Picturing black holes as cosmic vacuum cleaners.</b> Far from the horizon, a black hole's gravity is the same as any object of the same mass. If the Sun became a black hole, Earth's orbit would not change.</p>
<p><b>Treating the rubber-sheet picture as the theory.</b> It shows spatial curvature; for everyday gravity the dominant effect is the warping of time.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>State the equivalence principle and explain why equal inertial and gravitational mass suggests it.</li>
<li>Derive $\frac{\Delta f}{f}=\frac{gh}{c^2}$ from the accelerating rocket.</li>
<li>Why is the convergence of freely falling paths evidence for curvature rather than a force?</li>
<li>What happens to clocks at the Schwarzschild radius, seen from far away?</li>
<li>Why do GPS clocks drift fast overall even though their motion slows them?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find the Schwarzschild radius of a 10-solar-mass black hole.</p><details><summary>Show solution</summary><p>About 30 km (2.95 km per solar mass).</p></details></div>
<div class="prob"><p>Estimate how much faster a clock 20,000 km up runs than one on the ground, per day (gravitational part only).</p><details><summary>Show solution</summary><p>$\frac{GM}{c^2}\left(\frac1{R_E}-\frac1{R_E+h}\right)=4.4\times10^{-3}\left(\frac{1}{6.37\times10^6}-\frac{1}{2.64\times10^7}\right)\approx5.3\times10^{-10}$, times 86,400 s ≈ 45 µs/day.</p></details></div>
<div class="prob"><p>Why can't you feel gravity in a freely falling lift?</p><details><summary>Show solution</summary><p>You and the lift follow the same geodesic, so there is no relative acceleration: locally, a freely falling frame is inertial.</p></details></div>
<div class="prob"><p>How much does a clock on top of a 300 m building gain over one at street level in a year?</p><details><summary>Show solution</summary><p>$\frac{gh}{c^2}=\frac{9.81\times300}{9\times10^{16}}=3.3\times10^{-14}$; times $3.15\times10^7$ s gives about 1 ns per year.</p></details></div>
<div class="prob"><p>What would the Earth's Schwarzschild radius be, and what density would it need to become a black hole?</p><details><summary>Show solution</summary><p>8.9 mm. Density $\frac{6\times10^{24}}{\frac43\pi(0.0089)^3}\approx2\times10^{30}$ kg/m³, far beyond any known matter.</p></details></div>
<div class="prob"><p>At what radius, in units of $r_s$, do clocks tick at half the far-away rate?</p><details><summary>Show solution</summary><p>$\sqrt{1-\frac{r_s}r}=\frac12$, so $1-\frac{r_s}{r}=\frac14$ and $r=\frac43r_s$.</p></details></div>
<div class="prob"><p>A LIGO arm is 4 km long and a wave produces strain $10^{-21}$. By how much does the arm length change?</p><details><summary>Show solution</summary><p>$\Delta L=hL=10^{-21}\times4000=4\times10^{-18}$ m.</p></details></div>
<div class="prob"><p>Light grazing the Sun is deflected by 1.75″. Express this in radians and compare with $\frac{4GM_\odot}{c^2R_\odot}$ using $\frac{GM_\odot}{c^2}=1.48$ km and $R_\odot=6.96\times10^5$ km.</p><details><summary>Show solution</summary><p>$1.75''=1.75\times4.85\times10^{-6}=8.5\times10^{-6}$ rad. Formula: $\frac{4\times1.48}{6.96\times10^5}=8.5\times10^{-6}$. ✓</p></details></div>
</div>
''', ['d2-19', 'd1-39', 'd2-7'])
