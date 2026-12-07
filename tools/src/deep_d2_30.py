L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-30', 'Advanced', r'''
<p>Why is the night sky dark? It sounds like a child's question, but it puzzled astronomers for centuries. If the universe were infinite, unchanging and evenly filled with stars, then every line of sight would eventually end on the surface of a star, and the whole sky should blaze as bright as the Sun's surface. Distant stars are fainter, by the inverse-square law, but there are more of them in each distant shell, by exactly the same factor, so they do not fade out. The dark sky is evidence that the universe is <em>not</em> infinitely old and static: light from beyond a certain distance has not had time to reach us, and light from far away is stretched to lower energies by cosmic expansion. <b>Astrophysics</b> applies all of physics (gravity, nuclear physics, thermodynamics, quantum mechanics) to stars and galaxies; <b>cosmology</b> studies the universe as a whole. This lesson shows how a few physical laws let us weigh galaxies, take a star's temperature from across the galaxy, and read the history of the universe from its oldest light.</p>

<h2>Core ideas</h2>

<h3>1. Reading the light</h3>
<p>Almost everything we know about the cosmos arrives as light (now joined by neutrinos and gravitational waves). A hot dense object glows with a blackbody spectrum whose peak wavelength obeys <b>Wien's law</b>, $\lambda_{\max}T=2.9\times10^{-3}$ m·K. The Sun peaks near 500 nm, so its surface is about $\frac{2.9\times10^{-3}}{5\times10^{-7}}=5800$ K. Dark absorption lines at specific wavelengths reveal which elements are present, by their atomic barcodes. If those lines are shifted, the source is moving: a fractional shift $z=\frac{\Delta\lambda}{\lambda}\approx\frac vc$ for speeds well below $c$ (the Doppler effect). Line splitting reveals magnetic fields.</p>
<p><b>Distances</b> are hardest. For nearby stars, use <b>parallax</b>: as Earth moves around the Sun, a near star shifts against the far background. If the shift (half the full wobble) is an angle $p$, then $d=\frac{1\text{ AU}}{p}$ for small angles. Define the <b>parsec</b> as the distance at which $p=1$ arcsecond: $\frac{1.496\times10^{11}\text{ m}}{4.85\times10^{-6}}=3.09\times10^{16}$ m, or 3.26 light-years. Then simply $d[\text{pc}]=\frac{1}{p[\text{arcsec}]}$. Farther out, use <b>standard candles</b>: objects of known true luminosity $L$ (Cepheid variable stars, whose pulsation period reveals their luminosity; type Ia supernovae). Measure the received flux $F$; since light spreads over a sphere, $F=\frac{L}{4\pi d^2}$, which gives $d$.</p>

<h3>2. How a star works: a balance</h3>
<p>A star is a ball of gas held together by its own gravity and held up by pressure. Each layer must be supported by the pressure difference across it: <b>hydrostatic equilibrium</b>. Estimate how hot the core must be. A proton near the centre is bound with energy about $\frac{GMm_p}{R}$; for the gas to resist collapse, its thermal energy $k_BT$ must be comparable. So</p>
$$T\sim\frac{GMm_p}{k_BR}=\frac{6.67\times10^{-11}\times2\times10^{30}\times1.67\times10^{-27}}{1.38\times10^{-23}\times7\times10^8}\approx2\times10^7\text{ K}.$$
<p>The measured central temperature of the Sun is $1.6\times10^7$ K. At these temperatures hydrogen fuses to helium (via tunnelling through the electric barrier), supplying exactly the energy the surface radiates. The balance is self-regulating: if fusion ran too fast, the core would heat, expand, cool and slow down.</p>
<p>The surface radiates as a blackbody, so <b>luminosity</b> is area times the Stefan–Boltzmann flux: $L=4\pi R^2\sigma T^4$. For the Sun ($R=6.96\times10^8$ m, $T=5772$ K, $\sigma=5.67\times10^{-8}$ W/m²K⁴), this gives $3.8\times10^{26}$ W, matching the measured value. Plotting stars' luminosities against surface temperatures (the <b>Hertzsprung–Russell diagram</b>) shows most lie on a band, the <b>main sequence</b>, where they burn hydrogen in their cores.</p>

<h3>3. Mass is destiny</h3>
<p>A star's mass sets everything. More mass means stronger gravity, higher central pressure and temperature, and much faster fusion: on the main sequence, luminosity rises roughly as $L\propto M^{3.5}$. The fuel available grows only as $M$. So lifetime $t\propto\frac{M}{L}\propto M^{-2.5}$. The Sun will last about 10 billion years; a star of 10 solar masses, $10^{-2.5}\approx\frac1{316}$ as long, about 30 million years.</p>
<p>When the core hydrogen runs out, a Sun-like star swells into a red giant, fuses helium to carbon and oxygen, sheds its outer layers, and leaves a <b>white dwarf</b>: an Earth-sized core held up not by heat but by <b>electron degeneracy pressure</b>. The Pauli principle forbids electrons from sharing states, so squeezing them forces them into high-momentum states that push back. This support fails above about 1.4 solar masses (the Chandrasekhar limit). Stars above about 8 solar masses fuse all the way to iron, where fusion stops releasing energy (the peak of the binding-energy curve). The iron core collapses in under a second to a <b>neutron star</b> (about 20 km across, held up by neutron degeneracy and the strong force) or a <b>black hole</b>, while the outer layers explode as a supernova, scattering heavy elements. The calcium in your bones and the iron in your blood were made in stars; much of the gold and platinum comes from neutron-star mergers, as the 2017 merger observed in gravitational waves and light confirmed.</p>

<h3>4. Weighing galaxies: dark matter</h3>
<p>A star orbiting a galaxy's centre at radius $r$ with speed $v$ needs centripetal force supplied by the mass inside its orbit: $\frac{v^2}{r}=\frac{GM(r)}{r^2}$, so $M(r)=\frac{v^2r}{G}$. If most mass were in the bright centre, speeds far out should fall as $\frac{1}{\sqrt r}$, as planets' speeds do. Instead, rotation curves stay <b>flat</b>: $v$ roughly constant out to the galaxy's edge and beyond. Flat $v$ means $M(r)\propto r$: mass keeps growing where there is almost no light. The Sun orbits the Milky Way at 220 km/s at 8 kpc ($2.5\times10^{20}$ m), giving $M=\frac{(2.2\times10^5)^2\times2.5\times10^{20}}{6.67\times10^{-11}}=1.8\times10^{41}$ kg, about $9\times10^{10}$ solar masses inside our orbit alone. Gravitational lensing and the growth of cosmic structure tell the same story: about 85% of all matter is <b>dark matter</b>, which neither emits nor absorbs light and is not any known particle.</p>

<h3>5. The expanding universe</h3>
<p>In the 1920s Lemaître and Hubble found that distant galaxies are redshifted, and that the recession speed is proportional to distance: $v=H_0d$, with $H_0\approx70$ km/s per megaparsec. (Measurements cluster at 67 and 73; the disagreement, the "Hubble tension", is unresolved.) This is what uniform expansion looks like from inside: if every distance grows by the same factor $a(t)$, then every galaxy sees every other receding at a speed proportional to distance, with no centre. Redshift then measures stretching: light emitted when the universe was smaller has its wavelength stretched by $1+z=\frac{a_{\text{now}}}{a_{\text{then}}}$.</p>
<p>Run it backwards. If speeds had been constant, everything was together a time $\frac dv=\frac1{H_0}$ ago. With $H_0=70$ km/s/Mpc $=2.27\times10^{-18}$ s⁻¹, that is $4.4\times10^{17}$ s, or 14 billion years, close to the detailed answer of 13.8.</p>
<p>How does expansion change with time? A Newtonian argument gets the right equation. Consider a sphere of radius $r=a\,x$ in a uniform universe of density $\rho$. A galaxy on its surface has kinetic energy per mass $\frac12\dot r^2$ and potential energy $-\frac{GM}{r}$ with $M=\frac43\pi r^3\rho$. Energy conservation: $\frac12\dot r^2-\frac{4\pi G}{3}\rho r^2=\text{const}$. Divide by $\frac12r^2$, write $H=\frac{\dot a}{a}=\frac{\dot r}{r}$, and the constant becomes $-\frac{kc^2}{a^2}$ (general relativity's spatial curvature):</p>
$$H^2=\frac{8\pi G}{3}\rho-\frac{kc^2}{a^2}+\frac{\Lambda c^2}3.$$
<p>This is the <b>Friedmann equation</b> (the $\Lambda$ term is the cosmological constant, from general relativity). A flat universe ($k=0$, no $\Lambda$) needs the <b>critical density</b> $\rho_c=\frac{3H^2}{8\pi G}=9\times10^{-27}$ kg/m³, about five hydrogen atoms per cubic metre. Observations find the universe is very close to flat, but ordinary matter supplies only about 5% of $\rho_c$, dark matter about 27%, and the remaining 68% is <b>dark energy</b>, which behaves like $\Lambda$ and has made the expansion accelerate for the last several billion years (discovered with type Ia supernovae in 1998).</p>

<h3>6. Evidence for a hot Big Bang</h3>
<p><b>The cosmic microwave background.</b> The early universe was a hot plasma, opaque because free electrons scatter light. As it expanded and cooled to about 3000 K, electrons and nuclei combined into neutral atoms (about 380,000 years after the Big Bang) and light travelled freely. Since then the universe has stretched by $1+z\approx\frac{3000}{2.725}\approx1100$, cooling that light to a 2.725 K blackbody peaking in microwaves, which fills the whole sky. Its tiny temperature variations, about 1 part in $10^5$, are the seeds from which gravity grew galaxies.</p>
<p><b>Helium.</b> In the first minutes, the universe was a nuclear reactor. By the time it was cool enough for nuclei to survive, neutron decay and the slight neutron–proton mass difference had left about one neutron for every seven protons. Almost all neutrons ended up in helium-4 (two protons, two neutrons). Take 2 neutrons and 14 protons: the 2 neutrons pair with 2 protons to make one helium nucleus of mass 4, leaving 12 hydrogen. The helium mass fraction is $\frac{4}{16}=25\%$. The observed primordial value is about 24.5%, a striking success for a calculation that uses nuclear physics measured in laboratories.</p>
<p><b>Olbers' paradox resolved.</b> The universe has a finite age, so we see only light that has had 13.8 billion years to travel; and expansion redshifts distant light to low energies. The dark night sky is a picture of the Big Bang.</p>

<h3>7. New windows</h3>
<p>Over 5,000 <b>exoplanets</b> are known, mostly found by transits (a planet crossing its star blocks a fraction $\left(\frac{R_p}{R_\star}\right)^2$ of the light) and by the star's radial-velocity wobble. A Jupiter crossing the Sun would dim it by about 1%; an Earth, by 0.008%. The James Webb Space Telescope analyses starlight filtered through planetary atmospheres. Gravitational-wave observatories (LIGO, Virgo, KAGRA) hear merging black holes and neutron stars, and neutrino detectors caught a burst from supernova 1987A.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the distance to a galaxy</b><p>A galaxy's hydrogen line, emitted at 656.3 nm, is observed at 671.6 nm. Estimate its distance with $H_0=70$ km/s/Mpc.</p>
<p>$z=\frac{15.3}{656.3}=0.0233$, so $v\approx cz=7000$ km/s. $d=\frac{v}{H_0}=\frac{7000}{70}=100$ Mpc, about 326 million light-years. The light we see left it when the coal forests of the Carboniferous period covered the Earth.</p></div>

<div class="ex"><b>Example 2: weighing the Milky Way</b><p>Gas clouds at 20 kpc from the galactic centre orbit at 220 km/s. How much mass lies inside 20 kpc, and how does it compare with the mass inside the Sun's orbit at 8 kpc?</p>
<p>$M=\frac{v^2r}{G}$ with $r=20\times3.09\times10^{19}=6.2\times10^{20}$ m: $\frac{(2.2\times10^5)^2\times6.2\times10^{20}}{6.67\times10^{-11}}=4.5\times10^{41}$ kg, about $2.2\times10^{11}$ solar masses. With the same speed, mass grows in proportion to radius: $\frac{20}{8}=2.5$ times the mass inside 8 kpc, although very little starlight lies between 8 and 20 kpc.</p></div>

<div class="ex"><b>Example 3: a star's size from its light</b><p>A red giant has surface temperature 3500 K and luminosity 1000 times the Sun's. How big is it?</p>
<p>$L\propto R^2T^4$, so $\frac{R}{R_\odot}=\sqrt{\frac{L/L_\odot}{(T/T_\odot)^4}}=\sqrt{\frac{1000}{(3500/5772)^4}}=\sqrt{\frac{1000}{0.135}}=86$. About 86 solar radii, 0.4 AU: it would engulf Mercury.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Picturing the Big Bang as an explosion from a point into empty space.</b> Space itself expands everywhere; there is no centre and no edge.</p>
<p><b>Treating cosmological redshift as an ordinary Doppler shift at large $z$.</b> $v=cz$ works only for $z\ll1$; at large $z$, $1+z$ measures how much space has stretched.</p>
<p><b>Confusing dark matter with dark energy.</b> Dark matter clumps and pulls; dark energy is smooth and drives accelerated expansion.</p>
<p><b>Thinking white dwarfs are held up by heat.</b> They are supported by electron degeneracy pressure, which does not need temperature.</p>
<p><b>Mixing up parsecs and light-years.</b> 1 pc = 3.26 ly.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why would an infinite, eternal, static universe have a bright night sky?</li>
<li>Derive $d[\text{pc}]=1/p[\text{arcsec}]$ from the geometry of parallax.</li>
<li>Estimate the Sun's core temperature from the balance between gravity and thermal energy.</li>
<li>Why do flat rotation curves imply dark matter?</li>
<li>Derive the Friedmann equation from energy conservation for an expanding sphere.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A star has parallax 0.1″. What is its distance?</p><details><summary>Show solution</summary><p>10 parsecs ≈ 32.6 light-years.</p></details></div>
<div class="prob"><p>A galaxy recedes at 7000 km/s. With $H_0=70$ km/s/Mpc, what is its distance?</p><details><summary>Show solution</summary><p>100 Mpc ≈ 326 million light-years.</p></details></div>
<div class="prob"><p>Estimate the age of the universe as $1/H_0$ for $H_0=70$ km/s/Mpc.</p><details><summary>Show solution</summary><p>$1\text{ Mpc}=3.086\times10^{19}$ km, so $1/H_0=4.4\times10^{17}$ s ≈ 14 Gyr.</p></details></div>
<div class="prob"><p>A star 10 times the Sun's mass: how does its lifetime compare (using $t\propto M^{-2.5}$)?</p><details><summary>Show solution</summary><p>$10^{-2.5}\approx\frac1{316}$: about 30 million years versus the Sun's 10 billion.</p></details></div>
<div class="prob"><p>A star's spectrum peaks at 290 nm. What is its surface temperature?</p><details><summary>Show solution</summary><p>$T=\frac{2.9\times10^{-3}}{2.9\times10^{-7}}=10{,}000$ K, a hot blue-white star.</p></details></div>
<div class="prob"><p>Two identical standard candles: one appears 100 times fainter than the other, which is 50 pc away. How far is the faint one?</p><details><summary>Show solution</summary><p>Flux $\propto\frac1{d^2}$, so 100 times fainter means 10 times farther: 500 pc.</p></details></div>
<div class="prob"><p>A planet causes a 0.5% dip when it transits a Sun-sized star. Estimate its radius.</p><details><summary>Show solution</summary><p>$\left(\frac{R_p}{R_\star}\right)^2=0.005$, so $R_p=0.071R_\odot=0.071\times696{,}000\approx49{,}000$ km, about 0.7 Jupiter radii.</p></details></div>
<div class="prob"><p>The CMB was released at about 3000 K. What redshift is that, and what would the CMB temperature be when the universe is twice its present size?</p><details><summary>Show solution</summary><p>$1+z=\frac{3000}{2.725}\approx1100$. Temperature scales as $\frac1a$: 1.36 K.</p></details></div>
</div>
''', ['d2-20', 'd2-23', 'd2-17'])
