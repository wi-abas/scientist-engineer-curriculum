L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-5', 'Core', r'''
<p>Skip breakfast and your blood glucose barely moves. Run a marathon and it still holds steady for hours. Eat a large meal and, within a couple of hours, the excess sugar is out of your blood and tucked away. Your brain, which burns about 120 g of glucose a day and has almost no reserves, never notices. Behind this calm is a network of more than a thousand chemical reactions, constantly rerouting carbon between burning, storing and building, depending on what you last ate and what you are doing. This network is <b>metabolism</b>. This lesson shows how it is organised, why a few steps act as control valves, and how the body switches between "fed" and "fasting" modes. Its failures underlie diabetes and are rewired in cancer.</p>

<h2>Core ideas</h2>

<h3>1. Two directions, linked by carriers</h3>
<p>Metabolism has two halves. <b>Catabolism</b> breaks molecules down (sugars, fats, proteins) and releases energy. <b>Anabolism</b> builds large molecules from small ones and consumes energy. The two are linked by a handful of carrier molecules that move energy and electrons from one side to the other.</p>
<ul>
<li><b>ATP</b> carries usable energy. Its hydrolysis to ADP releases about 50 kJ/mol in cell conditions, which drives uphill reactions. You recycle roughly your own body weight of ATP each day.</li>
<li><b>NADH</b> and <b>FADH₂</b> carry high-energy electrons from fuel to the mitochondria, where they are cashed in for ATP.</li>
<li><b>NADPH</b> carries electrons the other way, into building reactions (making fats, cholesterol, nucleotides) and antioxidant defence.</li>
<li><b>Acetyl-CoA</b> carries two-carbon units: the common product of breaking down sugars, fats and many amino acids.</li>
</ul>
<p>Why keep NADH and NADPH separate when they differ only by one phosphate? Because it lets the cell run burning and building at the same time without mixing them up. Cells keep NADH mostly oxidised (as NAD⁺, ready to accept electrons from fuel) and NADPH mostly reduced (ready to donate electrons to build). Two separate pools, held at opposite ratios, push electrons in opposite directions.</p>

<h3>2. The map: a few main roads and hubs</h3>
<p>The thousand reactions are organised around a few central routes, joined at hub molecules such as glucose-6-phosphate, pyruvate and acetyl-CoA.</p>
<ul>
<li><b>Glycolysis</b> (cytoplasm): glucose → 2 pyruvate, with a net gain of 2 ATP and 2 NADH. It needs no oxygen.</li>
<li><b>Fermentation</b>: without enough oxygen, pyruvate is turned into lactate (in muscle) or ethanol (in yeast). That makes no ATP itself, but it turns NADH back into NAD⁺, which glycolysis needs to keep going.</li>
<li><b>Pyruvate → acetyl-CoA → citric acid cycle → oxidative phosphorylation</b> (mitochondria): full oxidation to CO₂, about 30 ATP per glucose.</li>
<li><b>Pentose phosphate pathway</b>: a side road from glucose-6-phosphate that makes NADPH and the 5-carbon sugar ribose for nucleotides.</li>
<li><b>Glycogen</b> synthesis and breakdown: short-term glucose storage in liver and muscle.</li>
<li><b>Gluconeogenesis</b> (mainly liver): making new glucose from lactate, glycerol and amino acids.</li>
<li><b>Fatty acids</b>: broken down two carbons at a time to acetyl-CoA (β-oxidation), or built up from acetyl-CoA for storage.</li>
<li><b>Amino acids</b>: their carbon skeletons enter the pathways at various points; their nitrogen is removed and excreted as urea.</li>
</ul>

<h3>3. Where control happens, and why there</h3>
<p>A pathway is like a series of pipes. To control the flow, you do not put valves on every pipe; you put one where it matters. Which steps are those? It comes down to thermodynamics. Each reaction has a free energy change $\Delta G=RT\ln\frac{Q}{K}$, where $Q$ is the ratio of products to reactants actually present and $K$ is the ratio at equilibrium.</p>
<p>Most steps in glycolysis run with $\Delta G$ close to zero: they are near equilibrium, so a small change in concentrations can push them either way, and they simply follow whatever flow arrives. A few steps are far from equilibrium, with $\Delta G$ around −20 to −30 kJ/mol. These are effectively one-way: at −23 kJ/mol and 37 °C, the forward rate beats the reverse by $e^{23/2.58}\approx7000$ to 1. In glycolysis they are hexokinase (the first step), <b>phosphofructokinase-1 (PFK-1)</b>, and pyruvate kinase (the last). These are the natural valves: an irreversible step decides how much material enters, and slowing it cannot be undone by mass action downstream. PFK-1 is the first step committed only to glycolysis, so it is the main valve.</p>
<p>Cells turn the valves in four ways, from fastest to slowest:</p>
<ul>
<li><b>Allosteric effectors</b> (milliseconds): molecules bind to the enzyme away from its active site and change its activity. PFK-1 is inhibited by ATP and citrate (signs that energy is plentiful) and activated by AMP (a sign that ATP is running low). The cell checks its own energy charge and adjusts.</li>
<li><b>Covalent modification</b> (seconds to minutes): adding or removing phosphate groups, usually triggered by hormones.</li>
<li><b>Changing enzyme amounts</b> (hours): making more or less of an enzyme through gene expression.</li>
<li><b>Hormones</b> coordinate the whole body: <b>insulin</b>, released after a meal, signals "store"; <b>glucagon</b> (fasting) and <b>adrenaline</b> (stress, exercise) signal "release fuel".</li>
</ul>

<h3>4. Avoiding futile cycles</h3>
<p>Glycolysis and gluconeogenesis go in opposite directions. Their near-equilibrium steps are shared, run backwards. But irreversible steps cannot be run backwards, so gluconeogenesis uses different enzymes to bypass them. For PFK-1 (fructose-6-phosphate + ATP → fructose-1,6-bisphosphate + ADP), the bypass is fructose-1,6-bisphosphatase, which removes the phosphate with water.</p>
<p>If both enzymes ran at full speed together, the net result would be ATP + H₂O → ADP + Pᵢ: a <b>futile cycle</b> that burns ATP and achieves nothing. So the cell regulates them in opposite directions with the same signals. AMP activates PFK-1 and inhibits the bisphosphatase; insulin and glucagon flip both at once. Some animals use a small controlled futile cycle on purpose to make heat, as bumblebees do to warm their flight muscles.</p>

<h3>5. Storing fuel: why fat beats sugar</h3>
<p>The body keeps two fuel stores. Glycogen holds about 400 g in muscle and 100 g in liver, roughly 8 MJ. Fat holds 10–15 kg in a lean adult, about 400–550 MJ, enough for weeks. Why is fat the long-term store? Two reasons. First, fat is more chemically reduced (it is mostly C–H bonds with little oxygen), so burning it releases more energy: about 37 kJ/g versus 17 kJ/g for carbohydrate. Second, glycogen is stored with about 2–3 g of water per gram, while fat is stored dry. Per gram of stored tissue, fat holds about six times as much energy. Stored as glycogen instead, a 12 kg fat reserve would weigh nearly 90 kg.</p>

<h3>6. Fed, fasting and starving</h3>
<p><b>Fed:</b> insulin is high. Muscle and fat cells take up glucose; the liver and muscle build glycogen; excess carbohydrate becomes fat. <b>Fasting (overnight):</b> insulin falls, glucagon rises. The liver breaks down glycogen and releases glucose; fat tissue releases fatty acids, which muscle burns instead of glucose, saving glucose for the brain. <b>Longer fasting (a day or more):</b> liver glycogen runs out, so the liver makes glucose by gluconeogenesis, partly from muscle protein. <b>Starvation (days):</b> the liver turns fatty acids into <b>ketone bodies</b>, which the brain can burn for much of its energy. That spares protein: survival depends on not consuming your own muscle.</p>
<p>Why can't fat simply be turned into glucose? Fatty acids are broken into acetyl-CoA. The step from pyruvate to acetyl-CoA is irreversible, so acetyl-CoA cannot go back to pyruvate. It can enter the citric acid cycle, but each turn adds two carbons and releases two as CO₂, so there is no net gain of carbon to draw off for glucose. (The glycerol backbone of fat, a small part of it, can become glucose.)</p>

<h3>7. Metabolism in disease</h3>
<p>In <b>type 1 diabetes</b>, insulin is missing, so the body behaves as if starving even when blood glucose is high: fat is broken down fast and ketone bodies can build up dangerously. In <b>type 2</b>, tissues respond weakly to insulin. Inherited enzyme defects (<b>inborn errors of metabolism</b>) block one step and cause the substance before it to pile up; in phenylketonuria, phenylalanine accumulates and harms the developing brain unless the diet limits it. Many cancer cells take up glucose greedily and ferment it to lactate even when oxygen is available (the <b>Warburg effect</b>), probably because glycolysis and its side roads quickly supply building blocks for new cells. PET scans exploit this with a radioactive glucose analogue (FDG) that lights up tumours.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a near-equilibrium step versus a valve</b><p>Step A has $K=0.5$ and runs in the cell with $Q=0.4$. Step B has $\Delta G=-25$ kJ/mol. If a downstream blockage made product pile up 10-fold, what happens to each? (Use $RT=2.58$ kJ/mol.)</p>
<p>Step A: $\Delta G=2.58\ln\frac{0.4}{0.5}=-0.58$ kJ/mol. A 10-fold rise in product makes $Q=4$, so $\Delta G=2.58\ln8=+5.4$ kJ/mol: the reaction reverses. Near-equilibrium steps simply follow concentrations.</p>
<p>Step B: a 10-fold product rise adds only $2.58\ln10=5.9$ kJ/mol, giving −19 kJ/mol: still strongly forward. To slow step B, the cell must change the enzyme's activity directly. That is why valves sit at the irreversible steps.</p></div>
<!--fig-->

<div class="ex"><b>Example 2: how long do the stores last?</b><p>A resting adult uses about 8 MJ per day. How long would glycogen alone last, and how long fat?</p>
<p>Glycogen: 500 g × 17 kJ/g ≈ 8.5 MJ, about one day, and the liver's share (which is the part available to other tissues) much less. Fat: 12 kg × 37 kJ/g ≈ 440 MJ, about 55 days. This matches what happens in prolonged fasting: glycogen is gone in a day, then the body runs on fat, with the brain switching largely to ketone bodies.</p></div>
<!--fig-->

<div class="ex"><b>Example 3: cancer's sugar habit</b><p>A tumour cell makes ATP by glycolysis alone (2 ATP per glucose), while a normal cell fully oxidises glucose (about 30). How much more glucose must the tumour cell take up to make the same ATP?</p>
<p>About $30/2=15$ times more. That extra uptake is what an FDG-PET scan detects: tumours appear as bright spots of glucose consumption.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking every enzyme in a pathway controls its rate.</b> Most steps sit near equilibrium and just pass on whatever flux arrives. Control concentrates at a few irreversible steps.</p>
<p><b>Mixing up NADH and NADPH.</b> NADH carries electrons from fuel to ATP production; NADPH supplies electrons for building molecules. Their pools are kept at opposite ratios.</p>
<p><b>Thinking gluconeogenesis is glycolysis run backwards.</b> It shares the reversible steps but must bypass the three irreversible ones with different enzymes.</p>
<p><b>Thinking fat can be turned into glucose.</b> Only the small glycerol part can. The fatty acids become acetyl-CoA, which cannot give a net gain of glucose in humans.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does it make sense for ATP to inhibit, and AMP to activate, PFK-1?</li>
<li>Why is the first <em>committed</em> step of a pathway a good place for its main valve?</li>
<li>What would happen to a cell's ATP if PFK-1 and fructose-1,6-bisphosphatase were both fully active?</li>
<li>Why does the brain switch to ketone bodies during starvation instead of burning fatty acids directly or using more glucose?</li>
<li>Why do untreated type 1 diabetics break down fat even when blood glucose is high?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why must muscle convert pyruvate to lactate during intense exercise?</p><details><summary>Show solution</summary><p>Oxygen supply cannot keep up, so NADH builds up and NAD⁺ runs out. Making lactate regenerates NAD⁺ so glycolysis can keep producing ATP.</p></details></div>
<div class="prob"><p>What would high ATP and citrate levels do to glycolysis?</p><details><summary>Show solution</summary><p>Inhibit PFK-1, slowing glycolysis: the cell already has plenty of energy.</p></details></div>
<div class="prob"><p>Why can't humans make a net amount of glucose from fatty acids?</p><details><summary>Show solution</summary><p>Fatty acids give acetyl-CoA, and pyruvate dehydrogenase is irreversible. The two carbons entering the citric acid cycle leave as two CO₂, so there is no net gain of oxaloacetate to make glucose from.</p></details></div>
<div class="prob"><p>A reaction has $\Delta G=-30$ kJ/mol at 37 °C. By roughly what factor does its forward rate exceed its reverse rate?</p><details><summary>Show solution</summary><p>$e^{30/2.58}=e^{11.6}\approx1\times10^5$. It is effectively irreversible.</p></details></div>
<div class="prob"><p>A cell needs lots of NADPH and ribose to divide. Which pathway does it upregulate?</p><details><summary>Show solution</summary><p>The pentose phosphate pathway, which produces both from glucose-6-phosphate.</p></details></div>
<div class="prob"><p>Estimate how much heavier a person would be if their 12 kg fat store were replaced by glycogen with the same energy (glycogen effectively about 5 kJ per gram of stored tissue, fat 37 kJ/g).</p><details><summary>Show solution</summary><p>Energy $=12\times37=444$ MJ. As glycogen: $444/5\approx89$ kg. About 77 kg heavier.</p></details></div>
<div class="prob"><p>In phenylketonuria, the enzyme that converts phenylalanine to tyrosine is missing. What builds up, and what might become deficient?</p><details><summary>Show solution</summary><p>Phenylalanine (and its by-products) builds up; tyrosine, the product, can become deficient and must come from the diet.</p></details></div>
<div class="prob"><p>After a meal, insulin rises. Name three things it makes happen to fuel.</p><details><summary>Show solution</summary><p>Muscle and fat take up glucose; liver and muscle make glycogen; fat synthesis increases (and breakdown of fat and glycogen is suppressed).</p></details></div>
</div>
''', ['d3-23', 'd3-11'])
