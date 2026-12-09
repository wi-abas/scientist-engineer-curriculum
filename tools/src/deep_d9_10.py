L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-10', 'Core', r'''
<p>Glass conducts heat quite well. A 4 mm pane, one square metre, with 20 °C between its two faces, would pass about 4 kW by conduction: a whole electric heater's worth through one window. Yet a real single-glazed window loses closer to 120 W. Where did the other 97% go? The answer is that the glass is not the main obstacle at all; thin layers of slow-moving air clinging to each side resist heat far more. Seeing that requires treating heat flow the way an electrician treats current, as a flow through resistances in series. <b>Heat transfer</b> gives engineers those tools: how fast heat moves by conduction, convection and radiation, and how to design insulation, heat sinks, heat exchangers and thermal processes.</p>

<h2>Core ideas</h2>
<p>Heat always flows from hot to cold, and its rate is proportional to the temperature difference driving it. The figure shows the three ways it travels: conduction through solids, convection carried by a moving fluid, and radiation as light.</p>

<h3>1. Conduction and thermal resistance</h3>
<p>In a solid, energetic atoms jostle their neighbours (and in metals, free electrons carry energy), so heat diffuses down the temperature gradient. <b>Fourier's law</b>: heat flux $q=-k\frac{dT}{dx}$, with thermal conductivity $k$ (W/m·K): about 400 for copper, 50 for steel, 0.8 for glass, 0.04 for foam insulation, 0.026 for still air. Through a slab of thickness $L$ and area $A$ with faces at temperatures differing by $\Delta T$, the steady flow is $\dot Q=kA\frac{\Delta T}{L}$.</p>
<p>Compare Ohm's law, $I=\Delta V/R$. Heat flow plays the role of current and temperature difference the role of voltage, so the slab has a <b>thermal resistance</b> $R=\frac{L}{kA}$ (K/W). The payoff is that all the circuit rules carry over: resistances in series add, parallel paths combine like parallel resistors, and $\dot Q=\Delta T/R_{total}$. For a pipe wall (a cylinder) the geometry gives $R=\frac{\ln(r_2/r_1)}{2\pi kL}$.</p>

<h3>2. Convection: why it depends on the flow</h3>
<p>When a fluid flows past a surface, the fluid touching the wall is at rest (it sticks), and a thin <b>boundary layer</b> of slow fluid forms. Heat must cross this layer mostly by conduction before the moving fluid sweeps it away. So the surface behaves as if covered by a film of still fluid of thickness $\delta$, and the heat flux is roughly $\frac{k_f}{\delta}\Delta T$. Engineers write this as <b>Newton's law of cooling</b>, $\dot Q=hA\Delta T$, with a heat transfer coefficient $h\approx k_f/\delta$ and resistance $R=\frac1{hA}$.</p>
<p>Faster flow thins the boundary layer and raises $h$; liquids conduct better than gases. Typical values in W/m²·K: still air 5–25, forced air 25–250, flowing water 100–10,000, boiling and condensation up to $10^5$ (the phase change carries huge latent heat). Since $h$ depends on speed, viscosity and geometry, it is predicted with dimensionless correlations. The <b>Nusselt number</b> $Nu=hL/k_f$ is the ratio of the length $L$ to the effective film thickness; it is correlated against the Reynolds number (flow speed relative to viscosity) and the Prandtl number (how fast momentum diffuses compared with heat). For turbulent flow in a pipe, Dittus–Boelter gives $Nu=0.023Re^{0.8}Pr^{0.4}$. For natural convection, where the flow is driven by warm fluid rising, $Nu$ depends on the Rayleigh number instead.</p>

<h3>3. Putting resistances together</h3>
<p>Now the window makes sense. Inside air film: $1/(8\times1)=0.125$ K/W. Glass: $0.004/(0.8\times1)=0.005$ K/W. Outside film, with wind: $1/(25\times1)=0.04$ K/W. Total 0.17 K/W, of which the glass is 3%. In any series chain, the largest resistance controls the flow, so effort should go there. Double glazing works because it adds a trapped layer of air (or argon) narrow enough that convection inside it is weak. Insulation works the same way: foam and wool are mostly air, divided into cells too small to circulate.</p>
<!--fig-->
<p>A surprise follows for thin pipes and wires. Wrapping insulation around a cylinder adds conduction resistance but also enlarges the outer surface, lowering the convection resistance. Below a <b>critical radius</b> $r_c=k/h$, the second effect wins and insulation <em>increases</em> heat loss. For a plastic coating ($k=0.2$) in still air ($h=10$), $r_c=20$ mm, so electrical insulation actually helps thin wires stay cool.</p>
<!--fig-->

<h3>4. Transient conduction: how long does heat take to arrive?</h3>
<p>When temperatures change with time, a key scale is the thermal diffusivity $\alpha=\frac{k}{\rho c}$ (m²/s): how well a material conducts heat compared with how much it must absorb to warm up. Heat diffuses a distance of order $\sqrt{\alpha t}$ in time $t$, so the time to heat through a thickness $L$ is about $L^2/\alpha$. The dimensionless <b>Fourier number</b> $Fo=\alpha t/L^2$ measures progress: once it is near 1, the heat has reached through. The square is the striking part: double the thickness and the time quadruples, which is why a large turkey takes so much longer than a small one. If the Biot number $Bi=hL/k$ is below 0.1, the object stays nearly uniform and the lumped model applies, $T-T_\infty=(T_0-T_\infty)e^{-t/\tau}$ with $\tau=\frac{\rho Vc}{hA}$. Otherwise the heat equation must be solved, with charts, series solutions or numerics.</p>

<h3>5. Radiation</h3>
<p>Every surface emits electromagnetic radiation, at a rate that rises with the fourth power of absolute temperature: $\dot Q=\varepsilon\sigma A(T_s^4-T_{sur}^4)$, with $\sigma=5.67\times10^{-8}$ W/m²·K⁴ and emissivity $\varepsilon$ from 0.05 (polished metal) to about 0.95 (paint, skin, glass). Near room temperature you can linearise: $T_s^4-T_{sur}^4\approx4T^3\Delta T$, giving an effective $h_{rad}=4\varepsilon\sigma T^3\approx6$ W/m²·K. That is the same size as natural convection, so radiation is never negligible in still air. At furnace temperatures the $T^4$ makes it dominant, and in vacuum (spacecraft, vacuum flasks) it is the only route, which is why flasks and satellites use shiny low-emissivity surfaces.</p>

<h3>6. Fins and heat exchangers</h3>
<p>When the convection resistance $1/(hA)$ is the bottleneck and $h$ cannot be raised, add area: <b>fins</b>. A fin only helps if heat can conduct along it, so its far end is cooler than its base and the outer parts contribute less. Long thin fins of poor conductors waste material, and fins packed too closely choke the airflow. Heat sinks balance these effects.</p>
<p>A <b>heat exchanger</b> passes heat from one flowing fluid to another through a wall. In <b>counter-flow</b>, the fluids run in opposite directions, so the hot fluid's exit meets the cold fluid's entry; the temperature difference stays fairly even along the length, and the cold fluid can leave hotter than the hot fluid leaves. In parallel flow the difference is huge at the inlet and tiny at the outlet, which wastes area. Design uses $\dot Q=UA\,\Delta T_{lm}$, where $U$ is the overall coefficient (one over the sum of resistances per area) and the log-mean temperature difference $\Delta T_{lm}=\frac{\Delta T_1-\Delta T_2}{\ln(\Delta T_1/\Delta T_2)}$ is the correct average of the end differences, since the gap shrinks exponentially along the exchanger.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: single versus double glazing</b>
<p>From the numbers above, a 1 m² single pane loses $20/0.17=118$ W with 20 K across it. Add a second pane and a 12 mm air gap with resistance about 0.17 K/W per square metre.</p>
<p>Total $0.125+0.005+0.17+0.005+0.04=0.345$ K/W, so $20/0.345=58$ W: roughly halved, and almost all of the improvement comes from the trapped air, none from the extra glass.</p></div>
<div class="ex"><b>Example 2: how long to cook through?</b>
<p>Meat has $\alpha\approx1.4\times10^{-7}$ m²/s. Estimate the time for heat to reach the centre of a 5 cm thick steak cooked from both sides.</p>
<p>Distance to the centre $L=0.025$ m; $t\sim L^2/\alpha=\frac{6.25\times10^{-4}}{1.4\times10^{-7}}\approx4500$ s, about an hour for the centre to approach the oven temperature. A 10 cm roast takes four times as long. (Searing a steak only needs heat to penetrate a few millimetres, hence minutes.)</p></div>
<div class="ex"><b>Example 3: radiating to the walls</b>
<p>A person with 1.8 m² of skin at 33 °C stands in a room whose walls are at 20 °C, $\varepsilon=0.95$. Radiated power?</p>
<p>$306^4-293^4=8.77\times10^9-7.37\times10^9=1.40\times10^9$ K⁴. $\dot Q=0.95\times5.67\times10^{-8}\times1.8\times1.40\times10^9\approx135$ W, more than a resting body's heat output of about 100 W. Clothes and warm walls matter.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Improving the wrong resistance.</b> Find the largest one in the chain first.</li>
<li><b>Using Celsius in the radiation law.</b> $T^4$ needs kelvin.</li>
<li><b>Treating $h$ as a material property.</b> It depends on the flow, geometry and fluid.</li>
<li><b>Using the arithmetic mean temperature difference</b> for heat exchangers with large temperature changes; use the log mean.</li>
<li><b>Applying the lumped model when $Bi&gt;0.1$.</b></li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a thin layer of air resist heat more than a pane of glass?</li>
<li>Why does faster flow raise the convection coefficient?</li>
<li>Why does heating-through time scale with thickness squared?</li>
<li>How can adding insulation to a thin wire increase its heat loss?</li>
<li>Why does counter-flow beat parallel flow in a heat exchanger?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 10 m² brick wall 0.2 m thick ($k=0.7$) has 15 K across its faces (ignore air films). Heat loss?</p><details><summary>Show solution</summary><p>$R=0.2/(0.7\times10)=0.0286$ K/W; $\dot Q=15/0.0286=525$ W.</p></details></div>
<div class="prob"><p>Add 50 mm of foam ($k=0.04$) to that wall. New heat loss?</p><details><summary>Show solution</summary><p>Foam $R=0.05/(0.04\times10)=0.125$ K/W; total 0.154 K/W; $\dot Q=98$ W, an 81% cut.</p></details></div>
<div class="prob"><p>Time constant of a 1 cm radius aluminium sphere ($\rho=2700$, $c=900$) in air with $h=20$?</p><details><summary>Show solution</summary><p>$V/A=r/3=0.00333$ m; $\tau=\frac{2700\times900\times0.00333}{20}=405$ s, about 7 minutes.</p></details></div>
<div class="prob"><p>Effective radiation coefficient for a black surface near 300 K?</p><details><summary>Show solution</summary><p>$4\sigma T^3=4\times5.67\times10^{-8}\times2.7\times10^7=6.1$ W/m²·K.</p></details></div>
<div class="prob"><p>Critical radius for insulation with $k=0.04$ in air with $h=10$? Does insulating a 1 mm radius wire with it reduce heat loss?</p><details><summary>Show solution</summary><p>$r_c=4$ mm. Below that, a thin layer increases heat loss; only beyond 4 mm outer radius does adding more start to reduce it.</p></details></div>
<div class="prob"><p>Hot oil cools from 90 to 50 °C while water warms from 20 to 40 °C. Find $\Delta T_{lm}$ for counter-flow and parallel flow.</p><details><summary>Show solution</summary><p>Counter: ends 50 and 30 K, $\Delta T_{lm}=20/\ln(5/3)=39.2$ K. Parallel: ends 70 and 10 K, $60/\ln7=30.8$ K. Counter-flow needs about 21% less area.</p></details></div>
<div class="prob"><p>A steel plate 2 cm thick ($k=50$) is cooled by air ($h=50$). Is a lumped model valid (use $L$ = half-thickness)?</p><details><summary>Show solution</summary><p>$Bi=50\times0.01/50=0.01&lt;0.1$: yes.</p></details></div>
<div class="prob"><p>A 4 kg turkey takes 3 hours. Roughly how long for a geometrically similar 8 kg turkey?</p><details><summary>Show solution</summary><p>Size scales as mass$^{1/3}$: $2^{1/3}=1.26$; time $\propto L^2$: $1.26^2=1.59$, so about 4.8 hours.</p></details></div>
</div>
''', ['d9-9', 'd1-33'])
