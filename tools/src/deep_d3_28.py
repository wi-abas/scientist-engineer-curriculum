L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-28', 'Advanced', r'''
<p>Gold is famous for doing nothing: it does not tarnish, rust or react with air, which is why ancient gold jewellery still shines. Yet grind gold into particles 3 nanometres across, scatter them on an oxide support, and they catalyse the oxidation of carbon monoxide at room temperature. A suspension of such particles is not even gold-coloured; it is ruby red, the colour of medieval stained glass and of the line on a home pregnancy or COVID test. Same element, completely different behaviour. The reasons are surfaces and size. <b>Surface chemistry</b> studies the boundary where a material meets the world, where catalysis, corrosion, adhesion, wetting and sensing happen. <b>Nanochemistry</b> studies particles so small that most of their atoms sit at that boundary and quantum effects appear. This lesson derives why surfaces cost energy, how much of a nanoparticle is surface, how molecules stick to surfaces, and why small particles change colour.</p>

<h2>Core ideas</h2>

<h3>1. Surfaces cost energy</h3>
<p>An atom inside a solid or liquid is bonded on all sides. An atom at the surface has lost some of its neighbours, so it is less tightly held and has higher energy. Making new surface therefore costs energy, the <b>surface energy</b> or surface tension $\gamma$, in J/m². For water, $\gamma=0.072$ J/m². This is why droplets are round (a sphere has the least surface for its volume), why small particles tend to merge into bigger ones over time, and why surface atoms are the reactive ones: they have spare bonding capacity.</p>
<p>When a drop sits on a solid, three surfaces meet at its edge: solid–vapour, solid–liquid and liquid–vapour. Balancing their tensions along the solid surface at the contact line gives <b>Young's equation</b>, $\gamma_{sv}=\gamma_{sl}+\gamma_{lv}\cos\theta$, where $\theta$ is the contact angle. If the solid prefers being wetted ($\gamma_{sv}$ large), $\cos\theta$ is large and the drop spreads: water on clean glass, $\theta$ near 0°. If not, the drop beads up: water on wax, about 110°. Roughness amplifies the effect: the lotus leaf's micro-bumps trap air, giving contact angles above 150° (superhydrophobic). <b>Surfactants</b> (soaps, detergents, the lung's own surfactant) have a water-loving head and a water-hating tail; they crowd at the water surface and lower its tension, and above a critical concentration they assemble into micelles that carry grease away.</p>

<h3>2. How much of a nanoparticle is surface?</h3>
<p>Treat the outermost 0.25 nm (about one atomic layer) of a sphere of diameter $d$ as "surface". The interior is a sphere of diameter $d-0.5$ nm, so the surface fraction of atoms is</p>
$$f=1-\left(\frac{d-0.5}{d}\right)^3.$$
<p>For $d=50$ nm: $1-0.99^3=3\%$. For 5 nm: $1-0.9^3=27\%$. For 2 nm: 58%. For 1 nm: $1-0.5^3=87.5\%$. Below about 5 nm a particle is mostly surface, and since surface atoms have unsatisfied bonds, the material's chemistry changes. It also gains enormous area per gram. A sphere's area-to-mass ratio is $\frac{6}{\rho d}$; for 5 nm gold ($\rho=19{,}300$ kg/m³) that is $\frac{6}{19{,}300\times5\times10^{-9}}=62$ m²/g. Porous solids go further: activated carbon reaches about 1000 m²/g, and some metal–organic frameworks about 7000 m²/g.</p>

<h3>3. Adsorption and the Langmuir isotherm</h3>
<p>Molecules stick to surfaces in two ways. <b>Physisorption</b> is weak van der Waals attraction (typically 5–40 kJ/mol), reversible, and can build multiple layers. <b>Chemisorption</b> forms real chemical bonds (often 50–500 kJ/mol), usually only one layer, and can break the molecule apart, which is the first step of catalysis.</p>
<p>How much gas covers a surface at pressure $P$? Langmuir assumed a single layer of identical sites. Let $\theta$ be the fraction of sites occupied. Molecules land on empty sites at a rate proportional to the pressure and to the empty fraction: $k_aP(1-\theta)$. They leave at a rate proportional to the occupied fraction: $k_d\theta$. At equilibrium the rates match, so $k_aP(1-\theta)=k_d\theta$, and with $K=\frac{k_a}{k_d}$,</p>
$$\theta=\frac{KP}{1+KP}.$$
<p>At low pressure, $\theta\approx KP$: coverage grows in proportion to pressure. At high pressure, $\theta\to1$: the surface saturates, since there are no empty sites left. With $K=0.5$ atm⁻¹, coverage is 50% at 2 atm but only 91% at 20 atm. The same form describes drugs binding receptors. The BET theory extends the idea to multiple layers and is the standard way to measure surface areas from nitrogen adsorption.</p>

<h3>4. Heterogeneous catalysis: not too strong, not too weak</h3>
<p>In a solid catalyst, reactants adsorb, react on the surface, and products desorb. The <b>Sabatier principle</b> says the best catalyst binds the key intermediates with intermediate strength. Bind too weakly and reactants never stick long enough to react. Bind too strongly and products never leave, poisoning the surface. Plotting activity against binding strength across many metals gives a peaked "volcano plot", with the best catalysts near the top: platinum for hydrogen evolution and fuel cells, iron (and ruthenium) for ammonia synthesis. Active sites are often steps, edges and corners, where atoms have the fewest neighbours. That is part of why nanoparticles, which are mostly edges and corners, are such good catalysts, and why gold becomes active: its low-coordinated surface atoms and their contact with the oxide support bind oxygen and CO, which flat bulk gold does not.</p>

<h3>5. Size changes physics: confinement and plasmons</h3>
<p><b>Quantum confinement.</b> In a semiconductor nanocrystal (a quantum dot) smaller than about 10 nm, electrons and holes are squeezed like a particle in a box, whose energies scale as $\frac1{L^2}$. Shrinking the dot widens the effective band gap, so emission shifts toward blue. CdSe dots glow red at about 6 nm and blue-green at about 2 nm. Size-tuned quantum dots now colour QLED televisions (Nobel Prize 2023).</p>
<p><b>Plasmonics.</b> In metal nanoparticles, the free electrons can slosh back and forth together, like the plasma oscillation of a metal but confined to a tiny sphere. For gold and silver particles of 10–100 nm, this <b>surface plasmon resonance</b> falls in the visible: spherical gold particles absorb strongly near 520 nm (green), so the suspension looks red. Changing size or shape (rods, shells) moves the resonance, and the intense local fields enhance signals in sensing. The coloured line on a lateral-flow test is gold nanoparticles carrying antibodies, captured where the target molecule is present.</p>
<p>Small particles also melt at lower temperatures, because surface atoms are less tightly bound.</p>

<h3>6. Making nanomaterials, and using them in medicine</h3>
<p>Nanoparticles are made <b>bottom-up</b> (colloidal synthesis, where molecules called ligands bind to the growing surface and control size and shape; self-assembly) or <b>top-down</b> (lithography and etching). The ligands also keep particles dispersed and set how they interact with their surroundings. In medicine, lipid nanoparticles deliver mRNA vaccines and siRNA drugs; liposomes change where a drug goes in the body (as in liposomal doxorubicin); iron oxide particles provide MRI contrast and can be heated by magnetic fields. In the bloodstream, proteins coat any particle (the "protein corona"), which largely decides where it goes, and size governs clearance: particles below about 6 nm are filtered by the kidneys, larger ones are captured by the liver and spleen.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: Langmuir coverage</b><p>A gas has $K=0.5$ atm⁻¹ on a catalyst. Find coverage at 0.2, 2 and 20 atm. What pressure gives 90% coverage?</p>
<p>$\theta=\frac{0.1}{1.1}=9\%$; $\frac{1}{2}=50\%$; $\frac{10}{11}=91\%$. For $\theta=0.9$: $KP=\frac{\theta}{1-\theta}=9$, so $P=18$ atm. Going from 50% to 90% coverage takes nine times the pressure: the last empty sites are hard to fill.</p></div>

<div class="ex"><b>Example 2: surface atoms in a catalyst</b><p>A platinum catalyst uses 3 nm particles. Roughly what fraction of the platinum is at the surface, and how does that compare with 30 nm particles?</p>
<p>3 nm: $1-\left(\frac{2.5}{3}\right)^3=1-0.579=42\%$. 30 nm: $1-\left(\frac{29.5}{30}\right)^3=4.9\%$. Smaller particles put about nine times more of the expensive metal to work.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Assuming nanoparticles behave like small pieces of bulk material.</b> Below about 10 nm, surface fraction and quantum effects change their properties.</p>
<p><b>Thinking stronger binding always makes a better catalyst.</b> Too-strong binding poisons the surface (Sabatier principle).</p>
<p><b>Applying Langmuir to multilayer adsorption.</b> It assumes a single layer of identical, independent sites; use BET for multilayers.</p>
<p><b>Confusing quantum-dot and plasmonic colours.</b> Quantum dots emit light at their band gap; metal nanoparticles absorb at their plasmon resonance.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why do surface atoms have higher energy than interior ones?</li>
<li>Derive the surface fraction formula for a sphere with a 0.25 nm surface shell.</li>
<li>Derive the Langmuir isotherm from adsorption and desorption rates.</li>
<li>Explain the Sabatier principle and why it gives a volcano-shaped plot.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Langmuir with $K=0.5$ atm⁻¹: what is the coverage at 2 atm and at 20 atm?</p><details><summary>Show solution</summary><p>$1/2=50\%$; $10/11=91\%$.</p></details></div>
<div class="prob"><p>A CdSe quantum dot emits green. Will a larger dot emit bluer or redder light?</p><details><summary>Show solution</summary><p>Redder: less confinement, smaller effective gap.</p></details></div>
<div class="prob"><p>For a cube of $n^3$ atoms, the surface fraction is roughly $6/n$. Estimate it for $n=10$ and $n=1000$.</p><details><summary>Show solution</summary><p>About 50% (49% exactly: $1-\frac{8^3}{10^3}=0.488$) versus about 0.6%.</p></details></div>
<div class="prob"><p>Estimate the surface fraction of atoms in a 10 nm particle using a 0.25 nm shell.</p><details><summary>Show solution</summary><p>$1-0.95^3=14\%$.</p></details></div>
<div class="prob"><p>Find the specific surface area of 10 nm silica spheres ($\rho=2200$ kg/m³).</p><details><summary>Show solution</summary><p>$\frac{6}{2200\times10^{-8}}=2.7\times10^5$ m²/kg $=270$ m²/g.</p></details></div>
<div class="prob"><p>In the Langmuir model, what happens to coverage if $K$ doubles at low pressure? At very high pressure?</p><details><summary>Show solution</summary><p>Low pressure: $\theta\approx KP$ doubles. High pressure: $\theta\approx1$ either way; the surface is already saturated.</p></details></div>
<div class="prob"><p>Water on a surface has contact angle 120°. Is the surface hydrophilic or hydrophobic, and what does Young's equation say about $\gamma_{sv}$ versus $\gamma_{sl}$?</p><details><summary>Show solution</summary><p>Hydrophobic. $\cos120°=-0.5$, so $\gamma_{sv}=\gamma_{sl}-0.5\gamma_{lv}$: the dry surface has lower energy than the wetted one, so the drop minimises contact.</p></details></div>
<div class="prob"><p>Why do gold nanoparticle suspensions look red?</p><details><summary>Show solution</summary><p>Their surface plasmon resonance absorbs green light near 520 nm; the transmitted light is red.</p></details></div>
</div>
''', ['d3-27', 'd3-4'])
