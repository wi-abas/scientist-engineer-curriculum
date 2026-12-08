L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-14', 'Foundation', r'''
<p>A microcontroller pin can supply about 20 milliamps at 3.3 volts, enough for a small LED and not much more. Suppose you want that same pin to switch a 12 V pump that draws 2 A, a hundred times more current at nearly four times the voltage, and you want the circuit not to destroy itself the first time the pump turns off. A handful of components solve this: a resistor, a transistor, a diode and a capacitor or two. Understanding why each is there, and what goes wrong without it, is what electronics fundamentals is about. Every instrument, robot and medical device depends on these ideas.</p>

<h2>Core ideas</h2>
<p>Nearly every DC circuit can be analysed with four rules: Ohm's law, the power law, and Kirchhoff's two laws for currents at junctions and voltages around loops. The figure collects them, and the sections below explain why each one holds and how components bend or extend them.</p>

<h3>1. Voltage, current and the four rules</h3>
<p><b>Current</b> $I$ is the rate of flow of charge (amperes); <b>voltage</b> $V$ is the energy each coulomb of charge gains or loses between two points (volts = joules per coulomb). <b>Ohm's law</b>, $V=IR$, says that for a resistor, current is proportional to voltage. <b>Power</b> is energy per charge times charge per second: $P=VI$, equivalently $I^2R$ or $V^2/R$ for a resistor.</p>
<p><b>Kirchhoff's current law</b>: the currents into any junction sum to zero, because charge cannot pile up in a wire. <b>Kirchhoff's voltage law</b>: the voltages around any closed loop sum to zero, because a charge returning to its starting point must have the same energy it began with. From these come the most used circuit in electronics, the <b>voltage divider</b>: two resistors in series across $V_{in}$ carry the same current $I=\frac{V_{in}}{R_1+R_2}$, so the voltage across $R_2$ is $V_{out}=V_{in}\frac{R_2}{R_1+R_2}$. It sets reference levels, reads potentiometers and scales sensor voltages. Its catch: if you connect a load to the output, the load is in parallel with $R_2$ and pulls $V_{out}$ down. A divider is only accurate when the load resistance is much larger than $R_2$.</p>

<h3>2. Resistors</h3>
<p>Resistors limit current and divide voltage. Besides resistance, each has a <b>tolerance</b> (1% or 5%) and a <b>power rating</b>: a common surface-mount resistor handles 0.1 W, a small through-hole one 0.25 W. Exceed it and it overheats. Always compute $I^2R$.</p>

<h3>3. Capacitors: storing charge</h3>
<p>A capacitor is two conducting plates separated by an insulator. Charge $Q$ pushed onto one plate creates voltage $V=Q/C$, where capacitance $C$ is measured in farads. Differentiating, $I=C\frac{dV}{dt}$: current flows only while the voltage is changing. That one equation explains the familiar behaviours. A steady DC voltage gives no current once charged, so capacitors <b>block DC</b>. A rapidly changing voltage drives a large current, so they <b>pass AC</b>, more easily at higher frequency. Charging through a resistor, the voltage approaches its final value exponentially with time constant $\tau=RC$.</p>
<p><b>Why every chip needs a decoupling capacitor.</b> A digital chip draws its current in sharp spikes, nanoseconds long, each time its transistors switch. The supply wires have inductance, which opposes sudden changes in current, so the chip's supply voltage dips at every spike. A 100 nF ceramic capacitor placed right at the power pin acts as a tiny local reservoir that delivers those spikes. Capacitor types: ceramic (small values, fast, non-polarised), electrolytic (large values, polarised: reverse them and they can fail violently), film (precise, stable). Stored energy: $\frac12CV^2$.</p>

<h3>4. Inductors: resisting change in current</h3>
<p>An inductor is a coil; current through it builds a magnetic field, and changing that field induces a voltage opposing the change: $V=L\frac{dI}{dt}$. Current through an inductor cannot change instantly. Try to stop it suddenly, for example by opening a switch to a motor or relay coil, and $dI/dt$ becomes enormous, so the coil produces a huge voltage spike as it tries to keep the current flowing. That spike, hundreds or thousands of volts, destroys transistors. Inductors store energy $\frac12LI^2$, and switching power converters exploit exactly that to move energy efficiently.</p>

<h3>5. Diodes</h3>
<p>A diode passes current in one direction only, once the forward voltage exceeds about 0.6–0.7 V for silicon (0.3 V for Schottky diodes). Uses: <b>rectifiers</b> turn AC into DC; <b>reverse-polarity protection</b> blocks current if a battery is connected backwards; <b>flyback diodes</b> placed across an inductive load give its current a safe loop when the switch opens, so the energy dies away harmlessly instead of spiking. <b>LEDs</b> are diodes that emit light, with forward voltage of 1.8–3.3 V depending on colour. Their current rises extremely steeply with voltage, so they must be driven through a series resistor: $R=\frac{V_{supply}-V_f}{I}$. <b>Zener diodes</b> conduct backwards at a precise voltage and act as simple voltage references.</p>

<h3>6. Transistors as switches</h3>
<p>A <b>MOSFET</b> is a voltage-controlled switch. In an N-channel MOSFET, a voltage on the gate (relative to the source) attracts electrons to form a conducting channel between drain and source; no steady gate current is needed, because the gate is insulated. Connected on the <b>low side</b> (between the load and ground), a 3.3 V pin can switch a 12 V, 2 A load. When on, the channel behaves like a small resistance $R_{DS(on)}$ and dissipates $I^2R_{DS(on)}$. Datasheets quote $R_{DS(on)}$ at a particular gate voltage: a "logic-level" MOSFET is fully on at 2.5–4.5 V, while a standard one may need 10 V and at 3.3 V is only partly on, with a much higher resistance, and overheats. <b>Bipolar transistors</b> (BJTs) are current-controlled: a small base current allows a collector current about 100 times larger. <b>Integrated circuits</b> package thousands to billions of transistors into op-amps, regulators, microcontrollers and sensors.</p>

<h3>7. Supplying power</h3>
<p>A <b>linear regulator</b> drops the excess voltage across a transistor acting as a variable resistor. It is simple and electrically quiet, but it wastes $(V_{in}-V_{out})I$ as heat, so its efficiency is at most $V_{out}/V_{in}$. A <b>switching regulator</b> chops the input on and off rapidly and smooths it with an inductor and capacitor: a buck converter steps down, a boost steps up, at 85–95% efficiency but with some switching noise. Whatever the source, add a fuse and reverse-polarity protection.</p>

<h3>8. Tools and safety</h3>
<p>Mains voltage can kill; work with low-voltage supplies unless trained. Lithium batteries can catch fire if shorted, punctured or overcharged. Use a bench supply with a current limit when testing new circuits, and measure with a multimeter (voltage, current, resistance) and an oscilloscope (signals over time). Read the absolute maximum ratings in every datasheet.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: an LED resistor</b>
<p>A red LED ($V_f=2.0$ V) should run at 10 mA from 5 V. Resistor value and power?</p>
<p>$R=\frac{5-2}{0.010}=300$ Ω (use the standard 330 Ω, giving 9.1 mA). Power $I^2R=0.01^2\times300=30$ mW: any resistor will do.</p></div>
<div class="ex"><b>Example 2: switching a pump, and the flyback spike</b>
<p>A 3.3 V pin switches a 12 V, 2 A pump through a logic-level MOSFET with $R_{DS(on)}=0.05$ Ω. Then: what if a standard MOSFET with 2 Ω at 3.3 V is used instead? And what if the pump's 1 mH winding is switched off in 1 µs without a diode?</p>
<p>Logic-level: $2^2\times0.05=0.2$ W, warm but fine. Standard part: $2^2\times2=8$ W (and the pump gets less voltage); without a large heat sink it burns. Without a flyback diode: $V=L\frac{dI}{dt}=10^{-3}\times\frac{2}{10^{-6}}=2000$ V across a transistor rated perhaps 30 V. A diode across the pump caps the spike at about 12.7 V.</p></div>
<div class="ex"><b>Example 3: linear or switching?</b>
<p>A board needs 5 V at 0.5 A from a 12 V battery. Compare a linear regulator with a 90% efficient buck converter.</p>
<p>Linear: input current is still 0.5 A, so it wastes $(12-5)\times0.5=3.5$ W, and efficiency is $2.5/6=42\%$; it needs a substantial heat sink. Buck: input power $2.5/0.9=2.78$ W, loss 0.28 W, input current only 0.23 A. The battery lasts more than twice as long.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Driving an LED without a resistor.</b> Its current runs away and it dies.</li>
<li><b>Forgetting the flyback diode</b> on motors, relays and solenoids.</li>
<li><b>Choosing a MOSFET by its 10 V rating</b> and driving it with 3.3 V.</li>
<li><b>Loading a voltage divider</b> with a resistance comparable to its own resistors.</li>
<li><b>Leaving out decoupling capacitors,</b> giving random resets and glitches.</li>
<li><b>Not sharing a common ground</b> between connected circuits: voltages are only meaningful relative to a shared reference.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why do Kirchhoff's two laws follow from conservation of charge and energy?</li>
<li>From $I=C\,dV/dt$, explain why capacitors block DC and pass AC.</li>
<li>Why does interrupting an inductor's current create a voltage spike, and how does a diode tame it?</li>
<li>Why must an LED have a series resistor?</li>
<li>Why is a linear regulator inefficient when $V_{in}$ is much larger than $V_{out}$?</li>
</ul>


<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A blue LED ($V_f=3.0$ V) at 15 mA from a 5 V supply. Resistor?</p><details><summary>Show solution</summary><p>$(5-3)/0.015=133$ Ω; use 150 Ω (13 mA).</p></details></div>
<div class="prob"><p>A divider of two 10 kΩ resistors on 5 V gives 2.5 V. What does it give when loaded by 10 kΩ?</p><details><summary>Show solution</summary><p>Lower part becomes $10\|10=5$ kΩ; $V=5\times\frac{5}{15}=1.67$ V. Loading changed it by a third.</p></details></div>
<div class="prob"><p>Time constant of 10 kΩ and 100 µF? How long to charge to about 95%?</p><details><summary>Show solution</summary><p>$\tau=1$ s; 95% takes $3\tau=3$ s.</p></details></div>
<div class="prob"><p>A 100 Ω resistor has 5 V across it. Power? Is a 0.125 W part OK?</p><details><summary>Show solution</summary><p>$25/100=0.25$ W: no, use at least 0.5 W for margin.</p></details></div>
<div class="prob"><p>Energy stored in a 1000 µF capacitor at 25 V? In a 10 mH inductor at 3 A?</p><details><summary>Show solution</summary><p>$\frac12\times0.001\times625=0.31$ J; $\frac12\times0.01\times9=0.045$ J.</p></details></div>
<div class="prob"><p>A linear regulator drops 9 V to 3.3 V at 200 mA. Power wasted and efficiency?</p><details><summary>Show solution</summary><p>$5.7\times0.2=1.14$ W; efficiency $3.3/9=37\%$.</p></details></div>
<div class="prob"><p>Why does a relay coil need a diode across it, and which way round?</p><details><summary>Show solution</summary><p>When the switch opens, the coil's current must keep flowing briefly. The diode, connected reverse-biased to the supply (cathode to the positive side), gives that current a loop and clamps the spike to about one diode drop above the supply.</p></details></div>
<div class="prob"><p>A MOSFET with $R_{DS(on)}=20$ mΩ carries 10 A. Dissipation?</p><details><summary>Show solution</summary><p>$100\times0.02=2$ W: needs a heat sink or copper area on the board.</p></details></div>
</div>
''', ['d2-14'])
