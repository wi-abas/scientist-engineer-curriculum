L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-4', 'Foundation', r'''
<p>A roller coaster car is released from rest at the top of a 40 m hill. The track then twists through loops, dips and banked curves. How fast is it going at a point 15 m above the ground? With forces, you'd need the angle of the track at every point, and the normal force changing all the time: hopeless. Yet the answer takes one line, and doesn't depend on the shape of the track at all: 22 m/s. The trick is <b>energy</b>, a quantity that changes form but is never created or destroyed. Tracking energy instead of forces often solves problems far faster, and energy is also what connects mechanics to heat, chemistry, electricity and biology: the same joules flow from sunlight to sugar to muscle to motion.</p>

<h2>Core ideas</h2>

<h3>1. Work: how forces transfer energy</h3>
<p>A force does <b>work</b> on an object when it pushes it some distance in the direction of the force. For a constant force and a straight displacement, $W=\mathbf F\cdot\mathbf d=Fd\cos\theta$, measured in joules (1 J = 1 N·m).</p>
<p> Only the component of the force along the motion counts. Carrying a box horizontally at steady speed does no work on the box (your upward force is perpendicular to the motion). A force against the motion, like friction, does negative work, taking energy away. When the force varies, add up the work over small steps: $W=\int\mathbf F\cdot d\mathbf r$.</p>

<h3>2. Kinetic energy: where the $\frac12mv^2$ comes from</h3>
<p>Push an object of mass $m$, from rest, with a steady net force $F$ over a distance $d$. The work done is $Fd$. The object accelerates at $a=\frac Fm$, and from $v^2=2ad$, its final speed satisfies $d=\frac{v^2}{2a}$. So</p>
$$W=Fd=ma\cdot\frac{v^2}{2a}=\tfrac12mv^2.$$
<p>The work done has turned into something the moving object carries: its <b>kinetic energy</b>, $KE=\frac12mv^2$. In general (any force, any path) the <b>work–energy theorem</b> says the net work done on an object equals its change in kinetic energy: $W_{\text{net}}=\Delta KE$.</p>
<p>The square matters. Doubling speed quadruples kinetic energy. Since brakes remove energy at a roughly fixed rate per metre (friction force × distance), stopping distance also quadruples. A car at 60 km/h needs four times the braking distance of one at 30 km/h, and hits something with four times the energy.</p>

<h3>3. Potential energy: stored work</h3>
<p>Lift a box of mass $m$ up a height $h$. You do work $mgh$ against gravity. That energy isn't lost: let go, and gravity does exactly $mgh$ of work on the box as it falls back, giving it kinetic energy. The energy was stored in the position, as <b>potential energy</b>. This works because gravity is a <b>conservative force</b>: the work it does depends only on the start and end points, not the route. (Carry the box up a staircase or a ramp: the same $mgh$.) For such forces we can define a potential energy $U$ such that the force is minus its slope:</p>
$$F=-\frac{dU}{dx}.$$
<ul>
<li>Gravity near Earth's surface: $U=mgh$. Over large distances: $U=-\frac{GMm}r$ (zero at infinity, negative when bound).</li>
<li>A spring stretched by $x$: $U=\frac12kx^2$ (the work $\int kx\,dx$ to stretch it).</li>
</ul>
<p>Friction is <em>not</em> conservative: a longer route costs more work, and that energy doesn't come back. So there is no "friction potential energy".</p>

<h3>4. Reading potential energy curves</h3>
<p>Since $F=-\frac{dU}{dx}$, the force always points <b>downhill</b> on a graph of $U(x)$. A ball rolling in a valley is a perfect picture. At a <b>minimum</b> of $U$ the force is zero and any small displacement creates a force pushing back: a <b>stable equilibrium</b>. At a <b>maximum</b>, the force is zero but small displacements are pushed further away: <b>unstable</b>. If the total energy is $E$, the object can only be where $U\le E$ (kinetic energy can't be negative), so it bounces between <b>turning points</b> where $U=E$. This one picture explains why molecules have a definite bond length (the minimum of the bond's energy curve), why a pendulum swings between fixed heights, and why a planet with too little energy can't escape the Sun.</p>
<!--fig-->

<h3>5. Conservation of energy</h3>
<p>If only conservative forces do work, every joule of kinetic energy gained is a joule of potential energy lost:</p>
$$KE+U=\text{constant}.$$
<p>The swinging pendulum shows this: at the top all potential, at the bottom all kinetic, the total unchanged. The roller coaster: $mg(40)=mg(15)+\frac12mv^2$, so $v=\sqrt{2g(25)}=22.1$ m/s, whatever the track does in between (the normal force does no work, being perpendicular to the motion).</p>
<p>When friction or drag act, mechanical energy ($KE+U$) decreases, but the energy hasn't vanished: it has become heat (random motion of molecules), sound and deformation. Counting every form, <b>total energy is always conserved</b>. No exception has ever been found. The deep reason, found by Emmy Noether in 1918: energy conservation follows from the laws of physics being the same at all times.</p>

<h3>6. Power and efficiency</h3>
<p><b>Power</b> is the rate of doing work, $P=\frac{dW}{dt}$, in watts (1 W = 1 J/s). For a force pushing something at velocity $v$: $P=Fv$. That's why a car's top speed is set by its engine power: at high speed, drag force grows like $v^2$, so the power needed grows like $v^3$. To go 10% faster at top speed needs about 33% more power.</p>
<p><b>Efficiency</b> is useful output divided by input. A human at rest uses about 100 W; a trained cyclist can sustain 300–400 W; a car engine delivers around 100 kW. A typical petrol engine turns only 25–35% of the fuel's chemical energy into motion; the rest leaves as heat (thermodynamics explains why this limit is fundamental, not just poor design). An electric motor manages over 90%.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the roller coaster</b><p>A car starts from rest 40 m high. How fast is it at a point 15 m high (no friction)? And if friction removes 20% of the energy drop?</p>
<p>No friction: $\frac12v^2=g(40-15)$, so $v=\sqrt{2\times9.81\times25}=22.1$ m/s. With 20% lost to heat: $\frac12v^2=0.8\times g\times25$, $v=19.8$ m/s.</p></div>

<div class="ex"><b>Example 2: a spring launcher</b><p>A spring with $k=500$ N/m is compressed 0.1 m and launches a 0.2 kg ball straight up. How fast does it leave, and how high does it go?</p>
<p>Stored energy $\frac12(500)(0.1)^2=2.5$ J. All becomes kinetic: $\frac12(0.2)v^2=2.5$, $v=5$ m/s. Then all becomes potential: $0.2\times9.81\times h=2.5$, $h=1.27$ m (ignoring the small rise during launch).</p></div>

<div class="ex"><b>Example 3: a double well</b><p>A particle moves in $U(x)=x^4-2x^2$. Find and classify its equilibria.</p>
<p>$U'(x)=4x^3-4x=4x(x^2-1)=0$ at $x=0$ and $x=\pm1$. $U''(x)=12x^2-4$: at $x=0$ it is $-4$ (a hilltop, unstable); at $x=\pm1$ it is $+8$ (valleys, stable). With total energy below $U(0)=0$, the particle is trapped in one valley; above it, it rolls over between both. This double-well shape models molecules that can switch between two forms, and switchable memory elements.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Counting the normal force's work.</b> It is perpendicular to the motion and does no work on a fixed surface.</p>
<p><b>Using energy conservation across a collision.</b> Kinetic energy is often lost to heat in collisions (next lesson); use momentum there.</p>
<p><b>Forgetting that $U$ needs a reference.</b> Only changes in potential energy matter; choose the zero level once and stick to it.</p>
<p><b>Confusing energy and power.</b> A kilowatt-hour is energy (power × time), not power.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Derive $KE=\frac12mv^2$ from $W=Fd$ and the kinematics of constant acceleration.</li>
<li>What makes a force "conservative", and why does that allow a potential energy?</li>
<li>How do you read stable and unstable equilibria from a $U(x)$ graph?</li>
<li>Why does the roller coaster answer not depend on the track's shape?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A spring ($k=500$ N/m) compressed 0.1 m launches a 0.2 kg ball horizontally. Launch speed?</p><details><summary>Show solution</summary><p>$\frac12(500)(0.01)=2.5$ J $=\frac12(0.2)v^2$, so $v=5$ m/s.</p></details></div>
<div class="prob"><p>How much work is needed to lift a 20 kg box 1.5 m? What average power if it takes 3 s?</p><details><summary>Show solution</summary><p>$W=mgh=294$ J; $P=\frac{294}3=98$ W.</p></details></div>
<div class="prob"><p>A 1000 kg car at 30 m/s skids to a stop. Where does its kinetic energy go, and how much is there?</p><details><summary>Show solution</summary><p>$\frac12(1000)(900)=450$ kJ, into heat in the tyres, road and brakes, plus a little sound.</p></details></div>
<div class="prob"><p>$U(x)=x^4-2x^2$. Find the equilibria and classify them.</p><details><summary>Show solution</summary><p>$x=0$ unstable ($U''=-4$); $x=\pm1$ stable ($U''=8$). A double well.</p></details></div>
<div class="prob"><p>A pendulum bob is released from 0.5 m above its lowest point. What is its speed at the bottom?</p><details><summary>Show solution</summary><p>$v=\sqrt{2gh}=\sqrt{9.81}=3.13$ m/s, independent of mass and string length.</p></details></div>
<div class="prob"><p>A 70 kg climber ascends 1000 m in 2 hours. What is their average useful power? If muscles are 25% efficient, how much food energy is used?</p><details><summary>Show solution</summary><p>$mgh=70\times9.81\times1000=687$ kJ; over 7200 s that is 95 W. Food energy $\frac{687}{0.25}=2.75$ MJ, about 660 kcal.</p></details></div>
<div class="prob"><p>A car's braking distance from 50 km/h is 14 m. Estimate it from 100 km/h.</p><details><summary>Show solution</summary><p>Kinetic energy, and so braking distance, scales as $v^2$: $4\times14=56$ m.</p></details></div>
<div class="prob"><p>A cyclist at 10 m/s needs 150 W to overcome drag. Roughly what power is needed at 15 m/s?</p><details><summary>Show solution</summary><p>Drag power scales as $v^3$: $150\times1.5^3\approx506$ W.</p></details></div>
</div>
''', ['d2-3', 'd1-12'])
