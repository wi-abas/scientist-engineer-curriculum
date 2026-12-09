L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d10-19', 'Advanced', r'''
<p>A healthy leaf looks green to us, which is almost an accident of which wavelengths our eyes sample. Push just beyond human vision into the near infrared and the same leaf becomes brilliantly reflective: chlorophyll absorbs red light for photosynthesis while the leaf's internal cell structure scatters infrared back out almost completely. Reflectance jumps from about 5% in the red to 45% at 800 nm, an edge so sharp and so specific to living vegetation that a satellite 700 km up can measure plant health from it. Remote sensing is the business of finding such physical signatures and turning photons into numbers about the world, and its limits come from optics, orbital geometry and the atmosphere in between.</p>

<h2>Core ideas</h2>
<p>Three questions decide what any Earth-observing system can do: how fine a detail it resolves, how often it can look, and what physically distinguishes the thing you want from everything else. Each has a quantitative answer.</p>

<h3>1. Passive and active sensing</h3>
<p><b>Passive</b> sensors measure radiation the scene did not get from them: reflected sunlight, or emitted infrared and microwaves. They are cheap in power but depend on illumination and are blocked by cloud, which covers roughly two thirds of the planet at any moment. <b>Active</b> sensors supply their own signal: <b>radar</b> at centimetre wavelengths passes through cloud and rain and works at night, <b>LiDAR</b> times laser pulses to give canopy height and the bare terrain beneath, and <b>altimeters</b> measure sea surface and ice elevation to centimetres. They cost power and complexity, worth paying whenever the measurement must happen regardless of weather or daylight.</p>

<h3>2. Resolution: diffraction sets the floor</h3>
<p>An aperture of diameter $D$ at wavelength $\lambda$ has angular resolution $\theta\approx1.22\lambda/D$, so from altitude $h$ the ground resolution is</p>
$$\Delta x\approx\frac{1.22\,\lambda h}{D}.$$
<p>For $\lambda=0.5$ µm, $h=500$ km and $D=0.3$ m: $\theta=2.03\times10^{-6}$ rad and $\Delta x=1.0$ m. Sub-metre imaging therefore needs a metre-class telescope, which drives the whole spacecraft. Two consequences are worth internalising: resolution scales inversely with aperture, so a factor of two costs a mirror twice as wide and much heavier than that; and it scales with wavelength, so the aperture resolving a metre in visible light resolves twenty metres at 10 µm, which is why thermal imagery is intrinsically coarse.</p>
<p>Radar escapes this bound. A real antenna has hopeless angular resolution at centimetre wavelengths, but as the satellite flies it views each target from many positions, and the returns combine coherently as though from one enormous antenna. For <b>synthetic aperture radar</b> the along-track resolution becomes about $L/2$ for an antenna of length $L$, independent of range. A <em>shorter</em> antenna gives finer resolution, the opposite of optical intuition, because its wider beam keeps each target in view longer.</p>

<h3>3. The four resolutions trade against each other</h3>
<p>Spatial, spectral, temporal and radiometric resolution compete for the same photons: narrow the bands and each receives fewer, so either the pixel grows or the noise rises, and shrinking the pixel has the same effect. Hyperspectral sensors with hundreds of narrow bands therefore have coarse pixels. Revisit follows from geometry: the number of orbits needed to fill the gaps between ground tracks is roughly the Earth's circumference divided by the swath width, so a 290 km swath needs $40{,}075/290=138$ orbits, about 10 days. Two identical satellites halve that and a constellation of dozens gives daily coverage, which is why small-satellite fleets transformed the field even though each sensor is modest.</p>

<h3>4. Spectral signatures, and what radar measures instead</h3>
<p>Materials reflect and absorb characteristically, so a spectrum is a fingerprint. Vegetation's red edge is captured by the <b>normalised difference vegetation index</b></p>
$$\text{NDVI}=\frac{\rho_{NIR}-\rho_{Red}}{\rho_{NIR}+\rho_{Red}}.$$
<p>The ratio form is the point: multiplying both reflectances by a common factor, as changed illumination or thin haze roughly does, leaves NDVI unchanged, so it is far more robust than either band alone. Dense healthy vegetation gives 0.7–0.9, bare soil 0.1–0.2, and water is negative because it absorbs infrared strongly. Beyond vegetation, clays, carbonates and iron oxides have diagnostic shortwave-infrared features that permit mineral mapping, methane absorbs near 2.3 µm, which is how satellites locate large leaks, and thermal emission gives surface temperature through the Planck function. Radar measures something else entirely: geometry and dielectric properties. Smooth surfaces reflect away from the sensor and appear dark, which is why calm water is black and flood mapping through storms is radar's clearest win, while soil moisture raises the return. Because radar records phase as well as amplitude, two passes can be differenced: <b>interferometric SAR</b> detects displacement of millimetres, revealing subsidence over pumped aquifers, volcanic inflation and earthquake deformation.</p>

<h3>5. From radiance to a geophysical number</h3>
<p>What the sensor records is not surface reflectance. <b>Radiometric calibration</b> converts counts to radiance using onboard and vicarious references. <b>Atmospheric correction</b> removes the atmosphere's contribution, since scattering adds path radiance (especially in blue bands) while water vapour and other gases absorb at specific wavelengths; it relies on radiative transfer models driven by estimates of aerosol optical depth and water vapour, and it is the largest error source in most quantitative optical products. <b>Orthorectification</b> places each pixel using orbit, attitude and a terrain model. Then cloud and shadow masking, mosaicking and compositing. Only then is a time series comparable, and <b>validation</b> against ground measurements is what makes it trustworthy. Afterwards the analysis is largely change detection, trend estimation and classification, built on cloud-hosted archives, cloud-optimised formats and tools such as GDAL and xarray.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: what aperture for 30 cm imaging?</b>
<p>Rearranging with $\Delta x=0.3$ m, $\lambda=0.5$ µm and $h=500$ km gives $D=1.22\times0.5\times10^{-6}\times5\times10^{5}/0.3=1.02$ m: a metre-class space telescope, which is why such imagery is expensive. A 300 km orbit would allow $D=0.61$ m, one reason the highest-resolution commercial satellites fly low.</p></div>
<div class="ex"><b>Example 2: NDVI on real numbers, and its limits</b>
<p>A pixel with $\rho_{Red}=0.04$ and $\rho_{NIR}=0.42$ gives NDVI $=0.38/0.46=0.83$: dense healthy vegetation. One with 0.06 and 0.10 gives $0.04/0.16=0.25$: sparse or stressed cover. One with 0.03 and 0.02 gives $-0.20$: water. Now the failure mode: NDVI saturates once the canopy is dense, because extra leaf layers add little further infrared reflectance, so it separates bare ground from forest well and a good forest from an excellent one poorly. Narrow red-edge indices, or structural measurements from LiDAR and radar, are used where that matters.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Comparing top-of-atmosphere values across dates.</b> Without atmospheric correction, a change in haze looks exactly like a change on the ground.</li>
<li><b>Treating radar brightness as optical brightness.</b> Dark in radar means smooth, not dark in colour, and terrain produces shadow, layover and foreshortening.</li>
<li><b>Training a classifier in one region and applying it globally.</b> Atmosphere, phenology, soil background and calibration all shift; validate on independent regions and seasons.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does ground resolution improve with aperture but degrade with wavelength?</li>
<li>Why is synthetic aperture resolution independent of range, and why does a shorter antenna help?</li>
<li>Why is NDVI formed as a ratio rather than a difference?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A thermal sensor works at 10 µm with a 0.4 m aperture from 800 km. Ground resolution?</p><details><summary>Show solution</summary><p>$\Delta x=1.22\times10\times10^{-6}\times8\times10^{5}/0.4=24.4$ m. Twenty times coarser than the same aperture gives in visible light, purely from wavelength, which is why land surface temperature products come at tens to hundreds of metres.</p></details></div>
<div class="prob"><p>A pixel has $\rho_{NIR}=0.45$ and $\rho_{Red}=0.05$. Compute NDVI. What would you suspect if the same place read 0.20 a week later?</p><details><summary>Show solution</summary><p>NDVI $=0.40/0.50=0.80$: dense healthy vegetation. A drop to 0.20 in a week is too fast for most plant stress, so suspect harvest, fire or flooding, or an artefact such as thin cloud, cloud shadow or a different view angle. Check the cloud mask and neighbouring dates first.</p></details></div>
<div class="prob"><p>A satellite has a 185 km swath and makes 14.5 orbits per day. Estimate the global revisit interval.</p><details><summary>Show solution</summary><p>About $40{,}075/185=217$ orbits, so roughly 15 days; real figures are near 16 because of the exact repeat-track geometry. Ground tracks converge toward the poles, so high latitudes are revisited far more often than the equator.</p></details></div>
<div class="prob"><p>Why is SAR the tool of choice for mapping a flood during a cyclone?</p><details><summary>Show solution</summary><p>Microwaves pass through thick cloud and rain and need no sunlight, so acquisition is possible at the peak of the event, and open water is unmistakable because its smooth surface reflects the signal away. The confusions are radar shadow in terrain, smooth dry surfaces such as tarmac and sand, and flooding beneath dense vegetation, which needs longer wavelengths.</p></details></div>
<div class="prob"><p>InSAR shows 25 mm of subsidence per year in one district. What are the plausible causes, and what else would you check?</p><details><summary>Show solution</summary><p>Groundwater or hydrocarbon extraction, tunnelling, consolidation of reclaimed land, or peat drainage. Check whether the pattern matches an aquifer or construction footprint, whether it is seasonal (elastic, recoverable) or monotonic (permanent compaction), whether phase unwrapping errors or atmospheric water vapour could mimic it, and whether levelling or GNSS agree. InSAR measures displacement along the line of sight, so horizontal motion partly aliases into the vertical estimate.</p></details></div>
<div class="prob"><p>A crop model needs surface reflectance but the archive offers top-of-atmosphere reflectance. What does the correction need, and which band suffers most?</p><details><summary>Show solution</summary><p>Estimates of aerosol optical depth and water vapour, the solar and viewing geometry, terrain elevation to set the air mass, and a radiative transfer model. The blue band suffers most, since Rayleigh scattering scales roughly as $\lambda^{-4}$ and blue is about four times more scattered than red, which is also why vegetation indices avoid blue where possible.</p></details></div>
</div>
''', ['d10-18', 'd2-17', 'd7-13'])
