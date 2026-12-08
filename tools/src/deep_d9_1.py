L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-1', 'Foundation', r'''
<p>A delivery company wants to know: if a parcel of insulin sits in a van at 35 °C, how long before it passes 25 °C? Nobody will run the experiment for every parcel, van and weather. Instead an engineer writes down a few equations, puts in a handful of numbers, and gets an answer in minutes that is good to perhaps 20%. That is engineering mathematics: not proving theorems, but turning a messy physical situation into a model that is simple enough to solve and accurate enough to decide something. This lesson builds the habits behind that skill: choosing what to ignore, writing balance equations, spotting that different systems share the same maths, linearising, and checking the answer before trusting it.</p>

<h2>Core ideas</h2>
<p>Every model is a deliberate simplification, and the art is deciding which simplifications are safe for the question being asked. The diagram shows the loop engineers go round: question, physics, assumptions, equations, solution, check against reality, and back again if the check fails.</p>

<h3>1. The modelling cycle</h3>
<ol><li><b>Define the question and the accuracy needed.</b> "Will the insulin be safe for 2 hours?" needs less precision than "what is the temperature at minute 37?"</li>
<li><b>Identify the governing physics.</b> Almost everything rests on a <em>conservation law</em> (mass, momentum, energy, charge: what goes in minus what comes out equals what accumulates) plus a <em>constitutive law</em> that describes a particular material or component (Hooke's law for springs, Ohm's law for resistors, Fourier's law for conduction).</li>
<li><b>State assumptions explicitly:</b> rigid, linear, steady, uniform temperature, no friction. Written down, they can be checked later.</li>
<li><b>Formulate and solve</b> the equations, analytically if possible, numerically otherwise.</li>
<li><b>Verify and validate.</b> Verification asks "did I solve the equations right?" (units, limiting cases, conservation). Validation asks "are they the right equations?" (compare with a measurement).</li></ol>

<h3>2. Building a model from a balance: the cooling parcel</h3>
<p>Treat the parcel as one lump with a single temperature $T$, mass $m$ and specific heat $c$ (energy needed to warm 1 kg by 1 K). Energy balance: the rate of change of stored energy equals heat flowing in. Heat flows across its surface area $A$ at a rate proportional to the temperature difference, with a heat transfer coefficient $h$ (W/m²·K) describing how well the air carries heat away:</p>
$$mc\frac{dT}{dt}=hA\,(T_\infty-T).$$
<p>Write $\theta=T-T_\infty$, the excess over surroundings. Then $\frac{d\theta}{dt}=-\frac{\theta}{\tau}$ with $\tau=\frac{mc}{hA}$, whose solution is $\theta=\theta_0e^{-t/\tau}$. The time constant $\tau$ has a clear meaning: big thermal mass ($mc$) means slow; big contact with the air ($hA$) means fast. After one $\tau$ the gap has shrunk to 37%, after three to 5%.</p>
<p><b>When is "one lump" allowed?</b> Inside the object heat must travel by conduction (conductivity $k$) over a length $L$; at the surface it leaves by convection. The ratio of internal resistance $\frac{L}{kA}$ to surface resistance $\frac{1}{hA}$ is the <b>Biot number</b> $Bi=\frac{hL}{k}$. If $Bi&lt;0.1$, internal resistance is tiny, the inside stays nearly uniform, and the lumped model is fine. This is the general pattern: a <em>dimensionless ratio</em> tells you which effect dominates and therefore which terms you may drop.</p>

<h3>3. Lumped versus distributed models</h3>
<p>A <b>lumped</b> model describes each component by a few numbers (one temperature, one position, one voltage) and gives ordinary differential equations (ODEs) in time. A <b>distributed</b> model keeps variation in space as well (temperature along a fin, deflection along a beam) and gives partial differential equations (PDEs), usually solved numerically by chopping space into many small lumps, which is exactly what finite-element software does. Start lumped; move to distributed only when the dimensionless check says internal gradients matter.</p>

<h3>4. One equation, many systems</h3>
<p>A mass $m$ on a spring $k$ with a damper $b$ and applied force $F$: Newton gives $m\ddot x+b\dot x+kx=F$. A series circuit with inductor $L$, resistor $R$, capacitor $C$ driven by voltage $V$: Kirchhoff's voltage law, written in terms of the charge $q$, gives $L\ddot q+R\dot q+\frac1Cq=V$. These are the <em>same equation</em> with renamed symbols. So mass behaves like inductance (both resist change in flow), the damper like a resistor (both dissipate energy), and the spring like a capacitor with $C=1/k$ (both store energy proportional to a displacement).</p>
<table><tr><th>Domain</th><th>Effort</th><th>Flow</th><th>Resistance</th><th>Capacitance</th><th>Inertance</th></tr>
<tr><td>Electrical</td><td>voltage</td><td>current</td><td>resistor</td><td>capacitor</td><td>inductor</td></tr>
<tr><td>Mechanical</td><td>force</td><td>velocity</td><td>damper</td><td>spring (compliance)</td><td>mass</td></tr>
<tr><td>Fluid</td><td>pressure</td><td>volume flow</td><td>pipe friction</td><td>tank, compliance</td><td>fluid inertia</td></tr>
<tr><td>Thermal</td><td>temperature</td><td>heat flow</td><td>thermal resistance</td><td>heat capacity</td><td>(none)</td></tr></table>
<p>Why does this work? Each domain has an "effort" that drives a "flow", elements that store energy and elements that dissipate it, and conservation laws that tie them together. The thermal row has no inertance because heat has no momentum: it never overshoots, which is why a cooling parcel never undershoots room temperature. Learn the behaviour of one second-order system (natural frequency $\omega_n=\sqrt{k/m}$, damping) and you understand a car suspension, a tuned circuit and a pressure sensor at once.</p>

<h3>5. Linearisation</h3>
<p>Most real laws are nonlinear: a pendulum obeys $\ddot\theta=-\frac gL\sin\theta$, drag grows as $v^2$, a diode's current is exponential in voltage. Near an operating point $x_0$, the first-order Taylor expansion $f(x)\approx f(x_0)+f'(x_0)(x-x_0)$ replaces the curve by its tangent line. The resulting linear equations can be solved exactly, superposed, and analysed with linear algebra and Laplace transforms. The price: the model is only valid close to $x_0$, so always check how far you can stray. For the pendulum, $\sin\theta\approx\theta$ is 2% wrong at 20° and 10% wrong at about 44°.</p>

<h3>6. Estimate first, check always</h3>
<p>Before detailed work, do an order-of-magnitude estimate so you will recognise a wrong answer. After it, run checks: do the units balance; do limiting cases make sense (what if $h\to0$? the parcel never cools); is energy conserved; does halving the time step in a simulation change the answer (convergence)? Then ask which inputs matter: a <b>sensitivity analysis</b> varies each input by, say, 10% and sees how much the output moves. Uncertain inputs can be pushed through the model many times with random values (Monte Carlo) to get a spread of outcomes, and a <b>safety factor</b> covers what remains unknown.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a cooling cup of coffee</b>
<p>0.3 kg of coffee ($c=4186$ J/kg·K) at 90 °C in a 20 °C room, exposed area 0.03 m², $h=10$ W/m²·K. How long to reach 60 °C?</p>
<p>$\tau=\frac{mc}{hA}=\frac{0.3\times4186}{10\times0.03}=\frac{1256}{0.3}\approx4190$ s, about 70 minutes. The excess must fall from 70 K to 40 K: $t=\tau\ln\frac{70}{40}=4190\times0.560\approx2350$ s, about 39 minutes.</p>
<p>Validation: real coffee in an open mug reaches 60 °C in perhaps 15 to 20 minutes. The model is too slow because it ignored evaporation from the surface, which carries away a lot of heat. The mismatch tells you which physics to add.</p></div>
<div class="ex"><b>Example 2: using an analogy</b>
<p>A 2 kg mass on a spring of 800 N/m. Find its natural frequency, and the capacitor that plays the spring's role in an electrical analogue with a 2 H inductor.</p>
<p>$\omega_n=\sqrt{k/m}=\sqrt{400}=20$ rad/s, so $f=20/2\pi\approx3.2$ Hz. The analogue has $L=2$ H and $C=1/k=1/800=1.25$ mF; check $\omega_n=1/\sqrt{LC}=1/\sqrt{2\times0.00125}=1/0.05=20$ rad/s. Same answer, as it must be.</p></div>
<div class="ex"><b>Example 3: linearising a square-root law</b>
<p>Flow out of a tank's hole goes as $Q=k\sqrt{H}$. Linearise about $H_0=4$ m with $k=0.01$.</p>
<p>$Q(4)=0.02$ m³/s; $\frac{dQ}{dH}=\frac{k}{2\sqrt H}=\frac{0.01}{4}=0.0025$. So $Q\approx0.02+0.0025(H-4)$. At $H=5$: linear gives 0.0225, exact $0.01\sqrt5=0.02236$, an error of 0.6%. At $H=1$: linear gives 0.0125 against exact 0.01, a 25% error. Good near the operating point, poor far from it.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Hidden assumptions.</b> If you do not write them down you cannot tell when they fail.</li>
<li><b>Using a linearised model far from its operating point.</b> Check the error at the edges of the range you care about.</li>
<li><b>Confusing verification with validation.</b> A perfectly solved wrong equation is still wrong.</li>
<li><b>Mixing units</b> (mm with m, kJ with J). Carry units through every line.</li>
<li><b>Trusting a simulation that has not been checked for convergence</b> or against one simple hand calculation.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What does the Biot number compare, and why does a small value justify a lumped model?</li>
<li>Why is a spring analogous to a capacitor rather than to a resistor?</li>
<li>Why does the thermal domain have no inertance?</li>
<li>What does linearisation buy you, and what does it cost?</li>
<li>Name three checks you would run on a model's answer before trusting it.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A steel ball ($k=50$ W/m·K, radius 1 cm) cools in air with $h=20$ W/m²·K. Is a lumped model OK? (Use $L=V/A=r/3$.)</p><details><summary>Show solution</summary><p>$L=0.0033$ m, $Bi=20\times0.0033/50\approx0.0013\ll0.1$: yes, the ball stays nearly uniform in temperature.</p></details></div>
<div class="prob"><p>Which mechanical element is analogous to a capacitor in the force–velocity analogy, and why?</p><details><summary>Show solution</summary><p>A spring: both store energy in proportion to an accumulated quantity (displacement for the spring, charge for the capacitor), with $C\leftrightarrow1/k$.</p></details></div>
<div class="prob"><p>Linearise $f(x)=\sqrt x$ around $x=4$ and estimate $\sqrt{4.4}$.</p><details><summary>Show solution</summary><p>$f\approx2+\frac14(x-4)$, so $\sqrt{4.4}\approx2.1$ (exact 2.098).</p></details></div>
<div class="prob"><p>A sensor housing has $\tau=120$ s. It starts at 20 °C and is put into 80 °C air. Temperature after 4 minutes?</p><details><summary>Show solution</summary><p>$t/\tau=2$; gap $=60e^{-2}=8.1$ K, so $T\approx71.9$ °C.</p></details></div>
<div class="prob"><p>A parcel's time constant doubles if its mass doubles. What happens to $\tau$ if $h$ doubles because the van's fan is switched on?</p><details><summary>Show solution</summary><p>$\tau=mc/(hA)$ halves: the parcel heats up twice as fast.</p></details></div>
<div class="prob"><p>A pendulum is modelled with $\sin\theta\approx\theta$. What is the error at 30°?</p><details><summary>Show solution</summary><p>$\theta=0.5236$ rad, $\sin\theta=0.5$; error $0.0236/0.5\approx4.7\%$.</p></details></div>
<div class="prob"><p>An RLC circuit has $L=10$ mH, $C=1$ µF. What is its natural frequency in Hz? What mass–spring pair with $m=1$ kg has the same $\omega_n$?</p><details><summary>Show solution</summary><p>$\omega_n=1/\sqrt{10^{-2}\times10^{-6}}=1/10^{-4}=10{,}000$ rad/s, about 1.6 kHz. Needs $k=m\omega_n^2=10^8$ N/m.</p></details></div>
<div class="prob"><p>Your simulation of a cooling part gives 412 s with a 1 s time step and 380 s with a 0.5 s step. What do you conclude?</p><details><summary>Show solution</summary><p>The result is not converged: halving the step changed it by 8%. Keep refining (0.25 s, 0.125 s) until the change is well below the accuracy you need.</p></details></div>
</div>
''', ['d1-32', 'd1-19'])
