L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d10-12', 'Advanced', r'''
<p>Yeast has been turning sugar into ethanol for thousands of years, and it is very good at it: from 100 g of glucose it can make about 51 g of ethanol, the maximum the chemistry allows. Now ask yeast to make a drug precursor instead, and a first attempt typically yields milligrams per litre, far short of what a factory needs. That gap is the subject of <b>metabolic engineering</b>: metabolism evolved to make more cells, not your molecule, and redirecting it means reasoning quantitatively about stoichiometry, cofactors, enzyme levels and the economics of a 100 000-litre tank.</p>

<h2>Core ideas</h2>
<p>Three questions organise any project: what is the best possible yield, where is the flux actually going, and what will it cost at scale.</p>

<h3>1. The theoretical yield comes from atom and electron bookkeeping</h3>
<p>Before engineering anything, compute the ceiling. For ethanol from glucose the balanced reaction is $\mathrm{C_6H_{12}O_6\rightarrow2\,C_2H_5OH+2\,CO_2}$: two ethanol molecules weigh $2\times46.07=92.1$ g against 180.2 g of glucose, so the maximum is 0.511 g per g, and industry reaches 90 to 95% of it because some carbon must build cells. That ratio is set by conservation of atoms; no enzyme can beat it.</p>
<p> Two further ledgers constrain real pathways. <b>Redox balance</b>: every oxidation produces NADH or NADPH that must be consumed, so a pathway needing NADPH while the host supplies NADH wastes carbon rebalancing. <b>Energy balance</b>: pathways that consume ATP make the cell burn substrate for energy, lowering yield below the carbon limit. Reduced products such as fatty acids and terpenes need more electrons per carbon than sugar provides, so their maximum carbon yield is intrinsically lower. Doing this arithmetic first tells you whether a target is worth pursuing at all.</p>

<h3>2. Flux balance analysis: predictions without kinetics</h3>
<p>A genome-scale model lists every known reaction as a column of a <b>stoichiometric matrix</b> $S$, where $S_{ij}$ is how many molecules of metabolite $i$ reaction $j$ consumes or produces. Internal metabolites do not accumulate, so the fluxes $\mathbf v$ satisfy the steady-state condition</p>
$$S\mathbf v=0,\qquad v_j^{min}\le v_j\le v_j^{max}.$$
<p> With a few thousand reactions this is underdetermined: many flux distributions satisfy it. <b>Flux balance analysis</b> picks one by maximising an objective, usually biomass production, subject to an uptake bound such as a fixed glucose rate. Because constraints and objective are linear, this is a linear program, solved for genome-scale models in seconds. The striking thing is what it does <em>not</em> need: no enzyme concentrations and no rate constants, which is why it scales to whole genomes when kinetic modelling does not. The price is that it predicts only what is stoichiometrically possible under the assumed objective, so it can be confidently wrong when regulation or enzyme capacity is limiting.</p>
<p>FBA predicts growth after gene knockouts and maximum product yield, and strain-design algorithms such as OptKnock search for knockout sets that make the product a by-product of growth, so selection works for you rather than against you. To see what the cell actually does, <b>13C flux analysis</b> feeds labelled glucose and measures labelling in amino acids; because pathways scramble carbon differently, the pattern reveals which routes carried the flux.</p>

<h3>3. Why no single enzyme is "the" bottleneck</h3>
<p> The intuitive picture of a single rate-limiting step is usually wrong. Metabolic control analysis defines a <b>flux control coefficient</b> for each enzyme, the fractional change in pathway flux per fractional change in its activity, and the summation theorem says these add to 1 across the pathway. Control is shared: a typical coefficient of 0.1 means doubling that enzyme raises flux by only about 10%. This explains a common disappointment, overexpressing one enzyme and seeing almost nothing, and it argues for raising several steps together, or for removing the real constraint: often precursor supply, cofactor availability or feedback inhibition.</p>

<h3>4. Engineering strategies</h3>
<ul>
<li><b>Push:</b> boost precursor supply and relieve feedback inhibition, often with a feedback-insensitive enzyme variant.</li>
<li><b>Pull:</b> raise downstream steps so intermediates do not accumulate, and export the product so it cannot inhibit its own synthesis.</li>
<li><b>Block:</b> delete competing branches draining the same precursor, while respecting viability, since many branches also feed growth.</li>
<li><b>Balance:</b> match expression across the pathway with promoter and ribosome-binding-site libraries. Unbalanced expression wastes the protein budget and lets toxic intermediates build up; it is usually the most effective knob.</li>
<li><b>Regulate dynamically:</b> a biosensor that responds to an intermediate can switch pathway genes on only when that intermediate accumulates, giving feedback control inside the cell.</li>
<li><b>Tolerate the product:</b> ethanol, organic acids and terpenes damage membranes, so host tolerance often limits titre regardless of pathway flux.</li>
</ul>

<h3>5. Scale-up: the tank imposes its own physics</h3>
<p> A strain that works in a shake flask can fail in a 100 m³ tank for reasons unrelated to genetics. Oxygen is the classic one: it is barely soluble in water, about 7 mg/L at saturation in air, so it must be transferred continuously, at a rate $OTR=k_La(C^*-C)$. With a good industrial $k_La$ of 200 h⁻¹ the ceiling is roughly $200\times0.007=1.4$ g per litre per hour. A culture at 10 g dry cells per litre respiring at 10 mmol O₂ per gram per hour demands $10\times10\times32/1000=3.2$ g per litre per hour, more than double the supply, so it goes oxygen-limited and makes by-products instead. Large tanks also mix slowly, so cells pass through zones of differing substrate and oxygen concentration. <b>Fed-batch</b> operation keeps sugar low and so avoids overflow metabolism and oxygen spikes. Genetic stability matters too: over the many generations needed to fill a large tank, a mutant that has lost the pathway grows faster and can take over. Finally, <b>downstream processing</b> often dominates cost, so a tenfold higher titre is valuable even at unchanged yield.</p>

<h3>6. Economics decides which projects exist</h3>
<p> Three numbers are tracked: <b>titre</b> (g/L, setting separation cost), <b>rate</b> (g/L/h, setting how much equipment you need) and <b>yield</b> (g product per g substrate, setting raw-material cost). As a rough floor, if glucose costs USD 0.30 per kg and your yield is 0.5 g/g, feedstock alone costs USD 0.60 per kg of product, before capital, energy or purification. That explains the pattern of successes: biologics such as insulin and antibodies, and high-value ingredients and drug precursors such as the semi-synthetic artemisinin route; commodity fuels are much harder and need cheap feedstock.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: how good is 42 g/L of ethanol from 100 g/L of glucose?</b>
<p>Observed yield $=0.42$ g/g against 0.511 theoretical, so 82% of maximum. The missing 18% went into biomass, glycerol (made to rebalance NADH) and other by-products, and the remaining upside is at most 22%, not unlimited.</p></div>
<div class="ex"><b>Example 2: will the tank keep up?</b>
<p>A fed-batch process reaches 30 g/L of cells with a specific oxygen demand of 5 mmol/g/h. Can a vessel with $k_La=300$ h⁻¹ supply it?</p>
<p>Demand $=30\times5=150$ mmol/L/h $=4.8$ g/L/h; supply $=300\times0.007=2.1$ g/L/h. No: the culture would be oxygen-limited. Options: enrich the gas with oxygen or raise pressure (raising $C^*$), increase agitation (raising $k_La$), or slow the feed so cells respire more slowly.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Reporting titre without yield and rate.</b> All three decide viability.</li>
<li><b>Hunting for the one rate-limiting enzyme.</b> Control is distributed; expect to change several steps, and note that maximising every enzyme wastes the protein budget and accumulates toxic intermediates.</li>
<li><b>Trusting FBA predictions as biology.</b> It assumes a steady state and an objective; regulation and enzyme capacity can make the predicted optimum unreachable.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>How do you compute a theoretical yield, and why can no enzyme beat it?</li>
<li>Why can flux balance analysis predict growth without kinetic parameters, and at what cost?</li>
<li>What does the summation theorem imply about overexpressing one enzyme?</li>
<li>Why does higher titre reduce cost at unchanged yield?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why balance expression levels rather than maximising every enzyme?</p><details><summary>Show solution</summary><p>Protein synthesis consumes a fixed budget of resources, so overexpressing everything slows growth, and mismatched steps let intermediates accumulate, which can be toxic and inhibitory. Flux is highest when each step's capacity roughly matches the pathway flux.</p></details></div>
<div class="prob"><p>What does flux balance analysis need, and what does it not need?</p><details><summary>Show solution</summary><p>It needs the stoichiometric matrix, flux bounds (including substrate uptake) and an objective function. It does not need enzyme concentrations or kinetic constants, because it assumes steady state and optimises within stoichiometric constraints.</p></details></div>
<div class="prob"><p>A process gives 30 g/L of ethanol from 80 g/L of glucose. What percentage of the theoretical yield is that?</p><details><summary>Show solution</summary><p>Yield $=30/80=0.375$ g/g; theoretical is 0.511, so $0.375/0.511=73\%$.</p></details></div>
<div class="prob"><p>An enzyme has a flux control coefficient of 0.05. You double its expression. What change in pathway flux do you expect?</p><details><summary>Show solution</summary><p>Roughly 5%, and only if the coefficient stays constant; control coefficients shift as the system changes, so gains shrink further.</p></details></div>
<div class="prob"><p>A culture at 20 g/L of cells consumes 8 mmol O₂ per gram per hour. What $k_La$ is needed, assuming saturation at 7 mg/L and near-zero dissolved oxygen?</p><details><summary>Show solution</summary><p>Demand $=160$ mmol/L/h $=5.1$ g/L/h. Required $k_La=5.1/0.007\approx730$ h⁻¹, which is beyond typical large vessels, so you would enrich with oxygen, raise pressure, or limit growth by feeding.</p></details></div>
<div class="prob"><p>Why is downstream processing often the biggest cost?</p><details><summary>Show solution</summary><p>The product is dilute in a complex broth of cells, media and by-products, so large volumes must be separated, which is equipment- and energy-intensive and loses product at each step.</p></details></div>
<div class="prob"><p>After 60 generations in a production tank, titre collapses although the strain was fine in the seed culture. What is the likely cause, and one design response?</p><details><summary>Show solution</summary><p>Genetic instability: non-producing mutants (plasmid loss, pathway deletion or promoter mutation) grow faster because they avoid the metabolic burden and take over the population. Responses include integrating the pathway into the chromosome, coupling production to growth so that non-producers are not fitter, and using dynamic regulation to delay the burden until the growth phase is over.</p></details></div>
</div>
''', ['d4-35', 'd4-5', 'd10-11'])
