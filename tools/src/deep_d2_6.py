L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-6', 'Core', r'''
<p>Put a solid ball, a solid cylinder and a hollow ring, all with the same mass and radius, at the top of a ramp and let them roll. Which wins? The solid ball, every time, and the ring comes last, whatever their mass or size. Yet if they slid without friction they would arrive together. Why should rolling depend on what's inside? Or: a figure skater spinning slowly pulls in their arms and suddenly spins three times faster. No one pushed them. Where did the extra spin come from? Rotation has its own version of every idea in linear mechanics: an angle in place of position, torque in place of force, moment of inertia in place of mass, angular momentum in place of momentum. Once you see the dictionary, both puzzles answer themselves. Rotation governs wheels, motors, turbines, robot joints, gyroscopes, spinning planets and molecules.</p>

<h2>Core ideas</h2>

<h3>1. The dictionary</h3>
<p>For a rigid body turning about a fixed axis, every point moves in a circle, and all points turn through the same angle. So describe the motion by that angle $\theta$ (in radians), the angular velocity $\omega=\frac{d\theta}{dt}$ and the angular acceleration $\alpha=\frac{d\omega}{dt}$. A point at distance $r$ from the axis then has speed $v=r\omega$ and tangential acceleration $a_t=r\alpha$. (This is why radians are used: arc length = radius × angle in radians, with no extra factors.) Every linear quantity has a rotational twin, and the equations have exactly the same shape, as the table below shows.</p>
<table><tr><th>Linear</th><th>Rotational</th></tr>
<tr><td>position $x$</td><td>angle $\theta$</td></tr>
<tr><td>velocity $v$</td><td>angular velocity $\omega$</td></tr>
<tr><td>mass $m$</td><td>moment of inertia $I=\sum m_ir_i^2$</td></tr>
<tr><td>force $F$</td><td>torque $\tau=rF\sin\phi$</td></tr>
<tr><td>$F=ma$</td><td>$\tau=I\alpha$</td></tr>
<tr><td>$KE=\frac12mv^2$</td><td>$KE=\frac12I\omega^2$</td></tr>
<tr><td>momentum $p=mv$</td><td>angular momentum $L=I\omega$</td></tr>
<tr><td>power $Fv$</td><td>power $\tau\omega$</td></tr></table>

<h3>2. Moment of inertia: where the mass is matters</h3>
<p>Spin a body at angular velocity $\omega$. A small piece of mass $m_i$ at distance $r_i$ from the axis moves at $v_i=r_i\omega$, so its kinetic energy is $\frac12m_ir_i^2\omega^2$. Adding up all the pieces:</p>
$$KE=\tfrac12\Big(\sum m_ir_i^2\Big)\omega^2=\tfrac12I\omega^2,\qquad I=\sum m_ir_i^2.$$
<p>So the <b>moment of inertia</b> $I$ plays the role of mass for rotation, and it depends on the <em>square</em> of the distance from the axis. Mass far out counts much more than mass near the axis, because it moves faster. The same mass arranged differently gives very different values (from integrals, as in the multiple-integrals lesson):</p>
<ul>
<li>thin ring or hollow cylinder (all mass at $R$): $MR^2$;</li>
<li>solid disc or cylinder: $\frac12MR^2$;</li>
<li>solid sphere: $\frac25MR^2$; hollow sphere: $\frac23MR^2$;</li>
<li>thin rod about its centre: $\frac1{12}ML^2$; about one end: $\frac13ML^2$.</li>
</ul>
<p>The <b>parallel axis theorem</b> moves the axis: $I=I_{\text{cm}}+Md^2$, where $d$ is the distance from the centre of mass. A flywheel that stores energy puts its mass in a heavy rim; a racing bicycle uses light rims so the wheels are quick to spin up.</p>

<h3>3. Torque: the turning effect of a force</h3>
<p>Push a door near the hinge and it barely moves; push at the handle, far from the hinge, and it swings easily. The turning effect of a force, the <b>torque</b>, is the force times its lever arm: $\tau=rF\sin\phi$, where $\phi$ is the angle between the force and the line from the axis. Only the perpendicular component of the force turns things; pushing straight toward the hinge does nothing. As a vector, $\boldsymbol\tau=\mathbf r\times\mathbf F$, pointing along the axis by the right-hand rule.</p>
<p><b>Why $\tau=I\alpha$:</b> for each small piece, the tangential force is $F_i=m_ia_i=m_ir_i\alpha$, and its torque is $r_iF_i=m_ir_i^2\alpha$. Adding all pieces, $\tau=(\sum m_ir_i^2)\alpha=I\alpha$. Internal forces between the pieces cancel in pairs, just as for momentum.</p>

<h3>4. Statics: no net force and no net torque</h3>
<p>A bridge, a ladder or a crane at rest must have zero net force (or it would accelerate) and zero net torque about every point (or it would start to turn). Because the torque balance holds about <em>any</em> point, choose the point that eliminates the most unknown forces: an unknown force through that point has no lever arm. This is the basis of structural engineering and of how a see-saw or a torque wrench works.</p>

<h3>5. Rolling: why the ball beats the ring</h3>
<p>An object rolling without slipping turns exactly once for every circumference it travels, so $v=R\omega$. Its kinetic energy has two parts, moving and spinning:</p>
$$KE=\tfrac12Mv^2+\tfrac12I\omega^2=\tfrac12Mv^2\left(1+\frac{I}{MR^2}\right).$$
<p>Rolling down a height $h$, the energy $Mgh$ must pay for both. Setting them equal, $v^2=\frac{2gh}{1+I/MR^2}$. The ratio $\frac I{MR^2}$ is $\frac25$ for a solid ball, $\frac12$ for a solid cylinder and 1 for a ring. The ring must put half its energy into spinning, the ball only $\frac27$; more energy left for forward motion means more speed. Mass and radius cancel completely: only the <em>shape</em> matters. That answers the first puzzle.</p>
<!--fig-->

<h3>6. Angular momentum and its conservation</h3>
<p>Angular momentum is $L=I\omega$ (for a point particle, $\mathbf L=\mathbf r\times\mathbf p$). Just as force changes momentum, torque changes angular momentum: $\boldsymbol\tau=\frac{d\mathbf L}{dt}$. So with no external torque, <b>angular momentum is conserved</b>. (The deeper reason: the laws of physics are the same in every direction.)</p>
<p>The skater: pulling the arms in reduces $I$, and since $I\omega$ must stay the same, $\omega$ rises. Their kinetic energy, $\frac{L^2}{2I}$, goes <em>up</em>, paid for by the work their muscles do pulling the arms inward against the tendency to fly out. The same principle on a stellar scale: when a star the size of the Sun collapses to a neutron star 20 km across, its rotation speeds up enormously, and pulsars spin hundreds of times per second. It also explains why a planet moves faster when closer to the Sun (next lesson).</p>

<h3>7. Gyroscopes and precession</h3>
<p>Because angular momentum is a vector, a spinning object resists changes to the <em>direction</em> of its axis. A torque changes $\mathbf L$ in the direction of the torque. For a spinning top tilted over, gravity's torque is horizontal, at right angles to $\mathbf L$. So instead of falling over, the axis swings round sideways: <b>precession</b>. This stability keeps bicycles upright at speed and footballs spiralling, and gyroscopes and reaction wheels are how spacecraft point themselves without using fuel.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: spinning up a disc</b><p>A motor applies a torque of 2 N·m to a 5 kg solid disc of radius 0.2 m. How long to reach 300 rpm from rest?</p>
<p>$I=\frac12(5)(0.2^2)=0.1$ kg·m². $\alpha=\frac\tau I=20$ rad/s². 300 rpm $=300\times\frac{2\pi}{60}=31.4$ rad/s. $t=\frac{31.4}{20}=1.57$ s.</p></div>

<div class="ex"><b>Example 2: a plank on two supports</b><p>A 4 m uniform plank of mass 20 kg rests on supports at its ends. A 60 kg person stands 1 m from the left end. Find the force at each support.</p>
<p>Take torques about the left support (its unknown force drops out). The plank's weight acts at its centre, 2 m away; the person at 1 m; the right support at 4 m: $4R=60g(1)+20g(2)$, so $R=25g=245$ N. Vertical balance: $L+R=80g$, so $L=55g=540$ N. The support nearer the person carries more.</p></div>
<!--fig-->

<div class="ex"><b>Example 3: the skater</b><p>A skater spins at 2 rev/s with $I=4$ kg·m², then pulls in their arms to $I=1.6$ kg·m². Find the new spin rate and what happens to the kinetic energy.</p>
<p>$L$ conserved: $4\times2=1.6\,\omega'$, so $\omega'=5$ rev/s. $KE=\frac12I\omega^2$ goes from $\frac12(4)(4\pi)^2=316$ J to $\frac12(1.6)(10\pi)^2=790$ J, a factor of 2.5. The extra 474 J came from the skater's muscles.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Using rpm or degrees in the formulas.</b> $v=r\omega$ and $KE=\frac12I\omega^2$ need radians per second.</p>
<p><b>Using the wrong moment of inertia.</b> It depends on the axis; use the parallel axis theorem when it isn't through the centre of mass.</p>
<p><b>Assuming kinetic energy is conserved when $I$ changes.</b> Angular momentum is conserved; kinetic energy generally isn't.</p>
<p><b>Forgetting the spinning energy for rolling objects.</b></p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Derive $KE=\frac12I\omega^2$ and explain why $I$ depends on $r^2$.</li>
<li>Explain without formulas why the solid ball beats the ring down a ramp.</li>
<li>Where does a skater's extra kinetic energy come from?</li>
<li>Why choose the pivot point carefully in a statics problem?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 4 m uniform plank (20 kg) rests on supports at its ends. A 60 kg person stands 1 m from the left end. Find the forces at each support.</p><details><summary>Show solution</summary><p>Right: $R=25g=245$ N. Left: $55g=540$ N.</p></details></div>
<div class="prob"><p>Which reaches the bottom of a ramp first: a solid ball or a hollow ball of equal mass and radius?</p><details><summary>Show solution</summary><p>The solid ball: $v^2=\frac{2gh}{1+I/MR^2}$ with $\frac I{MR^2}=\frac25$ (solid) versus $\frac23$ (hollow).</p></details></div>
<div class="prob"><p>A skater spins at 2 rev/s with $I=4$ kg·m², then pulls in to $I=1.6$. New spin rate? What happens to the kinetic energy?</p><details><summary>Show solution</summary><p>5 rev/s. Kinetic energy rises by a factor 2.5; the muscles did the work.</p></details></div>
<div class="prob"><p>Find $I$ for a rod (mass $M$, length $L$) about one end, using the parallel axis theorem.</p><details><summary>Show solution</summary><p>$\frac1{12}ML^2+M\left(\frac L2\right)^2=\frac13ML^2$.</p></details></div>
<div class="prob"><p>A 30 cm spanner is used to apply 60 N·m to a bolt. What force is needed at the end, pushing perpendicularly? At $60^\circ$ to the handle?</p><details><summary>Show solution</summary><p>Perpendicular: $F=\frac{60}{0.3}=200$ N. At $60^\circ$: $\frac{200}{\sin60^\circ}=231$ N.</p></details></div>
<div class="prob"><p>A solid cylinder rolls from rest down a 2 m high ramp. What is its speed at the bottom?</p><details><summary>Show solution</summary><p>$v=\sqrt{\frac{2gh}{1.5}}=\sqrt{\frac{4}{3}\times9.81\times2}=5.1$ m/s (sliding without friction would give 6.3 m/s).</p></details></div>
<div class="prob"><p>A flywheel ($I=50$ kg·m²) spins at 3000 rpm. How much energy does it store?</p><details><summary>Show solution</summary><p>$\omega=314$ rad/s; $KE=\frac12(50)(314^2)=2.47$ MJ, about 0.7 kWh.</p></details></div>
<div class="prob"><p>A 2 kg ball on a 0.5 m string is whirled in a horizontal circle at 4 rev/s. What is its angular momentum about the centre?</p><details><summary>Show solution</summary><p>$I=mr^2=0.5$ kg·m², $\omega=8\pi$ rad/s, $L=I\omega=4\pi\approx12.6$ kg·m²/s.</p></details></div>
</div>
''', ['d2-5', 'd1-18'])
