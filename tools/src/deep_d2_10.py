L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-10', 'Core', r'''
<p>A bacterium swimming in water lives in a strange world: if it stops beating its flagellum, it stops dead within a millionth of a second, after coasting less than the width of an atom. A whale that stops swimming glides on for many metres. Same water, same laws of physics, utterly different experiences. Or: why does a 20% narrowing of an artery cut blood flow by more than half? And how does a 400-tonne aircraft stay up? Fluids, liquids and gases, flow, and how they flow governs blood circulation, aircraft lift, pipelines, weather, ocean currents, cooling systems and lab-on-a-chip devices. This lesson builds fluid mechanics from Newton's laws and energy conservation, and shows that a single number, the Reynolds number, decides which world you are in.</p>

<h2>Core ideas</h2>

<h3>1. Two regimes, one number</h3>
<p>Whether a flow is smooth or chaotic depends on the balance between two effects: <b>inertia</b>, the tendency of moving fluid to keep moving, and <b>viscosity</b>, the internal friction that smooths out differences in velocity. Their ratio is the dimensionless <b>Reynolds number</b>, $Re=\frac{\rho vL}\mu$, with $\rho$ the density, $v$ the speed, $L$ a typical size and $\mu$ the viscosity. At low $Re$ viscosity dominates and flow is smooth and orderly; at high $Re$ inertia dominates and flow breaks up into turbulent eddies. For the bacterium, $Re\approx10^{-5}$; for the whale, about $10^8$.</p>

<h3>2. Fluids at rest: pressure</h3>
<p><b>Pressure</b> is force per unit area, $P=\frac FA$, measured in pascals (1 Pa = 1 N/m²). In a fluid at rest it pushes equally in all directions. It increases with depth because each layer must hold up the weight of the fluid above it. For a column of height $h$ and cross-section $A$, the weight is $\rho Ahg$, spread over area $A$, so</p>
$$P=P_0+\rho gh.$$
<p>Every 10 m of water adds about 1 atmosphere (101 kPa). A diver at 30 m feels 4 atmospheres, which is why gas dissolves into their blood and why they must ascend slowly.</p>
<p><b>Pascal's principle:</b> a pressure applied to an enclosed fluid is transmitted everywhere. A small force on a small piston creates a pressure that acts on a large piston over a bigger area, giving a bigger force. That's how hydraulic jacks and car brakes multiply force (the small piston moves further, so no energy is gained).</p>
<p><b>Archimedes' principle:</b> an object in a fluid feels an upward <b>buoyant force</b> equal to the weight of the fluid it displaces. Why: the pressure on its bottom is greater than on its top, because the bottom is deeper. And the net force is the same as the fluid that used to fill that space felt, which was exactly its own weight. Something floats when it displaces its own weight before it is fully submerged. Ice ($\rho=917$ kg/m³) floats 91.7% submerged in water.</p>

<h3>3. Continuity: what goes in must come out</h3>
<p>For an incompressible fluid in a pipe, the volume flowing past any point per second must be the same everywhere, or fluid would pile up somewhere. Volume flow = area × speed, so</p>
$$A_1v_1=A_2v_2.$$
<p>Narrow the pipe and the fluid speeds up: put your thumb over a hose. This is the fluid version of conservation of mass; in vector calculus form it is $\nabla\cdot\mathbf v=0$.</p>

<h3>4. Bernoulli: faster flow, lower pressure</h3>
<p>Follow a small parcel of fluid along a streamline in steady flow, ignoring viscosity. When it speeds up entering a narrow section, something must push it forward: the pressure behind it must be higher than in front. So pressure drops where the fluid is fast. Doing the energy bookkeeping (the work done by pressure differences equals the change in kinetic plus gravitational potential energy, per unit volume) gives <b>Bernoulli's equation</b>:</p>
$$P+\tfrac12\rho v^2+\rho gh=\text{constant along a streamline}.$$
<p>It is energy conservation for a fluid. Applications: a Venturi meter measures flow from the pressure drop in a constriction; a pitot tube on an aircraft measures airspeed from the pressure of air brought to rest. An aircraft wing produces lift mainly by deflecting air downward (by Newton's third law, the air pushes the wing up); Bernoulli describes the low pressure above the wing that goes with that flow pattern. The "equal transit time" explanation often given in textbooks is wrong.</p>

<h3>5. Viscosity and flow in pipes</h3>
<p>Real fluids stick to walls and drag on themselves. In a pipe with smooth (laminar) flow, the fluid at the wall is at rest and the centre moves fastest, giving a parabolic velocity profile. Working out the forces gives <b>Poiseuille's law</b> for the flow rate:</p>
$$Q=\frac{\pi r^4\,\Delta P}{8\mu L}.$$
<p>The fourth power of the radius is dramatic. One factor of $r^2$ comes from the area; another $r^2$ because a wider pipe has fluid further from the walls, which moves faster. Narrow an artery's radius by 20% and the flow at the same pressure falls to $0.8^4=41\%$. Small changes in blood vessel radius are how the body controls blood flow to each organ, and why plaque build-up is so serious.</p>
<!--fig-->

<h3>6. The Reynolds number in practice</h3>
<p>At <b>low Reynolds number</b> ($Re\ll1$), viscosity dominates completely. Flow is smooth and reversible, and there is no coasting: stop pushing and you stop instantly. That is the world of bacteria, sperm, cells and microfluidic chips, where mixing is very slow because there is no turbulence. At <b>high Reynolds number</b>, inertia dominates, and above about 2300 flow in a pipe becomes <b>turbulent</b>: chaotic eddies at many scales, much more drag and much faster mixing. Two flows with the same Reynolds number behave the same way, which is why engineers can test small models in wind tunnels and water channels, adjusting speed to match the full-size $Re$.</p>

<h3>7. The general equations, and drag</h3>
<p>Newton's second law applied to a small parcel of fluid gives the <b>Navier–Stokes equations</b>:</p>
$$\rho\left(\frac{\partial\mathbf v}{\partial t}+\mathbf v\cdot\nabla\mathbf v\right)=-\nabla P+\mu\nabla^2\mathbf v+\mathbf f,$$
<p>mass × acceleration = pressure force + viscous force + other forces such as gravity, with $\nabla\cdot\mathbf v=0$ for incompressible flow. The term $\mathbf v\cdot\nabla\mathbf v$ makes them nonlinear and is the source of turbulence. Nobody has even proved that smooth solutions always exist: it is one of the Millennium Prize problems. Engineers solve them numerically in computational fluid dynamics (CFD).</p>
<p>Drag on an object depends on the regime. At high $Re$, $F_D=\frac12\rho C_DAv^2$ (pushing fluid out of the way). At low $Re$, Stokes' law for a sphere gives $F=6\pi\mu rv$, proportional to speed. Setting Stokes drag equal to the net weight gives the settling speed of cells and particles, the principle behind centrifuges.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a narrowing pipe</b><p>Water flows at 2 m/s through a 4 cm diameter pipe that narrows to 2 cm. Find the speed and the pressure drop in the narrow section.</p>
<p>The area falls by a factor of 4, so $v_2=8$ m/s. Bernoulli (same height): $\Delta P=\frac12\rho(v_2^2-v_1^2)=\frac12(1000)(64-4)=30$ kPa, about 0.3 atm lower in the narrow part.</p></div>
<!--fig-->

<div class="ex"><b>Example 2: the bacterium</b><p>Find the Reynolds number for a bacterium 1 µm long swimming at 30 µm/s in water ($\mu=10^{-3}$ Pa·s).</p>
<p>$Re=\frac{1000\times3\times10^{-5}\times10^{-6}}{10^{-3}}=3\times10^{-5}$. Viscosity outweighs inertia by a factor of 30,000. For a human, swimming at that Reynolds number would be like swimming in thick honey.</p></div>

<div class="ex"><b>Example 3: a floating iceberg</b><p>What fraction of an iceberg ($\rho=917$ kg/m³) is underwater in seawater ($\rho=1025$ kg/m³)?</p>
<p>Floating: weight = buoyant force, $\rho_{\text{ice}}V g=\rho_{\text{sea}}V_{\text{sub}}g$, so $\frac{V_{\text{sub}}}V=\frac{917}{1025}=89.5\%$. Only about a tenth shows: "the tip of the iceberg".</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Applying Bernoulli where viscosity matters</b> (long narrow pipes, low $Re$), or across a pump or turbine that adds or removes energy.</p>
<p><b>Using gauge and absolute pressure interchangeably.</b> Tyre gauges read pressure above atmospheric.</p>
<p><b>Forgetting the $r^4$ in Poiseuille's law</b>, which makes radius far more important than length.</p>
<p><b>Assuming turbulence starts at the same speed for all pipes.</b> It depends on $Re$, so size and viscosity matter too.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does pressure increase with depth, and why is the buoyant force equal to the weight of displaced fluid?</li>
<li>Explain with forces why fluid pressure is lower where it flows faster.</li>
<li>Why does Poiseuille's law depend on the fourth power of the radius?</li>
<li>What does the Reynolds number compare, and why does it matter for model testing?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What is the pressure at 30 m depth in seawater ($\rho=1025$ kg/m³)?</p><details><summary>Show solution</summary><p>$101+\frac{1025\times9.81\times30}{1000}\approx403$ kPa, about 4 atm.</p></details></div>
<div class="prob"><p>Find the Reynolds number for a bacterium (1 µm, 30 µm/s) in water.</p><details><summary>Show solution</summary><p>$3\times10^{-5}$: deeply viscous.</p></details></div>
<div class="prob"><p>An ice cube ($\rho=917$) floats in fresh water. What fraction is submerged?</p><details><summary>Show solution</summary><p>91.7%.</p></details></div>
<div class="prob"><p>By what factor does flow change if a vessel's radius halves (same pressure difference)?</p><details><summary>Show solution</summary><p>$\left(\frac12\right)^4=\frac1{16}$.</p></details></div>
<div class="prob"><p>A hydraulic jack has pistons of 2 cm and 20 cm diameter. What force on the small one lifts a 1000 kg car?</p><details><summary>Show solution</summary><p>Area ratio 100: $\frac{1000\times9.81}{100}=98$ N. The small piston must move 100 times further.</p></details></div>
<div class="prob"><p>Water flows at 1.5 m/s in a 10 cm diameter pipe ($\mu=10^{-3}$ Pa·s). Laminar or turbulent?</p><details><summary>Show solution</summary><p>$Re=\frac{1000\times1.5\times0.1}{10^{-3}}=150{,}000$: turbulent.</p></details></div>
<div class="prob"><p>A pitot tube measures a pressure difference of 600 Pa in air ($\rho=1.2$ kg/m³). What is the airspeed?</p><details><summary>Show solution</summary><p>$\frac12\rho v^2=600$, so $v=\sqrt{1000}=31.6$ m/s.</p></details></div>
<div class="prob"><p>Water leaves a hole 5 m below the surface of a large open tank. How fast?</p><details><summary>Show solution</summary><p>Bernoulli from surface to hole (both at atmospheric pressure): $v=\sqrt{2gh}=9.9$ m/s, the same as falling 5 m (Torricelli's law).</p></details></div>
</div>
''', ['d2-4', 'd1-17'])
