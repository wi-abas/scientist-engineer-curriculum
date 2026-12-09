L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-14', 'Foundation', r'''
<p>Flip a light switch and the lamp comes on instantly. Yet the electrons in the copper wire drift along at less than a millimetre per second: one leaving the switch would take hours to reach the bulb. What travels fast is the push, the electric field that sets every electron in the wire moving at once, like water in an already-full hose. Circuits move charge around a loop to do useful work: power devices, process signals, read sensors. The remarkable thing is how little you need to analyse them. Two conservation laws, plus one simple rule for each kind of component, turn any circuit into algebra. That is the foundation for electronics, instrumentation, power systems and even models of how neurons fire.</p>

<h2>Core ideas</h2>

<h3>1. Current, voltage and resistance</h3>
<p><b>Current</b> is the rate at which charge flows past a point, $I=\frac{dQ}{dt}$, in amperes (1 A = 1 C/s). <b>Voltage</b> is the energy each coulomb gains or loses between two points. A battery raises the charge's energy; components along the loop take it back. In most materials, the current is proportional to the voltage across them: <b>Ohm's law</b>, $V=IR$, with the <b>resistance</b> $R$ in ohms.</p>
<p>Why proportional? In a metal, the field accelerates the free electrons, but they keep colliding with vibrating atoms and lose their extra speed. The result is a steady average drift speed proportional to the field, and so a current proportional to the voltage. The geometry matters as you'd expect: $R=\frac{\rho L}A$, with $\rho$ the material's resistivity. A longer wire is more obstacle course; a thicker wire has more lanes. The energy lost in the collisions appears as heat, at a rate</p>
$$P=VI=I^2R=\frac{V^2}R.$$
<p>That heat makes kettles and toasters work, and it's why power lines run at high voltage: for the same power, a higher voltage means a smaller current, and the losses $I^2R$ fall with the square of the current.</p>

<h3>2. Kirchhoff's two laws</h3>
<ul>
<li><b>Current law (KCL):</b> the currents flowing into any junction add to zero. Charge is conserved and doesn't pile up in wires, so whatever flows in must flow out.</li>
<li><b>Voltage law (KVL):</b> the voltage changes around any closed loop add to zero. Potential is like height: walk round a loop and you return to the same height, however many ups and downs there were. This is energy conservation.</li>
</ul>
<p>With these two laws and Ohm's law for each resistor, any circuit of linear components becomes a set of linear equations. The systematic method, <b>nodal analysis</b>, picks one node as ground (0 V), makes the other node voltages the unknowns, and writes KCL at each node. Solving the resulting matrix equation is exactly what circuit simulators like SPICE do.</p>

<h3>3. Series, parallel and dividers</h3>
<p>Resistors in <b>series</b> carry the same current, and their voltages add, so their resistances add: $R=R_1+R_2$. Resistors in <b>parallel</b> share the same voltage, and their currents add, so their conductances ($\frac1R$) add: $\frac1R=\frac1{R_1}+\frac1{R_2}$. Parallel resistance is always less than the smallest branch, since each extra path lets more current through.</p>
<p>Two resistors in series across a voltage form a <b>voltage divider</b>. The same current flows through both, so the voltage splits in proportion to resistance:</p>
$$V_{\text{out}}=V_{\text{in}}\frac{R_2}{R_1+R_2}.$$
<p>Replace $R_2$ with a sensor whose resistance changes with light (a photoresistor) or temperature (a thermistor), and the output voltage tracks the quantity. Many sensor circuits are just this.</p>

<h3>4. Thévenin equivalents</h3>
<p>Any network of sources and resistors, however tangled, looks from two terminals exactly like <b>one voltage source in series with one resistor</b>. Why: because everything is linear, the terminal voltage must be a straight-line function of the current drawn, and a straight line is fixed by two numbers, the open-circuit voltage and the slope (the internal resistance). This lets you replace a complicated circuit with a simple model. It also shows that a load gets maximum power when its resistance equals the source's internal resistance, which matters for antennas and audio amplifiers.</p>

<h3>5. Capacitors and inductors: circuits that change in time</h3>
<p>Two components store energy and make circuits evolve over time. A capacitor's charge is $Q=CV$, so the current into it is $I=C\frac{dV}{dt}$: its voltage can't jump instantly. An inductor (a coil) resists changes in current, $V=L\frac{dI}{dt}$: its current can't jump instantly.</p>
<p>Connect a capacitor to a battery through a resistor. At first the capacitor is empty, so the whole battery voltage is across the resistor and a large current flows. As charge builds up, the capacitor's voltage rises, the resistor's falls, and the current dwindles. KVL gives a first-order ODE, $RC\frac{dV}{dt}=V_0-V$, whose solution is exponential:</p>
$$V(t)=V_0\left(1-e^{-t/RC}\right).$$
<p>The <b>time constant</b> $\tau=RC$ sets the pace: after one $\tau$ the capacitor is 63% charged, after five it is essentially full. A bigger resistor or capacitor means a slower response.</p>
<div class="viz" data-viz="rc"></div>
<p>RL circuits behave the same way with $\tau=\frac LR$. Combine all three, R, L and C, and you get exactly the damped-spring equation: the circuit oscillates at $\omega_0=\frac1{\sqrt{LC}}$. That is how a radio tunes to one station.</p>

<h3>6. AC circuits and filters</h3>
<p>For sinusoidal signals there is a shortcut. Represent each signal by a complex number (engineers write $j=\sqrt{-1}$), and each component by an <b>impedance</b>: $Z_R=R$, $Z_C=\frac1{j\omega C}$, $Z_L=j\omega L$. Then Ohm's and Kirchhoff's laws work unchanged with complex numbers, and differential equations become algebra. The impedances show at a glance how components behave. A capacitor's impedance is huge at low frequency and small at high frequency: it blocks DC and passes fast signals. An inductor does the opposite.</p>
<p>So a resistor and capacitor make a <b>filter</b>. In a low-pass filter the output is taken across the capacitor. Slow signals pass, while fast ones are shorted away. The crossover is the <b>cutoff frequency</b> $f_c=\frac1{2\pi RC}$. Filters remove noise from sensor signals, separate bass from treble in loudspeakers, and prevent aliasing before digitisation.</p>
<!--fig-->

<h3>7. The neuron as a circuit</h3>
<p>In 1952 Hodgkin and Huxley modelled the membrane of a nerve cell as a circuit. The lipid membrane is a capacitor. Ion channels for sodium and potassium are resistors whose conductance depends on the voltage. Ion concentration differences are batteries. Their equations reproduced the shape and speed of the nerve impulse (the action potential) and won the 1963 Nobel Prize. Computational neuroscience still builds on this circuit picture.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a mixed network</b><p>A 100 Ω resistor is in series with two 200 Ω resistors in parallel, across 12 V. Find the total current and the voltage across the parallel pair.</p>
<p>Parallel pair: $\frac1R=\frac1{200}+\frac1{200}$, so 100 Ω. Total 200 Ω; $I=\frac{12}{200}=60$ mA. The parallel pair has 100 Ω of the 200 Ω total, so half the voltage, 6 V, with 30 mA in each branch (KCL: 30 + 30 = 60 ✓).</p></div>
<!--fig-->

<div class="ex"><b>Example 2: designing a divider</b><p>Get 3.3 V from 5 V with a 10 kΩ top resistor.</p>
<p>$3.3=5\frac{R_2}{10\text{k}+R_2}$, so $3.3(10\text{k}+R_2)=5R_2$, giving $R_2=\frac{33\text{k}}{1.7}\approx19.4$ kΩ. Using a standard 20 kΩ gives 3.33 V. (A divider is fine for a reference voltage, but drawing current from it changes the output; it isn't a power supply.)</p></div>

<div class="ex"><b>Example 3: an RC filter</b><p>Find the cutoff frequency of an RC low-pass filter with $R=1$ kΩ and $C=100$ nF, and its time constant.</p>
<p>$\tau=RC=10^3\times10^{-7}=10^{-4}$ s $=0.1$ ms. $f_c=\frac1{2\pi\tau}=1.59$ kHz. Signals well below 1.6 kHz pass; well above, they are strongly attenuated.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking current is "used up"</b> by components. Current is the same all round a series loop; it's energy that is transferred.</p>
<p><b>Mixing up series and parallel formulas.</b> Same current means series; same voltage across means parallel.</p>
<p><b>Inconsistent signs in KVL.</b> Pick a direction round the loop and stick to it.</p>
<p><b>Expecting a capacitor's voltage or an inductor's current to jump.</b> They change continuously.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does Ohm's law hold in a metal, microscopically?</li>
<li>Which conservation law gives each of Kirchhoff's laws?</li>
<li>Why does a capacitor block DC but pass high-frequency signals?</li>
<li>Why does high-voltage transmission waste less energy?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Three resistors: 100 Ω in series with (200 Ω ∥ 200 Ω), across 12 V. Total current?</p><details><summary>Show solution</summary><p>Parallel pair 100 Ω; total 200 Ω; 60 mA.</p></details></div>
<div class="prob"><p>Design a voltage divider giving 3.3 V from 5 V using a 10 kΩ top resistor.</p><details><summary>Show solution</summary><p>$R_2\approx19.4$ kΩ (20 kΩ gives 3.33 V).</p></details></div>
<div class="prob"><p>What is the cutoff frequency of an RC low-pass with 1 kΩ and 100 nF?</p><details><summary>Show solution</summary><p>$\frac1{2\pi\times10^{-4}}=1.59$ kHz.</p></details></div>
<div class="prob"><p>A 60 W bulb runs on 230 V. Current and resistance?</p><details><summary>Show solution</summary><p>$I=\frac{60}{230}=0.26$ A; $R=\frac{230^2}{60}=882$ Ω.</p></details></div>
<div class="prob"><p>A 100 µF capacitor charges through 10 kΩ from a 9 V battery. How long until it reaches 5.7 V?</p><details><summary>Show solution</summary><p>$5.7=9(1-e^{-t/\tau})$ gives $e^{-t/\tau}=0.367$, so $t\approx\tau=RC=1$ s.</p></details></div>
<div class="prob"><p>A 1 MW power line delivers power at 10 kV versus 400 kV, through 5 Ω of cable. Compare the losses.</p><details><summary>Show solution</summary><p>At 10 kV, $I=100$ A, loss $I^2R=50$ kW (5%). At 400 kV, $I=2.5$ A, loss 31 W. Forty times the voltage, 1600 times less loss.</p></details></div>
<div class="prob"><p>What is the resistance of 100 m of copper wire with cross-section 1 mm² ($\rho=1.7\times10^{-8}$ Ω·m)?</p><details><summary>Show solution</summary><p>$R=\frac{1.7\times10^{-8}\times100}{10^{-6}}=1.7$ Ω.</p></details></div>
<div class="prob"><p>An LC circuit has $L=10$ µH and $C=100$ pF. At what frequency does it resonate?</p><details><summary>Show solution</summary><p>$f=\frac1{2\pi\sqrt{LC}}=\frac1{2\pi\sqrt{10^{-15}}}=5.0$ MHz.</p></details></div>
</div>
''', ['d2-13'])
