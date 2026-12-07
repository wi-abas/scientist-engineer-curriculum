L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-23', 'Core', r'''
<p>Set a sugar cube on fire and it burns in a flash, giving off its energy as heat and light. Eat the same sugar and that energy ends up lifting your arm, firing your neurons and copying your DNA, at 37 °C, with no flame. How does a cell release the energy of burning without the fire, and catch it in a form it can spend? The answer runs through a few kinds of molecules and a few rules of chemistry: proteins that fold into machines, enzymes that make slow reactions fast, a small molecule (ATP) used as cash, and a step-by-step "slow burn" of glucose. Biochemistry is the chemistry of life, and it links the chemistry you know to molecular biology, medicine and drug design.</p>

<h2>Core ideas</h2>

<h3>1. Four kinds of molecule, all built the same way</h3>
<p>Almost everything in a cell, apart from water and salts, belongs to four classes of molecule. Three of them are <b>polymers</b>: long chains made by joining small units (monomers), like beads on a string. Proteins are chains of amino acids, nucleic acids (DNA and RNA) are chains of nucleotides, and the big carbohydrates (starch, glycogen, cellulose) are chains of sugars. The fourth class, the <b>lipids</b> (fats, phospholipids, steroids such as cholesterol), are not long chains; what they share is that they are oily and do not mix with water.</p>
<p>The joining chemistry is the same each time. Two monomers link by a <b>condensation</b> reaction, which removes a molecule of water; the reverse, <b>hydrolysis</b>, adds water to break the link. In water, hydrolysis is usually the favourable direction, so building a polymer costs energy and digestion (hydrolysis of food polymers) releases monomers. One set of building rules gives the cell an unlimited variety of products: 20 kinds of amino acid in a chain 300 long can be arranged in $20^{300}$ ways.</p>
<p>Roughly: proteins do the work, nucleic acids carry information, carbohydrates are fuel, fuel stores and building material, and lipids store energy densely and form membranes.</p>

<h3>2. Amino acids and why charge depends on pH</h3>
<p>Every amino acid has the same backbone: a central carbon carrying an amino group (–NH₂), a carboxyl group (–COOH), a hydrogen and a <b>side chain</b> R. The side chain is what makes the 20 different. Some are oily (hydrophobic: leucine, valine, phenylalanine), some are polar but uncharged (serine, asparagine), some are acidic (aspartate, glutamate) and some are basic (lysine, arginine). A few are special: glycine (side chain just H) is flexible, proline makes a stiff kink, and two cysteines can join into a disulfide bridge that staples a protein together.</p>
<p>Whether a side chain carries a charge follows from acid–base chemistry. For a group with acid strength $\text{p}K_a$, the Henderson–Hasselbalch equation says</p>
$$\text{pH}=\text{p}K_a+\log\frac{[\text{base form}]}{[\text{acid form}]}.$$
<p>Aspartate's side-chain carboxyl has $\text{p}K_a\approx3.9$. At pH 7 the ratio of deprotonated (–COO⁻) to protonated (–COOH) form is $10^{7-3.9}\approx1300$, so it is essentially always negative. Lysine's side-chain amine has $\text{p}K_a\approx10.5$; at pH 7 the protonated form (–NH₃⁺) outnumbers the neutral one by $10^{3.5}\approx3000$, so it is positive. <b>Histidine</b> is the interesting one: its $\text{p}K_a\approx6$ sits close to body pH, so at pH 7 about one in eleven histidines is protonated, and a small shift in its surroundings flips it. That is why histidine so often sits in enzyme active sites, handing protons back and forth.</p>

<h3>3. Why proteins fold</h3>
<p>A newly made protein is a floppy chain, yet within seconds most fold into one precise 3D shape, and that shape decides what the protein does. The main driving force is the <b>hydrophobic effect</b>. Water molecules next to an oily side chain cannot form their usual hydrogen bonds in all directions, so they are forced into ordered cages. Burying the oily side chains together in the core of the protein frees that water, raising its entropy; the folded state wins. The polar and charged side chains end up on the surface, facing water. Hydrogen bonds, salt bridges between + and − side chains, and disulfide bridges then fix the details.</p>
<p>We describe the result in four levels. <b>Primary structure</b> is the sequence of amino acids. <b>Secondary structure</b> is local regular patterns held by backbone hydrogen bonds: the α-helix (a coil with a hydrogen bond from each backbone C=O to the N–H four residues along) and the β-sheet (strands lying side by side). <b>Tertiary structure</b> is the full 3D fold of one chain. <b>Quaternary structure</b> is how several chains pack together; haemoglobin is four chains.</p>
<p>Because the sequence decides the fold, a single changed amino acid can matter enormously. In sickle-cell disease, one glutamate (charged, on haemoglobin's surface) becomes valine (oily). The new oily patch sticks to a pocket on a neighbouring haemoglobin, and when oxygen is released the molecules stack into long fibres that deform red blood cells.</p>

<h3>4. Enzymes: lowering the hill</h3>
<p>Most reactions in a cell are favourable (they release free energy) but absurdly slow, because molecules must first pass through a high-energy, strained arrangement called the <b>transition state</b>. The height of that hill, the activation energy $E_a$, sets the rate: the fraction of collisions energetic enough to get over goes as $e^{-E_a/RT}$. An <b>enzyme</b> is a protein catalyst whose <b>active site</b> binds the reactant (the <b>substrate</b>) and holds it in a shape close to the transition state, with charged and acidic or basic side chains placed just right to help. That lowers the hill without changing the start or end points, so the enzyme speeds the reaction both ways and does not change where equilibrium lies.</p>
<p>How much does lowering the hill help? At 37 °C, $RT=2.58$ kJ/mol. Lowering $E_a$ by 40 kJ/mol multiplies the rate by $e^{40/2.58}=e^{15.5}\approx5\times10^6$. Equivalently, every 5.9 kJ/mol (that is $RT\ln10$) buys a factor of ten. Real enzymes reach factors of $10^6$ to $10^{17}$.</p>

<h3>5. Enzyme kinetics: deriving the Michaelis–Menten equation</h3>
<p>Add more substrate and an enzyme works faster, but only up to a limit. To see why, write the simplest mechanism: enzyme E binds substrate S to form a complex ES, which either falls apart again or converts S into product P.</p>
$$\text{E}+\text{S}\;\underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}}\;\text{ES}\;\xrightarrow{k_2}\;\text{E}+\text{P}$$
<p>Soon after mixing, ES is formed as fast as it is used up (the <b>steady state</b>):</p>
$$k_1[\text{E}][\text{S}]=(k_{-1}+k_2)[\text{ES}].$$
<p>The enzyme is either free or bound, so $[\text{E}]=[\text{E}]_0-[\text{ES}]$, where $[\text{E}]_0$ is the total enzyme. Define $K_m=\frac{k_{-1}+k_2}{k_1}$. Substituting, $([\text{E}]_0-[\text{ES}])[\text{S}]=K_m[\text{ES}]$, so</p>
$$[\text{ES}]=\frac{[\text{E}]_0[\text{S}]}{K_m+[\text{S}]}.$$
<p>The rate is $v=k_2[\text{ES}]$. The largest possible rate, with every enzyme busy, is $V_{max}=k_2[\text{E}]_0$. So</p>
$$v=\frac{V_{max}[\text{S}]}{K_m+[\text{S}]}.$$
<p>Read it in three regimes. When $[\text{S}]\ll K_m$, $v\approx\frac{V_{max}}{K_m}[\text{S}]$: rate is proportional to substrate, because most enzymes are idle, waiting. When $[\text{S}]\gg K_m$, $v\approx V_{max}$: every enzyme is busy and more substrate cannot help (the enzyme is <b>saturated</b>, like a checkout with a queue). When $[\text{S}]=K_m$, $v=\frac{V_{max}}2$, which gives $K_m$ its practical meaning: the substrate level at which the enzyme runs at half speed. A low $K_m$ means the enzyme works well even when substrate is scarce. $k_2$ (also called $k_{cat}$) is the number of substrate molecules one enzyme turns over per second when saturated: from about 1 to over a million.</p>

<h3>6. Inhibitors and regulation</h3>
<p>A cell must switch enzymes up and down, and most drugs work by blocking an enzyme or a receptor. The mechanism decides the kinetics.</p>
<ul>
<li>A <b>competitive inhibitor</b> resembles the substrate and occupies the active site. It only blocks enzymes it happens to be sitting in, so flooding the system with substrate outcompetes it: $V_{max}$ is unchanged, but more substrate is needed to reach half speed. The apparent $K_m$ becomes $K_m(1+[\text{I}]/K_i)$, where $K_i$ is the inhibitor concentration that occupies half the free enzyme.</li>
<li>A <b>non-competitive inhibitor</b> binds elsewhere and disables the enzyme whether or not substrate is bound. Effectively it removes a fraction of the enzyme, so $V_{max}$ falls to $V_{max}/(1+[\text{I}]/K_i)$ while $K_m$ stays the same. No amount of substrate rescues it.</li>
</ul>
<p>Cells also use <b>allosteric regulation</b> (a molecule binding at a second site changes the enzyme's shape and activity; often the end product of a pathway shuts down its first enzyme, called feedback inhibition) and <b>covalent modification</b>, especially adding a phosphate group (phosphorylation), which switches many enzymes on or off in seconds.</p>

<h3>7. ATP: the cell's energy currency</h3>
<p>Building proteins, pumping ions and contracting muscle are all uphill: they have positive $\Delta G$ and will not happen alone. The cell drives them by <b>coupling</b> each one to a downhill reaction, almost always the hydrolysis of <b>ATP</b> (adenosine triphosphate):</p>
$$\text{ATP}+\text{H}_2\text{O}\to\text{ADP}+\text{P}_i,\qquad\Delta G^{\circ\prime}\approx-30.5\text{ kJ/mol}.$$
<p>Why is this downhill? The three phosphates carry four negative charges packed close together, which repel; the products are better stabilised by water and by resonance. In a real cell, ATP is kept far above its equilibrium level, so the actual $\Delta G$ is about −50 to −57 kJ/mol.</p>
<p>Free energies add when reactions share an intermediate. Making glutamine from glutamate and ammonia has $\Delta G^{\circ\prime}=+14.2$ kJ/mol: uphill. The enzyme first transfers a phosphate from ATP onto glutamate, then lets ammonia replace it. The overall reaction is glutamate + NH₃ + ATP → glutamine + ADP + Pᵢ, with $\Delta G^{\circ\prime}=14.2-30.5=-16.3$ kJ/mol: downhill. You turn over roughly your own body weight in ATP each day: it is cash, spent and remade constantly, not savings. <b>NADH</b> and <b>FADH₂</b> are the matching carriers of high-energy electrons.</p>

<h3>8. Metabolism: a slow burn in stages</h3>
<p>Burning glucose releases a lot of energy:</p>
$$\text{C}_6\text{H}_{12}\text{O}_6+6\text{O}_2\to6\text{CO}_2+6\text{H}_2\text{O},\qquad\Delta G^{\circ\prime}\approx-2870\text{ kJ/mol}.$$
<p>One ATP is worth about 50 kJ/mol in the cell. Releasing 2870 kJ in one step would waste nearly all of it as heat, like trying to pay for coffee with a gold bar and getting no change. So cells take glucose apart in dozens of small steps, each releasing an amount the cell can catch. <b>Catabolism</b> is this breaking down to release energy; <b>anabolism</b> is building up, which spends it. The route for glucose has three stages.</p>
<ul>
<li><b>Glycolysis</b> (in the cytoplasm, no oxygen needed): glucose (6 carbons) is split into 2 pyruvate (3 carbons each). It invests 2 ATP and makes 4, a net gain of 2 ATP, and loads 2 NADH.</li>
<li><b>The citric acid cycle</b> (in mitochondria): each pyruvate loses a CO₂ to become acetyl-CoA (making 1 NADH), and the cycle oxidises the remaining two carbons to 2 CO₂. Per glucose, the two turns give 6 NADH, 2 FADH₂ and 2 ATP (as GTP). The CO₂ you breathe out comes from here: the mass of fat you lose leaves mostly through your lungs.</li>
<li><b>Oxidative phosphorylation</b> (inner mitochondrial membrane): NADH and FADH₂ hand their electrons to a chain of proteins, the <b>electron transport chain</b>, which passes them step by step to oxygen, making water. The energy released at each step pumps protons (H⁺) out across the membrane. The protons flow back through <b>ATP synthase</b>, a rotary motor that makes ATP as it turns, like a water wheel driven by a dam.</li>
</ul>
<p>We can check the ATP yield from the energy. Electrons going from NADH to O₂ drop through a voltage of about 1.14 V. Two electrons per NADH give $\Delta G=-nF\Delta E=-2\times96\,485\times1.14\approx-220$ kJ/mol, enough to pump about 10 protons. The proton gradient is worth about 0.2 V, or $F\times0.2\approx19$ kJ per mole of protons, so making one ATP (about 50 kJ/mol) needs at least 3 protons; with the cost of transport it takes about 4. So each NADH yields about $10/4=2.5$ ATP, and each FADH₂ (whose electrons enter lower down the chain) about 1.5.</p>
<p>Fats are burned by chopping fatty acids two carbons at a time into acetyl-CoA (<b>β-oxidation</b>), which then enters the citric acid cycle; amino acids feed in at several points. Without oxygen, cells fall back on glycolysis alone, turning pyruvate into lactate (muscle) or ethanol (yeast) to recycle NAD⁺.</p>

<h3>9. Information flow</h3>
<p>The information for every protein is stored in DNA, copied into RNA (<b>transcription</b>) and read three bases at a time to build the protein (<b>translation</b>). The biology lessons build this up in depth, along with the lab methods (chromatography, gel electrophoresis, mass spectrometry, structure determination) that let biochemists study molecules they cannot see.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: charge of a peptide</b><p>What is the net charge of the side chains of the peptide Lys–His–Asp–Glu at pH 7, and at pH 2? Use $\text{p}K_a$ values Lys 10.5, His 6.0, Asp 3.9, Glu 4.1, and ignore the chain ends.</p>
<p>At pH 7: Lys is below its $\text{p}K_a$, so protonated, +1. Asp and Glu are well above theirs, so deprotonated, −1 each. His: $\frac{[\text{neutral}]}{[\text{protonated}]}=10^{7-6}=10$, so only $\frac1{11}$ is charged, about +0.09. Net $\approx1+0.09-1-1=-0.9$.</p>
<p>At pH 2: every group is below its $\text{p}K_a$, so all are protonated. Lys +1, His +1, Asp and Glu neutral (–COOH). Net +2. Lowering the pH added protons and made the peptide positive; this is how proteins change shape and stickiness in the acidic stomach.</p></div>

<div class="ex"><b>Example 2: an enzyme with and without an inhibitor</b><p>An enzyme has $K_m=2$ mM and $V_{max}=100$ µmol/min. Find the rate at [S] = 0.5, 2 and 20 mM. Then add a competitive inhibitor at a concentration equal to its $K_i$, and find the rate at 2 mM.</p>
<p>$v=\frac{100[\text{S}]}{2+[\text{S}]}$. At 0.5 mM: $\frac{50}{2.5}=20$. At 2 mM: $\frac{200}4=50$ (half of $V_{max}$, as it must be at $[\text{S}]=K_m$). At 20 mM: $\frac{2000}{22}\approx91$. Going from 2 to 20 mM, ten times more substrate, did not even double the rate: the enzyme is nearly saturated.</p>
<p>With the inhibitor, $[\text{I}]/K_i=1$, so the apparent $K_m=2\times2=4$ mM. At 2 mM: $v=\frac{200}{6}\approx33$. To get back to 50 you would need [S] = 4 mM; at very high [S] the rate still approaches 100, because a competitive inhibitor can be outcompeted.</p></div>

<div class="ex"><b>Example 3: the ATP budget of one glucose</b><p>Count the ATP made from one glucose, and estimate how efficient the process is.</p>
<p>Direct ATP: 2 (glycolysis) + 2 (citric acid cycle) = 4. NADH: 2 (glycolysis) + 2 (pyruvate to acetyl-CoA) + 6 (cycle) = 10, worth $10\times2.5=25$ ATP. FADH₂: 2, worth $2\times1.5=3$. Total about 32 ATP. (Textbooks quote 30–32, because bringing glycolysis's NADH into the mitochondrion can cost a little.)</p>
<p>Efficiency: at about 50 kJ/mol per ATP in the cell, $30\times50=1500$ kJ is captured out of 2870, roughly 50%. A car engine converts about 25–30% of its fuel energy into motion. The rest of the cell's share appears as body heat, which is why exercise warms you.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking enzymes shift equilibrium.</b> They lower the activation barrier for both directions equally, so they reach equilibrium faster but never change where it lies. Making an uphill reaction go requires coupling to ATP or another downhill reaction.</p>
<p><b>Reading $K_m$ as "the rate".</b> $K_m$ is a concentration (the [S] that gives half speed), not a speed. A high $K_m$ means the enzyme needs a lot of substrate, not that it is fast.</p>
<p><b>Mixing up the two inhibitor types.</b> Competitive: $K_m$ rises, $V_{max}$ unchanged, beaten by more substrate. Non-competitive: $V_{max}$ falls, $K_m$ unchanged, not beaten by more substrate.</p>
<p><b>Saying oxygen becomes the CO₂ we breathe out.</b> Oxygen is the final electron acceptor and becomes water. The carbon in CO₂ comes from the food, released in the citric acid cycle.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does building a protein from amino acids cost energy, while digesting one does not?</li>
<li>Why is histidine, rather than lysine, the residue that most often shuttles protons in active sites?</li>
<li>In the Michaelis–Menten derivation, which assumption makes the rate level off at high substrate?</li>
<li>Why can't a cell simply burn glucose in one step and use the heat?</li>
<li>If a drug makes the inner mitochondrial membrane leaky to protons, what happens to ATP production and to body temperature?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Net charge of the side chains of the peptide Lys–Asp–Glu–Ala at pH 7 (ignore the ends)?</p><details><summary>Show solution</summary><p>Lys +1, Asp −1, Glu −1, Ala 0 (hydrophobic, no ionisable side chain): net −1.</p></details></div>
<div class="prob"><p>An enzyme has $K_m=2$ mM. What fraction of $V_{max}$ does it reach at [S] = 2 mM? At 18 mM?</p><details><summary>Show solution</summary><p>$\frac{[\text{S}]}{K_m+[\text{S}]}$: at 2 mM, $\frac24=50\%$; at 18 mM, $\frac{18}{20}=90\%$.</p></details></div>
<div class="prob"><p>What substrate concentration, as a multiple of $K_m$, gives 75% of $V_{max}$?</p><details><summary>Show solution</summary><p>$\frac{[\text{S}]}{K_m+[\text{S}]}=0.75\Rightarrow[\text{S}]=0.75K_m+0.75[\text{S}]\Rightarrow0.25[\text{S}]=0.75K_m$, so $[\text{S}]=3K_m$.</p></details></div>
<div class="prob"><p>An enzyme lowers a reaction's activation energy by 23.7 kJ/mol at 37 °C. Roughly how much faster does the reaction go?</p><details><summary>Show solution</summary><p>Each $RT\ln10\approx5.93$ kJ/mol gives a factor of 10. $23.7/5.93\approx4$, so about $10^4$ times faster.</p></details></div>
<div class="prob"><p>A non-competitive inhibitor is present at $[\text{I}]=3K_i$. What is the new $V_{max}$, and what happens to $K_m$?</p><details><summary>Show solution</summary><p>$V_{max}/(1+3)=V_{max}/4$; $K_m$ is unchanged, because the enzymes still working bind substrate normally.</p></details></div>
<div class="prob"><p>Where does the oxygen we breathe end up during respiration?</p><details><summary>Show solution</summary><p>It accepts electrons at the end of the electron transport chain and becomes water.</p></details></div>
<div class="prob"><p>Why would a mutation from Glu to Val on a protein's surface matter? (Hint: sickle cell.)</p><details><summary>Show solution</summary><p>A charged, water-loving residue becomes an oily one, creating a sticky hydrophobic patch on the surface. In haemoglobin, that patch binds a neighbouring molecule, so deoxygenated haemoglobin polymerises into fibres that distort red cells.</p></details></div>
<div class="prob"><p>A muscle sprinting without enough oxygen relies on glycolysis alone. How many times more glucose must it use to make the same ATP as with oxygen?</p><details><summary>Show solution</summary><p>Glycolysis gives 2 ATP per glucose; full oxidation about 30–32. So roughly 15 times more glucose, which is why sprints are short and the muscle makes lactate (to regenerate NAD⁺ so glycolysis can keep going).</p></details></div>
</div>
''', ['d3-14', 'd3-9'])
