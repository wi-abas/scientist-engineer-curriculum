L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-20', 'Core', r'''
<p>You began as a single cell. You are now about 37 trillion cells. Since $2^{45}\approx3.5\times10^{13}$, about 45 rounds of doubling would be enough to get here, although in reality cells divide many more times, because many die and are replaced: your body makes several million new cells every second, in the gut lining, skin and bone marrow. Each division must copy 6 billion DNA letters exactly once, no more and no less, and then deliver exactly one copy of each of 46 chromosomes to each daughter cell. A single missing or extra chromosome can be disastrous. And division must happen only when the body needs it: a cell that divides when it should not is the beginning of cancer. This lesson explains the <b>cell cycle</b>: its stages, the molecular clock that drives it, and the checkpoints that stop it when something is wrong.</p>

<h2>Core ideas</h2>

<h3>1. The phases</h3>
<p>The cell cycle has four phases. In <b>G1</b> ("gap 1"), the cell grows and decides whether to divide. In <b>S</b> phase ("synthesis"), it replicates its DNA. In <b>G2</b>, it checks the copying and prepares to divide. In <b>M</b> phase, it separates its chromosomes (<b>mitosis</b>) and splits in two (<b>cytokinesis</b>). Cells that stop dividing leave G1 for a resting state called <b>G0</b>; most neurons and heart muscle cells stay there permanently, while others, such as liver cells or resting immune cells, can return to the cycle when needed. A typical human cell growing in a dish completes the cycle in about 24 hours, of which mitosis takes only about an hour. Early embryos skip the gaps and divide every 30 minutes or so.</p>

<h3>2. Copying DNA once, and only once</h3>
<p>Human DNA is copied from tens of thousands of starting points, the <b>origins</b>. How does the cell ensure each origin fires exactly once per cycle, so that no stretch is copied twice? It separates the process into two steps that cannot happen at the same time. In G1, when a key class of enzymes (the cyclin-dependent kinases, CDKs, described below) is low, helicase complexes are loaded onto every origin: the origins are "licensed". In S phase, CDK activity rises and fires the loaded origins, and at the same time high CDK activity prevents any new loading. An origin that has fired has lost its helicase and cannot be reloaded until CDK activity falls again after mitosis. It is like a ticket system: tickets are issued in one room and used in another, and the issuing room is locked while the other is open.</p>

<h3>3. Mitosis: separating the copies</h3>
<p>After S phase, each chromosome consists of two identical <b>sister chromatids</b>, held together along their length by protein rings called <b>cohesin</b>. Mitosis separates them in five stages.</p>
<ol>
<li><b>Prophase</b>: chromosomes condense into compact rods; the two centrosomes move apart and begin growing the <b>spindle</b>, an array of microtubules.</li>
<li><b>Prometaphase</b>: the nuclear envelope breaks down; microtubules attach to <b>kinetochores</b>, protein structures assembled on each chromatid's centromere.</li>
<li><b>Metaphase</b>: chromosomes line up at the cell's equator, each pair of sisters attached to opposite poles.</li>
<li><b>Anaphase</b>: an enzyme called separase cuts the cohesin rings, and the sisters are pulled to opposite poles.</li>
<li><b>Telophase and cytokinesis</b>: nuclear envelopes re-form around each set; a contracting ring of actin and myosin pinches the cell in two (plant cells instead build a new wall, the cell plate, between the daughters).</li>
</ol>
<p>The result is two genetically identical daughter cells, each with 46 chromosomes. Meiosis, which makes eggs and sperm, uses a modified version with two divisions and halves the chromosome number.</p>
<p><b>How does the cell know every chromosome is attached correctly?</b> Through tension. When sister kinetochores are attached to opposite poles, the spindle pulls them in opposite directions while cohesin holds them together, so the attachment is under tension. Tension stabilises correct attachments; wrong ones, without tension, are released and tried again. Any kinetochore that is not properly attached sends out a "wait" signal that blocks anaphase. This <b>spindle assembly checkpoint</b> is extremely sensitive: a single unattached kinetochore among 92 is enough to hold up the whole cell. Only when every one is satisfied is separase released.</p>

<h3>4. The clock: cyclins and CDKs</h3>
<p>What drives the cell from one phase to the next? A family of kinases, the <b>cyclin-dependent kinases (CDKs)</b>, which phosphorylate many target proteins to trigger each transition. CDKs are present all the time, but are active only when bound to a partner protein, a <b>cyclin</b>. The cyclins are made and destroyed in waves: G1 cyclins, then S-phase cyclins, then mitotic cyclins. Each wave activates CDKs on a new set of targets.</p>
<p>Why does the cycle only go forward? Because the transitions are made irreversible in two ways. First, <b>destruction</b>: to leave mitosis, a protein complex called the anaphase-promoting complex (APC/C) tags mitotic cyclins (and securin, the inhibitor of separase) with ubiquitin, and they are shredded. Destroyed proteins cannot spring back; the only way forward is to make new ones. Second, <b>positive feedback</b>: at key transitions, an active CDK activates its own activators, so once it starts switching on, it switches fully on. The cycle behaves like a ratchet, not a dial.</p>

<h3>5. The restriction point: deciding to divide</h3>
<p>The decision to divide is made in G1, in response to growth factors outside the cell. Here a protein called <b>Rb</b> acts as a brake: it binds and inhibits <b>E2F</b>, a transcription factor that switches on the genes needed for S phase. Growth factor signals lead to the production of cyclin D, which, with CDK4 or CDK6, phosphorylates Rb and loosens its grip. Some E2F is released. E2F then switches on the gene for cyclin E, whose CDK phosphorylates Rb further, releasing more E2F. This positive feedback loop flips the system fully on. After this <b>restriction point</b>, the cell no longer needs growth factors: it is committed to completing the cycle. CDK inhibitor proteins (such as p16, p21 and p27) act as additional brakes.</p>

<h3>6. Checkpoints and p53</h3>
<p>Checkpoints pause the cycle if something is wrong. At the <b>G1/S checkpoint</b>, the cell checks for DNA damage and favourable conditions. Central to this is <b>p53</b>, often called the "guardian of the genome". Normally p53 is destroyed almost as fast as it is made. DNA damage stabilises it, and p53, a transcription factor, switches on p21 (a CDK inhibitor that halts the cycle), DNA repair genes, and, if the damage is too great, genes that trigger the cell's death. At the <b>G2/M checkpoint</b>, the cell checks that DNA replication is complete and correct. In mitosis, the spindle checkpoint checks attachment. Each checkpoint turns a potential error into a delay.</p>

<h3>7. Cancer: accelerators and brakes</h3>
<p>Cancer is, at its core, a disease of the cell cycle. Tumours accumulate mutations that jam the accelerators on, such as extra copies of the cyclin D gene or an always-active Ras protein (these genes are called <b>oncogenes</b>), and that cut the brakes, such as loss of Rb, p16 or p53 (<b>tumour suppressor genes</b>). Since a working copy of a tumour suppressor is usually enough, both copies must typically be lost, which is one reason cancer usually needs several mutations and becomes more common with age. p53 is mutated in about half of all human cancers.</p>
<p>Many treatments target division. DNA-damaging chemotherapy and radiation kill dividing cells; antimetabolites starve S phase of building blocks; drugs that freeze microtubules (taxol) or prevent them forming (vincristine) stall mitosis; CDK4/6 inhibitors such as palbociclib hold breast cancer cells at the restriction point. Because these act on all dividing cells, they also hit fast-renewing normal tissues: hair follicles, gut lining and bone marrow. That is why hair loss, nausea and low blood counts are common side effects.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: counting chromosomes and DNA</b><p>A human cell in G1 has 46 chromosomes. How many chromatids and how much DNA (relative to G1) does it have in G2, in metaphase and in each daughter?</p>
<p>G2: still 46 chromosomes, but each is two chromatids: 92 chromatids, twice the G1 DNA (often written 4N, versus 2N in G1). Metaphase: the same 92 chromatids, 4N. Anaphase separates the sisters, so each daughter gets 46 single-chromatid chromosomes: back to 2N.</p></div>

<div class="ex"><b>Example 2: reading a DNA-content histogram</b><p>Cells are stained with a dye that binds DNA and measured one by one (flow cytometry). 55% have 2N DNA, 15% have 4N, and 30% lie between. If the cycle takes 24 hours, roughly how long is each phase?</p>
<p>2N cells are in G1, between are in S, and 4N are in G2 or M. In a population dividing at random times, the fraction in each phase roughly reflects the time spent there (a population that is growing has slightly more young cells, so this is approximate). G1 ≈ 0.55 × 24 ≈ 13 h, S ≈ 7 h, G2 + M ≈ 4 h. A drug that piles cells up at 4N, such as taxol, blocks the cycle at mitosis.</p></div>

<div class="ex"><b>Example 3: a small imbalance</b><p>In a tissue, cells divide and die at equal rates, so its size is constant. A mutation makes cell division exceed cell death by 1% per day. How long until the affected population doubles? What about tenfold?</p>
<p>Growth at 1% per day: $N(t)=N_0e^{0.01t}$. Doubling: $t=\frac{\ln2}{0.01}\approx69$ days. Tenfold: $\frac{\ln10}{0.01}\approx230$ days. From a single cell, reaching a billion cells (a tumour of about 1 cm³) takes $\frac{\ln10^9}{0.01}\approx2100$ days, nearly 6 years. Small, persistent imbalances are enough to build a cancer; division does not have to be fast.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking chromosome number doubles in S phase.</b> DNA doubles, but each chromosome now has two sister chromatids held together. The count of chromosomes (centromeres) stays at 46 until anaphase.</p>
<p><b>Thinking interphase is a resting stage.</b> G1, S and G2 are busy with growth, DNA replication and checking; true rest is G0.</p>
<p><b>Thinking CDK levels drive the cycle.</b> CDKs are present throughout; it is the rise and fall of cyclins (and inhibitors) that switches their activity.</p>
<p><b>Thinking cancer cells divide faster than all normal cells.</b> Many normal cells (gut lining, bone marrow) divide faster. Cancer cells divide when they should not, and fail to die.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>How does separating origin licensing from origin firing prevent re-replication?</li>
<li>Why does destroying cyclins make the exit from mitosis irreversible?</li>
<li>How does tension tell the cell that a chromosome is attached correctly?</li>
<li>Why is the restriction point switch-like rather than gradual?</li>
<li>Why do chemotherapy drugs cause hair loss and gut problems?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A cell has 46 chromosomes in G1. How many chromatids does it have in G2? How many chromosomes in each daughter?</p><details><summary>Show solution</summary><p>92 chromatids (46 chromosomes, each with 2); 46 chromosomes in each daughter.</p></details></div>
<div class="prob"><p>Flow cytometry of DNA content shows peaks at 2N and 4N. What do they represent?</p><details><summary>Show solution</summary><p>2N: cells in G1 (and G0); 4N: cells in G2 or M; cells between the peaks are in S phase.</p></details></div>
<div class="prob"><p>Why does losing p53 make cancer cells more likely to accumulate further mutations?</p><details><summary>Show solution</summary><p>Damaged cells no longer pause or die, so they keep dividing with errors, which speeds up the build-up of mutations.</p></details></div>
<div class="prob"><p>How many doublings would turn one cell into about a trillion ($10^{12}$)?</p><details><summary>Show solution</summary><p>$\log_2(10^{12})\approx40$ doublings.</p></details></div>
<div class="prob"><p>Taxol stabilises microtubules so they cannot shrink. At which checkpoint do treated cells arrest, and why?</p><details><summary>Show solution</summary><p>The spindle assembly checkpoint in mitosis. Without dynamic microtubules, kinetochores cannot all be correctly attached under tension, so the "wait" signal persists and anaphase never starts.</p></details></div>
<div class="prob"><p>A tumour has lost both copies of the Rb gene. Why would a CDK4/6 inhibitor not work?</p><details><summary>Show solution</summary><p>CDK4/6 inhibitors work by keeping Rb unphosphorylated so it holds E2F in check. Without Rb, E2F is free regardless, so blocking CDK4/6 has no brake left to act through.</p></details></div>
<div class="prob"><p>Why must a cell inactivate both copies of a tumour suppressor gene, but usually only one copy of an oncogene, to lose control?</p><details><summary>Show solution</summary><p>One working copy of a brake is usually enough to stop the cycle, so both must be lost. A single overactive accelerator drives the cycle even if the other copy is normal.</p></details></div>
<div class="prob"><p>If cohesin could not be cut, what would happen at anaphase?</p><details><summary>Show solution</summary><p>Sister chromatids would stay joined and could not separate, so the cell would stall in metaphase (or divide badly, breaking chromosomes).</p></details></div>
</div>
''', ['d4-8', 'd4-19'])
