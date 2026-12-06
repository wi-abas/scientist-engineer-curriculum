L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d10-21', 'Core', r'''
<p>Human-computer interaction (HCI) studies how people use technology and how to design it so it's usable, useful and humane. Scientific software, medical devices and AI tools all fail in practice when this is ignored, sometimes fatally.</p>
<h2>Core ideas</h2>
<h3>Design principles</h3>
<p>Norman's basics: <b>affordances</b> (what an object suggests you can do), <b>signifiers</b> (visible cues), <b>mapping</b> (controls matching their effects: stove knobs arranged like burners), <b>feedback</b> (the system tells you what happened), <b>constraints</b> (make errors impossible), and a clear <b>conceptual model</b>. Nielsen's heuristics add: visibility of system status, match with the real world, user control and freedom, consistency, error prevention, recognition over recall, flexibility, minimalist design, helpful error messages, documentation.</p>
<h3>Human capabilities</h3>
<p>Working memory holds only a few items; attention is limited and selective; <b>Fitts's law</b> says pointing time grows with distance and shrinks with target size; <b>Hick's law</b> says choice time grows with the number of options; response times under ~100 ms feel instant, ~1 s keeps flow, over ~10 s loses attention. Design for colour-blindness, low vision, motor and cognitive differences (WCAG accessibility guidelines).</p>
<h3>Process</h3>
<p>User research (interviews, contextual inquiry, task analysis) → personas and scenarios → sketches and wireframes → prototypes (paper to interactive) → <b>usability testing</b> (five participants thinking aloud find most major problems) → iterate → deploy and measure. Measure effectiveness, efficiency and satisfaction (SUS questionnaire), and task-level error rates.</p>
<h3>Errors and safety-critical interfaces</h3>
<p>Distinguish slips (right intention, wrong action) from mistakes (wrong intention). Blaming "human error" usually hides bad design. Infusion pumps with confusing number entry have caused overdoses; alarm fatigue in intensive care causes ignored alerts. Good practice: forcing functions, confirmations only for truly dangerous actions, undo, sensible defaults, clear units.</p>
<h3>Interacting with AI</h3>
<p>Communicate uncertainty, make capabilities and limits legible, support verification, avoid automation bias, keep humans meaningfully in control, and design for graceful failure.</p>
''' + P(('Why is "the user made an error" usually an inadequate conclusion?', 'Predictable errors come from design that permits or invites them; redesign (constraints, feedback, clearer mapping) prevents recurrence.'),
('By Fitts\'s law, how do you make a frequently used button faster to hit?', 'Make it bigger and place it closer to where the cursor already is (screen edges and corners are effectively infinite targets).'),
('How many users typically reveal most major usability problems in testing?', 'About five per round, with iterative rounds.')), ['d9-2'])

add('d10-22', 'Advanced', r'''
<p>Scientific machine learning (SciML) combines machine learning with physical laws and mechanistic models. Pure ML ignores known physics and needs vast data; pure simulation is slow and needs full knowledge. SciML aims for the best of both: fast, data-efficient, physically consistent models.</p>
<h2>Core ideas</h2>
<h3>Why combine them</h3>
<p>Scientific data are often scarce, expensive and noisy, and we usually know constraints (conservation laws, symmetries, boundary conditions). Encoding these as <b>inductive biases</b> improves accuracy, data efficiency and extrapolation, and keeps predictions physically plausible.</p>
<h3>Main approaches</h3>
<ul><li><b>Surrogate models (emulators):</b> train a network on simulation outputs to replace an expensive solver, giving speedups of 10³–10⁶ for design optimisation, uncertainty quantification and real-time control. GraphCast and similar weather models now match or beat traditional numerical forecasts at a fraction of the compute.</li>
<li><b>Physics-informed neural networks (PINNs):</b> include the PDE residual in the loss, so the network satisfies the equation as well as the data; useful for inverse problems and sparse data, though they can be hard to train.</li>
<li><b>Neural operators</b> (Fourier neural operators, DeepONet): learn mappings between function spaces, so one model solves a family of PDEs for many inputs and resolutions.</li>
<li><b>Neural differential equations:</b> learn the right-hand side of an ODE/PDE from data; <b>universal differential equations</b> replace only the unknown terms in a mechanistic model, keeping known physics.</li>
<li><b>Symbolic regression</b> and sparse identification (SINDy) discover interpretable equations from data.</li>
<li><b>ML interatomic potentials</b> (MACE, NequIP) trained on quantum calculations give near-DFT accuracy at MD speed, with equivariance to rotations built in.</li>
<li><b>Differentiable simulation:</b> write the simulator in an autodiff framework (JAX) so gradients flow through it for parameter fitting and design.</li></ul>
<h3>Practice and pitfalls</h3>
<p>Test extrapolation, not just interpolation; quantify uncertainty (ensembles, Bayesian methods, conformal prediction); respect conservation and symmetry where possible; validate against held-out simulations and experiments; beware benchmarks where simple baselines (interpolation, classical solvers) are competitive.</p>
''' + P(('Why is a 10,000× speedup from a surrogate useful even if it is slightly less accurate?', 'It makes optimisation, uncertainty quantification and real-time use feasible, with high-fidelity simulation reserved for final verification.'),
('What does a PINN add to the loss function?', 'The residual of the governing PDE (and boundary/initial conditions) evaluated at sampled points.'),
('Why build rotational equivariance into an interatomic potential?', 'Physics doesn\'t depend on orientation; equivariance guarantees consistent predictions and cuts the data needed to learn it.')), ['d7-10', 'd1-33', 'd2-28'])

add('d10-23', 'Advanced', r'''
<p>A digital twin is a simulation of a specific physical object or system, kept in sync with it through sensor data, used to monitor, predict and optimise. Physical simulation is its engine; the "twin" aspect is the continuous link to reality.</p>
<h2>Core ideas</h2>
<h3>What makes a twin different from a model</h3>
<p>A model describes a class of systems; a digital twin tracks <b>this</b> turbine, patient or production line: calibrated to its parameters, updated with live data, and used for decisions about it. Levels: digital model (no automatic link), digital shadow (one-way data flow), digital twin (two-way: the twin also influences the physical system).</p>
<h3>Ingredients</h3>
<ul><li><b>Physics models</b> (FEA, CFD, multibody dynamics, system-level models) and/or data-driven surrogates.</li>
<li><b>Data assimilation:</b> Kalman filters, particle filters, Bayesian calibration to fuse measurements with the model and estimate hidden states and parameters.</li>
<li><b>Uncertainty quantification:</b> propagate parameter and model uncertainty; report ranges, not point predictions.</li>
<li><b>Interfaces:</b> sensors, IoT connectivity, dashboards, control actions.</li></ul>
<h3>Uses</h3>
<p>Predictive maintenance (estimate remaining useful life of bearings, batteries, engines), virtual sensing (infer quantities you can't measure directly), what-if analysis and optimisation (scheduling, control set-points), operator training, design feedback from fleet data. In medicine: cardiac electromechanics models personalised to a patient's imaging (approved for some cardiovascular planning), tumour growth models, and digital twins of trial populations.</p>
<h3>Challenges</h3>
<p>Model fidelity vs speed (real-time needs surrogates or reduced-order models), calibration with limited sensors, drift as the physical system ages, data quality and integration across vendors, validation and regulatory acceptance, and cybersecurity (a twin connected to control systems is an attack surface).</p>
<h3>Reduced-order modelling</h3>
<p>Project high-fidelity models onto a few dominant modes (proper orthogonal decomposition, reduced basis methods) to run thousands of times faster while retaining the essential physics.</p>
''' + P(('Why does a digital twin need uncertainty quantification?', 'Decisions (replace a part now or in a month) depend on confidence; a single predicted number hides risk.'),
('What distinguishes a digital shadow from a digital twin?', 'A shadow receives data from the physical system; a twin also feeds decisions or control actions back to it.'),
('Why are reduced-order models often necessary?', 'Full simulations are too slow for real-time monitoring or many-query tasks like optimisation.')), ['d10-22', 'd9-21', 'd2-28'])

add('d10-24', 'Advanced', r'''
<p>Computational materials discovery uses simulation, databases and machine learning to find materials with desired properties faster than trial-and-error synthesis. It targets batteries, catalysts, solar absorbers, superconductors, alloys and polymers.</p>
<h2>Core ideas</h2>
<h3>High-throughput computation</h3>
<p>Run density functional theory calculations automatically over thousands to millions of candidate structures: relax geometries, compute formation energies, band gaps, elastic constants, voltages. Databases: Materials Project, AFLOW, OQMD, NOMAD, with workflow tools (atomate, AiiDA) for reproducibility. Stability is judged by the <b>convex hull</b>: a compound is thermodynamically stable if no mixture of other phases has lower energy (the "energy above hull" measures metastability).</p>
<h3>Machine learning</h3>
<ul><li><b>Property prediction</b> from composition or structure with graph neural networks (CGCNN, MEGNet, M3GNet), orders of magnitude faster than DFT, used for screening.</li>
<li><b>ML interatomic potentials</b> enable large and long molecular dynamics with near-DFT accuracy (thermal transport, interfaces, diffusion).</li>
<li><b>Generative models</b> propose new crystal structures (diffusion models like MatterGen); candidates must be checked for stability and synthesisability.</li>
<li><b>Active learning and Bayesian optimisation</b> choose the next calculation or experiment to maximise information, closing the loop.</li></ul>
<p>Large-scale efforts (GNoME and similar) have proposed millions of candidate stable crystals; the key question is how many can actually be made and are genuinely novel, and independent analyses urge caution about such counts.</p>
<h3>From prediction to the lab</h3>
<p><b>Synthesisability</b> is the bottleneck: thermodynamic stability doesn't mean a route exists. Work on synthesis prediction, text mining of the literature for recipes, and <b>self-driving labs</b> (robotic synthesis and characterisation guided by ML) aims to close the gap. Characterisation (XRD, electron microscopy, spectroscopy) confirms what was actually made.</p>
<h3>Limitations</h3>
<p>DFT errors for band gaps and strongly correlated systems; entropy, defects, surfaces and kinetics are often ignored; datasets are biased toward well-studied chemistries; extrapolation beyond training chemistry is unreliable.</p>
''' + P(('What does "energy above hull = 0.05 eV/atom" mean?', 'The compound is slightly metastable: 50 meV/atom above the most stable combination of phases, often still synthesisable.'),
('Why is a predicted stable compound not necessarily makeable?', 'Thermodynamic stability says nothing about whether a kinetic route exists under accessible conditions.'),
('Why use an ML potential instead of DFT for simulating ionic diffusion in a battery electrode?', 'Diffusion needs long molecular dynamics on many atoms; DFT is far too slow, while ML potentials approach its accuracy at a tiny fraction of the cost.')), ['d3-26', 'd3-27', 'd7-5'])

add('d10-25', 'Advanced', r'''
<p>Climate and energy systems modelling quantifies how the climate responds to emissions and how energy systems can be built to cut them. It combines physics, data and optimisation, and informs some of the largest decisions societies make.</p>
<h2>Core ideas</h2>
<h3>The physical basis</h3>
<p>Earth's energy balance: incoming solar radiation versus outgoing infrared. Greenhouse gases absorb outgoing infrared and re-emit it, warming the surface. <b>Radiative forcing</b> measures the imbalance in W/m² (doubling CO₂ gives ~3.7 W/m²). <b>Climate sensitivity</b>: the equilibrium warming for doubled CO₂, likely ~2.5–4 °C, with feedbacks (water vapour and ice-albedo amplify; clouds are the largest uncertainty). Observed warming is ~1.3–1.5 °C above pre-industrial, with CO₂ above 420 ppm versus ~280 ppm pre-industrial. Warming is roughly proportional to <b>cumulative</b> CO₂ emissions, which is why net-zero matters.</p>
<h3>Climate models</h3>
<p>General circulation models solve the Navier–Stokes equations plus radiation, moisture and chemistry on a rotating sphere, coupled across atmosphere, ocean, land and ice, typically at ~25–100 km resolution. Processes below grid scale (clouds, convection, turbulence) are <b>parameterised</b>: the main source of spread between models. Ensembles (CMIP) across models and scenarios (SSPs) characterise uncertainty; regional downscaling and attribution studies link specific events to warming. ML emulators now accelerate both weather and climate modelling.</p>
<h3>Energy systems modelling</h3>
<p>Optimisation models (linear or mixed-integer programming: PyPSA, TIMES, OSeMOSYS) choose generation, storage and transmission to meet demand at least cost subject to constraints, with hourly resolution over representative years. Key issues: variable renewables need storage, flexible demand, transmission and firm low-carbon capacity; <b>levelised cost of energy</b> ignores timing, so system value matters more; sector coupling (electrifying transport, heat and industry) and hard-to-abate sectors (cement, steel, aviation, shipping).</p>
<h3>Numbers worth knowing</h3>
<p>Global emissions ~40 Gt CO₂ per year; solar and battery costs have fallen roughly 90% in a decade; a typical home heat pump delivers 3–4 units of heat per unit of electricity; electricity is about a fifth of final energy use today.</p>
<h3>Integrated assessment</h3>
<p>Models coupling climate, economy and land use explore mitigation pathways, carbon prices and the role of carbon removal; they embed value judgements (discount rates, equity) that should be made explicit.</p>
''' + P(('Why does warming depend on cumulative emissions rather than the annual rate?', 'CO₂ persists for centuries, so warming tracks the total added; stabilising temperature requires net-zero emissions, not merely lower ones.'),
('A heat pump with COP 3.5 replaces a 90% efficient gas boiler. When does it cut emissions?', 'When the grid\'s emissions per kWh of electricity are below ~3.9 times those of gas per kWh of heat: true in most grids today and improving as electricity decarbonises.'),
('Why can\'t levelised cost alone compare solar with gas?', 'It ignores when power is produced and the system costs of matching demand (storage, backup, transmission).')), ['d2-11', 'd1-35', 'd2-10'])
