L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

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

