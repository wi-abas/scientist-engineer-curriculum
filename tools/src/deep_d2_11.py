L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-11', 'Core', r'''
<p>Drop an ice cube into hot coffee: the ice melts and the coffee cools. You have never seen the reverse, a lukewarm coffee spontaneously growing an ice cube while the rest heats up, even though that would break no rule about energy: the energy would all still be there, just rearranged. Something other than energy decides which way things go. A power station burns fuel at 1000 °C, yet even a perfect one could turn no more than about two-thirds of the heat into electricity. Why can't it convert it all? <b>Thermodynamics</b> answers both questions. It is the science of energy, heat and work, and of which processes can happen on their own. Its laws limit every engine, refrigerator, battery, chemical reaction and living cell. <b>Heat transfer</b>, its engineering partner, deals with how fast heat moves.</p>

<h2>Core ideas</h2>

<h3>1. Temperature, heat and internal energy</h3>
<p>Matter is made of molecules in constant random motion. <b>Temperature</b> measures the average kinetic energy of that motion; on the absolute (kelvin) scale it is proportional to it, with zero meaning no thermal motion at all ($T_K=T_C+273.15$). <b>Internal energy</b> $U$ is the total microscopic energy of all the molecules. <b>Heat</b> $Q$ is energy transferred because of a temperature difference, while <b>work</b> $W$ is energy transferred by a force acting through a distance. Heat and work are both ways of moving energy, not things a body "contains".</p>
<p>Adding heat raises a temperature by $Q=mc\Delta T$, where the specific heat $c$ says how much energy each kilogram needs per degree. Water's is unusually high (4186 J/(kg·K)), which is why oceans moderate climate and why your body, mostly water, holds its temperature steadily. At a phase change, heat goes into breaking bonds instead of raising the temperature: $Q=mL$, with $L$ the latent heat. Boiling 1 kg of water takes 2.26 MJ, more than five times what it took to heat it from 0 to 100 °C.</p>

<h3>2. The first law: energy is conserved, including heat</h3>
$$\Delta U=Q-W,$$
<p>the change in internal energy equals heat added minus work done by the system. This is energy conservation, extended to include heat. It rules out perpetual motion machines of the "first kind", which would produce work from nothing. For a gas, the work done expanding against pressure $P$ is $W=\int P\,dV$: the area under the curve on a pressure–volume diagram. (The <b>zeroth law</b>, that two bodies each in equilibrium with a third are in equilibrium with each other, is what makes temperature a meaningful, measurable quantity.)</p>

<h3>3. Ideal gases and their processes</h3>
<p>For a dilute gas, $PV=nRT$. The four standard processes are easy to analyse with the first law. In an <b>isochoric</b> process (constant volume) no work is done, so all heat goes into internal energy. In an <b>isobaric</b> process (constant pressure), $W=P\Delta V$. In an <b>isothermal</b> process (constant temperature), $\Delta U=0$ for an ideal gas, so heat in equals work out, $W=nRT\ln\frac{V_2}{V_1}$. In an <b>adiabatic</b> process (no heat exchange, e.g. very fast) the gas does work at the expense of its internal energy, so it cools as it expands, following $PV^\gamma=$ constant. Rising air expands adiabatically and cools, which is why mountains are cold and clouds form; a bicycle pump heats up because compression is nearly adiabatic.</p>
<!--fig-->

<h3>4. Entropy: counting arrangements</h3>
<p>Here is the answer to the ice cube puzzle. Describe a system by what you can measure, its <b>macrostate</b> (temperature, pressure, volume), and count the number $\Omega$ of microscopic arrangements of molecules consistent with it. Boltzmann's <b>entropy</b> is</p>
$$S=k_B\ln\Omega.$$
<p>Some macrostates correspond to vastly more arrangements than others. Take 100 coin flips: there is exactly one arrangement giving 100 heads, but about $10^{29}$ giving 50 heads and 50 tails. For the $10^{23}$ molecules in a glass of water, the imbalance is beyond imagination. Energy shared out evenly between the ice and the coffee can be arranged in overwhelmingly more ways than energy concentrated in the hot part. Molecules jostle randomly, so the system wanders through arrangements, and it ends up, with near certainty, in the macrostate with the most of them. Nothing forbids the coffee from freezing; it is just so improbable that it will never be seen in the lifetime of the universe.</p>
<p>The <b>second law</b> says the total entropy of an isolated system never decreases. Consequences: heat flows spontaneously from hot to cold, never the reverse; mixing doesn't unmix; and time has a direction. In engineering terms, entropy changes are computed as $dS=\frac{\delta Q_{\text{rev}}}T$: adding heat $Q$ at temperature $T$ raises entropy by $\frac QT$, which is more at low temperature than at high. The <b>third law</b> says entropy approaches a minimum as $T\to0$, and that absolute zero can't be reached in a finite number of steps.</p>

<h3>5. Why engines can't be perfect</h3>
<p>A heat engine takes heat $Q_H$ from a hot source at $T_H$, does work $W$, and dumps heat $Q_C$ into a cold sink at $T_C$. Why must it dump any heat at all? Taking $Q_H$ from the hot source lowers its entropy by $\frac{Q_H}{T_H}$. Work carries no entropy. So to avoid a net decrease, the engine must give the cold sink at least as much entropy: $\frac{Q_C}{T_C}\ge\frac{Q_H}{T_H}$. Because $T_C$ is lower, a smaller amount of heat does it, but not zero. The best possible efficiency is when equality holds:</p>
$$\eta_{\max}=\frac W{Q_H}=1-\frac{Q_C}{Q_H}=1-\frac{T_C}{T_H}.$$
<p>This is the <b>Carnot limit</b>. A power plant with steam at 800 K and a cooling river at 300 K cannot exceed 62.5%; real ones get about 40%. The only ways to improve are a hotter source or a colder sink, which is why engineers push turbine temperatures as high as materials allow.</p>
<!--fig-->
<p>Run the cycle backwards and you have a <b>refrigerator</b> or <b>heat pump</b>: work moves heat from cold to hot. A heat pump delivering heat at $T_H$ can move several joules of heat for each joule of electricity: the ideal coefficient of performance is $\frac{T_H}{T_H-T_C}$, about 10 for heating a house at 20 °C from 0 °C air. Real ones manage 3 to 4, which is why they beat electric heaters, which deliver exactly 1.</p>

<h3>6. Free energy: the chemist's version</h3>
<p>Most chemistry and biology happens at constant temperature and pressure, in contact with surroundings. Then the second law (counting the entropy of the surroundings too) becomes: a process happens spontaneously if the <b>Gibbs free energy</b> decreases,</p>
$$\Delta G=\Delta H-T\Delta S&lt;0.$$
<p>$\Delta H$ is the heat released or absorbed, and $T\Delta S$ is the entropy term. Releasing heat (negative $\Delta H$) helps because it raises the surroundings' entropy; increasing the system's own disorder helps too. Temperature sets the balance: ice melts above 0 °C because there the entropy gain of melting outweighs the energy cost. Protein folding, ATP powering muscles and salt dissolving are all governed by this balance.</p>

<h3>7. Heat transfer: how fast</h3>
<p>Thermodynamics says where heat goes; heat transfer says how fast. There are three mechanisms.</p>
<ul>
<li><b>Conduction</b>, through a solid by molecular collisions: $\dot Q=kA\frac{\Delta T}d$ through a slab of thickness $d$ and conductivity $k$ (Fourier's law). Thermal resistances $\frac d{kA}$ add in series, like electrical resistors.</li>
<li><b>Convection</b>, carried by moving fluid: $\dot Q=hA\Delta T$, with $h$ depending strongly on the flow. A fan raises $h$, which is why wind chill feels colder.</li>
<li><b>Radiation</b>, as infrared light: $\dot Q=\varepsilon\sigma AT^4$ (Stefan–Boltzmann). The $T^4$ means radiation dominates at high temperatures, and it is the only way heat crosses a vacuum.</li>
</ul>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: heat through a window</b><p>A 2 m² window of glass 4 mm thick ($k=0.8$ W/(m·K)), with 20 °C inside and 0 °C outside. Heat loss through the glass alone?</p>
<p>$\dot Q=\frac{0.8\times2\times20}{0.004}=8000$ W. Real windows lose much less because thin layers of still air on each side add resistance. Double glazing traps an air layer ($k\approx0.025$, thirty times less) for the same reason.</p></div>

<div class="ex"><b>Example 2: a kettle</b><p>How much energy heats 2 L of water from 20 °C to 100 °C, and how long does a 2 kW kettle take?</p>
<p>$Q=mc\Delta T=2\times4186\times80=670$ kJ; $t=\frac{670{,}000}{2000}=335$ s, about 5.6 minutes. Boiling it all away would need another $2\times2.26=4.5$ MJ.</p></div>

<div class="ex"><b>Example 3: when does a reaction go?</b><p>A reaction has $\Delta H=+20$ kJ/mol and $\Delta S=+80$ J/(mol·K). Above what temperature is it spontaneous?</p>
<p>$\Delta G&lt;0$ when $T&gt;\frac{\Delta H}{\Delta S}=\frac{20{,}000}{80}=250$ K. Below that, the energy cost wins; above it, the entropy gain wins.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Using °C in $PV=nRT$, Carnot efficiency or $T^4$.</b> Always kelvin.</p>
<p><b>Confusing heat and temperature.</b> A bathtub of warm water holds far more heat than a red-hot needle.</p>
<p><b>Thinking entropy can never decrease anywhere.</b> It can decrease locally (a fridge, a living cell) as long as more is produced elsewhere.</p>
<p><b>Sign conventions in the first law.</b> Here $W$ is work done <em>by</em> the system; some texts use work done on it.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Explain with counting arrangements why heat flows from hot to cold.</li>
<li>Derive the Carnot efficiency from the requirement that total entropy can't decrease.</li>
<li>Why can a heat pump deliver more heat than the electricity it uses?</li>
<li>Why does a gas cool when it expands adiabatically?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Energy to heat 2 L of water from 20 to 100 °C? Time with a 2 kW kettle?</p><details><summary>Show solution</summary><p>670 kJ; about 335 s.</p></details></div>
<div class="prob"><p>Carnot efficiency of an engine between 500 °C and 25 °C?</p><details><summary>Show solution</summary><p>$1-\frac{298}{773}=61\%$.</p></details></div>
<div class="prob"><p>A gas expands isothermally, doubling its volume. Is heat absorbed or released?</p><details><summary>Show solution</summary><p>$\Delta U=0$, so $Q=W=nRT\ln2&gt;0$: absorbed.</p></details></div>
<div class="prob"><p>$\Delta H=+20$ kJ/mol and $\Delta S=+80$ J/(mol·K). Above what temperature is the reaction spontaneous?</p><details><summary>Show solution</summary><p>250 K.</p></details></div>
<div class="prob"><p>How much does the entropy of the universe change when 1000 J of heat flows from a 400 K body to a 300 K body?</p><details><summary>Show solution</summary><p>$-\frac{1000}{400}+\frac{1000}{300}=-2.5+3.33=+0.83$ J/K. Positive, as the second law requires.</p></details></div>
<div class="prob"><p>What is the ideal coefficient of performance of a heat pump heating a house to 21 °C from outside air at −5 °C?</p><details><summary>Show solution</summary><p>$\frac{294}{294-268}=\frac{294}{26}\approx11$. Real units manage about 3.</p></details></div>
<div class="prob"><p>A 1 m² surface at 400 K radiates as a blackbody. How much power? And at 800 K?</p><details><summary>Show solution</summary><p>$5.67\times10^{-8}\times400^4=1450$ W. Doubling $T$ multiplies it by 16: 23.2 kW.</p></details></div>
<div class="prob"><p>A wall has two layers in series: thermal resistances 0.5 K/W and 1.5 K/W. With a 20 K difference, what is the heat flow?</p><details><summary>Show solution</summary><p>Total resistance 2 K/W; $\dot Q=\frac{20}2=10$ W. The better insulator dominates.</p></details></div>
</div>
''', ['d2-4'])
