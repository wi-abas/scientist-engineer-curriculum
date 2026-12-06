import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d2-1', 'Foundation', r'''
<p>A measurement without units is meaningless, and a measurement without an uncertainty is incomplete. This lesson gives you the habits that catch most errors in physics, chemistry and engineering before they happen.</p>
<h2>Core ideas</h2>
<h3>SI units</h3>
<p>Seven base units: metre (m), kilogram (kg), second (s), ampere (A), kelvin (K), mole (mol), candela (cd). Everything else is derived: newton $=\text{kg}\cdot\text{m/s}^2$, joule $=\text{N}\cdot\text{m}$, watt $=\text{J/s}$, pascal $=\text{N/m}^2$, volt $=\text{J/C}$. Since 2019 all base units are defined by fixed constants of nature (e.g. Planck's constant fixes the kilogram).</p>
<p>Prefixes: n ($10^{-9}$), µ ($10^{-6}$), m ($10^{-3}$), k ($10^3$), M ($10^6$), G ($10^9$).</p>
<h3>Dimensional analysis</h3>
<p>Every physical quantity has dimensions built from mass [M], length [L], time [T], etc. Equations must balance dimensionally: you can't add metres to seconds. This checks formulas and can even derive them.</p>
<div class="ex"><b>Example</b><p>How does a pendulum's period $T$ depend on length $\ell$, mass $m$ and $g$? Try $T=k\,\ell^a m^bg^c$: $[T]=[L]^a[M]^b[L T^{-2}]^c$. Matching: $M$: $b=0$; $T$: $-2c=1$; $L$: $a+c=0$. So $T=k\sqrt{\ell/g}$. Mass doesn't matter, and the full theory gives $k=2\pi$.</p></div>
<p>The Buckingham Π theorem generalises this: physical laws can be written in terms of dimensionless groups (Reynolds number, Mach number). That's why wind-tunnel models work.</p>
<h3>Significant figures and orders of magnitude</h3>
<p>Report as many digits as your uncertainty justifies: $9.81\pm0.02$ m/s², not $9.8132764$. Fermi estimates (how many piano tuners in Chicago?) build the habit of sanity-checking with rough powers of ten.</p>
<h3>Uncertainty</h3>
<p><b>Random</b> errors scatter around the true value and shrink with averaging (the standard error is $\sigma/\sqrt N$). <b>Systematic</b> errors shift everything the same way (a miscalibrated scale) and don't average away; find them by calibration and cross-checks. Accuracy is closeness to the truth; precision is repeatability.</p>
<h3>Propagation of uncertainty</h3>
<p>For independent errors, uncertainties add in quadrature:</p>
$$f=x\pm y:\;\delta f=\sqrt{\delta x^2+\delta y^2}\qquad f=xy\text{ or }x/y:\;\frac{\delta f}{|f|}=\sqrt{\left(\frac{\delta x}{x}\right)^2+\left(\frac{\delta y}{y}\right)^2}$$
$$f=x^n:\;\frac{\delta f}{|f|}=|n|\frac{\delta x}{|x|}\qquad\text{general: }\delta f^2=\sum_i\left(\frac{\partial f}{\partial x_i}\delta x_i\right)^2$$
<p>The general formula is a first-order Taylor expansion. For complicated cases, Monte Carlo: sample inputs from their distributions and look at the spread of outputs.</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A sphere's diameter is $d=2.00\pm0.02$ cm. Volume and its uncertainty?</p>
<p>$V=\frac{\pi}{6}d^3=4.19$ cm³. Relative error in $d$ is 1%, so in $V$ it's 3%: $V=4.19\pm0.13$ cm³. Cubing triples the relative uncertainty.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Express 1 kWh in joules.</p><details><summary>Show solution</summary><p>$1000\times3600=3.6\times10^6$ J.</p></details></div>
<div class="prob"><p>Use dimensions to find how the speed of waves on a string depends on tension $F$ and linear density $\mu$ (kg/m).</p><details><summary>Show solution</summary><p>$v=F^a\mu^b$: $[LT^{-1}]=[MLT^{-2}]^a[ML^{-1}]^b$. M: $a+b=0$; T: $-2a=-1$; so $a=\frac12$, $b=-\frac12$: $v=\sqrt{F/\mu}$.</p></details></div>
<div class="prob"><p>$g=4\pi^2\ell/T^2$ with $\ell=1.000\pm0.002$ m and $T=2.006\pm0.010$ s. Find $g$ and $\delta g$.</p><details><summary>Show solution</summary><p>$g=9.81$ m/s². Relative: $\sqrt{0.002^2+(2\times0.005)^2}=1.02\%$, so $\delta g\approx0.10$ m/s². The period dominates; time more oscillations to improve it.</p></details></div>
<div class="prob"><p>Estimate how many heartbeats are in a human lifetime.</p><details><summary>Show solution</summary><p>~70/min × 60 × 24 × 365 × 80 ≈ $3\times10^9$.</p></details></div>
</div>
''', ['d1-1'])

add('d2-2', 'Foundation', r'''
<p>Kinematics describes motion (position, velocity, acceleration) without asking what causes it. It's the language every later physics topic is written in, and the basis of robot motion planning and trajectory design.</p>
<h2>Core ideas</h2>
<h3>Vectors in physics</h3>
<p>Displacement, velocity, acceleration and force have magnitude and direction. Add them tip to tail, or by components: resolve each vector into $x$ and $y$ parts with $\cos$ and $\sin$, add the components, then recombine with Pythagoras and $\arctan$. Scalars (speed, mass, energy) have only magnitude.</p>
<h3>Position, velocity, acceleration</h3>
$$\mathbf v=\frac{d\mathbf r}{dt},\qquad\mathbf a=\frac{d\mathbf v}{dt}=\frac{d^2\mathbf r}{dt^2}$$
<p>Going backwards, integrate: displacement is the area under the velocity–time graph, and velocity change is the area under acceleration–time.</p>
<h3>Constant acceleration (the "suvat" equations)</h3>
$$v=u+at\qquad s=ut+\tfrac12at^2\qquad v^2=u^2+2as\qquad s=\tfrac12(u+v)t$$
<p>They follow from integrating $a$ = constant twice. Near Earth's surface, free fall has $a=g\approx9.81$ m/s² downward.</p>
<h3>Projectile motion</h3>
<p>Horizontal and vertical motions are independent: constant velocity horizontally, constant acceleration vertically. Without air resistance the path is a parabola; range $R=\frac{v^2\sin2\theta}{g}$, maximised at $45^\circ$. With drag (force ∝ $v^2$ at typical speeds) there's no simple formula, so you integrate numerically:</p>
<div class="viz" data-viz="projectile"></div>
<h3>Circular motion</h3>
<p>Moving in a circle at constant speed still means accelerating, because direction changes. The centripetal acceleration points to the centre: $a=\frac{v^2}{r}=\omega^2r$, with angular speed $\omega=v/r$ in rad/s.</p>
<h3>Relative motion</h3>
<p>$\mathbf v_{A\text{ rel }C}=\mathbf v_{A\text{ rel }B}+\mathbf v_{B\text{ rel }C}$. A boat crossing a river, a plane in a crosswind. (At speeds near light this rule fails; see special relativity.)</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A ball is kicked at 20 m/s, $30^\circ$ above horizontal from flat ground. Flight time, range and max height?</p>
<p>$v_x=17.3$ m/s, $v_y=10$ m/s. Time up $=10/9.81=1.02$ s, total $2.04$ s. Range $=17.3\times2.04=35.3$ m. Max height $=\frac{10^2}{2\times9.81}=5.1$ m.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A car accelerates from rest at 3 m/s² for 8 s. Final speed and distance?</p><details><summary>Show solution</summary><p>24 m/s; $\frac12\cdot3\cdot64=96$ m.</p></details></div>
<div class="prob"><p>A stone dropped down a well hits water after 2.5 s. How deep (ignore sound travel time)?</p><details><summary>Show solution</summary><p>$\frac12(9.81)(6.25)=30.7$ m.</p></details></div>
<div class="prob"><p>A car takes a 50 m radius curve at 20 m/s. Centripetal acceleration in g's?</p><details><summary>Show solution</summary><p>$400/50=8$ m/s² ≈ 0.82 g.</p></details></div>
<div class="prob"><p>Position $x(t)=t^3-6t^2+9t$. When is the object at rest, and what's its acceleration then?</p><details><summary>Show solution</summary><p>$v=3t^2-12t+9=3(t-1)(t-3)=0$ at $t=1,3$. $a=6t-12$: $-6$ and $+6$.</p></details></div>
<div class="prob"><p>A plane flies at 250 m/s heading north in a 30 m/s wind blowing east. Ground speed and direction?</p><details><summary>Show solution</summary><p>$\sqrt{250^2+30^2}=251.8$ m/s, $\arctan(30/250)=6.8^\circ$ east of north.</p></details></div>
</div>
''', ['d1-6', 'd1-11'])

add('d2-3', 'Foundation', r'''
<p>Newton's three laws explain almost all everyday motion, from falling apples to bridges, cars and rockets. They're the starting point for engineering mechanics, robotics and molecular dynamics simulations.</p>
<h2>Core ideas</h2>
<h3>The three laws</h3>
<ol><li><b>Inertia:</b> an object keeps its velocity unless a net force acts. Constant velocity needs no force; friction is why things seem to "need" pushing.</li>
<li>$\mathbf F_{\text{net}}=m\mathbf a$ (more generally $\mathbf F=\frac{d\mathbf p}{dt}$). Force causes <em>acceleration</em>, not velocity.</li>
<li>Forces come in pairs: if A pushes B, B pushes A equally and oppositely. The pair acts on <em>different</em> objects, so they don't cancel.</li></ol>
<p>The first law defines <b>inertial frames</b> (non-accelerating ones), where the laws hold. In rotating or accelerating frames you need fictitious forces (centrifugal, Coriolis).</p>
<h3>Common forces</h3>
<ul><li>Weight $W=mg$, toward Earth's centre.</li>
<li>Normal force: perpendicular push from a surface.</li>
<li>Tension along a rope.</li>
<li>Friction: static up to $\mu_sN$; kinetic $\mu_kN$ opposing sliding.</li>
<li>Spring force $F=-kx$ (Hooke's law).</li>
<li>Drag: $\approx\frac12\rho C_dAv^2$ at everyday speeds; ∝ $v$ for tiny objects (bacteria, dust) where viscosity dominates.</li></ul>
<h3>The method: free-body diagrams</h3>
<ol><li>Isolate one object and draw every force acting <em>on it</em>.</li>
<li>Choose axes (along and perpendicular to motion is usually easiest).</li>
<li>Write $\sum F_x=ma_x$ and $\sum F_y=ma_y$.</li>
<li>Solve, and check units and limiting cases.</li></ol>
<p>This one method solves inclines, pulleys, elevators, and much of statics.</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A 10 kg block on a $30^\circ$ incline with $\mu_k=0.2$ slides down. Acceleration?</p>
<p>Along the slope: $mg\sin30^\circ-\mu_kmg\cos30^\circ=ma$. So $a=g(\sin30^\circ-0.2\cos30^\circ)=9.81(0.5-0.173)=3.2$ m/s². Mass cancels.</p></div>
<div class="ex"><b>Example</b><p>An Atwood machine: masses 3 kg and 5 kg over a frictionless pulley. Acceleration and tension?</p>
<p>Heavy side: $5g-T=5a$. Light side: $T-3g=3a$. Add: $2g=8a$, $a=2.45$ m/s². $T=3(g+a)=36.8$ N.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>You stand on a scale in an elevator accelerating upward at 2 m/s². Your mass is 70 kg. What does the scale read (in newtons)?</p><details><summary>Show solution</summary><p>$N=m(g+a)=70(11.81)=827$ N (it reads as if 84 kg).</p></details></div>
<div class="prob"><p>A horse pulls a cart. By Newton's third law the cart pulls back equally. How does anything move?</p><details><summary>Show solution</summary><p>The pair acts on different bodies. The cart accelerates because the horse's pull on it exceeds friction on the cart; the horse accelerates because the ground's push on its hooves exceeds the cart's pull on it.</p></details></div>
<div class="prob"><p>What's the minimum $\mu_s$ for a block to stay at rest on a $25^\circ$ slope?</p><details><summary>Show solution</summary><p>$\mu_s\ge\tan25^\circ=0.466$.</p></details></div>
<div class="prob"><p>A 1200 kg car brakes from 25 m/s to rest in 40 m. Average braking force?</p><details><summary>Show solution</summary><p>$a=v^2/2s=7.8$ m/s²; $F=9375$ N.</p></details></div>
</div>
''', ['d2-2'])

add('d2-4', 'Foundation', r'''
<p>Energy is the most useful bookkeeping idea in science: it's conserved, it changes form, and tracking it often solves problems far faster than forces do. It also connects mechanics to heat, chemistry, electricity and biology.</p>
<h2>Core ideas</h2>
<h3>Work</h3>
<p>Work is force times displacement along the force: $W=\mathbf F\cdot\mathbf d=Fd\cos\theta$, or $W=\int\mathbf F\cdot d\mathbf r$ when the force varies. Unit: joule. Carrying a box horizontally at constant speed does no work on it (force perpendicular to motion).</p>
<h3>Kinetic energy and the work–energy theorem</h3>
$$KE=\tfrac12mv^2\qquad W_{\text{net}}=\Delta KE$$
<p>Doubling speed quadruples kinetic energy, so stopping distance quadruples too.</p>
<h3>Potential energy</h3>
<p>For <b>conservative</b> forces (gravity, springs, electrostatics), work depends only on the endpoints, so you can define a potential energy with $F=-\frac{dU}{dx}$:</p>
<ul><li>Gravity near Earth: $U=mgh$. In general: $U=-\frac{GMm}{r}$.</li>
<li>Spring: $U=\frac12kx^2$.</li></ul>
<p>Force points "downhill" on the potential energy curve. Minima are stable equilibria; maxima are unstable. Reading $U(x)$ graphs is a skill used from molecular bonds to orbits.</p>
<h3>Conservation of energy</h3>
<p>With only conservative forces, $KE+U$ is constant. With friction or drag, mechanical energy turns into heat, but <b>total</b> energy is always conserved. It's one of the deepest laws we know (it follows from the laws of physics not changing over time, by Noether's theorem).</p>
<h3>Power and efficiency</h3>
<p>Power $P=\frac{dW}{dt}=\mathbf F\cdot\mathbf v$; unit watt. Efficiency = useful output / input. A human at rest runs at about 100 W; a sprinter peaks at ~2 kW; a car engine ~100 kW. A typical petrol engine converts only ~25–35% of fuel energy into motion.</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A roller coaster starts at rest 40 m high. Speed at a point 15 m high (no friction)?</p>
<p>$mg(40)=mg(15)+\frac12mv^2\Rightarrow v=\sqrt{2g\cdot25}=22.1$ m/s. No forces, no angles, and the track's shape doesn't matter.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A spring ($k=500$ N/m) compressed 0.1 m launches a 0.2 kg ball. Launch speed?</p><details><summary>Show solution</summary><p>$\frac12(500)(0.01)=2.5$ J $=\frac12(0.2)v^2\Rightarrow v=5$ m/s.</p></details></div>
<div class="prob"><p>How much work to lift a 20 kg box 1.5 m? Average power if done in 3 s?</p><details><summary>Show solution</summary><p>$294$ J; $98$ W.</p></details></div>
<div class="prob"><p>A 1000 kg car going 30 m/s skids to a stop. Where did the kinetic energy go, and how much?</p><details><summary>Show solution</summary><p>450 kJ, into heat in the tyres, road and brakes (and a little sound).</p></details></div>
<div class="prob"><p>$U(x)=x^4-2x^2$. Find equilibria and classify them.</p><details><summary>Show solution</summary><p>$U'=4x^3-4x=0$: $x=0,\pm1$. $U''=12x^2-4$: at 0 it's $-4$ (unstable), at $\pm1$ it's $8$ (stable). A double well.</p></details></div>
</div>
''', ['d2-3', 'd1-12'])

add('d2-5', 'Foundation', r'''
<p>Momentum is mass in motion, and in an isolated system it's always conserved. That makes it the key to collisions, explosions, rocket propulsion and recoil, situations where forces are too brief and violent to track directly.</p>
<h2>Core ideas</h2>
<h3>Momentum and impulse</h3>
<p>$\mathbf p=m\mathbf v$. Newton's second law in its original form: $\mathbf F=\frac{d\mathbf p}{dt}$. Integrate over a collision: <b>impulse</b> $\mathbf J=\int\mathbf F\,dt=\Delta\mathbf p$. The same change in momentum over a longer time means a smaller force: airbags, crumple zones, bending your knees when landing.</p>
<h3>Conservation of momentum</h3>
<p>Internal forces come in Newton's-third-law pairs and cancel, so with no external force, total momentum is constant. (Deeper reason: the laws of physics are the same everywhere in space.)</p>
<h3>Collisions</h3>
<ul><li><b>Elastic:</b> momentum and kinetic energy conserved (billiard balls, approximately; gas molecules). In 1D:
$$v_1'=\frac{m_1-m_2}{m_1+m_2}v_1+\frac{2m_2}{m_1+m_2}v_2$$ (and symmetric for $v_2'$).</li>
<li><b>Inelastic:</b> momentum conserved, some KE becomes heat, sound, deformation.</li>
<li><b>Perfectly inelastic:</b> objects stick together; maximum KE loss.</li></ul>
<p>The coefficient of restitution $e$ = relative speed after ÷ before: 1 for elastic, 0 for sticking.</p>
<h3>Centre of mass</h3>
<p>$\mathbf R=\frac{\sum m_i\mathbf r_i}{\sum m_i}$. The centre of mass moves as if all mass and all external force were concentrated there, regardless of internal motion. A diver's centre of mass follows a parabola however they twist.</p>
<h3>Rockets</h3>
<p>A rocket pushes exhaust backward and is pushed forward. The Tsiolkovsky equation: $\Delta v=v_e\ln\frac{m_0}{m_f}$. The logarithm is brutal: to double $\Delta v$ you must square the mass ratio, which is why rockets are mostly fuel and use stages.</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A 0.01 kg bullet at 400 m/s embeds in a 2 kg wooden block hanging from strings (a ballistic pendulum). How high does the block swing?</p>
<p>Collision (momentum): $V=\frac{0.01\times400}{2.01}=1.99$ m/s. Swing (energy): $h=\frac{V^2}{2g}=0.20$ m. Note that over 99% of the bullet's kinetic energy is lost in the collision, so energy conservation across the collision would be wrong.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 60 kg skater throws a 2 kg ball forward at 15 m/s while standing still. Her recoil speed?</p><details><summary>Show solution</summary><p>$2\times15/60=0.5$ m/s backward.</p></details></div>
<div class="prob"><p>A ball (equal mass) moving at 3 m/s hits an identical stationary ball head-on, elastically. Velocities after?</p><details><summary>Show solution</summary><p>They swap: the first stops, the second moves at 3 m/s (Newton's cradle).</p></details></div>
<div class="prob"><p>A 0.15 kg ball at 40 m/s is hit back at 50 m/s; contact lasts 1 ms. Average force?</p><details><summary>Show solution</summary><p>$\Delta p=0.15\times90=13.5$ kg·m/s; $F=13{,}500$ N.</p></details></div>
<div class="prob"><p>A rocket with exhaust speed 3 km/s needs $\Delta v=9$ km/s. Required mass ratio?</p><details><summary>Show solution</summary><p>$e^3\approx20$: 95% of launch mass must be propellant (single stage).</p></details></div>
</div>
''', ['d2-4'])

add('d2-6', 'Core', r'''
<p>Rotation has its own version of every linear concept: angle for position, torque for force, moment of inertia for mass, angular momentum for momentum. It governs wheels, motors, robot joints, gyroscopes, spinning planets and molecules.</p>
<h2>Core ideas</h2>
<h3>The dictionary</h3>
<table><tr><th>Linear</th><th>Rotational</th></tr>
<tr><td>position $x$</td><td>angle $\theta$ (rad)</td></tr>
<tr><td>velocity $v$</td><td>angular velocity $\omega=d\theta/dt$</td></tr>
<tr><td>acceleration $a$</td><td>angular acceleration $\alpha$</td></tr>
<tr><td>mass $m$</td><td>moment of inertia $I=\sum m_ir_i^2$</td></tr>
<tr><td>force $F$</td><td>torque $\tau=rF\sin\phi$; $\boldsymbol\tau=\mathbf r\times\mathbf F$</td></tr>
<tr><td>$F=ma$</td><td>$\tau=I\alpha$</td></tr>
<tr><td>$KE=\frac12mv^2$</td><td>$KE=\frac12I\omega^2$</td></tr>
<tr><td>$p=mv$</td><td>$L=I\omega$; $\mathbf L=\mathbf r\times\mathbf p$</td></tr>
<tr><td>power $Fv$</td><td>power $\tau\omega$</td></tr></table>
<p>Link between them for a point at radius $r$: $v=r\omega$, $a_t=r\alpha$.</p>
<h3>Moment of inertia</h3>
<p>Resistance to angular acceleration depends on how far mass is from the axis. Solid disc $\frac12MR^2$; ring $MR^2$; solid sphere $\frac25MR^2$; rod about its centre $\frac1{12}ML^2$, about its end $\frac13ML^2$. <b>Parallel axis theorem:</b> $I=I_{cm}+Md^2$.</p>
<h3>Torque and statics</h3>
<p>Torque is the turning effect of a force: bigger with a longer lever arm (why door handles are far from the hinges). For equilibrium: $\sum\mathbf F=0$ and $\sum\boldsymbol\tau=0$ about <em>any</em> point. Choose the point that eliminates the most unknowns.</p>
<h3>Rolling</h3>
<p>Rolling without slipping: $v=R\omega$, and $KE=\frac12Mv^2+\frac12I\omega^2$. Down a ramp, a solid sphere beats a disc, which beats a hoop: less of their energy is tied up in spinning.</p>
<h3>Angular momentum conservation</h3>
<p>With no external torque, $L$ is constant. A skater pulling in their arms reduces $I$, so $\omega$ rises. Pulsars spin hundreds of times a second because a collapsing star shrank enormously. Gyroscopes and spinning satellites resist changes to their axis; a torque makes the axis <b>precess</b> instead of tipping.</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A motor applies 2 N·m to a 5 kg solid disc of radius 0.2 m. Time to reach 300 rpm from rest?</p>
<p>$I=\frac12(5)(0.04)=0.1$ kg·m². $\alpha=20$ rad/s². $300$ rpm $=31.4$ rad/s. $t=1.57$ s.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 4 m uniform plank (20 kg) rests on supports at its ends. A 60 kg person stands 1 m from the left end. Forces at each support?</p><details><summary>Show solution</summary><p>Torques about the left: $R\cdot4=60g\cdot1+20g\cdot2\Rightarrow R=25g=245$ N. Left $=80g-25g=55g=540$ N.</p></details></div>
<div class="prob"><p>Which reaches the bottom of a ramp first: a solid ball or a hollow ball of equal mass and radius?</p><details><summary>Show solution</summary><p>Solid: $v^2=\frac{2gh}{1+I/MR^2}$, and $I/MR^2$ is 2/5 for solid vs 2/3 for hollow.</p></details></div>
<div class="prob"><p>A skater spins at 2 rev/s with $I=4$ kg·m², then pulls in to $I=1.6$. New spin rate? What happened to kinetic energy?</p><details><summary>Show solution</summary><p>5 rev/s. KE rises by a factor 2.5; the skater's muscles did work pulling the arms in.</p></details></div>
<div class="prob"><p>Find $I$ of a rod (mass $M$, length $L$) about one end using the parallel axis theorem.</p><details><summary>Show solution</summary><p>$\frac1{12}ML^2+M(L/2)^2=\frac13ML^2$.</p></details></div>
</div>
''', ['d2-5', 'd1-18'])

add('d2-7', 'Core', r'''
<p>Gravity shapes the universe at large scales: it holds planets in orbit, sets the tides and the structure of galaxies, and determines how much fuel a mission to Mars needs. Newton's law of gravitation plus his laws of motion explain all of Kepler's observations.</p>
<h2>Core ideas</h2>
<h3>Newton's law of gravitation</h3>
$$F=\frac{GMm}{r^2},\qquad G=6.674\times10^{-11}\ \text{N}\cdot\text{m}^2/\text{kg}^2$$
<p>Every mass attracts every other. A spherically symmetric body acts as if all its mass were at its centre. At Earth's surface, $g=GM_E/R_E^2\approx9.81$ m/s². Potential energy $U=-\frac{GMm}{r}$ (zero at infinity, negative when bound).</p>
<h3>Circular orbits</h3>
<p>Gravity provides the centripetal force: $\frac{GMm}{r^2}=\frac{mv^2}{r}\Rightarrow v=\sqrt{\frac{GM}{r}}$. Low Earth orbit: ~7.8 km/s, 90 minutes per lap. Astronauts are weightless because they're in continuous free fall, not because gravity vanishes (it's ~90% as strong up there).</p>
<p>Escape speed: $v_{esc}=\sqrt{2GM/r}=\sqrt2\,v_{circ}$ (11.2 km/s from Earth's surface).</p>
<div class="viz" data-viz="orbit"></div>
<h3>Kepler's laws</h3>
<ol><li>Orbits are ellipses with the central body at one focus.</li>
<li>A line from the Sun to a planet sweeps equal areas in equal times (conservation of angular momentum: faster when closer).</li>
<li>$T^2\propto a^3$; precisely, $T^2=\frac{4\pi^2}{GM}a^3$ with $a$ the semi-major axis.</li></ol>
<p>Kepler's third law is how we weigh things in the sky: measure an orbit's size and period, get the central mass. That's how we know the mass of the Sun, of exoplanet hosts, and of the black hole at our galaxy's centre (~4 million solar masses).</p>
<h3>Orbital energy</h3>
<p>Specific energy $\varepsilon=\frac{v^2}{2}-\frac{GM}{r}=-\frac{GM}{2a}$. Negative: bound ellipse. Zero: parabolic escape. Positive: hyperbolic flyby. The vis-viva equation $v^2=GM\left(\frac2r-\frac1a\right)$ gives the speed anywhere on an orbit.</p>
<h3>Tides and fields</h3>
<p>Tides come from the <em>difference</em> in the Moon's pull across Earth's diameter. The gravitational field $\mathbf g=-\nabla\Phi$ satisfies Gauss's law, just like the electric field. Einstein later replaced the force picture with curved spacetime (general relativity), needed for GPS accuracy and black holes.</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>What altitude gives a geostationary orbit (period 23.93 h)?</p>
<p>$r^3=\frac{GM_ET^2}{4\pi^2}=\frac{(3.986\times10^{14})(86164)^2}{39.48}\Rightarrow r=42{,}164$ km. Altitude $=r-R_E\approx35{,}786$ km.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>The Moon orbits at 384,000 km with period 27.3 days. Estimate Earth's mass.</p><details><summary>Show solution</summary><p>$M=\frac{4\pi^2r^3}{GT^2}=\frac{39.48\times5.66\times10^{25}}{6.674\times10^{-11}\times5.56\times10^{12}}\approx6.0\times10^{24}$ kg.</p></details></div>
<div class="prob"><p>How does $g$ at 2 Earth radii from the centre compare with the surface?</p><details><summary>Show solution</summary><p>1/4, so ~2.45 m/s².</p></details></div>
<div class="prob"><p>Mars is 1.52 AU from the Sun. Its year in Earth years?</p><details><summary>Show solution</summary><p>$1.52^{1.5}=1.87$ years.</p></details></div>
<div class="prob"><p>Escape speed from the Moon ($M=7.35\times10^{22}$ kg, $R=1737$ km)?</p><details><summary>Show solution</summary><p>$\sqrt{2GM/R}=2.38$ km/s.</p></details></div>
</div>
''', ['d2-6', 'd2-4'])

add('d2-8', 'Foundation', r'''
<p>Anything pulled back toward equilibrium by a force proportional to its displacement oscillates sinusoidally. That covers pendulums, springs, atoms in crystals, molecular vibrations, LC circuits, MEMS sensors, building sways and, approximately, almost any system near a stable equilibrium.</p>
<h2>Core ideas</h2>
<h3>Simple harmonic motion</h3>
<p>$F=-kx$ gives $m\ddot x=-kx$, i.e. $\ddot x+\omega_0^2x=0$ with $\omega_0=\sqrt{k/m}$. Solution: $x(t)=A\cos(\omega_0t+\phi)$. Period $T=2\pi\sqrt{m/k}$, independent of amplitude (isochronism).</p>
<p>Energy sloshes between kinetic and potential: $E=\frac12kA^2$ constant. Speed is greatest at the centre, zero at the extremes.</p>
<h3>Why it's everywhere</h3>
<p>Expand any potential around a minimum: $U(x)\approx U(x_0)+\frac12U''(x_0)(x-x_0)^2$. The linear term vanishes at a minimum, so small oscillations always feel an effective spring with $k=U''(x_0)$. That's why SHM describes vibrating molecules (infrared spectroscopy measures these frequencies) and why quantum mechanics spends so much time on the harmonic oscillator.</p>
<h3>Pendulum</h3>
<p>For small angles, $\sin\theta\approx\theta$, so $\ddot\theta+\frac{g}{\ell}\theta=0$ and $T=2\pi\sqrt{\ell/g}$. At large amplitudes the period grows (about 7% longer at 45°).</p>
<h3>Damping and driving</h3>
<p>Add friction ∝ velocity: $\ddot x+2\zeta\omega_0\dot x+\omega_0^2x=\frac{F}{m}\cos\omega t$. The damping ratio $\zeta$ sets the character: $\zeta&lt;1$ decays while oscillating, $\zeta=1$ returns fastest without overshoot, $\zeta&gt;1$ creeps back. Driven near $\omega_0$ with light damping, the amplitude grows large: <b>resonance</b>. The quality factor $Q\approx\frac{1}{2\zeta}$ measures sharpness: a quartz watch crystal has $Q\sim10^4$–$10^5$.</p>
<div class="viz" data-viz="oscillator"></div>
<h3>Coupled oscillators and normal modes</h3>
<p>Two pendulums joined by a spring have two <b>normal modes</b>: swinging together, and swinging opposite. Any motion is a mix. Finding normal modes is an eigenvalue problem, and the same maths describes molecular vibrations, phonons in solids and the modes of a bridge.</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A 0.5 kg mass on a spring ($k=200$ N/m) is pulled 4 cm and released. Period, max speed, max acceleration?</p>
<p>$\omega_0=20$ rad/s, $T=0.314$ s. $v_{max}=A\omega_0=0.8$ m/s. $a_{max}=A\omega_0^2=16$ m/s².</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How long must a pendulum be to have a 2 s period?</p><details><summary>Show solution</summary><p>$\ell=g(T/2\pi)^2=0.994$ m.</p></details></div>
<div class="prob"><p>If you double the mass on a spring, what happens to the period?</p><details><summary>Show solution</summary><p>Multiplied by $\sqrt2$.</p></details></div>
<div class="prob"><p>An oscillator's amplitude halves every 10 cycles. Roughly what's its Q?</p><details><summary>Show solution</summary><p>Amplitude decays as $e^{-\pi n/Q}$ over $n$ cycles: $e^{-10\pi/Q}=0.5\Rightarrow Q=10\pi/\ln2\approx45$.</p></details></div>
<div class="prob"><p>A molecule's bond acts like a spring with $k=500$ N/m and reduced mass $1.6\times10^{-27}$ kg. Vibration frequency?</p><details><summary>Show solution</summary><p>$f=\frac{1}{2\pi}\sqrt{k/\mu}=8.9\times10^{13}$ Hz, in the infrared.</p></details></div>
</div>
''', ['d2-3', 'd1-32'])

add('d2-9', 'Core', r'''
<p>A wave carries energy and information without carrying matter: ripples, sound, seismic waves, vibrations in a guitar string. Acoustics is the physics of sound, important for ultrasound imaging, sonar, noise control and audio engineering.</p>
<h2>Core ideas</h2>
<h3>Describing waves</h3>
<p>A travelling sinusoidal wave: $y(x,t)=A\sin(kx-\omega t)$, with wavenumber $k=2\pi/\lambda$ and angular frequency $\omega=2\pi f$. Wave speed $v=f\lambda=\omega/k$. Transverse waves (string, light) oscillate perpendicular to travel; longitudinal waves (sound) oscillate along it.</p>
<p>All of them obey the wave equation $\frac{\partial^2y}{\partial t^2}=v^2\frac{\partial^2y}{\partial x^2}$. Speed depends on the medium: $v=\sqrt{T/\mu}$ on a string, $v=\sqrt{B/\rho}$ for sound (bulk modulus over density): ~343 m/s in air, ~1480 m/s in water, ~5000 m/s in steel.</p>
<h3>Superposition and interference</h3>
<p>Waves add. In phase: constructive (louder); half a wavelength out: destructive (quieter). Noise-cancelling headphones play the inverted sound. Two slightly different frequencies make <b>beats</b> at the difference frequency, used to tune instruments.</p>
<h3>Standing waves</h3>
<p>Waves reflecting between fixed ends interfere to form standing waves with fixed nodes. Only certain wavelengths fit: $\lambda_n=2L/n$, giving harmonics $f_n=nv/2L$. This quantisation by boundary conditions is the same idea that quantises electron energies in atoms.</p>
<div class="viz" data-viz="standing"></div>
<h3>Sound</h3>
<p>Sound is a pressure wave. Intensity $I$ (W/m²) is measured in decibels: $\beta=10\log_{10}(I/I_0)$, $I_0=10^{-12}$ W/m². Every +10 dB is 10× the intensity; the ear perceives roughly +10 dB as "twice as loud". Pitch is frequency (humans hear ~20 Hz–20 kHz); timbre comes from the mix of harmonics.</p>
<h3>Doppler effect</h3>
<p>A moving source or observer shifts the frequency: $f'=f\frac{v+v_o}{v-v_s}$ (signs for approaching). Used in Doppler ultrasound (blood flow), radar speed guns, and measuring the expansion of the universe (with light).</p>
<h3>Reflection, impedance and ultrasound</h3>
<p>At a boundary between media, part of a wave reflects. The reflected fraction depends on the mismatch in <b>acoustic impedance</b> $Z=\rho v$: $R=\left(\frac{Z_2-Z_1}{Z_2+Z_1}\right)^2$. Ultrasound imaging times echoes from tissue boundaries; gel removes the air gap (air–skin mismatch would reflect almost everything).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 440 Hz tone in air: wavelength?</p><details><summary>Show solution</summary><p>$343/440=0.78$ m.</p></details></div>
<div class="prob"><p>A 0.65 m guitar string has fundamental 196 Hz. Wave speed? Frequency of the third harmonic?</p><details><summary>Show solution</summary><p>$v=2Lf=255$ m/s. $588$ Hz.</p></details></div>
<div class="prob"><p>How many times more intense is 90 dB than 60 dB?</p><details><summary>Show solution</summary><p>$10^3=1000$ times.</p></details></div>
<div class="prob"><p>An ambulance siren at 700 Hz approaches at 25 m/s. What frequency do you hear?</p><details><summary>Show solution</summary><p>$700\times\frac{343}{343-25}=755$ Hz.</p></details></div>
<div class="prob"><p>Two tuning forks, 440 and 444 Hz. Beat frequency?</p><details><summary>Show solution</summary><p>4 Hz.</p></details></div>
</div>
''', ['d2-8', 'd1-33'])

add('d2-10', 'Core', r'''
<p>Fluids (liquids and gases) flow, and their behaviour governs blood circulation, aircraft lift, pipelines, weather, drug delivery, microfluidic lab-on-a-chip devices and cooling systems.</p>
<h2>Core ideas</h2>
<h3>Fluid statics</h3>
<p>Pressure is force per area, $P=F/A$, and acts equally in all directions. In a fluid at rest, pressure grows with depth: $P=P_0+\rho gh$ (every 10 m of water adds about 1 atm). <b>Pascal's principle:</b> pressure applied to an enclosed fluid transmits everywhere, which is how hydraulic jacks multiply force. <b>Archimedes:</b> the buoyant force equals the weight of fluid displaced.</p>
<h3>Continuity</h3>
<p>For incompressible flow, what goes in must come out: $A_1v_1=A_2v_2$. Narrow a pipe and the fluid speeds up (thumb over a hose).</p>
<h3>Bernoulli's equation</h3>
<p>Along a streamline in steady, incompressible, frictionless flow:</p>
$$P+\tfrac12\rho v^2+\rho gh=\text{constant}$$
<p>It's energy conservation per unit volume: where flow is faster, pressure is lower. Applications: Venturi flowmeters, carburettors, pitot tubes measuring airspeed. (Airplane lift is better explained by the wing deflecting air downward; Bernoulli describes the pressure field consistently with that.)</p>
<h3>Viscosity and the Reynolds number</h3>
<p>Viscosity $\mu$ is internal friction. In a pipe with viscous laminar flow, <b>Poiseuille's law</b>: $Q=\frac{\pi r^4\Delta P}{8\mu L}$. The $r^4$ is dramatic: narrowing an artery by 20% cuts flow by ~60% at the same pressure.</p>
<p>The <b>Reynolds number</b> $Re=\frac{\rho vL}{\mu}$ compares inertia to viscosity. Low $Re$ (≪ 1): smooth, reversible, viscosity-dominated flow, the world of bacteria and microfluidics, where coasting is impossible. High $Re$ (above ~2000–4000 in pipes): turbulence, with chaotic eddies and much more drag and mixing.</p>
<h3>Navier–Stokes</h3>
<p>The full equations: $\rho\left(\frac{\partial\mathbf v}{\partial t}+\mathbf v\cdot\nabla\mathbf v\right)=-\nabla P+\mu\nabla^2\mathbf v+\mathbf f$, with $\nabla\cdot\mathbf v=0$ for incompressible flow. Newton's second law for a fluid parcel. The nonlinear term $\mathbf v\cdot\nabla\mathbf v$ causes turbulence. Computational fluid dynamics (CFD) solves them numerically for engineering design.</p>
<h3>Drag</h3>
<p>At high $Re$: $F_D=\frac12\rho C_DAv^2$. At low $Re$, Stokes' law for a sphere: $F=6\pi\mu rv$, used to find terminal velocities of sedimenting cells and particles (centrifugation).</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Water flows at 2 m/s through a 4 cm pipe that narrows to 2 cm. Speed and pressure drop in the narrow section?</p>
<p>Area falls 4×, so $v_2=8$ m/s. $\Delta P=\frac12\rho(v_2^2-v_1^2)=\frac12(1000)(64-4)=30$ kPa.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Pressure at 30 m depth in seawater ($\rho=1025$)?</p><details><summary>Show solution</summary><p>$101+1025\times9.81\times30/1000\approx403$ kPa ≈ 4 atm.</p></details></div>
<div class="prob"><p>Reynolds number for a bacterium (1 µm, 30 µm/s) in water ($\mu=10^{-3}$ Pa·s)?</p><details><summary>Show solution</summary><p>$\frac{1000\times3\times10^{-5}\times10^{-6}}{10^{-3}}=3\times10^{-5}$. Deeply viscous.</p></details></div>
<div class="prob"><p>An ice cube (ρ = 917) floats in water. What fraction is submerged?</p><details><summary>Show solution</summary><p>917/1000 = 91.7%.</p></details></div>
<div class="prob"><p>By what factor does flow change if a vessel's radius drops by half (same pressure difference)?</p><details><summary>Show solution</summary><p>$(1/2)^4=1/16$.</p></details></div>
</div>
''', ['d2-4', 'd1-17'])
