L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-15', 'Core', r'''
<p>The electrical signal of your heartbeat, measured between two electrodes on your chest, is about one millivolt. At the same time your body acts as an antenna for the mains wiring in the walls and may sit at a volt or more of 50 or 60 Hz hum, a thousand times larger than the heartbeat. An ECG machine must amplify the tiny difference between its electrodes a thousand-fold while almost completely ignoring the huge voltage they share. It does this with a few cheap chips and resistors. <b>Analog circuit design</b> is the craft of processing continuous signals like this: amplifying, filtering, converting current to voltage, and preparing signals for digitisation. It is essential for instrumentation and biomedical devices.</p>

<h2>Core ideas</h2>
<p>The workhorse of analog design is the operational amplifier, and its power comes from combining enormous raw gain with negative feedback. The figure shows a consequence you will meet below: an amplifier set to a gain of 100 keeps that gain only up to a certain frequency, beyond which it falls steadily.</p>

<h3>1. The op-amp and why negative feedback works</h3>
<p>An <b>operational amplifier</b> (op-amp) has two inputs, $V_+$ and $V_-$, and one output: $V_{out}=A(V_+-V_-)$, where the open-loop gain $A$ is enormous, typically $10^5$ to $10^6$, but poorly controlled (it varies between chips and with temperature). On its own that is useless: a 0.1 mV difference would try to drive the output to 10 V or more.</p>
<p>Now feed a fraction $\beta$ of the output back to the inverting input, and apply the signal to the other: $V_{out}=A(V_{in}-\beta V_{out})$. Solving,</p>
$$\frac{V_{out}}{V_{in}}=\frac{A}{1+A\beta}\approx\frac1\beta\quad\text{when }A\beta\gg1.$$
<p>The gain now depends only on $\beta$, set by two resistors, and the messy $A$ has dropped out. With $A=10^5$ and $\beta=0.01$, the gain is 99.9 instead of 100: a 0.1% error, and doubling $A$ barely changes it. This trade of excess gain for precision is the central idea of feedback, in electronics and in control. Two working rules follow for any op-amp circuit with negative feedback: (1) the inputs draw essentially no current (they are very high impedance); (2) the output adjusts itself until $V_+=V_-$, because any difference is multiplied by $10^5$ and pushes the output in the direction that removes it.</p>

<h3>2. The standard circuits</h3>
<ul><li><b>Inverting amplifier.</b> $V_+$ is grounded, so by rule 2 $V_-$ is held at 0 V too: a "virtual ground". Input current through $R_{in}$ is $V_{in}/R_{in}$; by rule 1 it all continues through $R_f$, dropping $V_{in}R_f/R_{in}$. So $V_{out}=-\frac{R_f}{R_{in}}V_{in}$. Its input resistance is just $R_{in}$.</li>
<li><b>Non-inverting amplifier.</b> Signal into $V_+$; the divider $R_f$, $R_g$ feeds back $\beta=\frac{R_g}{R_f+R_g}$, so $V_{out}=\left(1+\frac{R_f}{R_g}\right)V_{in}$. Input resistance is huge, so it does not load the source.</li>
<li><b>Voltage follower (buffer):</b> output tied to $V_-$, $\beta=1$, gain 1. It copies a voltage while drawing almost no current from the source and supplying whatever the load needs: the fix for a loaded voltage divider.</li>
<li><b>Summing amplifier:</b> several inputs into the virtual ground through separate resistors; their currents add, so the output is a weighted sum. Replacing $R_f$ with a capacitor gives an <b>integrator</b>.</li>
<li><b>Transimpedance amplifier:</b> a photodiode produces a current proportional to light. Feed it into the virtual ground; it flows through $R_f$, giving $V_{out}=-IR_f$. A microamp through 1 MΩ becomes a volt.</li></ul>

<h3>3. Rejecting what the inputs share: the instrumentation amplifier</h3>
<p>Split each electrode's voltage into a <b>differential</b> part (half the difference, the heartbeat) and a <b>common-mode</b> part (their average, the hum). A <b>difference amplifier</b>, an op-amp with four matched resistors, amplifies only the difference. But resistor mismatch of even 0.1% lets some common-mode signal through, and its input resistances load the electrodes. The <b>instrumentation amplifier</b> fixes both: two non-inverting buffers with a shared gain resistor in front of a difference stage. The input impedance is enormous, the differential gain is set by one resistor, and the common-mode signal passes through the first stage at gain 1 and is subtracted in the second. The quality measure is the <b>common-mode rejection ratio</b> (CMRR): differential gain divided by common-mode gain, usually given in decibels, where $\text{dB}=20\log_{10}(\text{ratio})$. Good in-amps reach 100–120 dB, that is $10^5$ to $10^6$. They form the front end of ECG, EEG and strain-gauge circuits.</p>

<h3>4. Real op-amp limits</h3>
<p><b>Gain–bandwidth.</b> An op-amp's open-loop gain is huge only at low frequency; above a corner of perhaps 10 Hz it falls in proportion to $1/f$, so the product of gain and frequency is constant: the <b>gain–bandwidth product</b> (GBW). Closed-loop gain $1/\beta$ is achievable only up to the frequency where the open-loop gain falls to $1/\beta$, i.e. bandwidth $\approx\text{GBW}/\text{gain}$. A 1 MHz op-amp at gain 100 has about 10 kHz of bandwidth, the curve in the figure. Above that, the response falls at 20 dB per decade (a factor of 10 in gain per factor of 10 in frequency).</p>
<p><b>Slew rate</b> is the maximum rate at which the output can change, in V/µs. A sine wave of peak $V_p$ at frequency $f$ changes at up to $2\pi fV_p$, so large, fast signals distort into triangles if this exceeds the slew rate. <b>Input offset voltage</b> (a few µV to a few mV) behaves like a small extra input and is amplified along with the signal; <b>bias currents</b> flowing into the inputs create offsets across large resistors. Also check output swing (rail-to-rail or not), supply range and noise. Choose op-amps from datasheets against all of these.</p>

<h3>5. Filters</h3>
<p>A resistor $R$ feeding a capacitor $C$ to ground forms a <b>low-pass filter</b>. At low frequency the capacitor's impedance $\frac1{2\pi fC}$ is large, so it barely loads the signal; at high frequency it is small and shorts the signal to ground. The crossover, the <b>cutoff frequency</b>, is where the two impedances are equal: $f_c=\frac1{2\pi RC}$, where the output is down to 0.707 (−3 dB). Above it, the output falls at 20 dB per decade. Swap R and C for a high-pass. Adding op-amps makes <b>active filters</b> that can be stacked to higher orders (each order adds 20 dB per decade of roll-off) without one stage loading the next. Classic designs trade properties: <b>Butterworth</b> (flattest passband), <b>Chebyshev</b> (sharper cutoff, some ripple), <b>Bessel</b> (preserves pulse shapes). A <b>notch</b> filter removes one frequency such as mains hum. Before any analog-to-digital converter, an <b>anti-aliasing</b> low-pass filter must remove frequencies above half the sampling rate, which would otherwise masquerade as lower ones.</p>

<h3>6. Noise and grounding</h3>
<p>Every resistor generates <b>thermal noise</b> from the random motion of its electrons: $v_n=\sqrt{4kTRB}$, where $k$ is Boltzmann's constant and $B$ the bandwidth. Noise grows with the square root of bandwidth, so the first rule of low-noise design is to use no more bandwidth than the signal needs. There is also shot noise (from the discreteness of charge) and $1/f$ noise at low frequencies. Interference arrives from mains wiring and switching supplies; defences include differential signalling, twisted pairs, shielding, star grounding (all grounds meeting at one point so return currents do not share wires), separating analog and digital grounds, and decoupling. Before building, simulate with SPICE (LTspice, ngspice) to check DC levels, frequency response and transient behaviour.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: how precise is the gain?</b>
<p>A non-inverting amplifier uses $R_f=100$ kΩ and $R_g=1$ kΩ with an op-amp of $A=10^5$. Ideal and actual gain?</p>
<p>Ideal $1+100=101$, so $\beta=1/101$. Actual $\frac{10^5}{1+10^5/101}=\frac{10^5}{991}=100.9$: 0.1% low. If $A$ halves with temperature, gain becomes 100.8. The resistors' 1% tolerance matters ten times more than the op-amp.</p></div>
<div class="ex"><b>Example 2: an ECG front end</b>
<p>An in-amp with differential gain 1000 and CMRR 100 dB receives a 1 mV heartbeat riding on 1 V of common-mode hum. Output?</p>
<p>Signal out: $1\text{ mV}\times1000=1$ V. CMRR $=10^5$, so common-mode gain $=1000/10^5=0.01$ and hum out $=10$ mV. Signal-to-hum ratio has improved from 1:1000 at the input to 100:1 at the output. A following 50 Hz notch filter removes most of the rest.</p></div>
<div class="ex"><b>Example 3: is the resistor noise a problem?</b>
<p>Thermal noise of a 10 kΩ resistor at 300 K over 10 kHz?</p>
<p>$v_n=\sqrt{4\times1.38\times10^{-23}\times300\times10^4\times10^4}=\sqrt{1.66\times10^{-12}}=1.3$ µV rms. Negligible against a 1 mV ECG, but it would swamp a 1 µV nerve signal; there you would use smaller resistors and narrower bandwidth.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Applying the golden rules without negative feedback</b> (for example in a comparator, where the output simply slams to a rail).</li>
<li><b>Forgetting gain–bandwidth:</b> asking a 1 MHz op-amp for gain 1000 at 10 kHz.</li>
<li><b>Ignoring offset at high gain:</b> 2 mV of offset at gain 1000 is 2 V of error.</li>
<li><b>Digitising without an anti-aliasing filter.</b></li>
<li><b>Using more bandwidth than needed,</b> which only adds noise.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Derive the closed-loop gain $A/(1+A\beta)$ and explain why it becomes $1/\beta$.</li>
<li>Why is the inverting input called a virtual ground?</li>
<li>What does an instrumentation amplifier reject, and why does that matter for ECG?</li>
<li>Why does closed-loop bandwidth fall as gain rises?</li>
<li>Why does thermal noise depend on bandwidth?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Inverting amplifier with $R_{in}=2.2$ kΩ, $R_f=47$ kΩ and input 0.1 V. Output?</p><details><summary>Show solution</summary><p>Gain $-47/2.2=-21.4$; output $-2.14$ V.</p></details></div>
<div class="prob"><p>A photodiode gives 2 µA into a transimpedance amplifier with $R_f=1$ MΩ. Output?</p><details><summary>Show solution</summary><p>$-2\times10^{-6}\times10^6=-2$ V.</p></details></div>
<div class="prob"><p>An op-amp with GBW 1 MHz is used at gain 100. Bandwidth? What GBW would you want for gain 100 up to 20 kHz?</p><details><summary>Show solution</summary><p>10 kHz. At least 2 MHz, preferably 10 MHz or more so the response is flat well past 20 kHz (or use two stages of gain 10).</p></details></div>
<div class="prob"><p>An op-amp has a slew rate of 0.5 V/µs. Highest frequency for an undistorted 10 V peak sine?</p><details><summary>Show solution</summary><p>$f=\frac{SR}{2\pi V_p}=\frac{5\times10^5}{62.8}=8.0$ kHz.</p></details></div>
<div class="prob"><p>Cutoff frequency of an RC low-pass with 1.6 kΩ and 100 nF? Attenuation at 10 times that frequency?</p><details><summary>Show solution</summary><p>$1/(2\pi\times1600\times10^{-7})=995$ Hz, about 1 kHz. A decade above: about −20 dB, i.e. one-tenth amplitude.</p></details></div>
<div class="prob"><p>Express a gain of 40 dB and a CMRR of 120 dB as ratios.</p><details><summary>Show solution</summary><p>$10^{40/20}=100$; $10^{120/20}=10^6$.</p></details></div>
<div class="prob"><p>A strain-gauge amplifier has gain 500 and the op-amp offset is 1 mV. Output error? How could you remove it?</p><details><summary>Show solution</summary><p>0.5 V. Use a low-offset (chopper or zero-drift) amplifier, trim it, or measure the zero reading and subtract it in software.</p></details></div>
<div class="prob"><p>Why should a buffer be placed between a 100 kΩ potentiometer and a 1 kΩ load?</p><details><summary>Show solution</summary><p>The 1 kΩ load in parallel with part of the pot would drag the voltage far from the intended value. A follower presents almost infinite resistance to the pot and drives the load from its low-impedance output.</p></details></div>
</div>
''', ['d9-14', 'd1-38'])
