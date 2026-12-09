L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-3', 'Foundation', r'''
<p>For two thousand years, people believed Aristotle: things naturally come to rest, so keeping something moving needs a constant push. Everyday experience agrees. Stop pedalling and the bicycle slows; stop pushing the box and it stops. Galileo and then Newton saw that this is exactly backwards. Motion doesn't need a cause; <em>changes</em> in motion do. The bicycle slows because friction and air push back on it, and on ice, or in space, a moving object just keeps going. That single shift, from "force causes motion" to "force causes acceleration", turned mechanics into a predictive science. Newton's three laws explain almost all everyday motion, from falling apples to bridges, cars and rockets, and they are still what engineering mechanics, robot controllers and molecular dynamics simulations compute.</p>

<h2>Core ideas</h2>

<h3>1. The three laws</h3>
<p><b>First law (inertia).</b> An object keeps moving at constant velocity, in a straight line, unless a net force acts on it. Being at rest is just the special case of zero velocity. Things seem to "need" pushing only because friction and drag are almost always present.</p>
<p><b>Second law.</b> The net force on an object equals its mass times its acceleration:</p>
$$\mathbf F_{\text{net}}=m\mathbf a.$$
<p>Force causes <em>acceleration</em>, not velocity. Mass is the resistance to having your velocity changed: the same push accelerates a shopping trolley much more than a car. The more general form, $\mathbf F=\frac{d\mathbf p}{dt}$ with momentum $\mathbf p=m\mathbf v$, also covers objects whose mass changes, like rockets.</p>
<p><b>Third law.</b> Forces come in pairs. If A pushes on B, then B pushes on A with an equal and opposite force. Your feet push backward on the ground and the ground pushes you forward; a rocket pushes exhaust backward and the exhaust pushes the rocket forward. The two forces of a pair act on <em>different</em> objects, so they never cancel each other.</p>

<h3>2. Why the third law holds, and why it doesn't stop motion</h3>
<p>The third law is really a statement that forces are interactions: there is no such thing as a one-sided push. It is also equivalent to conservation of momentum (next lessons): if A's push on B and B's push on A were not equal and opposite, an isolated pair of objects could speed itself up from nothing.</p>
<p>A classic puzzle: if the cart pulls back on the horse as hard as the horse pulls the cart, how does anything move? Look at each object separately. The cart accelerates because the horse's forward pull <em>on the cart</em> exceeds the friction on the cart. The horse accelerates because the ground's forward push <em>on the horse's hooves</em> exceeds the cart's backward pull on the horse. The equal and opposite pair acts on different bodies, so it can't cancel. That is why the method below always isolates one object at a time.</p>
<!--fig-->

<h3>3. Inertial frames and fictitious forces</h3>
<p>The laws hold as stated only in an <b>inertial frame</b>, one that is not accelerating. In a car that brakes hard you feel thrown forward, but no force pushes you: the car decelerates and your body, by the first law, carries on. If you insist on describing things from inside an accelerating or rotating frame, you must add <b>fictitious forces</b> to make the laws work: the "centrifugal force" on a roundabout, and the Coriolis force that makes large weather systems rotate on the spinning Earth. For most lab and engineering problems the ground is close enough to inertial.</p>

<h3>4. The usual forces</h3>
<ul>
<li><b>Weight</b> $W=mg$, pointing toward the Earth's centre. Mass (kg) is the amount of stuff; weight (N) is the gravitational force on it.</li>
<li><b>Normal force</b> $N$: a surface pushes perpendicular to itself, as hard as needed to stop you sinking in. It is not always equal to $mg$ (on a slope, or in an accelerating lift).</li>
<li><b>Tension</b> $T$: a rope pulls along its length. An ideal light rope over a frictionless pulley has the same tension throughout.</li>
<li><b>Friction</b> opposes sliding. Static friction adjusts to whatever is needed, up to a maximum $\mu_sN$; once sliding, kinetic friction is roughly constant, $\mu_kN$, with $\mu_k&lt;\mu_s$ (which is why a stuck box suddenly lurches once it starts). The microscopic reason it is proportional to $N$: surfaces touch only at tiny bumps, and pressing harder increases the true contact area in proportion.</li>
<li><b>Spring force</b> $F=-kx$ (Hooke's law): proportional to the stretch, pulling back toward the natural length.</li>
<li><b>Drag</b>: for everyday objects in air, $F\approx\frac12\rho C_dAv^2$ (pushing air out of the way); for tiny objects like bacteria or dust, proportional to $v$ (viscosity dominates).</li>
</ul>

<h3>5. The method: free-body diagrams</h3>
<p>Almost every mechanics problem yields to the same four steps.</p>
<ol>
<li><b>Isolate</b> one object. Draw it alone, with every force <em>on it</em> as an arrow. Do not include forces it exerts on other things.</li>
<li><b>Choose axes</b>, usually along and perpendicular to the motion (along the slope for an incline).</li>
<li><b>Write the second law</b> along each axis: $\sum F_x=ma_x$, $\sum F_y=ma_y$.</li>
<li><b>Solve</b>, then check units and limiting cases (what if the angle is 0? if the friction is 0?).</li>
</ol>
<p>For several connected objects, do this for each and link them by shared quantities (the same rope tension, the same acceleration). This one method handles inclines, pulleys, lifts and most of statics.</p>

<h3>6. Statics: when the acceleration is zero</h3>
<p>A bridge, a bookshelf or a crane at rest has zero acceleration, so the forces on it must add to zero. For an extended object, the forces must also not twist it: the torques must balance too (the rotation lesson develops this). This is the foundation of structural engineering: given the loads, work out the forces in every beam and cable, and make sure each member can carry its share.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: sliding down a slope</b><p>A 10 kg block slides down a $30^\circ$ incline with $\mu_k=0.2$. Find its acceleration.</p>
<p>Forces: weight $mg$ down, normal force perpendicular to the slope, friction up the slope. Perpendicular to the slope there is no acceleration, so $N=mg\cos30^\circ$. Along the slope: $mg\sin30^\circ-\mu_kmg\cos30^\circ=ma$. So $a=g(\sin30^\circ-0.2\cos30^\circ)=9.81(0.5-0.173)=3.2$ m/s². The mass cancels: a heavy block and a light one of the same material slide together.</p></div>
<!--fig-->

<div class="ex"><b>Example 2: the Atwood machine</b><p>Masses of 3 kg and 5 kg hang over a frictionless pulley on a light rope. Find the acceleration and the tension.</p>
<p>The heavy side goes down. For the 5 kg mass (down positive): $5g-T=5a$. For the 3 kg mass (up positive): $T-3g=3a$. Adding eliminates $T$: $2g=8a$, so $a=\frac g4=2.45$ m/s². Then $T=3(g+a)=36.8$ N, between the two weights (29.4 N and 49.1 N), as it must be.</p></div>

<div class="ex"><b>Example 3: the lift</b><p>A 70 kg person stands on bathroom scales in a lift accelerating upward at 2 m/s². What do the scales read?</p>
<p>Scales measure the normal force. Up positive: $N-mg=ma$, so $N=m(g+a)=70\times11.81=827$ N, as if they weighed 84 kg. Accelerating downward, the reading drops; in free fall it is zero, which is what astronauts in orbit experience.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Putting a "force of motion" on the diagram.</b> A moving object needs no forward force to keep moving. Only real pushes and pulls from other objects belong on a free-body diagram.</p>
<p><b>Cancelling a third-law pair.</b> The two forces act on different objects.</p>
<p><b>Assuming $N=mg$ always.</b> Find $N$ from the perpendicular equation.</p>
<p><b>Using $\mu_sN$ when the object isn't on the point of slipping.</b> Static friction is only as large as needed.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>What did Aristotle get wrong, and what does the first law say instead?</li>
<li>Resolve the horse-and-cart puzzle using free-body diagrams.</li>
<li>Why is the friction force proportional to the normal force?</li>
<li>Why doesn't the mass matter for a block sliding down an incline?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>You stand on scales in a lift accelerating upward at 2 m/s². Your mass is 70 kg. What do the scales read in newtons?</p><details><summary>Show solution</summary><p>$N=m(g+a)=827$ N.</p></details></div>
<div class="prob"><p>A horse pulls a cart. By the third law the cart pulls back equally. How does anything move?</p><details><summary>Show solution</summary><p>The pair acts on different bodies. The cart accelerates because the horse's pull on it exceeds the friction on it; the horse accelerates because the ground's push on its hooves exceeds the cart's pull on it.</p></details></div>
<div class="prob"><p>What is the minimum $\mu_s$ for a block to stay at rest on a $25^\circ$ slope?</p><details><summary>Show solution</summary><p>On the point of slipping: $mg\sin\theta=\mu_smg\cos\theta$, so $\mu_s\ge\tan25^\circ=0.466$.</p></details></div>
<div class="prob"><p>A 1200 kg car brakes from 25 m/s to rest in 40 m. What is the average braking force?</p><details><summary>Show solution</summary><p>$a=\frac{v^2}{2s}=7.8$ m/s²; $F=ma=9375$ N.</p></details></div>
<div class="prob"><p>A 2 kg box is pushed across a floor at constant velocity with a 6 N horizontal force. What is $\mu_k$?</p><details><summary>Show solution</summary><p>Constant velocity means zero net force: friction = 6 N $=\mu_k(2)(9.81)$, so $\mu_k=0.31$.</p></details></div>
<div class="prob"><p>A 5 kg lamp hangs from two cords, each at $30^\circ$ above horizontal. Find the tension in each.</p><details><summary>Show solution</summary><p>By symmetry the tensions are equal. Vertically: $2T\sin30^\circ=mg$, so $T=mg=49$ N. Each cord carries the full weight because shallow cords pull mostly sideways; flatter cords would need even more tension.</p></details></div>
<div class="prob"><p>A 1000 kg car rounds a flat curve of radius 40 m. With $\mu_s=0.8$, what is the maximum speed?</p><details><summary>Show solution</summary><p>Friction supplies the centripetal force: $\mu_smg=\frac{mv^2}r$, so $v=\sqrt{\mu_sgr}=\sqrt{0.8\times9.81\times40}=17.7$ m/s (about 64 km/h). Mass cancels again.</p></details></div>
<div class="prob"><p>A 4 kg block on a frictionless table is tied over a pulley to a hanging 1 kg mass. Find the acceleration.</p><details><summary>Show solution</summary><p>Table block: $T=4a$. Hanging mass: $g-T=a$ per kg, i.e. $1g-T=1a$. Adding: $g=5a$, $a=1.96$ m/s², $T=7.8$ N.</p></details></div>
</div>
''', ['d2-2'])
