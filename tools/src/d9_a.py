L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d9-1', 'Foundation', r'''
<p>Engineering mathematics is the toolkit engineers use daily: turning a physical system into equations, solving them (often numerically), and judging whether the answer is right. It draws on calculus, linear algebra, differential equations and statistics, applied with an eye for approximation.</p>
<h2>Core ideas</h2>
<h3>The modelling cycle</h3>
<ol><li>Define the question and the required accuracy.</li><li>Identify the governing physics (conservation of mass, momentum, energy, charge) and constitutive laws (Hooke, Ohm, Fourier).</li><li>State assumptions explicitly (rigid, linear, steady, lumped).</li><li>Formulate equations; non-dimensionalise to find which terms matter.</li><li>Solve analytically if possible, numerically otherwise.</li><li>Verify (units, limiting cases, conservation, convergence) and validate against measurements.</li><li>Iterate.</li></ol>
<h3>Lumped vs distributed models</h3>
<p>Lumped models treat components as points with a few variables (a mass, a resistor, a tank): ODEs. Distributed models keep spatial variation (a beam bending, heat in a plate): PDEs. Use lumped when internal gradients are small (e.g. heat transfer with Biot number $Bi=hL/k&lt;0.1$).</p>
<h3>Analogies across domains</h3>
<table><tr><th>Domain</th><th>Effort</th><th>Flow</th><th>Resistance</th><th>Capacitance</th><th>Inertance</th></tr>
<tr><td>Electrical</td><td>voltage</td><td>current</td><td>resistor</td><td>capacitor</td><td>inductor</td></tr>
<tr><td>Mechanical</td><td>force</td><td>velocity</td><td>damper</td><td>spring (compliance)</td><td>mass</td></tr>
<tr><td>Fluid</td><td>pressure</td><td>volume flow</td><td>pipe friction</td><td>tank, compliance</td><td>fluid inertia</td></tr>
<tr><td>Thermal</td><td>temperature</td><td>heat flow</td><td>thermal resistance</td><td>heat capacity</td><td>(none)</td></tr></table>
<p>The same second-order ODE describes a car suspension, an RLC circuit and a pressure sensor. Learn one and you understand all.</p>
<h3>Linearisation</h3>
<p>Most real systems are nonlinear; near an operating point, a first-order Taylor expansion gives a linear model you can analyse with linear algebra and Laplace transforms. Check the range over which it stays valid.</p>
<h3>Estimation and sanity checks</h3>
<p>Order-of-magnitude estimates before detailed calculation; safety factors to cover uncertainty; sensitivity analysis to see which inputs matter most; Monte Carlo for uncertainty propagation.</p>
''' + P(('A steel ball (k = 50 W/m·K, radius 1 cm) cools in air with h = 20 W/m²·K. Is a lumped model OK? (Use L = V/A = r/3.)', '$Bi=20\\times0.0033/50\\approx0.0013\\ll0.1$: yes, the ball is nearly uniform in temperature.'),
('Which mechanical element is analogous to a capacitor in the force–velocity analogy?', 'A spring (it stores energy and its "charge" is displacement).'),
('Linearise $f(x)=\\sqrt x$ around $x=4$.', '$f\\approx2+\\frac14(x-4)$.')), ['d1-32', 'd1-19'])

add('d9-2', 'Foundation', r'''
<p>Engineering design is a structured way to go from a need to a working, manufacturable product. Good process avoids the most expensive mistake: building the wrong thing well.</p>
<h2>Core ideas</h2>
<h3>A typical process</h3>
<ol><li><b>Understand the need:</b> users, context, constraints. Talk to users; observe them.</li>
<li><b>Requirements:</b> specific, measurable, testable ("lift 2 kg to 30 cm in under 1 s, battery life ≥ 8 h, unit cost under 40 euros"). Separate must-haves from nice-to-haves.</li>
<li><b>Concept generation:</b> many ideas before committing: brainstorming, morphological charts (list sub-functions and options for each, combine), prior art and patent searches, biomimicry.</li>
<li><b>Concept selection:</b> decision matrices (Pugh: compare against a datum on weighted criteria).</li>
<li><b>Embodiment and detailed design:</b> architecture, interfaces, calculations, CAD, part selection, tolerances.</li>
<li><b>Prototype and test:</b> early, cheap, focused on the riskiest assumptions.</li>
<li><b>Iterate, verify and validate:</b> verification ("built it right": meets requirements), validation ("built the right thing": meets the need).</li>
<li><b>Manufacture, deploy, maintain, retire.</b></li></ol>
<h3>Thinking tools</h3>
<ul><li><b>Functional decomposition:</b> break the product into functions (sense, process, actuate, power) before choosing solutions.</li>
<li><b>Design for X:</b> manufacturing, assembly (fewer parts, self-locating features), testing, maintenance, sustainability, cost.</li>
<li><b>Risk-driven prototyping:</b> test the part most likely to fail first.</li>
<li><b>Failure mode and effects analysis</b> (see reliability).</li>
<li><b>Trade studies:</b> quantify trade-offs (weight vs stiffness vs cost).</li></ul>
<h3>Documentation</h3>
<p>Requirements documents, design reviews (concept, preliminary, critical), engineering notebooks, version-controlled CAD and code, bills of materials. Decisions should be traceable to requirements. Regulated fields (medical devices, aerospace) formalise this as design controls.</p>
''' + P(('Turn "the device should be light" into a testable requirement.', 'E.g. "Total mass including battery shall not exceed 350 g, measured on a calibrated scale."'),
('Why prototype the riskiest part first?', 'If it fails, you learn early and cheaply before investing in everything else.'),
('Difference between verification and validation?', 'Verification checks the design meets its specified requirements; validation checks it actually solves the user\'s need.')), ['d9-1'])

add('d9-3', 'Foundation', r'''
<p>Technical drawings and computer-aided design (CAD) are how engineers specify parts so they can be made exactly as intended. CAD also drives simulation, 3D printing and machining.</p>
<h2>Core ideas</h2>
<h3>Technical drawing conventions</h3>
<ul><li><b>Orthographic projection:</b> front, top and side views (first-angle in Europe, third-angle in the US; check the symbol).</li>
<li><b>Section views</b> show internal features; <b>detail views</b> enlarge small areas; isometric views give 3D context.</li>
<li><b>Line types:</b> visible (solid), hidden (dashed), centre lines (chain).</li>
<li><b>Dimensions</b> in mm by default in most engineering; dimension from functional datums, avoid redundant dimensions.</li>
<li><b>Title block:</b> part number, material, finish, scale, revision, tolerances.</li></ul>
<h3>Tolerances and fits</h3>
<p>No part is exact. A tolerance states acceptable variation (25.00 ± 0.05 mm). Tighter tolerances cost more. <b>ISO fits</b> (e.g. H7/g6) define clearance, transition and interference fits between holes and shafts. <b>Geometric dimensioning and tolerancing (GD&amp;T)</b> controls form, orientation, location and runout relative to datums (flatness, perpendicularity, position). Tolerance stack-up analysis (worst case or statistical) checks that assemblies work.</p>
<h3>Parametric CAD</h3>
<ol><li>Sketch 2D profiles with <b>constraints</b> (coincident, parallel, tangent) and <b>dimensions</b>; fully constrain sketches.</li>
<li>Create features: extrude, revolve, sweep, loft, fillet, chamfer, shell, holes, patterns.</li>
<li>Assemble parts with mates/joints; check interference and motion.</li>
<li>Generate drawings from the model.</li></ol>
<p>The model's <b>design intent</b> (which dimensions drive which) should make expected changes easy: drive dimensions from parameters and equations. Tools: Fusion, SolidWorks, Onshape, FreeCAD, CATIA, Siemens NX. CAD connects to FEA (strength), CFD (flow), CAM (machining) and slicers (3D printing).</p>
<h3>File formats</h3>
<p>Native formats keep history; neutral exchange via STEP (preferred) or IGES; STL/3MF meshes for 3D printing; DXF for laser cutting.</p>
''' + P(('A shaft is 20 −0.02/−0.04 mm and a hole 20 +0.021/0 mm. Minimum and maximum clearance?', 'Min: 20.000 − 19.980 = 0.020 mm. Max: 20.021 − 19.960 = 0.061 mm. A clearance fit.'),
('Why fully constrain a sketch?', 'So geometry can\'t shift unexpectedly when other features change; the design intent is explicit.'),
('Which exchange format would you send a supplier for machining a part designed in another CAD system?', 'STEP (plus a dimensioned PDF drawing with tolerances).')), ['d9-2', 'd1-5'])

add('d9-4', 'Foundation', r'''
<p>Mechanical engineering designs things that move, carry loads, transfer energy and handle heat and fluids: from robots and engines to medical devices and lab automation. This lesson maps the field; following lessons cover each area.</p>
<h2>Core ideas</h2>
<h3>The core subjects</h3>
<ul><li><b>Statics and dynamics:</b> forces in equilibrium; motion under forces.</li>
<li><b>Mechanics of materials:</b> stress, strain, deflection, failure.</li>
<li><b>Machine design:</b> shafts, bearings, gears, fasteners, springs, mechanisms.</li>
<li><b>Thermodynamics and heat transfer:</b> engines, refrigeration, cooling electronics.</li>
<li><b>Fluid mechanics:</b> pumps, pipes, aerodynamics, hydraulics.</li>
<li><b>Materials:</b> choosing metals, polymers, ceramics, composites.</li>
<li><b>Manufacturing:</b> machining, casting, moulding, additive manufacturing.</li>
<li><b>Control and mechatronics:</b> sensors, actuators, feedback.</li></ul>
<h3>Recurring engineering judgement</h3>
<ul><li><b>Free-body diagrams</b> for everything.</li>
<li><b>Factor of safety:</b> ratio of capacity to expected load (typically 1.5–4 depending on uncertainty and consequences).</li>
<li><b>Stiffness often matters more than strength:</b> a part that doesn't break but deflects 2 mm can still fail its function (precision instruments, robot arms).</li>
<li><b>Fatigue</b> causes most mechanical failures: cyclic loads far below static strength.</li>
<li><b>Friction, wear and lubrication</b> (tribology) govern life of moving parts.</li>
<li><b>Thermal expansion</b> ($\Delta L=\alpha L\Delta T$) causes stresses and misalignment.</li></ul>
<h3>Useful numbers</h3>
<p>Steel: E ≈ 200 GPa, density 7850 kg/m³, yield 250–1500 MPa. Aluminium: E ≈ 70 GPa, 2700 kg/m³. Typical plastics: E ≈ 1–3 GPa. Steel expands ~12 µm per metre per °C; aluminium ~23.</p>
''' + P(('A 2 m aluminium rail warms by 30 °C. Expansion?', '$23\\times10^{-6}\\times2000\\times30\\approx1.4$ mm.'),
('A bracket must hold 500 N; with a safety factor of 3, what design load?', '1500 N.'),
('Why might a carbon-fibre arm be chosen over steel for a fast robot?', 'Much higher stiffness-to-weight, reducing inertia and deflection, enabling faster, more precise motion.')), ['d2-3'])

add('d9-5', 'Core', r'''
<p>Statics analyses bodies in equilibrium; dynamics analyses bodies in motion. Together they're the foundation for designing structures, machines, vehicles and robots.</p>
<h2>Core ideas</h2>
<h3>Statics</h3>
<p>Equilibrium: $\sum\mathbf F=\mathbf0$ and $\sum\mathbf M=\mathbf0$ (6 equations in 3D, 3 in 2D). Draw a free-body diagram with all external forces and support reactions: pin (two force components), roller (one), fixed support (forces plus a moment).</p>
<ul><li><b>Trusses:</b> two-force members in pure tension or compression; solve by method of joints or method of sections.</li>
<li><b>Frames and machines:</b> multi-force members; dismember and apply equilibrium to each part.</li>
<li><b>Distributed loads:</b> replace by a resultant at the centroid.</li>
<li><b>Friction:</b> $F\le\mu N$; check tipping vs sliding.</li>
<li><b>Static determinacy:</b> if unknowns exceed equations, the structure is indeterminate and needs deformation (compatibility) equations.</li></ul>
<h3>Dynamics: kinematics</h3>
<p>Particle kinematics in Cartesian, normal–tangential ($a_n=v^2/\rho$) and polar coordinates. Rigid-body kinematics: $\mathbf v_B=\mathbf v_A+\boldsymbol\omega\times\mathbf r_{B/A}$; instantaneous centre of rotation; relative motion in rotating frames introduces Coriolis acceleration $2\boldsymbol\omega\times\mathbf v_{rel}$.</p>
<h3>Dynamics: kinetics</h3>
<ul><li><b>Newton–Euler:</b> $\sum\mathbf F=m\mathbf a_G$, $\sum M_G=I_G\alpha$ (planar).</li>
<li><b>Work–energy:</b> often quickest for speeds at positions.</li>
<li><b>Impulse–momentum:</b> collisions, impacts.</li>
<li><b>Lagrangian mechanics:</b> for multi-body systems and robots (energy-based, generalised coordinates).</li></ul>
<h3>Vibrations</h3>
<p>Natural frequency $\omega_n=\sqrt{k/m}$; avoid exciting it (resonance) with rotating machinery; damping, isolation mounts, tuned mass dampers.</p>
''' + P(('A 4 m beam is simply supported at its ends with a 1000 N load 1 m from the left. Reactions?', 'Moments about left: $R_B\\cdot4=1000\\cdot1\\Rightarrow R_B=250$ N; $R_A=750$ N.'),
('A box (μ = 0.3) of height 1 m and width 0.4 m is pushed at its top. Does it slide or tip first?', 'Tipping when $P\\cdot1>W\\cdot0.2\\Rightarrow P>0.2W$; sliding when $P>0.3W$. It tips first.'),
('A wheel of radius 0.3 m rolls at 6 m/s. Speed of the top point?', '12 m/s (twice the centre speed; the contact point is instantaneously at rest).')), ['d9-4', 'd2-6'])

add('d9-6', 'Core', r'''
<p>Strength of materials asks: under a given load, will this part break or yield, and how much will it deform? It turns free-body diagrams into sizes of beams, shafts, bolts and brackets.</p>
<h2>Core ideas</h2>
<h3>Stress and strain</h3>
<p>Normal stress $\sigma=F/A$ (Pa); shear stress $\tau=V/A$. Strain $\varepsilon=\Delta L/L$. In the linear elastic range, Hooke's law $\sigma=E\varepsilon$; Poisson's ratio $\nu$ relates lateral contraction (~0.3 for metals). Axial deformation $\delta=\frac{FL}{AE}$.</p>
<h3>The stress–strain curve</h3>
<p>Elastic region (slope E) → yield strength (permanent deformation begins; 0.2% offset) → strain hardening → ultimate tensile strength → necking → fracture. Ductile materials (steel, aluminium) stretch a lot before breaking; brittle ones (glass, cast iron, ceramics) fracture suddenly.</p>
<h3>Bending</h3>
<p>Beams carry loads by internal shear and bending moment; draw shear and moment diagrams. Bending stress: $\sigma=\frac{My}{I}$, maximum at the outer fibres. Second moment of area $I$: rectangle $\frac{bh^3}{12}$, so height matters cubically (why joists stand on edge and I-beams put material far from the centre). Deflection of a cantilever with end load: $\delta=\frac{FL^3}{3EI}$; simply supported with central load: $\frac{FL^3}{48EI}$.</p>
<h3>Torsion</h3>
<p>Shaft shear stress $\tau=\frac{Tr}{J}$ with polar moment $J=\frac{\pi d^4}{32}$ (solid); twist $\phi=\frac{TL}{GJ}$. Hollow shafts are efficient.</p>
<h3>Combined stresses and failure</h3>
<p>Combine axial, bending, torsion and shear into a stress state; principal stresses via Mohr's circle or eigenvalues of the stress tensor. Failure theories: von Mises for ductile materials ($\sigma_{vm}=\sqrt{\sigma^2+3\tau^2}$ for common cases, yield when $\sigma_{vm}&gt;\sigma_y$), maximum normal stress for brittle ones. <b>Stress concentrations</b> at holes, notches and fillets multiply local stress by $K_t$ (2–3 at a sharp hole edge). <b>Buckling</b> of slender columns: Euler load $P_{cr}=\frac{\pi^2EI}{(KL)^2}$, often failing well below the material's strength.</p>
''' + P(('A 10 mm diameter steel rod carries 15 kN tension. Stress? Elongation over 1 m (E = 200 GPa)?', '$A=78.5$ mm²; $\\sigma=191$ MPa; $\\delta=0.955$ mm.'),
('Doubling a rectangular beam\'s height changes its stiffness by what factor?', '$I\\propto h^3$: 8×.'),
('A cantilever 1 m long, rectangular 20×40 mm (40 mm vertical), aluminium E = 70 GPa, end load 200 N. Deflection?', '$I=20\\cdot40^3/12=106{,}667$ mm⁴; $\\delta=\\frac{200\\cdot10^9}{3\\cdot70{,}000\\cdot106{,}667}\\approx8.9$ mm.')), ['d9-5'])

add('d9-7', 'Core', r'''
<p>Mechanics of materials extends strength calculations into how real materials behave: anisotropy, plasticity, fatigue, fracture, creep. It explains why parts that pass static calculations still fail in service.</p>
<h2>Core ideas</h2>
<h3>3D stress and strain</h3>
<p>Stress is a symmetric 2nd-order tensor with six independent components; the generalised Hooke's law relates it to strain through elastic constants (two for isotropic materials, more for anisotropic composites and crystals). Principal stresses are the tensor's eigenvalues. Strain energy density $\frac12\sigma\varepsilon$.</p>
<h3>Fatigue</h3>
<p>Repeated loading initiates microcracks (usually at surfaces, stress concentrations, defects) that grow each cycle until fracture, at stresses well below yield. <b>S–N curves</b> plot stress amplitude vs cycles to failure; steels show an endurance limit (~0.5 × UTS for polished specimens) below which life is essentially infinite; aluminium doesn't. Mean stress lowers fatigue strength (Goodman, Gerber corrections). Surface finish, size, notches, corrosion and residual stresses matter a lot. Most mechanical failures (aircraft, bridges, shafts, implants) are fatigue.</p>
<h3>Fracture mechanics</h3>
<p>Cracks concentrate stress at their tips. The stress intensity factor $K=Y\sigma\sqrt{\pi a}$ (crack length $a$) predicts fracture when $K$ reaches the material's fracture toughness $K_{IC}$. Explains brittle failure of large structures (Liberty ships, Comet airliner) and allows <b>damage-tolerant design</b>: inspect for cracks and replace before they reach critical size. Crack growth per cycle follows the Paris law $\frac{da}{dN}=C(\Delta K)^m$.</p>
<h3>Plasticity, creep and viscoelasticity</h3>
<p>Beyond yield, metals deform plastically (dislocation motion), with strain hardening. At high temperatures (above ~0.4 × melting point in kelvin), materials creep slowly under constant load: turbine blades, solder joints, plastics even at room temperature. Polymers and tissues are viscoelastic: response depends on loading rate and time (stress relaxation).</p>
<h3>Composites and anisotropy</h3>
<p>Fibre composites are stiff and strong along fibres, weak across them; laminates stack plies at different angles. Failure modes: fibre breakage, matrix cracking, delamination.</p>
<h3>Computation</h3>
<p>Finite element analysis computes stress fields in complex parts; results need mesh convergence checks and sensible boundary conditions. Garbage in, colourful garbage out.</p>
''' + P(('A plate has a 2 mm edge crack, stress 200 MPa, Y = 1.12. K? Fracture if $K_{IC}=30$ MPa√m?', '$K=1.12\\times200\\sqrt{\\pi\\times0.002}=17.8$ MPa√m: below 30, no fracture yet. Critical crack $a_c=\\frac1\\pi(\\frac{30}{224})^2\\approx5.7$ mm.'),
('Why does polishing and shot-peening a spring improve its fatigue life?', 'Smooth surfaces remove crack initiation sites; shot peening adds compressive residual stress that resists crack opening.'),
('Why do plastic brackets sag over months under constant load?', 'Creep: polymers deform slowly under sustained stress, even at room temperature.')), ['d9-6', 'd1-39'])

add('d9-8', 'Core', r'''
<p>Machine elements are the standard building blocks of machines (shafts, bearings, gears, belts, fasteners, springs, couplings) and mechanisms convert one motion into another. Knowing them lets you design reliable machines from proven parts.</p>
<h2>Core ideas</h2>
<h3>Key elements</h3>
<ul><li><b>Shafts:</b> transmit torque; size for combined bending and torsion with fatigue; check critical speeds.</li>
<li><b>Bearings:</b> rolling element (ball, roller: low friction, rated by dynamic load $C$; life $L_{10}=(C/P)^3$ million revolutions for ball bearings) or plain/journal (sliding, hydrodynamic lubrication). Linear guides and bushings for straight motion.</li>
<li><b>Gears:</b> spur, helical (quieter), bevel (intersecting axes), worm (high reduction, often self-locking), planetary (compact high ratios). Ratio $=N_2/N_1$; torque multiplies, speed divides (minus losses). Involute tooth profile keeps the velocity ratio constant.</li>
<li><b>Belts and chains:</b> transmit power over distance; timing belts don't slip (3D printers).</li>
<li><b>Lead screws and ball screws:</b> rotary to linear; ball screws are efficient and precise.</li>
<li><b>Fasteners:</b> bolts are preloaded (tightened to ~70–90% of proof load) so joints stay clamped under service loads; thread-locking; welds, adhesives, rivets.</li>
<li><b>Springs:</b> coil ($k=\frac{Gd^4}{8D^3n}$), leaf, torsion, flexures (compliant mechanisms with no friction or backlash).</li>
<li><b>Couplings, clutches, brakes.</b></li></ul>
<h3>Mechanisms</h3>
<p>Linkages (four-bar linkage: crank–rocker, double-rocker; Grashof condition decides if a link can fully rotate), slider–crank (engines, pumps), cams and followers (programmed motion), ratchets, Geneva drives (intermittent motion). Degrees of freedom of a planar linkage by Grübler's formula: $F=3(n-1)-2j_1-j_2$.</p>
<h3>Precision issues</h3>
<p>Backlash (play in gears and screws), compliance, friction and stick–slip, thermal growth, wear. Strategies: preloading, anti-backlash gears, harmonic drives (zero backlash, high ratio: robot joints), kinematic coupling (exactly constrained designs).</p>
''' + P(('A motor gives 2 N·m at 3000 rpm into a 10:1 gearbox (90% efficient). Output torque and speed?', '18 N·m at 300 rpm.'),
('A ball bearing with C = 10 kN carries P = 1 kN. L10 life in millions of revolutions?', '$10^3=1000$ million revolutions.'),
('Degrees of freedom of a four-bar linkage (4 links including ground, 4 pin joints)?', '$3(3)-2(4)=1$.')), ['d9-6'])

add('d9-9', 'Core', r'''
<p>Thermal engineering applies thermodynamics to real machines and processes: engines, power plants, refrigerators, heat pumps, HVAC and thermal management of electronics and batteries.</p>
<h2>Core ideas</h2>
<h3>Energy balances on control volumes</h3>
<p>For steady flow devices (turbines, compressors, pumps, nozzles, heat exchangers): $\dot Q-\dot W=\dot m(\Delta h+\Delta\frac{v^2}{2}+g\Delta z)$. Enthalpy $h$ comes from property tables or equations of state (CoolProp). Entropy balances add the second-law check; isentropic efficiency compares real devices with ideal ones.</p>
<h3>Power cycles</h3>
<ul><li><b>Rankine</b> (steam power plants): pump water → boiler → turbine → condenser. ~33–45% efficient.</li>
<li><b>Brayton</b> (gas turbines, jet engines): compress air → burn fuel → expand through a turbine. Combined cycles use the exhaust heat in a Rankine cycle: ~60%.</li>
<li><b>Otto and Diesel</b> (internal combustion engines): efficiency rises with compression ratio.</li></ul>
<p>All bounded by Carnot $1-T_C/T_H$.</p>
<h3>Refrigeration and heat pumps</h3>
<p>Vapour-compression cycle: compressor → condenser (rejects heat) → expansion valve → evaporator (absorbs heat). Coefficient of performance COP = useful heat / work; Carnot limit for heating $\frac{T_H}{T_H-T_C}$. Heat pumps deliver 3–5 units of heat per unit of electricity, a key decarbonisation technology. Refrigerants are chosen for properties, safety and low global warming potential.</p>
<h3>Psychrometrics</h3>
<p>Moist air properties (humidity, dew point, wet-bulb temperature) govern HVAC, cleanrooms, cooling towers and lab climate control.</p>
<h3>Thermal management</h3>
<p>Electronics and batteries must stay within temperature limits (a rough rule: every 10 °C rise halves component life). Use heat sinks, fans, heat pipes, liquid cooling, thermal interface materials; model with thermal resistance networks; verify with thermocouples and IR cameras.</p>
''' + P(('A heat pump runs between 0 °C outside and 35 °C water. Carnot COP for heating?', '$308/35\\approx8.8$; real units achieve maybe 3–4.'),
('A chip dissipates 20 W; junction-to-ambient thermal resistance is 3 K/W; ambient 30 °C. Junction temperature?', '90 °C.'),
('Why do combined-cycle plants beat simple gas turbines?', 'They recover high-temperature exhaust heat to drive a steam cycle, using more of the fuel\'s energy.')), ['d2-11', 'd9-1'])

add('d9-10', 'Core', r'''
<p>Heat transfer quantifies how fast heat moves by conduction, convection and radiation. The physics lesson introduced the mechanisms; this one adds the engineering tools for designing heat sinks, insulation, heat exchangers and thermal processes.</p>
<h2>Core ideas</h2>
<h3>Thermal resistance networks</h3>
<p>Steady 1D conduction through a slab: $R=\frac{L}{kA}$; cylinder: $\frac{\ln(r_2/r_1)}{2\pi kL}$; convection: $\frac{1}{hA}$; contact resistances at interfaces. Series resistances add; parallel ones combine like electrical resistors. $\dot Q=\Delta T/R_{total}$. Adding insulation to a thin pipe can increase heat loss below the critical radius $r_c=k/h$.</p>
<h3>Transient conduction</h3>
<p>Lumped capacitance when $Bi&lt;0.1$: $T-T_\infty=(T_0-T_\infty)e^{-t/\tau}$, $\tau=\frac{\rho Vc}{hA}$. Otherwise solve the heat equation (charts, series solutions, numerics). Fourier number $Fo=\alpha t/L^2$ measures how far heat has diffused.</p>
<h3>Convection</h3>
<p>$h$ depends on flow; use dimensionless correlations: $Nu=hL/k=f(Re,Pr)$ for forced convection (e.g. turbulent pipe flow, Dittus–Boelter $Nu=0.023Re^{0.8}Pr^{0.4}$) and $Nu=f(Ra)$ for natural convection. Typical $h$: still air 5–25, forced air 25–250, water 100–10,000, boiling and condensation up to $10^5$ W/m²·K.</p>
<h3>Fins and heat sinks</h3>
<p>Fins add area; their effectiveness falls as they get long and thin (fin efficiency). Heat sink design balances fin spacing against airflow resistance.</p>
<h3>Radiation</h3>
<p>$\dot Q=\varepsilon\sigma A(T_s^4-T_{sur}^4)$; between surfaces, view factors and surface resistances. Emissivity: polished metal ~0.05, paint and skin ~0.9. Dominant in space, furnaces and at high temperatures.</p>
<h3>Heat exchangers</h3>
<p>Parallel-flow, counter-flow (more effective), cross-flow, shell-and-tube, plate. Design with log-mean temperature difference ($\dot Q=UA\Delta T_{lm}$) or effectiveness–NTU methods.</p>
''' + P(('A 0.2 m thick wall (k = 0.8) with h = 10 W/m²K on both sides, 1 m², ΔT = 25 K. Heat flow?', '$R=0.1+0.25+0.1=0.45$ K/W; $\\dot Q=55.6$ W.'),
('Why is counter-flow more effective than parallel-flow?', 'It keeps a more uniform temperature difference along the length and lets the cold outlet approach the hot inlet temperature.'),
('Radiative loss from 1 m² of skin at 34 °C to walls at 20 °C (ε = 0.95)?', '$0.95\\times5.67\\times10^{-8}(307^4-293^4)\\approx81$ W.')), ['d9-9', 'd1-33'])
