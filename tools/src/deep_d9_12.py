L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-12', 'Core', r'''
<p>Walk into a bicycle shop and you will find frames of steel, aluminium, titanium and carbon fibre, all selling side by side. If one material were simply "best", the others would have vanished. Each wins on some combination of stiffness, strength, weight, cost, comfort and durability, and the right choice depends on what the frame must do. Choosing materials is one of the most consequential engineering decisions: it sets a part's weight, strength, stiffness, cost, manufacturability, corrosion resistance, biocompatibility and environmental impact. This lesson explains why the material families behave so differently and shows a systematic way, the Ashby method, to choose among them.</p>

<h2>Core ideas</h2>
<p>Material properties span enormous ranges: stiffness varies by a factor of a million from foams to diamond. The figure compares Young's modulus across common materials, and the rest of this lesson explains where those differences come from and how to choose among them.</p>

<h3>1. Material families</h3>
<table><tr><th>Family</th><th>Typical traits</th><th>Examples</th></tr>
<tr><td>Metals</td><td>stiff, strong, tough, ductile, conductive; heavy, can corrode</td><td>steels, aluminium, titanium, copper</td></tr>
<tr><td>Polymers</td><td>light, cheap, easy to shape, insulating; low stiffness, creep, temperature-limited</td><td>PE, PP, nylon, PEEK, silicone</td></tr>
<tr><td>Ceramics and glasses</td><td>hard, stiff, heat- and corrosion-resistant; brittle</td><td>alumina, zirconia, silicon carbide, glass</td></tr>
<tr><td>Composites</td><td>tailored high stiffness and strength per weight; anisotropic, costly</td><td>CFRP, GFRP, wood</td></tr>
<tr><td>Elastomers and foams</td><td>large elastic strain, cushioning</td><td>rubber, PU foam</td></tr></table>

<h3>2. Why the families differ: structure sets properties</h3>
<p><b>Stiffness comes from bonds.</b> Young's modulus measures how hard it is to stretch the bonds between atoms. Strong covalent and ionic bonds (ceramics, diamond) give $E$ of 300–1000 GPa; metallic bonds 50–400 GPa. In polymers, stretching pulls on the weak van der Waals forces between long chains, not on the strong bonds along them, so $E$ is only 1–4 GPa. Because bond stiffness is hard to change, $E$ is barely affected by alloying or heat treatment: all steels have $E\approx200$ GPa.</p>
<p><b>Strength comes from defects.</b> A perfect metal crystal would need a huge stress to shear, but real metals contain <b>dislocations</b>, line defects that let one plane of atoms slip over the next a row at a time, like moving a rug by pushing a ripple along it. That is why metals yield at a small fraction of their theoretical strength, and also why they are ductile. Anything that obstructs dislocations makes the metal stronger: foreign atoms in solution (alloying), other dislocations (cold work), grain boundaries (smaller grains), and tiny hard particles (precipitation hardening). Steels are additionally hardened by quenching and tempering. Ceramics have bonds that resist dislocation motion almost completely, so they cannot yield; they are very hard but crack instead, which is brittleness. Polymers' properties depend on chain length, crystallinity, crosslinking and whether they are above or below their <b>glass transition</b> temperature, where they change from glassy to rubbery.</p>

<h3>3. Material indices: turning a design goal into a formula</h3>
<p>Ashby's method starts by writing down the <b>function</b> (what the part does), the <b>constraints</b> (what it must achieve), the <b>objective</b> (what to minimise, often mass or cost) and the <b>free variables</b> (dimensions you may change).</p>
<p><b>A light, stiff tie</b> (a rod in tension) of length $L$ must have stiffness $S=EA/L$. Free variable: area $A$. Mass $m=\rho AL$. From the constraint, $A=SL/E$, so $m=SL^2\frac{\rho}{E}$. $S$ and $L$ are fixed by the design, so the mass depends on the material only through $\rho/E$: choose the material with the largest $E/\rho$.</p>
<p><b>A light, stiff beam</b> of square cross-section $b\times b$ is different. Its stiffness is $S\propto\frac{EI}{L^3}$ with $I=b^4/12$, and its mass is $m=\rho b^2L$. Eliminate $b$: $b^2=\frac{m}{\rho L}$, so $S\propto\frac{E m^2}{\rho^2L^5}$ and $m\propto\sqrt{SL^5}\,\frac{\rho}{E^{1/2}}$. Now the index to maximise is $E^{1/2}/\rho$. The square root appears because a beam made of a less stiff material can be made a bit thicker, and thickness pays off as its fourth power in $I$ but only as its square in mass. Low-density materials therefore gain. For a flat panel of fixed width, the same reasoning gives $E^{1/3}/\rho$, and for strength-limited beams $\sigma_f^{2/3}/\rho$.</p>

<h3>4. The Ashby procedure</h3>
<ol><li>Translate requirements into function, constraints, objective and free variables.</li>
<li>Derive the material index, as above.</li>
<li><b>Screen</b>: remove materials that fail hard constraints (maximum temperature, corrosion, electrical insulation, cost).</li>
<li><b>Rank</b> by the index on <b>Ashby charts</b>: log–log plots of one property against another, where lines of constant index are straight. Materials above the line beat those below.</li>
<li><b>Document</b>: check supporting information such as manufacturability, availability, joining, standards and track record.</li></ol>

<h3>5. Special requirements</h3>
<p>Many choices are dominated by constraints rather than by an index. Implants need <b>biocompatibility</b> (titanium, cobalt–chromium, PEEK, medical-grade silicone), proven by ISO 10993 testing. Food contact and sterilisation (autoclave steam, gamma radiation) exclude many polymers. Two different metals touching in a wet environment form a battery, and the less noble one corrodes fast: <b>galvanic corrosion</b>, which is why steel bolts in aluminium need insulating washers. Increasingly, designers also weigh <b>embodied carbon</b> (the CO₂ emitted to make a kilogram) and recyclability.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: ranking materials for a stiff tie and a stiff beam</b>
<p>Data ($E$ in GPa, $\rho$ in Mg/m³): steel 210, 7.8; aluminium 70, 2.7; quasi-isotropic CFRP 70, 1.6; spruce along the grain 10, 0.45.</p>
<p>Tie index $E/\rho$: steel 26.9, aluminium 25.9, CFRP 43.8, spruce 22.2. For ties, steel and aluminium are almost equal and CFRP wins. Beam index $E^{1/2}/\rho$: steel 1.86, aluminium 3.10, CFRP 5.23, spruce 7.03. For beams, the ranking changes completely: the light materials win, and humble spruce beats carbon fibre. That is why early aircraft spars were spruce and why aluminium replaced steel in aircraft.</p></div>
<!--fig-->
<div class="ex"><b>Example 2: how much lighter?</b>
<p>A steel beam weighs 10 kg. What would an aluminium beam of equal stiffness and length weigh (square section, free size)?</p>
<p>Mass scales as $\rho/E^{1/2}$, i.e. inversely with the index: $10\times\frac{1.86}{3.10}=6.0$ kg. It would be thicker: $b\propto E^{-1/4}$ for fixed stiffness, so $b_{Al}/b_{steel}=3^{1/4}=1.32$.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Comparing raw properties instead of the right index.</b> "Steel is stiffer than aluminium" is true but misleading for a light beam.</li>
<li><b>Using the wrong index</b> for the loading: tie, beam and panel give different winners.</li>
<li><b>Expecting heat treatment to change stiffness.</b> It changes strength; $E$ barely moves.</li>
<li><b>Forgetting constraints</b> such as temperature, corrosion and manufacturing until late in the design.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why are polymers so much less stiff than metals?</li>
<li>Why are real metals far weaker than perfect crystals would be, and how does alloying help?</li>
<li>Derive the index for a light, stiff tie.</li>
<li>Why does the beam index favour low-density materials more than the tie index does?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Titanium has $E=110$ GPa and $\rho=4.5$ Mg/m³. Compute its tie and beam indices and compare with aluminium.</p><details><summary>Show solution</summary><p>$E/\rho=24.4$, $E^{1/2}/\rho=2.33$. Aluminium (25.9, 3.10) wins on both for stiffness per weight; titanium is chosen for strength, fatigue, temperature or corrosion.</p></details></div>
<div class="prob"><p>For a light, stiff panel ($E^{1/3}/\rho$), compare steel and aluminium.</p><details><summary>Show solution</summary><p>Steel $210^{1/3}/7.8=5.94/7.8=0.76$; aluminium $70^{1/3}/2.7=4.12/2.7=1.53$. Aluminium is twice as good, which is why car bonnets and aircraft skins favour it.</p></details></div>
<div class="prob"><p>Why can't you make a steel part stiffer by heat-treating it?</p><details><summary>Show solution</summary><p>Stiffness comes from interatomic bond stiffness, which heat treatment does not change. Heat treatment changes the microstructure that obstructs dislocations, i.e. strength.</p></details></div>
<div class="prob"><p>A stainless steel screw is used in an aluminium boat fitting. What problem might arise and how is it avoided?</p><details><summary>Show solution</summary><p>Galvanic corrosion: in seawater the aluminium corrodes preferentially near the screw. Use insulating sleeves or washers, sealant, or a compatible fastener.</p></details></div>
<div class="prob"><p>Write the function, constraint, objective and free variable for a bicycle handlebar designed to be light and not to bend much.</p><details><summary>Show solution</summary><p>Function: beam in bending. Constraint: stiffness $S$ and length fixed. Objective: minimum mass. Free variable: cross-section size. Index: $E^{1/2}/\rho$ (or, for a tube of fixed diameter with free wall thickness, $E/\rho$).</p></details></div>
<div class="prob"><p>Why are ceramics hard but brittle?</p><details><summary>Show solution</summary><p>Their directional ionic and covalent bonds resist dislocation motion, so they cannot deform plastically. That resists indentation (hardness) but means a crack cannot be blunted by yielding, so they fracture.</p></details></div>
</div>
''', ['d3-27', 'd9-6'])
