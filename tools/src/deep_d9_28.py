L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-28', 'Core', r'''
<p>A modern laptop charger the size of a deck of cards delivers 65 W and is barely warm. Thirty years ago, a supply of that power was a heavy brick with a large transformer and a hot heat sink. The leap came from a simple idea: instead of throttling electricity smoothly, which turns the excess into heat, chop it on and off hundreds of thousands of times a second and smooth the result with inductors and capacitors. A switch that is fully on or fully off wastes almost nothing. <b>Power electronics</b> uses this to convert electrical energy between forms (AC and DC, high and low voltage, different frequencies) at 90–99% efficiency. <b>Batteries</b> store the energy. Together they power phones, electric vehicles, robots, solar systems and the grid.</p>

<h2>Core ideas</h2>
<p>Batteries and converters are designed together: the battery's voltage changes as it discharges, and the converter's job is to deliver a steady output regardless. The figure shows a lithium-ion cell's discharge curve, a long flat plateau and a steep drop at the end, which shapes both converter design and how we measure what charge is left.</p>

<h3>1. Why switching is efficient</h3>
<p>A transistor dissipates power equal to the voltage across it times the current through it. A <b>linear regulator</b> holds itself partly on, with substantial voltage and current at the same time, so it wastes $(V_{in}-V_{out})I$. A <b>switching converter</b> runs its transistor only fully on (large current but nearly zero voltage across it) or fully off (voltage across it but no current). In both states the product is nearly zero. Losses remain: <b>conduction loss</b> $I^2R$ in the on-resistance, <b>switching loss</b> during the brief transitions when voltage and current overlap (which rises with switching frequency), and losses in the inductor's core and windings. Wide-bandgap semiconductors, <b>silicon carbide</b> and <b>gallium nitride</b>, switch faster with lower resistance and tolerate higher temperature; that is what shrank laptop chargers and improved EV inverters.</p>

<h3>2. The buck converter: deriving $V_{out}=DV_{in}$</h3>
<p>A buck (step-down) converter has a switch from the input to one end of an inductor, a diode (or second switch) from that end to ground, and a capacitor at the output. The switch is on for a fraction $D$ of each period $T$, the <b>duty cycle</b>. While on, the inductor sees $V_{in}-V_{out}$ across it, so its current ramps up at rate $(V_{in}-V_{out})/L$. While off, the inductor's current keeps flowing through the diode, and it sees $-V_{out}$, so its current ramps down at rate $V_{out}/L$.</p>
<p>In steady state the inductor current must return to the same value at the end of every cycle, otherwise it would grow without limit. So the rise must equal the fall: $(V_{in}-V_{out})DT=V_{out}(1-D)T$. This <b>volt-second balance</b> gives</p>
$$V_{out}=DV_{in}.$$
<p>The inductor smooths the chopped voltage into a steady current with a small triangular ripple of size $\Delta I=\frac{(V_{in}-V_{out})DT}{L}$, and the capacitor smooths the remaining voltage ripple. A higher switching frequency (smaller $T$) allows a smaller inductor for the same ripple, which is why faster switches mean smaller converters. Energy is conserved: if the output voltage is a quarter of the input, the output current is about four times the input current.</p>

<h3>3. The boost converter and its relatives</h3>
<p>In a <b>boost</b> (step-up) converter, the inductor connects to the input and the switch shorts its other end to ground. While on, the inductor sees $V_{in}$ and stores energy; while off, it releases that energy through a diode into the output, seeing $V_{in}-V_{out}$ (negative, since the output is higher). Volt-second balance: $V_{in}D+(V_{in}-V_{out})(1-D)=0$, so</p>
$$V_{out}=\frac{V_{in}}{1-D}.$$
<p>The inductor's ability to push current onward, raising its voltage as needed (the same effect that makes flyback spikes), is what lets a converter produce a voltage above its input. <b>Buck-boost</b> converters do either; <b>flyback</b> converters store energy in a transformer, giving electrical isolation from the mains, and are used in most small chargers. <b>Inverters</b> turn DC into AC for motors and solar systems, by switching a bridge with a duty cycle that varies sinusoidally, so the averaged output is a sine wave. <b>Rectifiers</b> do the reverse, and <b>power factor correction</b> stages shape the current drawn from the mains into a clean sine. Fast switching also brings challenges: electromagnetic interference (EMI), careful layout to keep high-current loops small, and heat management.</p>

<h3>4. How a lithium-ion cell works</h3>
<p>A lithium-ion cell has a graphite anode and a metal-oxide or phosphate cathode, separated by a porous membrane soaked in electrolyte. Charging pushes lithium ions out of the cathode and into the spaces between graphite layers; discharging lets them flow back while electrons flow through your circuit. The cell voltage reflects the difference in how strongly the two electrodes hold lithium: about 3.6–3.7 V nominal for oxide cathodes, 3.2 V for lithium iron phosphate (LFP). Through most of the discharge this difference changes little, hence the flat plateau in the figure; near empty it falls steeply.</p>
<p>Key quantities: <b>capacity</b> in ampere-hours (charge stored); <b>energy</b> in watt-hours, voltage times ampere-hours; <b>energy density</b>, about 250–300 Wh/kg for good cells, roughly 50 times less than petrol but delivered at 90% efficiency; <b>C-rate</b>, the current relative to capacity (1C empties the cell in one hour, 2C in half an hour); <b>internal resistance</b>, typically tens of milliohms, which makes the voltage sag by $IR$ under load and generates heat $I^2R$; cycle life; and temperature range. Other chemistries: lead-acid (cheap, heavy), NiMH, sodium-ion (emerging, cheaper materials) and solid-state (in development).</p>

<h3>5. Packs and battery management</h3>
<p>Cells in <b>series</b> add voltages; strings in <b>parallel</b> add capacity. A "4S2P" pack has two parallel strings of four cells. In a series string, the same current flows through every cell, so the weakest cell reaches its upper limit first when charging and its lower limit first when discharging; without correction the whole pack is limited by it, and small differences grow with age. <b>Balancing</b> bleeds charge from the fullest cells (or shuttles it between cells) to keep them matched.</p>
<p>A <b>battery management system</b> (BMS) monitors each cell's voltage and temperature, prevents overcharge (typically 4.2 V maximum per cell) and over-discharge (about 2.5–3.0 V), limits current, balances cells, and estimates <b>state of charge</b> and <b>state of health</b>. Because the plateau is so flat, voltage is a poor fuel gauge: a 10 mV measurement error could mean 10% of capacity. So the BMS counts charge in and out (<b>coulomb counting</b>), corrects the slow drift of that count with voltage readings at rest or near the ends of the curve, and often blends both with a Kalman filter. Charging uses <b>constant current then constant voltage</b> (CC–CV): charge at a set current until the cell reaches 4.2 V, then hold 4.2 V while the current tapers off. Why not just push current until full? The terminal voltage during charging includes the $IR$ rise, so the cell reaches 4.2 V at its terminals before it is truly full; holding the voltage lets the remaining charge go in without overcharging the electrodes.</p>

<h3>6. Safety</h3>
<p>If a cell overheats, through an internal short, overcharge, crushing or external heat, its electrolyte and electrodes begin to decompose exothermically. The heat speeds up the reactions, which release more heat: <b>thermal runaway</b>. The cell vents flammable gas and can burn, and the heat can spread to neighbours. Prevention combines quality cells, BMS protection, fuses, mechanical protection, spacing and thermal barriers between cells, and safe storage and charging practice.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a buck converter</b>
<p>12 V to 3.3 V at 500 kHz with a 10 µH inductor. Duty cycle and ripple current?</p>
<p>$D=3.3/12=0.275$. $T=2$ µs, on-time 0.55 µs. $\Delta I=\frac{(12-3.3)\times0.55\times10^{-6}}{10\times10^{-6}}=0.48$ A peak to peak, reasonable for a 2–3 A output. Halving the frequency would double the ripple unless the inductor were doubled.</p></div>
<div class="ex"><b>Example 2: a drone pack</b>
<p>A 4S2P pack of 3.6 V, 3 Ah cells with 30 mΩ each draws 30 A. Pack voltage, capacity, energy, C-rate, flight time, voltage sag and heat?</p>
<p>14.4 V, 6 Ah, 86 Wh. C-rate $30/6=5$C, so about 12 minutes (less in practice, since the last part of the curve is unusable). Pack resistance: each string $4\times30=120$ mΩ, two in parallel: 60 mΩ. Sag $30\times0.06=1.8$ V; heat $30^2\times0.06=54$ W inside the pack.</p></div>
<div class="ex"><b>Example 3: coulomb counting</b>
<p>A 3000 mAh cell starts at 80% and supplies 500 mA for 2 hours. State of charge?</p>
<p>Removed 1000 mAh, a third of capacity: $80-33=47\%$. The voltage barely changed over this range, which is why the count, not the voltage, is trusted.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Using a linear regulator for a large voltage drop at high current.</b> Compute $(V_{in}-V_{out})I$ first.</li>
<li><b>Judging state of charge from voltage</b> in the flat region of the curve.</li>
<li><b>Ignoring internal resistance:</b> high C-rates mean voltage sag, heat and lost capacity.</li>
<li><b>Building series packs without balancing or per-cell protection.</b></li>
<li><b>Poor layout of switching converters:</b> long high-current loops radiate EMI and cause voltage spikes.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a switch that is fully on or fully off dissipate so little?</li>
<li>Derive $V_{out}=DV_{in}$ from volt-second balance.</li>
<li>How can a boost converter produce a voltage higher than its input?</li>
<li>Why do series packs need balancing?</li>
<li>Why does lithium-ion charging switch from constant current to constant voltage?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Duty cycle for a buck from 24 V to 5 V?</p><details><summary>Show solution</summary><p>$5/24=0.21$.</p></details></div>
<div class="prob"><p>Duty cycle for a boost from 5 V to 12 V?</p><details><summary>Show solution</summary><p>$1-5/12=0.58$.</p></details></div>
<div class="prob"><p>24 V to 5 V at 2 A: heat in a linear regulator versus a 92% efficient buck?</p><details><summary>Show solution</summary><p>Linear: $19\times2=38$ W. Buck: input $10/0.92=10.9$ W, loss 0.9 W.</p></details></div>
<div class="prob"><p>A 21700 cell stores 4.8 Ah at 3.6 V nominal and weighs 70 g. Energy and energy density?</p><details><summary>Show solution</summary><p>17.3 Wh; $17.3/0.07=247$ Wh/kg.</p></details></div>
<div class="prob"><p>A 5 Ah cell discharged at 10 A: C-rate and ideal duration?</p><details><summary>Show solution</summary><p>2C; 30 minutes.</p></details></div>
<div class="prob"><p>Maximum charge voltage for a 3S lithium-ion pack? Minimum safe voltage at 3.0 V per cell?</p><details><summary>Show solution</summary><p>$3\times4.2=12.6$ V; $3\times3.0=9.0$ V.</p></details></div>
<div class="prob"><p>Why is voltage a poor fuel gauge for a lithium-ion battery?</p><details><summary>Show solution</summary><p>Over most of its discharge the curve is nearly flat, so small voltage errors or load-induced sag correspond to large differences in remaining charge. Coulomb counting tracks charge directly.</p></details></div>
<div class="prob"><p>In Example 1, what inductor keeps the ripple at 0.48 A if the frequency is raised to 2 MHz?</p><details><summary>Show solution</summary><p>Ripple $\propto T/L$; four times higher frequency needs a quarter of the inductance: 2.5 µH, a much smaller part.</p></details></div>
</div>
''', ['d9-14', 'd3-10'])
