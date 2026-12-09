L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-5', 'Core', r'''
<p>A ladder leans against a smooth wall. At a steep angle it is safe; lower it a little at a time and at some precise angle its foot suddenly skids out. Why that angle and not another, and how would you calculate it before someone gets hurt? The answer needs nothing more than Newton's laws applied carefully: the forces on the ladder must cancel, and so must their turning effects. That is <b>statics</b>, the analysis of bodies that do not accelerate. When they do accelerate, the same laws become <b>dynamics</b>. Together they are the first tools for designing anything that carries load or moves: bridges, cranes, machines, vehicles, robot arms.</p>

<h2>Core ideas</h2>
<p>Everything in statics follows from one sentence: a body that is not accelerating has zero net force and zero net turning effect on it. The figure shows the method on a beam, a free-body diagram followed by force and moment balances that pin down the two support reactions.</p>

<h3>1. Two conditions for equilibrium, and why both are needed</h3>
<p>Newton's second law says $\sum\mathbf F=m\mathbf a$, so for no acceleration $\sum\mathbf F=\mathbf 0$. But that is not enough. Push a book with equal and opposite forces at opposite corners: the forces cancel, yet the book spins. Turning is governed by <b>moments</b> (torques). The moment of a force about a point is force times perpendicular distance from the point to the force's line of action, $M=Fd$, counted positive anticlockwise. A body with no angular acceleration needs $\sum M=0$ about any point.</p>
<p>In a plane this gives three independent equations: $\sum F_x=0$, $\sum F_y=0$, $\sum M=0$. In 3D there are six (three forces, three moments). So a planar problem can solve for at most three unknowns per body. A useful trick follows: take moments about a point where an unknown force acts. That force has zero distance to the point, drops out, and you get one equation in one unknown. This is exactly what the figure does: moments about A eliminate $R_A$ and give $R_B$ directly.</p>

<h3>2. The free-body diagram</h3>
<p>Draw the body alone, cut free from everything touching it, and replace every contact by the force it exerts. Gravity acts at the centre of mass. Each <b>support</b> provides a reaction in every direction in which it prevents motion:</p>
<ul><li>a <b>roller</b> stops motion perpendicular to its surface only: one force;</li>
<li>a <b>pin</b> stops translation in both directions but allows rotation: two force components;</li>
<li>a <b>fixed support</b> (built into a wall) stops translation and rotation: two forces and a moment.</li></ul>
<p>A <b>distributed load</b>, such as snow on a roof at $w$ newtons per metre, can be replaced by a single force equal to its total, acting at its centroid. Why is that legitimate? Equilibrium only involves the total force and the total moment, and the resultant at the centroid has the same of both. (For calculating internal bending you will need the real distribution again; see strength of materials.)</p>

<h3>3. Structures: trusses and determinacy</h3>
<p>A <b>truss</b> is a framework of straight members joined by pins, loaded only at the joints. Each member then has forces at just its two ends. For it to be in equilibrium, those two forces must be equal, opposite and along the same line, the line joining the pins. So every member is in pure tension or pure compression, with a single unknown force. The <b>method of joints</b> treats each pin as a point in equilibrium: $\sum F_x=\sum F_y=0$, two equations per joint. Start at a joint with only two unknowns and work across the structure. The <b>method of sections</b> cuts through the truss and applies all three equations to one side, which is quicker when you need only one member.</p>
<p>Counting gives a test. With $m$ members, $r$ support reactions and $j$ joints, there are $m+r$ unknowns and $2j$ equations. If $m+r=2j$ (and the truss is stable), it is <b>statically determinate</b>: statics alone gives every force. If $m+r&gt;2j$, it is <b>indeterminate</b>: extra members share the load according to their stiffness, and you need deformation equations too. Indeterminate structures are common and useful, because if one member fails the load has another path.</p>

<h3>4. Friction: sliding or tipping</h3>
<p>Dry friction resists sliding with a force up to $F\le\mu N$, where $N$ is the normal (perpendicular) contact force and $\mu$ the coefficient of friction. The inequality matters: friction supplies only as much as is needed to prevent motion, up to its limit. A block pushed sideways may also <b>tip</b> about its front edge before it slides. Check both: find the push that makes friction reach $\mu N$, and the push whose moment about the front edge exceeds the weight's restoring moment. Whichever is smaller happens first.</p>

<h3>5. Kinematics of rigid bodies</h3>
<p>Kinematics describes motion without asking about forces. For a rigid body, any two points A and B keep their separation, so B can only move relative to A by rotating around it: $\mathbf v_B=\mathbf v_A+\boldsymbol\omega\times\mathbf r_{B/A}$, where $\boldsymbol\omega$ is the angular velocity. A wheel of radius $r$ rolling without slipping has its contact point momentarily at rest (otherwise it would be skidding). The centre then moves at $v=\omega r$ and the top at $2v$: the whole wheel is instantaneously rotating about the contact point, its <b>instantaneous centre</b>. In rotating frames an extra Coriolis acceleration $2\boldsymbol\omega\times\mathbf v_{rel}$ appears, which matters for sliders on rotating arms and for anything that moves on the spinning Earth.</p>

<h3>6. Kinetics: three routes to the same answer</h3>
<ul><li><b>Newton–Euler:</b> $\sum\mathbf F=m\mathbf a_G$ for the centre of mass G and $\sum M_G=I_G\alpha$ for rotation, where $I_G$ is the moment of inertia (how hard the body is to spin). Gives accelerations and forces at an instant.</li>
<li><b>Work–energy:</b> work done by forces equals change in kinetic energy, $\frac12mv^2+\frac12I\omega^2$. Fastest when you want a speed at a position and do not care about the time.</li>
<li><b>Impulse–momentum:</b> force times time equals change in momentum. Best for collisions and short impacts, where forces are huge and unknown but the impulse is what matters.</li></ul>
<p>For machines with many connected bodies (robot arms, walking robots), Lagrangian mechanics writes kinetic and potential energy in a few joint coordinates and derives all the equations of motion at once, without having to compute the internal forces between links.</p>

<h3>7. Vibration and resonance</h3>
<p>A mass $m$ on a spring $k$, displaced by $x$, feels a restoring force $-kx$, so $m\ddot x=-kx$. The solution is an oscillation $x=X\cos\omega_nt$ with $\omega_n=\sqrt{k/m}$: stiff and light means fast. If something shakes the structure near $\omega_n$, for example an unbalanced motor turning at the same rate, each push arrives in step with the motion and the amplitude grows until damping limits it: <b>resonance</b>. Engineers keep operating speeds well away from natural frequencies, add damping, mount machines on soft isolators (which lower $\omega_n$ far below the forcing), or add tuned mass dampers, as in tall buildings.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: when does the ladder slip?</b>
<p>A uniform ladder of weight $W$ and length $L$ rests at angle $\theta$ to the floor against a smooth wall. Floor friction coefficient $\mu$. Find the smallest safe angle.</p>
<p>Forces: weight $W$ at the middle; the smooth wall pushes horizontally with $N_w$; the floor pushes up with $N_f$ and sideways with friction $F$. Vertical balance: $N_f=W$. Horizontal: $F=N_w$. Moments about the foot (eliminating $N_f$ and $F$): the wall force acts at height $L\sin\theta$, the weight at horizontal distance $\frac L2\cos\theta$, so $N_wL\sin\theta=W\frac L2\cos\theta$, giving $N_w=\frac{W}{2\tan\theta}$.</p>
<p>No slip requires $F\le\mu N_f$: $\frac{W}{2\tan\theta}\le\mu W$, so $\tan\theta\ge\frac1{2\mu}$. With $\mu=0.4$: $\tan\theta\ge1.25$, $\theta\ge51^\circ$. Note the ladder's length and weight cancel; only friction sets the angle.</p></div>
<!--fig-->
<div class="ex"><b>Example 2: a triangular roof truss</b>
<p>An equilateral triangle truss (sides at 60°) is pinned at one lower corner, on a roller at the other, and carries 10 kN at the apex. Member forces?</p>
<p>By symmetry each support carries 5 kN. Apex joint: the two sloping members each push with force $F$ along their lines; vertical balance $2F\sin60^\circ=10$, so $F=5.77$ kN in compression. Left support joint: the sloping member pushes down and outward; its horizontal component $5.77\cos60^\circ=2.89$ kN must be resisted by the bottom tie, which is in tension 2.89 kN. Check vertical: $5.77\sin60^\circ=5.0$ kN, matching the reaction. Counting: $m=3$, $r=3$, $j=3$, so $m+r=6=2j$: determinate.</p></div>
<!--fig-->
<div class="ex"><b>Example 3: rolling versus sliding down a slope</b>
<p>A solid cylinder ($I=\frac12mr^2$) rolls without slipping down a ramp, dropping 1 m. Speed at the bottom? Compare with a frictionless sliding block.</p>
<p>Work–energy: $mgh=\frac12mv^2+\frac12I\omega^2$ with $\omega=v/r$, so $mgh=\frac12mv^2+\frac14mv^2=\frac34mv^2$ and $v=\sqrt{4gh/3}=\sqrt{13.1}=3.62$ m/s. The sliding block gets $\sqrt{2gh}=4.43$ m/s. The cylinder is slower because a third of its energy goes into spinning. Mass and radius cancel, so any solid cylinder ties with any other.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Leaving forces off the free-body diagram,</b> especially support reactions and friction, or including forces the body exerts on others.</li>
<li><b>Forgetting the moment equation.</b> Forces can balance while the body still rotates.</li>
<li><b>Treating friction as always equal to $\mu N$.</b> It is a maximum; below slipping, friction is whatever equilibrium requires.</li>
<li><b>Using the distributed-load resultant to find internal bending.</b> The resultant is valid for reactions, not for internal forces inside the loaded span.</li>
<li><b>Mixing up the instantaneous centre with the centre of mass</b> when computing speeds of points on a rolling body.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a planar body give exactly three equilibrium equations?</li>
<li>Why is every member of a pin-jointed truss in pure tension or compression?</li>
<li>What does a fixed support provide that a pin does not?</li>
<li>Why is the contact point of a rolling wheel momentarily at rest?</li>
<li>When would you choose work–energy over Newton's second law?</li>
<li>Why do soft mounts isolate a vibrating machine from the floor?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 4 m beam is simply supported at its ends with a 1000 N load 1 m from the left. Reactions?</p><details><summary>Show solution</summary><p>Moments about left: $R_B\cdot4=1000\cdot1\Rightarrow R_B=250$ N; $R_A=1000-250=750$ N.</p></details></div>
<div class="prob"><p>A box ($\mu=0.3$) of height 1 m and width 0.4 m is pushed horizontally at its top. Does it slide or tip first?</p><details><summary>Show solution</summary><p>Tipping about the front edge when $P\cdot1&gt;W\cdot0.2$, i.e. $P&gt;0.2W$; sliding when $P&gt;0.3W$. It tips first.</p></details></div>
<div class="prob"><p>A wheel of radius 0.3 m rolls at 6 m/s. Angular velocity, and speed of the top point?</p><details><summary>Show solution</summary><p>$\omega=6/0.3=20$ rad/s. The top is $2r$ from the contact point: $20\times0.6=12$ m/s.</p></details></div>
<div class="prob"><p>A 2 m cantilever is built into a wall and carries 500 N at its free end. What does the wall provide?</p><details><summary>Show solution</summary><p>A vertical force of 500 N upward and a moment of $500\times2=1000$ N·m resisting rotation (no horizontal force).</p></details></div>
<div class="prob"><p>A 5 m simply supported beam carries a uniform load of 2 kN/m. Reactions, and where does the resultant act?</p><details><summary>Show solution</summary><p>Resultant 10 kN at the centre (2.5 m); by symmetry each support carries 5 kN.</p></details></div>
<div class="prob"><p>A 1200 kg car brakes from 20 m/s with $\mu=0.8$ and locked wheels. Stopping distance?</p><details><summary>Show solution</summary><p>Work–energy: $\mu mgd=\frac12mv^2$, so $d=\frac{v^2}{2\mu g}=\frac{400}{15.7}\approx25.5$ m. The mass cancels.</p></details></div>
<div class="prob"><p>A 50 kg machine sits on mounts of total stiffness 200 kN/m and has a motor at 600 rpm. Is there a problem?</p><details><summary>Show solution</summary><p>$\omega_n=\sqrt{200{,}000/50}=63.2$ rad/s, $f_n=10.1$ Hz. The motor runs at $600/60=10$ Hz: almost exactly resonant. Use much softer mounts (or stiffer ones) to move $f_n$ well away.</p></details></div>
<div class="prob"><p>A beam has a pin at one end and rollers at the middle and the other end. Is it statically determinate?</p><details><summary>Show solution</summary><p>Unknowns: 2 (pin) + 1 + 1 = 4; equations: 3. Indeterminate to degree 1: you need the beam's bending stiffness to share the load between supports.</p></details></div>
</div>
''', ['d9-4', 'd2-6'])
