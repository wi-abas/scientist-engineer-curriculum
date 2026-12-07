L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-21', 'Core', r'''
<p>Every day, between 50 and 70 billion of your cells kill themselves. They are not damaged beyond repair or attacked; most are simply no longer needed, or might become dangerous. Before you were born, your fingers were joined by webbing, and you have separate fingers because the cells between them died on cue. About half of the neurons made in your developing brain died the same way, as did most of the immune cells that might have attacked your own body. Why would a cell carry the machinery for its own destruction? Because in a many-celled body, the interest of the whole outweighs that of any one cell. A cell infected with a virus, carrying cancer-causing damage, or simply in the wrong place, serves the body best by dying, quietly and cleanly. This lesson explains how that controlled death, <b>apoptosis</b>, works, how cells decide to go through with it, and what happens when the decision goes wrong.</p>

<h2>Core ideas</h2>

<h3>1. Two ways to die</h3>
<p>Cells can die messily or tidily. In <b>necrosis</b>, caused by injury such as lack of oxygen, toxins or physical damage, the cell swells, its membrane bursts and its contents spill out. Those contents alarm the immune system and cause <b>inflammation</b>, damaging neighbouring tissue. In <b>apoptosis</b>, the cell dismantles itself from the inside in an orderly way and is eaten before anything leaks. The difference is like the difference between a building collapsing in the street and one being taken apart and carted away.</p>

<h3>2. What apoptosis looks like</h3>
<p>An apoptotic cell shrinks and pulls away from its neighbours. Its chromatin condenses, and its DNA is cut between nucleosomes into fragments in multiples of about 180 base pairs, which form a characteristic "ladder" on a gel. The membrane bulges into blebs and the cell breaks up into small, membrane-wrapped packages called <b>apoptotic bodies</b>. Crucially, the cell displays an "eat me" signal: a lipid called phosphatidylserine, normally kept on the inner face of the membrane, is flipped to the outer face. Scavenger cells (phagocytes) recognise it and engulf the remains within minutes, without triggering inflammation. Because clearance is so fast, even a tissue where many cells are dying shows only a few apoptotic cells at any moment.</p>

<h3>3. The executioners: a caspase cascade</h3>
<p>The work is done by <b>caspases</b>, protein-cutting enzymes (proteases) that cut hundreds of target proteins at specific sites. They cut the structural proteins of the nucleus and cytoskeleton, activate the enzyme that chops DNA, and switch off repair.</p>
<p>Caspases are made as inactive precursors and switched on by being cut. <b>Initiator caspases</b> (caspase-8 and caspase-9) are activated by being brought together on large protein platforms; once active, they cut and activate <b>executioner caspases</b> (caspase-3 and caspase-7), each of which can cut many more. This design has three consequences. It <b>amplifies</b>: a few initiators activate many executioners. It is <b>irreversible</b>: a cut protein cannot be uncut. And it has <b>positive feedback</b>: executioners also activate more initiators. Together, these make apoptosis an all-or-none decision. To guard against accidents, cells also carry inhibitor-of-apoptosis proteins (IAPs) that soak up small amounts of stray active caspase.</p>

<h3>4. The intrinsic pathway: mitochondria decide</h3>
<p>Internal stress (DNA damage, loss of survival signals, misfolded proteins piling up) triggers the <b>intrinsic pathway</b>, and the key decision is made at the mitochondria. It is controlled by the <b>BCL-2 family</b> of proteins, which come in opposing groups.</p>
<ul>
<li><b>Executors</b> (BAX and BAK): when activated, they gather in the mitochondrial outer membrane and punch holes in it.</li>
<li><b>Protectors</b> (BCL-2, BCL-XL, MCL-1): they bind and restrain the executors.</li>
<li><b>Sensors</b> (BH3-only proteins such as BIM, PUMA and NOXA): made or activated in response to specific stresses, they neutralise the protectors or directly activate the executors.</li>
</ul>
<p>The cell's fate depends on the balance, like a set of scales. When stress signals outweigh protection, BAX and BAK open the outer membrane, and proteins from the space between the mitochondrial membranes escape into the cytoplasm. The most important is <b>cytochrome c</b>, normally a carrier in the electron transport chain. In the cytoplasm it has a second job: it binds a protein called APAF-1, and seven of these assemble into a wheel-shaped platform, the <b>apoptosome</b>, which activates caspase-9. Opening the outer mitochondrial membrane is generally the point of no return: even if caspases were blocked, the cell has lost its energy supply.</p>
<p>p53 connects this to the cell cycle. After severe DNA damage, p53 switches on sensors such as PUMA and NOXA, tipping the balance toward death. A cell that cannot repair its DNA is removed rather than allowed to divide with errors.</p>

<h3>5. The extrinsic pathway: told to die</h3>
<p>Other cells can order a cell to die. In the <b>extrinsic pathway</b>, a signal protein such as Fas ligand or TRAIL binds a <b>death receptor</b> on the target cell's surface. The receptors cluster and assemble a platform inside the cell that activates caspase-8, which activates executioners directly. Killer (cytotoxic) T cells and natural killer cells use this to eliminate infected and cancerous cells, and they also inject proteases called granzymes through pores made by a protein called perforin. Caspase-8 can also cut a sensor protein (BID) that activates the mitochondrial pathway, linking the two routes and strengthening the signal.</p>

<h3>6. Other kinds of regulated death</h3>
<p>Apoptosis is not the only programme. <b>Necroptosis</b> is a backup used when caspases are blocked, which some viruses do to keep their host cell alive; it deliberately bursts the cell to raise an inflammatory alarm. <b>Pyroptosis</b>, triggered by sensors of infection inside immune cells, punches pores in the membrane (made by proteins called gasdermins) and releases strong inflammatory signals; it helps fight bacteria that live inside cells. <b>Ferroptosis</b> is death by iron-driven damage to membrane lipids. <b>Autophagy</b> ("self-eating") is different: the cell digests some of its own components in membrane bags, usually to survive starvation or clear damaged parts, though excessive autophagy can contribute to death (Nobel Prize 2016).</p>

<h3>7. Too little or too much</h3>
<p><b>Too little</b> apoptosis lets cells survive that should die. Cancer cells nearly always disable it: about half carry mutant p53, and in follicular lymphoma a chromosome swap places the BCL-2 gene next to a strongly active immune gene, so the cells make far too much protector. Many chemotherapies kill by triggering the intrinsic pathway, so tumours with too much BCL-2 resist them. The drug <b>venetoclax</b> mimics the sensor proteins, binding BCL-2 and freeing the executors; it is highly effective in chronic lymphocytic leukaemia, where cells depend on BCL-2 to survive. Failure to remove self-reactive immune cells contributes to autoimmune disease.</p>
<p><b>Too much</b> apoptosis destroys tissue that cannot be replaced: neurons in neurodegenerative diseases, heart muscle cells around a heart attack, and brain cells near a stroke. Immune cells infected with HIV are lost partly through excess cell death.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: balance keeps tissues steady</b><p>The gut lining replaces itself about every 4 days. If a stretch of lining holds $10^{9}$ cells, how many die per hour? What happens if death falls 2% below division?</p>
<p>Every cell is replaced in about 96 hours, so about $\frac{10^9}{96}\approx10^7$ cells die (and are made) per hour. If death falls 2% short, the net gain is $2\times10^5$ cells per hour, about 0.5% of the tissue per day. Unchecked, that would double the tissue in about $\frac{\ln2}{0.005}\approx140$ days. Steady tissues are a precise balance between division and death; tilting either side matters.</p></div>

<div class="ex"><b>Example 2: why apoptosis is all-or-none</b><p>Suppose 1% of a cell's caspase-9 becomes active, each active caspase-9 activates 20 caspase-3 molecules, and each caspase-3 activates 2 more caspase-9 molecules. What happens over successive rounds?</p>
<p>Starting with 1 unit of active caspase-9, round 1 makes 20 caspase-3, which activate 40 caspase-9, which activate 800 caspase-3, and so on: a 40-fold increase each round, until the whole pool is active. A small amount of IAP can absorb a few stray molecules, but once activation exceeds what the inhibitors can soak up, positive feedback carries the cell all the way. There is no stable "half-dead" state.</p></div>

<div class="ex"><b>Example 3: choosing a drug</b><p>A lymphoma overexpresses BCL-2 and responds poorly to DNA-damaging chemotherapy. Explain, and suggest an approach.</p>
<p>Chemotherapy damages DNA, p53 makes sensor proteins, and these should free BAX and BAK. But excess BCL-2 soaks up the sensors, so the scales never tip. A BH3 mimetic such as venetoclax occupies BCL-2's binding groove, releasing the executors, and can restore the cells' sensitivity, alone or with chemotherapy.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking all cell death is harmful.</b> Apoptosis is essential for development, immunity and cancer prevention.</p>
<p><b>Confusing apoptosis with necrosis.</b> Apoptosis is orderly, energy-requiring and non-inflammatory; necrosis is uncontrolled bursting with inflammation.</p>
<p><b>Thinking cytochrome c causes death by stopping respiration.</b> Its release does cripple the mitochondria, but its key role in apoptosis is building the apoptosome that activates caspase-9.</p>
<p><b>Thinking autophagy is a form of apoptosis.</b> Autophagy is mostly a survival process: recycling parts during stress.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is it advantageous for the body that apoptotic cells are eaten before they burst?</li>
<li>Why does activating caspases by cutting make apoptosis irreversible?</li>
<li>How do the opposing BCL-2 family proteins act like a set of scales?</li>
<li>How do the intrinsic and extrinsic pathways differ in what triggers them?</li>
<li>Why do cancers so often disable apoptosis?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why is apoptosis better for the body than necrosis when getting rid of a damaged cell?</p><details><summary>Show solution</summary><p>The cell's contents stay packaged and are cleared quietly by phagocytes, avoiding inflammation and damage to neighbours.</p></details></div>
<div class="prob"><p>A tumour overexpresses BCL-2. Why might it resist chemotherapy, and what kind of drug could help?</p><details><summary>Show solution</summary><p>Chemotherapy kills largely by triggering the intrinsic pathway, which BCL-2 blocks. A BH3 mimetic such as venetoclax.</p></details></div>
<div class="prob"><p>Which test detects early apoptosis by flow cytometry?</p><details><summary>Show solution</summary><p>Annexin V staining, which binds exposed phosphatidylserine, combined with a dye that enters only dead cells with broken membranes (such as propidium iodide) to separate early apoptotic cells from dead ones.</p></details></div>
<div class="prob"><p>Mice lacking caspase-9 or APAF-1 have enlarged, malformed brains. Explain.</p><details><summary>Show solution</summary><p>Without the apoptosome, the excess neurons normally removed during development survive, so the brain overgrows.</p></details></div>
<div class="prob"><p>A virus makes a protein that blocks caspase-8. How might an infected cell still die, and what is the effect on the immune response?</p><details><summary>Show solution</summary><p>Through necroptosis, which needs no caspases. Because necroptosis bursts the cell, it releases inflammatory signals that alert the immune system.</p></details></div>
<div class="prob"><p>Why is a cell whose mitochondrial outer membrane has opened unlikely to survive even if caspases are blocked?</p><details><summary>Show solution</summary><p>It has lost cytochrome c and other proteins needed for respiration, so it cannot make enough ATP, and it will die by other routes.</p></details></div>
<div class="prob"><p>Why do DNA fragments from apoptotic cells form a "ladder" of sizes on a gel?</p><details><summary>Show solution</summary><p>The DNA-cutting enzyme can only reach the linker DNA between nucleosomes, so fragments are multiples of the nucleosome repeat length (about 180 bp).</p></details></div>
<div class="prob"><p>A cell receives both a strong survival signal and moderate DNA damage. Using the scales picture, predict two possible outcomes and what decides between them.</p><details><summary>Show solution</summary><p>If survival signals keep protector levels (BCL-2, MCL-1) high enough to absorb the sensors made in response to damage, the cell survives (and may repair). If damage raises sensors above that capacity, BAX/BAK activate and it dies. The balance of protectors and sensors decides.</p></details></div>
</div>
''', ['d4-20', 'd4-19'])
