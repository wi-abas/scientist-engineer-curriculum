L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-15', 'Core', r'''
<p>When a liver cell divides, it makes two liver cells, not a neuron and a skin cell. Yet the DNA it passes on is the same DNA every cell in your body has. So the cell must also be passing on something else: a record of which genes are on and which are off. Or consider a calico cat, with patches of orange and black fur. Every cell has the same genes, yet in each patch a different colour gene is active, a choice made early in development and faithfully copied by every descendant cell. Heritable changes in gene activity that do not change the DNA sequence are called <b>epigenetic</b> ("on top of genetics"). This lesson explains the molecular marks that carry this memory, how they are copied when cells divide, and why they matter for development, cancer and ageing.</p>

<h2>Core ideas</h2>

<h3>1. Chromatin: DNA on spools</h3>
<p>In the nucleus, DNA is wrapped around protein spools. Each spool is a set of eight <b>histone</b> proteins (two each of four kinds: H2A, H2B, H3 and H4), and about 147 base pairs of DNA wind around it nearly twice, forming a <b>nucleosome</b>. Nucleosomes are spaced along the DNA like beads on a string and pack further into denser fibres. The DNA–protein complex is called <b>chromatin</b>. Loosely packed, active regions are <b>euchromatin</b>; tightly packed, silent ones are <b>heterochromatin</b>.</p>
<p>Packing matters because transcription factors and RNA polymerase need to reach the DNA. A promoter wrapped tightly on a nucleosome is hard to read; one in an open region is easy. So any mark that changes packing can switch genes on or off, without changing a single letter of the sequence.</p>

<h3>2. DNA methylation and how it is copied</h3>
<p>The best understood mark is a methyl group (–CH₃) attached to cytosine, mainly where C is followed by G (a <b>CpG</b> site). Enzymes called DNA methyltransferases (DNMTs) add it. Methylated promoters are usually silent: the methyl groups block some transcription factors and attract proteins that compact chromatin.</p>
<p>How does a pattern of methylation survive DNA replication? The answer lies in a neat piece of symmetry. The sequence CG read on one strand pairs with GC on the other, which read 5′→3′ is also CG. So a CpG site has a cytosine on each strand, and both are normally methylated. When DNA is copied, each new double helix has one old strand (methylated) and one new strand (not yet): the site is <b>hemimethylated</b>. A maintenance enzyme, DNMT1, recognises exactly this half-marked state and methylates the new strand to match. Sites that were unmethylated on both strands stay unmethylated. The pattern is copied just as base pairing copies the sequence. The copying is good but not perfect, roughly 95–99% per site per division, so neighbouring sites and other marks help reinforce it. Other enzymes, the TETs, remove methylation, making the mark reversible.</p>
<!--fig-->
<p>Methylation does several important jobs: it keeps the many copies of "jumping genes" (transposons) in the genome silent; it underlies <b>genomic imprinting</b>, in which some genes are expressed only from the copy inherited from one particular parent; and it helps keep one X chromosome switched off in female mammals.</p>

<h3>3. Histone marks: writers, readers and erasers</h3>
<p>The histones have flexible tails sticking out of the nucleosome, and enzymes attach small chemical groups to particular positions on them. The names encode which histone, which amino acid and which mark: H3K27ac means histone H3, lysine (K) number 27, acetylated.</p>
<ul>
<li><b>Acetylation</b> (such as H3K27ac) neutralises the positive charge of lysine. DNA is negatively charged, so this loosens the histone's grip and opens chromatin. Acetylation marks active promoters and enhancers.</li>
<li><b>Methylation</b> of lysines can mean on or off depending on position: H3K4me3 marks active promoters; H3K27me3 marks genes silenced by a protein complex called Polycomb, which keeps developmental genes off in the wrong tissues; H3K9me3 marks heterochromatin.</li>
</ul>
<p>Enzymes that add marks are called <b>writers</b>, those that remove them <b>erasers</b> (such as histone deacetylases, HDACs), and proteins that recognise marks and act on them <b>readers</b>. Many readers are attached to writers of the same mark: a protein that binds H3K27me3 also adds H3K27me3 to nearby nucleosomes. That is positive feedback, and it lets a mark spread along a region and maintain itself. After DNA replication, old histones carrying the mark are shared out between the two daughter strands, with new unmarked histones filling the gaps; the read-and-write enzymes then restore the mark on the new histones. As with gene networks, positive feedback makes a stable on or off state: a memory.</p>

<h3>4. Remodelling and the 3D genome</h3>
<p>Some protein machines use ATP to slide nucleosomes along DNA or evict them, exposing or hiding binding sites (the SWI/SNF family; mutations in its genes occur in about a fifth of human cancers). On a larger scale, the genome is folded into loops and domains (called TADs) whose boundaries are held by the proteins CTCF and cohesin. These domains keep enhancers in contact with the right genes and away from the wrong ones; deleting a boundary can let an enhancer switch on a neighbouring gene and cause a developmental disorder.</p>

<h3>5. X inactivation: epigenetics you can see</h3>
<p>Female mammals have two X chromosomes, males one. To balance the dose, early in female development each cell randomly silences one X. A long non-coding RNA called XIST coats the chosen X, recruits silencing marks, and the chromosome condenses into a compact body. The choice is then inherited by all descendant cells. A female is therefore a mosaic of patches, some using the maternal X, some the paternal one. In calico cats, an X-linked gene for orange versus black fur makes these patches visible.</p>

<h3>6. Development, reprogramming and Waddington's landscape</h3>
<p>The biologist Conrad Waddington pictured development as a ball rolling down a landscape of branching valleys. A fertilised egg starts at the top, able to become anything; as development proceeds, cells roll into deeper valleys (tissues and cell types) separated by ridges they cannot easily cross. Epigenetic marks deepen the valleys, locking in each cell's identity. Reprogramming a skin cell into a stem cell, as Yamanaka did with four transcription factors, means pushing the ball back up the hill, which requires erasing and resetting the marks; that is why it is slow and inefficient.</p>

<h3>7. Environment, disease and ageing</h3>
<p>Epigenetic marks can respond to the environment. In a classic mouse experiment, the diet of pregnant mice changed the methylation of a particular gene in their pups, shifting their coat colour and later weight. In cancer, the genome as a whole tends to lose methylation, while particular tumour-suppressor genes gain it at their promoters and are silenced. Several cancer drugs target epigenetic enzymes: DNMT inhibitors such as azacitidine, HDAC inhibitors, and inhibitors of the Polycomb writer EZH2.</p>
<p>Methylation at certain CpG sites changes steadily with age, so measuring a few hundred of them predicts a person's age within a few years: an <b>epigenetic clock</b>. People whose clock runs ahead of their real age tend to have higher health risks. Claims that experiences such as famine or stress are passed epigenetically to grandchildren are well supported in plants and worms but remain debated in humans, because most marks are erased and reset in eggs, sperm and the early embryo.</p>

<h3>8. Measuring epigenetic marks</h3>
<p>Ordinary sequencing reads a methylated C as plain C, so a chemical trick is needed. In <b>bisulfite sequencing</b>, DNA is treated with sodium bisulfite, which converts unmethylated C to uracil (read as T after copying) but leaves methylated C unchanged. Comparing the result with the reference sequence reveals which Cs were methylated. Newer long-read sequencing can detect methylation directly from the DNA signal. Histone marks are mapped by pulling down DNA bound to histones carrying a given mark with antibodies and sequencing it (ChIP-seq and similar methods), and open chromatin is mapped with ATAC-seq, which inserts sequencing tags only where DNA is accessible.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: reading bisulfite data</b><p>The reference reads ...ACGTTCGA... with two CpG sites. After bisulfite treatment and sequencing, a read shows ...ACGTTTGA.... Which site was methylated?</p>
<p>At the first CpG (ACG), the C still reads C, so it was protected: methylated. At the second (TCG), the C now reads T, so it was converted: unmethylated. Counting many reads gives the fraction of molecules methylated at each site.</p></div>

<div class="ex"><b>Example 2: how fast does a mark decay without help?</b><p>If DNMT1 restored methylation at a site with 97% accuracy per division, and nothing else reinforced it, what fraction of cells would still carry the mark after 50 divisions?</p>
<p>$0.97^{50}\approx0.22$. Only about a fifth. Real patterns are far more stable than this, which shows that feedback matters: methylation at neighbouring sites, histone marks and reader proteins re-recruit the enzymes, restoring sites that were missed. Stability comes from the network of marks, not from any single copying step.</p></div>
<!--fig-->

<div class="ex"><b>Example 3: a drug that opens chromatin</b><p>An HDAC inhibitor is added to cancer cells. What happens to histone acetylation, to chromatin and to silenced genes?</p>
<p>Deacetylases can no longer remove acetyl groups, while acetyl writers keep adding them, so acetylation rises. Chromatin opens and some silenced genes, including tumour suppressors, are switched back on. The effect is broad rather than gene-specific, which is why such drugs have many side effects.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking epigenetic changes alter the DNA sequence.</b> They do not. Methylation adds a chemical group to a base; the sequence of letters is unchanged.</p>
<p><b>Thinking methylation always means "off".</b> At promoters it usually silences; within gene bodies, methylation is often found on active genes.</p>
<p><b>Thinking every histone methylation is repressive.</b> H3K4me3 marks active promoters; H3K27me3 and H3K9me3 mark silenced regions. Position matters.</p>
<p><b>Overstating transgenerational inheritance in humans.</b> Most marks are reset in eggs, sperm and the early embryo; evidence for inheritance across generations in humans is limited.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does the symmetry of CpG sites allow methylation patterns to be copied?</li>
<li>How does acetylation of lysines loosen chromatin?</li>
<li>Why does a reader–writer pair make a histone mark self-sustaining?</li>
<li>Why are calico cats almost always female?</li>
<li>Why is reprogramming a differentiated cell into a stem cell slow and inefficient?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>After bisulfite treatment and sequencing, a CpG site reads "TG". Was the C methylated?</p><details><summary>Show solution</summary><p>No. Unmethylated C is converted to U and read as T. A methylated C would still read C.</p></details></div>
<div class="prob"><p>Why are calico cats almost always female?</p><details><summary>Show solution</summary><p>The orange/black fur gene is on the X chromosome. Random X inactivation in females creates patches; males have only one X (except rare XXY males).</p></details></div>
<div class="prob"><p>An HDAC inhibitor is added to cells. What is the predicted effect on chromatin and on silenced genes?</p><details><summary>Show solution</summary><p>Histone acetylation rises, chromatin opens, and some silenced genes are re-expressed.</p></details></div>
<div class="prob"><p>A cell lacks DNMT1. What happens to its DNA methylation over successive divisions?</p><details><summary>Show solution</summary><p>New strands are not methylated, so methylation is roughly halved each division (passive loss) and genes and transposons it silenced may switch on.</p></details></div>
<div class="prob"><p>What does H3K27me3 mean, and what does it usually indicate?</p><details><summary>Show solution</summary><p>Three methyl groups on lysine 27 of histone H3. It marks genes silenced by Polycomb proteins, often developmental genes kept off in a given tissue.</p></details></div>
<div class="prob"><p>A gene is expressed only from the copy inherited from the father. What phenomenon is this, and what happens if the father's copy carries a loss-of-function mutation?</p><details><summary>Show solution</summary><p>Genomic imprinting. The maternal copy is silenced epigenetically, so the child effectively has no working copy, even though one copy is intact.</p></details></div>
<div class="prob"><p>Identical twins are genetically the same, yet their methylation patterns diverge more with age. Suggest why.</p><details><summary>Show solution</summary><p>Copying of marks is imperfect, and twins experience different environments (diet, smoking, illness), so their marks drift apart over many divisions and years.</p></details></div>
<div class="prob"><p>Deleting a TAD boundary next to a gene causes it to be expressed in the wrong tissue. Explain.</p><details><summary>Show solution</summary><p>The boundary normally keeps an enhancer in a neighbouring domain away from the gene. Without it, the enhancer can loop to the gene and switch it on where that enhancer is active.</p></details></div>
</div>
''', ['d4-11'])
