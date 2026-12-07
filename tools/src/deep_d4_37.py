L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-37', 'Advanced', r'''
<p>A bacterium swims at about 30 body lengths per second, faster for its size than a cheetah. Yet if its flagella suddenly stopped turning, it would coast to a halt in less than a ten-millionth of a second, after travelling a distance smaller than a hydrogen atom. At the same time, every protein inside it is being hammered by water molecules so violently that it never sits still. Life at the scale of molecules runs on different physics from the world we feel: viscosity beats inertia, random thermal kicks are as strong as the forces machines produce, and diffusion is fast over a micrometre but hopeless over a metre. <b>Biophysics</b> applies physics to living systems to explain such things quantitatively. This lesson builds the key ideas from order-of-magnitude calculations: the thermal energy scale, random walks, low Reynolds number, molecular motors, the mechanics of DNA and membranes, and screening of charges by salt.</p>

<h2>Core ideas</h2>

<h3>1. The yardstick: thermal energy</h3>
<p>Every molecule at temperature $T$ jiggles with a typical energy of order $k_BT$, where $k_B$ is Boltzmann's constant. At body or room temperature, $k_BT\approx4.1\times10^{-21}$ J. Biophysicists like a unit matched to molecular forces and sizes: since 1 pN·nm (piconewton times nanometre) is $10^{-21}$ J, $k_BT\approx4.1$ pN·nm. Per mole of molecules, it is about 0.6 kcal/mol.</p>
<p>Why is this the yardstick? Because of the <b>Boltzmann factor</b>: the probability of a state with extra energy $E$ is reduced by $e^{-E/k_BT}$. A barrier of 1 $k_BT$ is crossed constantly (factor 0.37); 10 $k_BT$ rarely (factor $4.5\times10^{-5}$, though a molecule that tries a billion times per second still crosses tens of thousands of times a second); 20 $k_BT$ very rarely. Compare biological energies. A hydrogen bond is worth a few $k_BT$, so it can break and re-form by thermal motion. Hydrolysing one ATP molecule under cell conditions releases about 50 kJ/mol, which per molecule is $\frac{5\times10^4}{6.0\times10^{23}}\approx8.3\times10^{-20}$ J, about 20 $k_BT$. A covalent bond is over 100 $k_BT$, so thermal motion never breaks it. Life works in the band between: interactions weak enough to be made and broken, fuel strong enough to drive them one way.</p>

<h3>2. Diffusion: the random walk</h3>
<p>A protein in water is struck by water molecules trillions of times a second from random directions, so its path is a <b>random walk</b>. Model it in one dimension: each step of length $a$ goes left or right with equal chance, one step per time $\tau$. After $N$ steps, the position is the sum of $N$ independent $\pm a$ steps. The average position stays 0, but the average squared position grows: squaring the sum, the cross terms average to zero (left and right equally likely), leaving $N a^2$. With $N=t/\tau$, $\langle x^2\rangle=(a^2/\tau)t=2Dt$, defining the <b>diffusion coefficient</b> $D=a^2/2\tau$. In three dimensions each axis contributes, so $\langle r^2\rangle=6Dt$.</p>
<p>The key is that distance grows only as the square root of time. Invert it: the time to diffuse a distance $L$ is about $L^2/2D$ (in one dimension). For a protein with $D=10$ µm²/s (typical inside a crowded cell): across a bacterium, 1 µm, takes $1/20=0.05$ s; across a 10 µm human cell (3D), $100/60\approx1.7$ s; along a 1-metre nerve axon from the spinal cord to the foot, $(10^6)^2/20=5\times10^{10}$ s, about 1,600 years. That single calculation explains why cells are small, why large organisms need circulation, and why neurons must ship cargo along tracks with motor proteins.</p>
<p>What sets $D$? A sphere of radius $r$ moving through a fluid of viscosity $\eta$ feels a drag force $6\pi\eta rv$ (Stokes' law). Einstein showed that thermal kicks and drag balance so that $D=\frac{k_BT}{6\pi\eta r}$, the <b>Stokes–Einstein relation</b>. A protein of radius 2.5 nm in water ($\eta=10^{-3}$ Pa·s) has $D=\frac{4.1\times10^{-21}}{6\pi\times10^{-3}\times2.5\times10^{-9}}\approx8.7\times10^{-11}$ m²/s, i.e. about 87 µm²/s. Inside cytoplasm, crowded with other macromolecules, it is several times lower.</p>

<h3>3. Life at low Reynolds number</h3>
<p>Whether inertia or viscosity dominates is measured by the <b>Reynolds number</b>, $Re=\rho vL/\eta$ (fluid density times speed times size, divided by viscosity). For a swimming person, $Re\sim10^6$: inertia rules, and you glide after a stroke. For a bacterium ($L=1$ µm, $v=30$ µm/s), $Re=\frac{1000\times3\times10^{-5}\times10^{-6}}{10^{-3}}=3\times10^{-5}$. Viscosity utterly dominates.</p>
<p>How far does it coast? Its momentum $mv$ is removed by drag $6\pi\eta rv$, so the stopping time is $m/(6\pi\eta r)$. For a sphere of radius 0.5 µm with the density of water, $m\approx5\times10^{-16}$ kg and $6\pi\eta r\approx9.4\times10^{-9}$ kg/s, giving about $6\times10^{-8}$ s, and a coasting distance of $3\times10^{-5}\times6\times10^{-8}\approx2\times10^{-12}$ m, a fiftieth of an ångström. Stop pushing and you stop. A further consequence, explained by Edward Purcell, is the <b>scallop theorem</b>: a swimmer that simply opens and closes like a scallop goes forward and then exactly back, getting nowhere, because without inertia only the sequence of shapes matters, not the speed. Microorganisms therefore use motions that are not time-reversible: bacteria rotate rigid helical flagella like corkscrews; sperm and many cells beat flexible tails in travelling waves.</p>

<h3>4. Molecular motors: harnessing ATP and thermal noise</h3>
<p>Cells move cargo, contract muscles and copy DNA with <b>molecular motors</b>, proteins that convert chemical energy into mechanical work. <b>Kinesin</b> walks along microtubules in 8 nm steps, one ATP per step, at up to about 1 µm/s, and stalls against a backward load of about 6 pN. Work per step against that load: $6\times8=48$ pN·nm, about 12 $k_BT$, out of about 20 $k_BT$ from ATP: an efficiency of roughly 50–60%, better than most car engines. <b>Myosin</b> pulls on actin filaments in muscle; <b>dynein</b> walks the opposite way along microtubules; <b>ATP synthase</b> is a rotary motor turned by a flow of protons; the bacterial flagellar motor spins at over 100 revolutions per second.</p>
<p>How can a machine work amid thermal kicks as large as its own steps? Motors exploit the kicks. Thermal motion makes the motor's free head explore positions randomly; binding of ATP and its hydrolysis change which positions are favourable and which binding sites hold tightly, so that forward fluctuations are captured and backward ones are not. This "rectified Brownian motion" or <b>Brownian ratchet</b> needs the energy input: without ATP, forward and backward steps would be equally likely, as thermodynamics requires. These forces and steps are measured one molecule at a time with <b>optical tweezers</b> (a focused laser that traps a bead attached to the motor and acts as a calibrated spring; Arthur Ashkin's Nobel Prize, 2018).</p>

<h3>5. Mechanics of DNA, membranes and cells</h3>
<p>Polymers like DNA are bent by thermal motion. Their stiffness is captured by the <b>persistence length</b> $P$: the distance over which the chain's direction is "remembered" before thermal bending randomises it. For double-stranded DNA, $P\approx50$ nm (about 150 base pairs). A short DNA piece of 30 nm is a fairly straight rod; a 1,000 nm piece is a random coil. Pulling on single DNA molecules and measuring force against extension fits the <b>worm-like chain</b> model, which treats the molecule as a continuously bending rod. The stiffness matters biologically: wrapping 147 base pairs around a nucleosome means bending DNA much more tightly than its persistence length, which costs energy that the histone proteins must pay.</p>
<p>Membranes resist bending and stretching; shaping them into vesicles and tubes requires proteins that pay the bending cost. The cytoskeleton is an <b>active</b> material, constantly driven by motors. Cells sense the stiffness of their surroundings (<b>mechanotransduction</b>): stem cells grown on soft gels resembling brain tissue tend toward neural fates, on stiff ones toward bone. Mechanical forces shape tissues in development and change behaviour in cancer.</p>

<h3>6. Binding, cooperativity, phase separation and salt</h3>
<p>Binding and folding obey the Boltzmann logic of section 1: a free energy difference $\Delta G$ sets an equilibrium ratio $e^{-\Delta G/k_BT}$. <b>Cooperativity</b>, where one binding event makes the next easier (as oxygen binding to haemoglobin), steepens responses and is described by Hill and MWC models. Some proteins and RNAs, especially those with flexible, sticky regions, condense into liquid-like droplets, <b>biomolecular condensates</b>, by <b>phase separation</b>, like oil in vinegar, forming compartments without membranes (such as the nucleolus).</p>
<p>Charges in cells are <b>screened</b>: dissolved ions cluster around any charge and cancel its field beyond a distance called the <b>Debye length</b>, $\lambda_D\approx0.30/\sqrt{I}$ nm for ionic strength $I$ in mol/L. At the cell's roughly 0.15 M, $\lambda_D\approx0.8$ nm. So electrostatic attraction between proteins acts only at very short range, a few nanometres at most: charged surfaces must nearly touch to feel each other.</p>

<h3>7. The toolkit</h3>
<p>Single-molecule force spectroscopy (optical and magnetic tweezers, atomic force microscopy) measures piconewton forces and nanometre steps. Fluorescence methods report distances (FRET, sensitive at 2–10 nm), mobility (FRAP: bleach a spot and time how fast fluorescence recovers, giving $D$; FCS) and positions below the diffraction limit (super-resolution microscopy). Calorimetry measures binding heats, scattering reports sizes and shapes, patch clamp records currents through single ion channels, and simulations (molecular dynamics, coarse-grained models) connect structure to motion.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: why neurons need motors</b>
<p>A protein made in a motor neuron's cell body in the spinal cord must reach the synapse 1 m away. By diffusion ($D=10$ µm²/s): about 1,600 years. On kinesin at about 1 µm/s: $10^6$ s, roughly 12 days. Defects in this axonal transport cause some neurodegenerative diseases, which hit the longest neurons first.</p></div>
<div class="ex"><b>Example 2: is a bond stable?</b>
<p>An interaction worth 5 $k_BT$: the Boltzmann factor for breaking it is $e^{-5}\approx0.007$, and with molecular attempt rates of millions per second it breaks constantly. Worth 25 $k_BT$: $e^{-25}\approx10^{-11}$; it persists for seconds to hours. Biology uses many weak interactions together to make assemblies that are stable yet reversible.</p></div>
<div class="ex"><b>Example 3: estimating D from a FRAP experiment</b>
<p>A bleached spot of radius 1 µm in a membrane recovers half its fluorescence in about 0.25 s. Using $t\approx r^2/4D$ for 2D diffusion: $D\approx1/(4\times0.25)=1$ µm²/s, typical for a membrane protein, about ten times slower than in cytoplasm because membranes are more viscous.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Applying everyday intuition about inertia to cells.</b> At low Reynolds number there is no coasting.</li>
<li><b>Assuming diffusion distance grows linearly with time.</b> It grows as the square root.</li>
<li><b>Forgetting thermal noise.</b> Forces of a few piconewtons and energies of a few $k_BT$ compete with random kicks.</li>
<li><b>Thinking motors "fight" thermal motion.</b> They rectify it using ATP.</li>
<li><b>Treating electrostatics as long range in cells.</b> Salt screens charges beyond about a nanometre.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is $k_BT$ the natural energy unit for molecular biology?</li>
<li>Derive why $\langle x^2\rangle$ grows linearly with time for a random walk.</li>
<li>Why does a bacterium stop almost instantly when it stops swimming?</li>
<li>How does kinesin turn ATP and thermal motion into directed steps?</li>
<li>What does the Debye length tell you about protein–protein electrostatics?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A protein has $D=10$ µm²/s. How long to diffuse about 10 µm across a cell (3D: $\langle r^2\rangle=6Dt$)?</p><details><summary>Show solution</summary><p>$t=100/60\approx1.7$ s.</p></details></div>
<div class="prob"><p>Kinesin steps 8 nm against 6 pN. Work per step in $k_BT$ units (4.1 pN·nm)?</p><details><summary>Show solution</summary><p>48 pN·nm ≈ 12 $k_BT$, about half to 60% of the roughly 20 $k_BT$ from ATP.</p></details></div>
<div class="prob"><p>Why must a 1 m nerve axon use motor proteins to deliver proteins from the cell body?</p><details><summary>Show solution</summary><p>Diffusion time scales as distance squared: about 1,600 years for 1 m. Kinesin at about 1 µm/s takes around 12 days.</p></details></div>
<div class="prob"><p>Using Stokes–Einstein, how does $D$ change if a protein's radius doubles?</p><details><summary>Show solution</summary><p>It halves, since $D\propto1/r$.</p></details></div>
<div class="prob"><p>Compute the Reynolds number for a fish 0.1 m long swimming at 1 m/s in water.</p><details><summary>Show solution</summary><p>$Re=1000\times1\times0.1/10^{-3}=10^5$: inertia dominates, unlike a bacterium.</p></details></div>
<div class="prob"><p>What fraction of molecules has enough thermal energy to cross a 15 $k_BT$ barrier, by the Boltzmann factor?</p><details><summary>Show solution</summary><p>$e^{-15}\approx3\times10^{-7}$.</p></details></div>
<div class="prob"><p>Estimate the Debye length in a solution of ionic strength 0.01 M.</p><details><summary>Show solution</summary><p>$0.30/\sqrt{0.01}=3$ nm, much longer than at physiological salt, so charges interact over longer distances in dilute buffers.</p></details></div>
<div class="prob"><p>Is a 20 nm stretch of double-stranded DNA better described as a rod or a coil? A 5 µm stretch?</p><details><summary>Show solution</summary><p>20 nm is well below the 50 nm persistence length: a fairly stiff rod. 5 µm is 100 persistence lengths: a random coil.</p></details></div>
</div>
''', ['d2-12', 'd4-17', 'd2-10'])
