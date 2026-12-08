L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d9-25', 'Core', r'''
<p>Computer-aided manufacturing (CAM) turns CAD models into instructions for machines that make parts: CNC mills, lathes, routers, laser cutters, waterjets. Understanding manufacturing processes lets you design parts that can actually be made well and cheaply.</p>
<h2>Core ideas</h2>
<h3>Subtractive machining</h3>
<ul><li><b>Milling:</b> rotating cutters remove material from a fixed workpiece; 3-axis for prismatic parts, 5-axis for complex shapes.</li>
<li><b>Turning (lathe):</b> rotating workpiece, stationary tool; cylindrical parts.</li>
<li>Drilling, grinding (fine finishes), EDM (electrical discharge, hard materials and sharp internal corners).</li></ul>
<h3>CAM workflow</h3>
<ol><li>Import the model; define stock and work coordinate system (part zero).</li>
<li>Choose fixturing (how the part is held).</li>
<li>Choose operations and tools: roughing (remove bulk fast: adaptive/high-efficiency toolpaths), then finishing.</li>
<li>Set feeds and speeds: spindle speed $n=\frac{v_c}{\pi D}$ from the material's cutting speed; feed rate $=n\times\text{teeth}\times f_z$ (chip load).</li>
<li>Simulate to catch collisions and gouges.</li>
<li>Post-process into <b>G-code</b> for the specific machine.</li></ol>
<pre><code>G21 G90           ; mm, absolute
G0 X0 Y0 Z5       ; rapid move
M3 S8000          ; spindle on, 8000 rpm
G1 Z-1 F200       ; plunge at 200 mm/min
G1 X40 F800       ; cut
G2 X50 Y10 I0 J10 ; clockwise arc</code></pre>
<h3>Other processes</h3>
<p>Sheet metal (laser or punch cutting, bending), injection moulding (cheap per part at volume, expensive moulds), casting, forging, extrusion, laser cutting of flat stock, PCB fabrication, and additive manufacturing (next lesson). Choose by quantity, material, geometry, tolerance and cost.</p>
<h3>Design for manufacturing</h3>
<p>Internal corners need radii (cutters are round); avoid deep narrow pockets; minimise setups (features accessible from few directions); standard hole sizes and threads; realistic tolerances only where function needs them; uniform wall thickness and draft angles for moulding.</p>
''' + P(('Aluminium cutting speed 300 m/min with a 10 mm cutter. Spindle speed?', '$300{,}000/(\\pi\\times10)\\approx9550$ rpm.'),
('3 flutes, chip load 0.05 mm/tooth at 9550 rpm. Feed rate?', '$9550\\times3\\times0.05\\approx1430$ mm/min.'),
('Why can\'t a milled pocket have perfectly sharp internal vertical corners?', 'The cutter is round, leaving a radius equal to the tool radius (use EDM or design a radius).')), ['d9-3'])

add('d9-26', 'Foundation', r'''
<p>3D printing (additive manufacturing) builds parts layer by layer directly from digital models. It makes rapid prototyping cheap and enables geometries impossible with traditional methods, from custom lab equipment to patient-specific implants.</p>
<h2>Core ideas</h2>
<h3>Main technologies</h3>
<table><tr><th>Process</th><th>How</th><th>Strengths / weaknesses</th></tr>
<tr><td>FDM/FFF</td><td>extrude molten thermoplastic filament</td><td>cheap, many materials (PLA, PETG, ABS, nylon, TPU); visible layers, anisotropic strength</td></tr>
<tr><td>SLA / DLP / MSLA</td><td>cure liquid resin with UV light</td><td>fine detail, smooth surfaces; resins can be brittle and need washing and post-curing</td></tr>
<tr><td>SLS / MJF</td><td>fuse polymer powder (usually nylon) with laser or infrared</td><td>no supports needed, strong functional parts</td></tr>
<tr><td>Metal (L-PBF/DMLS, binder jet)</td><td>laser-melt metal powder</td><td>complex metal parts (titanium implants, aerospace); expensive, post-processing</td></tr>
<tr><td>Bioprinting</td><td>extrude cell-laden hydrogels</td><td>tissue engineering research</td></tr></table>
<h3>Workflow</h3>
<p>CAD → export mesh (STL, 3MF) → <b>slicer</b> (Cura, PrusaSlicer, Bambu Studio) sets layer height, walls, infill, supports, orientation → G-code → print → post-process (remove supports, sand, anneal, cure).</p>
<h3>Design for additive</h3>
<ul><li><b>Orientation</b> decides strength (FDM parts are weakest between layers), surface quality and supports.</li>
<li><b>Overhangs</b> beyond ~45° need supports; design chamfers instead of flat overhangs; bridges have limits.</li>
<li><b>Tolerances:</b> holes print small; add clearance (~0.2–0.4 mm for FDM fits).</li>
<li>Minimum wall thickness (~2 nozzle widths), avoid tiny features.</li>
<li>Use the freedom: lattices, internal channels, consolidated assemblies, living hinges, topology-optimised shapes.</li></ul>
<h3>Prototyping strategy</h3>
<p>Print early and often; test fit and function, not looks. Combine prints with off-the-shelf parts (bearings, screws via heat-set inserts). Know when to switch to machining or moulding for strength, precision or volume.</p>
''' + P(('A part fails by splitting along layers under load. What would you change?', 'Reorient so layers aren\'t perpendicular to the main stress, increase walls and temperature for better layer bonding, or use a stronger process/material.'),
('Why print a 10 mm hole as 10.3 mm in CAD on an FDM printer?', 'FDM holes come out undersized from extrusion width and polygonisation; the allowance gives the intended fit.'),
('When is SLA preferred over FDM?', 'For small, detailed, smooth parts (microfluidic moulds, dental models, fine mechanisms).')), ['d9-3'])

