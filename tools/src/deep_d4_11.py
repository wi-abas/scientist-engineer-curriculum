L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-11', 'Core', r'''
<p>In 2006 Shinya Yamanaka took ordinary skin cells from a mouse, added just four genes, each coding for a protein that controls other genes, and turned them into stem cells able to become any cell type: nerve, heart, gut. No DNA was edited; the genome stayed the same. What changed was which genes were switched on. Cell identity, it turns out, is not written in the DNA sequence alone but in a pattern of gene activity that the cell holds in place and can, with the right push, be reset. This lesson explains how genes are switched, why the switches need to work in combination, and how a few simple wiring patterns give cells memory, stability and rhythm.</p>

<h2>Core ideas</h2>

<h3>1. Many control points, one main one</h3>
<p>Making a protein from a gene takes many steps, and each one can be adjusted. A cell can control how open the DNA is (chromatin), how often the gene is transcribed, how the RNA is spliced, how long the mRNA survives, how often it is translated, and how active and long-lived the protein is. Of these, the decision to transcribe is the main one: it is the earliest, and it saves the most energy, since nothing is made that is not needed. The later steps fine-tune and speed up responses.</p>

<h3>2. Transcription factors: proteins that read DNA</h3>
<p><b>Transcription factors</b> are proteins that bind short DNA sequences, called <b>motifs</b>, usually 6–12 base pairs long, and then help or hinder RNA polymerase. Each has a DNA-binding part, which reads the base edges exposed in the major groove of the helix, and an effector part, which recruits (or blocks) the transcription machinery or enzymes that loosen or tighten chromatin. They come in a handful of structural families named after their shapes, such as zinc fingers, homeodomains and helix-turn-helix proteins. Humans have about 1600 of them.</p>
<p><b>Why one factor is not enough.</b> How often would a given 8-letter motif appear in the genome by chance? Each position matches with probability $\frac14$, so a particular 8-letter sequence occurs with probability $4^{-8}=\frac1{65\,536}$ per position. The human genome has about $6\times10^9$ positions counting both strands, so the motif appears by chance about $\frac{6\times10^9}{65\,536}\approx90\,000$ times. A single factor cannot pick out one gene among 20 000. But if a gene is activated only when several different factors bind near each other, the chance of a random match multiplies down. This is <b>combinatorial control</b>: a few hundred factors, used in combinations, can specify hundreds of cell types, just as 26 letters make a whole language.</p>

<h3>3. Enhancers and the 3D genome</h3>
<p>Factors often bind <b>enhancers</b>: clusters of motifs that can lie thousands or even a million bases from the gene they control, upstream, downstream or inside an intron. The DNA loops so the enhancer touches the gene's promoter, and the factors on it pass their signal through a bridging protein complex. A single gene can have many enhancers, each active in a different tissue or at a different time; a mutation in one may affect the gene only in that tissue. Most disease-linked DNA variants found by genome-wide studies lie outside genes, and many of them alter enhancers. Methods like Hi-C, which capture which pieces of DNA touch, reveal these loops.</p>

<h3>4. How strongly a gene responds: binding and cooperativity</h3>
<p>Suppose an activator A binds one site on DNA with dissociation constant $K_d$, the concentration at which the site is occupied half the time. Binding balances on and off: the fraction of time the site is occupied is</p>
$$\theta=\frac{[\text{A}]}{K_d+[\text{A}]}.$$
<p>(This has the same form as Michaelis–Menten enzyme kinetics, for the same reason: one site, either free or bound.) This response is gradual: to go from 10% to 90% occupied, [A] must rise 81-fold.</p>
<p>Cells often need sharper switches. If $n$ factor molecules must bind together, helping each other (<b>cooperative binding</b>), the response becomes</p>
$$\theta=\frac{[\text{A}]^n}{K^n+[\text{A}]^n},$$
<p>the <b>Hill equation</b>. For $n=4$, going from 10% to 90% needs only a 3-fold rise in [A] (because $81^{1/4}=3$). Cooperativity turns a dimmer into a switch. That is how a smooth gradient of a signalling molecule across an embryo can produce sharp borders between body regions: cells on one side of a threshold switch a gene fully on, those on the other side leave it fully off.</p>
<!--fig-->

<h3>5. Master regulators and cell identity</h3>
<p>Some factors sit at the top of a cascade and switch on whole programmes. Adding <b>MyoD</b> to skin cells in culture turns many of them into muscle-like cells. <b>Pax6</b> is needed for eye development across animals; switched on in the wrong place in a fruit fly, it can produce extra eye tissue on legs or wings. Yamanaka's four factors (Oct4, Sox2, Klf4 and c-Myc) reset adult cells to an embryonic-like state, creating induced pluripotent stem cells (Nobel Prize 2012). These reprogrammed cells are now used to grow patient-specific neurons and heart cells for research.</p>

<h3>6. Wiring patterns: memory, stability and rhythm</h3>
<p>Genes control each other in networks, and a few wiring patterns recur again and again because they do useful jobs.</p>
<ul>
<li><b>Negative autoregulation</b>: a factor represses its own gene. If its level rises too high, it shuts itself down; if it falls, production resumes. This keeps levels steady despite noise, and it also speeds response: the gene can be transcribed strongly at first and brake itself as it nears its target.</li>
<li><b>Negative feedback with a delay</b> produces <b>oscillations</b>. In the circadian clock, the proteins PER and CRY build up, slowly enter the nucleus and shut off their own genes; then they are degraded and the genes turn back on. The delays make the cycle take about 24 hours.</li>
<li><b>Positive feedback</b>: a factor activates its own gene. Once its level passes a threshold, it keeps itself on even after the original signal disappears. This creates a <b>bistable switch</b>, with two stable states, on and off, and is how cells make lasting, all-or-none decisions such as committing to become muscle. Two factors that repress each other make the same kind of switch.</li>
<li><b>Feed-forward loops</b>: A activates B, and both are needed to activate C. A brief pulse of A fades before B builds up, so C ignores short noisy signals and responds only to sustained ones: a filter.</li>
</ul>
<!--fig-->

<h3>7. After transcription</h3>
<p><b>MicroRNAs</b>, short RNAs about 22 nucleotides long, pair with matching sequences in the 3′ untranslated region of target mRNAs and reduce their translation and stability; one microRNA can tune hundreds of targets. Translation itself can be controlled: when iron is scarce, a protein binds a hairpin in the mRNA for ferritin (an iron-storage protein) and blocks its translation, so the cell does not lock away iron it needs. Finally, protein activity is controlled by modifications such as phosphorylation and by targeted destruction.</p>

<h3>8. Noise</h3>
<p>Two genetically identical cells side by side, in identical conditions, often have very different amounts of a given protein. Gene expression is <b>noisy</b>, because the key events involve very few molecules: there are just two copies of most genes, and transcription often happens in random <b>bursts</b> as the promoter flicks between active and inactive states. Cells use negative feedback to suppress noise where precision matters, but sometimes exploit it: some bacteria use random switching so that a few cells in a population are always dormant, surviving antibiotics that kill their growing siblings. Single-cell RNA sequencing made this variation measurable on a large scale.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the lac operon as a logic gate</b><p>Predict the expression of the lac genes in <i>E. coli</i> for each combination of glucose and lactose.</p>
<p>Two controls act together. The repressor blocks transcription unless lactose (converted to allolactose) binds it and pulls it off. The activator CAP helps polymerase only when bound to cAMP, which is high when glucose is scarce. So: no lactose → off (repressor on). Lactose and glucose → low (repressor off, but no activation). Lactose, no glucose → high. The genes behave as "lactose AND NOT glucose", so the cell spends energy on lactose enzymes only when lactose is there and its preferred sugar is not.</p></div>

<div class="ex"><b>Example 2: how sharp is the switch?</b><p>A gene's activator binds with $K=10$ nM. What fold change in activator concentration takes occupancy from 10% to 90%, for $n=1$ and $n=2$?</p>
<p>Solve $\theta=\frac{x^n}{K^n+x^n}$ for $x$: $x=K\left(\frac{\theta}{1-\theta}\right)^{1/n}$. At 10%, $\frac\theta{1-\theta}=\frac19$; at 90%, 9. The ratio is $81^{1/n}$: 81-fold for $n=1$ (from 1.1 nM to 90 nM), 9-fold for $n=2$ (from 3.3 nM to 30 nM). Each extra cooperating molecule sharpens the response.</p></div>

<div class="ex"><b>Example 3: remembering a signal</b><p>A cell is briefly exposed to a hormone that activates factor X. Days later, the cell still behaves as if it had seen the hormone. What wiring could explain this?</p>
<p>Positive feedback: X activates its own gene. During the signal, X rises past the threshold at which it sustains its own production; when the hormone goes, X stays on. The cell has a one-bit memory. Chromatin changes laid down at the gene can make the memory still more durable, even through cell division (the subject of epigenetics).</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking different cells have different genes.</b> Almost all cells have the same genome; they differ in which genes they express.</p>
<p><b>Thinking a factor's motif identifies its target genes.</b> Short motifs occur tens of thousands of times by chance; real targets are picked out by combinations of factors, chromatin accessibility and enhancer location.</p>
<p><b>Assuming enhancers act on the nearest gene.</b> They often skip neighbours and loop to genes much farther away.</p>
<p><b>Treating gene expression as deterministic.</b> Identical cells vary, because small numbers of molecules make transcription bursty and random.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is transcription the main control point, rather than protein destruction?</li>
<li>Why does combinatorial control make gene regulation more specific?</li>
<li>Why does cooperative binding produce a sharper response than a single binding site?</li>
<li>Which wiring pattern gives oscillations, and which gives a lasting switch?</li>
<li>How can noise in gene expression help a bacterial population survive antibiotics?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>In the lac operon, predict expression with glucose present and lactose present.</p><details><summary>Show solution</summary><p>Low: the repressor is released, but low cAMP means CAP does not activate transcription.</p></details></div>
<div class="prob"><p>An enhancer variant 50 kb from a gene is associated with a disease. How might it act?</p><details><summary>Show solution</summary><p>It may alter a transcription factor binding site in the enhancer, changing how much (or in which tissue) the gene is expressed, through DNA looping to its promoter.</p></details></div>
<div class="prob"><p>What wiring pattern would you build to make a cell "remember" a brief signal?</p><details><summary>Show solution</summary><p>Positive feedback, such as a factor activating its own gene. This creates a bistable switch that stays on after the signal fades.</p></details></div>
<div class="prob"><p>How often would a specific 6-base-pair motif occur by chance in a 3 billion base pair genome, counting both strands?</p><details><summary>Show solution</summary><p>$\frac{6\times10^9}{4^6}=\frac{6\times10^9}{4096}\approx1.5$ million times.</p></details></div>
<div class="prob"><p>A single-site activator has $K_d=50$ nM. What fraction of the time is the site occupied at 150 nM?</p><details><summary>Show solution</summary><p>$\theta=\frac{150}{50+150}=0.75$.</p></details></div>
<div class="prob"><p>With Hill coefficient $n=4$ and $K=20$ nM, what is the occupancy at 10 nM and at 40 nM?</p><details><summary>Show solution</summary><p>At 10 nM: $\frac{10^4}{20^4+10^4}=\frac{1}{16+1}\approx6\%$. At 40 nM: $\frac{40^4}{20^4+40^4}=\frac{16}{17}\approx94\%$. A 4-fold change flips the switch.</p></details></div>
<div class="prob"><p>A factor represses its own gene, but the protein takes several hours to build up and enter the nucleus. What behaviour might you see?</p><details><summary>Show solution</summary><p>Oscillations: by the time the repressor acts, it has overshot; then it is degraded and the gene turns back on, and the cycle repeats, as in the circadian clock.</p></details></div>
<div class="prob"><p>A microRNA is deleted. What happens to its target proteins?</p><details><summary>Show solution</summary><p>Their mRNAs are translated more and degraded more slowly, so their levels rise, usually modestly (microRNAs typically fine-tune rather than switch off).</p></details></div>
</div>
''', ['d4-9', 'd4-10'])
