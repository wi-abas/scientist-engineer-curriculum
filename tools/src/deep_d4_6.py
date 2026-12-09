L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-6', 'Core', r'''
<p>Cyanide kills in minutes, yet it does not damage anything you could see under a microscope. It blocks a single protein in your mitochondria, and every cell in your body runs out of usable energy almost at once. A drug once sold for weight loss, dinitrophenol, did the opposite kind of damage: it made mitochondria burn fuel flat out while producing almost no ATP, and patients overheated, sometimes fatally. Both effects point to the same machine. The final stage of respiration does not make ATP directly from food. It first pumps protons across a membrane, building up a store of energy like water behind a dam, and then lets them flow back through a molecular turbine. This lesson follows electrons from glucose to oxygen and does the energy accounting at each step.</p>

<h2>Core ideas</h2>

<h3>1. The overall reaction, done in small steps</h3>
<p>Respiration oxidises glucose completely, to carbon dioxide and water.</p>
$$\text{C}_6\text{H}_{12}\text{O}_6+6\,\text{O}_2\to6\,\text{CO}_2+6\,\text{H}_2\text{O},\qquad\Delta G^{\circ\prime}\approx-2870\text{ kJ/mol}.$$
<p>"Oxidation" here means removing electrons. The carbon atoms in glucose start with plenty of electrons (bonded to hydrogen) and end up in CO₂ having given most of them away. The electrons, with hydrogen ions, end up on oxygen, making water. The cell takes this apart into three stages so that the energy comes out in pieces it can catch: glycolysis in the cytoplasm, then the citric acid cycle in the mitochondrial interior (the <b>matrix</b>), then oxidative phosphorylation on the mitochondrion's inner membrane. The first two stages mostly strip electrons from fuel and load them onto carriers (NAD⁺ becoming NADH, FAD becoming FADH₂). The third cashes them in.</p>

<h3>2. Stage 1: glycolysis</h3>
<p>Glycolysis is ten steps. In the <b>investment phase</b>, two ATP are spent attaching phosphate groups to glucose, which traps it in the cell and makes it easier to split. The 6-carbon sugar is cut into two 3-carbon pieces. In the <b>payoff phase</b>, each piece is oxidised (loading one NADH) and passes its phosphates to ADP, making 2 ATP per piece. This direct transfer of a phosphate from a fuel molecule to ADP is called <b>substrate-level phosphorylation</b>. Net result: 2 pyruvate, 2 ATP, 2 NADH. Only about 5% of glucose's energy has been released; most is still in the pyruvate.</p>

<h3>3. Stage 2: pyruvate oxidation and the citric acid cycle</h3>
<p>Pyruvate enters the mitochondrion, where an enzyme complex removes one carbon as CO₂ and attaches the remaining two-carbon unit to coenzyme A, forming <b>acetyl-CoA</b> and loading one NADH.</p>
<p>The <b>citric acid cycle</b> (also called the Krebs cycle) then oxidises that two-carbon unit. Why a cycle, rather than a straight line? Oxidising a two-carbon group directly is chemically awkward. So the cell attaches it to a 4-carbon carrier, oxaloacetate, to make 6-carbon citrate. Citrate is then oxidised step by step, losing two carbons as CO₂, until oxaloacetate is regenerated, ready to take the next acetyl group. The carrier is recycled; only the acetyl group is consumed. Each turn produces 2 CO₂, 3 NADH, 1 FADH₂ and 1 GTP (equivalent to ATP). Per glucose there are two turns.</p>
<p>Tally of CO₂ per glucose: 2 from pyruvate oxidation plus 4 from the cycle makes 6, matching the overall equation. The carbon you breathe out comes from your food, released here.</p>

<h3>4. Stage 3: the electron transport chain</h3>
<p>Electrons on NADH have a strong tendency to move to oxygen. Chemists measure this tendency with <b>redox potentials</b> $E$, in volts: electrons flow from a carrier with lower $E$ to one with higher $E$, and the free energy released is $\Delta G=-nF\Delta E$, where $n$ is the number of electrons and $F=96\,485$ C/mol.</p>
<p>For NAD⁺/NADH, $E^{\circ\prime}=-0.32$ V; for O₂/H₂O, $+0.82$ V. The difference is 1.14 V, so two electrons release $2\times96\,485\times1.14\approx220$ kJ/mol. Released in one step, that would be wasted as heat. Instead, the electrons pass down a chain of carriers set into the inner membrane, each with a slightly higher redox potential: <b>Complex I</b> takes them from NADH; they pass to a small mobile carrier, ubiquinone; then to <b>Complex III</b>; then to the small protein cytochrome c; then to <b>Complex IV</b>, which hands four electrons at a time to O₂, with four H⁺, making 2 H₂O. FADH₂ enters lower down, via <b>Complex II</b>, skipping Complex I.</p>
<!--fig-->
<p>Complexes I, III and IV use the energy of each drop to pump protons (H⁺) from the matrix across the inner membrane into the space between the two mitochondrial membranes. For each NADH, about 10 protons are pumped; for each FADH₂, which skips Complex I, about 6. Oxygen's job is to be the final electron acceptor. Without it, the chain backs up, pumping stops, and ATP production collapses. Cyanide and carbon monoxide bind Complex IV, which is why they are so deadly.</p>

<h3>5. Chemiosmosis: the proton dam</h3>
<p>Pumping leaves the space outside the matrix with more protons. That gradient stores energy in two forms: a voltage across the membrane (the matrix side is about 150–180 mV negative) and a pH difference (the matrix is about 0.5–1 unit more alkaline). Together they make the <b>proton-motive force</b>, about 200 mV. Peter Mitchell proposed this idea in 1961 against much scepticism, and won the 1978 Nobel Prize for it.</p>
<p>How much energy does each proton carry as it flows back in? Moving a mole of protons through 0.2 V releases $F\times0.2\approx19$ kJ. Making one ATP in cell conditions takes about 50 kJ/mol, so at least three protons are needed per ATP. The protons cannot cross the membrane on their own (they are charged, and membranes block ions), so their only way back is through <b>ATP synthase</b>.</p>

<h3>6. ATP synthase: a rotary motor</h3>
<p>ATP synthase is a real rotary engine. Its membrane part is a ring of identical subunits (the <b>c-ring</b>, 8 subunits in mammals). Each proton that flows through binds to one subunit, letting the ring rotate one step; eight protons turn it once. The ring turns a central shaft that pokes into the head of the enzyme, which has three catalytic sites. As the shaft turns, it forces each site through three shapes in turn: one binds ADP and phosphate, one squeezes them into ATP, one releases ATP. So one full turn makes 3 ATP from 8 protons, about 2.7 protons per ATP. Moving ADP and phosphate into the matrix and ATP out costs about one more proton, giving about 3.7 protons per ATP. It spins at over 100 turns per second, and when run backwards, using ATP, it pumps protons.</p>

<h3>7. The yield, and why it is not a whole number</h3>
<p>NADH: 10 protons ÷ 3.7 per ATP ≈ 2.7, usually quoted as 2.5. FADH₂: 6 ÷ 3.7 ≈ 1.6, quoted as 1.5. Because the link between electrons and ATP passes through a shared gradient, the yield need not be a whole number, and it varies with conditions. Per glucose: 10 NADH × 2.5 + 2 FADH₂ × 1.5 + 4 ATP made directly = 32. Glycolysis's NADH is made in the cytoplasm and must hand its electrons into the mitochondrion by a shuttle, which in some tissues loses some value, so textbooks quote 30–32. Close to 90% of the ATP comes from oxidative phosphorylation.</p>
<!--fig-->

<h3>8. Uncouplers and brown fat</h3>
<p>Normally, electron flow and ATP synthesis are coupled: if ATP is not being used, ADP runs short, ATP synthase stops, the gradient builds up until it resists further pumping, and electron flow slows. The cell burns fuel only as fast as it spends ATP.</p>
<p>An <b>uncoupler</b> breaks this link by letting protons leak back across the membrane without passing through ATP synthase. Dinitrophenol (DNP) does this by carrying protons across. The gradient collapses, so the chain runs flat out trying to restore it, burning fuel rapidly; the energy becomes heat, not ATP. Nature uses the same trick deliberately: <b>brown fat</b> contains a protein called UCP1 (thermogenin) that opens a controlled proton leak, turning fat into heat. Newborn babies and hibernating animals use it to stay warm.</p>

<h3>9. More than power stations</h3>
<p>Mitochondria also make building blocks (haem, some amino acids, parts of steroid hormones), store calcium, produce reactive oxygen species as both signals and a source of damage, and trigger programmed cell death (<b>apoptosis</b>) by releasing cytochrome c into the cytoplasm. They have their own small circle of DNA, about 16 500 base pairs, encoding 13 proteins of the electron transport chain. It is inherited only from the mother, and mutations in it cause mitochondrial diseases that hit energy-hungry tissues such as brain and muscle hardest.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the energy of the drop</b><p>FADH₂ hands electrons to ubiquinone at about $E\approx0.0$ V. How much energy do its two electrons release on the way to oxygen, compared with NADH's?</p>
<p>$\Delta E=0.82-0.0=0.82$ V. $\Delta G=-2\times96\,485\times0.82\approx-158$ kJ/mol, versus −220 for NADH. The missing part corresponds to Complex I, which FADH₂ skips. Less energy means fewer protons pumped (6 versus 10), and so fewer ATP (1.5 versus 2.5).</p></div>

<div class="ex"><b>Example 2: how efficient is the whole process?</b><p>Using 32 ATP per glucose and about 50 kJ/mol per ATP, what fraction of glucose's 2870 kJ/mol is captured?</p>
<p>$32\times50=1600$ kJ, so about 56%. Using the standard value of 30.5 kJ/mol per ATP it would be about 34%; the true figure in cells lies in between, roughly 40–55%. The rest is released as heat, which keeps you at 37 °C.</p></div>

<div class="ex"><b>Example 3: protons per turn</b><p>Yeast ATP synthase has a c-ring of 10 subunits. How many protons per ATP does it need (ignoring transport)? Is that better or worse for the cell than the mammalian 8?</p>
<p>A full turn still makes 3 ATP, but now takes 10 protons: $10/3\approx3.3$ protons per ATP, versus 2.7 in mammals. Yeast gets fewer ATP per proton but can make ATP against a smaller proton-motive force, since each ATP is paid for by more protons.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking oxygen becomes CO₂.</b> Oxygen accepts electrons and becomes water. The carbon and oxygen in exhaled CO₂ come from the food (and water) in the citric acid cycle.</p>
<p><b>Thinking the electron transport chain makes ATP.</b> It pumps protons. ATP synthase makes ATP, powered by protons flowing back.</p>
<p><b>Expecting whole-number yields.</b> The gradient links electrons to ATP loosely, so 2.5 and 1.5 are averages, and real yields vary.</p>
<p><b>Thinking glycolysis needs oxygen.</b> It does not. But without oxygen the mitochondria stop recycling NADH, so cells must ferment to regenerate NAD⁺.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does the cell pass electrons through several complexes rather than straight from NADH to oxygen?</li>
<li>Why can't protons simply leak back across the inner membrane?</li>
<li>In a resting muscle with plenty of ATP, why does oxygen consumption fall?</li>
<li>Why do uncouplers raise body temperature?</li>
<li>Why does blocking Complex IV stop ATP production from both NADH and FADH₂?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How many CO₂ molecules are produced per glucose, and where?</p><details><summary>Show solution</summary><p>6: 2 at the pyruvate-to-acetyl-CoA step and 4 in the citric acid cycle.</p></details></div>
<div class="prob"><p>Compute the ATP per glucose from 10 NADH, 2 FADH₂ and the substrate-level ATP.</p><details><summary>Show solution</summary><p>$10(2.5)+2(1.5)+4=32$; about 30 if moving cytoplasmic NADH into the mitochondrion costs some value.</p></details></div>
<div class="prob"><p>Why does DNP (an uncoupler) cause weight loss and dangerous fever?</p><details><summary>Show solution</summary><p>The proton gradient leaks away as heat without making ATP, so the body burns fuel much faster to meet its ATP needs, and body temperature can rise out of control.</p></details></div>
<div class="prob"><p>What is the free energy released when 2 electrons fall through 1.14 V?</p><details><summary>Show solution</summary><p>$\Delta G=-nF\Delta E=-2\times96\,485\times1.14\approx-220$ kJ/mol.</p></details></div>
<div class="prob"><p>A proton-motive force of 180 mV: how much energy per mole of protons, and what is the minimum number of protons for one ATP costing 50 kJ/mol?</p><details><summary>Show solution</summary><p>$96\,485\times0.18\approx17.4$ kJ/mol. $50/17.4\approx2.9$, so at least 3 protons.</p></details></div>
<div class="prob"><p>Oligomycin blocks ATP synthase. What happens to oxygen consumption, and why?</p><details><summary>Show solution</summary><p>It falls. Protons can no longer flow back through ATP synthase, so the gradient builds up until pumping becomes too hard, and electron flow (and oxygen use) slows. Adding an uncoupler would restart oxygen consumption.</p></details></div>
<div class="prob"><p>Label the oxygen in the water a cell drinks with ¹⁸O. Can it appear in exhaled CO₂?</p><details><summary>Show solution</summary><p>Yes. Water is added during the citric acid cycle, and its oxygen atoms can end up in the CO₂ released. (Conversely, the O₂ you breathe ends up in water.)</p></details></div>
<div class="prob"><p>Why are mitochondrial diseases often worst in the brain, heart and muscles?</p><details><summary>Show solution</summary><p>These tissues use the most ATP and depend most heavily on oxidative phosphorylation, so a defect in the electron transport chain or ATP synthase hits them hardest.</p></details></div>
</div>
''', ['d4-5', 'd3-10'])
