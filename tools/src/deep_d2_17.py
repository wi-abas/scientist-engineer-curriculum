L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-17', 'Core', r'''
<p>You can stand in front of a radio transmitter pumping out 50 kilowatts all day and come to no harm. Yet a few minutes of weak ultraviolet sunlight can burn your skin, and a dental X-ray uses a tiny fraction of a watt but is still measured and limited carefully. Radio waves, visible light, ultraviolet and X-rays are all the same thing: electromagnetic waves, differing only in wavelength. So why does the kind matter so much more than the amount? Because light, as well as being a wave, comes in indivisible packets whose energy depends on the frequency. Understanding electromagnetic waves, what they are, what they carry and how they are made and absorbed, underpins communications, medical imaging, spectroscopy, remote sensing and the energy balance of the Earth.</p>

<h2>Core ideas</h2>

<h3>1. One wave, many wavelengths</h3>
<p>Maxwell's equations predict waves in which electric and magnetic fields oscillate together and regenerate each other, travelling through vacuum at $c=3.00\times10^8$ m/s. Nothing in the equations fixes the wavelength, so these waves exist at every wavelength, from kilometre-long radio waves to gamma rays smaller than an atomic nucleus. All obey $c=f\lambda$, so shorter wavelength means higher frequency, and the whole range is the <b>electromagnetic spectrum</b>.</p>

<h3>2. The structure of the wave</h3>
<p>In an electromagnetic wave, $\mathbf E$ and $\mathbf B$ are perpendicular to each other and to the direction of travel: the wave is <b>transverse</b>. They oscillate in step, and their sizes are locked together: $E=cB$. Because $c$ is so large, the magnetic field in light is tiny in SI units, and almost all the effects of light on matter come from its electric field pushing on electrons. The direction of travel is the direction of $\mathbf E\times\mathbf B$.</p>

<h3>3. A tour of the spectrum</h3>
<table><tr><th>Band</th><th>Wavelength</th><th>Uses and sources</th></tr>
<tr><td>Radio</td><td>&gt; 1 m</td><td>broadcasting, MRI signals, radio astronomy</td></tr>
<tr><td>Microwave</td><td>1 mm – 1 m</td><td>Wi-Fi, mobile phones, radar, ovens, the cosmic background</td></tr>
<tr><td>Infrared</td><td>700 nm – 1 mm</td><td>thermal imaging, molecular vibrations, fibre optics (1550 nm)</td></tr>
<tr><td>Visible</td><td>400–700 nm</td><td>vision, photosynthesis, fluorescence microscopy</td></tr>
<tr><td>Ultraviolet</td><td>10–400 nm</td><td>sterilisation, DNA damage, chip lithography</td></tr>
<tr><td>X-ray</td><td>0.01–10 nm</td><td>medical imaging, crystallography</td></tr>
<tr><td>Gamma</td><td>&lt; 0.01 nm</td><td>nuclear decay, PET scans, radiotherapy</td></tr></table>
<p>Why does each band do what it does? Mostly because matter responds when the wavelength or the photon energy matches some structure. Molecules rotate at microwave frequencies (which is how a microwave oven heats water), bonds vibrate at infrared frequencies, outer electrons jump at visible and ultraviolet energies, and inner electrons at X-ray energies. Visible light is "visible" because the Sun emits most strongly there and water, which fills our eyes, is transparent there.</p>

<h3>4. Energy and momentum carried by the wave</h3>
<p>Electric and magnetic fields store energy, and a wave carries it along. The energy flow per unit area per second is the <b>Poynting vector</b> $\mathbf S=\frac1{\mu_0}\mathbf E\times\mathbf B$, pointing in the direction of travel. Averaged over a cycle, the <b>intensity</b> is $I=\frac12c\varepsilon_0E_0^2$: proportional to the square of the field amplitude, as for any wave. Sunlight at the Earth delivers about 1360 W/m² above the atmosphere.</p>
<p>Waves carry momentum too. Absorbed light pushes on a surface with a pressure $\frac Ic$ (twice that if reflected). For sunlight it's only about 5 µPa, but over large areas and long times it's enough to propel a <b>solar sail</b>, and focused laser light makes <b>optical tweezers</b> that hold and move single cells, bacteria or DNA molecules.</p>

<h3>5. Photons: why the kind matters more than the amount</h3>
<p>Light is absorbed and emitted not continuously but in packets, <b>photons</b>, each with energy</p>
$$E=hf=\frac{hc}\lambda,\qquad hc\approx1240\text{ eV·nm}.$$
<p>A molecule absorbs one photon at a time. If a single photon hasn't got enough energy to break a chemical bond, then more photons per second (more intensity) just means more failed attempts, plus some warming. A radio photon carries about $10^{-7}$ eV. A visible photon at 500 nm carries about 2.5 eV, enough to excite electrons in molecules such as the pigments in your retina. An ultraviolet photon above about 4 eV can break the bonds in DNA directly, which is why UV causes sunburn and skin cancer. X-rays carry thousands of eV and can knock electrons out of atoms altogether (ionising radiation). So the hazard depends on the frequency of the light, not how much of it there is. The full quantum story comes later in the course.</p>

<h3>6. Polarisation</h3>
<p>The direction in which $\mathbf E$ oscillates is the <b>polarisation</b>. Light from the Sun or a bulb is unpolarised: a random mixture of directions. A polariser transmits only the component of $\mathbf E$ along its axis. Since $E$ is reduced by $\cos\theta$ and intensity goes as $E^2$, the transmitted intensity for polarised light at angle $\theta$ to the axis is $I=I_0\cos^2\theta$ (<b>Malus's law</b>); unpolarised light loses half on average. Light reflected from water or roads is partly polarised horizontally, which is why polarising sunglasses cut glare. LCD screens work by rotating polarisation pixel by pixel between crossed polarisers. Engineers see stress patterns in transparent models through polarisers, and biochemists use circularly polarised light to measure protein structure.</p>

<h3>7. How EM waves are made</h3>
<p><b>Accelerating charges radiate.</b> A charge moving steadily carries its field along; when it accelerates, the change in its field spreads outward at $c$ as a wave. Electrons oscillating in an antenna produce radio waves at the oscillation frequency. Electrons jumping between energy levels in atoms emit photons of specific energies, giving each element its characteristic spectral lines. And the jiggling charges in any warm object emit <b>thermal radiation</b> with a broad spectrum that depends only on temperature (for an ideal "blackbody"). Its peak wavelength is inversely proportional to temperature, <b>Wien's law</b>:</p>
$$\lambda_{\max}=\frac{2.898\text{ mm·K}}T.$$
<p>The Sun, at 5800 K, peaks in visible light. Your body, at 310 K, peaks at about 9.3 µm in the infrared, which thermal cameras detect. The total power radiated rises as $T^4$ (Stefan–Boltzmann). The Earth absorbs visible sunlight and re-radiates in the infrared; greenhouse gases absorb some of that infrared, which is the basis of the greenhouse effect.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: Wi-Fi wavelength</b><p>Find the wavelength of 2.4 GHz Wi-Fi.</p>
<p>$\lambda=\frac cf=\frac{3\times10^8}{2.4\times10^9}=0.125$ m $=12.5$ cm. That's why Wi-Fi antennas are a few centimetres long: an efficient antenna is usually around a quarter or half a wavelength.</p></div>

<div class="ex"><b>Example 2: can UV break a bond?</b><p>A germicidal lamp emits UV-C at 254 nm. Find the photon energy. Can it break a C–C bond (about 3.6 eV)?</p>
<p>$E=\frac{1240}{254}=4.9$ eV. Yes. That's why UV-C kills microbes: it damages their DNA. A red photon at 650 nm (1.9 eV) can't, however bright the light.</p></div>

<div class="ex"><b>Example 3: two polarisers</b><p>Unpolarised light passes two polarisers with axes at $60^\circ$ to each other. What fraction gets through?</p>
<p>The first passes half. The second passes $\cos^260^\circ=0.25$ of that. Total $0.5\times0.25=12.5\%$. Crossed at $90^\circ$, nothing passes.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking more intense light means more energetic photons.</b> Intensity sets the number of photons; frequency sets each one's energy.</p>
<p><b>Forgetting the factor of a half</b> when unpolarised light meets the first polariser.</p>
<p><b>Assuming all EM waves travel at $c$ in materials.</b> In matter they're slower, by the refractive index.</p>
<p><b>Thinking radio waves and light are different "kinds" of thing.</b> They differ only in wavelength.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does UV light burn skin while radio waves don't, at any intensity?</li>
<li>How are $\mathbf E$, $\mathbf B$ and the direction of travel related in a light wave?</li>
<li>Derive Malus's law from the fact that intensity goes as $E^2$.</li>
<li>Why do hot objects glow red, then white, as they heat up?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Wavelength of 2.4 GHz Wi-Fi?</p><details><summary>Show solution</summary><p>12.5 cm.</p></details></div>
<div class="prob"><p>Energy of a 254 nm UV-C photon in eV? Can it break a C–C bond (about 3.6 eV)?</p><details><summary>Show solution</summary><p>4.9 eV. Yes.</p></details></div>
<div class="prob"><p>Unpolarised light passes two polarisers at $60^\circ$ to each other. Fraction transmitted?</p><details><summary>Show solution</summary><p>$\frac12\times\cos^260^\circ=12.5\%$.</p></details></div>
<div class="prob"><p>A star's spectrum peaks at 400 nm. What is its surface temperature?</p><details><summary>Show solution</summary><p>$\frac{2.898\times10^{-3}}{4\times10^{-7}}\approx7250$ K.</p></details></div>
<div class="prob"><p>Sunlight has intensity 1000 W/m² at the ground. What is the amplitude of its electric field?</p><details><summary>Show solution</summary><p>$E_0=\sqrt{\frac{2I}{c\varepsilon_0}}=\sqrt{\frac{2000}{3\times10^8\times8.85\times10^{-12}}}\approx870$ V/m.</p></details></div>
<div class="prob"><p>What radiation pressure does 1360 W/m² of sunlight exert on a perfectly reflecting solar sail? What force on a 100 m × 100 m sail?</p><details><summary>Show solution</summary><p>$\frac{2I}c=9.1$ µPa. Force $9.1\times10^{-6}\times10^4=0.09$ N: tiny, but continuous.</p></details></div>
<div class="prob"><p>How many photons per second does a 1 mW red laser (650 nm) emit?</p><details><summary>Show solution</summary><p>Photon energy $\frac{1240}{650}=1.9$ eV $=3.06\times10^{-19}$ J. $\frac{10^{-3}}{3.06\times10^{-19}}=3.3\times10^{15}$ per second.</p></details></div>
<div class="prob"><p>Light passes through crossed polarisers (no light gets through). A third polariser at $45^\circ$ is inserted between them. What fraction of unpolarised light now passes?</p><details><summary>Show solution</summary><p>$\frac12\times\cos^245^\circ\times\cos^245^\circ=\frac12\times\frac12\times\frac12=12.5\%$. Adding a filter lets more light through, because each polariser re-projects the field.</p></details></div>
</div>
''', ['d2-16', 'd2-9'])
