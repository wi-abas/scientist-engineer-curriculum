L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-9', 'Foundation', r'''
<p>A neuron in your brain and a cell in your liver carry exactly the same DNA, letter for letter. Yet one fires electrical signals and the other stores sugar and breaks down drugs. The difference is not which genes they <em>have</em> but which genes they <em>use</em>. Using a gene starts with copying it into a related molecule, RNA, in a process called <b>transcription</b>. Each cell copies a different selection of its 20 000 genes, at different rates, and that choice makes it what it is. This lesson shows how a gene is copied, why the copy is made of RNA rather than DNA, how cells decide which genes to copy, and how a simple equation predicts how quickly a cell can change its mind.</p>

<h2>Core ideas</h2>

<h3>1. RNA: a disposable copy</h3>
<p>RNA (ribonucleic acid) is built like DNA, a chain of nucleotides, with three differences. Its sugar is ribose, which carries an extra –OH group at the 2′ carbon. It uses the base uracil (U) instead of thymine (T); U pairs with A just as T does. And it is usually single-stranded, so it folds back on itself, pairing with its own bases to form hairpins and loops, and complex 3D shapes.</p>
<p>That extra –OH matters. It sits right next to the backbone and can attack the neighbouring phosphate, cutting the chain, so RNA breaks down far faster than DNA. For an archive that must last a lifetime, that would be a disaster. For a working copy, it is useful: messages that disappear on their own let a cell stop making a protein soon after it stops copying the gene. DNA is the master plan locked in the office; RNA is the photocopy sent to the factory floor and thrown away afterwards.</p>

<h3>2. The many jobs of RNA</h3>
<ul>
<li><b>Messenger RNA (mRNA)</b> carries a gene's protein-coding sequence to the ribosomes.</li>
<li><b>Ribosomal RNA (rRNA)</b> forms the core of the ribosome and actually catalyses the joining of amino acids: an RNA enzyme, or <b>ribozyme</b>.</li>
<li><b>Transfer RNA (tRNA)</b> acts as an adaptor, carrying amino acids to the ribosome.</li>
<li><b>Regulatory RNAs</b>: microRNAs and siRNAs pair with mRNAs and silence them; long non-coding RNAs help shape chromatin (XIST, for example, coats and shuts down one X chromosome in female cells).</li>
<li><b>snRNAs</b> carry out splicing (see idea 6), and other small RNAs guide chemical modifications.</li>
</ul>
<p>Because RNA can both carry information (like DNA) and catalyse reactions (like proteins), many biologists think early life used RNA for both jobs, before DNA and proteins took over: the "RNA world" hypothesis.</p>

<h3>3. How transcription works</h3>
<p>The enzyme <b>RNA polymerase</b> binds DNA at a <b>promoter</b>, a sequence just upstream of a gene that marks where to start and which direction to go. It unwinds a short stretch of about 14 base pairs and reads one strand, the <b>template strand</b>, building RNA that pairs with it. Like DNA polymerase, it adds nucleotides only to the 3′ end, so RNA grows 5′→3′. The resulting RNA therefore has the same sequence as the other DNA strand, called the <b>coding strand</b>, with U in place of T.</p>
<p>Unlike DNA polymerase, RNA polymerase needs no primer: it can start a chain from scratch. It is also less careful, making about one error per $10^4$–$10^5$ nucleotides, 10 000 times worse than DNA replication. That is acceptable for the same reason RNA can be unstable: an error in one copy affects only a few protein molecules, and the next copy will probably be fine. An error in DNA is permanent and inherited. Transcription proceeds in three stages: <b>initiation</b> (binding and opening the promoter), <b>elongation</b> (about 20–80 nucleotides per second) and <b>termination</b> (release at a stop signal).</p>

<h3>4. Bacteria: promoters and switches</h3>
<p>Bacteria have a single RNA polymerase. A detachable subunit called the <b>sigma factor</b> recognises promoters by two short sequences, centred about 10 and 35 bases upstream of the start (the "−10 box", ideally TATAAT, and the "−35 box"). The closer a promoter is to these ideal sequences, the more tightly polymerase binds and the more often the gene is transcribed: promoter strength is written into the DNA.</p>
<p>Regulators switch genes on and off. The classic example is the <b>lac operon</b> of <i>E. coli</i>, a set of genes for using the sugar lactose. A <b>repressor</b> protein sits on the DNA beside the promoter, blocking polymerase. When lactose is present, a form of it binds the repressor, changing its shape so it falls off: the genes turn on. A second protein activates the genes only when glucose, the preferred sugar, is scarce. So the genes are used only when lactose is present <em>and</em> glucose is absent: a logic gate made of proteins. In bacteria, ribosomes start translating mRNA while it is still being transcribed, since there is no nucleus to separate the two.</p>

<h3>5. Eukaryotes: more polymerases, more control</h3>
<p>Eukaryotes have three main RNA polymerases with separate jobs: <b>Pol I</b> makes most rRNA, <b>Pol II</b> makes mRNA and many regulatory RNAs, and <b>Pol III</b> makes tRNA and some small RNAs. Pol II cannot find promoters by itself. A set of <b>general transcription factors</b> assembles first; one of them, TFIID, binds a sequence called the TATA box in many promoters, and then recruits the polymerase.</p>
<p>The decision of <em>how much</em> to transcribe is made by <b>specific transcription factors</b>: proteins that recognise short DNA sequences called <b>enhancers</b>, which can lie thousands or even a million bases away from the gene. The DNA loops so that enhancer-bound factors touch the promoter, passing their signal through a large bridging complex called Mediator. A gene may have many enhancers, each active in a different tissue or condition, so its activity reflects a combination of signals. On top of this, DNA wrapped tightly in chromatin is hard for factors to reach; loosening it is part of turning a gene on.</p>

<h3>6. Processing the message</h3>
<p>In eukaryotes, the first RNA copy (the pre-mRNA) is processed in the nucleus before it is used.</p>
<ol>
<li><b>5′ cap:</b> a modified G nucleotide added to the front end, which protects it from degradation and helps ribosomes find it.</li>
<li><b>Splicing:</b> most human genes are interrupted by non-coding stretches called <b>introns</b>, between the coding pieces called <b>exons</b>. A large RNA–protein machine, the <b>spliceosome</b>, cuts out the introns and joins the exons. Introns are often far longer than the exons: a typical human gene is about 90% intron.</li>
<li><b>3′ poly(A) tail:</b> about 200 A nucleotides added to the end, which protects the message and helps export and translation.</li>
</ol>
<p>Splicing has a payoff. Different cells can include or skip particular exons, making several different mRNAs, and so several proteins, from one gene: <b>alternative splicing</b>. Most human genes are spliced in more than one way, which helps explain how about 20 000 genes make a far larger variety of proteins. Errors in splicing cause disease; in spinal muscular atrophy, a drug called nusinersen, a short synthetic RNA-like molecule, corrects the splicing of a backup gene.</p>
<!--fig-->

<h3>7. How fast can a cell change? Production and decay</h3>
<p>The amount of an mRNA in a cell is set by a balance between making and breaking. Suppose it is made at a constant rate $k$ (molecules per minute) and each molecule is destroyed with probability $\delta$ per minute. Then the number $m$ changes as</p>
$$\frac{dm}{dt}=k-\delta m.$$
<p>At steady state, $\frac{dm}{dt}=0$, so $m=\frac{k}{\delta}$. The decay rate relates to the half-life $t_{1/2}$ by $\delta=\frac{\ln2}{t_{1/2}}$.</p>
<p>Now switch the gene off ($k=0$): $m$ falls by half every half-life. Switch it on from zero: $m=\frac k\delta(1-e^{-\delta t})$, reaching half its final level after one half-life and 97% after five. The striking point is that <em>the speed of response depends only on the half-life</em>, not on how fast the gene is transcribed. That is why mRNAs for signals that must be switched quickly (for example inflammatory messengers) are unstable, with half-lives of minutes, while those for steady "housekeeping" proteins may last many hours.</p>
<!--fig-->

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: from template to mRNA</b><p>The template strand of a short gene reads 3′-TACGGATTC-5′. Write the mRNA.</p>
<p>The mRNA pairs with the template and runs antiparallel to it, so it is written 5′→3′ under the template's 3′→5′. Pair each base, using U for A: T→A, A→U, C→G, G→C, G→C, A→U, T→A, T→A, C→G. mRNA: 5′-AUGCCUAAG-3′. It matches the coding strand, 5′-ATGCCTAAG-3′, with U for T. It begins with AUG, the usual start signal for translation.</p></div>

<div class="ex"><b>Example 2: steady state and switching off</b><p>A gene is transcribed at 10 mRNA per minute, and the mRNA half-life is 30 minutes. How many mRNA molecules are there at steady state? If transcription stops, how many remain after 2 hours?</p>
<p>$\delta=\frac{0.693}{30}=0.0231$ per minute. Steady state $m=\frac{10}{0.0231}\approx430$. Two hours is four half-lives, so $430\times(\frac12)^4\approx27$ remain. If the cell needed this protein gone within 10 minutes, a 30-minute half-life would be far too slow; it would need a less stable mRNA (and protein).</p></div>

<div class="ex"><b>Example 3: counting splice variants</b><p>A gene has 6 exons. Exons 1 and 6 are always included; exons 2, 3 and 4 can each be included or skipped; exon 5 is either 5a or 5b (exactly one). How many different mRNAs are possible?</p>
<p>Each optional exon doubles the count: $2^3=8$. The choice of 5a or 5b doubles it again: 16 possible mRNAs from one gene. Real genes can be far more extreme: one fruit fly gene, <i>Dscam</i>, can in principle produce over 38 000 variants.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Mixing up template and coding strands.</b> The polymerase reads the template strand; the mRNA matches the coding strand (with U for T).</p>
<p><b>Thinking RNA polymerase needs a primer.</b> It starts chains from scratch; only DNA polymerase needs a primer.</p>
<p><b>Thinking higher transcription means faster response.</b> The time to reach a new level is set by the mRNA's half-life; transcription rate only sets how high the level ends up.</p>
<p><b>Thinking introns are useless junk.</b> They carry regulatory sequences, enable alternative splicing, and some contain genes for small RNAs.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is RNA's instability an advantage for a messenger molecule?</li>
<li>Why can a cell tolerate a transcription error rate thousands of times higher than its DNA replication error rate?</li>
<li>In the lac operon, what happens to the genes if lactose and glucose are both present?</li>
<li>How can an enhancer a hundred thousand bases away affect a promoter?</li>
<li>Two mRNAs are made at the same rate; one has a 5-minute half-life and the other 5 hours. Which is more abundant, and which responds faster to a change?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Template strand 3′-TACGGATTC-5′. What is the mRNA?</p><details><summary>Show solution</summary><p>5′-AUGCCUAAG-3′.</p></details></div>
<div class="prob"><p>A gene has 4 exons; exons 2 and 3 can each be included or skipped. How many mRNA isoforms are possible, with exons 1 and 4 always included?</p><details><summary>Show solution</summary><p>$2\times2=4$.</p></details></div>
<div class="prob"><p>Why can't you directly express a human gene from genomic DNA in bacteria?</p><details><summary>Show solution</summary><p>Bacteria cannot splice out introns. Use cDNA instead: DNA made by reverse transcription of the mature, already spliced mRNA.</p></details></div>
<div class="prob"><p>The coding strand of a gene reads 5′-ATGGCATTT-3′. What is the mRNA?</p><details><summary>Show solution</summary><p>Same as the coding strand with U for T: 5′-AUGGCAUUU-3′.</p></details></div>
<div class="prob"><p>An mRNA has a half-life of 2 hours. Transcription is switched on from zero. How long until it reaches about 94% of its steady-state level?</p><details><summary>Show solution</summary><p>$1-(\frac12)^n=0.94$ gives $(\frac12)^n\approx0.06$, so $n=4$ half-lives: 8 hours.</p></details></div>
<div class="prob"><p>A mutation changes a promoter's −10 box from TATAAT to TATGAT. What do you expect?</p><details><summary>Show solution</summary><p>The promoter moves away from the ideal sequence, so sigma factor binds less well and the gene is transcribed less often.</p></details></div>
<div class="prob"><p>A cell doubles a gene's transcription rate. How does the steady-state mRNA level change, and does the time to reach it change?</p><details><summary>Show solution</summary><p>Steady state $\frac k\delta$ doubles. The time to approach it is set by $\delta$ (the half-life), so it is unchanged.</p></details></div>
<div class="prob"><p>In the lac operon, a mutant repressor cannot bind lactose. What happens to the genes when lactose is added?</p><details><summary>Show solution</summary><p>The repressor stays on the DNA, so the genes stay off: the cell cannot use lactose.</p></details></div>
</div>
''', ['d4-8'])
