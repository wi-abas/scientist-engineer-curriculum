L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-9', 'Core', r'''
<p>A large coal or nuclear power station sends more than half of the energy it releases up its cooling towers as warm, wet air. That looks like terrible engineering: why not just turn all the heat into electricity? Meanwhile a heat pump in a house delivers three or four kilowatts of heat for every kilowatt of electricity it uses, which looks like getting something for nothing. Neither is a mistake or a trick. Both follow from the two laws of thermodynamics applied to real machines. <b>Thermal engineering</b> is that application: engines, power plants, refrigerators, heat pumps, air conditioning and the cooling of electronics and batteries.</p>

<h2>Core ideas</h2>
<p>Every heat engine takes heat from something hot, turns part of it into work, and must throw the rest away to something cold. The figure shows the absolute ceiling on the fraction that can become work, set only by the two temperatures.</p>

<h3>1. Energy balances on control volumes</h3>
<p>Most thermal machines have fluid flowing through them: steam through a turbine, air through a compressor, refrigerant through a coil. We draw an imaginary boundary, a <b>control volume</b>, around the device and do energy bookkeeping on what crosses it. In steady operation, energy in equals energy out:</p>
$$\dot Q-\dot W=\dot m\left(\Delta h+\frac{\Delta v^2}{2}+g\Delta z\right).$$
<p>Here $\dot Q$ is heat added per second, $\dot W$ shaft work extracted per second, $\dot m$ mass flow, and $h$ the <b>specific enthalpy</b>. Why enthalpy and not just internal energy $u$? Each kilogram entering is pushed in by the fluid behind it, which does work $Pv$ on it (pressure times volume per kilogram), and each kilogram leaving does the same work on the fluid ahead. That "flow work" always travels with the fluid, so it is convenient to bundle it in: $h=u+Pv$. Enthalpy values come from steam tables or software such as CoolProp. For most devices the equation simplifies: a well-insulated turbine has $\dot Q\approx0$ and small changes in speed and height, so its power is just $\dot m(h_{in}-h_{out})$.</p>

<h3>2. Why an engine must waste heat: the Carnot limit</h3>
<p>The second law says the total entropy of the universe never decreases. Heat $Q$ leaving a body at absolute temperature $T$ carries entropy $Q/T$ with it. A heat engine draws $Q_H$ from a hot source at $T_H$, which removes entropy $Q_H/T_H$ from the source. Work carries no entropy. So that entropy has to go somewhere: the engine must dump heat $Q_C$ into a cold sink at $T_C$, carrying entropy $Q_C/T_C$ that is at least as large. Hence $Q_C\ge Q_H\frac{T_C}{T_H}$, and the work $W=Q_H-Q_C$ is at most</p>
$$\eta_{max}=\frac{W}{Q_H}=1-\frac{T_C}{T_H}.$$
<p>This is the <b>Carnot efficiency</b>. Steam at 600 °C (873 K) with cooling water at 25 °C (298 K) gives $1-298/873=66\%$. Real plants reach 40–45% because of friction, finite temperature differences in heat exchangers, and other irreversibilities. The cooling towers are not waste due to carelessness; at least a third of the heat <em>must</em> be rejected, and in practice more than half is. The way to higher efficiency is a hotter source or a colder sink.</p>

<h3>3. Real power cycles</h3>
<ul><li><b>Rankine cycle</b> (steam plants): a pump pressurises water, a boiler turns it into high-pressure steam, the steam expands through a turbine, and a condenser turns it back to water. Pumping liquid takes very little work compared with what the expanding steam gives back, which is why condensing to liquid is worth it. Typical efficiency 33–45%.</li>
<li><b>Brayton cycle</b> (gas turbines, jet engines): compress air, burn fuel in it, expand the hot gas through a turbine. Turbine inlets reach about 1500 °C. The exhaust is still around 600 °C, hot enough to boil water for a Rankine cycle: a <b>combined-cycle</b> plant does exactly this and reaches about 60%.</li>
<li><b>Otto and Diesel cycles</b> (piston engines): for the ideal Otto cycle with compression ratio $r$ and heat-capacity ratio $\gamma$ (1.4 for air), $\eta=1-r^{1-\gamma}$. Higher compression means the gas is hotter when combustion starts and expands further afterward, so more of the heat becomes work. $r=10$ gives 60% ideal; real petrol engines manage 25–35%.</li></ul>
<p>Engineers rate each component by its <b>isentropic efficiency</b>: actual work divided by the work an ideal frictionless (constant-entropy) device would give between the same pressures. A good large turbine reaches about 90%.</p>

<h3>4. Refrigerators and heat pumps: running the engine backward</h3>
<p>Put work in and you can move heat from cold to hot. In the vapour-compression cycle, a compressor squeezes refrigerant vapour, heating it above room temperature; in the condenser coil it gives off heat and liquefies; an expansion valve drops its pressure so it becomes very cold; in the evaporator coil it absorbs heat from the space being cooled and boils; then back to the compressor. The same machine is a fridge if you care about the cold side and a <b>heat pump</b> if you care about the hot side.</p>
<p>Performance is the <b>coefficient of performance</b>: useful heat moved divided by work input. The entropy argument run backward gives the ideal limit for heating, $COP_{H}=\frac{T_H}{T_H-T_C}$. For 21 °C indoors and 0 °C outdoors, $294/21=14$. Real heat pumps achieve 3–4 because of the extra temperature differences needed to drive heat through the coils. That is still 3–4 kW of heat per kW of electricity, because most of the heat is not made from electricity but pumped in from outdoor air. The formula also shows why heat pumps struggle in severe cold: as $T_H-T_C$ widens, COP falls.</p>
<!--fig-->

<h3>5. Moist air</h3>
<p>Air holds water vapour, up to a saturation amount that rises steeply with temperature. <b>Relative humidity</b> is how close it is to that limit. Cool air enough and it reaches saturation at its <b>dew point</b>, and water condenses. Air conditioners exploit this: their cold coil is below the dew point, so they dry the air as well as cooling it. The study of moist air, <b>psychrometrics</b>, governs HVAC design, cleanrooms, cooling towers (which cool water mostly by evaporating a little of it) and stable lab conditions.</p>

<h3>6. Thermal management of electronics</h3>
<p>Electronics turns nearly all its electrical power into heat, which must flow out through a chain of materials: chip to case, case through a thermal paste to a heat sink, heat sink to air. Each step behaves like a resistor with <b>thermal resistance</b> $R$ in K/W, so temperature rise is power times total resistance, $\Delta T=P\sum R$, exactly like $V=IR$. A rough rule is that every 10 °C rise halves component life, since many failure mechanisms are thermally activated chemical reactions. Tools: heat sinks and fans (lower the sink-to-air resistance), heat pipes (move heat by evaporating and condensing a fluid inside a sealed tube), liquid cooling, and good interface materials.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: turbine power</b>
<p>Steam enters an insulated turbine at 10 kg/s with $h=3230$ kJ/kg and leaves with $h=2600$ kJ/kg. Power?</p>
<p>With $\dot Q=0$ and small kinetic and potential changes, $\dot W=\dot m(h_{in}-h_{out})=10\times630=6300$ kW $=6.3$ MW.</p></div>
<div class="ex"><b>Example 2: a power plant's waste heat</b>
<p>A 1000 MW (electrical) plant is 40% efficient. How much heat must the cooling system reject, and how much cooling water is needed if it may warm by 10 K?</p>
<p>Heat input $1000/0.4=2500$ MW; rejected $2500-1000=1500$ MW. Water flow $\dot m=\frac{1500\times10^6}{4186\times10}=35{,}800$ kg/s, about 36 tonnes per second, a small river. This is why power stations sit beside rivers, lakes or the sea.</p></div>
<!--fig-->
<div class="ex"><b>Example 3: will the chip overheat?</b>
<p>A 65 W processor has junction-to-case 0.3 K/W, thermal paste 0.2 K/W and heat sink to air 0.5 K/W, in a 35 °C enclosure. Maximum junction temperature is 100 °C.</p>
<p>Total $R=1.0$ K/W, so $\Delta T=65$ K and $T_j=100$ °C: exactly at the limit, with no margin. A heat sink of 0.3 K/W would give $T_j=35+65\times0.8=87$ °C.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Using Celsius in Carnot or COP formulas.</b> Temperatures must be absolute (kelvin).</li>
<li><b>Treating the Carnot limit as achievable.</b> It bounds every real cycle; real machines reach perhaps 60–70% of it.</li>
<li><b>Forgetting flow work,</b> i.e. using internal energy instead of enthalpy for flowing fluids.</li>
<li><b>Thinking COP above 1 violates energy conservation.</b> The extra heat is moved from the cold side, not created.</li>
<li><b>Ignoring the hottest component</b>: thermal design must keep the worst-case part within limits, not the average.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a heat engine have to reject heat to a cold sink?</li>
<li>Why is enthalpy, not internal energy, used for flowing fluids?</li>
<li>Why does a higher compression ratio make a petrol engine more efficient?</li>
<li>Why does a heat pump's COP fall in very cold weather?</li>
<li>How is a heat-sink chain like a series circuit?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Carnot efficiency between 500 °C and 30 °C?</p><details><summary>Show solution</summary><p>$1-303/773=0.608$, about 61%.</p></details></div>
<div class="prob"><p>Ideal Otto efficiency for $r=8$, $\gamma=1.4$?</p><details><summary>Show solution</summary><p>$1-8^{-0.4}=1-0.435=56.5\%$.</p></details></div>
<div class="prob"><p>Ideal heating COP for a heat pump delivering 35 °C water from 5 °C outdoor air?</p><details><summary>Show solution</summary><p>$308/30=10.3$. Low-temperature underfloor heating helps heat pumps because it narrows the temperature lift.</p></details></div>
<div class="prob"><p>An air compressor raises the enthalpy of 2 kg/s of air by 250 kJ/kg, with negligible heat loss. Power needed?</p><details><summary>Show solution</summary><p>$2\times250=500$ kW.</p></details></div>
<div class="prob"><p>A fridge with COP 2.5 removes 100 W from its interior. Electrical power, and heat released into the kitchen?</p><details><summary>Show solution</summary><p>Work $100/2.5=40$ W; rejected $100+40=140$ W. A fridge warms the kitchen overall.</p></details></div>
<div class="prob"><p>Steam enters a nozzle almost at rest and its enthalpy drops by 50 kJ/kg. Exit speed?</p><details><summary>Show solution</summary><p>$\frac{v^2}2=50{,}000$, so $v=\sqrt{100{,}000}=316$ m/s.</p></details></div>
<div class="prob"><p>A house needs 10 kW of heat. Compare a heat pump with COP 3.5 and an electric heater.</p><details><summary>Show solution</summary><p>Heat pump: $10/3.5=2.9$ kW electrical. Heater: 10 kW. The heat pump uses 71% less electricity.</p></details></div>
<div class="prob"><p>By the 10 °C rule, how much shorter is the life of a capacitor at 65 °C than at 45 °C?</p><details><summary>Show solution</summary><p>Two 10 °C steps: $2^2=4$ times shorter.</p></details></div>
</div>
''', ['d2-11', 'd9-1'])
