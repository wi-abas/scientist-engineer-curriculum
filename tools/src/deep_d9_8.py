L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-8', 'Core', r'''
<p>The motor inside a cordless drill spins at about 20,000 rpm but can only produce a small twist, a fraction of a newton-metre. Yet the chuck turns slowly and drives a screw into oak with enough torque to sprain your wrist. Nothing magic happened in between: a small gearbox traded speed for torque, bearings let the shafts turn with little friction, and a clutch slips when the screw bottoms out. <b>Machine elements</b> are these standard building blocks (shafts, bearings, gears, belts, screws, fasteners, springs), and <b>mechanisms</b> combine them to turn one motion into another. Knowing why each one works lets you design reliable machines from proven parts.</p>

<h2>Core ideas</h2>
<p>Almost every machine element exists to transmit or convert power while controlling where it goes, so the central quantity is mechanical power. The figure shows the common elements from which mechanisms are built.</p>

<h3>1. Power, torque and speed</h3>
<p>For a rotating shaft, power is torque times angular speed: $P=T\omega$, with $\omega$ in rad/s ($\omega=2\pi n/60$ for $n$ in rpm). A given power can be delivered as high speed with low torque or low speed with high torque. A transmission cannot create power; at best it passes it on, and a real one loses a few percent as heat. So if speed goes down by a factor, torque goes up by the same factor, minus losses: $T_{out}=\eta\,r\,T_{in}$, $\omega_{out}=\omega_{in}/r$.</p>

<h3>2. Gears: why the ratio is the tooth count</h3>
<p>Two meshing gears must have the same speed at the point where their teeth touch, otherwise the teeth would slide through each other. Tooth speed is $\omega R$, so $\omega_1R_1=\omega_2R_2$. Teeth must be the same size to mesh, so the number of teeth is proportional to radius, and the ratio is $r=\frac{\omega_1}{\omega_2}=\frac{N_2}{N_1}$. The <b>involute</b> tooth shape (the curve traced by unwinding a string from a circle) keeps that ratio exactly constant as the teeth roll through contact, so the output does not jerk. Variants: <b>helical</b> gears engage gradually and run quieter; <b>bevel</b> gears turn the drive through an angle; <b>worm</b> gears give ratios of 20–100 in one stage and are often self-locking (the load cannot drive them backwards); <b>planetary</b> sets share load between several planet gears for compact high ratios. Stages multiply: two 5:1 stages give 25:1.</p>

<h3>3. Shafts and bearings</h3>
<p>A shaft carries torque (torsion) and usually bending from gear and belt forces too; because it rotates, each point on its surface goes from tension to compression every revolution, so shafts are sized for fatigue. Long, thin shafts also have a <b>critical speed</b> where they whirl at their natural frequency. <b>Bearings</b> support the shaft. Rolling-element bearings (balls or rollers) replace sliding with rolling and have very low friction. They eventually fail by surface fatigue of the races, and their rated life is</p>
$$L_{10}=\left(\frac{C}{P}\right)^3\ \text{million revolutions (ball bearings)},$$
<p>where $C$ is the catalogue dynamic load rating and $P$ the actual load; $L_{10}$ is the life that 90% of bearings exceed. The cube is the important part: doubling the load cuts life eightfold, because contact stresses rise with load and fatigue life falls steeply with stress. Plain (journal) bearings instead float the shaft on a thin film of oil dragged in by its rotation; they are quiet and carry huge loads, as in car engines.</p>

<h3>4. Screws: rotation into force</h3>
<p>A lead screw or ball screw advances its nut by one <b>lead</b> $\ell$ per revolution. Energy balance gives the force: one turn puts in $2\pi T$ of work and pushes the nut a distance $\ell$ against force $F$, so $F=\frac{2\pi\eta T}{\ell}$. A 5 mm lead turns a small torque into a large force, which is how a hand vice clamps so hard. Plain lead screws have efficiencies of 30–50% (much sliding friction) and often cannot be back-driven; ball screws roll on balls, reach 90%, and are used in precise machine tools.</p>

<h3>5. Fasteners and springs</h3>
<p>A bolt is tightened to a <b>preload</b> of typically 70–90% of its proof load. Why so tight? The clamped parts are compressed, and an external load pulling the joint apart mostly just reduces that compression; the bolt itself sees only a small fraction of the extra load. So the bolt's stress barely cycles, which protects it from fatigue, and the joint never separates. A loose bolt sees the full load fluctuation and soon breaks. Springs store energy on purpose. A helical coil spring of wire diameter $d$, coil diameter $D$ and $n$ active turns has $k=\frac{Gd^4}{8D^3n}$: the wire is twisted in torsion, hence the shear modulus $G$ and the strong dependence on $d$. <b>Flexures</b> (thin bending strips) act as frictionless, backlash-free hinges in precision instruments.</p>

<h3>6. Mechanisms and degrees of freedom</h3>
<p>A mechanism is a set of rigid links joined so that they move in a controlled way. How many inputs does it need? Each free link in a plane has 3 degrees of freedom (two translations and a rotation). A pin or sliding joint removes 2 of them; a joint that allows both rolling and sliding removes 1. Counting gives <b>Grübler's formula</b>: $F=3(n-1)-2j_1-j_2$, with $n$ links including the fixed ground. The <b>four-bar linkage</b> (four links, four pins) has $F=3\times3-2\times4=1$: one motor drives the whole thing, which is why it appears in windscreen wipers, bicycle suspensions and knee prostheses. Grashof's condition says whether a link can rotate fully: the shortest plus the longest link must be no more than the sum of the other two. Other classics: the slider–crank (engines and pumps), cams (a shaped disc that programs a follower's motion), ratchets and Geneva drives (intermittent motion).</p>
<!--fig-->

<h3>7. Precision</h3>
<p>Real elements have <b>backlash</b> (play between gear teeth or in a screw nut), compliance, friction with stick–slip, and thermal growth. A robot arm with 0.1° of backlash at the shoulder misplaces its tool by 1.7 mm at 1 m reach. Remedies: preloaded bearings and nuts, anti-backlash gears, harmonic (strain-wave) drives with zero backlash and ratios of 100:1 (standard in robot joints), and exact-constraint design that fixes each degree of freedom once and only once.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: through a gearbox</b>
<p>A motor gives 2 N·m at 3000 rpm into a 10:1 gearbox that is 90% efficient. Output torque, speed and power?</p>
<p>Speed $3000/10=300$ rpm; torque $2\times10\times0.9=18$ N·m. Input power $2\times314=628$ W ($\omega=2\pi\times3000/60=314$ rad/s); output $18\times31.4=565$ W. The missing 63 W heats the gearbox.</p></div>
<div class="ex"><b>Example 2: a ball screw axis</b>
<p>A stepper gives 1 N·m to a ball screw with 5 mm lead and 90% efficiency. Thrust? Speed at 600 rpm?</p>
<p>$F=\frac{2\pi\times0.9\times1}{0.005}=1130$ N, enough to lift about 115 kg. Speed $600\times5=3000$ mm/min $=50$ mm/s.</p></div>
<div class="ex"><b>Example 3: bearing life</b>
<p>A ball bearing with $C=10$ kN carries 1 kN at 1500 rpm. $L_{10}$ in hours? And at 2 kN?</p>
<p>$(10/1)^3=1000$ million revolutions; at 1500 rpm that is $10^9/(1500\times60)=11{,}100$ hours. At 2 kN: $5^3=125$ million revolutions, about 1390 hours, eight times less.</p></div>
<!--fig-->

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Thinking a gearbox adds power.</b> It trades speed for torque and always loses some.</li>
<li><b>Forgetting rpm-to-rad/s conversion</b> in $P=T\omega$.</li>
<li><b>Under-tightening bolts,</b> which exposes them to the full fluctuating load and fatigue.</li>
<li><b>Ignoring backlash and compliance</b> in positioning systems; they set the achievable precision.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is a gear ratio equal to the ratio of tooth counts?</li>
<li>Why does bearing life fall with the cube of load?</li>
<li>Why does preload protect a bolt from fatigue?</li>
<li>Why does a four-bar linkage need exactly one input?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A motor gives 0.5 N·m at 6000 rpm into a 3:1 then a 4:1 gear stage, each 95% efficient. Output torque and speed?</p><details><summary>Show solution</summary><p>Ratio 12, efficiency $0.95^2=0.9025$: $0.5\times12\times0.9025=5.4$ N·m at 500 rpm.</p></details></div>
<div class="prob"><p>A ball bearing with $C=10$ kN carries $P=1$ kN. $L_{10}$ life in millions of revolutions?</p><details><summary>Show solution</summary><p>$10^3=1000$ million revolutions.</p></details></div>
<div class="prob"><p>Degrees of freedom of a four-bar linkage (4 links including ground, 4 pin joints)? Of a five-bar with 5 pins?</p><details><summary>Show solution</summary><p>Four-bar: $3(3)-2(4)=1$. Five-bar: $3(4)-2(5)=2$, needing two motors.</p></details></div>
<div class="prob"><p>A lead screw with 2 mm lead and 40% efficiency is turned with 0.3 N·m. Clamping force?</p><details><summary>Show solution</summary><p>$F=2\pi\times0.4\times0.3/0.002=377$ N.</p></details></div>
<div class="prob"><p>A coil spring's wire diameter is increased by 20%, everything else equal. Change in stiffness?</p><details><summary>Show solution</summary><p>$k\propto d^4$: $1.2^4=2.07$, about twice as stiff.</p></details></div>
<div class="prob"><p>A robot joint has 0.05° backlash. Position error at 0.8 m reach?</p><details><summary>Show solution</summary><p>$0.8\times0.05\times\pi/180=0.0007$ m $=0.7$ mm.</p></details></div>
<div class="prob"><p>A pump needs 3 kW at 1450 rpm. What torque must its shaft carry?</p><details><summary>Show solution</summary><p>$\omega=152$ rad/s; $T=3000/152=19.8$ N·m.</p></details></div>
</div>
''', ['d9-6'])
