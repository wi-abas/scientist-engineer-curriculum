L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-19', 'Core', r'''
<p>A rod cell in your eye can respond to a single photon of light. A few molecules of adrenaline in your bloodstream make your liver release enough glucose to fuel a sprint within seconds. In both cases, a tiny signal arriving at the outside of a cell is turned into a large response inside it, quickly, reliably, and then switched off again. Cells do this through chains of proteins that pass a message along, each step able to multiply it. This is <b>signal transduction</b>. Its errors underlie cancer, diabetes and immune disorders, and about half of all drugs act on signalling proteins. This lesson builds up the logic: how a message crosses the membrane, how it is amplified, how it is switched off, and how pathways make decisions.</p>

<h2>Core ideas</h2>

<h3>1. The shape of every pathway</h3>
<p>Every signalling pathway follows the same outline: a <b>signal</b> (often a molecule called a <b>ligand</b>) binds a <b>receptor</b>; the receptor changes shape; a relay of proteins inside the cell <b>transduces</b> the message, often amplifying it and combining it with other information; the cell <b>responds</b> by changing its metabolism, gene expression, shape, movement, division or survival; and the signal is <b>terminated</b>. Signals travel different distances: hormones through the blood to the whole body (endocrine), local factors to neighbouring cells (paracrine), signals back to the cell that made them (autocrine), signals through direct contact between cells, and neurotransmitters across the narrow gap of a synapse.</p>

<h3>2. Crossing the membrane</h3>
<p>Most signalling molecules, such as peptide hormones and growth factors, are water-soluble and cannot cross the oily membrane. So the receptor sits in the membrane, with a binding site outside and a business end inside; binding outside changes its shape inside. Fat-soluble signals, such as steroid hormones (cortisol, oestrogen, testosterone) and thyroid hormone, slip through the membrane and bind <b>nuclear receptors</b> inside the cell, which act directly as transcription factors, switching genes on or off. Changing gene expression takes time to produce new proteins, so steroid effects develop over hours, while membrane receptor signals that modify existing proteins act in seconds.</p>

<h3>3. G protein-coupled receptors and second messengers</h3>
<p>The largest receptor family, <b>G protein-coupled receptors (GPCRs)</b>, has about 800 members in humans and is the target of about a third of approved drugs. Each is a single chain crossing the membrane seven times. Inside, it touches a <b>G protein</b>, a three-part complex whose α subunit holds a GDP molecule while inactive.</p>
<p>When a ligand binds, the receptor changes shape and makes the α subunit swap GDP for GTP. That switches it on: it separates and activates an effector enzyme. The best-known chain is: the receptor activates G<sub>s</sub>, which activates <b>adenylyl cyclase</b>, which converts ATP into <b>cyclic AMP (cAMP)</b>. cAMP is a <b>second messenger</b>: a small molecule that spreads through the cell carrying the signal. It activates <b>protein kinase A</b> (PKA), which attaches phosphate groups to target proteins, changing their activity. Other G proteins use different routes: G<sub>q</sub> activates phospholipase C, producing IP₃ (which releases calcium from internal stores) and DAG (which activates protein kinase C); G<sub>i</sub> inhibits adenylyl cyclase. GPCRs detect adrenaline, dopamine, opioids, histamine, light (rhodopsin in the eye) and odours.</p>

<h3>4. Amplification: why tiny signals work</h3>
<p>Each stage of such a cascade uses enzymes, and each enzyme can act on many molecules. So the numbers multiply. One active receptor can activate many G proteins before it is switched off. Each adenylyl cyclase makes many cAMP molecules. Each activated kinase phosphorylates many targets.</p>
<p>In the liver's response to adrenaline, a rough count goes like this. Suppose one hormone-bound receptor activates 10 G proteins, each active adenylyl cyclase makes 100 cAMP, each PKA phosphorylates 10 molecules of the next kinase, and each of those activates 10 enzymes that break down glycogen, each of which releases 1000 glucose units. Then one hormone molecule leads to about $10\times100\times10\times10\times1000=10^7$ glucose molecules. (Four cAMP are needed to free each pair of PKA catalytic subunits, so the real numbers differ, but the principle holds.) The rod cell's single-photon response works the same way: one activated rhodopsin activates hundreds of G proteins, each switching on an enzyme that destroys thousands of molecules of the messenger cGMP, closing channels and changing the cell's voltage measurably.</p>

<h3>5. Switches and timers</h3>
<p>Signalling proteins are flipped between on and off by two main mechanisms.</p>
<ul>
<li><b>Phosphorylation</b>: <b>kinases</b> (about 500 in humans) attach phosphate groups to serine, threonine or tyrosine side chains; <b>phosphatases</b> remove them. A phosphate adds a double negative charge, which can change the protein's shape or create a docking site for other proteins.</li>
<li><b>GTPases</b>: proteins such as G-protein α subunits and Ras are on while holding GTP and off after they hydrolyse it to GDP. Since they hydrolyse GTP themselves, they act as built-in timers: once switched on, they switch themselves off after a while.</li>
</ul>
<p>Termination is as important as activation. A signal that cannot be switched off keeps the cell responding to a message that ended long ago. Cells stop signals by hydrolysing GTP, removing phosphates, breaking down second messengers (enzymes called phosphodiesterases destroy cAMP; caffeine slows them), and by <b>desensitisation</b>: persistently stimulated receptors are phosphorylated, bound by a protein called arrestin, and pulled into the cell. That is why some drugs lose effect with repeated use (tolerance).</p>

<h3>6. Receptor tyrosine kinases and growth signals</h3>
<p><b>Receptor tyrosine kinases</b> (RTKs) respond to growth factors and insulin. Each receptor has a kinase domain inside the cell. Ligand binding brings two receptors together, and each phosphorylates tyrosines on the other. The phosphotyrosines become docking sites for adaptor proteins carrying a domain (SH2) that recognises them, which assemble the next stage.</p>
<p>Two key routes start here. The <b>Ras–MAPK pathway</b> runs Ras → Raf → MEK → ERK, a chain of kinases each activating the next; ERK enters the nucleus and switches on genes for cell division. The <b>PI3K–AKT–mTOR pathway</b> promotes growth, survival and nutrient uptake; insulin uses it to make muscle and fat cells take up glucose. Chains of kinases do more than amplify: when each step requires two phosphorylations, the output becomes switch-like, turning a graded input into an all-or-none decision such as "divide" or "do not divide".</p>

<h3>7. Other routes</h3>
<p><b>Ion channel receptors</b> open a pore when a neurotransmitter binds, changing the cell's voltage in milliseconds: the fastest signalling of all. Cytokines from immune cells act through receptors linked to JAK kinases and STAT transcription factors. Development uses a handful of pathways again and again, named Notch, Wnt, Hedgehog and TGF-β, to tell embryonic cells where they are and what to become; the same pathways go wrong in many cancers.</p>

<h3>8. Signalling in disease and medicine</h3>
<p>If a switch gets stuck "on", growth signals never stop. Mutations in Ras that prevent it hydrolysing GTP are found in about a fifth of human cancers; a mutation in the kinase BRAF (V600E) drives many melanomas. The fusion kinase BCR-ABL drives chronic myeloid leukaemia, and the drug imatinib, which blocks it, turned that disease from fatal to manageable. Type 2 diabetes involves insulin signals that cells respond to poorly. Beta blockers, antihistamines, opioid painkillers and GLP-1 drugs for diabetes and weight loss all act on GPCRs.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: cholera toxin</b><p>Cholera toxin chemically modifies G<sub>s</sub>α so that it cannot hydrolyse its GTP. Predict the effect on cells lining the gut.</p>
<p>G<sub>s</sub>α stays on permanently, so adenylyl cyclase runs non-stop and cAMP soars. PKA phosphorylates and opens the CFTR chloride channel, so chloride pours out into the gut; sodium and water follow by osmosis. The result is massive watery diarrhoea, up to many litres a day. Treatment replaces the lost salt and water, using sodium–glucose co-transport to drive absorption.</p></div>

<div class="ex"><b>Example 2: fast and slow hormones</b><p>Adrenaline raises heart rate within seconds; cortisol's effects on metabolism take hours. Explain.</p>
<p>Adrenaline binds a GPCR and works through second messengers and kinases that modify proteins already present: seconds. Cortisol crosses the membrane, binds a nuclear receptor and changes gene transcription; the effects require new mRNA and protein to be made and accumulate: hours. The speed of a response reveals how deep in the cell's machinery it acts.</p></div>

<div class="ex"><b>Example 3: counting amplification</b><p>In a cascade, one receptor activates 20 G proteins over its active lifetime; each activates one enzyme that makes 500 second messengers per second for 2 seconds; every 4 second messengers activate one kinase, which phosphorylates 50 targets. How many targets are phosphorylated per receptor?</p>
<p>Second messengers: $20\times500\times2=20\,000$. Kinases: $20\,000/4=5000$. Targets: $5000\times50=250\,000$. A single binding event changes a quarter of a million molecules, which is why hormones work at nanomolar concentrations.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking the signal molecule itself enters the cell and does the work.</b> For membrane receptors, the ligand stays outside; only the information passes in.</p>
<p><b>Forgetting termination.</b> A pathway that cannot be switched off is as harmful as one that cannot be switched on; many cancer mutations disable the off switch.</p>
<p><b>Thinking each pathway is a separate line.</b> Pathways cross-talk, share components and feed back on each other, so blocking one often shifts signals into another, a common cause of drug resistance.</p>
<p><b>Confusing kinases and phosphatases.</b> Kinases add phosphate groups; phosphatases remove them.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why do water-soluble hormones need membrane receptors, while steroids do not?</li>
<li>How does a cascade of enzymes amplify a signal?</li>
<li>Why is a GTPase a built-in timer?</li>
<li>Why does persistent stimulation of a receptor often reduce its response?</li>
<li>Why does a Ras mutation that blocks GTP hydrolysis drive cell division?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Cholera toxin locks G<sub>s</sub>α in the GTP-bound state. Predict the effect in gut cells.</p><details><summary>Show solution</summary><p>Constant adenylyl cyclase activity and high cAMP; PKA opens the CFTR chloride channel, and chloride and water pour into the gut: severe diarrhoea.</p></details></div>
<div class="prob"><p>Why does mutant Ras that cannot hydrolyse GTP cause cancer?</p><details><summary>Show solution</summary><p>Ras stays on, continuously driving MAPK signals for proliferation regardless of growth factors.</p></details></div>
<div class="prob"><p>Steroid hormones act slowly (hours) while adrenaline acts in seconds. Why?</p><details><summary>Show solution</summary><p>Steroids change gene transcription and protein synthesis; adrenaline acts through a GPCR and second messengers that modify existing proteins.</p></details></div>
<div class="prob"><p>Caffeine inhibits phosphodiesterases. What does that do to cAMP signalling?</p><details><summary>Show solution</summary><p>cAMP is broken down more slowly, so it stays high longer and the effects of signals that raise cAMP are prolonged and strengthened.</p></details></div>
<div class="prob"><p>A cascade has four amplifying steps, each multiplying the signal by 50. What is the overall amplification?</p><details><summary>Show solution</summary><p>$50^4=6.25\times10^6$.</p></details></div>
<div class="prob"><p>A tumour has a BRAF V600E mutation. A drug blocks BRAF, but after months the tumour resumes growing with a Ras mutation that activates a related kinase. Explain in pathway terms.</p><details><summary>Show solution</summary><p>The tumour depends on MAPK signalling. Blocking BRAF selects for cells that reactivate the pathway another way, here through Ras signalling via a different Raf kinase, bypassing the block.</p></details></div>
<div class="prob"><p>A patient on long-term opioids needs higher doses for the same pain relief. Suggest a molecular reason.</p><details><summary>Show solution</summary><p>Desensitisation: persistently activated opioid receptors are phosphorylated, bound by arrestin and pulled into the cell, so fewer receptors respond.</p></details></div>
<div class="prob"><p>Insulin binds a receptor tyrosine kinase. List the first three events after binding.</p><details><summary>Show solution</summary><p>Receptor chains are brought together/rearranged; the kinase domains phosphorylate each other on tyrosines; adaptor proteins with phosphotyrosine-binding domains dock and start the downstream PI3K–AKT signal.</p></details></div>
</div>
''', ['d4-17', 'd4-4'])
