import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d12-16', 'Core', r'''
<p>CAD software is how mechanical ideas become manufacturable parts. FreeCAD is free and open source; Fusion is the common commercial choice for hobbyists and small teams. The technical drawing lesson covers the concepts; this one is about working effectively in the software.</p>
<h2>Core ideas</h2>
<h3>Parametric modelling workflow</h3>
<ol><li>Create a <b>sketch</b> on a plane or face: draw geometry, then add <b>constraints</b> (coincident, horizontal, parallel, tangent, equal) and dimensions until it is fully constrained (the software tells you).</li>
<li>Turn sketches into solids with features: pad/extrude, pocket, revolve, loft, sweep, then fillet, chamfer, shell, holes and patterns.</li>
<li>Build up a feature tree; edit any earlier feature and the model rebuilds.</li>
<li>Assemble parts with joints; check interference and motion.</li>
<li>Produce drawings, exports (STEP for manufacturing, STL/3MF for printing) and renders.</li></ol>
<h3>Habits that avoid pain</h3>
<ul><li><b>Design intent:</b> dimension from datums that matter functionally, not from arbitrary edges, so changes propagate sensibly.</li>
<li><b>Avoid the topological naming problem</b> (a classic FreeCAD frustration): sketch on origin planes and datum planes rather than on model faces where possible, so edits don't break later features.</li>
<li>Drive dimensions from a <b>spreadsheet of parameters</b> (wall thickness, bolt size, clearance) so a design can be rescaled in one place.</li>
<li>Name features and bodies; keep the tree tidy; model in the order a machinist would make it.</li>
<li>Model fasteners and bearings from supplier STEP files rather than drawing them.</li></ul>
<h3>FreeCAD specifics</h3>
<p>Workbenches for different tasks: Part Design (parametric solids), Sketcher, Assembly, TechDraw (drawings), FEM (finite element analysis), Path (CAM), Spreadsheet. It's scriptable in Python, so you can generate families of parts programmatically: useful for lab fixtures and arrays of components.</p>
''' + C('''
# FreeCAD Python console: a parametric mounting plate
import FreeCAD as App, Part
doc = App.newDocument("plate")
box = doc.addObject("Part::Box", "Plate")
box.Length, box.Width, box.Height = 80, 40, 5
hole = doc.addObject("Part::Cylinder", "Hole"); hole.Radius, hole.Height = 2.5, 10
hole.Placement.Base = App.Vector(10, 20, -1)
cut = doc.addObject("Part::Cut", "Result"); cut.Base, cut.Tool = box, hole
doc.recompute(); Part.export([cut], "plate.step")
''') + r'''
<h3>Alternatives</h3>
<p>Onshape (browser-based, good for collaboration), SolidWorks and NX (industry standard), OpenSCAD and CadQuery/build123d (code-first CAD, excellent for parametric scientific hardware), Blender (visualisation, not engineering), KiCad for electronics enclosure integration.</p>
''' + P(('Your model breaks when you change an early dimension. Likely cause?', 'Later features reference faces or edges whose identity changed (topological naming); re-anchor sketches to datum planes and origin geometry.'),
('You need 12 variants of a bracket differing only in hole spacing. Approach?', 'Parameterise the spacing in a spreadsheet or use code-based CAD (CadQuery, FreeCAD scripting) to generate all variants.'),
('Which format do you send for CNC machining, and which for 3D printing?', 'STEP (solid, exact) for machining; STL or 3MF (mesh) for printing.')), ['d9-3', 'd9-26'])

add('d12-17', 'Core', r'''
<p>KiCad is a free, professional-grade tool for designing printed circuit boards, used from hobby projects to commercial hardware. It covers schematic capture, layout, 3D visualisation and manufacturing outputs. The PCB design lesson covers principles; this one is the workflow.</p>
<h2>Core ideas</h2>
<h3>The workflow</h3>
<ol><li><b>Schematic editor:</b> place symbols, wire them, add power flags, annotate references (R1, C3), assign footprints to every symbol, and run the electrical rules check (ERC).</li>
<li><b>PCB editor:</b> import the netlist, define the board outline and stack-up, place components (group by function, keep high-current and sensitive parts apart), route traces, add ground pours, vias and silkscreen.</li>
<li><b>Design rules check (DRC):</b> set clearances, trace widths, via and drill sizes from your manufacturer's capability sheet, then fix every error before ordering.</li>
<li><b>3D view</b> to check mechanical fit against the enclosure (export STEP for CAD).</li>
<li><b>Outputs:</b> Gerbers, drill files, position file and BOM; many fabricators accept KiCad project files directly.</li></ol>
<h3>Practical tips</h3>
<ul><li><b>Footprint errors are the expensive mistake.</b> Check every footprint against the datasheet's recommended land pattern, especially pin order and pitch, and print the layout at 1:1 to test against the real part.</li>
<li>Use the built-in and manufacturer-provided libraries, but verify them; keep project-specific libraries inside the repository so the project is self-contained.</li>
<li>Add test points, mounting holes, polarity marks, a version string and your name in silkscreen.</li>
<li>Set net classes (power nets wider than signals) and use the calculator for trace width versus current.</li>
<li>KiCad projects are text files, so they work well with Git; commit the project, libraries and fabrication outputs for each revision.</li>
<li>Order a small batch first, assemble and test one board before building many.</li></ul>
<h3>Scripting and automation</h3>
<p>KiCad has a Python API for batch tasks (generating panels, placing arrays, custom BOM scripts), and <code>kibot</code> automates fabrication outputs in CI so every commit can produce a verified manufacturing package.</p>
''' + P(('ERC passes but the board is dead on arrival: everything shares a net that shouldn\'t. What check was likely skipped?', 'Careful review of the netlist and DRC on the layout, plus visual inspection of pours (a ground pour can short nets if clearances or net assignments are wrong).'),
('Why print the PCB layout at 1:1 before ordering?', 'To check footprints and connector spacing against the physical components and enclosure.'),
('Why keep project-specific symbol and footprint libraries inside the repository?', 'So the design opens identically for anyone and in future versions, without depending on your local library state.')), ['d9-18', 'd12-11'])

add('d12-18', 'Core', r'''
<p>SPICE simulates electronic circuits numerically: you describe components and connections, and it computes voltages and currents over time, frequency or operating conditions. It lets you test and tune a circuit before building it.</p>
<h2>Core ideas</h2>
<h3>Analysis types</h3>
<ul><li><b>Operating point (.op):</b> DC voltages and currents with everything settled: check bias points and power dissipation.</li>
<li><b>DC sweep (.dc):</b> vary a source to get transfer characteristics or I–V curves.</li>
<li><b>Transient (.tran):</b> behaviour over time: switching, startup, ringing, PWM, oscillators.</li>
<li><b>AC (.ac):</b> small-signal frequency response: filters, amplifier gain and phase, stability margins.</li>
<li><b>Noise, Fourier, parameter sweeps (.step) and Monte Carlo</b> over component tolerances.</li></ul>
<h3>A netlist</h3>
''' + C('''
* RC low-pass filter
V1 in 0 AC 1 SINE(0 1 1k)
R1 in out 1k
C1 out 0 100n
.ac dec 100 10 1Meg        ; frequency response, 10 Hz to 1 MHz
.tran 0 5m 0 1u            ; 5 ms transient
.end
''') + r'''
<p>Most people draw a schematic instead (LTspice, ngspice with KiCad, QSPICE, Falstad for quick intuition) and the tool generates the netlist. Cutoff here is $f_c=\frac{1}{2\pi RC}\approx1.6$ kHz, which the AC analysis should confirm with a −3 dB point and a −45° phase shift there.</p>
<h3>Models matter</h3>
<p>Results are only as good as the device models. Download manufacturer SPICE models for op-amps, MOSFETs and diodes rather than using generic ones; check that the model covers your conditions (voltage, temperature, frequency). Include parasitics that dominate real behaviour: capacitor ESR and ESL, inductor resistance and saturation, trace inductance, and source impedance.</p>
<h3>Convergence and sanity</h3>
<p>Simulations that fail to converge usually need initial conditions (<code>.ic</code>), a small series resistance to break ideal loops, relaxed tolerances, or a smaller maximum timestep. Always sanity-check against hand calculations: if the simulator disagrees with a back-of-envelope estimate, one of them is wrong and you need to find out which.</p>
<h3>Beyond circuits</h3>
<p>The same approach applies to other domains: Modelica and Simulink for multi-domain system simulation, and SPICE-like solvers inside PCB tools for signal and power integrity.</p>
''' + P(('An op-amp circuit simulates perfectly but oscillates on the bench. What was likely missing?', 'Real-world parasitics and supply impedance, plus an incomplete op-amp model; add decoupling, trace inductance and check phase margin with an AC stability analysis.'),
('Which analysis gives a filter\'s −3 dB cutoff?', 'AC analysis (frequency sweep).'),
('Why do Monte Carlo analysis over component tolerances?', 'Real components vary (1–20%); it shows whether the design still meets spec across the production spread.')), ['d9-15', 'd9-14'])

add('d12-19', 'Advanced', r'''
<p>ROS 2 (Robot Operating System) is the standard middleware for building robots: it handles communication between components, provides drivers and algorithms, and gives tools for visualisation, simulation and debugging. Despite the name, it's a framework, not an operating system.</p>
<h2>Core ideas</h2>
<h3>The computation graph</h3>
<p>A robot is built from <b>nodes</b> (processes doing one job: camera driver, perception, planner, motor controller) that communicate by:</p>
<ul><li><b>Topics:</b> asynchronous publish/subscribe streams of typed <b>messages</b> (sensor data, velocity commands).</li>
<li><b>Services:</b> synchronous request/response calls.</li>
<li><b>Actions:</b> long-running goals with feedback and cancellation (navigate to a pose).</li>
<li><b>Parameters:</b> per-node configuration, changeable at runtime.</li></ul>
<p>ROS 2 uses DDS underneath, giving real-time-friendly behaviour, security options and configurable <b>quality of service</b> (reliable versus best-effort, history depth): important for lossy wireless links and high-rate sensors.</p>
''' + C('''
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

class Avoider(Node):
    def __init__(self):
        super().__init__("avoider")
        self.pub = self.create_publisher(Twist, "cmd_vel", 10)
        self.create_subscription(LaserScan, "scan", self.on_scan, 10)
    def on_scan(self, msg):
        ahead = min(msg.ranges[len(msg.ranges)//2 - 10 : len(msg.ranges)//2 + 10])
        cmd = Twist()
        cmd.linear.x = 0.0 if ahead < 0.5 else 0.3
        cmd.angular.z = 0.8 if ahead < 0.5 else 0.0
        self.pub.publish(cmd)

rclpy.init(); rclpy.spin(Avoider())
''') + r'''
<h3>Core tooling</h3>
<p><code>ros2 topic echo/hz/list</code> and <code>ros2 node info</code> for introspection; <b>rviz2</b> for 3D visualisation of sensors, frames and plans; <b>rqt</b> plots and graphs; <b>rosbag2</b> records and replays all messages (essential for debugging and for building datasets); <b>tf2</b> tracks coordinate frame transforms over time (base, sensors, gripper), which is one of ROS's most valuable pieces; launch files start whole systems with parameters.</p>
<h3>Ecosystem</h3>
<p>Nav2 (autonomous navigation: mapping, localisation, planning, recovery), MoveIt 2 (arm motion planning and manipulation), ros2_control (hardware interfaces and controllers), Gazebo and Isaac Sim (simulation), SLAM Toolbox, perception packages, and micro-ROS for microcontrollers.</p>
<h3>Practical advice</h3>
<p>Develop in simulation first; keep nodes small and single-purpose; use the standard message types so your components interoperate; record bags of every real run; be careful with real-time guarantees (plain Linux is not real-time; use PREEMPT_RT or dedicated controllers for hard deadlines); and remember that ROS is for integration, while the control loops that must never miss a deadline usually live in firmware.</p>
''' + P(('Why use actions rather than services for "drive to the kitchen"?', 'It takes a long time and needs progress feedback and the ability to cancel; services block until completion.'),
('Your camera topic shows frames at 2 Hz instead of 30. Which tool do you reach for first?', '<code>ros2 topic hz</code> to measure the real rate, then check QoS settings, bandwidth and CPU load.'),
('What does tf2 solve?', 'Keeping track of the time-varying transforms between coordinate frames so sensor data can be converted into a common frame correctly.')), ['d9-24', 'd12-12'])

add('d12-20', 'Foundation', r'''
<p>Scientific literature databases are where published knowledge lives. Using them well, with reference management and alerts, is the difference between knowing your field and rediscovering it.</p>
<h2>Core ideas</h2>
<h3>The main databases</h3>
<table><tr><th>Resource</th><th>Strengths</th></tr>
<tr><td><b>PubMed</b></td><td>biomedical literature, free, MeSH controlled vocabulary, excellent filters</td></tr>
<tr><td><b>Europe PMC</b></td><td>PubMed plus preprints, full-text search, patents, grant links</td></tr>
<tr><td><b>Web of Science, Scopus</b></td><td>cross-disciplinary, citation analysis (subscription)</td></tr>
<tr><td><b>Google Scholar</b></td><td>broadest coverage including theses and reports; no quality filter; "cited by" is useful</td></tr>
<tr><td><b>Semantic Scholar, OpenAlex</b></td><td>open metadata, citation graphs, APIs for programmatic analysis</td></tr>
<tr><td><b>arXiv, bioRxiv, medRxiv</b></td><td>preprints: the fastest route to current work (not peer reviewed)</td></tr>
<tr><td><b>Cochrane Library</b></td><td>systematic reviews in health</td></tr></table>
<h3>Searching well</h3>
<p>Combine synonyms with OR and concepts with AND; use MeSH terms alongside free text; use quotation marks for phrases and truncation (<code>neuro*</code>); filter by date, species, article type and language; then <b>chase citations</b> both backward (references) and forward (citing papers). Save searches and set email alerts for new matches, and follow key authors. Record the exact query and date for systematic reviews.</p>
<h3>Reference management</h3>
<p>Zotero (free, open), Mendeley, Paperpile or EndNote: capture papers from the browser with one click, store PDFs, tag and organise, annotate, and insert citations into Word, Google Docs or LaTeX (BibTeX export). Keep a consistent tagging scheme and a short note per paper ("what it shows, why it matters, one caveat"). Sync across devices and back up the library.</p>
<h3>Access</h3>
<p>Use your institution's proxy or VPN; <b>Unpaywall</b> and Open Access Button find legal free versions; preprints often carry the same content; email the corresponding author (most are happy to send a copy).</p>
<h3>AI-assisted search</h3>
<p>Tools like Elicit, Consensus, Scite and Semantic Scholar's assistants help triage and summarise literature, and Connected Papers or ResearchRabbit visualise citation neighbourhoods. Verify every claim and citation against the actual paper: fabricated or misattributed references are a known failure mode.</p>
''' + P(('Find reviews on CRISPR base editing from the last three years in PubMed. Sketch the query and filters.', '("base editing" OR "base editor*") AND (CRISPR) with filters: Review, last 3 years, English; add MeSH terms such as "Gene Editing" for recall.'),
('Why follow citations forward as well as backward?', 'Forward citations show how the field developed after the paper, including corrections, replications and contradictions.'),
('An AI tool gives you a perfectly relevant reference. What must you do before citing it?', 'Verify it exists (DOI/PubMed) and read the relevant section to confirm it supports the claim.')), ['d11-7'])
