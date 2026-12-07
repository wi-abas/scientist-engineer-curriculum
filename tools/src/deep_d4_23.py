L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-23', 'Advanced', r'''
<p>A fertilised human egg is a single round cell with no front or back, no head or tail. Nine months later there is a baby with two arms of equal length, five fingers on each hand in the right order, a heart on the left and a spine down the back. No cell in the embryo has a map of the body. Each one sees only its immediate surroundings: a few neighbours and the chemicals around it. Yet together they build a structure accurate to fractions of a millimetre. How do cells know where they are, and what to become? Developmental biology answers this with a small set of ideas: chemical gradients that cells read like a ruler, signals between neighbouring tissues, a conserved toolkit of genes that label body regions, and physical forces that fold sheets of cells into organs.</p>

<h2>Core ideas</h2>

<h3>1. The early stages</h3>
<p>After fertilisation comes <b>cleavage</b>: rapid divisions without growth, cutting the egg into many smaller cells. These form a hollow ball (in mammals, the <b>blastocyst</b>, whose inner cell mass will form the body). Next is <b>gastrulation</b>, when cells move inward and rearrange into three layers, the <b>germ layers</b>. Then come <b>neurulation</b>, when the nervous system begins as a folding tube, and <b>organogenesis</b>, the building of organs. The embryologist Lewis Wolpert put it memorably: "It is not birth, marriage or death, but gastrulation, which is truly the most important time in your life."</p>
<table><tr><th>Germ layer</th><th>Gives rise to</th></tr>
<tr><td>Ectoderm (outer)</td><td>skin epidermis, brain and nerves, neural crest</td></tr>
<tr><td>Mesoderm (middle)</td><td>muscle, bone, heart, blood, kidneys, gonads</td></tr>
<tr><td>Endoderm (inner)</td><td>gut lining, liver, pancreas, lungs</td></tr></table>

<h3>2. Positional information: reading a gradient</h3>
<p>A common solution to "where am I?" is a <b>morphogen</b>: a signalling molecule made at one place, which spreads out and forms a concentration gradient. Cells read the local concentration and choose a fate depending on whether it is above or below certain thresholds. Wolpert called this the <b>French flag model</b>: high concentration near the source means blue, medium means white, low means red, giving three stripes from one gradient.</p>
<p>Why does a gradient form, and what shape does it have? Suppose the morphogen is made at $x=0$, spreads by diffusion with coefficient $D$, and is destroyed everywhere at rate $k$. At steady state, diffusion in balances destruction, and the concentration falls off exponentially:</p>
$$C(x)=C_0\,e^{-x/\lambda},\qquad\lambda=\sqrt{\frac{D}{k}}.$$
<p>The <b>decay length</b> $\lambda$ is the distance over which the concentration falls by a factor $e\approx2.7$. Faster diffusion stretches the gradient; faster destruction shortens it. A cell switches fate where $C$ crosses a threshold $T$, which happens at</p>
$$x_T=\lambda\ln\frac{C_0}{T}.$$
<p>This equation answers useful questions. If the source doubles its output, every boundary shifts outward by $\lambda\ln2\approx0.7\lambda$. Because of the logarithm, positions are fairly robust: a 10% change in source strength moves a boundary by only $0.1\lambda$. In the fruit fly embryo, the protein Bicoid forms a gradient from the head end with $\lambda$ about a fifth of the embryo's length, and sets up the head-to-tail pattern. In vertebrates, Sonic hedgehog patterns the fingers (the thumb forms farthest from its source) and the different types of neuron in the spinal cord.</p>

<h3>3. Induction and the organiser</h3>
<p>Many fates are decided by <b>induction</b>: one group of cells sends a signal that changes the fate of a neighbouring group. In 1924 Hans Spemann and Hilde Mangold transplanted a small piece of tissue from the edge of one newt embryo into another. The host formed a second, nearly complete body axis, made mostly of the host's own cells: the transplant had instructed them. This region, the <b>organiser</b>, works by secreting proteins that block other signals (BMP and Wnt), creating the conditions for nervous system and back structures. Induction cascades, each tissue instructing the next, build complex organs step by step: the developing eye, for example, induces the overlying skin to form a lens.</p>

<h3>4. Lateral inhibition and self-organisation</h3>
<p>Sometimes neighbouring cells must become <em>different</em>. In <b>lateral inhibition</b>, each cell that starts to adopt a fate (say, becoming a neuron) signals its neighbours, through a membrane receptor called Notch, to stop them doing the same. A tiny random difference is amplified by this mutual suppression: the cell slightly ahead suppresses its neighbours, which then signal it less, so it races further ahead. The result is a salt-and-pepper pattern of spaced-out cells, such as the regularly spaced bristles on a fly or sensory hair cells in the ear.</p>
<p>Alan Turing showed in 1952 that two interacting chemicals, a short-range activator and a longer-range inhibitor, can create regular spots or stripes from an almost uniform start, with no pre-existing map. Such <b>reaction–diffusion</b> mechanisms are thought to help space hair follicles, feathers and the digits of the hand, and to draw stripes on some fish.</p>

<h3>5. Gene hierarchies and the Hox code</h3>
<p>In the fruit fly <i>Drosophila</i>, genetic screens (Nobel Prize 1995) revealed how a body is divided into segments by a cascade of genes. Gradients of maternal proteins like Bicoid switch on <b>gap genes</b> in broad bands; their combinations switch on <b>pair-rule genes</b> in seven stripes; these in turn switch on <b>segment polarity genes</b> in fourteen. Each level refines the pattern laid down by the one before, turning a smooth gradient into a precise striped code.</p>
<p>Then <b>Hox genes</b> give each segment its identity: "this segment makes antennae", "this one makes legs". They are transcription factors, and they lie on the chromosome in the same order as the body regions they control, from head to tail (<b>colinearity</b>). Mutating a Hox gene can transform one body part into another: the <i>Antennapedia</i> mutation makes legs grow where antennae should be. Remarkably, the same Hox genes, in the same order, pattern the head-to-tail axis of mice and humans. Animals as different as flies and people build their bodies with a shared genetic toolkit, inherited from a common ancestor over 550 million years ago. The field that studies this is called evolutionary developmental biology, or "evo-devo".</p>

<h3>6. Morphogenesis: shaping tissues</h3>
<p>Patterns of gene expression must become physical shapes. That happens through a handful of cell behaviours: the orientation of cell divisions, cells changing their adhesion to neighbours, cells migrating (neural crest cells travel from the back to form facial bones, pigment cells and nerves), programmed death (removing the webbing between fingers), and cells changing shape. When cells in a sheet tighten one face, like drawing a purse string, the sheet bends; this <b>apical constriction</b> folds the flat neural plate into the neural tube. In <b>convergent extension</b>, cells squeeze between their neighbours sideways, so a tissue narrows and lengthens, which lengthens the body axis. Mechanical forces also feed back on gene expression, so shape and pattern develop together.</p>

<h3>7. Why it matters</h3>
<p>Errors in development cause birth defects. If the neural tube fails to close, spina bifida results; taking folic acid before and during early pregnancy greatly reduces the risk. Thalidomide, prescribed for morning sickness around 1960, caused severe limb defects in thousands of children by disrupting limb development, which led to modern drug-safety testing. The same pathways that pattern embryos (Wnt, Hedgehog, Notch) are reactivated in many cancers. And developmental principles are the recipe book for <b>organoids</b> and tissue engineering: to grow a mini-gut or a mini-kidney from stem cells, researchers supply the signals in the order an embryo would.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: moving a boundary</b><p>A morphogen gradient has $\lambda=50$ µm, and a boundary forms where $C=T$, with $C_0/T=20$. Where is the boundary? Where does it move if the source doubles?</p>
<p>$x_T=50\ln20=50\times3.0=150$ µm. Doubling $C_0$ makes the ratio 40: $x_T=50\ln40=50\times3.69\approx184$ µm. The boundary shifts by $50\ln2\approx35$ µm, about 0.7 decay lengths. The tissue close to the source expands, and the tissue far away shrinks.</p></div>

<div class="ex"><b>Example 2: designing a gradient</b><p>A morphogen diffuses with $D=10^{-11}$ m²/s (a typical value for a protein moving through tissue). How fast must it be destroyed for a decay length of 20 µm? How long does the gradient take to set up?</p>
<p>$\lambda=\sqrt{D/k}$ gives $k=\frac{D}{\lambda^2}=\frac{10^{-11}}{(2\times10^{-5})^2}=0.025$ per second, a lifetime of about 40 s. The gradient approaches steady state on a timescale of roughly $\frac1k$ to a few times that: a minute or two. Embryos can tune pattern size by changing either how fast a morphogen spreads or how fast it is destroyed.</p></div>

<div class="ex"><b>Example 3: a homeotic transformation</b><p>A fly mutant has a second pair of wings where it should have small balancing organs (halteres). What kind of gene is likely to be mutated, and why does a single gene have such a large effect?</p>
<p>A Hox gene (here, <i>Ultrabithorax</i>), which normally gives the third thoracic segment its identity and suppresses wing formation there. Without it, that segment adopts the identity of the segment in front, which makes wings. A single Hox gene switches a whole programme of downstream genes, so losing it changes an entire body part. This four-winged fly was one of the first clues to how Hox genes work.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking each cell carries a map of the body.</b> Cells use local information: concentrations, contacts and signals from neighbours. The global pattern emerges.</p>
<p><b>Assuming a morphogen gradient is linear.</b> With diffusion and destruction it is exponential, and boundary positions depend on the logarithm of concentration ratios.</p>
<p><b>Thinking Hox genes build the structures.</b> They are selectors of identity: they switch on downstream programmes that build structures.</p>
<p><b>Thinking development is purely genetic.</b> Physical forces, cell movements and self-organisation are equally part of shaping tissues.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a morphogen made at one end and destroyed everywhere form an exponential gradient?</li>
<li>Why are boundary positions relatively robust to changes in source strength?</li>
<li>What did the Spemann–Mangold experiment show that a lineage-based explanation could not?</li>
<li>How does lateral inhibition turn tiny random differences into a regular pattern?</li>
<li>Why does a single Hox mutation transform an entire body part?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A morphogen has thresholds: high → fate A, medium → B, low → C. What happens if the source doubles its output?</p><details><summary>Show solution</summary><p>Each threshold is reached farther from the source (by $\lambda\ln2$), so the A and B domains move outward and C shrinks, unless feedback mechanisms rescale the pattern.</p></details></div>
<div class="prob"><p>Which germ layer forms the pancreas? The spinal cord?</p><details><summary>Show solution</summary><p>Endoderm; ectoderm.</p></details></div>
<div class="prob"><p>Why is studying fly Hox genes relevant to humans?</p><details><summary>Show solution</summary><p>The genes, their order on the chromosome and their role in patterning the head-to-tail axis are conserved; human HOX mutations cause limb and skeletal malformations.</p></details></div>
<div class="prob"><p>A gradient has $\lambda=40$ µm. Two thresholds differ in concentration by a factor of 4. How far apart are the two boundaries?</p><details><summary>Show solution</summary><p>$\lambda\ln4=40\times1.39\approx55$ µm.</p></details></div>
<div class="prob"><p>If a morphogen's destruction rate is reduced four-fold, what happens to its decay length?</p><details><summary>Show solution</summary><p>$\lambda=\sqrt{D/k}$, so it doubles.</p></details></div>
<div class="prob"><p>In a sheet of equivalent cells, all start to become neurons and inhibit their neighbours via Notch. Predict the final pattern.</p><details><summary>Show solution</summary><p>Spaced-out neurons surrounded by non-neuronal cells (a salt-and-pepper pattern): random small differences are amplified so that winners suppress their neighbours.</p></details></div>
<div class="prob"><p>Why does a transplanted organiser produce a second body axis made mostly of host cells?</p><details><summary>Show solution</summary><p>The organiser does not build the axis itself; it sends signals (by blocking BMP and Wnt) that instruct surrounding host cells to adopt back and nervous system fates.</p></details></div>
<div class="prob"><p>How does folic acid relate to neural tube defects?</p><details><summary>Show solution</summary><p>The neural tube closes in the first weeks of pregnancy, and adequate folic acid (needed for making DNA in rapidly dividing cells) greatly reduces the risk that it fails to close.</p></details></div>
</div>
''', ['d4-11', 'd4-22', 'd4-19'])
