L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-7', 'Core', r'''
<p>Bend a paperclip once and it simply bends. Bend it back and forth twenty times and it snaps, although no single bend came close to breaking it. In 1954 two de Havilland Comet airliners, the world's first jets, broke apart in flight for essentially the same reason: small cracks at window corners grew a little with every pressurisation cycle until the fuselage could no longer hold. The static calculations of the previous lesson said the structure was strong enough, and for one flight it was. <b>Mechanics of materials</b> extends those calculations to how real materials behave over time and with flaws: stress in three dimensions, fatigue, fracture, plasticity and creep. It explains why parts that pass a strength check still fail in service, and how engineers design so that they do not.</p>

<h2>Core ideas</h2>
<p>The previous lesson treated three basic load cases separately: axial pull, bending and twisting, each with its own formula. The figure summarises them. Real parts experience all three at once, and their combined effect at each point must be described properly before we can say when the material will fail.</p>

<h3>1. Stress in three dimensions</h3>
<p>Imagine a tiny cube of material inside a loaded part. Each face can carry a normal stress (pulling or pushing on the face) and two shear stresses (sliding along it). That gives nine numbers, arranged as a 3 × 3 matrix, the <b>stress tensor</b>. Moment balance on the tiny cube forces it to be symmetric ($\tau_{xy}=\tau_{yx}$, otherwise the cube would spin), leaving six independent components.</p>
<p>The numbers depend on how you orient the cube. Rotate it and some shear appears or disappears. There is always one special orientation in which all shear vanishes and only normal stresses remain: these are the <b>principal stresses</b>, and mathematically they are the eigenvalues of the stress tensor (its eigenvectors give the directions). In two dimensions, with stresses $\sigma_x$, $\sigma_y$ and shear $\tau$,</p>
$$\sigma_{1,2}=\frac{\sigma_x+\sigma_y}{2}\pm\sqrt{\left(\frac{\sigma_x-\sigma_y}{2}\right)^2+\tau^2},$$
<p>which is exactly what Mohr's circle draws: a circle with centre at the average stress and radius equal to the maximum shear. Why care? Brittle materials crack perpendicular to the largest principal stress, which is why a piece of chalk twisted in your fingers breaks along a 45° helix. Ductile materials yield by shear, captured by the von Mises criterion. The generalised Hooke's law links all six stress components to six strain components; an isotropic material (same in every direction) needs only two constants, $E$ and $\nu$, while crystals and composites need more. Stored elastic energy per unit volume is $u=\frac12\sigma\varepsilon=\frac{\sigma^2}{2E}$, the energy a crack can feed on.</p>

<h3>2. Fatigue: damage one cycle at a time</h3>
<p>Under repeated loading, local slip at a surface scratch, a sharp corner or an inclusion creates a microscopic crack. Each cycle opens and closes it, extending it a tiny amount, perhaps a nanometre. After millions of cycles the crack is long enough that the remaining section breaks. Peak stresses can be well below yield the whole time. That is why the paperclip snaps, and why fatigue causes most mechanical failures: shafts, springs, aircraft, bridges, implants.</p>
<p>Engineers measure it with <b>S–N curves</b>: stress amplitude against number of cycles to failure, on log scales. Steels show an <b>endurance limit</b>, a stress (roughly half the ultimate strength for a polished specimen) below which life is effectively unlimited. Aluminium has none, so aircraft parts get a finite certified life. Real parts fall below the lab curve: rough surfaces, larger size, notches and corrosion all reduce the endurance limit, sometimes by half.</p>
<p>A steady <b>mean stress</b> on top of the cycling makes things worse, because tension holds the crack open. The <b>Goodman line</b> captures this simply: a part is safe if $\frac{\sigma_a}{S_e}+\frac{\sigma_m}{S_u}\le\frac1n$, where $\sigma_a$ is the alternating amplitude, $\sigma_m$ the mean, $S_e$ the endurance limit, $S_u$ the ultimate strength and $n$ the safety factor. It is a straight line joining "pure cycling at $S_e$" to "pure static load at $S_u$". For mixed loading, <b>Miner's rule</b> adds up damage: each block of $n_i$ cycles at a level whose life is $N_i$ uses up a fraction $n_i/N_i$, and failure is expected when the fractions sum to 1.</p>

<h3>3. Fracture mechanics: why cracks are so dangerous</h3>
<p>A crack is an extreme stress concentration. For an elliptical hole of half-length $a$ and tip radius $\rho$, the stress at the tip is $\sigma\left(1+2\sqrt{a/\rho}\right)$. A 1 mm crack with a tip radius of a micrometre multiplies the stress by about 64. As $\rho$ shrinks toward atomic size this predicts nearly infinite stress, so a different measure is needed.</p>
<p>Griffith's insight was to think about energy. A growing crack releases stored elastic energy from the material around it (roughly a region of size $a$), and it costs energy to create the new crack surfaces. Longer cracks release more energy per unit of growth, so beyond a critical length growth becomes self-sustaining. The bookkeeping is summarised by the <b>stress intensity factor</b></p>
$$K=Y\sigma\sqrt{\pi a},$$
<p>where $Y$ is a geometry factor near 1 (1.12 for an edge crack). Fracture occurs when $K$ reaches the material's <b>fracture toughness</b> $K_{IC}$: about 50–100 MPa√m for tough steels, 25–30 for aluminium alloys, below 1 for glass. Rearranged, the critical crack length is $a_c=\frac1\pi\left(\frac{K_{IC}}{Y\sigma}\right)^2$. This explains why large welded structures such as the Liberty ships of the 1940s could split in two in cold water: their steel became brittle in the cold, its toughness fell, and $a_c$ shrank to the size of an ordinary weld defect.</p>

<h3>4. Crack growth and damage-tolerant design</h3>
<p>A fatigue crack grows at a rate that depends on the cyclic stress intensity $\Delta K=Y\Delta\sigma\sqrt{\pi a}$, following the <b>Paris law</b> $\frac{da}{dN}=C(\Delta K)^m$ with $m\approx3$ for metals. Because $\Delta K$ grows with $\sqrt a$, a crack accelerates as it lengthens: most of the life is spent while it is still tiny. Integrating the law from a detectable size to $a_c$ gives the number of cycles left. Aviation uses this as <b>damage-tolerant design</b>: assume cracks exist, compute how fast they grow, and inspect at intervals shorter than the time to grow from detectable to critical. Pressure vessels aim for "leak before break": a crack should pierce the wall and leak, which is noticed, before it reaches the length for sudden fracture.</p>

<h3>5. Plasticity, creep and viscoelasticity</h3>
<p>Beyond yield, metals deform plastically by dislocation motion, and dislocations tangling with each other make further deformation harder (strain hardening). Plasticity is a safety feature: a ductile part redistributes stress away from a local peak instead of cracking. At high temperature, above about 0.4 of the absolute melting temperature, atoms diffuse fast enough for slow continuous deformation under constant load: <b>creep</b>. For lead ($T_m=600$ K) that threshold is 240 K, below room temperature, which is why old lead roofs sag; for nickel superalloys in jet turbines it is around 700 °C, which the blades must survive for thousands of hours. Polymers and biological tissues are <b>viscoelastic</b>: part spring, part thick liquid. Their stiffness depends on loading rate, a held strain slowly relaxes in stress, and a held load slowly increases strain.</p>

<h3>6. Anisotropy and computation</h3>
<p>Fibre composites are stiff and strong along the fibres and weak across them, so laminates stack plies at 0°, ±45° and 90° to cover all load directions; they can fail by fibre breakage, matrix cracking or delamination (layers peeling apart). For real geometries, <b>finite element analysis</b> (FEA) divides a part into thousands of small elements and solves the elasticity equations numerically. It is only as good as its inputs: check that results stop changing as the mesh is refined, that supports and loads are realistic, and that one hand calculation agrees in a simple region.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: is this crack critical?</b>
<p>A plate under 200 MPa has a 2 mm edge crack ($Y=1.12$). $K_{IC}=30$ MPa√m. Will it fracture? What crack length would?</p>
<p>$K=1.12\times200\times\sqrt{\pi\times0.002}=224\times0.0793=17.8$ MPa√m: below 30, so no fracture yet. $a_c=\frac1\pi\left(\frac{30}{224}\right)^2=\frac{0.0179}{\pi}=0.0057$ m $=5.7$ mm. The crack must not be allowed to grow from 2 to 5.7 mm between inspections.</p></div>
<div class="ex"><b>Example 2: Goodman check on a spring</b>
<p>A steel part has $S_u=600$ MPa and a corrected endurance limit $S_e=200$ MPa. It sees a mean stress of 150 MPa and an alternating amplitude of 100 MPa. Safety factor?</p>
<p>$\frac{100}{200}+\frac{150}{600}=0.5+0.25=0.75=\frac1n$, so $n=1.33$. Without the mean stress it would have been 2; the steady tension cost a third of the margin.</p></div>
<!--fig-->
<div class="ex"><b>Example 3: how many cycles until failure?</b>
<p>A centre crack ($Y=1$) grows from 1 mm to a critical 10 mm under $\Delta\sigma=100$ MPa, with $C=10^{-11}$ and $m=3$ (units of m/cycle and MPa√m). Life?</p>
<p>$\frac{da}{dN}=C(\Delta\sigma)^3\pi^{1.5}a^{1.5}$. Separating and integrating: $N=\frac{2\left(a_0^{-1/2}-a_f^{-1/2}\right)}{C\Delta\sigma^3\pi^{1.5}}$. With $a_0^{-1/2}=31.6$ and $a_f^{-1/2}=10$: numerator $43.2$; denominator $10^{-11}\times10^6\times5.57=5.57\times10^{-5}$. $N\approx7.8\times10^5$ cycles. Growing from 1 to just 2 mm takes $2(31.6-22.4)/5.57\times10^{-5}\approx3.3\times10^5$ cycles, over 40% of the life. Finding cracks early pays.</p></div>
<!--fig-->

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Designing a cyclically loaded part with static strength alone.</b> Fatigue governs anything that vibrates, rotates or is pressurised repeatedly.</li>
<li><b>Using lab S–N data without corrections</b> for surface finish, size, notches and environment.</li>
<li><b>Ignoring mean stress</b> (bolt preload, press fits, residual weld stress).</li>
<li><b>Assuming "no visible crack" means "no crack".</b> Damage-tolerant design assumes the largest crack you could miss is present.</li>
<li><b>Trusting a colourful FEA plot</b> without mesh convergence and a sanity check.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the stress tensor symmetric, and what are its eigenvalues physically?</li>
<li>How can a part fail by fatigue if its peak stress never reaches yield?</li>
<li>Why does a steady tensile mean stress shorten fatigue life?</li>
<li>Why does a crack get more dangerous as it lengthens, in terms of energy?</li>
<li>Why is most of a fatigue crack's life spent while it is small?</li>
<li>Why does lead creep at room temperature while steel does not?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A wide plate has a central crack of total length 10 mm ($a=5$ mm, $Y=1$) under 150 MPa. Find $K$.</p><details><summary>Show solution</summary><p>$K=150\sqrt{\pi\times0.005}=150\times0.125=18.8$ MPa√m.</p></details></div>
<div class="prob"><p>Why does polishing and shot-peening a spring improve its fatigue life?</p><details><summary>Show solution</summary><p>Polishing removes surface scratches where cracks start; shot peening leaves compressive residual stress near the surface, which holds cracks closed and lowers the effective mean stress.</p></details></div>
<div class="prob"><p>Why do plastic brackets sag over months under constant load?</p><details><summary>Show solution</summary><p>Creep: polymers are viscoelastic and many are near or above their creep threshold at room temperature, so strain grows slowly under sustained stress.</p></details></div>
<div class="prob"><p>A point has $\sigma_x=60$, $\sigma_y=20$, $\tau=15$ MPa. Principal stresses and maximum shear?</p><details><summary>Show solution</summary><p>Centre 40, radius $\sqrt{20^2+15^2}=25$: $\sigma_1=65$, $\sigma_2=15$ MPa; maximum in-plane shear 25 MPa.</p></details></div>
<div class="prob"><p>An aluminium alloy has $K_{IC}=25$ MPa√m. Critical crack length at 150 MPa with $Y=1$?</p><details><summary>Show solution</summary><p>$a_c=\frac1\pi(25/150)^2=0.0278/\pi=8.8$ mm.</p></details></div>
<div class="prob"><p>A shaft runs $10^5$ cycles at a level where life is $4\times10^5$, then $2\times10^5$ cycles at a level where life is $10^6$. Using Miner's rule, how many more cycles can it take at the first level?</p><details><summary>Show solution</summary><p>Damage $0.25+0.2=0.45$; remaining $0.55\times4\times10^5=2.2\times10^5$ cycles.</p></details></div>
<div class="prob"><p>With $S_e=200$ and $S_u=600$ MPa and a mean stress of 200 MPa, what alternating amplitude puts the part exactly on the Goodman line?</p><details><summary>Show solution</summary><p>$\sigma_a=S_e(1-\sigma_m/S_u)=200\times\frac23=133$ MPa.</p></details></div>
<div class="prob"><p>Elastic energy stored per cubic metre in steel ($E=200$ GPa) at 200 MPa? In a rubber band at 2 MPa with $E=2$ MPa (assume linear)?</p><details><summary>Show solution</summary><p>Steel: $\frac{(200\times10^6)^2}{2\times200\times10^9}=10^5$ J/m³. Rubber: $\frac{(2\times10^6)^2}{2\times2\times10^6}=10^6$ J/m³. Low stiffness with large strain stores more energy, which is why catapults use rubber.</p></details></div>
</div>
''', ['d9-6', 'd1-39'])
