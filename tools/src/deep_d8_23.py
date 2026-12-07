L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d8-23', 'Advanced', r'''
<p>Which of a cancer cell's 19,000 genes does it need to survive? Which ones, when lost, make it resistant to a drug? Testing genes one at a time would take decades. A <b>pooled CRISPR screen</b> tests them all in a single flask: each cell receives one guide RNA that disables one gene, the whole population grows (or is treated), and genes whose loss hurts the cells are revealed by the guides that disappear from the population. The experiment ends as a table of counts: how many times each of some 80,000 guide sequences was read before and after. Everything you learn comes from analysing that table, and the counts carry traps: random sampling losses, guides that do not work, and DNA damage that kills cells regardless of which gene was hit. This lesson builds the analysis from the design up, with numbers at each step.</p>

<h2>Core ideas</h2>

<h3>1. The design, and why each choice</h3>
<p>A <b>guide RNA</b> (gRNA) is a short RNA whose 20-letter sequence matches a spot in the genome; it directs the Cas9 enzyme to cut there. The cell repairs the cut imperfectly, often shifting the reading frame and destroying the gene. A <b>library</b> holds several guides per gene (typically 4–10), because individual guides vary in efficiency, and agreement among several guides is the main protection against one misleading guide. It also holds <b>controls</b>: non-targeting guides (match nothing) and safe-targeting guides (cut somewhere harmless), which show what "no effect" looks like.</p>
<p>The guides are delivered by a virus that inserts the guide sequence into the cell's DNA, so every descendant carries it as a barcode. Each cell should receive one guide, so infection is done at low <b>multiplicity of infection</b> (MOI, the average number of viral particles per cell). Viral entry is random, so the number per cell is Poisson: at MOI 0.3, 26% of cells are infected, and of those, about 14% carry two or more guides. Uninfected cells are killed off with a selection drug. Other <b>modalities</b> follow the same logic: CRISPR interference (a disabled Cas9 fused to a repressor, which silences rather than cuts), CRISPR activation (switches genes on) and base-editor screens (which make specific single-letter changes to test individual variants).</p>

<h3>2. Coverage: why hundreds of cells per guide</h3>
<p>Each guide must be present in many cells throughout the experiment. Why? At every passage only a sample of cells is carried forward, and sampling is random. If on average $c$ cells per guide are kept, the number kept for a given guide is roughly Poisson with mean $c$, whose relative noise is $1/\sqrt c$. At $c=10$, counts fluctuate by about 32% from sampling alone, and occasionally a guide vanishes entirely; such random swings look exactly like biological dropout. At $c=500$, the noise is 4.5%. So screens maintain several hundred cells per guide: with 80,000 guides at 500× coverage, that is 40 million cells at every passage. A <b>bottleneck</b>, a step where too few cells are kept, can also let a single clone with a growth advantage take over a guide's count (<b>jackpotting</b>).</p>

<h3>3. Selections and what a fold change means</h3>
<ul><li><b>Fitness (dropout) screens:</b> grow cells for two to three weeks and compare guide abundance at the end with the start. Guides targeting genes the cell needs become rarer.</li>
<li><b>Drug screens:</b> compare drug-treated with untreated cells. Guides enriched under drug point to genes whose loss gives resistance; depleted ones to genes whose loss sensitises.</li>
<li><b>Sorting screens:</b> sort cells by a marker (for example high versus low expression of a surface protein) and compare guide abundance between bins.</li></ul>
<p>Relate fold change to biology in a fitness screen. Over 14 days, control cells go through about 10 doublings. If knocking out a gene slows growth so that cells manage only 8 doublings, the knockout cells end up $2^{10}/2^8=4$ times less abundant relative to the rest: a log₂ fold change of $-2$. A gene whose loss stops division entirely would fall by about $2^{10}\approx1{,}000$-fold, at which point counts hit the floor of detection.</p>

<h3>4. From reads to guide-level fold changes</h3>
<p>Sequencing reads are matched to the library to give a count per guide per sample (MAGeCK count). Quality checks come first: what fraction of reads match a guide; how many guides have zero counts in the starting sample (missing from the library); how evenly reads are spread, measured by the <b>Gini index</b> (0 for perfectly even counts, rising toward 1 as a few guides take most reads); and how well replicates correlate.</p>
<p>Then normalise for sequencing depth and compute log fold changes. A five-guide toy: start counts 500, 400, 600, 300, 200 (total 2,000) and end counts 900, 800, 100, 600, 400 (total 2,800). As fractions of each total, the log₂ fold changes are $+0.36,+0.51,-3.07,+0.51,+0.51$. The third guide dropped about eightfold. Notice that the others all appear slightly up: when some guides drop out, the remaining ones take a larger share of the reads, the same compositional effect as in microbiome data. Normalising to the median guide, or better to the control guides, corrects it: relative to the median ($+0.51$), the unaffected guides sit at about 0 and the third at $-3.6$.</p>

<h3>5. From guides to genes</h3>
<p>A gene's verdict combines its guides. A simple approach averages or takes the median of their fold changes. But some guides fail to cut efficiently, and a few have off-target effects, so robust methods ask whether a gene's guides are <em>consistently</em> ranked near the extreme. MAGeCK's <b>robust rank aggregation</b> asks: if guides were ranked at random, how likely is it that this gene's guides would rank this high? Four guides at ranks in the top 1% would happen by chance with tiny probability; one guide at the top and three in the middle would not be unusual. Model-based methods go further. <b>BAGEL2</b> compares each gene's fold changes with those of reference sets of known essential genes (such as ribosomal and proteasome subunits) and known non-essential genes, and reports a Bayes factor for "looks essential". <b>Chronos</b> models the screen as cell populations growing over time, with a separate efficiency for each guide and corrections for copy number. Hits are then called at a controlled false discovery rate.</p>
<p>Before believing new hits, check that the screen worked. Rank all genes by their score and ask how well the ranking separates the reference essential genes from the non-essential ones: the area under the precision–recall or receiver operating characteristic curve. A good fitness screen recovers known essentials with high precision; if it does not, novel hits from it are not trustworthy.</p>

<h3>6. The copy-number artefact</h3>
<p>Cancer cells often carry amplified regions, with many extra copies of a stretch of chromosome. A guide targeting a gene in such a region makes many cuts at once, one per copy, and the burst of DNA breaks triggers the cell's damage response and slows growth, whatever the gene does. So every gene in the amplified region, including ones the cell does not need at all, looks essential. The pattern is distinctive: many neighbouring genes "essential" together, scaling with copy number. Even guides targeting non-genic sequence within the amplicon deplete. Corrections either fit and subtract the trend of fold change versus copy number (CRISPRcleanR, Chronos) or flag clusters of adjacent hits. CRISPR interference, which does not cut, is free of this artefact.</p>

<h3>7. Single-cell screens and large resources</h3>
<p><b>Perturb-seq</b> combines a pooled CRISPR library with single-cell RNA-seq, reading each cell's guide alongside its whole transcriptome. Instead of one number per gene (fitness), each perturbation gets a full expression profile, showing what the knockout does, not just whether it hurts. Analysis must assign guides to cells (some cells show none, some several, which are excluded or modelled) and compare each perturbation's cells with control-guide cells, with pseudobulk thinking about replicates. At the largest scale, <b>DepMap</b> has screened over a thousand cancer cell lines genome-wide. Genes essential in only some lines are candidate cancer-specific vulnerabilities, and genes whose dependency profiles correlate across lines (<b>co-essentiality</b>) often work in the same complex or pathway.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: sizing a screen</b>
<p>A library has 80,000 guides and you want 500× coverage, plus 3 replicates. Each replicate needs 40 million cells at every passage, and infection at MOI 0.3 means only 26% are infected: to get 40 million infected cells you must infect about 155 million. Scale-up limits are why focused sub-libraries are used for hard-to-grow cells.</p></div>
<div class="ex"><b>Example 2: guide agreement</b>
<p>Gene X has four guides with log₂ fold changes $-3.1,-2.8,-3.4,-0.2$. Three agree strongly and one shows nothing, probably an inefficient guide. Median $-2.95$: a strong hit. Gene Y has $-4.0,0.1,0.2,-0.1$: one extreme guide and three null. More likely an off-target or artefactual guide than a real dependency; rank aggregation treats X as far more convincing than Y.</p></div>
<div class="ex"><b>Example 3: spotting an amplicon</b>
<p>Twelve adjacent genes on chromosome 8q all have log₂ fold changes between $-1.5$ and $-2$, including olfactory receptor genes not expressed in these cells. The cell line has 10 copies of that region. This is the copy-number artefact: correct for it before calling any of them essential.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Running at low coverage.</b> Random sampling then mimics dropout.</li>
<li><b>Trusting single-guide hits.</b> Require several concordant guides.</li>
<li><b>Ignoring copy number</b> in cutting screens of cancer cells.</li>
<li><b>Skipping the positive-control check.</b> A screen that cannot find known essentials cannot find new ones.</li>
<li><b>Forgetting composition.</b> Strong dropouts shift every other guide's share; normalise to controls or the median.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is infection done at low MOI?</li>
<li>Why does low coverage create false hits?</li>
<li>How does a growth defect translate into a log₂ fold change?</li>
<li>Why aggregate several guides per gene, and why by rank?</li>
<li>Why do amplified regions look essential in Cas9 screens but not in CRISPR interference screens?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A library has 80,000 guides and you want 500× coverage. How many cells at each passage?</p><details><summary>Show solution</summary><p>40 million.</p></details></div>
<div class="prob"><p>Many genes in an amplified chromosome region appear essential. Real?</p><details><summary>Show solution</summary><p>Probably a copy-number artefact from multiple Cas9 cuts; correct for copy number before interpreting.</p></details></div>
<div class="prob"><p>How do you check that a fitness screen worked before looking at novel hits?</p><details><summary>Show solution</summary><p>Verify that reference essential genes (ribosomal, proteasome) strongly drop out and non-essential controls do not, for example with a high precision–recall AUC.</p></details></div>
<div class="prob"><p>At MOI 0.5, what fraction of cells is infected, and what fraction of infected cells carries more than one guide?</p><details><summary>Show solution</summary><p>Infected: $1-e^{-0.5}=39\%$. Multiple: $(1-e^{-0.5}-0.5e^{-0.5})/0.39\approx0.090/0.39\approx23\%$, which is why lower MOI is preferred.</p></details></div>
<div class="prob"><p>Over a screen, control cells double 12 times; cells lacking gene Z double 9 times. Expected log₂ fold change for Z's guides?</p><details><summary>Show solution</summary><p>$9-12=-3$, an eightfold depletion.</p></details></div>
<div class="prob"><p>If only 20 cells per guide are kept at a passage, what is the relative sampling noise per guide?</p><details><summary>Show solution</summary><p>About $1/\sqrt{20}\approx22\%$, enough to create spurious fold changes; aim for hundreds of cells per guide.</p></details></div>
<div class="prob"><p>In a drug-resistance screen, gene R's four guides are all strongly enriched in drug-treated versus untreated cells. Interpretation?</p><details><summary>Show solution</summary><p>Losing R helps cells survive the drug: R may be needed for the drug's action (for example its target's activator or its uptake transporter).</p></details></div>
<div class="prob"><p>Why does Perturb-seq need control-guide cells?</p><details><summary>Show solution</summary><p>They define the baseline transcriptome under the same conditions; each perturbation's effect is its expression difference from control cells.</p></details></div>
</div>
''', ['d8-8', 'd4-14'])
