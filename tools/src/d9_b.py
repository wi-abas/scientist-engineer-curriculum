L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d9-11', 'Core', r'''
<p>Fluid systems move liquids and gases through pipes, pumps, valves and nozzles: water networks, hydraulics, HVAC ducts, chemical plants, microfluidic chips and medical devices like infusion pumps and ventilators.</p>
<h2>Core ideas</h2>
<h3>Energy equation for pipe systems</h3>
<p>Extended Bernoulli in head form (metres of fluid):</p>
$$\frac{P_1}{\rho g}+\frac{v_1^2}{2g}+z_1+h_{pump}=\frac{P_2}{\rho g}+\frac{v_2^2}{2g}+z_2+h_{losses}$$
<h3>Losses</h3>
<p><b>Major losses</b> from pipe friction (Darcy–Weisbach): $h_f=f\frac{L}{D}\frac{v^2}{2g}$. Laminar flow ($Re&lt;2300$): $f=64/Re$. Turbulent: $f$ from the Moody chart or Colebrook equation, depending on $Re$ and relative roughness. <b>Minor losses</b> at fittings, valves, bends, entrances: $h=K\frac{v^2}{2g}$. Losses scale with $v^2$, so doubling flow roughly quadruples head loss in turbulent flow.</p>
<h3>Pumps</h3>
<p>Centrifugal pumps (high flow, moderate pressure) and positive-displacement pumps (gear, piston, peristaltic, syringe: fixed volume per cycle, high pressure, precise dosing). The <b>operating point</b> is where the pump curve (head vs flow, falling) meets the system curve (static head + losses, rising with $Q^2$). Hydraulic power $P=\rho gQH$; shaft power divides by efficiency. Avoid <b>cavitation</b>: pressure at the inlet must exceed vapour pressure by the required NPSH. Affinity laws: flow ∝ speed, head ∝ speed², power ∝ speed³ (why variable-speed drives save so much energy).</p>
<h3>Hydraulics and pneumatics</h3>
<p>Pressurised fluid transmits large forces: $F=PA$ (a 50 mm cylinder at 200 bar pushes ~39 kN). Hydraulics for heavy machinery; pneumatics for fast, light, clean actuation. Valves (directional, pressure relief, flow control), accumulators, and water hammer (pressure spikes from sudden valve closure).</p>
<h3>Microfluidics</h3>
<p>Channels of 10–500 µm: flow is laminar ($Re\ll1$), streams don't mix except by diffusion, surface tension dominates. Resistance of a channel is like an electrical resistor: $\Delta P=R_{hyd}Q$ with $R=\frac{8\mu L}{\pi r^4}$ for round channels. Used for lab-on-a-chip diagnostics, droplet single-cell sequencing, organ-on-chip.</p>
''' + P(('Water at 1 m/s in a 2 cm pipe (μ = 1 mPa·s). Reynolds number and regime?', '$Re=1000\\times1\\times0.02/0.001=20{,}000$: turbulent.'),
('A pump delivers 10 L/s against 20 m of head at 70% efficiency. Shaft power?', '$1000\\times9.81\\times0.01\\times20/0.7=2.8$ kW.'),
('A pump runs at 80% speed. Power relative to full speed?', '$0.8^3=51\\%$.')), ['d2-10', 'd9-1'])

add('d9-12', 'Core', r'''
<p>Choosing the right material is a core engineering decision: it sets weight, strength, stiffness, cost, manufacturability, corrosion resistance, biocompatibility and environmental impact. Materials science explains why materials have the properties they do.</p>
<h2>Core ideas</h2>
<h3>Material families</h3>
<table><tr><th>Family</th><th>Typical traits</th><th>Examples</th></tr>
<tr><td>Metals</td><td>stiff, strong, tough, ductile, conductive; heavy, can corrode</td><td>steels, aluminium, titanium, copper</td></tr>
<tr><td>Polymers</td><td>light, cheap, easy to shape, insulating; low stiffness, creep, temperature-limited</td><td>PE, PP, nylon, PEEK, silicone</td></tr>
<tr><td>Ceramics and glasses</td><td>hard, stiff, heat- and corrosion-resistant; brittle</td><td>alumina, zirconia, silicon carbide, glass</td></tr>
<tr><td>Composites</td><td>tailored high stiffness and strength per weight; anisotropic, costly</td><td>CFRP, GFRP, wood</td></tr>
<tr><td>Elastomers and foams</td><td>large elastic strain, cushioning</td><td>rubber, PU foam</td></tr></table>
<h3>Structure → properties</h3>
<p>Bonding type sets stiffness and melting point; crystal structure and defects (dislocations, grain boundaries) set strength and ductility. Metals are strengthened by alloying (solid solution), cold work, grain refinement and precipitation hardening; steels by heat treatment (quench and temper). Polymers' properties depend on chain length, crystallinity, crosslinking and the glass transition.</p>
<h3>Systematic selection (Ashby method)</h3>
<ol><li>Translate requirements into function, constraints, objective and free variables.</li>
<li>Derive a <b>material index</b> to maximise. Light, stiff tie (tension): $E/\rho$. Light, stiff beam in bending: $E^{1/2}/\rho$. Light, stiff panel: $E^{1/3}/\rho$. Light, strong beam: $\sigma_f^{2/3}/\rho$.</li>
<li>Screen out materials failing constraints (temperature, corrosion, cost).</li>
<li>Rank by the index on <b>Ashby charts</b> (property vs property, log scales).</li>
<li>Check supporting information: manufacturability, availability, standards.</li></ol>
<h3>Special requirements</h3>
<p>Biocompatibility (titanium, cobalt–chromium, PEEK, medical-grade silicone; ISO 10993 testing), food contact, sterilisation compatibility, corrosion (galvanic couples between dissimilar metals), recyclability and embodied carbon.</p>
''' + P(('Compare steel (E 200 GPa, ρ 7850) and aluminium (70, 2700) for a light stiff beam using $E^{1/2}/\\rho$.', 'Steel: 14.1/7850 = 0.0018. Aluminium: 8.4/2700 = 0.0031. Aluminium wins (~1.7×).'),
('Why can\'t you bolt aluminium directly to stainless steel in seawater without concern?', 'Galvanic corrosion: the aluminium becomes the anode and corrodes; insulate or use compatible metals.'),
('Name a biocompatible polymer used for spinal implants.', 'PEEK (polyether ether ketone).')), ['d3-27', 'd9-6'])

add('d9-13', 'Core', r'''
<p>Metallurgy studies how metals' composition and processing determine their microstructure and properties. Composites combine materials to get properties none has alone. Together they cover most structural materials in machines, vehicles and aircraft.</p>
<h2>Core ideas</h2>
<h3>Phase diagrams</h3>
<p>Show which phases are stable at each composition and temperature. The <b>iron–carbon diagram</b> is the most important: ferrite (soft BCC iron), austenite (FCC, high temperature), cementite (hard Fe₃C), and the eutectoid reaction at 0.76% C forming pearlite. The lever rule gives phase fractions.</p>
<h3>Heat treatment of steels</h3>
<ul><li><b>Annealing:</b> slow cooling → soft, ductile.</li>
<li><b>Quenching:</b> rapid cooling of austenite → <b>martensite</b>, very hard and brittle.</li>
<li><b>Tempering:</b> reheat martensite → trade some hardness for toughness.</li>
<li><b>Case hardening</b> (carburising, nitriding, induction): hard wear-resistant surface, tough core (gears).</li></ul>
<p>Time–temperature–transformation (TTT) diagrams predict microstructures from cooling paths. Alloying elements (Cr, Ni, Mo, V) improve hardenability, corrosion resistance (stainless steel: ≥10.5% Cr forms a passive oxide), and high-temperature strength.</p>
<h3>Non-ferrous metals</h3>
<p>Aluminium alloys (precipitation hardened: 6061-T6, 7075-T6), titanium (high strength-to-weight, biocompatible; Ti-6Al-4V), nickel superalloys (turbine blades), copper and brass, magnesium. Corrosion protection: coatings, anodising, galvanising, cathodic protection.</p>
<h3>Joining and defects</h3>
<p>Welding changes microstructure in the heat-affected zone and leaves residual stresses; inspect with non-destructive testing (ultrasonic, radiography, dye penetrant). Casting porosity, inclusions and grain size affect fatigue life.</p>
<h3>Composites</h3>
<p>Fibres (carbon, glass, aramid) carry load; the matrix (epoxy, thermoplastic) holds them and transfers stress. Rule of mixtures for stiffness along fibres: $E_c=V_fE_f+V_mE_m$; across fibres much lower. Laminates stack plies at 0°, ±45°, 90° for balanced properties. Manufacturing: prepreg layup and autoclave curing, resin transfer moulding, filament winding, short-fibre injection moulding. Challenges: delamination, impact damage that's hard to see, joining, recycling. Metal and ceramic matrix composites for extreme environments.</p>
''' + P(('A composite has 60% carbon fibre (E = 230 GPa) in epoxy (3 GPa). Longitudinal modulus?', '$0.6\\times230+0.4\\times3=139.2$ GPa.'),
('Why temper a quenched steel?', 'Martensite is too brittle; tempering restores toughness at some cost in hardness.'),
('Why is stainless steel "stainless"?', 'Chromium forms a thin, self-healing chromium oxide passive layer that blocks further corrosion.')), ['d9-12'])

add('d9-14', 'Foundation', r'''
<p>Electronics controls electrons to sense, compute, communicate and drive motors. Every instrument, robot and medical device depends on it. This lesson covers the core components and how to read and reason about circuits.</p>
<h2>Core ideas</h2>
<h3>Passive components</h3>
<ul><li><b>Resistors:</b> limit current, divide voltages; tolerance (1%, 5%) and power rating ($P=I^2R$).</li>
<li><b>Capacitors:</b> store charge; block DC, pass AC; decoupling capacitors (100 nF next to every chip) supply sudden current spikes; types: ceramic, electrolytic (polarised), film.</li>
<li><b>Inductors:</b> resist changes in current; used in power converters and filters.</li></ul>
<h3>Semiconductor components</h3>
<ul><li><b>Diodes:</b> one-way current (~0.7 V drop for silicon, ~0.3 V Schottky); rectifiers, protection (flyback across inductive loads). <b>LEDs</b> need a series resistor: $R=\frac{V_{supply}-V_f}{I}$. <b>Zener diodes</b> regulate voltage.</li>
<li><b>Transistors as switches:</b> an N-channel MOSFET on the low side lets a 3.3 V microcontroller pin switch a 12 V motor; choose one with low $R_{DS(on)}$ at your gate voltage (logic-level). BJTs switch with base current.</li>
<li><b>Integrated circuits:</b> op-amps, voltage regulators, microcontrollers, sensors.</li></ul>
<h3>Power</h3>
<p>Linear regulators (simple, quiet, wasteful: dissipate $(V_{in}-V_{out})I$) vs switching regulators (buck to step down, boost to step up; ~85–95% efficient, noisier). Batteries, USB power, wall adapters; always fuse and protect against reverse polarity.</p>
<h3>Tools and practice</h3>
<p>Multimeter (voltage, current, resistance, continuity), oscilloscope (signals over time), bench power supply with current limit, logic analyser, soldering iron, breadboards. Read datasheets: absolute maximum ratings, recommended operating conditions, typical application circuits. Ground everything to a common reference; keep high-current paths away from sensitive signals.</p>
<h3>Safety</h3>
<p>Mains voltage can kill; work with low-voltage supplies unless trained. Lithium batteries can catch fire if shorted, punctured or overcharged.</p>
''' + P(('Resistor for a red LED (V_f = 2 V, 15 mA) from 5 V?', '$(5-2)/0.015=200$ Ω (use 220 Ω).'),
('A linear regulator drops 12 V to 5 V at 0.5 A. Power dissipated?', '3.5 W: needs a heat sink, or use a buck converter.'),
('Why place a diode across a relay coil?', 'When switched off, the coil\'s collapsing field makes a large voltage spike; the diode gives the current a safe path, protecting the transistor.')), ['d2-14'])

add('d9-15', 'Core', r'''
<p>Analog circuit design processes continuous signals: amplifying tiny sensor voltages, filtering noise, converting between current and voltage, and preparing signals for digitisation. It's essential for instrumentation and biomedical devices (ECG, EEG, photodetectors).</p>
<h2>Core ideas</h2>
<h3>Operational amplifiers</h3>
<p>An op-amp amplifies the difference between its inputs with huge gain. With negative feedback, two golden rules hold: (1) the inputs draw no current; (2) the output does whatever makes the input voltages equal.</p>
<ul><li><b>Inverting amplifier:</b> $V_{out}=-\frac{R_f}{R_{in}}V_{in}$.</li>
<li><b>Non-inverting:</b> $V_{out}=\left(1+\frac{R_f}{R_g}\right)V_{in}$; high input impedance.</li>
<li><b>Voltage follower (buffer):</b> gain 1, isolates a source from a load.</li>
<li><b>Summing, difference, integrator, differentiator</b> circuits.</li>
<li><b>Transimpedance amplifier:</b> converts photodiode current to voltage, $V=-IR_f$.</li>
<li><b>Instrumentation amplifier:</b> precise differential gain with high common-mode rejection: the front end of ECG and strain-gauge circuits.</li></ul>
<h3>Real op-amp limits</h3>
<p>Finite gain–bandwidth product (gain × bandwidth ≈ constant: 1 MHz GBW gives 10 kHz at gain 100), slew rate, input offset voltage and bias currents, noise, output swing (rail-to-rail or not), supply range. Choose op-amps from datasheets against these.</p>
<h3>Active filters</h3>
<p>RC networks with op-amps: low-pass, high-pass, band-pass, notch (remove 50/60 Hz mains hum). Sallen–Key topologies; Butterworth (flat passband), Chebyshev (sharper, ripple), Bessel (good phase). Anti-aliasing filters before an ADC are essential.</p>
<h3>Noise and grounding</h3>
<p>Thermal, shot and 1/f noise; interference from mains and switching supplies. Techniques: differential signalling, shielding, twisted pairs, star grounding, separate analog and digital grounds joined at one point, decoupling, low-impedance sources, bandwidth limiting.</p>
<h3>Simulation</h3>
<p>SPICE (LTspice, ngspice) checks designs before building: DC operating point, AC frequency response, transient behaviour.</p>
''' + P(('Non-inverting amp with $R_f=99$ kΩ, $R_g=1$ kΩ. Gain? If GBW is 1 MHz, bandwidth?', 'Gain 100; bandwidth ≈ 10 kHz.'),
('A photodiode produces 2 µA; you want 2 V out. Feedback resistor?', '1 MΩ (output −2 V for an inverting transimpedance stage).'),
('Why does an ECG front end use an instrumentation amplifier?', 'The heart signal (~1 mV) is a small difference between electrodes riding on large common-mode interference; in-amps amplify the difference and reject the common signal.')), ['d9-14', 'd1-38'])

add('d9-16', 'Core', r'''
<p>Digital electronics represents information with two voltage levels, 0 and 1, and builds everything from logic gates: arithmetic, memory, processors. It connects Boolean logic to real hardware like microcontrollers and FPGAs.</p>
<h2>Core ideas</h2>
<h3>Logic gates and Boolean algebra</h3>
<p>AND, OR, NOT, NAND, NOR, XOR. NAND (or NOR) alone is universal: any logic function can be built from it. Simplify expressions with Boolean algebra and De Morgan's laws, or with Karnaugh maps. Truth tables specify behaviour.</p>
<h3>Combinational logic</h3>
<p>Outputs depend only on current inputs: multiplexers (select one of many), decoders, encoders, comparators, adders. A full adder: sum $=A\oplus B\oplus C_{in}$, carry $=AB+C_{in}(A\oplus B)$; chained into ripple-carry adders (faster carry-lookahead variants). The ALU combines arithmetic and logic.</p>
<h3>Sequential logic</h3>
<p>Outputs depend on history: memory. <b>Flip-flops</b> (D flip-flop stores its input at a clock edge) build registers, counters and shift registers. <b>Finite state machines</b> (states + transitions on inputs) control everything from traffic lights to communication protocols. Synchronous design uses a common clock; timing constraints (setup and hold times, propagation delay) limit clock speed.</p>
<h3>Physical reality</h3>
<p>CMOS logic: voltage levels (3.3 V, 1.8 V), noise margins, fan-out, power ∝ $CV^2f$ (why lower voltages save power). Interfacing different voltage logic needs level shifters. Asynchronous inputs (buttons) need synchronisers and debouncing.</p>
<h3>Implementations</h3>
<p>Discrete logic chips (74-series), microcontrollers (software running on a fixed processor), <b>FPGAs</b> (reconfigurable hardware described in Verilog or VHDL: massively parallel, deterministic timing; used in instruments, signal processing, prototyping chips), and ASICs (custom chips).</p>
<h3>Analog ↔ digital</h3>
<p>ADCs sample and quantise (resolution $V_{ref}/2^n$; sampling above twice the highest frequency); DACs convert back. PWM approximates analog outputs by switching fast.</p>
''' + P(('Simplify $\\overline{\\overline A\\cdot\\overline B}$.', 'By De Morgan: $A+B$.'),
('How many flip-flops for a counter from 0 to 999?', '10 (2¹⁰ = 1024 ≥ 1000).'),
('Halving the supply voltage of CMOS logic at the same frequency changes dynamic power by what factor?', '¼ (power ∝ V²).')), ['d6-2', 'd1-29'])

add('d9-17', 'Core', r'''
<p>Microcontrollers are small computers on a chip with built-in peripherals, running one program in real time. They're the brains of robots, instruments, wearables, IoT devices and most electronic products.</p>
<h2>Core ideas</h2>
<h3>What's on the chip</h3>
<p>CPU core (8-bit AVR, 32-bit ARM Cortex-M, RISC-V, ESP32 with Wi-Fi), flash (program), RAM (KBs to MBs), and peripherals: GPIO pins, ADC, DAC, timers, PWM, UART, SPI, I²C, USB, CAN, DMA. Development boards: Arduino (easy start), STM32 Nucleo, ESP32, Raspberry Pi Pico. (A Raspberry Pi is a Linux single-board computer, not a microcontroller.)</p>
<h3>Programming model</h3>
<p>Usually C or C++ (also MicroPython, Rust). A typical program initialises hardware then loops forever. Peripherals are controlled by writing to memory-mapped registers, typically through a vendor HAL library.</p>
<pre><code>// Arduino-style: read a sensor, drive an LED with PWM
const int SENSOR = A0, LED = 9;
void setup() { pinMode(LED, OUTPUT); Serial.begin(115200); }
void loop() {
  int raw = analogRead(SENSOR);          // 10-bit: 0..1023
  analogWrite(LED, raw / 4);             // 8-bit PWM duty
  Serial.println(raw * 5.0 / 1023.0);    // volts
  delay(10);
}</code></pre>
<h3>Real-time techniques</h3>
<ul><li><b>Interrupts:</b> hardware events (pin change, timer, data received) run short handlers immediately; keep them minimal and share data safely (volatile, atomic access).</li>
<li><b>Timers:</b> precise periodic tasks (a 1 kHz control loop), PWM, input capture for measuring frequency.</li>
<li><b>DMA:</b> moves data between peripherals and memory without the CPU.</li>
<li><b>State machines</b> instead of blocking <code>delay()</code> calls.</li>
<li><b>RTOS</b> (FreeRTOS, Zephyr) for multiple tasks with priorities.</li>
<li>Low-power sleep modes for battery devices.</li></ul>
<h3>Communication buses</h3>
<p>UART (simple serial, two wires), I²C (two wires, many devices by address, slower: sensors), SPI (four wires, fast: displays, SD cards, ADCs), CAN (robust, vehicles and robots), USB.</p>
<h3>Debugging</h3>
<p>Serial prints, LEDs, logic analysers, oscilloscopes, and hardware debuggers (SWD/JTAG) for breakpoints. Watchdog timers reset hung systems.</p>
''' + P(('A 12-bit ADC with a 3.3 V reference reads 2048. Voltage?', '$2048/4095\\times3.3\\approx1.65$ V.'),
('Why avoid long computations inside an interrupt handler?', 'They block other interrupts and the main program, causing missed events and timing jitter.'),
('Which bus would you choose for 5 temperature sensors on short wires?', 'I²C: two shared wires, each sensor with its own address.')), ['d9-16', 'd6-6'])

add('d9-18', 'Core', r'''
<p>A printed circuit board (PCB) mechanically supports and electrically connects components with copper traces. Designing your own boards turns breadboard prototypes into reliable, compact, manufacturable devices.</p>
<h2>Core ideas</h2>
<h3>The workflow</h3>
<ol><li><b>Schematic capture:</b> draw the circuit with symbols; assign footprints; run electrical rules checks.</li>
<li><b>Board layout:</b> define board outline and layer stack (2 or 4 layers typical), place components, route traces, add copper pours (ground planes), vias, silkscreen labels.</li>
<li><b>Design rule check:</b> clearances, trace widths, drill sizes per the manufacturer's capabilities.</li>
<li><b>Outputs:</b> Gerber files (copper, mask, silkscreen layers), drill files, bill of materials (BOM), pick-and-place file.</li>
<li><b>Fabrication and assembly:</b> online fabs make boards in days; assembly by hand, reflow oven, or service.</li>
<li><b>Bring-up:</b> inspect, power with current limit, test section by section.</li></ol>
<p>Tools: KiCad (free, professional), Altium, Eagle/Fusion electronics.</p>
<h3>Layout guidelines</h3>
<ul><li>Place first (group by function, short critical paths), route second.</li>
<li><b>Ground plane:</b> a solid ground layer gives low-impedance return paths and reduces noise; don't cut it under signals.</li>
<li><b>Decoupling capacitors</b> as close as possible to each IC power pin.</li>
<li>Trace width for current (a few A needs wide traces; use calculators based on IPC-2221) and keep high-current loops small.</li>
<li>Separate noisy (switching regulators, motors) from sensitive analog sections.</li>
<li>Controlled impedance and length matching for high-speed signals (USB, Ethernet).</li>
<li>Thermal reliefs and copper area for heat dissipation.</li>
<li>Add test points, mounting holes, labels and polarity markings; design for assembly (component orientation, spacing).</li></ul>
<h3>Components and packages</h3>
<p>Through-hole (easy to solder by hand) vs surface-mount (smaller, cheaper to assemble; 0603/0805 passives, SOIC, QFN). Check footprints against datasheets: a wrong footprint is the classic expensive mistake. Prefer parts with good availability.</p>
''' + P(('Why place a decoupling capacitor right next to a chip\'s power pin rather than at the board edge?', 'Long traces add inductance, so the capacitor can\'t supply fast current spikes; close placement keeps the loop small.'),
('What files do you send a PCB manufacturer?', 'Gerbers for each layer, drill files, plus BOM and pick-and-place files if they also assemble.'),
('Why not run a sensitive analog trace across a split in the ground plane?', 'The return current has to detour around the split, creating a large loop that picks up and radiates noise.')), ['d9-14'])

add('d9-19', 'Core', r'''
<p>Sensors convert physical quantities into electrical signals; signal conditioning makes those signals clean, scaled and ready to digitise. Every measurement system, from a lab instrument to a robot, depends on this chain.</p>
<h2>Core ideas</h2>
<h3>Common sensors</h3>
<table><tr><th>Quantity</th><th>Sensors</th></tr>
<tr><td>Temperature</td><td>thermistor (sensitive, nonlinear), RTD (Pt100: accurate), thermocouple (wide range, tiny µV/°C signals, needs cold-junction compensation), digital ICs</td></tr>
<tr><td>Force / strain</td><td>strain gauges in a Wheatstone bridge, load cells, piezoelectric (dynamic forces)</td></tr>
<tr><td>Position / motion</td><td>potentiometers, encoders (optical, magnetic), LVDT, accelerometers and gyroscopes (MEMS IMUs), Hall sensors</td></tr>
<tr><td>Distance</td><td>ultrasonic, time-of-flight, LiDAR, capacitive</td></tr>
<tr><td>Light</td><td>photodiodes, phototransistors, image sensors</td></tr>
<tr><td>Pressure, flow</td><td>piezoresistive MEMS, differential pressure, thermal flow</td></tr>
<tr><td>Chemical / biological</td><td>electrochemical (pH, glucose), optical, impedance biosensors</td></tr></table>
<h3>Sensor characteristics</h3>
<p>Range, sensitivity, resolution, accuracy vs precision, linearity, hysteresis, drift, bandwidth/response time, noise, cross-sensitivity (temperature affecting everything), and loading (the sensor changing what it measures).</p>
<h3>The Wheatstone bridge</h3>
<p>Four resistors with excitation $V_{ex}$; a small change $\Delta R$ in one arm gives output $\approx\frac{V_{ex}}{4}\frac{\Delta R}{R}$. Strain gauges have gauge factor ~2, so 1000 µε changes R by 0.2%, giving ~2.5 mV with 5 V excitation: needs amplification. Half- and full-bridge configurations increase output and cancel temperature effects.</p>
<h3>Conditioning chain</h3>
<p>Excitation → amplification (instrumentation amp) → filtering (anti-aliasing low-pass, notch for mains) → level shifting and scaling to the ADC's range → ADC → digital processing (calibration, linearisation, averaging, sensor fusion). Isolation for safety (medical devices) and ground-loop prevention.</p>
<h3>Calibration</h3>
<p>Measure known references across the range; fit a calibration curve (offset and gain at minimum; polynomial or lookup for nonlinear sensors); recalibrate periodically for drift.</p>
''' + P(('A thermistor changes resistance steeply but nonlinearly with temperature. How do you get temperature from its reading?', 'Use the Steinhart–Hart equation (or the β model) or a calibration lookup table.'),
('A strain gauge (GF = 2) sees 500 µε in a quarter bridge with 5 V excitation. Output?', '$\\frac{5}{4}\\times2\\times500\\times10^{-6}=1.25$ mV.'),
('Why add an anti-aliasing filter before an ADC sampling at 1 kHz?', 'To remove content above 500 Hz that would otherwise fold into lower frequencies and corrupt the signal.')), ['d9-15', 'd2-29'])

add('d9-20', 'Core', r'''
<p>Actuators convert energy into motion. Choosing and driving them correctly (motors, solenoids, pneumatics) determines what a robot or machine can do, how precisely and how efficiently.</p>
<h2>Core ideas</h2>
<h3>Electric motors</h3>
<ul><li><b>Brushed DC:</b> simple; speed roughly ∝ voltage, torque ∝ current ($\tau=k_tI$); back-EMF $V=k_e\omega$. Brushes wear.</li>
<li><b>Brushless DC (BLDC/PMSM):</b> electronically commutated; efficient, long-lived, high power density; need a controller (ESC, field-oriented control). Drones, robots, EVs.</li>
<li><b>Stepper motors:</b> move in fixed steps (typically 1.8°, 200 steps/rev; microstepping for smoothness); open-loop positioning (3D printers, lab automation); lose steps if overloaded; inefficient at rest.</li>
<li><b>Servo motors:</b> motor + position sensor + controller: hobby servos (PWM angle command) to industrial servos with encoders.</li>
<li><b>AC induction motors:</b> industrial workhorses, run from variable-frequency drives.</li></ul>
<h3>Motor characteristics</h3>
<p>A DC motor's torque–speed curve is linear: stall torque at zero speed, no-load speed at zero torque; maximum power at half each. Gearboxes trade speed for torque. Size by peak and continuous (RMS) torque, speed, inertia matching between motor and load, and thermal limits.</p>
<h3>Driving motors</h3>
<p>Microcontrollers can't power motors directly. <b>H-bridges</b> (four switches) drive DC motors in both directions with PWM speed control; integrated drivers (DRV8833, TB6612) include protection. Stepper drivers (A4988, TMC2209) handle current control and microstepping. BLDC drivers use three half-bridges. Include flyback paths, current sensing, and power supply decoupling; motor noise can reset microcontrollers.</p>
<h3>Other actuators</h3>
<p>Solenoids (short linear stroke), voice coils (fast, precise), linear motors, piezoelectric actuators (nanometre precision, small stroke), pneumatic and hydraulic cylinders, shape-memory alloys, soft actuators (pneumatic elastomers), artificial muscles.</p>
''' + P(('A DC motor has stall torque 0.5 N·m and no-load speed 6000 rpm. Maximum mechanical power?', 'At half torque and half speed: $0.25\\times(3000\\times2\\pi/60)=78.5$ W.'),
('A stepper with 200 steps/rev and 16× microstepping drives a lead screw of 2 mm pitch. Linear resolution per microstep?', '$2/(200\\times16)=0.000625$ mm = 0.625 µm (actual accuracy is worse).'),
('Why use an H-bridge rather than a single transistor for a DC motor?', 'It can reverse current direction, allowing both directions of rotation (and braking).')), ['d9-14', 'd2-15'])
