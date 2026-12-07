L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-24', 'Advanced', r'''
<p>Only about one in ten molecules that reach human trials becomes an approved medicine, and each approval costs on the order of a billion US dollars and 10 to 15 years. The failures are rarely because the molecule did not bind its target: most bind beautifully in a test tube. They fail because a drug must satisfy several demands at once. It has to stick tightly to one protein, ignore thousands of others, survive the gut and the liver, reach the tissue where the target is, leave the body at a convenient rate, avoid harming anything, and be possible to make by the kilogram. Improving one property often damages another, and that trade-off is the central problem of <b>medicinal chemistry</b>: the science of turning a biologically active molecule into a usable drug. It sits where organic chemistry, biology, pharmacology and computation meet.</p>

<h2>Core ideas</h2>

<h3>1. The discovery pipeline and the design cycle</h3>
<p>Discovery starts with <b>target identification and validation</b>: evidence that changing the activity of a particular protein should change the disease, from genetics, cell experiments and animal models. Then comes <b>hit finding</b> (any molecule with measurable activity), <b>hit-to-lead</b> and <b>lead optimisation</b>, a preclinical candidate, and clinical trials in phases I to III. Its engine is a loop repeated many hundreds of times, shown below: design a molecule, make it, test it, analyse what the result taught you, and design the next one.</p>
<p>Hits come from <b>high-throughput screening</b>, testing on the order of a million stored compounds in miniature assays; from <b>fragment screening</b>, using very small molecules that bind weakly but efficiently; from <b>DNA-encoded libraries</b>, in which billions of molecules each carry a DNA barcode so a whole mixture can be screened at once and the winners identified by sequencing; and from <b>virtual screening</b>, in which the computer predicts which molecules could fit the target's structure.</p>

<h3>2. Binding energy, and why small changes matter so much</h3>
<p>A drug binds its target through many weak interactions: hydrogen bonds, attractions between opposite charges, hydrophobic contact (greasy surfaces packing together, which also frees ordered water molecules), stacking of flat aromatic rings, and simple shape complementarity. Potency is reported as a dissociation constant $K_d$ (or the related $K_i$, or IC₅₀, the concentration that halves the target's activity); good drugs often reach nanomolar values. Binding free energy relates to it by</p>
$$\Delta G=RT\ln K_d.$$
<p>At 298 K, $RT=2.48$ kJ/mol, so $RT\ln10\approx5.7$ kJ/mol (1.4 kcal/mol). Every extra 5.7 kJ/mol of binding energy therefore means a tenfold gain in potency. Since one good hydrogen bond can be worth a few kJ/mol, a single atom in the right place can change potency by an order of magnitude, and the same atom in the wrong place can abolish activity. This steep relationship is why medicinal chemistry proceeds by small, systematic edits rather than wholesale redesign.</p>
<p>Potency alone is a trap, because it can always be bought by making molecules bigger, and bigger molecules absorb poorly and bind more unintended proteins. <b>Ligand efficiency</b>, the binding energy divided by the number of non-hydrogen atoms, tracks whether each atom is earning its place. A fragment of 15 atoms with $K_d$ 100 µM has $\Delta G\approx-22.8$ kJ/mol, about 1.5 kJ/mol per atom, which is a promising starting point; a 40-atom molecule with the same potency is not.</p>

<h3>3. Structure–activity relationships</h3>
<p>A <b>structure–activity relationship</b> (SAR) is the map built by changing one part of a molecule at a time and measuring the effect. It reveals which features are essential, the <b>pharmacophore</b> (the arrangement of groups required for activity), and which parts tolerate change and can therefore be used to fix other properties. Chemists exchange groups for <b>bioisosteres</b>, different groups with similar size, shape and electronic character, when they want to keep binding while altering solubility, stability or acidity. They also restrict flexibility, for instance by tying two parts into a ring, so the molecule spends more of its time in the shape that binds, which reduces the entropy cost of binding. Where an experimental structure of the target with a ligand bound is available, from X-ray crystallography or cryo-electron microscopy, design can be guided directly by the shape of the binding site.</p>

<h3>4. Getting there and staying long enough: ADMET</h3>
<p>A potent molecule is useless if it never reaches its target. <b>ADMET</b> stands for Absorption, Distribution, Metabolism, Excretion and Toxicity, and these properties are optimised alongside potency rather than afterwards. In 1997 Christopher Lipinski observed that orally successful drugs mostly have molecular weight at or below 500, no more than 5 hydrogen-bond donors, no more than 10 acceptors, and logP at or below 5, where <b>logP</b> is the base-10 logarithm of how a molecule divides between oil and water. These are statistical guidelines, not laws, and several important classes break them.</p>
<p>Lipophilicity sits at the centre of the trade-offs. A greasier molecule crosses membranes more easily and often binds hydrophobic pockets more tightly, but it dissolves less well in water, is metabolised faster by liver enzymes, and binds more unintended targets, so toxicity risk rises. Metabolism by liver <b>cytochrome P450</b> enzymes determines how long a drug lasts: a molecule cleared within minutes cannot be dosed conveniently, while one that is cleared too slowly accumulates. Safety screening starts early and includes binding to the <b>hERG</b> potassium channel, which helps heart muscle recover electrically; blocking it can disturb heart rhythm, and it has caused drugs to be withdrawn after approval.</p>

<h3>5. Beyond small molecules</h3>
<p>Small molecules are not the only option, and each other <b>modality</b> has a characteristic strength. Antibodies bind large, flat protein surfaces that small molecules cannot grip, but must be injected. Antibody–drug conjugates use an antibody to deliver a toxic payload to tumour cells. Peptides, such as GLP-1 receptor agonists, mimic the body's own signals. <b>Targeted protein degraders</b> (PROTACs and molecular glues) do not block a protein but bring it close to the cell's own disposal machinery so it is destroyed, which means they need only bind, not inhibit. Oligonucleotides (antisense and siRNA) and mRNA act on the instructions rather than the protein, and gene and cell therapies change cells themselves.</p>

<h3>6. Computation</h3>
<p>Computational methods now run through every stage: <b>docking</b> predicts how and how well a molecule fits a binding site; <b>free-energy perturbation</b> estimates the potency change from a small chemical edit by simulating the molecules in water; <b>QSAR</b> and machine-learning models predict properties from structure using measured data; generative models propose new structures to make; and protein structure prediction such as AlphaFold supplies target structures where no experimental one exists. None replaces the make-and-test loop, because predictions are least reliable exactly where the chemistry is most novel.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: potency in energy terms</b>
<p>Optimisation improves $K_d$ from 1 µM to 10 nM. How much binding free energy was gained at 298 K?</p>
<p>The ratio is 100, so the gain is $RT\ln100=2.48\times4.61=11.4$ kJ/mol, about 2.7 kcal/mol. That is roughly what two well-placed hydrogen bonds or a good hydrophobic contact might provide, which makes a hundredfold gain a realistic target for one round of design.</p></div>
<div class="ex"><b>Example 2: ligand efficiency</b>
<p>Fragment A (14 non-hydrogen atoms) has $K_d=200$ µM. Compound B (38 atoms) has $K_d=0.5$ µM. Which is the better starting point?</p>
<p>A: $\Delta G=2.48\ln(2\times10^{-4})=-21.1$ kJ/mol, so 1.51 kJ/mol per atom. B: $2.48\ln(5\times10^{-7})=-35.9$ kJ/mol, so 0.94 kJ/mol per atom. B is 400 times more potent but A uses its atoms better and has far more room to grow before it becomes too large, so A is often the better lead.</p></div>
<div class="ex"><b>Example 3: reading a property profile</b>
<p>A compound has molecular weight 620, logP 6.2, 2 hydrogen-bond donors and 8 acceptors. What does this predict?</p>
<p>Two Lipinski violations (weight and logP). High lipophilicity with high mass predicts poor water solubility, rapid metabolism and a raised risk of binding unintended proteins, so good oral absorption is unlikely without substantial redesign.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Optimising potency alone.</b> Most failures are due to properties other than target binding.</li>
<li><b>Treating Lipinski's guidelines as rules.</b> They describe a statistical tendency among oral drugs, not a law of nature.</li>
<li><b>Assuming tighter binding means a better drug.</b> Selectivity, exposure over time and safety matter as much as $K_d$.</li>
<li><b>Trusting a computed prediction over an experiment</b>, especially for a chemical type unlike the training data.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a tenfold potency gain correspond to only about 5.7 kJ/mol?</li>
<li>What does ligand efficiency protect against?</li>
<li>Name three properties that higher lipophilicity improves or harms.</li>
<li>What advantage does a targeted protein degrader have over an inhibitor?</li>
<li>Why is docking more reliable for ranking similar molecules than for novel chemistry?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A compound has molecular weight 620, logP 6.2, 2 donors and 8 acceptors. How many rule-of-five violations?</p><details><summary>Show solution</summary><p>Two (molecular weight above 500 and logP above 5). Oral bioavailability is likely to be difficult.</p></details></div>
<div class="prob"><p>Optimisation improved $K_d$ from 1 µM to 10 nM. How much binding free energy was gained at 298 K?</p><details><summary>Show solution</summary><p>$RT\ln100=2.48\times4.61=11.4$ kJ/mol, about 2.7 kcal/mol.</p></details></div>
<div class="prob"><p>A lead binds its target tightly but is removed by liver metabolism within minutes. Why is this a problem, and what general property would chemists examine?</p><details><summary>Show solution</summary><p>Levels fall below the effective concentration between doses, so the drug cannot be dosed conveniently. Chemists examine where the molecule is chemically vulnerable to oxidation by liver enzymes and how lipophilic it is overall, since high lipophilicity generally speeds metabolism.</p></details></div>
<div class="prob"><p>A target is a flat protein–protein interface with no deep pocket. Which modality is most promising, and why?</p><details><summary>Show solution</summary><p>An antibody or a peptide, because both can cover a large, flat surface. Small molecules need a pocket to grip; targeted degraders can also work, since they only need to bind somewhere on the protein.</p></details></div>
<div class="prob"><p>Why does restricting a molecule's flexibility sometimes raise potency?</p><details><summary>Show solution</summary><p>A flexible molecule must give up freedom of movement (entropy) to adopt the bound shape, which costs binding energy. If it is already locked in roughly the right shape, less entropy is lost on binding.</p></details></div>
<div class="prob"><p>A candidate blocks the hERG channel at concentrations close to its therapeutic level. Why does this usually stop development?</p><details><summary>Show solution</summary><p>hERG carries the potassium current that helps heart muscle recover electrically. Blocking it prolongs recovery and can cause dangerous rhythms, a risk not acceptable at therapeutic exposures.</p></details></div>
</div>
''', ['d3-15', 'd3-23', 'd3-16'])
