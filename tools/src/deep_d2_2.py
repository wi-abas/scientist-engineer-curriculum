L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-2', 'Foundation', r'''
<p>Hold a bullet in one hand and a gun pointing perfectly level in the other, at the same height. Fire the gun and drop the bullet at the same instant. Ignoring air, which hits the ground first? They land together. The fired bullet travels hundreds of metres sideways, but its sideways motion has no effect at all on how fast it falls. That surprising fact, that horizontal and vertical motion are independent, is the key to everything from a football's flight to a space probe's trajectory. This lesson is about <b>kinematics</b>: describing motion precisely, with position, velocity and acceleration, without yet asking what causes it. It is the language in which the rest of physics is written, and it is what a robot's motion planner, a game's physics engine and a ballistics computer actually calculate.</p>

<h2>Core ideas</h2>

<h3>1. Vectors: quantities with a direction</h3>
<p>"The car moved 5 km" is incomplete: 5 km which way? <b>Displacement</b>, <b>velocity</b>, <b>acceleration</b> and <b>force</b> all have a size and a direction, so they are vectors. Distance, speed, mass, time and energy have only a size: they are scalars. Vectors add tip to tail: walk 3 km east then 4 km north and you end up 5 km from the start, not 7.</p>
<p>The practical method is <b>components</b>. A vector of length $A$ at angle $\theta$ above the $x$-axis has components $A_x=A\cos\theta$ and $A_y=A\sin\theta$ (the shadows it casts on each axis). To add vectors, add their $x$ parts and $y$ parts separately. To get back a length and direction, use Pythagoras, $A=\sqrt{A_x^2+A_y^2}$, and $\theta=\arctan\frac{A_y}{A_x}$ (checking the quadrant). Components work because the $x$ and $y$ directions are perpendicular: a change in one doesn't affect the other. That same fact is the reason for the bullet puzzle.</p>

<h3>2. Velocity and acceleration are rates of change</h3>
<p>Position $\mathbf r(t)$ tells you where something is at each time. <b>Velocity</b> is how fast position changes, and <b>acceleration</b> is how fast velocity changes:</p>
$$\mathbf v=\frac{d\mathbf r}{dt},\qquad\mathbf a=\frac{d\mathbf v}{dt}=\frac{d^2\mathbf r}{dt^2}.$$
<p>Velocity is a vector, so changing direction at constant speed is still acceleration. Running backwards, integrate: the displacement is the area under the velocity–time graph, and the change in velocity is the area under the acceleration–time graph. On a velocity–time graph, the slope is the acceleration and the area is the distance travelled, so you can read a journey straight off one graph.</p>

<h3>3. Constant acceleration: where the equations come from</h3>
<p>When acceleration $a$ is constant, two integrations give everything. Start with velocity $u$ at $t=0$. Velocity increases steadily: $v=u+at$. Displacement is the area under that straight-line velocity graph, a rectangle $ut$ plus a triangle $\frac12(at)t$:</p>
$$s=ut+\tfrac12at^2.$$
<p>Since velocity changes linearly, the average velocity is just the average of start and end: $s=\frac12(u+v)t$. Eliminating $t$ between the first two gives a relation with no time in it: $v^2=u^2+2as$. These four "suvat" equations (for $s,u,v,a,t$) solve every constant-acceleration problem: pick the one containing the three quantities you know and the one you want. Near Earth's surface, ignoring air, falling objects have constant acceleration $g\approx9.81$ m/s² downward, whatever their mass.</p>
<!--fig-->

<h3>4. Projectiles: two independent motions</h3>
<p>Once thrown, a projectile (ignoring air) feels only gravity, which pulls straight down. So the horizontal velocity never changes, and the vertical motion is free fall. Treat them separately and connect them through the shared time:</p>
<ul>
<li>horizontally: $x=v_0\cos\theta\cdot t$ (constant speed);</li>
<li>vertically: $y=v_0\sin\theta\cdot t-\frac12gt^2$ (constant acceleration).</li>
</ul>
<p>That explains the bullet: both bullets have the same vertical motion (starting with zero vertical velocity, falling at $g$), so they land together. Eliminating $t$ shows the path is a parabola. On level ground the flight time is $\frac{2v_0\sin\theta}g$ (up and back down), and the range is horizontal speed × time:</p>
$$R=v_0\cos\theta\cdot\frac{2v_0\sin\theta}g=\frac{v_0^2\sin2\theta}g,$$
<p>using $2\sin\theta\cos\theta=\sin2\theta$. That is largest when $\sin2\theta=1$, at $45^\circ$, and complementary angles (say $30^\circ$ and $60^\circ$) give the same range: one high and slow, one low and fast.</p>
<p>Real projectiles feel <b>air drag</b>, which at everyday speeds grows like $v^2$ and points against the velocity. That couples the two directions (the drag depends on total speed), so there is no neat formula: you step the motion forward numerically, as below. Drag shortens the range a lot, makes the path steeper on the way down, and moves the best launch angle below $45^\circ$.</p>
<div class="viz" data-viz="projectile"></div>

<h3>5. Circular motion: accelerating without speeding up</h3>
<p>A car going round a roundabout at a steady 30 km/h is accelerating, because its velocity changes direction. Which way? Compare the velocity vectors a moment apart: the change between them points toward the centre of the circle. Its size is</p>
$$a_c=\frac{v^2}r=\omega^2r,$$
<p>where $\omega=\frac vr$ is the angular speed in radians per second. <b>Why $v^2$:</b> doubling the speed means the velocity vector turns twice as fast <em>and</em> is twice as long, so its change per second is four times bigger. That is why a curve that is comfortable at 50 km/h is frightening at 100 km/h: four times the sideways acceleration. Something must supply the inward force (friction for a car, tension for a ball on a string, gravity for a satellite). Without it, the object carries on in a straight line, along the tangent.</p>

<h3>6. Relative motion</h3>
<p>Velocities depend on who is watching. If a boat moves at $\mathbf v_{\text{boat/water}}$ relative to the water, and the water moves at $\mathbf v_{\text{water/ground}}$, then relative to the ground</p>
$$\mathbf v_{\text{boat/ground}}=\mathbf v_{\text{boat/water}}+\mathbf v_{\text{water/ground}}.$$
<p>Aircraft navigation in a crosswind works the same way. The rule is excellent at everyday speeds; near the speed of light it fails, which is what special relativity fixes.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a football kick</b><p>A ball is kicked at 20 m/s, $30^\circ$ above horizontal, from flat ground. Find the flight time, range and maximum height.</p>
<p>Components: $v_x=20\cos30^\circ=17.3$ m/s, $v_y=20\sin30^\circ=10$ m/s. Vertically, it rises until $v_y=0$: $t_{\text{up}}=\frac{10}{9.81}=1.02$ s, so total flight time $2.04$ s. Range $=17.3\times2.04=35.3$ m. Maximum height from $v^2=u^2+2as$: $0=10^2-2(9.81)h$, so $h=5.1$ m.</p></div>
<!--fig-->

<div class="ex"><b>Example 2: reading motion from a position formula</b><p>An object's position is $x(t)=t^3-6t^2+9t$ (metres, seconds). When is it at rest, and what is its acceleration then?</p>
<p>$v=\frac{dx}{dt}=3t^2-12t+9=3(t-1)(t-3)$, zero at $t=1$ s and $t=3$ s. $a=\frac{dv}{dt}=6t-12$: $-6$ m/s² at $t=1$ (it stops and turns back) and $+6$ m/s² at $t=3$ (it stops and turns forward again).</p></div>

<div class="ex"><b>Example 3: crossing a river</b><p>A boat can do 4 m/s in still water. The river flows at 3 m/s and is 80 m wide. Pointing straight across, how long does the crossing take, and how far downstream does it land?</p>
<p>The two motions are independent. Across: $\frac{80}4=20$ s. Downstream drift: $3\times20=60$ m. The current doesn't change the crossing time at all, only where you arrive. The ground speed is $\sqrt{4^2+3^2}=5$ m/s.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Using suvat when acceleration isn't constant.</b> With drag or a varying force, you need calculus or numerical stepping.</p>
<p><b>Thinking a projectile has zero acceleration at the top.</b> Its vertical velocity is zero there, but its acceleration is still $g$ downward.</p>
<p><b>Mixing signs.</b> Choose a positive direction and stick to it: if up is positive, $g$ enters as $-9.81$.</p>
<p><b>Forgetting that circular motion at constant speed is accelerated motion.</b></p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why do the dropped and fired bullets land together?</li>
<li>Derive $s=ut+\frac12at^2$ from the area under the velocity–time graph.</li>
<li>Why is the range greatest at $45^\circ$ without drag?</li>
<li>Explain why centripetal acceleration grows as $v^2$.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A car accelerates from rest at 3 m/s² for 8 s. Final speed and distance?</p><details><summary>Show solution</summary><p>$v=24$ m/s; $s=\frac12\cdot3\cdot64=96$ m.</p></details></div>
<div class="prob"><p>A stone dropped down a well hits the water after 2.5 s. How deep is the well (ignore sound travel time)?</p><details><summary>Show solution</summary><p>$\frac12(9.81)(2.5^2)=30.7$ m.</p></details></div>
<div class="prob"><p>A car takes a 50 m radius curve at 20 m/s. What is its centripetal acceleration in units of $g$?</p><details><summary>Show solution</summary><p>$\frac{400}{50}=8$ m/s² ≈ 0.82 $g$.</p></details></div>
<div class="prob"><p>$x(t)=t^3-6t^2+9t$. When is the object at rest, and what is its acceleration then?</p><details><summary>Show solution</summary><p>$t=1$ and $t=3$; acceleration $-6$ and $+6$ m/s².</p></details></div>
<div class="prob"><p>A plane flies at 250 m/s heading north in a 30 m/s wind blowing east. Ground speed and direction?</p><details><summary>Show solution</summary><p>$\sqrt{250^2+30^2}=251.8$ m/s, at $\arctan\frac{30}{250}=6.8^\circ$ east of north.</p></details></div>
<div class="prob"><p>A ball is thrown horizontally at 15 m/s from a cliff 20 m high. Where does it land?</p><details><summary>Show solution</summary><p>Fall time from $20=\frac12(9.81)t^2$: $t=2.02$ s. Horizontal distance $15\times2.02=30.3$ m from the base.</p></details></div>
<div class="prob"><p>A driver at 25 m/s sees a hazard, reacts after 0.8 s, then brakes at 7 m/s². What is the total stopping distance?</p><details><summary>Show solution</summary><p>Reaction: $25\times0.8=20$ m. Braking: $v^2=u^2+2as$ gives $s=\frac{625}{14}=44.6$ m. Total 64.6 m. Braking distance grows with $v^2$: at 35 m/s it would be 87.5 m.</p></details></div>
<div class="prob"><p>Show that launch angles $30^\circ$ and $60^\circ$ give the same range on flat ground (no drag). Which stays in the air longer?</p><details><summary>Show solution</summary><p>$\sin60^\circ=\sin120^\circ$, so $R=\frac{v_0^2\sin2\theta}g$ is the same. Flight time $\frac{2v_0\sin\theta}g$ is larger for $60^\circ$ ($\sqrt3$ times as long).</p></details></div>
</div>
''', ['d1-6', 'd1-11'])
