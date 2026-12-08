L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-20', 'Core', r'''
<p>Grab the shaft of a small DC motor while it runs and two things happen: it slows down, and the current it draws shoots up. Hold it completely still and the current reaches its maximum and the motor starts to get hot; leave it stalled long enough and it burns out. Let it spin freely and it draws almost nothing. Why should a motor's current depend on how fast it turns? The answer, that a spinning motor is also a generator pushing back against its own supply, explains nearly everything about how motors behave and how to choose and drive them. <b>Actuators</b> convert energy into motion; choosing and driving them correctly (motors, solenoids, pneumatics) decides what a robot or machine can do, how precisely and how efficiently.</p>

<h2>Core ideas</h2>
<p>Most actuators in robots and instruments are electric motors, and each type is paired with a driver circuit between it and the microcontroller. The figure shows the common motor families; the sections below build up how they work from one physical effect.</p>

<h3>1. Torque from current, voltage from speed</h3>
<p>A wire carrying current $I$ across a magnetic field feels a sideways force $F=BIL$. Arrange many such wires around a rotor and the forces make a torque proportional to current: $\tau=k_tI$, with <b>torque constant</b> $k_t$. That is the motor action. But a wire moving through a magnetic field also has a voltage induced in it, proportional to speed: the generator action. So a spinning motor produces a <b>back-EMF</b> $e=k_e\omega$ that opposes the supply.</p>
<p>The two constants are the same number in SI units ($k_t$ in N·m/A equals $k_e$ in V·s/rad). Why? Energy conservation. The electrical power converted to mechanical is the current times the voltage it is pushed against, $eI=k_e\omega I$. The mechanical power delivered is $\tau\omega=k_tI\omega$. These must be equal, so $k_t=k_e$; we can just call it $k$.</p>

<h3>2. The torque–speed line</h3>
<p>A brushed DC motor's winding has resistance $R$. Kirchhoff's voltage law around the motor: $V=IR+k\omega$. Solve for current and multiply by $k$:</p>
$$\tau=\frac{k}{R}\,(V-k\omega).$$
<p>Torque falls linearly with speed. At zero speed (stalled) there is no back-EMF, so current is limited only by the small winding resistance: <b>stall current</b> $V/R$ and <b>stall torque</b> $kV/R$. That is why grabbing the shaft makes the current soar. With no load, the motor speeds up until back-EMF nearly equals the supply and almost no current flows: <b>no-load speed</b> $V/k$. Speed is therefore roughly proportional to voltage, and torque to current. Mechanical power $\tau\omega$ is zero at both ends of the line and, being a downward parabola, peaks exactly at half the stall torque and half the no-load speed. At that point half the input power heats the winding, so motors are normally run at higher speed and lower torque, where efficiency is better.</p>
<p>What limits continuous torque is heat: the winding dissipates $I^2R$ and the insulation has a temperature limit. Datasheets give a <b>continuous</b> torque (the motor can sustain it indefinitely) and a <b>peak</b> torque for short bursts. Motors are sized for the RMS (root-mean-square) torque over a duty cycle as well as for the peak.</p>

<h3>3. Gearing and inertia</h3>
<p>Small motors are fast and weak; most loads want slow and strong. A gearbox of ratio $N$ multiplies torque by $N$ (times its efficiency) and divides speed by $N$. It also changes how heavy the load feels: a load inertia $J_L$ seen through the gearbox appears to the motor as $J_L/N^2$ (one factor of $N$ because the motor needs $1/N$ of the torque, another because it must accelerate $N$ times faster). For fast, responsive motion, engineers pick $N$ so that this reflected inertia is comparable to the motor's own rotor inertia: <b>inertia matching</b>. Gears add backlash and friction, which limit precision.</p>

<h3>4. The motor families</h3>
<ul><li><b>Brushed DC:</b> carbon brushes rubbing on a segmented commutator switch the current between windings as the rotor turns, keeping the torque in one direction. Simple and cheap; drive it with DC and it runs. The brushes wear and spark.</li>
<li><b>Brushless DC (BLDC, PMSM):</b> the magnets are on the rotor and the windings are fixed, and electronics do the switching, using sensors or the back-EMF to know the rotor's position. Efficient, long-lived, high power per kilogram: drones, robot joints, EVs. <b>Field-oriented control</b> computes the current direction that gives maximum torque per ampere at each instant.</li>
<li><b>Stepper motors:</b> many-toothed rotors that snap from one stable position to the next as windings are energised in sequence, typically 200 steps per revolution (1.8°). Microstepping (partial currents in two windings) interpolates between steps. They position open-loop, with no sensor, which makes them cheap and popular in 3D printers and lab automation; but if the load exceeds their torque they silently <b>lose steps</b>, and they draw full current even when holding still.</li>
<li><b>Servo motors:</b> a motor plus a position sensor plus a controller in a closed loop, from hobby servos commanded by pulse width to industrial servos with high-resolution encoders.</li>
<li><b>AC induction motors:</b> a rotating magnetic field from the stator induces currents in the rotor, which is dragged round slightly slower than the field (the slip). Robust and cheap, they are industry's workhorse; their speed is set by supply frequency, so <b>variable-frequency drives</b> control it.</li></ul>

<h3>5. Driving motors</h3>
<p>A microcontroller pin supplies milliamps; motors need amps. The standard circuit is the <b>H-bridge</b>: four switches (MOSFETs) arranged like the letter H with the motor as the crossbar. Close the top-left and bottom-right switches and current flows one way; close the other pair and it reverses. Never close both switches on one side at once: that shorts the supply (<b>shoot-through</b>), so drivers insert a short dead time between switching. Speed is controlled with <b>PWM</b>: switching at 20 kHz or so, the motor's inductance smooths the current and it responds to the average voltage, duty cycle times supply. Because the switches either conduct fully or block, little power is lost in them. Integrated drivers (DRV8833, TB6612 for DC; A4988, TMC2209 for steppers, which also regulate current; three half-bridges for BLDC) include protection. Good practice: provide flyback paths (MOSFET body diodes often serve), sense current for protection and control, decouple the supply with large capacitors, and keep motor wiring away from sensors, since motor noise can reset microcontrollers.</p>

<h3>6. Other actuators</h3>
<p><b>Solenoids</b> pull an iron plunger with a short, fast stroke whose force rises sharply as the gap closes. <b>Voice coils</b> (the loudspeaker principle) give fast, precise, short motions. <b>Piezoelectric</b> actuators change size by nanometres per volt: tiny strokes, huge forces, used in microscopes. Pneumatic and hydraulic cylinders give large forces simply. Shape-memory alloys, soft pneumatic actuators and artificial muscles serve compact and soft robots.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a motor's characteristic</b>
<p>A 12 V motor has $R=2$ Ω and $k=0.02$ N·m/A. Stall current and torque, no-load speed, maximum power and the efficiency there?</p>
<p>Stall: $I=6$ A, $\tau=0.12$ N·m. No-load: $\omega=12/0.02=600$ rad/s (5730 rpm). Maximum power at half of each: $0.06\times300=18$ W. There the current is 3 A, so input is 36 W: 50% efficient, the other 18 W heating the winding.</p></div>
<div class="ex"><b>Example 2: sizing a winch</b>
<p>Using that motor through a 20:1 gearbox (80% efficient), lift 5 kg on a drum of 2 cm radius. Motor current and lifting speed?</p>
<p>Load torque $5\times9.81\times0.02=0.981$ N·m. Motor torque $0.981/(20\times0.8)=0.061$ N·m, so $I=3.07$ A. Speed from $V=IR+k\omega$: $\omega=(12-6.13)/0.02=293$ rad/s; drum $293/20=14.7$ rad/s; rope speed $14.7\times0.02=0.29$ m/s. Check: lifting power $5\times9.81\times0.29=14$ W out of $12\times3.07=37$ W in.</p></div>
<div class="ex"><b>Example 3: stepper resolution and speed</b>
<p>A 1.8° stepper with 16× microstepping drives an 8 mm-lead screw. Resolution? Step rate for 50 mm/s?</p>
<p>$200\times16=3200$ microsteps per revolution; $8/3200=0.0025$ mm per microstep. 50 mm/s needs $50/0.0025=20{,}000$ microsteps per second. (Microsteps improve smoothness more than true accuracy, which is limited by the motor's detent torque and the load.)</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Sizing a motor at its stall torque.</b> Stall is a short-term limit; continuous torque is set by heat.</li>
<li><b>Ignoring stall current</b> when choosing a driver and power supply: start-up and blocked motors draw it.</li>
<li><b>Running a stepper open-loop near its torque limit</b>, so it loses steps unnoticed.</li>
<li><b>Allowing shoot-through</b> in a home-made H-bridge.</li>
<li><b>Forgetting reflected inertia</b>: a big load through a small gear ratio makes a sluggish system.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a stalled DC motor draw so much current?</li>
<li>Why are $k_t$ and $k_e$ equal?</li>
<li>Derive the torque–speed line and show that power peaks at half the no-load speed.</li>
<li>Why does reflected inertia scale with $1/N^2$?</li>
<li>How does PWM control a motor's speed efficiently?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A motor has $k=0.05$ V·s/rad. Back-EMF at 3000 rpm?</p><details><summary>Show solution</summary><p>$\omega=314$ rad/s; $e=15.7$ V.</p></details></div>
<div class="prob"><p>A 24 V motor with $R=0.8$ Ω and $k=0.06$: stall torque and no-load speed in rpm?</p><details><summary>Show solution</summary><p>Stall current 30 A, torque 1.8 N·m. No-load $24/0.06=400$ rad/s, about 3820 rpm.</p></details></div>
<div class="prob"><p>An H-bridge on 24 V runs at 40% duty. Average voltage? Roughly what speed, as a fraction of no-load speed at 24 V, with a light load?</p><details><summary>Show solution</summary><p>9.6 V; about 40% of the no-load speed.</p></details></div>
<div class="prob"><p>A 1.8° stepper with 8× microstepping drives a belt pulley that moves 40 mm per revolution. Resolution?</p><details><summary>Show solution</summary><p>1600 microsteps per revolution; $40/1600=0.025$ mm.</p></details></div>
<div class="prob"><p>A motor winding of 1 Ω can shed 10 W continuously, and $k=0.1$ N·m/A. Continuous torque?</p><details><summary>Show solution</summary><p>$I=\sqrt{10/1}=3.16$ A; $\tau=0.32$ N·m.</p></details></div>
<div class="prob"><p>A load of 0.01 kg·m² is driven through a 20:1 gearbox. Inertia felt by the motor?</p><details><summary>Show solution</summary><p>$0.01/400=2.5\times10^{-5}$ kg·m².</p></details></div>
<div class="prob"><p>A 4-pole induction motor runs on 50 Hz. Synchronous speed? What happens on a drive set to 30 Hz?</p><details><summary>Show solution</summary><p>$120f/p=1500$ rpm (it actually runs a few percent slower, about 1450). At 30 Hz the field turns at 900 rpm, so the motor runs a little below that.</p></details></div>
<div class="prob"><p>Why does a stepper motor get hot even when holding still?</p><details><summary>Show solution</summary><p>Its windings carry their full holding current to keep the rotor locked in position, dissipating $I^2R$ with no mechanical output. Many drivers reduce current when idle.</p></details></div>
</div>
''', ['d9-14', 'd2-15'])
