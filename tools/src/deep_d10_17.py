L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d10-17', 'Advanced', r'''
<p>A spacecraft is the only machine that must work perfectly for a decade with no maintenance, in a vacuum, swinging through hundreds of degrees of temperature, bathed in radiation that flips bits in its memory, after being shaken violently for eight minutes. And every kilogram competes with every other kilogram for a place on the rocket. Space systems engineering is the discipline of resolving that competition, and it is less about any single technology than about <b>budgets</b>: of mass, power, data, heat, propellant and risk. Change one and you change all the others, which is why the first thing a mission does is write them down.</p>

<h2>Core ideas</h2>
<p>We will see where the budgets come from, work through the three that constrain nearly every design, and then look at how a machine that cannot be repaired is made reliable.</p>

<h3>1. Why the rocket equation rules everything</h3>
<p>Momentum conservation for a vehicle expelling mass at exhaust speed $v_e$ gives $m\,dv=-v_e\,dm$, and integrating yields Tsiolkovsky's equation</p>
$$\Delta v=v_e\ln\frac{m_0}{m_f}=I_{sp}\,g_0\ln\frac{m_0}{m_f}.$$
<p>The logarithm is the central fact of spaceflight: because velocity change grows only logarithmically with mass ratio, each extra increment of $\Delta v$ costs <em>exponentially</em> more propellant. Rearranged, the propellant mass fraction is $1-e^{-\Delta v/(I_{sp}g_0)}$. A chemical thruster with $I_{sp}=300$ s has $v_e=2.94$ km/s, so 2 km/s needs $1-e^{-0.68}=49\%$ of the vehicle as propellant, and 6 km/s needs 87%. An electric thruster at $I_{sp}=3000$ s needs 6.6% for that same 2 km/s, which is why station-keeping and deep-space missions increasingly use them, accepting thrust in millinewtons and burns lasting months. Mass also propagates: an extra kilogram of instrument needs structure, power, radiator area and propellant, so the launch-mass penalty is several times the instrument's own mass.</p>

<h3>2. The subsystems and what each is fighting</h3>
<p><b>Structure</b> is sized by launch, not operations: several g of steady acceleration plus severe random vibration and acoustics, with natural frequencies kept above the launcher's excitation band. <b>Power</b> comes from solar arrays and batteries, or from radioisotope generators beyond the asteroid belt, since solar flux falls as $1/r^2$: at Jupiter it is $1361/5.2^2=50$ W/m², under 4% of the value at Earth. <b>Thermal control</b> must reject heat by radiation alone. <b>Attitude determination and control</b> measures orientation with star trackers, Sun sensors and gyroscopes and changes it with reaction wheels, magnetorquers or thrusters. <b>Communications</b> must close a link budget across astronomical distances. <b>Command and data handling</b> runs on a radiation-tolerant processor, usually generations behind terrestrial parts because qualification takes years.</p>

<h3>3. The power and thermal budgets</h3>
<p>A 500 W payload ideally needs $500/(0.3\times1361)=1.22$ m² of 30% efficient cells. Reality multiplies this: imperfect pointing costs a cosine factor, radiation and ultraviolet degrade cells by 15–30% over a decade so the array must be sized for end of life, and in low orbit the vehicle is eclipsed for about a third of each 90-minute orbit, so the array must also recharge the battery. Those factors push it toward 2.5–3 m². The battery follows from the eclipse energy, $500\ \text{W}\times0.5\ \text{h}=250$ Wh, divided by the allowable depth of discharge: at 30% depth, chosen to survive the thousands of cycles per year of a low orbit, that is 830 Wh.</p>
<p>Thermally, equilibrium is absorbed sunlight against emitted infrared, $\alpha S=\varepsilon\sigma T^4$, so</p>
$$T=\left(\frac{\alpha}{\varepsilon}\cdot\frac{S}{\sigma}\right)^{1/4}.$$
<p>With $\alpha=\varepsilon$ that is $(1361/5.67\times10^{-8})^{1/4}=394$ K, or 121 °C. The ratio $\alpha/\varepsilon$ is the designer's lever: white paint and optical solar reflectors absorb little visible light but emit infrared well, giving $\alpha/\varepsilon\approx0.2$ and a plate at $394\times0.2^{1/4}=263$ K, a comfortable $-10$ °C. Add multilayer insulation, heaters, and heat pipes feeding radiators. Because a radiator's output scales as $T^4$, cold instruments need enormous area, which is why infrared telescopes carry sunshields and cryocoolers.</p>

<h3>4. The link budget</h3>
<p>Radio power spreads over a sphere, so received power falls as $1/d^2$. In decibels, the free-space path loss between isotropic antennas is $L=92.45+20\log_{10}d_{\text{km}}+20\log_{10}f_{\text{GHz}}$. From geostationary orbit at 36,000 km and 2 GHz that is $92.45+91.1+6.0=189.6$ dB, a factor of $10^{19}$. Antenna gains recover much of it (a 3 m dish at 2 GHz gives about 33 dB) and the rest is paid for with transmitter power, cooled receivers, large ground antennas and low data rates. Since achievable rate scales with received power, data volume is a budget too: Mars missions relay through orbiters rather than talk to Earth directly, and deep-space probes return megabits per day. Higher frequencies give more gain per unit dish area, which is why missions migrated from S-band to X and Ka-band and now toward optical links.</p>

<h3>5. Environment, and designing for no repairs</h3>
<p>Vacuum causes outgassing, which condenses volatiles onto cold optics, and cold welding of bare metal contacts. Radiation does two distinct things: a slow <b>total ionising dose</b> that degrades semiconductors and solar cells, and <b>single-event effects</b> in which one heavy ion flips a bit or latches a device. The mitigations differ, shielding and derating for dose, error-correcting memory and watchdogs for single events, and confusing them is a classic design error. Low orbits add atomic oxygen and debris impacts.</p>
<p>Since nothing can be fixed, reliability is designed in: redundancy with dissimilar implementations, so one design error cannot take out both strings; derating well below rated limits; fault protection that drops the vehicle into a known <b>safe mode</b>, Sun-pointed and listening; and verification by test, which is where most of the schedule goes. The counterpoint is the <b>CubeSat</b> philosophy, accepting a far higher failure probability for a fraction of the cost and compensating with numbers. Disposal is now a requirement rather than an afterthought, since debris in useful low orbits is self-reinforcing.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: chemical versus electric propulsion</b>
<p>A 1,200 kg satellite needs 1.5 km/s for 15 years of geostationary station keeping and disposal. With $I_{sp}=320$ s, $v_e=3.14$ km/s and the mass ratio is $e^{0.478}=1.61$, so the propellant is $1200(1-1/1.61)=455$ kg: over a third of the launch mass for manoeuvres that never leave the orbit. With electric propulsion at $I_{sp}=1800$ s the ratio is $e^{0.085}=1.089$ and the propellant only 98 kg, freeing 350 kg for payload. That trade is why most new large communications satellites are electric.</p></div>
<div class="ex"><b>Example 2: can a solar-powered probe work at Jupiter?</b>
<p>At 50 W/m², a 500 W load with 25% cells and a 0.8 factor for degradation and pointing needs $500/(50\times0.25\times0.8)=50$ m² of array: large, but flown with very lightweight designs. At Saturn's 15 W/m² the same load would need 167 m², which is why outer-planet missions have used radioisotope generators, giving a few hundred watts independent of distance and eclipse.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Adding $\Delta v$ linearly to propellant.</b> The relationship is exponential; the last kilometre per second costs far more than the first.</li>
<li><b>Sizing the array for beginning of life and full Sun.</b> It must meet the load at end of life and worst-case Sun angle while recharging the battery.</li>
<li><b>Forgetting that heat leaves only by radiation.</b> Only emitting area, surface properties and temperature matter.</li>
<li><b>Treating radiation as a single problem.</b> Total dose and single-event effects need different mitigations.</li>
<li><b>Changing a requirement late.</b> Because the budgets are coupled, a small late mass or power increase ripples through everything and is the classic cause of cost growth.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does the rocket equation contain a logarithm, and what does that imply for design?</li>
<li>Why does electric propulsion need so much less propellant, and what does it cost?</li>
<li>Why must a solar array be sized for end of life rather than launch day?</li>
<li>Why is $\alpha/\varepsilon$ the main thermal design variable?</li>
<li>Why does a mission's data volume behave like a budget?</li>
<li>Why does a CubeSat accept a failure probability a flagship never would?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A thruster has $I_{sp}=230$ s. What propellant mass fraction is needed for 1.2 km/s?</p><details><summary>Show solution</summary><p>$v_e=230\times9.81=2.257$ km/s, so the fraction is $1-e^{-1.2/2.257}=1-e^{-0.532}=41\%$.</p></details></div>
<div class="prob"><p>A satellite needs 1,200 W at end of life. Cells are 28% efficient, degrade 20%, and the mean Sun incidence angle is 25°. Array area, ignoring eclipse?</p><details><summary>Show solution</summary><p>Effective flux $=1361\cos25°=1234$ W/m²; effective efficiency $=0.28\times0.8=0.224$; area $=1200/(1234\times0.224)=4.3$ m². Allowing for eclipse recharging in low orbit would roughly double it.</p></details></div>
<div class="prob"><p>Equilibrium temperature of a Sun-facing surface at Earth with $\alpha=\varepsilon=0.9$, and with $\alpha=0.15$, $\varepsilon=0.85$?</p><details><summary>Show solution</summary><p>First, $\alpha/\varepsilon=1$ gives 394 K, or 121 °C. Second, the ratio is 0.176, so $T=394\times0.176^{1/4}=255$ K, or $-18$ °C: the same sunlight, a 139 K difference, from the coating alone.</p></details></div>
<div class="prob"><p>Compute the free-space path loss to Mars at closest approach, about $5.6\times10^{7}$ km, at 8 GHz, and comment.</p><details><summary>Show solution</summary><p>$92.45+154.97+18.06=265.5$ dB. That is 76 dB more than from geostationary orbit, a factor of 40 million, which must be recovered with a large high-gain dish, a 70 m ground antenna, and a rate of at best hundreds of kilobits per second.</p></details></div>
<div class="prob"><p>A spacecraft in a 90-minute orbit is eclipsed for 35 minutes and must supply 400 W throughout. Size the battery at 25% depth of discharge, and count the cycles in five years.</p><details><summary>Show solution</summary><p>Eclipse energy $=400\times35/60=233$ Wh, so capacity $=233/0.25=933$ Wh. Cycles $=5\times365\times24/1.5=29{,}200$. Tens of thousands of shallow cycles is exactly why depth of discharge is kept low in low orbit, whereas a geostationary satellite sees about 90 eclipses a year and can use its battery much harder.</p></details></div>
<div class="prob"><p>Why are spacecraft processors often a decade behind terrestrial ones, and what is changing?</p><details><summary>Show solution</summary><p>Hardening needs special processes and layouts, and qualification plus flight heritage takes years, so a trusted part is an old part; smaller transistors are also individually more susceptible to upsets. What is changing is the use of commercial parts with mitigation in architecture rather than silicon, lot-level screening, and redundant commercial processors voting against each other, an approach pioneered where the risk posture allows it.</p></details></div>
</div>
''', ['d9-29', 'd2-7', 'd10-1'])
