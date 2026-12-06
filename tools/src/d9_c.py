L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d9-21', 'Core', r'''
<p>Control theory makes systems behave as desired despite disturbances and uncertainty, by measuring what's happening and adjusting the input: feedback. Thermostats, cruise control, drones, insulin pumps, robot joints and your body's homeostasis all use it.</p>
<h2>Core ideas</h2>
<h3>Open vs closed loop</h3>
<p>Open loop applies a pre-computed input (a toaster timer); it can't correct errors. Closed loop measures the output, compares it with the setpoint, and acts on the error. Feedback reduces sensitivity to disturbances and model errors but can cause instability if done badly.</p>
<h3>PID control</h3>
$$u(t)=K_pe(t)+K_i\int_0^te\,d\tau+K_d\frac{de}{dt}$$
<ul><li><b>P:</b> reacts to present error; alone usually leaves a steady-state error.</li>
<li><b>I:</b> accumulates past error, eliminating steady-state error; too much causes overshoot and oscillation; needs anti-windup when actuators saturate.</li>
<li><b>D:</b> reacts to the error's rate of change, adding damping; amplifies noise (filter it), often applied to the measurement rather than the error.</li></ul>
<div class="viz" data-viz="pid"></div>
<p>Tuning: manual (raise P until oscillation, add D to damp, add I to remove offset), Ziegler–Nichols, or model-based. PID controls the vast majority of industrial loops.</p>
<h3>Analysing stability</h3>
<p>Model the plant as a transfer function $G(s)$; with controller $C(s)$ and unity feedback the closed loop is $\frac{CG}{1+CG}$. Stable if all closed-loop poles have negative real parts. Tools: root locus (how poles move with gain), Bode plots and <b>gain and phase margins</b> (how much extra gain or delay the loop tolerates before oscillating), Nyquist criterion. Time delays are especially destabilising.</p>
<h3>Performance specifications</h3>
<p>Rise time, overshoot, settling time, steady-state error, disturbance rejection, noise sensitivity, robustness. Trade-offs are unavoidable: faster response often means more overshoot and noise sensitivity.</p>
<h3>Beyond PID</h3>
<p>State-space models $\dot{\mathbf x}=A\mathbf x+B\mathbf u$; state feedback with pole placement and LQR (optimal quadratic cost); observers and Kalman filters to estimate unmeasured states; feedforward to anticipate known disturbances; model predictive control (optimise future inputs under constraints, re-solved each step); adaptive and robust control; reinforcement learning for complex systems. Digital implementation: discretise and sample fast enough (10–20× the closed-loop bandwidth).</p>
''' + P(('A P-only controller with plant DC gain 1 and $K_p=4$: steady-state error for a unit step?', '$1/(1+K_pG(0))=1/5=20\\%$.'),
('Why does integral action eliminate steady-state error?', 'Any persistent error keeps growing the integral term, pushing the actuator until the error is zero.'),
('A loop oscillates after adding a longer sensor cable that introduced delay. Why?', 'Delay adds phase lag, eroding phase margin until the loop becomes unstable.')), ['d1-38', 'd1-32'])

add('d9-22', 'Core', r'''
<p>Signal processing extracts information from signals (audio, sensor data, biomedical recordings, images, radio) by filtering, transforming and analysing them. It's the bridge between raw measurements and meaningful numbers.</p>
<h2>Core ideas</h2>
<h3>Sampling and quantisation</h3>
<p>Sample at $f_s&gt;2f_{max}$ (Nyquist) to avoid aliasing; filter before sampling. Quantisation with $n$ bits gives an ideal signal-to-noise ratio of ~$6.02n+1.76$ dB. Discrete-time signals $x[n]$ are processed by algorithms.</p>
<h3>Linear time-invariant systems</h3>
<p>Fully described by their impulse response $h[n]$; output is the convolution $y=x*h$. In the frequency domain, convolution becomes multiplication: $Y=XH$. The frequency response $H(f)$ tells you how each frequency is scaled and shifted. The z-transform is the discrete counterpart of the Laplace transform.</p>
<h3>Digital filters</h3>
<ul><li><b>FIR</b> (finite impulse response): $y[n]=\sum b_kx[n-k]$; always stable, can have exactly linear phase (no shape distortion); moving average is the simplest.</li>
<li><b>IIR</b> (infinite, with feedback): $y[n]=\sum b_kx[n-k]-\sum a_ky[n-k]$; sharper with fewer coefficients; designs from analog prototypes (Butterworth, Chebyshev); phase distortion and possible instability.</li>
<li>Zero-phase filtering (filtfilt: forward and backward) for offline analysis.</li></ul>
<div class="viz" data-viz="lowpass"></div>
<h3>Spectral analysis</h3>
<p>The FFT reveals frequency content. Windowing (Hann, Hamming) reduces spectral leakage; frequency resolution $=f_s/N$. Power spectral density via Welch's method averages segments to reduce noise. Spectrograms (short-time Fourier transform) show how spectra change over time; wavelets give time–frequency resolution suited to transients.</p>
<h3>Other tools</h3>
<p>Cross-correlation (find delays, match templates), autocorrelation (periodicity), resampling, envelope detection, peak detection (heartbeats in ECG), adaptive filters (noise cancellation), Kalman filters (state estimation), and image processing (2D convolution, edge detection). In Python: <code>scipy.signal</code>, <code>numpy.fft</code>.</p>
<pre><code>from scipy import signal
b, a = signal.butter(4, 40, btype="low", fs=500)      # 4th-order, 40 Hz cutoff
clean = signal.filtfilt(b, a, ecg)                    # zero-phase
f, pxx = signal.welch(clean, fs=500, nperseg=1024)</code></pre>
''' + P(('A 16-bit ADC: ideal SNR?', '$6.02\\times16+1.76\\approx98$ dB.'),
('1 s of data at 1 kHz: FFT frequency resolution?', '1 Hz.'),
('Why use filtfilt rather than a single forward pass when analysing a recorded ECG?', 'It cancels phase shift, so peaks aren\'t delayed or distorted (not possible in real time).')), ['d1-37', 'd9-19'])

add('d9-23', 'Core', r'''
<p>Robot kinematics relates a robot's joint angles to the position and orientation of its tool, ignoring forces. It's the first step in programming any robot arm, legged robot or surgical manipulator.</p>
<h2>Core ideas</h2>
<h3>Rigid-body transformations</h3>
<p>A pose (position + orientation) in 3D is a homogeneous transformation matrix:</p>
$$T=\begin{pmatrix}R&amp;\mathbf p\\\mathbf0^\top&amp;1\end{pmatrix}$$
<p>with rotation $R$ (3×3, orthonormal, det 1) and translation $\mathbf p$. Chaining frames multiplies matrices: $T_{0\to2}=T_{0\to1}T_{1\to2}$. Orientations can be represented as rotation matrices, Euler angles (intuitive but suffer gimbal lock), axis–angle, or unit quaternions (compact, smooth interpolation).</p>
<h3>Forward kinematics</h3>
<p>Given joint values, compute the end-effector pose by multiplying each joint's transform along the chain. Conventions: Denavit–Hartenberg parameters (four per link) or the product-of-exponentials formula. For a planar two-link arm:</p>
$$x=L_1\cos\theta_1+L_2\cos(\theta_1+\theta_2),\qquad y=L_1\sin\theta_1+L_2\sin(\theta_1+\theta_2)$$
<div class="viz" data-viz="arm"></div>
<h3>Inverse kinematics</h3>
<p>Given a desired pose, find joint values. Often multiple solutions (elbow up/down) or none (outside the workspace). Analytic solutions exist for many industrial arms; otherwise iterate numerically using the Jacobian.</p>
<h3>The Jacobian and velocities</h3>
<p>$\dot{\mathbf x}=J(\mathbf q)\dot{\mathbf q}$ maps joint velocities to tool velocities. Inverse (or pseudo-inverse, damped least squares) gives joint velocities for desired tool motion. <b>Singularities</b> occur where $J$ loses rank: the robot can't move in some direction and joint speeds blow up nearby. The Jacobian transpose also maps tool forces to joint torques: $\boldsymbol\tau=J^\top\mathbf F$.</p>
<h3>Degrees of freedom and workspace</h3>
<p>6 DoF are needed for arbitrary position and orientation in 3D; 7-DoF arms are redundant, allowing obstacle avoidance and comfortable postures. Mobile robots have kinematic constraints too (differential drive can't move sideways: nonholonomic).</p>
''' + P(('Planar arm L1 = 1, L2 = 1 at θ1 = 90°, θ2 = −90°. Hand position?', '$x=0+\\cos0=1$, $y=1+\\sin0=1$: (1, 1).'),
('Can that arm reach (2.5, 0)?', 'No: maximum reach is $L_1+L_2=2$.'),
('Why does a robot arm slow down or jerk near a straight-elbow configuration?', 'It\'s near a singularity: the Jacobian loses rank, so achieving some tool velocities needs huge joint velocities.')), ['d1-18', 'd1-15'])

add('d9-24', 'Advanced', r'''
<p>Robot dynamics relates forces and torques to motion, so controllers can move robots accurately and quickly. Motion planning finds collision-free paths and trajectories. Together they turn a kinematic model into a robot that does useful work.</p>
<h2>Core ideas</h2>
<h3>Equations of motion</h3>
<p>For a manipulator with joint positions $\mathbf q$:</p>
$$M(\mathbf q)\ddot{\mathbf q}+C(\mathbf q,\dot{\mathbf q})\dot{\mathbf q}+\mathbf g(\mathbf q)=\boldsymbol\tau$$
<p>$M$ is the configuration-dependent mass (inertia) matrix, $C$ captures Coriolis and centrifugal effects, $\mathbf g$ gravity. Derived via Lagrangian mechanics or recursive Newton–Euler (efficient, $O(n)$). Used for <b>computed-torque control</b>: cancel the nonlinear dynamics and command a linear behaviour; gravity compensation; simulation (MuJoCo, PyBullet, Isaac Sim, Drake). Real robots add friction, flexibility and motor dynamics; system identification estimates parameters.</p>
<h3>Force and interaction control</h3>
<p>Impedance and admittance control make robots behave like programmable springs and dampers when touching things: essential for assembly, surgery and safe human–robot collaboration.</p>
<h3>Motion planning</h3>
<ul><li><b>Configuration space:</b> plan in joint space where obstacles become forbidden regions.</li>
<li><b>Graph search:</b> A* and Dijkstra on grids or graphs (mobile robots).</li>
<li><b>Sampling-based planners:</b> PRM (probabilistic roadmaps), RRT and RRT* (rapidly exploring random trees; RRT* converges to optimal paths). Handle high-dimensional arms.</li>
<li><b>Optimisation-based:</b> CHOMP, TrajOpt; minimise a cost (smoothness, time) subject to collision constraints.</li>
<li><b>Trajectory generation:</b> time-parameterise paths respecting velocity, acceleration and jerk limits (polynomial splines, trapezoidal velocity profiles, time-optimal methods).</li></ul>
<h3>Mobile robots</h3>
<p>Localisation (where am I?) with odometry, IMUs and sensor fusion (Kalman and particle filters); mapping; SLAM (simultaneous localisation and mapping) with LiDAR or cameras; path planning on costmaps; local obstacle avoidance. Legged robots add balance (zero-moment point, whole-body control, learned locomotion policies).</p>
<h3>Learning-based robotics</h3>
<p>Reinforcement learning in simulation with domain randomisation for sim-to-real transfer; imitation learning from demonstrations; vision-language-action foundation models.</p>
''' + P(('Why is the mass matrix $M(\\mathbf q)$ configuration-dependent?', 'The inertia felt at each joint depends on where the other links are; an outstretched arm is harder to rotate than a folded one.'),
('What does gravity compensation do?', 'Applies joint torques equal to $\\mathbf g(\\mathbf q)$ so the arm holds still or feels weightless, letting the controller focus on motion.'),
('Why are sampling-based planners popular for 7-DoF arms?', 'Grid search is impossible in 7 dimensions (exponential growth); random sampling explores high-dimensional spaces efficiently.')), ['d9-23', 'd9-21'])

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

add('d9-27', 'Core', r'''
<p>Mechatronics integrates mechanical engineering, electronics, control and software into one system design. Robots, drones, 3D printers, autonomous lab instruments, prosthetics and cars are all mechatronic systems.</p>
<h2>Core ideas</h2>
<h3>The system view</h3>
<p>Sense (sensors, conditioning) → think (microcontroller or computer running estimation and control) → act (drivers, actuators, mechanisms) → physical process → back to sense. Plus power, communication and user interface. Performance is limited by the weakest link: a perfect controller can't fix a flexible mechanism or a noisy sensor.</p>
<h3>Co-design</h3>
<p>Decisions interact across domains: a stiffer mechanism allows higher control gains; a higher-resolution encoder reduces quantisation noise in velocity estimates; gearing changes reflected inertia and backlash; sampling rate bounds achievable bandwidth. Model the whole system early (block diagrams, simulations in Python, Simulink or Modelica) and allocate error budgets across subsystems.</p>
<h3>Typical architecture</h3>
<ul><li>Low-level real-time control on microcontrollers (motor current and position loops at kHz rates).</li>
<li>High-level planning, perception and user interface on a computer (Linux, ROS 2).</li>
<li>Communication: CAN, EtherCAT, serial, USB, Wi-Fi.</li>
<li>Safety: emergency stops, limit switches, watchdogs, current limits, fail-safe states.</li></ul>
<h3>Development practice</h3>
<ul><li>Bring up subsystems separately (power, sensors, one motor), then integrate step by step.</li>
<li>Log data from every run; plot it.</li>
<li>Hardware-in-the-loop testing: real controller, simulated plant.</li>
<li>Version-control firmware and hardware files; document wiring.</li>
<li>Expect integration problems: noise coupling from motors into sensors, timing jitter, mechanical resonances excited by control loops, thermal drift.</li></ul>
<h3>Example: a camera gimbal</h3>
<p>IMU measures orientation (gyro + accelerometer fused by a complementary or Kalman filter) → controller computes corrections at ~1 kHz → BLDC motors with field-oriented control drive each axis → mechanical design keeps the camera balanced so motors only fight disturbances.</p>
''' + P(('A robot arm oscillates at 30 Hz when gains are increased. Possible mechanical cause?', 'A structural resonance (flexible link or belt) excited by the control loop; stiffen the mechanism or add a notch filter.'),
('Why split control between a microcontroller and a PC?', 'Fast deterministic loops need real-time hardware; heavy planning and perception need a powerful computer.'),
('What is hardware-in-the-loop testing?', 'Running the real controller against a real-time simulation of the plant to test safely before connecting real hardware.')), ['d9-21', 'd9-17', 'd9-20'])

add('d9-28', 'Core', r'''
<p>Power electronics converts electrical energy between forms (AC/DC, voltage levels, frequencies) efficiently using fast switches. Batteries store it. Together they power phones, electric vehicles, robots, solar systems and the grid.</p>
<h2>Core ideas</h2>
<h3>Switching converters</h3>
<p>Instead of burning excess voltage as heat (linear regulators), switch transistors on and off rapidly (kHz–MHz) and smooth with inductors and capacitors.</p>
<ul><li><b>Buck</b> (step-down): $V_{out}=DV_{in}$ with duty cycle $D$.</li>
<li><b>Boost</b> (step-up): $V_{out}=\frac{V_{in}}{1-D}$.</li>
<li><b>Buck-boost, flyback</b> (isolated, with a transformer), forward, full-bridge converters.</li>
<li><b>Inverters</b> turn DC into AC (motor drives, solar inverters) using PWM; <b>rectifiers</b> the reverse; <b>power factor correction</b> keeps mains current sinusoidal.</li></ul>
<p>Efficiencies of 90–99% come from switches being either fully on (low voltage across) or fully off (no current). Losses: conduction ($I^2R$), switching (transitions), magnetics. Wide-bandgap semiconductors (SiC, GaN) switch faster and hotter with lower losses: smaller chargers, efficient EV inverters. Challenges: EMI, layout, thermal management.</p>
<h3>Batteries</h3>
<p>Lithium-ion cells: graphite anode, metal-oxide or phosphate cathode, ~3.6–3.7 V nominal (LFP ~3.2 V). Key specs: capacity (Ah), energy (Wh = V × Ah), energy density (~250–300 Wh/kg for good cells), power (C-rate: 1C discharges in one hour), cycle life, temperature range. Other chemistries: lead-acid (cheap, heavy), NiMH, sodium-ion (emerging), solid-state (in development).</p>
<h3>Battery management</h3>
<p>Cells in series raise voltage, in parallel raise capacity (e.g. 4S2P). A <b>battery management system</b> monitors each cell's voltage and temperature, prevents over-charge (typically 4.2 V max) and over-discharge (~2.5–3 V), limits current, balances cells, and estimates state of charge (coulomb counting + voltage models + Kalman filters) and state of health. Charging: constant current then constant voltage (CC–CV).</p>
<h3>Safety</h3>
<p>Thermal runaway: internal shorts or abuse heat a cell until it vents and burns, possibly spreading to neighbours. Prevent with quality cells, BMS protection, fuses, mechanical protection, thermal design and safe storage.</p>
''' + P(('A buck converter steps 12 V to 3.3 V. Ideal duty cycle?', '$3.3/12=27.5\\%$.'),
('A 3S pack of 3000 mAh cells (3.7 V nominal). Voltage and energy?', '11.1 V, 33.3 Wh.'),
('A 5 Ah cell discharged at 2C: current and approximate runtime?', '10 A for ~30 minutes.')), ['d9-14', 'd3-10'])

add('d9-29', 'Core', r'''
<p>Reliability engineering asks how likely a system is to keep working, how it might fail, and what to do about it. Safety engineering makes sure that when things do fail, people aren't harmed. Both are mandatory in medical devices, aerospace, automotive and robotics.</p>
<h2>Core ideas</h2>
<h3>Reliability quantities</h3>
<p>Reliability $R(t)$ = probability of working to time $t$. With a constant failure rate $\lambda$: $R(t)=e^{-\lambda t}$, mean time to failure MTTF $=1/\lambda$. The <b>bathtub curve</b>: infant mortality (manufacturing defects; burn-in screens them), useful life (random failures), wear-out (fatigue, wear, ageing). Weibull distributions model all three. Availability = MTBF / (MTBF + MTTR).</p>
<h3>System reliability</h3>
<p>Series (all must work): $R=\prod R_i$, so complex systems need very reliable parts. Parallel redundancy (any one suffices): $R=1-\prod(1-R_i)$. Watch for common-cause failures (shared power supply, same software bug) that defeat redundancy.</p>
<h3>Analysis methods</h3>
<ul><li><b>FMEA</b> (failure mode and effects analysis): for each component and function, list failure modes, effects, causes, controls; rate severity, occurrence, detection; prioritise actions.</li>
<li><b>Fault tree analysis:</b> top-down from an undesired event through AND/OR gates to basic causes; compute probabilities.</li>
<li><b>Hazard analysis</b> (preliminary hazard analysis, HAZOP for processes, STPA for complex socio-technical and software systems).</li>
<li>Accelerated life testing (higher stress to provoke failures faster), HALT, field data analysis.</li></ul>
<h3>Safety engineering</h3>
<p>Risk = severity × probability. Hierarchy of controls: eliminate the hazard, design it out (inherently safe design), engineering safeguards (guards, interlocks, current limits), warnings, training and procedures, PPE. Fail-safe design (lose power → brakes engage). Defence in depth. Software safety: watchdogs, independent safety channels, rigorous testing and verification.</p>
<h3>Standards and regulation</h3>
<p>ISO 14971 (medical device risk management), IEC 60601 (medical electrical equipment), IEC 62304 (medical software), IEC 61508 (functional safety, safety integrity levels), ISO 26262 (automotive), ISO 10218 and ISO/TS 15066 (industrial and collaborative robots). Root cause analysis after incidents; learn from failures without blame.</p>
''' + P(('Three components in series each with R = 0.95. System reliability?', '$0.95^3=0.857$.'),
('Two redundant pumps each 0.9 reliable in parallel. System reliability?', '$1-0.1^2=0.99$.'),
('λ = 10⁻⁵ per hour. MTTF and probability of surviving one year (8760 h)?', 'MTTF 100,000 h; $R=e^{-0.0876}=0.916$.')), ['d1-25', 'd9-2'])
