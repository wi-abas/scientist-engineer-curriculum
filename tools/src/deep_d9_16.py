L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-16', 'Core', r'''
<p>A transistor is just a switch: on or off. How can billions of switches add numbers, remember a password, or run a video call? There is no single clever trick, only a ladder of simple steps. Switches make gates that compute AND, OR and NOT. Gates make an adder. Gates wired in a loop remember a bit. Remembered bits plus gates make a machine that steps through states, and a large enough such machine is a processor. This lesson climbs that ladder far enough that you could build a calculator from gates yourself, and explains the physical facts (noise margins, delay, power) that limit how fast and efficiently real chips run. Digital electronics connects Boolean logic to real hardware like microcontrollers and FPGAs.</p>

<h2>Core ideas</h2>
<p>Digital circuits represent every value as a pattern of bits, each either 0 or 1, and process them with logic gates whose behaviour is completely described by truth tables. The figure lists the truth tables of the basic gates.</p>

<h3>1. Why only two levels?</h3>
<p>An analog signal that picks up 1% noise at each stage is 10% wrong after ten stages. A digital signal only has to be recognisable as "low" or "high". A 3.3 V logic gate might treat anything below 0.8 V as 0 and anything above 2.0 V as 1, while its own output is below 0.4 V or above 2.4 V. The gaps between what a gate guarantees to output and what the next gate needs to see are the <b>noise margins</b>. Crucially, each gate <em>restores</em> its output to a clean level, so noise does not accumulate. That is why a billion gates in a row can work perfectly, and why digital copies are exact.</p>

<h3>2. Gates and Boolean algebra</h3>
<p>The basic gates are NOT ($\bar A$), AND ($AB$), OR ($A+B$), and their inverted forms NAND and NOR, plus XOR ($A\oplus B$, true when exactly one input is 1). Boolean algebra lets you rewrite expressions, with rules such as $A+AB=A$ and <b>De Morgan's laws</b>: $\overline{AB}=\bar A+\bar B$ and $\overline{A+B}=\bar A\,\bar B$ ("not both" means "at least one is not").</p>
<p><b>NAND is universal</b>: every gate can be built from it. NOT: tie both inputs together, $\overline{AA}=\bar A$. AND: NAND followed by NOT. OR: by De Morgan, $A+B=\overline{\bar A\,\bar B}$, which is a NAND of the two inverted inputs, so three NANDs. Since chips are easiest to make with one repeated structure, this matters in practice.</p>
<p>Any truth table can be turned into a circuit. For each row where the output is 1, write the AND of the inputs (inverted where they are 0); then OR those terms together. This <b>sum of products</b> always works, though not always minimally; Boolean algebra or a Karnaugh map (a truth table arranged so that adjacent cells differ in one bit, making simplifications visible as rectangles) shrinks it.</p>

<h3>3. Building an adder</h3>
<p>Adding two one-bit numbers gives four cases: 0+0=00, 0+1=01, 1+0=01, 1+1=10 (two in binary). The low bit, the <b>sum</b>, is 1 when exactly one input is 1: that is XOR. The high bit, the <b>carry</b>, is 1 only when both are: AND. So a <b>half adder</b> is one XOR and one AND gate. To add multi-bit numbers, each column must also accept a carry from the column to its right. A <b>full adder</b> adds three bits: sum $=A\oplus B\oplus C_{in}$ (1 when an odd number of inputs are 1) and carry $=AB+C_{in}(A\oplus B)$ (1 when at least two are). Chain $n$ full adders, each passing its carry left, and you have an $n$-bit <b>ripple-carry adder</b>. The weakness is speed: the last column cannot finish until the carry has rippled through every column before it, so delay grows linearly with width. <b>Carry-lookahead</b> adders compute the carries in parallel with extra logic, giving delay that grows only with $\log n$. Add logic to choose between add, subtract (add the two's complement) and bitwise operations, and you have an <b>ALU</b>, the arithmetic heart of a processor.</p>
<p>Other useful combinational blocks: a <b>multiplexer</b> selects one of several inputs according to a select code; a <b>decoder</b> turns an $n$-bit code into one of $2^n$ output lines (used to pick a memory row); <b>comparators</b> test equality or order.</p>

<h3>4. Memory from feedback</h3>
<p>Everything so far is <b>combinational</b>: outputs depend only on present inputs. To remember, feed outputs back. Two NOR gates, each fed by the other's output, have two stable states: one output high and the other low, or the reverse. A pulse on one input flips it to one state, and it stays there after the pulse ends: an <b>SR latch</b>, one stored bit. Adding gating so that the stored value is captured only at the rising edge of a <b>clock</b> signal gives a <b>D flip-flop</b>: at each clock edge, output Q takes the value of input D and holds it until the next edge. Rows of flip-flops make <b>registers</b>; a register plus an adder that adds 1 makes a <b>counter</b>; flip-flops passing bits along a chain make a <b>shift register</b> (serial to parallel conversion).</p>

<h3>5. Finite state machines</h3>
<p>Combine a register holding the current state with combinational logic that computes the next state from the current state and inputs, and you have a <b>finite state machine</b> (FSM). A traffic light controller, a button debouncer, a serial-protocol receiver and a vending machine are all FSMs: draw the states as circles and the transitions as arrows labelled with the inputs that cause them, then encode each state in $\lceil\log_2 N\rceil$ flip-flops. A processor is, at heart, a very large FSM whose state includes its registers and program counter.</p>

<h3>6. Timing: what sets the clock speed</h3>
<p>Gates take time to respond: each has a <b>propagation delay</b>, picoseconds in modern chips. In a synchronous design, every flip-flop updates at the same clock edge, and the signals must then travel through the logic and arrive at the next flip-flops a little before the next edge (the <b>setup time</b>) and stay put a little after it (the <b>hold time</b>). So the minimum clock period is the flip-flop's own delay plus the slowest logic path plus the setup time. Speeding up a chip means shortening the longest ("critical") path, for example with carry-lookahead or by splitting work into pipeline stages. Signals arriving from outside with no relation to the clock, such as a button press, can violate setup times and leave a flip-flop briefly undecided; a <b>synchroniser</b> (two flip-flops in a row) gives it time to settle. Mechanical buttons also bounce, making and breaking contact for milliseconds, so they are <b>debounced</b> in hardware or software.</p>

<h3>7. The physics: CMOS and power</h3>
<p>Modern logic is <b>CMOS</b>: each gate pairs P-channel transistors (connecting the output to the supply) with N-channel ones (connecting it to ground), arranged so that exactly one path is on in each steady state. Hence almost no current flows except when switching. Each switch charges or discharges the capacitance $C$ of the wires and gates it drives: charging draws energy $CV^2$ from the supply, half of which is stored and half lost as heat in the transistors, and discharging dumps the stored half. So the power is roughly $P=\alpha CV^2f$, with $f$ the clock frequency and $\alpha$ the fraction of nodes switching each cycle. The $V^2$ is why supply voltages fell from 5 V to 1 V or less over the decades. Interfacing parts with different logic voltages needs <b>level shifters</b>.</p>

<h3>8. Where logic lives, and crossing to analog</h3>
<p>Logic can be built from discrete 74-series chips; run as software on a <b>microcontroller</b> (a fixed processor executing instructions one after another); configured into an <b>FPGA</b>, a chip of thousands of small lookup tables and flip-flops whose wiring is set by a hardware description in Verilog or VHDL, giving massive parallelism and exact timing for instruments and signal processing; or fabricated as an <b>ASIC</b> when volumes justify a custom chip. An <b>ADC</b> converts an analog voltage into an $n$-bit number with resolution $V_{ref}/2^n$, and must sample at more than twice the highest frequency present; a <b>DAC</b> converts back. <b>PWM</b> (pulse-width modulation) approximates an analog level by switching fast between 0 and 1, with the average set by the fraction of time on.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: adding 6 and 7 with a ripple adder</b>
<p>$A=0110$, $B=0111$. Work column by column from the right.</p>
<p>Bit 0: $0+1+0$: sum 1, carry 0. Bit 1: $1+1+0$: sum 0, carry 1. Bit 2: $1+1+1$: sum 1, carry 1. Bit 3: $0+0+1$: sum 1, carry 0. Result $1101=13$. Note that bit 3 could not be settled until bit 2's carry was known, which needed bit 1's: the ripple.</p></div>
<div class="ex"><b>Example 2: designing from a truth table</b>
<p>A safety interlock should run a press when at least two of three sensors A, B, C agree. Find simple logic.</p>
<p>Rows with output 1: 011, 101, 110, 111. Sum of products: $\bar ABC+A\bar BC+AB\bar C+ABC$. Since $ABC$ can be combined with each of the others (e.g. $\bar ABC+ABC=BC$), the result simplifies to $AB+BC+AC$: three AND gates and one OR. This is the majority function, used in triple-redundant safety systems.</p></div>
<div class="ex"><b>Example 3: clock speed and power</b>
<p>A path has flip-flop delay 0.5 ns, logic delay 3 ns and setup time 0.5 ns. Maximum clock? If supply voltage drops from 1.2 V to 0.9 V at the same frequency, how does dynamic power change?</p>
<p>Minimum period 4 ns, so 250 MHz. Power scales as $V^2$: $(0.9/1.2)^2=0.56$, a 44% saving (in practice the gates also get slower at lower voltage, which is why chips lower voltage and frequency together).</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Feeding asynchronous inputs straight into synchronous logic</b> without a synchroniser, or reading buttons without debouncing.</li>
<li><b>Forgetting the carry-in</b> when chaining adders.</li>
<li><b>Mixing logic voltages</b> (5 V outputs into a 3.3 V input) without checking the input's tolerance.</li>
<li><b>Ignoring the critical path</b> when raising the clock frequency.</li>
<li><b>Misapplying De Morgan:</b> $\overline{AB}$ is not $\bar A\,\bar B$.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does digital logic not accumulate noise the way analog chains do?</li>
<li>Show how to make OR from NAND gates only.</li>
<li>Why is a half adder an XOR and an AND?</li>
<li>How does feedback let two gates store a bit?</li>
<li>What three delays set the maximum clock frequency?</li>
<li>Why does CMOS power scale with $V^2$?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Use De Morgan to simplify $\overline{\bar A+\bar B}$.</p><details><summary>Show solution</summary><p>$\overline{\bar A+\bar B}=\bar{\bar A}\,\bar{\bar B}=AB$.</p></details></div>
<div class="prob"><p>Add $1011$ and $0101$ in binary. Check in decimal.</p><details><summary>Show solution</summary><p>$1011+0101=10000$: $11+5=16$.</p></details></div>
<div class="prob"><p>How many flip-flops does an FSM with 5 states need? With 17?</p><details><summary>Show solution</summary><p>$\lceil\log_25\rceil=3$; $\lceil\log_217\rceil=5$.</p></details></div>
<div class="prob"><p>A 32-bit ripple adder has 0.1 ns carry delay per bit. Worst-case delay? Why use carry-lookahead?</p><details><summary>Show solution</summary><p>3.2 ns, which alone limits the clock to about 300 MHz. Lookahead makes delay grow with $\log n$, about 5 levels for 32 bits.</p></details></div>
<div class="prob"><p>Resolution of a 12-bit ADC with a 3.3 V reference?</p><details><summary>Show solution</summary><p>$3.3/4096=0.81$ mV per step.</p></details></div>
<div class="prob"><p>A chip draws 2 W at 1 GHz. Estimate dynamic power at 1.5 GHz, same voltage.</p><details><summary>Show solution</summary><p>$P\propto f$: 3 W.</p></details></div>
<div class="prob"><p>Write the sum-of-products expression for XOR from its truth table.</p><details><summary>Show solution</summary><p>Rows with output 1: 01 and 10, so $A\oplus B=\bar AB+A\bar B$.</p></details></div>
<div class="prob"><p>A PWM signal on a 5 V pin is high 30% of the time. Average voltage? What does a motor or LED see?</p><details><summary>Show solution</summary><p>1.5 V. A motor's inductance and inertia (or your eye's slow response to an LED) average the fast pulses, so it behaves almost as if driven at 30% power.</p></details></div>
</div>
''', ['d6-2', 'd1-29'])
