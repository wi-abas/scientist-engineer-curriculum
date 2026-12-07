L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-27', 'Advanced', r'''
<p>At night, an AM radio station 2,000 km away can come in clearly, its signal bouncing between the ground and the sky around the curve of the Earth. An FM station a hundred kilometres away fades out behind the horizon. The difference is the ionosphere, a thin layer of electrically charged gas 100–400 km up, which acts as a mirror for radio waves below about 10 MHz and is transparent above. Charged gas, or <b>plasma</b>, is the most common state of visible matter in the universe: stars, the solar wind, lightning and the aurora are all plasma. On Earth it is used to etch computer chips, sterilise instruments and, if fusion succeeds, to generate power. This lesson derives the key plasma properties from simple physics, starting with why a plasma reflects some waves and not others.</p>

<h2>Core ideas</h2>

<h3>1. What makes a plasma</h3>
<p>Heat a gas enough, or drive it with strong electric fields, and collisions knock electrons off atoms. The result is a mixture of free electrons and positive ions. Overall it is <b>quasi-neutral</b>: in any region much larger than a certain small scale, positive and negative charges almost exactly balance. But because the charges are free, the gas conducts electricity and responds <em>collectively</em> to electric and magnetic fields: a disturbance affects many particles at once through long-range electric forces, not just through collisions. Ionisation needs energies of order 10 eV per atom, so fully ionised plasmas are hot (tens of thousands of kelvin and up), though partially ionised "cold" plasmas, like those in neon signs, keep the heavy ions near room temperature while the light electrons are hot.</p>

<h3>2. Debye screening: how a plasma hides a charge</h3>
<p>Put an extra positive charge into a plasma. Electrons are drawn toward it and ions pushed away, forming a cloud of opposite charge that cancels its field beyond a short distance. The cloud cannot collapse onto the charge, because thermal motion keeps the electrons moving. The balance gives the <b>Debye length</b></p>
$$\lambda_D=\sqrt{\frac{\varepsilon_0k_BT_e}{n_ee^2}}.$$
<p>Hotter electrons (larger $T_e$) resist being organised, so screening is weaker and $\lambda_D$ longer; more electrons (larger $n_e$) screen more effectively. In the ionosphere ($n_e=10^{12}$ m⁻³, $T_e\approx1000$ K), $\lambda_D=2$ mm. In a fusion plasma ($n_e=10^{20}$ m⁻³, $k_BT_e=10$ keV), $\lambda_D=74$ µm. An ionised gas behaves as a plasma when it is much larger than $\lambda_D$ and each Debye sphere contains many electrons, so that collective screening, not individual collisions, dominates.</p>

<h3>3. The plasma frequency: why the ionosphere is a mirror</h3>
<p>Shift all the electrons in a slab of plasma sideways by a small distance $x$, leaving the heavy ions in place. One face of the slab now has a sheet of excess negative charge, the other a sheet of positive charge, each with charge per area $n_eex$. Like a parallel-plate capacitor, this produces a field $E=\frac{n_eex}{\varepsilon_0}$ pulling the electrons back. Newton's law for one electron:</p>
$$m_e\ddot x=-eE=-\frac{n_ee^2}{\varepsilon_0}x.$$
<p>This is simple harmonic motion with angular frequency</p>
$$\omega_p=\sqrt{\frac{n_ee^2}{\varepsilon_0m_e}},$$
<p>the <b>plasma frequency</b>, the natural rate at which electrons slosh. Numerically $f_p\approx8.98\sqrt{n_e}$ Hz with $n_e$ in m⁻³. For the ionosphere, $n_e=10^{12}$ gives $\omega_p=5.6\times10^7$ rad/s, $f_p\approx9$ MHz.</p>
<p>Now send in a radio wave of frequency $f$. If $f&lt;f_p$, the electrons can follow the wave's field and move to cancel it, so the wave cannot propagate and is reflected. If $f&gt;f_p$, the electrons cannot keep up and the wave passes through. AM broadcasts (0.5–1.7 MHz) and shortwave reflect; FM at 100 MHz would need $n_e=1.2\times10^{14}$ m⁻³, far more than the ionosphere has, so it escapes into space. The same physics explains why metals are shiny: with $n_e=8.5\times10^{28}$ m⁻³, copper's $\omega_p=1.6\times10^{16}$ rad/s, corresponding to a wavelength of 115 nm in the ultraviolet. Visible light, at lower frequency, is reflected.</p>

<h3>4. Charges in magnetic fields: spirals and confinement</h3>
<p>The magnetic force $q\mathbf v\times\mathbf B$ is perpendicular to both the velocity and the field. It does no work and cannot change the speed. The velocity component along $\mathbf B$ is untouched; the component across it, $v_\perp$, is turned in a circle. Setting the magnetic force equal to the centripetal force, $qv_\perp B=\frac{mv_\perp^2}{r}$, gives</p>
$$r_L=\frac{mv_\perp}{qB},\qquad\omega_c=\frac{qB}{m}.$$
<p>The <b>Larmor radius</b> $r_L$ and <b>gyrofrequency</b> $\omega_c$ do not depend on each other's details: every particle of a given type circles at the same frequency regardless of speed. So charged particles spiral along field lines like beads on a wire. A 10 keV proton in a 5 T fusion magnet moves at $1.4\times10^6$ m/s and circles with radius 2.9 mm; an electron of the same energy, only 0.07 mm. Magnetic fields therefore confine plasma across the field lines but not along them, which is why fusion devices bend the field lines into closed loops (a doughnut, or torus). Where field lines converge, particles are reflected (a <b>magnetic mirror</b>). Earth's field traps particles this way in the Van Allen belts, and those that leak in near the poles strike the atmosphere as the aurora.</p>
<p>When the plasma is treated as a conducting fluid, the theory is <b>magnetohydrodynamics</b> (MHD): fluid equations plus Maxwell's equations. In a highly conducting plasma the field lines are "frozen in" and move with the fluid, which explains how the Sun's churning surface twists its magnetic field into sunspots and drives solar flares.</p>

<h3>5. Fusion: the plasma physicist's grand challenge</h3>
<p>Deuterium–tritium fusion releases 17.6 MeV per reaction, but the nuclei must approach against their electric repulsion; useful rates need temperatures around 150 million K (about 15 keV). The plasma must also be dense enough and stay hot long enough for fusion power to exceed losses. The <b>Lawson criterion</b> combines these: the "triple product" $n\,T\,\tau_E$ (density × temperature × energy confinement time) must exceed about $3\times10^{21}$ keV·s/m³. With $n=10^{20}$ m⁻³ and $T=10$ keV, that requires $\tau_E\approx3$ s. <b>Tokamaks</b> (such as ITER) confine plasma with a twisted toroidal magnetic field; <b>stellarators</b> use intricate 3D coils to twist the field without a plasma current; <b>inertial confinement</b> instead compresses a tiny fuel pellet with lasers for a few billionths of a second, and the US National Ignition Facility exceeded scientific break-even in 2022. The main obstacles are instabilities and turbulence that let heat leak out; machine learning is increasingly used to predict and control them.</p>
<p>Low-temperature plasmas are already everyday industrial tools: they etch nanometre features into chips, deposit thin films, sterilise medical instruments, treat surfaces so that paint and glue stick, and provide thrust for spacecraft ion engines.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the ionosphere's cutoff</b><p>The F-layer of the ionosphere has a peak electron density of $10^{12}$ m⁻³. Which signals does it reflect at vertical incidence?</p>
<p>$\omega_p=\sqrt{\frac{10^{12}\times(1.6\times10^{-19})^2}{8.85\times10^{-12}\times9.11\times10^{-31}}}=5.6\times10^7$ rad/s, so $f_p=9$ MHz. AM and most shortwave reflect; FM, TV and GPS signals pass through. Waves hitting the layer at a slant are reflected up to somewhat higher frequencies, which is how shortwave reaches across continents.</p></div>

<div class="ex"><b>Example 2: a proton in Earth's field</b><p>Find the Larmor radius of a 1 keV proton in Earth's field ($5\times10^{-5}$ T).</p>
<p>$v=\sqrt{2E/m}=\sqrt{\frac{2\times1000\times1.6\times10^{-19}}{1.67\times10^{-27}}}=4.4\times10^5$ m/s. $r_L=\frac{1.67\times10^{-27}\times4.4\times10^5}{1.6\times10^{-19}\times5\times10^{-5}}\approx92$ m. Tiny compared with Earth, so such particles are firmly tied to field lines.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking a plasma is just a hot gas.</b> Its defining feature is collective behaviour from long-range electric forces, on scales larger than the Debye length.</p>
<p><b>Thinking magnetic fields confine plasma in every direction.</b> They confine only across field lines; particles stream freely along them.</p>
<p><b>Using the ion mass in the plasma frequency.</b> The light electrons do the fast oscillating; $\omega_p$ uses $m_e$.</p>
<p><b>Assuming high temperature alone gives fusion.</b> Density and confinement time matter equally (the triple product).</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Derive the plasma frequency from the restoring field of a displaced electron slab.</li>
<li>Why are waves below $f_p$ reflected and waves above it transmitted?</li>
<li>Why does the Debye length grow with temperature and shrink with density?</li>
<li>Why does a magnetic field confine particles across but not along it?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find the plasma frequency of the ionosphere with $n_e=10^{12}$ m⁻³.</p><details><summary>Show solution</summary><p>$\omega_p=5.6\times10^7$ rad/s, $f\approx9$ MHz. Lower radio frequencies reflect.</p></details></div>
<div class="prob"><p>Find the Larmor radius of a 1 keV proton in Earth's field ($5\times10^{-5}$ T).</p><details><summary>Show solution</summary><p>$v=4.4\times10^5$ m/s; $r=\frac{mv}{qB}\approx92$ m.</p></details></div>
<div class="prob"><p>Why does a magnetic field confine particles across, but not along, its field lines?</p><details><summary>Show solution</summary><p>The force $q\mathbf v\times\mathbf B$ acts only on velocity perpendicular to $\mathbf B$, causing circular motion; motion along $\mathbf B$ is unaffected. Hence closed, toroidal field geometries.</p></details></div>
<div class="prob"><p>If the ionosphere's electron density quadruples, what happens to its cutoff frequency?</p><details><summary>Show solution</summary><p>$f_p\propto\sqrt{n_e}$: it doubles.</p></details></div>
<div class="prob"><p>Find the Debye length for $n_e=10^{20}$ m⁻³ and $k_BT_e=10$ keV.</p><details><summary>Show solution</summary><p>$\lambda_D=\sqrt{\frac{8.85\times10^{-12}\times1.6\times10^{-15}}{10^{20}\times(1.6\times10^{-19})^2}}=7.4\times10^{-5}$ m, about 74 µm, tiny compared with a metre-sized reactor.</p></details></div>
<div class="prob"><p>At what frequency do electrons gyrate in a 5 T magnet? (This is used to heat fusion plasmas with microwaves.)</p><details><summary>Show solution</summary><p>$f=\frac{eB}{2\pi m_e}=\frac{1.6\times10^{-19}\times5}{2\pi\times9.11\times10^{-31}}=140$ GHz.</p></details></div>
<div class="prob"><p>A plasma has $n=2\times10^{20}$ m⁻³ and $T=15$ keV. What energy confinement time meets the Lawson criterion of $3\times10^{21}$ keV·s/m³?</p><details><summary>Show solution</summary><p>$\tau_E=\frac{3\times10^{21}}{2\times10^{20}\times15}=1$ s.</p></details></div>
<div class="prob"><p>Sodium has $2.65\times10^{28}$ free electrons per m³. Below what wavelength should it become transparent?</p><details><summary>Show solution</summary><p>$\omega_p=\sqrt{\frac{2.65\times10^{28}\times(1.6\times10^{-19})^2}{8.85\times10^{-12}\times9.11\times10^{-31}}}=9.2\times10^{15}$ rad/s, so $\lambda_p=\frac{2\pi c}{\omega_p}=205$ nm. Shorter (ultraviolet) wavelengths are above the plasma frequency and pass through; thin sodium films are indeed transparent below about 210 nm.</p></details></div>
</div>
''', ['d2-15', 'd2-10', 'd2-12'])
