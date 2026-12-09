L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-11', 'Core', r'''
<p>Large buildings circulate chilled water through hundreds of metres of pipe. Fitting the pumps with variable-speed drives and slowing them by just 20% when demand is low cuts their electricity use roughly in half. Why should a modest slowdown save so much? Because the energy a pump spends goes mostly into overcoming friction, and friction in turbulent pipe flow grows with the square of speed, so power grows with the cube. <b>Fluid systems</b> engineering is about such relationships: how pipes, pumps, valves and nozzles move liquids and gases, from city water networks and hydraulic excavators to ventilators, infusion pumps and microfluidic chips.</p>

<h2>Core ideas</h2>
<p>A pump and the piping it feeds strike a bargain: the pump offers less pressure as flow increases, while the piping demands more pressure as flow increases. The figure shows the two curves, and the system settles where they cross.</p>

<h3>1. Energy in "head": the extended Bernoulli equation</h3>
<p>Bernoulli's equation says that along a streamline in an ideal fluid, pressure energy, kinetic energy and potential energy add to a constant. Engineers divide every term by $\rho g$ (density times gravity), which turns each into a height in metres called <b>head</b>: the height of a column of the fluid with the same energy per unit weight. Then they add what real systems have, energy put in by a pump and energy lost to friction:</p>
$$\frac{P_1}{\rho g}+\frac{v_1^2}{2g}+z_1+h_{pump}=\frac{P_2}{\rho g}+\frac{v_2^2}{2g}+z_2+h_{losses}.$$
<p>Head is convenient because it is independent of the fluid's density: a pump rated at 30 m of head lifts water, oil or milk 30 m (though the pressure it produces, $\rho gH$, differs). The hydraulic power delivered to the fluid is $P=\rho gQH$, where $Q$ is the volume flow rate.</p>

<h3>2. Laminar and turbulent flow</h3>
<p>Whether flow is smooth or chaotic depends on the <b>Reynolds number</b> $Re=\frac{\rho vD}{\mu}$, the ratio of inertia (which tends to amplify disturbances) to viscosity $\mu$ (which damps them). In pipes, below about 2300 the flow is <b>laminar</b>: smooth layers sliding past each other. Above about 4000 it is <b>turbulent</b>, full of eddies. Water at 1 m/s in a 20 mm pipe has $Re=20{,}000$: almost all everyday pipe flow is turbulent, while blood in capillaries and flow in microchannels are laminar.</p>
<p>In laminar flow, a force balance on a cylinder of fluid in a pipe gives a parabolic velocity profile and the <b>Hagen–Poiseuille</b> law, $\Delta P=\frac{8\mu L}{\pi r^4}Q$. Pressure drop is proportional to flow, like Ohm's law, and inversely proportional to $r^4$: two powers because the area is $\pi r^2$, and two more because the typical velocity itself scales as $r^2$. (The pressure force on a core of fluid grows with its area, $r^2$, while the viscous drag holding it back grows with its surface, $r$, times the velocity gradient, about $v/r$; balancing them gives $v\propto r^2$.) Halving the radius multiplies resistance by 16, which is why a slightly narrowed artery matters so much.</p>
<!--fig-->

<h3>3. Friction losses in real pipes</h3>
<p>The general formula is <b>Darcy–Weisbach</b>:</p>
$$h_f=f\,\frac LD\,\frac{v^2}{2g},$$
<p>loss of head proportional to the pipe's length in diameters, $L/D$, and to the flow's kinetic energy per unit weight, $v^2/2g$. For laminar flow the friction factor is $f=64/Re$ (rearranging Hagen–Poiseuille gives exactly this). For turbulent flow, $f$ comes from the Moody chart or the Colebrook equation and depends on $Re$ and the wall's relative roughness; for ordinary pipes it is roughly 0.015–0.03 and changes only slowly. So in turbulent flow, head loss grows almost as $v^2$. Why squared? The eddies continually take kinetic energy from the mean flow and dissipate it as heat, and the amount available to take scales with the kinetic energy itself.</p>
<p>Fittings add <b>minor losses</b> $h=K\frac{v^2}{2g}$: a sharp entrance $K\approx0.5$, a 90° elbow about 0.3–1, a half-closed valve 5 or more. In a short pipe with many fittings these can exceed the pipe friction.</p>

<h3>4. Pumps, operating points and why speed control saves energy</h3>
<p>A <b>centrifugal pump</b> flings fluid outward with a spinning impeller. Its curve of head against flow falls: at zero flow it gives maximum head, and as flow rises more of its effort goes into moving fluid and less into pressure. The <b>system curve</b> rises: static lift plus losses proportional to $Q^2$. The pump settles at the <b>operating point</b> where the two meet, as in the figure. Throttling a valve steepens the system curve and moves the point to lower flow; slowing the pump lowers its curve.</p>
<p>The <b>affinity laws</b> tell how a pump scales with speed $N$. Fluid velocities in the impeller scale with tip speed, so $Q\propto N$. Head is kinetic energy per weight, so $H\propto v^2\propto N^2$. Power is $\rho gQH\propto N^3$. At 80% speed, power falls to $0.8^3=51\%$: that is the building example from the start (for systems without much static lift, which is true of closed loops).</p>
<p><b>Positive-displacement pumps</b> (gear, piston, peristaltic, syringe) trap and push a fixed volume each cycle, so flow is set by speed almost regardless of pressure: ideal for precise dosing and high pressures, and the reason they need relief valves. At a pump's inlet, pressure must stay above the liquid's vapour pressure by the margin the manufacturer specifies (the net positive suction head, NPSH); otherwise vapour bubbles form and collapse violently on the blades, eroding them: <b>cavitation</b>. Since the atmosphere can only push water up about 10.3 m, no pump can suck water from deeper than that, and in practice from much less.</p>

<h3>5. Hydraulics, pneumatics and water hammer</h3>
<p>Liquids are nearly incompressible, so pressure transmits force: $F=PA$. A 50 mm cylinder at 200 bar pushes about 39 kN, four tonnes, from a hose you can hold in your hand. Hydraulics drive excavators, presses and aircraft controls; pneumatics (compressed air) give fast, clean, lighter actuation, but air's compressibility makes precise positioning hard. Because liquid has momentum, closing a valve suddenly stops a moving column, and a pressure wave of size $\Delta P=\rho c\Delta v$ races back up the pipe, where $c$ is the speed of sound in the pipe, around 1000–1400 m/s. Stopping water moving at 2 m/s gives about 28 bar: <b>water hammer</b>, the bang you hear when a washing machine valve snaps shut. Slow-closing valves and accumulators prevent it.</p>

<h3>6. Microfluidics</h3>
<p>In channels 10–500 µm wide, $Re$ is far below 1. Flow is perfectly laminar, so two streams side by side do not mix except by slow diffusion, and surface tension dominates gravity. Each channel is a resistor obeying $\Delta P=R_{hyd}Q$ with $R=\frac{8\mu L}{\pi r^4}$ for round channels, so networks are designed with circuit rules. Lab-on-a-chip diagnostics, droplet systems for single-cell sequencing and organ-on-chip devices all rely on this predictability.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: sizing a pump</b>
<p>Water flows at 2 m/s through 100 m of 50 mm pipe ($f=0.02$) with fittings totalling $K=5$, lifting it 10 m. Head and shaft power for a 70% efficient pump?</p>
<p>$Re=\frac{1000\times2\times0.05}{0.001}=10^5$, turbulent. $\frac{v^2}{2g}=0.204$ m. Pipe friction $0.02\times2000\times0.204=8.2$ m; fittings $5\times0.204=1.0$ m; total $H=10+8.2+1.0=19.2$ m. Flow $Q=\frac\pi4(0.05)^2\times2=3.93$ L/s. Hydraulic power $1000\times9.81\times0.00393\times19.2=740$ W; shaft power $740/0.7\approx1.06$ kW.</p></div>
<div class="ex"><b>Example 2: slowing a circulation pump</b>
<p>A closed-loop pump gives 20 L/s at 25 m head drawing 7 kW at 1450 rpm. What happens at 1160 rpm?</p>
<p>Speed ratio 0.8: flow 16 L/s, head $25\times0.64=16$ m, power $7\times0.512=3.6$ kW. A 20% cut in flow halves the energy bill. Throttling a valve instead would keep the pump near full power.</p></div>
<!--fig-->
<div class="ex"><b>Example 3: a microfluidic channel</b>
<p>Water ($\mu=10^{-3}$ Pa·s) flows at 1 µL/min through a 2 cm channel of radius 50 µm. Pressure needed and Reynolds number?</p>
<p>$R=\frac{8\times10^{-3}\times0.02}{\pi(5\times10^{-5})^4}=8.2\times10^{12}$ Pa·s/m³. $Q=1.67\times10^{-11}$ m³/s, so $\Delta P=136$ Pa, a tiny pressure. Mean speed $Q/A=2.1$ mm/s and $Re=\frac{1000\times0.0021\times10^{-4}}{10^{-3}}=0.21$: deeply laminar.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Forgetting minor losses</b> in short systems with many fittings.</li>
<li><b>Using $f=64/Re$ in turbulent flow</b>, or a turbulent $f$ in laminar flow. Check $Re$ first.</li>
<li><b>Applying the affinity laws to a system dominated by static lift.</b> The pump must still provide the lift, so slowing it can stop flow entirely.</li>
<li><b>Placing a pump too far above its supply,</b> inviting cavitation.</li>
<li><b>Ignoring water hammer</b> when valves close quickly.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What does "head" mean physically, and why is it convenient?</li>
<li>Why does laminar resistance scale with $1/r^4$?</li>
<li>Why does turbulent head loss scale roughly with $v^2$?</li>
<li>Derive the affinity laws from how velocity scales with impeller speed.</li>
<li>Why can no pump lift water by suction more than about 10 m?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Water ($\mu=10^{-3}$ Pa·s) flows at 1 m/s in a 20 mm pipe. Laminar or turbulent?</p><details><summary>Show solution</summary><p>$Re=1000\times1\times0.02/0.001=20{,}000$: turbulent.</p></details></div>
<div class="prob"><p>Friction factor at $Re=1000$?</p><details><summary>Show solution</summary><p>Laminar: $f=64/1000=0.064$.</p></details></div>
<div class="prob"><p>In a turbulent pipe system with no static lift, flow doubles. How do head loss and pump power change (roughly)?</p><details><summary>Show solution</summary><p>Head loss ×4; power $\propto QH$: ×8.</p></details></div>
<div class="prob"><p>Shaft power to pump 10 L/s against 30 m head at 75% efficiency?</p><details><summary>Show solution</summary><p>$1000\times9.81\times0.01\times30/0.75=3.9$ kW.</p></details></div>
<div class="prob"><p>A microchannel's radius is halved. Factor change in hydraulic resistance?</p><details><summary>Show solution</summary><p>$R\propto r^{-4}$: 16 times larger.</p></details></div>
<div class="prob"><p>Water at 1.5 m/s in a pipe with wave speed 1200 m/s is stopped instantly. Pressure rise?</p><details><summary>Show solution</summary><p>$\Delta P=1000\times1200\times1.5=1.8$ MPa, 18 bar.</p></details></div>
<div class="prob"><p>Head loss through a valve with $K=5$ at 3 m/s?</p><details><summary>Show solution</summary><p>$5\times9/19.62=2.3$ m.</p></details></div>
<div class="prob"><p>A hydraulic press needs 100 kN from a 200 bar supply. Minimum piston diameter?</p><details><summary>Show solution</summary><p>$A=10^5/(2\times10^7)=0.005$ m²; $d=\sqrt{4A/\pi}=0.080$ m, 80 mm.</p></details></div>
</div>
''', ['d2-10', 'd9-1'])
