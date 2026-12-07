L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-6', 'Foundation', r'''
<p>A hospital drip bag is labelled "0.9% sodium chloride". Why that exact number? Put red blood cells in pure water and they swell and burst within minutes; put them in 3% salt and they shrivel. At 0.9% nothing happens. The cells are not reacting with anything: the water is simply moving in or out, pushed by a difference in how many particles are dissolved on each side of the cell membrane. To understand that, and to make up solutions that behave as planned in a lab, you need a precise way to say how much of something is dissolved: concentration.</p>

<h2>Core ideas</h2>

<h3>1. Solute, solvent and molarity</h3>
<p>A <b>solution</b> is a uniform mixture. The substance present in larger amount (usually water) is the <b>solvent</b>; what is dissolved in it is the <b>solute</b>.</p>
<p>The most common measure of concentration is <b>molarity</b>: moles of solute per litre of solution,</p>
$$C=\frac{n}{V}\quad(\text{mol/L, written M}).$$
<p>Molarity counts particles, which is what matters for reactions, since balanced equations relate moles. Biology works with much smaller numbers: mM ($10^{-3}$ M), µM ($10^{-6}$ M), nM ($10^{-9}$ M). A potent drug may act at 10 nM; glucose in blood is about 5 mM.</p>

<h3>2. Other units and when they are used</h3>
<table><tr><th>Unit</th><th>Definition</th><th>Why it is used</th></tr>
<tr><td>Molality (m)</td><td>mol solute per kg of solvent</td><td>does not change with temperature (mass does not expand); used for freezing and boiling points</td></tr>
<tr><td>Mass percent, % w/v</td><td>g per 100 g, or g per 100 mL</td><td>easy to weigh out; commercial reagents, saline</td></tr>
<tr><td>ppm, ppb</td><td>parts per million or billion (by mass)</td><td>trace contaminants: 1 ppm in water ≈ 1 mg/L</td></tr>
<tr><td>Mole fraction</td><td>mol of one component ÷ total mol</td><td>gas mixtures, thermodynamics</td></tr>
<tr><td>mg/mL, µg/mL</td><td>mass per volume</td><td>proteins and drugs whose molar mass may be uncertain</td></tr></table>
<p>Converting between them always goes through moles and the molar mass. 0.9% w/v NaCl means 9 g per litre; divide by 58.44 g/mol: 0.154 M.</p>

<h3>3. Making a solution</h3>
<p>To make volume $V$ of concentration $C$, you need $n=CV$ moles, so mass $m=CVM$. For 250 mL of 0.15 M NaCl: $0.15\times0.250\times58.44=2.19$ g. Dissolve it in less than 250 mL of water, then add water up to the mark of a 250 mL volumetric flask. Why not just add 250 mL of water? Because the dissolved solute takes up some volume itself; molarity is per litre of <em>solution</em>.</p>

<h3>4. Dilution: why $C_1V_1=C_2V_2$</h3>
<p>When you add water to a solution, the number of solute particles does not change; they just spread through more volume. Moles before = moles after, and moles = concentration × volume, so</p>
$$C_1V_1=C_2V_2.$$
<p>The figure shows the idea: 25 mL of 2.0 M stock contains 0.050 mol; made up to 100 mL, the same 0.050 mol gives 0.50 M. Labs store concentrated <b>stock solutions</b> ("10× buffer") and dilute them as needed. <b>Serial dilution</b> repeats a fixed dilution step: diluting 1:10 six times takes 1 mM to 1 nM, spanning six orders of magnitude with only a few pipetting steps, which is how standard curves and dose–response experiments are prepared.</p>

<h3>5. Solubility: how much can dissolve</h3>
<p>Dissolving involves breaking solute–solute and solvent–solvent attractions and forming solute–solvent ones. The maximum that dissolves at a given temperature is the <b>solubility</b>. Most solids dissolve better in hot water, because extra thermal energy helps break up the solid. Gases do the opposite: a dissolved gas molecule escapes more easily when the liquid is warm, which is why warm soda goes flat and why warm rivers hold less oxygen for fish. <b>Henry's law</b> says dissolved gas is proportional to the partial pressure of that gas above the liquid. Divers breathing compressed air dissolve extra nitrogen in their blood; if they surface too fast, it comes out as bubbles (the bends).</p>

<h3>6. Colligative properties: counting particles, not identities</h3>
<p>Some properties of a solution depend only on how many solute particles are present, not what they are. Dissolved particles take up some of the surface and some of the "places" for solvent molecules, so the solvent escapes less readily into vapour and freezes less readily into a crystal. Hence:</p>
<ul>
<li><b>Freezing-point depression:</b> $\Delta T_f=iK_fm$. Salt melts ice on roads; antifreeze protects engines.</li>
<li><b>Boiling-point elevation:</b> $\Delta T_b=iK_bm$.</li>
<li><b>Osmotic pressure:</b> $\Pi=iCRT$.</li>
</ul>
<p>Here $i$, the <b>van 't Hoff factor</b>, is the number of particles each formula unit gives: 1 for glucose, 2 for NaCl (Na⁺ and Cl⁻), 3 for CaCl₂.</p>
<p><b>Osmosis.</b> A <b>semipermeable membrane</b>, such as a cell membrane, lets water through but not most solutes. Water molecules cross in both directions, but more cross from the side where water is more concentrated (fewer solute particles). So water moves toward the side with more dissolved particles until the pressure difference stops it. That pressure is the osmotic pressure $\Pi$, and it is large: 0.15 M NaCl at body temperature gives about 7.6 atm. A red blood cell's contents are about 300 milliosmolar (mOsm/L, millimoles of particles per litre). In pure water, water rushes in and the cell bursts; in strong salt, water leaves and it shrivels. 0.9% NaCl is 0.154 M × 2 particles ≈ 308 mOsm/L: <b>isotonic</b>, which answers the opening question.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a dilution from stock</b><p>How do you make 500 mL of 50 mM Tris buffer from a 1.0 M stock?</p>
<p>$V_1=\frac{C_2V_2}{C_1}=\frac{0.050\times500}{1.0}=25$ mL. Pipette 25 mL of stock into a 500 mL flask and add water to the mark. Check: 25 mL × 1.0 M = 0.025 mol; 0.025 mol in 0.500 L = 0.050 M.</p></div>

<div class="ex"><b>Example 2: from mg/mL to molar</b><p>A protein of molar mass 50,000 g/mol (50 kDa) is at 5 mg/mL. What is its molarity?</p>
<p>5 mg/mL = 5 g/L. $\frac{5}{50{,}000}=1.0\times10^{-4}$ M = 100 µM. Proteins are heavy, so a solution that looks concentrated by mass is quite dilute in molecules.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Using millilitres in $C=n/V$.</b> Molarity is per litre; convert mL to L.</p>
<p><b>Adding the full volume of solvent instead of making up to the mark.</b> The final solution volume is what counts.</p>
<p><b>Forgetting $i$.</b> 1 M NaCl has 2 M of particles; its osmotic effect is twice that of 1 M glucose.</p>
<p><b>Thinking water moves toward fewer particles.</b> Water flows toward the more concentrated side, diluting it.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does $C_1V_1=C_2V_2$ hold, and when would it fail? (Hint: what if a reaction happens?)</li>
<li>Why are gases less soluble in warm water while most solids are more soluble?</li>
<li>Why do colligative properties depend on particle count but not identity?</li>
<li>Explain in terms of water movement why a red blood cell bursts in pure water.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How do you make 500 mL of 50 mM Tris from a 1 M stock?</p><details><summary>Show solution</summary><p>$V_1=\frac{0.05\times500}{1}=25$ mL of stock, made up to 500 mL.</p></details></div>
<div class="prob"><p>Convert 5 mg/mL of a 50 kDa protein to µM.</p><details><summary>Show solution</summary><p>5 g/L ÷ 50,000 g/mol = $10^{-4}$ M = 100 µM.</p></details></div>
<div class="prob"><p>What is the osmotic pressure of 0.15 M NaCl at 37 °C?</p><details><summary>Show solution</summary><p>$\Pi=iCRT=2\times0.15\times0.08206\times310=7.6$ atm.</p></details></div>
<div class="prob"><p>A 1:10 serial dilution repeated 6 times from 1 mM gives what concentration?</p><details><summary>Show solution</summary><p>$10^{-3}\times10^{-6}=10^{-9}$ M = 1 nM.</p></details></div>
<div class="prob"><p>What mass of glucose (180.2 g/mol) do you need for 200 mL of 0.25 M solution?</p><details><summary>Show solution</summary><p>$0.25\times0.200\times180.2=9.01$ g.</p></details></div>
<div class="prob"><p>Lead in drinking water is measured at 15 ppb. Express this in µg/L and in molarity (Pb 207.2 g/mol).</p><details><summary>Show solution</summary><p>15 ppb ≈ 15 µg/L. $\frac{15\times10^{-6}}{207.2}=7.2\times10^{-8}$ M, about 72 nM.</p></details></div>
<div class="prob"><p>Which lowers the freezing point of water more: 1 mol of glucose or 1 mol of CaCl₂ (each in 1 kg of water)? By what factor?</p><details><summary>Show solution</summary><p>CaCl₂ gives 3 particles (Ca²⁺ + 2Cl⁻) versus 1 for glucose: three times the depression (ideally, $3\times1.86=5.6$ °C versus 1.86 °C).</p></details></div>
<div class="prob"><p>Is 5% w/v glucose (180 g/mol) roughly isotonic with blood (about 300 mOsm/L)?</p><details><summary>Show solution</summary><p>50 g/L ÷ 180 = 0.278 M, $i=1$: 278 mOsm/L. Close to isotonic, which is why "D5W" can be given intravenously.</p></details></div>
</div>
''', ['d3-5'])
