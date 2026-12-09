L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-5', 'Foundation', r'''
<p>Two ice skaters stand facing each other on frictionless ice, and one pushes the other away. They glide apart, the lighter one faster. Before the push, nothing moved; after it, both move. Yet something has stayed exactly the same: if you count velocity toward the left as negative, mass × velocity adds up to zero both before and after. Now crash two cars together. The forces in the crash are enormous, last a few milliseconds and vary wildly; no one could track them. But mass × velocity, added up over both cars, is the same just after the crash as just before. This quantity, <b>momentum</b>, is conserved in every isolated system. That makes it the tool for collisions, explosions, recoil and rockets: situations where forces are too brief and violent to follow directly.</p>

<h2>Core ideas</h2>

<h3>1. Momentum and impulse</h3>
<p>An object's <b>momentum</b> is its mass times its velocity, $\mathbf p=m\mathbf v$: a vector, measured in kg·m/s. Newton actually wrote his second law in this form: force is the rate of change of momentum, $\mathbf F=\frac{d\mathbf p}{dt}$. Integrate over the duration of a collision and you get the <b>impulse</b>, $\mathbf J=\int\mathbf F\,dt=\Delta\mathbf p$.</p>
<p>So the same change in momentum can come from a large force for a short time or a small force for a long time. That is the whole idea behind airbags, crumple zones, helmets and bending your knees when you land: stretch the stopping time and you shrink the force. An egg dropped on concrete stops in a millisecond and breaks; on a cushion, the same momentum change takes 50 times longer, with 50 times less force.</p>
<!--fig-->

<h3>2. Why momentum is conserved</h3>
<p>Take two objects that interact: they collide, or push each other, or pull through a spring. By the third law, at every instant the force of A on B is equal and opposite to the force of B on A. So in every tiny time interval, A gains exactly the momentum B loses: $\frac{d\mathbf p_A}{dt}=-\frac{d\mathbf p_B}{dt}$. The total $\mathbf p_A+\mathbf p_B$ never changes. With many objects the same holds: internal forces cancel in pairs, and only <b>external</b> forces can change the total momentum. If the external forces are zero, or negligible over the short time of a collision:</p>
$$\sum\mathbf p_{\text{before}}=\sum\mathbf p_{\text{after}}.$$
<p>This doesn't care how complicated the internal forces are. That's what makes it so powerful. (A deeper reason, by Noether's theorem: momentum conservation follows from the laws of physics being the same everywhere in space.)</p>

<h3>3. Collisions: what happens to the energy?</h3>
<p>Momentum is always conserved in a collision, but kinetic energy usually isn't: some becomes heat, sound and permanent deformation. Collisions are classified by how much kinetic energy survives:</p>
<ul>
<li><b>Elastic:</b> kinetic energy is conserved too. Gas molecules, and nearly so steel balls and billiard balls.</li>
<li><b>Inelastic:</b> some kinetic energy is lost. Most real collisions.</li>
<li><b>Perfectly inelastic:</b> the objects stick together. This loses the most kinetic energy that momentum conservation allows.</li>
</ul>
<p>The <b>coefficient of restitution</b> $e$ = (speed of separation) ÷ (speed of approach) summarises this: 1 for elastic, 0 for sticking. A tennis ball on a hard court has $e\approx0.75$.</p>
<p><b>Elastic collisions in one dimension.</b> Solving momentum and energy conservation together gives a neat result: the relative velocity just reverses, $v_2'-v_1'=-(v_2-v_1)$. Combining that with momentum conservation gives</p>
$$v_1'=\frac{m_1-m_2}{m_1+m_2}v_1+\frac{2m_2}{m_1+m_2}v_2,$$
<p>and the same with the labels swapped for $v_2'$. Check the special cases. Equal masses: $v_1'=v_2$ and $v_2'=v_1$, the balls swap velocities (Newton's cradle). A ping-pong ball hitting a stationary bowling ball ($m_1\ll m_2$): $v_1'\approx-v_1$, it bounces straight back. A bowling ball hitting a stationary ping-pong ball: the ping-pong ball flies off at nearly $2v_1$.</p>
<!--fig-->

<h3>4. The centre of mass</h3>
<p>For a system of particles, the <b>centre of mass</b> is the mass-weighted average position, $\mathbf R=\frac{\sum m_i\mathbf r_i}{\sum m_i}$. Its velocity is the total momentum divided by the total mass. So when no external force acts, the centre of mass moves at constant velocity, whatever the parts do. When external forces act, the centre of mass moves as if all the mass were concentrated there and all the external forces acted on that single point. A diver twisting and somersaulting still has a centre of mass that follows a perfect parabola. An exploding firework's fragments scatter, but (ignoring air) their centre of mass carries on along the original arc.</p>

<h3>5. Rockets: pushing on your own exhaust</h3>
<p>A rocket in space has nothing to push against. Instead, it throws mass backward: exhaust at speed $v_e$ relative to the rocket. By momentum conservation, each bit of exhaust thrown back pushes the rocket forward. Applying this to each tiny piece of fuel burned and adding up (an integral) gives the <b>Tsiolkovsky rocket equation</b>:</p>
$$\Delta v=v_e\ln\frac{m_0}{m_f},$$
<p>with $m_0$ the starting mass and $m_f$ the mass when the fuel is gone. The logarithm is brutal. Each extra $v_e$ of speed multiplies the required mass ratio by $e\approx2.7$. Reaching orbit needs about 9 km/s including losses, with exhaust speeds around 3–4.5 km/s: a mass ratio between about 7 and 20, so the rocket must be mostly fuel. That is why rockets drop empty tanks (staging): there's no point carrying dead weight.</p>
<!--fig-->

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the ballistic pendulum</b><p>A 0.01 kg bullet at 400 m/s embeds in a 2 kg wooden block hanging from strings. How high does the block swing?</p>
<p>Split it into two stages, each with the right conservation law. <b>The collision</b> (momentum conserved, energy not): $0.01\times400=2.01V$, so $V=1.99$ m/s. <b>The swing</b> (energy conserved): $h=\frac{V^2}{2g}=0.20$ m.</p>
<p>Kinetic energy before the collision: $\frac12(0.01)(400^2)=800$ J. After: $\frac12(2.01)(1.99^2)=4.0$ J. Over 99% became heat and deformation. Using energy conservation across the collision would be badly wrong.</p></div>

<div class="ex"><b>Example 2: the force in a catch</b><p>A 0.15 kg ball arrives at 40 m/s and is hit straight back at 50 m/s. Contact lasts 1 ms. What is the average force?</p>
<p>Take the return direction as positive: $\Delta p=0.15\times50-0.15\times(-40)=13.5$ kg·m/s. Average force $=\frac{13.5}{0.001}=13{,}500$ N, about the weight of 1.4 tonnes, for a millisecond.</p></div>

<div class="ex"><b>Example 3: the push-apart</b><p>A 60 kg skater, standing still, throws a 2 kg ball forward at 15 m/s. What happens to the skater? How much kinetic energy was produced?</p>
<p>Total momentum stays zero: $60v+2\times15=0$, so $v=-0.5$ m/s, backward. Kinetic energy: ball $\frac12(2)(225)=225$ J; skater $\frac12(60)(0.25)=7.5$ J. Equal momenta, but the light object gets almost all the energy ($KE=\frac{p^2}{2m}$). That's why a gun's recoil is survivable while the bullet is lethal.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Forgetting that momentum is a vector.</b> Signs matter in 1D; components in 2D.</p>
<p><b>Assuming kinetic energy is conserved in a collision</b> without being told it's elastic.</p>
<p><b>Applying momentum conservation when external forces matter.</b> It holds during a brief collision, but not over a long time with friction or gravity acting.</p>
<p><b>Mixing stages.</b> In a ballistic pendulum, use momentum for the collision and energy for the swing, not one law for both.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Derive momentum conservation from Newton's third law.</li>
<li>Why do airbags reduce injury if the momentum change is the same?</li>
<li>In an elastic collision of equal masses, why do the velocities swap?</li>
<li>Why does the rocket equation contain a logarithm, and what does that mean for rocket design?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 60 kg skater throws a 2 kg ball forward at 15 m/s while standing still. What is her recoil speed?</p><details><summary>Show solution</summary><p>$\frac{2\times15}{60}=0.5$ m/s backward.</p></details></div>
<div class="prob"><p>A ball at 3 m/s hits an identical stationary ball head-on, elastically. Velocities after?</p><details><summary>Show solution</summary><p>They swap: the first stops, the second moves off at 3 m/s.</p></details></div>
<div class="prob"><p>A 0.15 kg ball at 40 m/s is hit back at 50 m/s; contact lasts 1 ms. Average force?</p><details><summary>Show solution</summary><p>$\Delta p=13.5$ kg·m/s, $F=13{,}500$ N.</p></details></div>
<div class="prob"><p>A rocket with exhaust speed 3 km/s needs $\Delta v=9$ km/s. What mass ratio is required?</p><details><summary>Show solution</summary><p>$\frac{m_0}{m_f}=e^{9/3}=e^3\approx20$: 95% of the launch mass must be propellant for a single stage.</p></details></div>
<div class="prob"><p>A 1500 kg car at 20 m/s rear-ends a stationary 1000 kg car and they lock together. Find their speed and the kinetic energy lost.</p><details><summary>Show solution</summary><p>$1500\times20=2500V$, $V=12$ m/s. KE before $300$ kJ, after $\frac12(2500)(144)=180$ kJ: 120 kJ (40%) lost.</p></details></div>
<div class="prob"><p>A 70 kg person jumps from a 1 m wall. Landing stiff-legged stops them in 0.01 s; bending the knees, in 0.2 s. Compare the average forces.</p><details><summary>Show solution</summary><p>Landing speed $\sqrt{2g}=4.43$ m/s, $\Delta p=310$ kg·m/s. Stiff: 31,000 N. Bent: 1550 N (plus body weight, 690 N). Twenty times less.</p></details></div>
<div class="prob"><p>A ping-pong ball (2.7 g) at 5 m/s hits a stationary 6 kg bowling ball elastically. What happens?</p><details><summary>Show solution</summary><p>$v_1'=\frac{0.0027-6}{6.0027}\times5\approx-5.0$ m/s: it bounces straight back. $v_2'=\frac{2\times0.0027}{6.0027}\times5\approx0.0045$ m/s: the bowling ball barely moves.</p></details></div>
<div class="prob"><p>A 4 kg firework shell moving horizontally at 20 m/s explodes into two 2 kg pieces. One stops dead. What does the other do?</p><details><summary>Show solution</summary><p>Momentum $80=2\times0+2v$, so $v=40$ m/s in the original direction. The centre of mass carries on at 20 m/s.</p></details></div>
</div>
''', ['d2-4'])
