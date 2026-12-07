L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-15', 'Core', r'''
<p>In 1820 Hans Christian Ørsted, during a lecture, noticed that a compass needle twitched whenever he switched on a current in a nearby wire. Electricity and magnetism, until then thought unrelated, were linked. Eleven years later Michael Faraday found the reverse: moving a magnet near a coil of wire made a current flow, though a magnet sitting still did nothing. Those two discoveries are behind almost every machine that turns electricity into motion or motion into electricity. Every motor, generator and transformer, every power station, induction hob, MRI scanner, wireless phone charger and electric guitar pickup works on three facts. Moving charges create magnetic fields; magnetic fields push sideways on moving charges; and a changing magnetic field creates an electric field. This lesson explains all three and why they work the way they do.</p>

<h2>Core ideas</h2>

<h3>1. The magnetic force on a moving charge</h3>
<p>A magnetic field $\mathbf B$ (measured in tesla) exerts no force on a charge at rest. On a moving charge it exerts the <b>magnetic force</b> $\mathbf F=q\mathbf v\times\mathbf B$, perpendicular to both the velocity and the field. The cross product makes it unlike any force so far: it is always sideways to the motion, so it does no work. It changes the direction of motion but never the speed. The figure below shows where the lesson is heading: the chain from a moving magnet to a changing flux to an induced voltage and current, which makes every generator work.</p>

<h3>2. Circling in a uniform field</h3>
<p>A charge moving perpendicular to a uniform field feels a constant-size force always at right angles to its velocity: exactly what's needed for circular motion. Setting the magnetic force equal to the centripetal force, $qvB=\frac{mv^2}r$, gives the radius and the angular frequency:</p>
$$r=\frac{mv}{qB},\qquad\omega=\frac{qB}m.$$
<p>Faster or heavier particles curve less; stronger fields curve them more. Remarkably, the <b>cyclotron frequency</b> $\omega$ doesn't depend on speed: faster particles circle in bigger loops but take the same time. Applications: a <b>mass spectrometer</b> sends ions through a field and sorts them by $\frac mq$ from the curvature of their paths, identifying molecules and isotopes; particle detectors measure momentum from track curvature; cyclotrons accelerate protons for cancer therapy; and the Earth's field traps charged particles from the Sun, which spiral down near the poles to make the aurora.</p>

<h3>3. Forces on wires and the electric motor</h3>
<p>A current is many moving charges, so a wire carrying current $I$ in a field feels a force $\mathbf F=I\mathbf L\times\mathbf B$, with $\mathbf L$ along the wire. Now take a rectangular loop of wire in a field. The two sides carrying current in opposite directions are pushed in opposite directions, which makes a twist: a torque $\tau=\mu B\sin\theta$, where the <b>magnetic moment</b> $\mu=IA$ (current × loop area). The loop turns to line up with the field. A <b>motor</b> keeps it turning by reversing the current every half turn (with a commutator or electronics), so the torque always pushes the same way round.</p>

<h3>4. Currents make magnetic fields</h3>
<p>Ørsted's discovery: a current creates a magnetic field circling around it. The neatest way to calculate it, when there is symmetry, is <b>Ampère's law</b>: add up $\mathbf B$ along any closed loop, and you get $\mu_0$ times the current passing through the loop, $\oint\mathbf B\cdot d\mathbf l=\mu_0I_{\text{enc}}$. (Compare Gauss's law, which counted charge inside a surface.) Two results:</p>
<ul>
<li><b>A long straight wire:</b> by symmetry $B$ is the same all round a circle of radius $r$, so $B\cdot2\pi r=\mu_0I$ and $B=\frac{\mu_0I}{2\pi r}$, circling the wire (right-hand rule: thumb along the current, fingers curl with the field).</li>
<li><b>A solenoid</b> (a long coil with $n$ turns per metre): inside, the fields of all the turns add up to a strong, uniform field $B=\mu_0nI$; outside, they nearly cancel. MRI scanners use superconducting solenoids carrying hundreds of amps to make fields of 1.5 to 7 T, about 100,000 times Earth's field.</li>
</ul>
<p><b>No magnetic monopoles.</b> Cut a bar magnet in half and you get two smaller magnets, each with a north and a south pole. Magnetic field lines never start or end; they always close on themselves: $\nabla\cdot\mathbf B=0$. Permanent magnets get their magnetism from the spins of electrons, tiny current loops, lined up together in ferromagnetic materials such as iron or neodymium alloys.</p>

<h3>5. Faraday's law: changing flux makes a voltage</h3>
<p>The <b>magnetic flux</b> through a loop measures how much field passes through it: $\Phi_B=BA\cos\theta$ for a uniform field (field × area × how squarely it faces the field). Faraday found that a voltage (an <b>EMF</b>) appears around the loop whenever the flux changes, in proportion to how fast it changes:</p>
$$\mathcal E=-N\frac{d\Phi_B}{dt}$$
<p>for a coil of $N$ turns. A steady magnet does nothing; only change counts. And there are several ways to change the flux: move a magnet in or out, rotate a coil in a field, change the current in a nearby coil, or change the loop's area. In the moving-conductor cases, it's just the magnetic force $q\mathbf v\times\mathbf B$ pushing the charges along the wire. When the field itself changes with nothing moving, something new happens: the changing magnetic field creates a circulating <em>electric</em> field. That second effect is one of Maxwell's equations, and it is half of what makes light possible.</p>

<h3>6. Lenz's law: why the minus sign</h3>
<p>The minus sign says the induced current flows in the direction that <b>opposes the change</b> that caused it. Push a north pole into a coil, and the induced current makes the coil's near end a north pole, pushing back. Pull it out, and the coil becomes a south pole, pulling back. This is energy conservation: if the induced current helped the change, the magnet would be pulled in faster, inducing more current, accelerating forever from nothing. Instead you must do work to push the magnet, and that work becomes the electrical energy. A copper tube makes a falling magnet drift down slowly; eddy currents in the spinning disc of a train's brake or a roller coaster's track slow it with no contact at all.</p>

<h3>7. Generators, transformers and inductance</h3>
<p>A <b>generator</b> is a motor run backwards: rotate a coil of $N$ turns and area $A$ at angular speed $\omega$ in a field $B$, and its flux $NBA\cos\omega t$ changes sinusoidally, inducing an alternating EMF of peak $NBA\omega$. Nearly all the world's electricity is made this way, with the coil turned by steam, water or wind.</p>
<p>A <b>transformer</b> has two coils wound on one iron core. An alternating current in the primary makes a changing flux that passes through both. Each turn of either coil gets the same EMF, so the voltages are in the ratio of the turns: $\frac{V_s}{V_p}=\frac{N_s}{N_p}$. Transformers step voltage up to hundreds of kilovolts for efficient transmission and back down for homes. They only work with AC, the main reason AC won over DC for power grids.</p>
<p>A coil also opposes changes in <em>its own</em> current: <b>self-inductance</b>, $\mathcal E=-L\frac{dI}{dt}$. It stores energy $\frac12LI^2$ in its magnetic field. Switch off the current suddenly and $\frac{dI}{dt}$ is huge, producing a voltage spike that can destroy electronics, which is why relay and motor circuits include a "flyback" diode. The same spike, deliberately used, fires a car's spark plugs.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a generator</b><p>A 100-turn coil of area 0.01 m² rotates at 50 Hz in a 0.2 T field. Find the peak EMF.</p>
<p>$\omega=2\pi\times50=314$ rad/s. $\mathcal E_{\max}=NBA\omega=100\times0.2\times0.01\times314=62.8$ V. Spinning faster, using more turns or a stronger field raises it in proportion.</p></div>

<div class="ex"><b>Example 2: a proton in a field</b><p>A proton moves at $10^6$ m/s perpendicular to a 0.5 T field. Find the radius of its path and how long one circle takes.</p>
<p>$r=\frac{mv}{qB}=\frac{1.67\times10^{-27}\times10^6}{1.6\times10^{-19}\times0.5}=2.1$ cm. Period $\frac{2\pi m}{qB}=1.3\times10^{-7}$ s, independent of speed.</p></div>

<div class="ex"><b>Example 3: Lenz's law</b><p>A magnet is pushed north pole first into a coil. Which way does the induced current flow, seen from the magnet?</p>
<p>The coil opposes the approach by making a north pole facing the magnet. Seen from the magnet, a current circulating anticlockwise makes a north pole facing you (right-hand rule). So the current flows anticlockwise as seen from the magnet.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking a magnetic field can speed up a charge.</b> The magnetic force is perpendicular to velocity; it only turns it.</p>
<p><b>Expecting a steady field to induce a current.</b> Only changing flux does.</p>
<p><b>Getting the cross product direction wrong</b>, and forgetting it reverses for negative charges such as electrons.</p>
<p><b>Using transformers with DC.</b> A steady current makes no changing flux and no output.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a magnetic force never change a particle's speed?</li>
<li>Why is the cyclotron frequency independent of speed?</li>
<li>Explain Lenz's law as a consequence of energy conservation.</li>
<li>Why do a transformer's voltages follow the ratio of turns?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A proton moves at $10^6$ m/s perpendicular to a 0.5 T field. Radius of its path?</p><details><summary>Show solution</summary><p>2.1 cm.</p></details></div>
<div class="prob"><p>What is the field 5 cm from a wire carrying 10 A?</p><details><summary>Show solution</summary><p>$\frac{4\pi\times10^{-7}\times10}{2\pi\times0.05}=40$ µT, comparable to Earth's field.</p></details></div>
<div class="prob"><p>A transformer steps 230 V down to 12 V. With 1000 primary turns, how many secondary turns?</p><details><summary>Show solution</summary><p>$1000\times\frac{12}{230}\approx52$.</p></details></div>
<div class="prob"><p>A magnet is pushed north pole first into a coil. Which way does the induced current flow, viewed from the magnet?</p><details><summary>Show solution</summary><p>Anticlockwise, making a north pole that repels the magnet.</p></details></div>
<div class="prob"><p>What is the field inside a solenoid 0.5 m long with 1000 turns carrying 2 A?</p><details><summary>Show solution</summary><p>$n=2000$ per m; $B=4\pi\times10^{-7}\times2000\times2=5.0$ mT.</p></details></div>
<div class="prob"><p>A 20 cm wire carries 5 A perpendicular to a 0.3 T field. Find the force on it.</p><details><summary>Show solution</summary><p>$F=ILB=5\times0.2\times0.3=0.3$ N.</p></details></div>
<div class="prob"><p>The field through a 50-turn coil of area 4 cm² drops from 0.6 T to 0 in 0.02 s. What average EMF is induced?</p><details><summary>Show solution</summary><p>$\Delta\Phi=0.6\times4\times10^{-4}=2.4\times10^{-4}$ Wb. $\mathcal E=\frac{50\times2.4\times10^{-4}}{0.02}=0.6$ V.</p></details></div>
<div class="prob"><p>An inductor of 0.5 H carries 2 A. How much energy does it store? If the current is cut to zero in 1 ms, what is the average EMF?</p><details><summary>Show solution</summary><p>$\frac12LI^2=1$ J. $\mathcal E=L\frac{\Delta I}{\Delta t}=0.5\times\frac2{0.001}=1000$ V.</p></details></div>
</div>
''', ['d2-13', 'd2-14'])
