L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-19', 'Core', r'''
<p>A kitchen scale reads to the nearest gram on a 5 kg range: one part in 5000. Its sensor is a strip of metal foil glued to an aluminium beam. At full load the beam bends a fraction of a millimetre and the foil's resistance changes by about 0.2%. That is a change of a few tenths of an ohm, buried in a resistance that also drifts with room temperature. How does a cheap device turn that whisper into a steady, accurate number? Through a chain of carefully reasoned steps: a sensor that converts force to resistance, a bridge circuit that isolates the change, an amplifier, a filter, an analog-to-digital converter and a calibration. <b>Sensors</b> convert physical quantities into electrical signals; <b>signal conditioning</b> makes those signals clean, scaled and ready to digitise. Every measurement system, from a lab instrument to a robot, depends on this chain.</p>

<h2>Core ideas</h2>
<p>A measurement passes through several stages before it becomes a number, and noise and error can creep in at each one. The figure shows the chain, and the guiding rule is to amplify and clean the signal before you digitise it.</p>

<h3>1. A catalogue of sensors</h3>
<table><tr><th>Quantity</th><th>Sensors</th></tr>
<tr><td>Temperature</td><td>thermistor (sensitive, nonlinear), RTD (Pt100: accurate), thermocouple (wide range, tiny µV/°C signals, needs cold-junction compensation), digital ICs</td></tr>
<tr><td>Force / strain</td><td>strain gauges in a Wheatstone bridge, load cells, piezoelectric (dynamic forces)</td></tr>
<tr><td>Position / motion</td><td>potentiometers, encoders (optical, magnetic), LVDT, accelerometers and gyroscopes (MEMS IMUs), Hall sensors</td></tr>
<tr><td>Distance</td><td>ultrasonic, time-of-flight, LiDAR, capacitive</td></tr>
<tr><td>Light</td><td>photodiodes, phototransistors, image sensors</td></tr>
<tr><td>Pressure, flow</td><td>piezoresistive MEMS, differential pressure, thermal flow</td></tr>
<tr><td>Chemical / biological</td><td>electrochemical (pH, glucose), optical, impedance biosensors</td></tr></table>
<p>Behind the variety, most sensors work by one of a few mechanisms: a quantity changes a resistance (strain gauges, thermistors, RTDs), a capacitance (touch screens, MEMS accelerometers, humidity), generates a voltage or charge directly (thermocouples, piezoelectrics, photodiodes), or alters a magnetic field (Hall sensors, encoders).</p>

<h3>2. Describing sensor quality</h3>
<p><b>Sensitivity</b> is output change per unit input (mV per °C). <b>Resolution</b> is the smallest change you can detect. <b>Accuracy</b> is closeness to the true value; <b>precision</b> (repeatability) is closeness of repeated readings to each other. A scale that always reads 2% high is precise but inaccurate, and calibration can fix it; one whose readings scatter is imprecise, and only averaging or a better sensor helps. Other properties: range, linearity, <b>hysteresis</b> (different readings going up and coming down), <b>drift</b> over time, bandwidth or response time, noise, cross-sensitivity (almost everything is temperature-sensitive) and <b>loading</b>: the sensor changing what it measures, like a large thermometer cooling a small sample. Independent error sources combine in quadrature, $\sigma=\sqrt{\sigma_1^2+\sigma_2^2+\dots}$, so the largest one dominates and is the one to improve.</p>

<h3>3. Strain gauges and why we need a bridge</h3>
<p>Stretch a wire and it gets longer and thinner, both raising its resistance $R=\rho L/A$; in some materials the resistivity changes too. The fractional change is proportional to strain: $\frac{\Delta R}{R}=GF\cdot\varepsilon$, with <b>gauge factor</b> $GF\approx2$ for metal foil. A typical working strain of 1000 µε (0.1%) gives $\Delta R/R=0.2\%$: 0.24 Ω on a 120 Ω gauge.</p>
<p>Why not simply pass a current through the gauge and amplify the voltage? Because the signal is a tiny change sitting on top of a large constant voltage. Amplifying by 1000 to see the change would amplify the constant part to far beyond the supply. The <b>Wheatstone bridge</b> fixes this by subtraction. Four resistors form two voltage dividers side by side across the excitation voltage $V_{ex}$. If all four equal $R$, both midpoints sit at $V_{ex}/2$ and their difference is exactly zero. Let one arm become $R+\Delta R$; its divider's midpoint moves to $V_{ex}\frac{R+\Delta R}{2R+\Delta R}$, and for small $\Delta R$ the difference is</p>
$$V_{out}\approx\frac{V_{ex}}{4}\,\frac{\Delta R}{R}.$$
<p>Now only the change appears, and it can be amplified freely by an instrumentation amplifier, which also rejects the common $V_{ex}/2$ on both outputs. With more active gauges the output grows: two gauges (a <b>half bridge</b>) give twice as much, four (a <b>full bridge</b>, used in load cells, with two gauges stretched and two compressed) give $V_{ex}\,GF\,\varepsilon$. Better still, a second gauge that sees the same temperature but no strain (or opposite strain) cancels temperature effects, because the bridge only responds to differences between arms.</p>

<h3>4. Temperature sensors: three physical principles</h3>
<p>An <b>RTD</b> exploits the steady rise of a metal's resistance with temperature; a Pt100 is 100 Ω at 0 °C and rises about 0.385 Ω per °C, very linear and stable. A <b>thermistor</b> is a semiconductor whose resistance falls steeply with temperature (several percent per °C): very sensitive, but nonlinear. A <b>thermocouple</b> is a junction of two different metals; a temperature difference along them generates a voltage (the Seebeck effect), about 41 µV/°C for type K, and it works from −200 to over 1200 °C. It measures the <em>difference</em> between the hot junction and the "cold" junction where the wires meet the circuit board, so you must measure that cold-junction temperature separately and add it back: <b>cold-junction compensation</b>. Resistive sensors also <b>self-heat</b>: the measuring current dissipates $I^2R$ and warms them, so currents are kept small.</p>

<h3>5. The conditioning chain</h3>
<p><b>Excitation</b> (a stable voltage or current to power resistive sensors) → <b>amplification</b>, ideally so the largest expected signal nearly fills the ADC's input range, because that makes full use of its resolution → <b>filtering</b>: an anti-aliasing low-pass below half the sampling rate, and perhaps a notch for mains hum → <b>level shifting</b> so the signal sits within the ADC's range → <b>ADC</b> → digital processing: calibration, linearisation, averaging, sensor fusion. Averaging $N$ readings with independent noise reduces the noise by $\sqrt N$, because random errors partially cancel. Isolation (optical or magnetic coupling) is needed where safety demands it, as in medical devices connected to patients, and to break ground loops.</p>

<h3>6. Calibration</h3>
<p>A sensor's raw output is converted to physical units with a calibration curve, measured against known references. The minimum is a <b>two-point calibration</b>: measure at two known values, fit a straight line, and correct both offset (zero error) and gain (slope error). Nonlinear sensors need more points and a polynomial or lookup table. Because sensors drift, calibration is repeated at intervals, and good practice traces every reference back to national standards.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: designing a load-cell front end</b>
<p>A full-bridge load cell ($GF=2$) reaches 1000 µε at full load with 5 V excitation. Full-scale output? What gain fills a 0–3 V ADC input? How many counts per gram on a 5 kg range with a 16-bit ADC?</p>
<p>$V_{out}=V_{ex}\,GF\,\varepsilon=5\times2\times0.001=10$ mV. Gain $3/0.01=300$. A 16-bit converter has 65,536 counts over its range, so full load uses about $3/3.3\times65{,}536\approx59{,}600$ counts with a 3.3 V reference: about 12 counts per gram. Noise, not resolution, will then limit the reading, so averaging helps.</p></div>
<div class="ex"><b>Example 2: two-point calibration</b>
<p>A temperature channel reads 0.12 V in ice water (0 °C) and 1.08 V in boiling water (100 °C). What temperature is 0.60 V?</p>
<p>Slope $=\frac{1.08-0.12}{100}=0.0096$ V/°C. $T=\frac{0.60-0.12}{0.0096}=50$ °C.</p></div>
<div class="ex"><b>Example 3: a Pt100 at body temperature</b>
<p>Resistance at 37 °C, and the voltage across it with a 1 mA excitation?</p>
<p>$R=100(1+0.00385\times37)=114.2$ Ω; $V=114$ mV. Self-heating power $I^2R=0.11$ mW, typically 0.05 °C or less of error. With 10 mA the heating would be 100 times larger.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Confusing resolution with accuracy.</b> A 24-bit reading of a sensor accurate to 1% is still only accurate to 1%.</li>
<li><b>Using a fraction of the ADC range</b> because the signal was not amplified enough.</li>
<li><b>Forgetting cold-junction compensation</b> with thermocouples.</li>
<li><b>No anti-aliasing filter</b> before the ADC.</li>
<li><b>Large excitation currents</b> that self-heat resistive sensors.</li>
<li><b>Calibrating once and forgetting drift.</b></li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Distinguish accuracy, precision and resolution with an example.</li>
<li>Why does a Wheatstone bridge make a small resistance change measurable?</li>
<li>How does a half bridge cancel temperature effects?</li>
<li>Why does a thermocouple need cold-junction compensation?</li>
<li>Why does averaging $N$ readings cut noise by $\sqrt N$, not $N$?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A quarter bridge with one gauge ($GF=2.1$) sees 500 µε with 5 V excitation. Output?</p><details><summary>Show solution</summary><p>$\frac54\times2.1\times5\times10^{-4}=1.31$ mV.</p></details></div>
<div class="prob"><p>A type K thermocouple (41 µV/°C) has its hot junction at 325 °C and cold junction at 25 °C. Voltage? Error if cold-junction compensation is ignored?</p><details><summary>Show solution</summary><p>$41\times300=12.3$ mV. Without compensation you would read 300 °C, 25 °C low.</p></details></div>
<div class="prob"><p>A scale must read 0–100 kg in 10 g steps. Minimum ADC bits?</p><details><summary>Show solution</summary><p>10,000 steps; $2^{13}=8192$ is too few, $2^{14}=16{,}384$ suffices: 14 bits (in practice choose more for noise margin).</p></details></div>
<div class="prob"><p>A reading has 2 mV rms noise. How many samples must be averaged to reach 0.2 mV?</p><details><summary>Show solution</summary><p>Reduction factor 10 needs $N=100$.</p></details></div>
<div class="prob"><p>A sensor has 0.3% uncertainty, its amplifier 0.4%, its ADC 0.05%. Combined uncertainty? Which would you improve?</p><details><summary>Show solution</summary><p>$\sqrt{0.09+0.16+0.0025}=0.50\%$. Improve the amplifier first; the ADC hardly matters.</p></details></div>
<div class="prob"><p>An accelerometer measures vibration up to 200 Hz and is sampled at 1 kHz. Where should the anti-aliasing filter cut off, and why?</p><details><summary>Show solution</summary><p>Between 200 and 500 Hz (e.g. 250–300 Hz), so the wanted band passes while anything above 500 Hz, which would alias, is strongly attenuated.</p></details></div>
<div class="prob"><p>Why might a thermometer probe read a cup of liquid well but a drop of liquid badly?</p><details><summary>Show solution</summary><p>Loading: the probe's heat capacity is small compared with a cup but comparable to a drop, so it changes the drop's temperature while measuring it.</p></details></div>
<div class="prob"><p>A thermistor reads 10.0 kΩ at 25 °C and 8.0 kΩ at 30 °C. Average sensitivity in %/°C? Compare a Pt100.</p><details><summary>Show solution</summary><p>Change $-20\%$ over 5 °C: about $-4\%$ per °C. Pt100: $0.385/100\approx0.39\%$ per °C at 0 °C, ten times less sensitive but far more linear.</p></details></div>
</div>
''', ['d9-15', 'd2-29'])
