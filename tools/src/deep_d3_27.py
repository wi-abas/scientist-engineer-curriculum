L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-27', 'Advanced', r'''
<p>The graphite in a lithium-ion battery's negative electrode can store at most 372 milliamp-hours of charge per gram. Silicon, in principle, can store about 3,600, nearly ten times more. So why is every phone battery still mostly graphite? Because silicon swells to almost four times its volume as it absorbs lithium, cracks itself apart, and dies after a few dozen cycles. Both numbers, the capacity and the swelling, follow from the atomic structure. <b>Materials chemistry</b> designs and makes substances with useful properties (battery electrodes, solar absorbers, catalysts, semiconductors, magnets, ceramics, porous frameworks and biomaterials) by linking atomic structure to bulk performance. This lesson shows how bonding sets the basic properties, how materials are made and checked, and how to calculate a key performance number from a chemical formula.</p>

<h2>Core ideas</h2>

<h3>1. Bonding sets the basics</h3>
<p>The type of bonding largely decides how a material behaves.</p>
<ul><li><b>Metallic</b> bonding (a sea of shared electrons around positive ions) is non-directional, so layers of atoms can slide past each other without breaking the bonding: metals conduct, and they bend before they break.</li>
<li><b>Ionic and covalent</b> solids (ceramics such as alumina, silicon carbide, glass) have strong, often directional bonds: hard, high-melting and usually insulating, but brittle.</li>
<li><b>Molecular solids</b> are held by weak forces between molecules: soft and low-melting.</li>
<li><b>Polymers</b> combine strong bonds along chains with weak forces between them.</li></ul>
<p>Why are metals ductile and ceramics brittle? Real crystals deform by moving <b>dislocations</b>, line defects where an extra half-plane of atoms ends. A dislocation glides by breaking and remaking one row of bonds at a time, far easier than shearing a whole plane at once. In a metal this happens readily because the bonds do not care about direction. In an ionic crystal, sliding one row of ions past another brings like charges face to face, and directional covalent bonds resist bending, so dislocations barely move. Stress then concentrates at the tip of any tiny crack, which runs straight through: the material shatters.</p>

<h3>2. Fine-tuning: defects, dopants and grains</h3>
<p>Composition and microstructure tune properties further. Adding a little carbon to iron produces steel: carbon atoms wedge into gaps in the iron lattice and pin dislocations, making the metal much stronger. Doping a semiconductor with one atom per million changes its conductivity a millionfold. Removing some oxygen from an oxide (oxygen vacancies) creates active sites for catalysis and pathways for ion conduction in fuel cells. Smaller crystal grains make metals stronger, because grain boundaries block dislocations. Most engineering is control of defects.</p>

<h3>3. Making materials</h3>
<ul><li><b>Solid-state reactions:</b> grind powders together and heat them for hours so atoms diffuse and react (ceramics, many battery cathodes). Simple, but slow and coarse-grained.</li>
<li><b>Solution methods:</b> sol–gel (build an oxide network from dissolved precursors), hydrothermal or solvothermal synthesis (heat in a sealed vessel; zeolites and MOFs), precipitation, and colloidal synthesis of nanoparticles with controlled size.</li>
<li><b>Vapour deposition:</b> chemical vapour deposition (CVD), atomic layer deposition (ALD, one atomic layer per cycle, essential for chips), sputtering and molecular beam epitaxy for thin films.</li>
<li><b>Electrodeposition, 3D printing and self-assembly.</b></li></ul>

<h3>4. Checking what you made</h3>
<p><b>X-ray diffraction</b> (XRD) identifies the crystal phase: Bragg's law turns peak angles into lattice spacings, which are compared with reference patterns. Peak <em>width</em> also carries information. Small crystallites have fewer planes to make reflections sharp, so their peaks broaden. The Scherrer equation estimates crystallite size: $\tau\approx\frac{0.9\lambda}{\beta\cos\theta}$, with $\beta$ the peak width in radians. With copper X-rays ($\lambda=0.154$ nm), a peak at $2\theta=40°$ ($\theta=20°$) that is 0.5° wide ($\beta=0.0087$ rad) gives $\tau=\frac{0.139}{0.0087\times0.94}\approx17$ nm. Electron microscopy shows the material directly (SEM for surfaces and particle shapes, TEM down to individual atomic columns). XPS reveals surface composition and oxidation states; Raman spectroscopy, bonding; thermal analysis (TGA for mass loss, DSC for heat flow) shows decomposition and phase changes; gas adsorption (BET) measures surface area.</p>

<h3>5. Calculating a battery's capacity from its formula</h3>
<p>In a lithium-ion battery, lithium ions shuttle between two host materials while electrons flow through the external circuit. Each lithium that moves carries one electron's worth of charge. One mole of electrons is the Faraday constant, $F=96{,}485$ C, and 1 mAh $=3.6$ C. So a material of molar mass $M$ (g/mol) that can exchange $n$ lithium per formula unit has a theoretical specific capacity</p>
$$Q=\frac{nF}{3.6M}\ \text{mAh/g}.$$
<ul><li><b>Graphite</b> forms LiC₆: one lithium per six carbons, $M=72.06$, so $Q=\frac{96{,}485}{3.6\times72.06}=372$ mAh/g.</li>
<li><b>Silicon</b> forms Li₁₅Si₄: 3.75 lithium per silicon, $M=28.09$, so $Q=\frac{3.75\times96{,}485}{3.6\times28.09}\approx3{,}580$ mAh/g. But those extra atoms must fit somewhere, and the silicon swells by about 280%, pulverising itself. Current batteries blend a little silicon into graphite.</li>
<li><b>LiCoO₂</b> ($M=97.87$): 274 mAh/g in theory, but removing more than about half the lithium destabilises the layered structure, so about 140–180 is used in practice.</li>
<li><b>LiFePO₄</b> ($M=157.8$): 170 mAh/g, nearly all usable.</li></ul>
<p>Energy is charge times voltage. LiFePO₄ runs at about 3.4 V against graphite, LiCoO₂ at about 3.9 V, so per gram of cathode LiCoO₂ (used at 150 mAh/g) stores about $150\times3.9=585$ mWh/g and LiFePO₄ (160 mAh/g) about $160\times3.4=544$ mWh/g. Why accept LiFePO₄'s lower energy? Its oxygen is locked in strong P–O bonds of phosphate groups, so it does not release oxygen when overheated and resists thermal runaway; it also avoids cobalt. Safety, cost and lifetime matter as much as capacity.</p>

<h3>6. Other key families</h3>
<ul><li><b>Photovoltaics:</b> silicon (1.1 eV gap), CdTe, and metal-halide perovskites such as CH₃NH₃PbI₃ (gap about 1.5–1.6 eV), cheap to make from solution and highly efficient, but damaged by moisture and heat.</li>
<li><b>Catalysts:</b> supported metal nanoparticles, zeolites, single-atom catalysts, electrocatalysts for splitting water and reducing CO₂.</li>
<li><b>Porous materials:</b> zeolites and metal–organic frameworks for gas storage, separation and carbon capture, with internal surface areas of thousands of square metres per gram.</li>
<li><b>2D materials:</b> graphene, MoS₂, hexagonal boron nitride.</li>
<li><b>Biomaterials:</b> hydroxyapatite (the mineral of bone), titanium alloys for implants, hydrogels.</li></ul>

<h3>7. Discovering materials faster</h3>
<p>The space of possible compositions is enormous. High-throughput density functional theory calculations, collected in databases such as the Materials Project, predict stability, band gaps and voltages for hundreds of thousands of compounds before anyone makes them. Machine-learning models trained on those data screen millions more. "Self-driving labs" close the loop: robots synthesise and test candidates, and Bayesian optimisation picks the next experiment. Predictions still need experimental confirmation, since many computed "stable" materials cannot easily be made.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: capacity of a cathode</b><p>Find the theoretical capacity of LiMn₂O₄ ($M=180.8$ g/mol, one lithium exchanged).</p>
<p>$Q=\frac{96{,}485}{3.6\times180.8}=148$ mAh/g. Its manganese is cheap and its 3D spinel structure lets lithium move quickly, so it is used where high power matters, despite modest capacity.</p></div>

<div class="ex"><b>Example 2: crystallite size from XRD</b><p>After longer heating, the same peak at $2\theta=40°$ narrows to 0.25°. What happened?</p>
<p>$\tau=\frac{0.9\times0.154}{0.00436\times0.94}\approx34$ nm, twice the earlier 17 nm. The crystallites grew during heating; halving the width doubles the size estimate.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Treating theoretical capacity as usable capacity.</b> Structural stability often limits how much lithium can be cycled.</p>
<p><b>Reading XRD peak width as instrument noise.</b> Broadening carries information about crystallite size and strain (after subtracting instrumental width).</p>
<p><b>Judging a material by one number.</b> Battery choices trade energy against safety, cost, lifetime and power.</p>
<p><b>Assuming computed stability means it can be made.</b> Synthesis routes and kinetics decide what actually forms.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Explain, in terms of dislocations and bonding, why metals bend and ceramics shatter.</li>
<li>Derive the specific capacity formula $Q=\frac{nF}{3.6M}$.</li>
<li>Why does silicon's high capacity come with a mechanical problem?</li>
<li>What does XRD peak broadening tell you, and why?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why are ceramics brittle while metals are ductile?</p><details><summary>Show solution</summary><p>Metals' non-directional bonding lets dislocations glide; in ceramics, shifting ions brings like charges together and directional covalent bonds resist slip, so cracks propagate instead.</p></details></div>
<div class="prob"><p>Which technique tells you whether your synthesised powder is the intended crystal phase?</p><details><summary>Show solution</summary><p>Powder X-ray diffraction, compared with the reference pattern.</p></details></div>
<div class="prob"><p>Why is LiFePO₄ considered safer than LiCoO₂ for batteries?</p><details><summary>Show solution</summary><p>Strong P–O bonds hold oxygen in the structure, so it resists oxygen release and thermal runaway; it also avoids cobalt.</p></details></div>
<div class="prob"><p>Calculate the theoretical capacity of graphite (LiC₆).</p><details><summary>Show solution</summary><p>$\frac{96{,}485}{3.6\times72.06}=372$ mAh/g.</p></details></div>
<div class="prob"><p>A sodium-ion cathode NaFePO₄ ($M=173.8$) exchanges one sodium. Find its theoretical capacity and compare with LiFePO₄.</p><details><summary>Show solution</summary><p>$\frac{96{,}485}{3.6\times173.8}=154$ mAh/g, a little lower than LiFePO₄'s 170 because sodium is heavier, but sodium is abundant and cheap.</p></details></div>
<div class="prob"><p>An XRD peak at $2\theta=30°$ is 0.3° wide. Estimate the crystallite size ($\lambda=0.154$ nm).</p><details><summary>Show solution</summary><p>$\beta=0.00524$ rad, $\cos15°=0.966$: $\tau=\frac{0.139}{0.00524\times0.966}\approx27$ nm.</p></details></div>
<div class="prob"><p>A cell has 2.5 Ah capacity at an average 3.6 V. How much energy does it store, in Wh and kJ?</p><details><summary>Show solution</summary><p>$2.5\times3.6=9$ Wh $=9\times3600=32.4$ kJ.</p></details></div>
<div class="prob"><p>Why does adding carbon to iron make it stronger?</p><details><summary>Show solution</summary><p>Carbon atoms sit in gaps in the iron lattice and distort it, pinning dislocations so they cannot glide easily; more stress is needed to deform the metal.</p></details></div>
</div>
''', ['d3-18', 'd2-25'])
