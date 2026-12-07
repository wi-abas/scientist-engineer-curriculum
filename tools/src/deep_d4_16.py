L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-16', 'Core', r'''
<p>An onion has about five times as much DNA per cell as you do. Some amoebae have a hundred times more. A tiny roundworm has about as many protein-coding genes as a human. If DNA is the instruction manual, why does the length of the manual have so little to do with the complexity of the organism? The answer is that most of a genome is not instructions for proteins at all. This lesson looks at how a genome is physically organised into chromosomes, what its sequence actually contains, and how scientists label positions within it so that data from different studies can be compared.</p>

<h2>Core ideas</h2>

<h3>1. Chromosomes</h3>
<p>A <b>chromosome</b> is a single, very long DNA molecule with its packaging proteins. Humans have 23 pairs: 22 pairs of autosomes, numbered roughly by size, plus the sex chromosomes (XX in females, XY in males). Chromosome 1, the largest, holds about 248 million base pairs (Mb). Each chromosome has a <b>centromere</b>, a region where the machinery that separates chromosomes during cell division attaches, and <b>telomeres</b>, protective repeats at each end. When chromosomes condense for division, staining gives each a recognisable pattern of light and dark bands, and a picture of a cell's full set, a <b>karyotype</b>, can reveal missing, extra or rearranged chromosomes. Bacteria usually have a single circular chromosome, often with small extra circles called plasmids.</p>

<h3>2. Packing: a 10 000-fold squeeze</h3>
<p>Stretched out, the DNA of a human cell is about 2 m long, yet it fits in a nucleus about 6 µm across. The packing works in stages. Bare DNA is a 2 nm thread. Wrapped around histone spools, it becomes an 11 nm "beads on a string" fibre, about 6 times shorter. Nucleosomes pack and the fibre forms loops anchored to protein scaffolds, organised into domains. Each chromosome occupies its own region of the nucleus, a <b>chromosome territory</b>, rather than tangling with the others. For cell division, the chromosomes condense further, until each is a compact rod a few micrometres long. Chromosome 1's 248 Mb is about 8.4 cm of DNA; condensed for division to about 10 µm, it has been compacted roughly 8000-fold.</p>

<h3>3. What the human genome contains</h3>
<table><tr><th>Component</th><th>Share (approx.)</th></tr>
<tr><td>Protein-coding exons</td><td>about 1–2% (around 20 000 genes)</td></tr>
<tr><td>Introns</td><td>about 25%</td></tr>
<tr><td>Regulatory elements (promoters, enhancers)</td><td>a few percent (estimates vary)</td></tr>
<tr><td>Non-coding RNA genes</td><td>tens of thousands of genes, small share of sequence</td></tr>
<tr><td>Transposable elements (LINEs, SINEs such as Alu, LTR elements)</td><td>about 45%</td></tr>
<tr><td>Satellites, segmental duplications, other repeats</td><td>the remainder</td></tr></table>
<p>The biggest single component is <b>transposable elements</b>, or "jumping genes": sequences that can copy themselves and insert the copies elsewhere in the genome. The Alu element alone, about 300 bases long, is present in over a million copies, around 10% of our DNA. Most copies are now broken and can no longer move, but they record a long history of copying.</p>

<h3>4. Why genome size does not track complexity</h3>
<p>Why would a genome be filled with copies of jumping genes? Because they spread by copying themselves, whether or not that helps the organism, a little like a computer virus. A new insertion is usually harmless if it lands between genes, so selection against it is weak, especially in species with small populations, where drift is strong. Over millions of years, copies accumulate. Genomes also lose DNA through deletions, and the balance between gains and losses differs between lineages. So genome size mostly reflects the history of repeats, not the number of instructions. This puzzle, that genome size and complexity do not match, was called the <b>C-value paradox</b> (C is the DNA content per cell); the repeats solve it.</p>
<p>Gene number does not track complexity either. Humans have about 20 000 protein-coding genes, similar to the roundworm <i>C. elegans</i>. Our complexity comes more from how genes are used: more elaborate regulation, more alternative splicing, and more combinations of the same parts.</p>

<h3>5. Anatomy of a gene</h3>
<p>A typical protein-coding gene has a <b>promoter</b> where transcription starts; a <b>5′ untranslated region</b> (UTR) before the start codon; <b>exons</b> separated by <b>introns</b>; a <b>3′ UTR</b> after the stop codon; and a signal for adding the poly(A) tail. Enhancers controlling it may sit far away. Genes can lie on either strand, and occasionally overlap. Many genes belong to <b>families</b> that arose when a gene was duplicated and the copies then diverged to take on different roles, like the globin genes for fetal and adult haemoglobin. Duplicated copies that acquired disabling mutations and no longer work are <b>pseudogenes</b>.</p>

<h3>6. Reference genomes and coordinates</h3>
<p>To compare data, scientists describe positions relative to a <b>reference genome</b>, a representative sequence for the species. A position is written as chromosome and base number, such as chr7:117,559,590 (in the CFTR gene). The main human reference is GRCh38; in 2022 the Telomere-to-Telomere consortium published the first truly complete human sequence (T2T-CHM13), filling the last gaps in repeats and centromeres. Because no single person represents everyone, <b>pangenome</b> references combine many individuals' genomes. <b>Annotations</b> (from databases such as Ensembl, GENCODE and RefSeq) mark where genes, exons and other features are.</p>
<p>Coordinates depend on the reference version: the same base can have different numbers in GRCh37 and GRCh38, because gaps were filled and errors fixed between versions. Converting between them is called "lifting over". Mixing up assemblies is a common, silent source of errors in genomic analysis.</p>

<h3>7. The mitochondrial genome</h3>
<p>Mitochondria have their own small circular genome of 16 569 base pairs with 37 genes: 13 for proteins of the electron transport chain, plus 22 tRNAs and 2 rRNAs to make them. Each cell holds hundreds to thousands of copies, and it is inherited only from the mother.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: how much of the genome codes for protein?</b><p>The haploid human genome is about 3.1 billion base pairs, and about 1.5% codes for protein. How many bases is that, and how long is an average coding sequence per gene?</p>
<p>$3.1\times10^9\times0.015\approx46$ Mb. Divided among 20 000 genes: about 2300 bases per gene, coding about 770 amino acids on average. Yet an average gene spans tens of thousands of bases, because of introns.</p></div>

<div class="ex"><b>Example 2: reads from repeats</b><p>A sequencing machine produces 150-base reads. A read falls entirely inside an Alu element. Why is it hard to place, and what helps?</p>
<p>Alu copies are similar to one another, so the read matches hundreds or thousands of locations about equally well, and the software cannot tell which copy it came from. Longer reads (thousands of bases) can span the repeat into unique sequence on either side, anchoring it. This is why the complete T2T genome needed long-read technology.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Assuming more DNA means a more complex organism.</b> Genome size mostly reflects repeats, not genes.</p>
<p><b>Calling all non-coding DNA "junk".</b> Much of it is repeats with no known role, but regulatory elements, non-coding RNA genes, centromeres and telomeres are essential.</p>
<p><b>Mixing coordinates from different reference versions.</b> Always check whether data use GRCh37, GRCh38 or T2T, and lift over if needed.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why can jumping genes accumulate in a genome even if they do the organism no good?</li>
<li>Why do humans and roundworms have similar numbers of protein-coding genes despite very different complexity?</li>
<li>Why do sequencing reads from repetitive regions cause trouble?</li>
<li>Why does the same variant have different coordinates in GRCh37 and GRCh38?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>If the haploid genome is 3.1 Gb and protein-coding sequence is 1.5%, how many bases code for protein?</p><details><summary>Show solution</summary><p>About 46 Mb.</p></details></div>
<div class="prob"><p>Why do reads from repetitive regions cause problems in sequencing analysis?</p><details><summary>Show solution</summary><p>Short reads from repeats map equally well to many places, so where they came from is ambiguous; long reads or careful filtering are needed.</p></details></div>
<div class="prob"><p>A variant is reported at a position on GRCh37, but your annotation uses GRCh38. What must you do?</p><details><summary>Show solution</summary><p>Convert (lift over) the coordinates to GRCh38, using a tool such as CrossMap or UCSC liftOver; positions differ between assemblies.</p></details></div>
<div class="prob"><p>Chromosome 21 holds about 46 Mb. How long is its DNA when stretched out?</p><details><summary>Show solution</summary><p>$46\times10^6\times0.34$ nm $\approx1.6\times10^7$ nm $=1.6$ cm.</p></details></div>
<div class="prob"><p>Alu elements are about 300 bp long and present in about 1.1 million copies. What fraction of the 3.1 Gb genome is Alu?</p><details><summary>Show solution</summary><p>$\frac{300\times1.1\times10^6}{3.1\times10^9}\approx0.11$, about 11%.</p></details></div>
<div class="prob"><p>Wrapping DNA around nucleosomes shortens it about 6-fold. How long would a cell's 2 m of DNA be at this first level of packing alone?</p><details><summary>Show solution</summary><p>About 33 cm: still far too long for a 6 µm nucleus, so much further packing is needed.</p></details></div>
<div class="prob"><p>A gene family has five similar members, one of which carries an early stop codon in every species examined. What is that member likely to be?</p><details><summary>Show solution</summary><p>A pseudogene: a duplicated copy that lost its function and is no longer under selection to stay intact.</p></details></div>
<div class="prob"><p>Which kind of mutation would a karyotype detect: a single-letter change, a 10-base deletion, or a swap of large segments between two chromosomes?</p><details><summary>Show solution</summary><p>The swap (a translocation). A karyotype resolves only changes of millions of bases; small changes need sequencing.</p></details></div>
</div>
''', ['d4-15', 'd4-8'])
