L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-22', 'Core', r'''
<p>The lining of your gut is replaced every three to five days. Your bone marrow makes about a hundred billion new blood cells every day, and has done so all your life. Where do all these cells come from, and why does the supply never run out? The answer is a small population of <b>stem cells</b>, which have a special ability: when they divide, they can make more stem cells and also cells that go on to specialise. Balancing those two outcomes is a delicate act. Lean too far one way and the tissue runs out of stem cells; lean the other and cells pile up, which is how some cancers begin. This lesson explains what makes a stem cell, how cells specialise, and how stem cells are being used in medicine.</p>

<h2>Core ideas</h2>

<h3>1. Two defining abilities</h3>
<p>A stem cell is defined by two abilities: <b>self-renewal</b> (dividing to make more stem cells) and <b>differentiation</b> (giving rise to specialised cells). Stem cells differ in how many cell types they can produce, their <b>potency</b>.</p>
<ul>
<li><b>Totipotent</b>: can make the entire organism, including the placenta (the fertilised egg and its first few divisions).</li>
<li><b>Pluripotent</b>: can make every cell type of the body, but not the placenta (embryonic stem cells, taken from the inner cell mass of an early embryo, and induced pluripotent stem cells, below).</li>
<li><b>Multipotent</b>: can make a family of related types; <b>haematopoietic stem cells</b> in bone marrow make all blood and immune cells.</li>
<li><b>Unipotent</b>: make one type, such as muscle satellite cells that repair muscle fibres.</li>
</ul>

<h3>2. The balance that keeps a tissue steady</h3>
<p>When a stem cell divides, three outcomes are possible: two stem cells, one stem cell and one committed daughter (an <b>asymmetric</b> division), or two committed daughters. Over a population, what matters is the average. Suppose each division produces, on average, $r$ stem cells (between 0 and 2). The stem cell pool changes by a factor $r$ per round of division. If $r=1$, the pool stays constant while producing a steady stream of specialised cells. If $r$ is slightly above 1, say 1.01, the pool grows by 1% per round; after 100 rounds it has grown $1.01^{100}\approx2.7$-fold. If $r$ is slightly below 1, the pool slowly dies out. Tissues hold $r$ at almost exactly 1 for decades, and a mutation that tilts it upward is a classic early step toward cancer.</p>
<p>How is the balance held? Largely by the stem cell's surroundings, its <b>niche</b>. Neighbouring cells supply signals (such as Wnt, Notch and BMP) that keep a stem cell stem-like. A daughter that stays in the niche remains a stem cell; one pushed out loses those signals and begins to differentiate. In the gut, stem cells sit at the bottom of pits called crypts; their daughters move up, specialise as they go, and are shed from the tips of the finger-like villi a few days later. Because the niche has room for only so many stem cells, the pool is self-limiting.</p>

<h3>3. Differentiation: narrowing choices</h3>
<p>As cells specialise, their options narrow step by step: a blood stem cell gives rise to progenitors for either the myeloid line (red cells, platelets, many white cells) or the lymphoid line (B and T cells), and each progenitor narrows further. Each step is driven by external signals and by networks of transcription factors that switch on one programme and repress the alternatives, often through mutual repression, which makes the choice switch-like. Epigenetic marks then lock the choice in, which is what Waddington's landscape of deepening valleys depicts. Single-cell RNA sequencing can now follow these branching paths cell by cell.</p>

<h3>4. Turning the clock back: induced pluripotency</h3>
<p>In 2006 Shinya Yamanaka found that adding four transcription factors (Oct4, Sox2, Klf4 and c-Myc) to adult skin cells could reprogram a small fraction of them into <b>induced pluripotent stem cells (iPSCs)</b>, which behave like embryonic stem cells. This showed that specialisation is not permanent: the right factors can push a cell back up Waddington's hill. The process is slow and inefficient (well under 1% of cells convert), because it requires erasing and rewriting many epigenetic marks.</p>
<p>iPSCs carry the donor's own genome. That makes it possible to take a skin or blood sample from a patient with an inherited disease, make iPSCs, turn them into the affected cell type (neurons, heart muscle, liver cells), and study the disease in a dish, or test drugs on it. Correcting the mutation in a copy of the same cells with gene editing gives a perfectly matched control, so any difference must come from that mutation.</p>

<h3>5. Medical uses, real and claimed</h3>
<ul>
<li><b>Bone marrow transplantation</b>: transplanting haematopoietic stem cells is the established stem cell therapy, used for decades to rebuild the blood and immune system in leukaemia and other blood disorders.</li>
<li><b>Gene therapy outside the body</b>: a patient's own blood stem cells are collected, genetically corrected, and returned. The first CRISPR-based therapy, approved in 2023 for sickle-cell disease and β-thalassaemia, works this way.</li>
<li><b>Organoids</b>: stem cells grown in 3D form miniature, simplified organs (gut, kidney, brain) used for research and drug testing.</li>
<li><b>Clinical trials</b> of cells derived from pluripotent stem cells include retinal cells for macular degeneration, dopamine neurons for Parkinson's disease and insulin-producing cells for type 1 diabetes.</li>
</ul>
<p>The main safety concern with pluripotent-derived cells is that any cells that failed to differentiate can grow into tumours called teratomas, so purity is critical. Many clinics also sell unproven "stem cell treatments" for a wide range of conditions; these lack evidence and have caused serious harm, including blindness and tumours.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: why amplification is essential</b><p>The body makes about $10^{11}$ blood cells a day from about $2\times10^4$ active blood stem cells. If each committed daughter went through 20 doublings while maturing, how often would each stem cell have to divide? What if the daughters went through 30 doublings?</p>
<p>With 20 doublings, each committed daughter yields $2^{20}\approx10^6$ mature cells, so $\frac{10^{11}}{10^6}=10^5$ committed daughters are needed per day. At one committed daughter per stem cell division, that is $\frac{10^5}{2\times10^4}=5$ divisions per stem cell per day, impossible for cells that need about a day per cycle.</p>
<p>With 30 doublings, each daughter yields $2^{30}\approx10^9$ cells, so only 100 committed daughters are needed per day: each stem cell divides about once every 200 days. This matches what is observed: true blood stem cells divide rarely, and almost all the output comes from fast-dividing progenitors downstream. A rarely dividing stem cell also accumulates fewer copying errors, protecting the source of the whole system.</p></div>

<div class="ex"><b>Example 2: studying a heart disease without a biopsy</b><p>A patient has an inherited heart rhythm disorder. How can you test whether their mutation causes it, and screen drugs, without taking heart tissue?</p>
<p>Take a blood or skin sample, reprogram the cells into iPSCs, and differentiate them into beating heart muscle cells. Measure their electrical activity. Then use gene editing to correct the mutation in a copy of the same iPSCs, and compare: if the corrected cells behave normally, the mutation is the cause. Candidate drugs can then be tested on the patient's own cells.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking stem cells divide rapidly.</b> The most primitive stem cells often divide rarely; most of the cell production comes from fast-dividing progenitors downstream.</p>
<p><b>Confusing pluripotent and multipotent.</b> Pluripotent cells can make any body cell type; multipotent cells make only one family, such as blood.</p>
<p><b>Thinking iPSCs are identical to embryonic stem cells.</b> They are very similar, but can retain some epigenetic memory of their origin and carry mutations acquired in culture.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>What would happen to a tissue if, on average, each stem cell division produced 1.1 stem cells? 0.9?</li>
<li>How does the niche help keep the number of stem cells constant?</li>
<li>Why is reprogramming adult cells into iPSCs slow and inefficient?</li>
<li>Why do patient-derived iPSCs make good disease models?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why are haematopoietic stem cells multipotent rather than pluripotent?</p><details><summary>Show solution</summary><p>They make all blood and immune cell types, but not neurons, liver or other lineages.</p></details></div>
<div class="prob"><p>What is a key safety concern when transplanting cells derived from pluripotent stem cells?</p><details><summary>Show solution</summary><p>Leftover undifferentiated cells can form tumours (teratomas).</p></details></div>
<div class="prob"><p>How would you study why a patient's mutation causes heart arrhythmia, without a biopsy?</p><details><summary>Show solution</summary><p>Make iPSCs from their skin or blood, differentiate them into heart muscle cells and measure their electrical activity; correct the mutation with CRISPR to make a matched control.</p></details></div>
<div class="prob"><p>A stem cell pool of 1000 cells has $r=0.98$ stem cells per division. How many stem cells remain after 50 rounds of division?</p><details><summary>Show solution</summary><p>$1000\times0.98^{50}\approx1000\times0.36=364$.</p></details></div>
<div class="prob"><p>A mutation makes gut stem cells resistant to leaving the niche. What might happen?</p><details><summary>Show solution</summary><p>More daughters stay as stem cells, so $r$ rises above 1 and the stem cell population expands, an early step toward intestinal tumours (as with mutations in the Wnt pathway).</p></details></div>
<div class="prob"><p>Why are a patient's own corrected blood stem cells a better source for gene therapy than a donor's?</p><details><summary>Show solution</summary><p>They are a perfect immune match, so there is no risk of rejection or graft-versus-host disease and no need for a matched donor.</p></details></div>
<div class="prob"><p>A committed blood progenitor goes through 15 doublings before its descendants are mature. How many mature cells does it produce?</p><details><summary>Show solution</summary><p>$2^{15}\approx33\,000$.</p></details></div>
<div class="prob"><p>Why must a clinic offering stem cell injections for many unrelated diseases be treated with suspicion?</p><details><summary>Show solution</summary><p>Proven stem cell therapies are specific (for example, blood stem cell transplants for blood disorders). Broad claims without clinical trial evidence are unproven and can cause serious harm.</p></details></div>
</div>
''', ['d4-11', 'd4-15'])
