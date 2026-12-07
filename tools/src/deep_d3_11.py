L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-11', 'Core', r'''
<p>Squeeze an instant cold pack and it becomes freezing cold: ammonium nitrate dissolves in water and absorbs heat. That should be puzzling. A ball rolls downhill, releasing energy; things are supposed to go toward lower energy. Here a process happens all by itself while <em>absorbing</em> energy from its surroundings. Ice melting on a warm day is the same: it takes in heat, yet it happens without any push. So energy alone cannot decide which way chemistry goes. The missing ingredient is <b>entropy</b>, a measure of how many ways energy and matter can be arranged. This lesson builds the two quantities step by step, enthalpy and entropy, and combines them into the one that does decide: Gibbs free energy.</p>

<h2>Core ideas</h2>

<h3>1. Heat, the system and enthalpy</h3>
<p>Split the world into the <b>system</b> (the reacting chemicals) and the <b>surroundings</b> (everything else: the flask, the water bath, the room). Energy is conserved (the first law of thermodynamics), so any energy the system loses, the surroundings gain.</p>
<p>When bonds form, energy is released; when bonds break, energy must be supplied. A reaction's overall energy change is the balance of the two. Most reactions happen in open containers at constant atmospheric pressure, and then the heat exchanged equals the change in a quantity called <b>enthalpy</b>, $H$. (Enthalpy is internal energy plus a correction for the work done pushing back the atmosphere when gases are produced; for most reactions in solution the correction is tiny.)</p>
<ul>
<li>$\Delta H&lt;0$: <b>exothermic</b>. The products have lower enthalpy; the difference is released as heat. Combustion, neutralisation, the setting of concrete.</li>
<li>$\Delta H&gt;0$: <b>endothermic</b>. Heat is absorbed from the surroundings, which cool down. Melting, evaporating, the cold pack.</li>
</ul>
<p>The figure shows both as energy profiles: each must climb an activation barrier, but they end at different heights.</p>

<h3>2. Measuring heat: calorimetry</h3>
<p>We cannot measure enthalpy directly, only changes, by watching the temperature of the surroundings. Heating a substance of mass $m$ and <b>specific heat capacity</b> $c$ (energy to warm 1 g by 1 K) by $\Delta T$ takes</p>
$$q=mc\Delta T.$$
<p>Water's $c$ is 4.18 J/(g·K), unusually high. In a <b>coffee-cup calorimeter</b>, a reaction happens in water in an insulated cup; if the water warms, the reaction released heat, and $q_{\text{reaction}}=-q_{\text{water}}$. A <b>bomb calorimeter</b> burns a sample in oxygen inside a sealed steel container in a water bath; it measures the energy in fuels and foods. A food Calorie (capital C) is 1 kcal = 4.184 kJ.</p>

<h3>3. Hess's law: any route gives the same answer</h3>
<p>Enthalpy is a <b>state function</b>: its value depends only on the present state (what substances, at what temperature and pressure), not on how you got there. Like altitude: walking from the bottom of a hill to the top, your change in height is the same whichever path you take. So the $\Delta H$ for a reaction is the same whether it happens in one step or many, and we can add and subtract known reactions like algebra to find unknown ones. This is <b>Hess's law</b>.</p>
<p>The most useful version uses <b>standard enthalpies of formation</b>, $\Delta H_f^\circ$: the enthalpy change to make one mole of a compound from its elements in their standard states (at 1 bar and usually 25 °C). Elements in their standard states have $\Delta H_f^\circ=0$ by definition. Any reaction can be imagined as: break all reactants down to elements (the reverse of their formation), then build the products from those elements. So</p>
$$\Delta H^\circ_{\text{rxn}}=\sum\Delta H_f^\circ(\text{products})-\sum\Delta H_f^\circ(\text{reactants}),$$
<p>each multiplied by its coefficient. A rougher estimate uses average <b>bond enthalpies</b>: $\Delta H\approx$ (energy of bonds broken) − (energy of bonds formed). Burning fuels releases heat because the C=O and O–H bonds formed are stronger than the C–H, C–C and O=O bonds broken.</p>

<h3>4. Entropy: counting arrangements</h3>
<p>Why does a hot cup of coffee cool down, but never spontaneously warm up by drawing heat from the room? Why does a drop of dye spread through water and never gather itself back into a drop? Neither process changes the total energy. What changes is the number of ways to arrange things.</p>
<p>Take a simple model: 4 molecules in a box divided into a left and a right half. There is 1 way to have all 4 on the left. There are 4 ways to have 3 left and 1 right, and 6 ways to have 2 and 2. With $10^{23}$ molecules, the even spread has overwhelmingly more arrangements than any noticeably uneven one, so random motion will essentially always produce it. <b>Entropy</b>, $S$, measures the number of arrangements $W$ (microscopic states) consistent with what we see: Boltzmann's $S=k_B\ln W$. The <b>second law of thermodynamics</b> says the total entropy of the system plus surroundings never decreases in a spontaneous process: things move toward the overwhelmingly more probable situations.</p>
<p>Rules of thumb follow. Entropy increases when:</p>
<ul>
<li>a solid melts or a liquid boils (molecules gain freedom to move);</li>
<li>a reaction produces more moles of gas than it consumes;</li>
<li>a solid dissolves (ions spread out, though ordering of water around them can partly offset this);</li>
<li>temperature rises (energy can be spread in more ways).</li>
</ul>

<h3>5. Gibbs free energy: one number to decide</h3>
<p>Heat released by a reaction is not lost: it goes into the surroundings and increases <em>their</em> entropy. Adding heat $q$ to surroundings at temperature $T$ raises their entropy by $\frac{q}{T}$ (the same heat makes a bigger difference to something cold, where there are fewer existing arrangements to add to). At constant pressure, the heat the surroundings receive is $-\Delta H$ of the system. So the total entropy change is</p>
$$\Delta S_{\text{total}}=\Delta S_{\text{system}}-\frac{\Delta H}{T}.$$
<p>A process is spontaneous if $\Delta S_{\text{total}}&gt;0$. Multiply by $-T$ (which flips the inequality) and define the <b>Gibbs free energy</b> change, $\Delta G=-T\Delta S_{\text{total}}$:</p>
$$\Delta G=\Delta H-T\Delta S,\qquad\text{spontaneous when }\Delta G&lt;0.$$
<p>So $\Delta G$ is just the total entropy change of the universe, expressed in energy units and computed from properties of the system alone. Two drives compete: lowering enthalpy (releasing heat) and increasing the system's entropy. Temperature sets the exchange rate between them:</p>
<table><tr><th>$\Delta H$</th><th>$\Delta S$</th><th>Spontaneous?</th><th>Example</th></tr>
<tr><td>−</td><td>+</td><td>at all temperatures</td><td>combustion</td></tr>
<tr><td>+</td><td>−</td><td>never</td><td>reverse of combustion</td></tr>
<tr><td>−</td><td>−</td><td>below $T=\frac{\Delta H}{\Delta S}$</td><td>water freezing</td></tr>
<tr><td>+</td><td>+</td><td>above $T=\frac{\Delta H}{\Delta S}$</td><td>ice melting, the cold pack</td></tr></table>
<p>The cold pack is in the last row: dissolving ammonium nitrate costs enthalpy, but scattering the ions into solution gains enough entropy to outweigh it at room temperature.</p>
<p>$\Delta G$ also has a practical meaning: it is the maximum useful work (beyond pushing back the atmosphere) that a reaction can deliver, for example as electrical work in a battery. And it connects to equilibrium through $\Delta G^\circ=-RT\ln K$.</p>
<p><b>Spontaneous does not mean fast.</b> $\Delta G$ says whether a reaction can go downhill; it says nothing about the height of the barrier on the way. Diamond turning into graphite has $\Delta G&lt;0$ but takes longer than the age of the universe at room temperature.</p>

<h3>6. Coupled reactions: how cells pay for uphill chemistry</h3>
<p>Building a protein from amino acids, or pumping sodium out of a cell, has $\Delta G&gt;0$. Cells drive these processes by linking them to a strongly downhill one, most often the hydrolysis of ATP, with $\Delta G^\circ{'}\approx-30.5$ kJ/mol under standard biochemical conditions and about −50 kJ/mol at the concentrations inside a cell. The link is mechanical, not just arithmetic: an enzyme makes the two happen as one combined reaction (for example by transferring a phosphate group from ATP onto the reactant, creating a high-energy intermediate). Since $G$ is a state function, the $\Delta G$ values of the coupled steps add, and as long as the total is negative the combined process goes.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: Hess's law with formation enthalpies</b><p>Find $\Delta H^\circ$ for burning methane, CH₄ + 2O₂ → CO₂ + 2H₂O(l), using $\Delta H_f^\circ$: CH₄ −74.8, CO₂ −393.5, H₂O(l) −285.8 kJ/mol.</p>
<p>Products: $-393.5+2(-285.8)=-965.1$. Reactants: $-74.8+2(0)=-74.8$. $\Delta H^\circ=-965.1-(-74.8)=-890.3$ kJ/mol. Each mole of methane (16 g) releases 890 kJ: about 56 kJ per gram, which is why natural gas is a good fuel.</p></div>

<div class="ex"><b>Example 2: the melting point from $\Delta H$ and $\Delta S$</b><p>For melting ice, $\Delta H=+6.01$ kJ/mol and $\Delta S=+22.0$ J/(mol·K). At what temperature is $\Delta G=0$, and what happens above and below it?</p>
<p>$T=\frac{\Delta H}{\Delta S}=\frac{6010}{22.0}=273$ K, 0 °C. Above it, $T\Delta S&gt;\Delta H$, $\Delta G&lt;0$, ice melts. Below it, $\Delta G&gt;0$ and water freezes instead. The melting point is exactly where the two drives balance.</p></div>

<div class="ex"><b>Example 3: calorimetry</b><p>Mixing an acid and a base in 50 mL of solution warms it from 21.0 to 27.5 °C. How much heat did the reaction release? Take $c=4.18$ J/(g·K), density 1.0 g/mL.</p>
<p>$q=mc\Delta T=50\times4.18\times6.5=1359$ J ≈ 1.36 kJ absorbed by the water, so the reaction released 1.36 kJ ($q_{\text{rxn}}=-1.36$ kJ).</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking exothermic means spontaneous.</b> Endothermic processes with enough entropy gain are spontaneous too.</p>
<p><b>Mixing kJ and J.</b> $\Delta H$ is usually in kJ/mol, $\Delta S$ in J/(mol·K); convert before computing $T\Delta S$.</p>
<p><b>Forgetting coefficients in Hess's law,</b> or including elements in their standard states with nonzero $\Delta H_f^\circ$.</p>
<p><b>Thinking entropy means "messiness".</b> It counts microscopic arrangements; the intuition can mislead (oil and water separating increases total entropy).</p>
<p><b>Reading $\Delta G&lt;0$ as "fast".</b> It says nothing about rate.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the $\Delta H$ of a reaction independent of the route taken?</li>
<li>Using the four-molecules-in-a-box model, explain why gases spread out.</li>
<li>Derive $\Delta G=\Delta H-T\Delta S$ from the condition that the total entropy increases.</li>
<li>How can an endothermic process be spontaneous?</li>
<li>How does coupling to ATP hydrolysis let a cell run an uphill reaction?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Using $\Delta H_f^\circ$: CH₄ −74.8, CO₂ −393.5, H₂O(l) −285.8 kJ/mol, find $\Delta H$ for burning methane.</p><details><summary>Show solution</summary><p>$[-393.5+2(-285.8)]-[-74.8]=-890.3$ kJ/mol.</p></details></div>
<div class="prob"><p>Ice melting: $\Delta H=+6.01$ kJ/mol, $\Delta S=+22.0$ J/(mol·K). At what temperature is $\Delta G=0$?</p><details><summary>Show solution</summary><p>$6010/22.0=273$ K, 0 °C, as expected.</p></details></div>
<div class="prob"><p>50 mL of solution warms from 21.0 to 27.5 °C. How much heat is released ($c=4.18$ J/(g·K), $\rho=1$ g/mL)?</p><details><summary>Show solution</summary><p>$50\times4.18\times6.5=1.36$ kJ.</p></details></div>
<div class="prob"><p>A reaction has $\Delta G^\circ=+14$ kJ/mol. Can coupling with ATP hydrolysis (−30.5) drive it?</p><details><summary>Show solution</summary><p>Yes: combined $-16.5$ kJ/mol.</p></details></div>
<div class="prob"><p>Predict the sign of $\Delta S$ for: (a) 2H₂(g) + O₂(g) → 2H₂O(l); (b) CaCO₃(s) → CaO(s) + CO₂(g).</p><details><summary>Show solution</summary><p>(a) Negative: three moles of gas become liquid. (b) Positive: a gas is produced from a solid.</p></details></div>
<div class="prob"><p>CaCO₃ → CaO + CO₂ has $\Delta H=+178$ kJ/mol and $\Delta S=+161$ J/(mol·K). Above what temperature does it become spontaneous?</p><details><summary>Show solution</summary><p>$T=\frac{178{,}000}{161}=1106$ K, about 830 °C. This is why lime kilns run very hot.</p></details></div>
<div class="prob"><p>Estimate $\Delta H$ for H₂ + Cl₂ → 2HCl from bond enthalpies H–H 436, Cl–Cl 243, H–Cl 431 kJ/mol.</p><details><summary>Show solution</summary><p>Broken: $436+243=679$. Formed: $2\times431=862$. $\Delta H\approx679-862=-183$ kJ/mol: exothermic.</p></details></div>
<div class="prob"><p>A 2.00 g peanut is burned and heats 1.00 kg of water by 10.0 K. How many food Calories per gram does it contain?</p><details><summary>Show solution</summary><p>$q=1000\times4.18\times10.0=41.8$ kJ = 10.0 kcal. Per gram: 5.0 Cal/g (real calorimeters correct for heat losses, giving about 5.7).</p></details></div>
</div>
''', ['d3-5', 'd2-11'])
