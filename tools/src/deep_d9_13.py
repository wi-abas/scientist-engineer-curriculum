L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-13', 'Core', r'''
<p>A blacksmith heats a steel blade until it glows orange, then plunges it into water with a hiss. The blade is now so hard that a file skates off it, but drop it on stone and it may shatter. So the smith warms it again, gently, to a straw colour, and it becomes tough enough to survive use while staying hard enough to keep an edge. Nothing was added or removed: the same iron atoms, the same carbon. What changed was how those atoms are arranged, the <b>microstructure</b>. <b>Metallurgy</b> explains how composition and processing control microstructure and therefore properties. <b>Composites</b> take a different route to new properties: combine two materials so each covers the other's weakness. Together they cover most structural materials in machines, vehicles and aircraft.</p>

<h2>Core ideas</h2>
<p>The properties of a metal are set less by which elements it contains than by how its atoms are arranged at the scale of micrometres. The figure contrasts the two strategies of this lesson: controlling a metal's microstructure, and combining materials into a composite.</p>

<h3>1. Phases and phase diagrams</h3>
<p>A <b>phase</b> is a region of material with one uniform structure and composition: a particular crystal arrangement, or a liquid. How much of one element can dissolve in another's crystal depends on temperature, just as more sugar dissolves in hot tea. A <b>phase diagram</b> maps, for each overall composition and temperature, which phases are stable at equilibrium and what composition each has.</p>
<p>Where two phases coexist, how much of each is there? Mass balance answers it. Suppose an alloy of overall composition $C_0$ splits into phase $\alpha$ with composition $C_\alpha$ and phase $\beta$ with $C_\beta$. If a fraction $f$ is $\beta$, the solute must add up: $C_0=(1-f)C_\alpha+fC_\beta$, so</p>
$$f_\beta=\frac{C_0-C_\alpha}{C_\beta-C_\alpha}.$$
<p>This is the <b>lever rule</b>: like a seesaw balanced at $C_0$, the phase whose composition is closer to $C_0$ is the more abundant.</p>

<h3>2. Iron and carbon</h3>
<p>Iron changes crystal structure with temperature. Below 912 °C it is <b>ferrite</b>, body-centred cubic (BCC), soft and ductile. Above that it is <b>austenite</b>, face-centred cubic (FCC). Carbon atoms are small and sit in the gaps between iron atoms. FCC austenite, despite being more densely packed overall, has larger individual gaps, so it dissolves up to 2.1% carbon, while BCC ferrite holds only about 0.02%. Excess carbon in ferrite forms <b>cementite</b>, Fe₃C (6.7% carbon), a hard, brittle compound.</p>
<p>Now cool a steel slowly from austenite. At 727 °C austenite of 0.76% carbon (the <b>eutectoid</b> composition) can no longer exist; it must become ferrite, which holds almost no carbon, plus cementite, which holds a lot. Carbon has only to diffuse short distances, so the two grow side by side as thin alternating plates called <b>pearlite</b>. A 0.4% steel first grows some ferrite above 727 °C, and its remaining austenite, enriched to 0.76%, turns to pearlite. More carbon means more pearlite, more cementite, and a stronger but less ductile steel.</p>

<h3>3. Heat treatment: beating diffusion</h3>
<p>Pearlite forms only if carbon has time to diffuse. Quench austenite in water and the iron lattice switches from FCC toward BCC in microseconds by a shearing motion, trapping the carbon where it was. The carbon has nowhere to fit, so it strains the lattice into a distorted body-centred tetragonal structure: <b>martensite</b>. Those strains block dislocations very effectively, so martensite is extremely hard, and also brittle. That is the blacksmith's quench.</p>
<ul><li><b>Tempering:</b> reheating martensite to 200–600 °C lets some carbon escape into tiny carbide particles, relieving strain. Hardness falls a little; toughness rises a lot. The temperature chooses the balance.</li>
<li><b>Annealing:</b> heat into austenite and cool slowly for coarse pearlite: soft and easy to machine.</li>
<li><b>Case hardening</b> (carburising, nitriding, induction hardening): harden only the surface, leaving a tough core. Gears need a hard surface against wear and a tough core against shock.</li></ul>
<p>A <b>time–temperature–transformation (TTT) diagram</b> shows how long austenite survives at each temperature before transforming. Its curve has a "nose": just below 727 °C the driving force is weak, so transformation is slow; at low temperature diffusion is slow, so it is slow again; in between it is fastest. To get martensite, the cooling must miss the nose. Alloying elements such as chromium, nickel and molybdenum slow diffusion and push the nose to longer times, which increases <b>hardenability</b>: thick sections can be hardened right through, even with gentler quenches that cause less distortion and cracking.</p>

<h3>4. Non-ferrous metals and precipitation hardening</h3>
<p>Aluminium alloys such as 6061-T6 and 7075-T6 are strengthened by <b>precipitation hardening</b>. Heat to dissolve the alloying elements, quench to trap them in solution, then age at a moderate temperature: they cluster into billions of nanometre-sized particles that obstruct dislocations. Age too long or too hot and the particles grow large and few, and strength falls (overageing), which is why welding a heat-treated aluminium part weakens the zone around the weld. Titanium (Ti-6Al-4V) offers high strength per weight and biocompatibility; nickel superalloys keep their strength near 1000 °C in turbine blades; copper and brass conduct; magnesium is lightest.</p>
<p><b>Corrosion:</b> stainless steel contains at least 10.5% chromium, which forms a chromium oxide film a few nanometres thick that seals the surface and repairs itself if scratched. Galvanising coats steel with zinc, which corrodes preferentially and protects exposed steel even at scratches; ships and pipelines use the same idea with sacrificial anodes (cathodic protection). Aluminium is anodised to thicken its natural oxide.</p>

<h3>5. Welding, casting and defects</h3>
<p>Welding melts metal locally; the surrounding <b>heat-affected zone</b> is reheat-treated, perhaps hardened and embrittled, perhaps softened, and shrinkage leaves residual stresses. Castings may contain porosity and inclusions. These defects are where fatigue cracks start, so critical joints are inspected by non-destructive testing: ultrasound, radiography, dye penetrant or magnetic particles.</p>

<h3>6. Composites: stiff fibres in a tough matrix</h3>
<p>Why are fibres so strong? Brittle materials fail from their largest flaw, and a thin fibre a few micrometres across cannot contain a large flaw, so carbon and glass fibres reach 2–5 GPa in tension, far more than the same material in bulk. But fibres alone cannot carry compression or shear and they break one by one. Embedding them in a polymer <b>matrix</b> (usually epoxy) holds them in place, transfers load between them by shear, and protects them.</p>
<p><b>Along the fibres</b>, fibres and matrix stretch together (equal strain), so they act like springs in parallel and their stiffnesses add in proportion to volume fraction: the <b>rule of mixtures</b>, $E_L=V_fE_f+V_mE_m$. <b>Across the fibres</b>, the load passes through fibre and matrix in turn (roughly equal stress), like springs in series, so compliances add: $\frac1{E_T}=\frac{V_f}{E_f}+\frac{V_m}{E_m}$. The soft matrix dominates and $E_T$ is low. To handle loads from several directions, plies are stacked at 0°, ±45° and 90°. Manufacturing includes prepreg layup with autoclave curing, resin transfer moulding, filament winding (pressure vessels) and short-fibre injection moulding. Weaknesses: <b>delamination</b> between plies, impact damage hidden beneath an intact-looking surface, difficult joining and recycling.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: what is in a 0.4% carbon steel?</b>
<p>Slowly cooled, just above 727 °C, the steel is ferrite (0.02% C) plus austenite (0.76% C). Fractions?</p>
<p>Austenite fraction $=\frac{0.4-0.02}{0.76-0.02}=\frac{0.38}{0.74}=0.51$. That austenite becomes pearlite on cooling, so the steel is about 51% pearlite and 49% ferrite. Check: a 0.76% steel gives 100% pearlite, pure iron 0%.</p></div>
<div class="ex"><b>Example 2: stiffness of a carbon-fibre ply</b>
<p>$V_f=0.6$, fibres $E_f=230$ GPa, epoxy $E_m=3.5$ GPa. Longitudinal and transverse stiffness, and the share of load carried by fibres?</p>
<p>$E_L=0.6\times230+0.4\times3.5=138+1.4=139$ GPa. $\frac1{E_T}=\frac{0.6}{230}+\frac{0.4}{3.5}=0.0026+0.1143=0.1169$, so $E_T=8.6$ GPa, 16 times lower. (Real carbon fibres are less stiff across their axis, so measured values are a little lower still.) Under longitudinal load the fibres carry $\frac{138}{139.4}=99\%$ of it: the matrix holds them but hardly carries load.</p></div>
<div class="ex"><b>Example 3: why quench and temper rather than just quench?</b>
<p>A spring steel is quenched to a hardness of 60 HRC, but test springs crack. Tempering at 450 °C brings it to about 45 HRC.</p>
<p>As-quenched martensite has high internal strain and low toughness; small surface flaws grow into cracks. Tempering lets carbon form fine carbides and relieves the strain, trading a quarter of the hardness for a large gain in toughness and fatigue resistance, which a spring needs far more than extreme hardness.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Thinking alloy composition alone sets properties.</b> The same steel can be soft or glass-hard depending on heat treatment.</li>
<li><b>Using the phase diagram for fast cooling.</b> It shows equilibrium; martensite does not appear on it. Use TTT or cooling diagrams.</li>
<li><b>Welding or heating precipitation-hardened aluminium</b> without accounting for lost strength.</li>
<li><b>Using the longitudinal rule of mixtures for transverse loads.</b> Composites are weak across their fibres.</li>
<li><b>Assuming an undamaged-looking composite is undamaged</b> after an impact.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Derive the lever rule from a mass balance.</li>
<li>Why does austenite dissolve far more carbon than ferrite?</li>
<li>Why does quenching produce martensite instead of pearlite, and why is it hard?</li>
<li>What does alloying do to the TTT "nose", and why does that matter for thick parts?</li>
<li>Why do fibre and matrix act like parallel springs along the fibres but series springs across them?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Fraction of pearlite in a slowly cooled 0.2% carbon steel?</p><details><summary>Show solution</summary><p>$\frac{0.2-0.02}{0.74}=0.24$: about 24% pearlite, 76% ferrite.</p></details></div>
<div class="prob"><p>Pearlite is ferrite (0.02% C) plus cementite (6.7% C) at overall 0.76%. What fraction of pearlite is cementite?</p><details><summary>Show solution</summary><p>$\frac{0.76-0.02}{6.7-0.02}=\frac{0.74}{6.68}=0.11$: about 11%.</p></details></div>
<div class="prob"><p>A glass-fibre composite has $V_f=0.5$, $E_f=72$ GPa, $E_m=3$ GPa. Longitudinal and transverse moduli?</p><details><summary>Show solution</summary><p>$E_L=36+1.5=37.5$ GPa. $\frac1{E_T}=\frac{0.5}{72}+\frac{0.5}3=0.1736$, $E_T=5.8$ GPa.</p></details></div>
<div class="prob"><p>Why does stainless steel resist rusting even when scratched?</p><details><summary>Show solution</summary><p>Its chromium forms a thin, adherent oxide film that re-forms in air within moments, sealing the exposed metal.</p></details></div>
<div class="prob"><p>A 7075-T6 aluminium bracket is repaired by welding. Why might it now fail?</p><details><summary>Show solution</summary><p>Welding heat over-ages or dissolves the strengthening precipitates near the weld, so the heat-affected zone loses much of its strength, and residual stresses add to the load.</p></details></div>
<div class="prob"><p>Why can a thick shaft of plain carbon steel come out of a quench hard on the outside but soft in the middle, while a chromium–molybdenum steel hardens through?</p><details><summary>Show solution</summary><p>The core cools more slowly and crosses the TTT nose, forming pearlite. Cr and Mo slow diffusion and shift the nose to longer times, so even the slowly cooled core misses it and becomes martensite.</p></details></div>
<div class="prob"><p>Why does a carbon-fibre bicycle frame need inspection after a crash even if it looks fine?</p><details><summary>Show solution</summary><p>Impact can delaminate plies or crack the matrix internally without visible surface damage, sharply reducing compressive strength.</p></details></div>
<div class="prob"><p>Why are thin glass fibres much stronger than a glass window?</p><details><summary>Show solution</summary><p>Brittle strength is limited by the largest flaw. A fibre a few micrometres thick cannot hold large flaws, so its critical flaw size, and therefore fracture stress, is far better than bulk glass with surface scratches.</p></details></div>
</div>
''', ['d9-12'])
