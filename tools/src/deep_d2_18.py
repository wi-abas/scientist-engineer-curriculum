L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-18', 'Core', r'''
<p>Why does a straw in a glass of water look bent? Why does a diamond sparkle far more than a glass copy cut the same shape? Why can't any ordinary light microscope, however perfectly made, show you a single virus, about 100 nm across? The first two questions are answered by treating light as rays that bend at surfaces. The third needs light's wave nature: waves spread out as they pass through openings, and that spreading puts a hard limit on how fine a detail any lens can show. This lesson covers both pictures. <b>Geometric optics</b>, with rays, designs lenses, cameras, microscopes, telescopes and glasses. <b>Physical optics</b>, with waves, explains interference, diffraction, the colours of soap bubbles and the resolution limits of every imaging system.</p>

<h2>Core ideas</h2>

<h3>1. Refraction: why light bends</h3>
<p>Light slows down in a material, to $v=\frac cn$, where $n$ is the <b>refractive index</b>: 1.33 for water, about 1.5 for glass, 2.42 for diamond. When a wave front crosses a surface at an angle, the part that enters first slows first, so the front swivels, like a line of marching soldiers whose end reaches mud before the rest. The geometry gives <b>Snell's law</b>:</p>
$$n_1\sin\theta_1=n_2\sin\theta_2,$$
<p>with angles measured from the normal (perpendicular). Going into a slower material, light bends toward the normal. The straw looks bent because light from the underwater part bends away from the normal as it leaves the water, and your brain traces the rays back in straight lines. Reflection is simpler: angle in equals angle out.</p>

<h3>2. Total internal reflection</h3>
<p>Going from a dense material to a less dense one (glass to air), light bends away from the normal. At a large enough angle, the refracted ray would have to bend past $90^\circ$, which is impossible, so all the light reflects. This happens beyond the <b>critical angle</b> $\sin\theta_c=\frac{n_2}{n_1}$: about $42^\circ$ for glass in air and only $24^\circ$ for diamond. A diamond's facets are cut so that light entering the top bounces around inside by total internal reflection before escaping, which is why it sparkles. <b>Optical fibres</b> trap light the same way, guiding it around bends for kilometres with very little loss; they carry almost all the world's internet traffic and let surgeons see inside the body with endoscopes.</p>
<p>The refractive index varies slightly with wavelength (<b>dispersion</b>): blue light slows more than red. So a prism spreads white light into a spectrum, raindrops make rainbows, and a simple lens focuses different colours at slightly different points (chromatic aberration), which camera lenses correct by combining glasses with different dispersions.</p>

<h3>3. Lenses: bending light to a point</h3>
<p>A converging lens is thicker in the middle, so rays further from the axis hit its surfaces at steeper angles and bend more, just enough to bring parallel rays together at the <b>focal point</b>, a distance $f$ from the lens. For an object at distance $d_o$, the image forms at $d_i$ given by the <b>thin lens equation</b>:</p>
$$\frac1f=\frac1{d_o}+\frac1{d_i},\qquad m=-\frac{d_i}{d_o}.$$
<p>The magnification $m$ is negative for an inverted image. An object beyond $f$ gives a real, inverted image on the other side, which can be projected on a screen or sensor: that is a camera or the eye. An object inside $f$ gives a virtual, upright, magnified image on the same side: a magnifying glass. A lens's <b>power</b> in dioptres is $\frac1f$ with $f$ in metres; spectacle prescriptions are written this way, and powers of thin lenses in contact simply add.</p>
<p>Optical instruments combine lenses. The <b>eye</b> focuses with the cornea and an adjustable lens onto the retina. A <b>microscope</b> uses an objective to form a magnified real image, then an eyepiece to magnify that image again; the magnifications multiply. A <b>telescope</b> collects light with a large lens or mirror; its angular magnification is $\frac{f_{\text{obj}}}{f_{\text{eye}}}$, but its most important job is gathering light, so bigger is better.</p>

<h3>4. Interference: adding waves</h3>
<p>When two coherent light waves (with a fixed phase relation) overlap, they add, just like waves on water. In <b>Young's double-slit experiment</b>, light passes through two narrow slits a distance $d$ apart, and the waves from each spread out and overlap on a screen. At an angle $\theta$, the path from one slit is longer than from the other by $d\sin\theta$. Where that difference is a whole number of wavelengths, the waves arrive in step and you get a bright fringe:</p>
$$d\sin\theta=m\lambda.$$
<p>Halfway between, they cancel and the screen is dark. On a screen at distance $L$, the bright fringes are spaced by $\frac{\lambda L}d$. Thomas Young used this in 1801 to show light is a wave, and to measure its wavelength. Explore how the pattern changes with slit separation and wavelength:</p>
<div class="viz" data-viz="doubleslit"></div>
<p><b>Thin films</b> show the same effect: light reflects off both the top and bottom surfaces of a soap bubble or oil slick, and the two reflections interfere. Which colours are reinforced depends on the film's thickness, giving the swirling colours. Anti-reflection coatings on glasses and camera lenses are films a quarter-wavelength thick, chosen so the two reflections cancel. <b>Interferometers</b> split a beam, send the two halves along different paths and recombine them, which measures path differences to a tiny fraction of a wavelength. The LIGO detectors sensed gravitational waves as changes of about $10^{-18}$ m in 4 km arms.</p>

<h3>5. Diffraction: why you can't see a virus with light</h3>
<p>Waves spread out after passing through an opening, and the narrower the opening compared with the wavelength, the more they spread. A lens is an opening too. So even a perfect lens can't focus light from a point to a point: it forms a small blurred spot. For a circular aperture of diameter $D$, the angular radius of the spot is about</p>
$$\theta\approx1.22\frac\lambda D.$$
<p>Two points closer together than this blur into one (the <b>Rayleigh criterion</b>). That's why large telescopes see finer detail: larger $D$. For a microscope, the smallest resolvable distance is about $\frac\lambda{2\,\text{NA}}$ (the <b>Abbe limit</b>), where the numerical aperture NA measures how wide a cone of light the objective collects, at most about 1.4 with oil. With visible light, that's about 200 nm. A virus at 100 nm is below it: no lens can fix this, because the limit comes from the wave nature of light itself.</p>
<p>Two ways around it. <b>Electron microscopes</b> use electrons, whose wavelengths are thousands of times shorter. <b>Super-resolution fluorescence</b> methods (STED, PALM, STORM; Nobel Prize 2014) switch molecules on and off so that nearby ones never shine at the same time, then locate each one's blurred spot centre very precisely.</p>

<h3>6. Gratings and crystals</h3>
<p>A <b>diffraction grating</b> has thousands of evenly spaced slits. The bright directions still obey $d\sin\theta=m\lambda$, but with so many slits the bright lines are very sharp, so different wavelengths are cleanly separated. Gratings are the heart of spectrometers. A crystal is a natural three-dimensional grating, with atomic planes about 0.1–1 nm apart, which is X-ray wavelengths. X-rays reflect strongly only at angles satisfying <b>Bragg's law</b> $2d\sin\theta=n\lambda$. From the pattern of strong reflections, crystallographers work out where every atom is; this is how the double helix of DNA and the structures of thousands of proteins and drugs were determined.</p>

<h3>7. Lasers</h3>
<p>In a <b>laser</b>, a medium is "pumped" so that more atoms are in an excited state than in a lower one. A passing photon then triggers <b>stimulated emission</b>: an excited atom emits an identical photon, same direction, frequency and phase. Mirrors at both ends bounce the light back and forth so that it builds up. The result is coherent, single-colour and highly directional light. Lasers are used in surgery, spectroscopy, optical tweezers, fluorescence microscopy, LIDAR, barcode scanners and optical fibre communications.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: leaving water</b><p>Light goes from water ($n=1.33$) into air at $40^\circ$ to the normal. Find the refraction angle and the critical angle.</p>
<p>$\sin\theta_2=1.33\sin40^\circ=0.855$, so $\theta_2=58.8^\circ$: bent away from the normal. Critical angle $\arcsin\frac1{1.33}=48.8^\circ$. Beyond that, a fish looking up sees a reflection of the bottom; within it, it sees the whole sky squeezed into a circle.</p></div>

<div class="ex"><b>Example 2: an image</b><p>An object is 30 cm from a converging lens with $f=10$ cm. Find the image.</p>
<p>$\frac1{d_i}=\frac1{10}-\frac1{30}=\frac2{30}$, so $d_i=15$ cm. $m=-\frac{15}{30}=-0.5$: real, inverted, half size, 15 cm behind the lens.</p></div>

<div class="ex"><b>Example 3: double-slit fringes</b><p>Slits 0.1 mm apart, a screen 2 m away, red light at 650 nm. Find the fringe spacing.</p>
<p>$\Delta y=\frac{\lambda L}d=\frac{650\times10^{-9}\times2}{10^{-4}}=0.013$ m $=13$ mm. Easy to see by eye.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Measuring angles from the surface</b> instead of from the normal in Snell's law.</p>
<p><b>Sign conventions in the lens equation.</b> Virtual images have negative $d_i$; diverging lenses have negative $f$.</p>
<p><b>Thinking more magnification shows more detail.</b> Beyond the diffraction limit, magnifying just enlarges the blur.</p>
<p><b>Expecting interference from unrelated light sources.</b> It needs coherent waves with a fixed phase relation.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Explain why light bends toward the normal entering a slower material.</li>
<li>Why does a diamond sparkle more than glass?</li>
<li>Derive the bright-fringe condition $d\sin\theta=m\lambda$ from path differences.</li>
<li>Why can't a perfect lens resolve two points 50 nm apart with visible light?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Light goes from water (1.33) into air at $40^\circ$. Refraction angle? Critical angle?</p><details><summary>Show solution</summary><p>$58.8^\circ$; $48.8^\circ$.</p></details></div>
<div class="prob"><p>An object is 30 cm from a lens with $f=10$ cm. Image position and magnification?</p><details><summary>Show solution</summary><p>$d_i=15$ cm, $m=-0.5$: real, inverted, half size.</p></details></div>
<div class="prob"><p>Resolution limit of a microscope with NA 1.4 at 500 nm?</p><details><summary>Show solution</summary><p>$\frac{500}{2.8}\approx180$ nm.</p></details></div>
<div class="prob"><p>Double slits 0.1 mm apart, screen 2 m away, red light 650 nm. Fringe spacing?</p><details><summary>Show solution</summary><p>13 mm.</p></details></div>
<div class="prob"><p>An object is 5 cm from a magnifying glass with $f=10$ cm. Where is the image, and how magnified?</p><details><summary>Show solution</summary><p>$\frac1{d_i}=\frac1{10}-\frac15=-\frac1{10}$, $d_i=-10$ cm (virtual, same side). $m=-\frac{-10}5=+2$: upright, twice as big.</p></details></div>
<div class="prob"><p>A telescope has a 2.4 m mirror. What is its angular resolution at 500 nm?</p><details><summary>Show solution</summary><p>$1.22\times\frac{5\times10^{-7}}{2.4}=2.5\times10^{-7}$ rad, about 0.05 arcseconds (the Hubble Space Telescope).</p></details></div>
<div class="prob"><p>What thickness of anti-reflection coating ($n=1.38$) cancels reflection of 550 nm light?</p><details><summary>Show solution</summary><p>A quarter wavelength in the coating: $\frac{550}{4\times1.38}\approx100$ nm. The extra path (twice the thickness) is then half a wavelength.</p></details></div>
<div class="prob"><p>X-rays of wavelength 0.154 nm give a first-order Bragg reflection at $\theta=22^\circ$. What is the spacing of the crystal planes?</p><details><summary>Show solution</summary><p>$d=\frac\lambda{2\sin\theta}=\frac{0.154}{2\times0.375}=0.21$ nm.</p></details></div>
</div>
''', ['d2-17'])
