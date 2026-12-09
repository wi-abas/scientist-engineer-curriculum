L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-6', 'Core', r'''
<p>Lay a wooden plank flat across two bricks and stand on it: it sags alarmingly. Turn the same plank on its edge and it barely moves. Same wood, same weight, same span; the only change is orientation, yet the stiffness changes sixteen-fold for a typical joist. Why? Answering that question needs the ideas of this lesson: stress, strain, and how a beam shares its load across its depth. Statics tells you the forces acting on a part. <b>Strength of materials</b> takes the next step: will the part break or permanently bend, and how much will it deflect? It turns free-body diagrams into the sizes of beams, shafts, bolts and brackets.</p>

<h2>Core ideas</h2>
<p>A material responds to load by stretching a little, and the curve relating how hard it is pulled to how much it stretches is its fingerprint. The figure shows that curve for a ductile steel, with the elastic straight line, the yield point and the final fracture.</p>

<h3>1. Stress and strain: why divide by area</h3>
<p>Hang 1 kN from a rod of 10 mm² cross-section and from a rod of 100 mm². The thicker rod is like ten thin rods side by side, each carrying a tenth. What decides whether the material fails is the force per unit area, the <b>stress</b> $\sigma=F/A$, measured in pascals (1 MPa = 1 N/mm²). Similarly, a long rod stretches more than a short one under the same stress, because every centimetre stretches the same fraction. That fraction is the <b>strain</b> $\varepsilon=\Delta L/L$ (dimensionless). Stress and strain remove the size of the part and leave a property of the material.</p>
<p>For small strains most solids obey <b>Hooke's law</b>, $\sigma=E\varepsilon$, where Young's modulus $E$ measures stiffness: about 200 GPa for steel, 70 GPa for aluminium, 10 GPa for wood, 2 GPa for nylon. Combining the three definitions gives the stretch of a bar: $\delta=\varepsilon L=\frac{\sigma L}{E}=\frac{FL}{AE}$. A bar stretched lengthwise also gets thinner; the ratio of sideways to lengthwise strain is <b>Poisson's ratio</b> $\nu$, about 0.3 for metals. Forces that slide one layer over another produce <b>shear stress</b> $\tau=V/A$ and shear strain, related by the shear modulus $G=\frac{E}{2(1+\nu)}$.</p>

<h3>2. The stress–strain curve</h3>
<p>Pull a steel specimen and plot stress against strain. First a straight line of slope $E$: bonds between atoms stretch like springs, and unloading returns the bar to its original length. At the <b>yield strength</b> $\sigma_y$, planes of atoms start slipping past each other (dislocation motion) and the deformation becomes permanent. Where yield is gradual it is defined by the 0.2% offset rule: the stress that leaves 0.2% permanent strain. Beyond yield the metal <b>strain-hardens</b> to the <b>ultimate tensile strength</b>, then a neck forms and it fractures. <b>Ductile</b> materials (steel, aluminium, copper) stretch a lot before breaking, warning you first. <b>Brittle</b> ones (glass, cast iron, ceramics) fracture suddenly with almost no plastic strain, so designers treat them more conservatively.</p>
<p>Design keeps working stresses below the limit by a <b>factor of safety</b>: $n=\frac{\text{strength}}{\text{actual stress}}$, typically 1.5 to 3 for well-understood loads, more when loads, materials or consequences are uncertain.</p>

<h3>3. Bending: deriving $\sigma=My/I$</h3>
<p>A beam carries load by bending. Cut it anywhere and the internal forces there reduce to a <b>shear force</b> $V$ and a <b>bending moment</b> $M$, found by statics on one side of the cut. Plotting them along the beam (shear and moment diagrams) shows where $M$ is largest; for a simply supported beam with a central load $F$ over span $L$, $M_{max}=FL/4$ at the middle.</p>
<p>Now the key step. Experiments show that cross-sections that are flat before bending stay flat, merely tilting. So when the beam curves with radius $\rho$, a fibre at distance $y$ above the middle shortens (or lengthens below) in proportion to $y$: $\varepsilon=-y/\rho$. The middle surface, the <b>neutral axis</b>, does not change length. By Hooke, stress is also proportional to $y$: $\sigma=-Ey/\rho$. Each fibre's force $\sigma\,dA$ has a lever arm $y$, so the total moment is</p>
$$M=\int\frac{E}{\rho}y^2\,dA=\frac{E}{\rho}I,\qquad I=\int y^2\,dA.$$
<p>Eliminate $E/\rho$ and you get the flexure formula $\sigma=\frac{My}{I}$ (magnitude), largest at the outer fibres $y=c$. $I$ is the <b>second moment of area</b>. For a rectangle of width $b$ and height $h$, $I=\frac{bh^3}{12}$. Now the plank puzzle is clear: height appears cubed because material far from the neutral axis counts twice, once because it is strained more and once because it has a longer lever arm. A 50 × 200 mm joist on edge has $(200/50)^2=16$ times the $I$ it has lying flat. I-beams take this to the limit: most metal sits in flanges far from the middle, where it works hardest.</p>

<h3>4. Deflection</h3>
<p>Integrating the curvature $1/\rho=M/(EI)$ along the beam gives its deflected shape. Two standard results: a cantilever with end load $F$ deflects $\delta=\frac{FL^3}{3EI}$; a simply supported beam with central load $\frac{FL^3}{48EI}$. The $L^3$ is striking: double the span and deflection rises eightfold. Stiffness depends on $E$ (material) times $I$ (shape), which is why engineers speak of a beam's "$EI$".</p>

<h3>5. Torsion</h3>
<p>A shaft transmitting torque $T$ twists. By the same reasoning as bending (sections stay flat and rotate), shear strain and stress grow linearly with radius: $\tau=\frac{Tr}{J}$ with polar moment $J=\frac{\pi d^4}{32}$ for a solid shaft, and twist angle $\phi=\frac{TL}{GJ}$. Since the core near the axis carries little stress, removing it costs little: hollow shafts give more stiffness and strength per kilogram, which is why drive shafts and bicycle frames are tubes.</p>

<h3>6. Combined stress, concentrations and buckling</h3>
<p>Real parts see several loads at once, so stresses combine. The <b>principal stresses</b> are the largest and smallest normal stresses at a point, found with Mohr's circle or as eigenvalues of the stress tensor. For ductile metals, yield is predicted by the <b>von Mises</b> criterion; for the common case of one normal stress plus shear, $\sigma_{vm}=\sqrt{\sigma^2+3\tau^2}$, and yield starts when $\sigma_{vm}$ reaches $\sigma_y$. Brittle materials fail when the maximum principal stress reaches their strength.</p>
<p><b>Stress concentrations:</b> force "flows" through a part like water in a channel; around a hole or sharp notch the flow lines crowd together and the local stress rises by a factor $K_t$, about 3 at the edge of a small round hole in a wide plate. Generous fillet radii lower $K_t$. <b>Buckling:</b> a slender column in compression can bow sideways long before the material yields. Euler's load for a pinned column is $P_{cr}=\frac{\pi^2EI}{L^2}$ (with an effective length $KL$ for other end conditions). It depends on stiffness, not strength, so high-strength steel buckles no later than ordinary steel.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a rod in tension</b>
<p>A 10 mm diameter steel rod 1 m long carries 15 kN. Stress, stretch, and factor of safety if $\sigma_y=250$ MPa?</p>
<p>$A=\pi(5)^2=78.5$ mm²; $\sigma=15{,}000/78.5=191$ MPa. $\delta=\frac{FL}{AE}=\frac{15{,}000\times1000}{78.5\times200{,}000}=0.955$ mm. Safety factor $250/191=1.31$: low for most applications; a 12 mm rod would give $\sigma=133$ MPa and $n=1.9$.</p></div>
<div class="ex"><b>Example 2: the plank on edge and flat</b>
<p>A 50 × 200 mm timber joist ($E=10$ GPa) spans 4 m, simply supported, with 5 kN at mid-span. Compare stress and deflection on edge and flat.</p>
<p>$M=FL/4=5000\times4/4=5000$ N·m $=5\times10^6$ N·mm. On edge: $I=50\times200^3/12=33.3\times10^6$ mm⁴, $c=100$ mm, $\sigma=\frac{5\times10^6\times100}{33.3\times10^6}=15$ MPa; $\delta=\frac{5000\times4000^3}{48\times10{,}000\times33.3\times10^6}=20$ mm. Flat: $I=200\times50^3/12=2.08\times10^6$ mm⁴, $c=25$ mm, $\sigma=60$ MPa (four times more) and $\delta=320$ mm (sixteen times more). Standing on the flat plank, you would feel it.</p></div>
<!--fig-->
<div class="ex"><b>Example 3: solid or hollow shaft?</b>
<p>A 40 mm solid steel shaft carries 500 N·m. Compare with a tube of 40 mm outside and 30 mm inside diameter.</p>
<p>Solid: $J=\pi\times40^4/32=251{,}000$ mm⁴; $\tau=\frac{500{,}000\times20}{251{,}000}=39.8$ MPa. Tube: $J=\pi(40^4-30^4)/32=172{,}000$ mm⁴; $\tau=58.2$ MPa. The tube uses $\frac{40^2-30^2}{40^2}=44\%$ of the material yet keeps 68% of the torsional stiffness. Per kilogram, it is the better shaft.</p></div>
<!--fig-->

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Mixing units.</b> Work in N and mm (giving MPa) or N and m (giving Pa), never half of each.</li>
<li><b>Using $I$ about the wrong axis.</b> A rectangle's $I$ uses the dimension perpendicular to the bending axis cubed.</li>
<li><b>Checking strength but not deflection,</b> or vice versa. Many floors and shelves are limited by sag, not failure.</li>
<li><b>Ignoring stress concentrations</b> at holes, keyways and sharp corners, where cracks start.</li>
<li><b>Sizing a compression member for yield only.</b> Check buckling for anything slender.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does stress, not force, decide whether a material yields?</li>
<li>In bending, why does stress vary linearly across the depth?</li>
<li>Why does $I$ grow with the cube of the height?</li>
<li>Why are hollow shafts more efficient than solid ones?</li>
<li>Why does high-strength steel not help against buckling?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>An aluminium rod ($E=70$ GPa), 8 mm diameter and 500 mm long, carries 5 kN. Stress and stretch?</p><details><summary>Show solution</summary><p>$A=50.3$ mm²; $\sigma=99.5$ MPa; $\delta=\frac{5000\times500}{50.3\times70{,}000}=0.71$ mm.</p></details></div>
<div class="prob"><p>Doubling a rectangular beam's height changes its bending stiffness by what factor? Doubling its width?</p><details><summary>Show solution</summary><p>$I\propto bh^3$: height doubles it 8×; width only 2×.</p></details></div>
<div class="prob"><p>A cantilever 1 m long, rectangular 20 × 40 mm (40 mm vertical), aluminium $E=70$ GPa, end load 200 N. Deflection?</p><details><summary>Show solution</summary><p>$I=20\times40^3/12=106{,}700$ mm⁴; $\delta=\frac{200\times1000^3}{3\times70{,}000\times106{,}700}\approx8.9$ mm.</p></details></div>
<div class="prob"><p>A 10 mm steel rod 1 m long, pinned at both ends, is compressed. Euler buckling load? Compare with the load to yield it ($\sigma_y=250$ MPa).</p><details><summary>Show solution</summary><p>$I=\pi\times10^4/64=491$ mm⁴; $P_{cr}=\frac{\pi^2\times200{,}000\times491}{1000^2}=969$ N. Yield needs $250\times78.5=19.6$ kN. It buckles at about a twentieth of its crushing load.</p></details></div>
<div class="prob"><p>A plate with a small central hole has a nominal stress of 80 MPa ($K_t=3$). Peak stress? Is a material with $\sigma_y=250$ MPa safe?</p><details><summary>Show solution</summary><p>Peak 240 MPa, just below yield: safety factor 1.04, far too small for a part under repeated load.</p></details></div>
<div class="prob"><p>A shaft point sees $\sigma=100$ MPa bending and $\tau=50$ MPa torsion. Von Mises stress and safety factor for $\sigma_y=250$ MPa?</p><details><summary>Show solution</summary><p>$\sqrt{100^2+3\times50^2}=\sqrt{17{,}500}=132$ MPa; $n=250/132=1.9$.</p></details></div>
<div class="prob"><p>A 10 mm steel rod is stretched to a strain of 0.001 ($\nu=0.3$). How much does its diameter shrink?</p><details><summary>Show solution</summary><p>Lateral strain $=-0.3\times0.001=-0.0003$; $\Delta d=0.0003\times10=0.003$ mm.</p></details></div>
<div class="prob"><p>A simply supported beam deflects 6 mm at mid-span. Its span is increased by 50% with the same central load. New deflection?</p><details><summary>Show solution</summary><p>$\delta\propto L^3$: $1.5^3=3.375$, so about 20 mm.</p></details></div>
</div>
''', ['d9-5'])
