L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d8-5', 'Core', r'''
<p>Imagine shredding a hundred copies of a long book into confetti, each scrap holding about 150 letters, then trying to rebuild the book from the scraps alone, with no copy to compare against. Where two scraps share a run of text, they probably overlapped in the original, so you can chain them. That works until you hit a passage the author repeated word for word in several chapters: every scrap from that passage fits in several places, and you cannot tell which chapter comes next. This is exactly the problem of <b>genome assembly</b>, and repeated passages are exactly what makes it hard. This lesson works out how much sequencing you need, how assemblers chain fragments using two different graph ideas, why repeats break them, how to judge the result, and how the finished sequence is then labelled with genes (<b>annotation</b>).</p>

<h2>Core ideas</h2>

<h3>1. Reads, coverage and the chance of gaps</h3>
<p>A sequencing machine cannot read a chromosome end to end. It reads short pieces called <b>reads</b>: Illumina reads are about 150 letters and very accurate; PacBio HiFi reads are 15,000–25,000 letters at better than 99.9% accuracy; Oxford Nanopore reads can exceed a million letters. Reads come from random positions, so to see every position you must sample the genome many times over.</p>
<p><b>Coverage</b> (or depth) $c$ is the average number of reads covering a position: $c=NL/G$ for $N$ reads of length $L$ on a genome of $G$ letters. Six hundred million 150-letter reads on a 3-billion-letter genome give $c=9\times10^{10}/3\times10^9=30$.</p>
<p>How much of the genome is still missed? Pick one position. Each read covers it with a small probability $L/G$, and there are $N$ independent reads, so the number covering it is approximately Poisson with mean $c$ (the Poisson distribution describes counts of many rare independent events). The chance that zero reads cover it is $e^{-c}$. At $c=1$ that is 37% of the genome missed; at $c=5$, 0.7%; at $c=10$, 0.005%, which is still about 136,000 letters of a human genome. This calculation (due to Lander and Waterman) is why projects aim for 30× or more: real coverage is lumpier than Poisson, because some regions (very GC-rich ones, for instance) are sequenced less efficiently.</p>
<!--fig-->

<h3>2. Assembly as overlaps: the overlap graph</h3>
<p>Consider three reads: ATGGCGT, GCGTGCA, TGCAATG. The end of the first (GCGT) matches the start of the second, and the end of the second (TGCA) matches the start of the third. Chaining them by their overlaps gives ATGGCGTGCAATG.</p>
<p>Generalise: make each read a node in a graph and draw an arrow from read $a$ to read $b$ when a suffix of $a$ matches a prefix of $b$. The genome is a path visiting every read: the <b>overlap–layout–consensus</b> approach. (1) <b>Overlap:</b> find all good overlaps, allowing a few errors. (2) <b>Layout:</b> simplify the graph and pick the path. (3) <b>Consensus:</b> where many reads cover the same position, take a vote, which removes most individual read errors. This suits long reads, where there are fewer reads to compare and each overlap is long and unambiguous. Assemblers such as Canu and hifiasm work this way.</p>

<h3>3. Assembly as k-mers: the de Bruijn graph</h3>
<p>With billions of short reads, comparing every pair for overlaps is too slow. A different trick avoids pairwise comparison. Chop every read into overlapping <b>k-mers</b> (substrings of length $k$). Make a graph whose nodes are $(k-1)$-mers, and draw one edge for each k-mer, from its first $k-1$ letters to its last $k-1$ letters. This is a <b>de Bruijn graph</b>.</p>
<p>Work it through with a tiny genome, TAATGCCATGGG, and $k=3$. Its 3-mers are TAA, AAT, ATG, TGC, GCC, CCA, CAT, ATG, TGG, GGG. Each gives an edge: TA→AA, AA→AT, AT→TG, TG→GC, GC→CC, CC→CA, CA→AT, AT→TG (again), TG→GG, GG→GG. Notice that ATG appeared twice, so the node AT has two outgoing edges and TG is entered twice: the graph has folded the repeat onto itself.</p>
<p>The genome corresponds to a walk that uses every edge exactly once, an <b>Eulerian path</b>. Start at TA (it has an outgoing edge but no incoming one) and walk: TA, AA, AT, TG, then at TG choose GC (if we chose GG first we would be stuck in the GG loop with edges unused), GC, CC, CA, AT, TG, GG, GG. Spelling the path gives TAATGCCATGGG. Finding an Eulerian path is fast, in time proportional to the number of edges, which is why de Bruijn assemblers (SPAdes, MEGAHIT) can process billions of short reads. Counting each k-mer once also merges the many copies coming from overlapping reads automatically.</p>
<!--fig-->

<h3>4. Why repeats break assemblies</h3>
<p>Suppose a genome reads A R B R C R D, where A to D are unique stretches and R is a repeat longer than any read. Every read lies inside R, or links one unique piece to R. The assembler learns that A leads into R, that R leads out to B, C or D, and that B and C each lead back into R. But A R B R C R D and A R C R B R D use exactly the same junctions: no read spans a whole copy of R plus its neighbours, so nothing tells the two orders apart. The assembler has two honest choices: stop at the repeat (the assembly breaks into pieces), or guess. Worse, it may <b>collapse</b> the copies of R into one, shortening the genome.</p>
<!--fig-->
<p>The cure follows from the diagnosis: reads longer than the repeat. A read covering the end of A, all of R and the start of B settles the question. That is why long reads changed the field: the first truly complete human genome, telomere to telomere (T2T), was finished in 2022, filling the repeat-rich centromeres that short reads could never resolve. Two more complications: sequencing errors create false k-mers that form short dead-end branches ("tips") and bubbles in the graph; and a diploid organism carries two slightly different copies of each chromosome, which also create bubbles. Modern long-read assemblers keep both copies separate, producing <b>haplotype-resolved</b> assemblies.</p>

<h3>5. Contigs, scaffolds and how to judge an assembly</h3>
<p>An assembler outputs <b>contigs</b>: stretches it could reconstruct without a break. <b>Scaffolding</b> then orders and orients contigs using longer-range information, such as Hi-C (which records which parts of the genome touch in the nucleus, and nearby sequence touches most), optical maps or long reads, leaving gaps of estimated size.</p>
<p>How good is the result? Total length should be close to the expected genome size. Contiguity is summarised by <b>N50</b>: sort contigs from longest to shortest and add their lengths until you pass half the total; the contig length at which you cross is N50. For contigs of 50, 30, 10, 5 and 5 kb (100 kb in all), the first contig alone reaches 50 kb, half the total, so N50 = 50 kb. N50 rewards long contigs, but it can be gamed by wrongly joining pieces, so correctness is checked too. <b>BUSCO</b> searches for genes that almost every species in the lineage has in exactly one copy; finding 98% of them, single-copy, signals a complete assembly, while many duplicated ones suggest uncollapsed haplotypes. Base accuracy is reported as a quality value (QV 40 means one error per 10,000 bases), and contamination screens look for sequence from other organisms.</p>

<h3>6. Annotation: from letters to genes</h3>
<p>A sequence with no labels is of little use. Annotation proceeds in layers, each fixing a problem for the next.</p>
<ol><li><b>Mask repeats.</b> Up to half of a mammalian genome is transposons and other repeats. They contain fragments of genes for their own copying machinery and would otherwise be mistaken for real host genes, so tools such as RepeatMasker mark them first.</li>
<li><b>Predict genes.</b> Combine evidence: RNA-seq and long-read transcripts show which regions are actually transcribed and where introns are spliced out; proteins from related species aligned to the genome mark coding regions; and statistical gene models (hidden Markov models that learn the typical lengths and signals of exons, introns and splice sites, as in AUGUSTUS and BRAKER) fill the gaps. Bacteria are simpler, with few introns: Prokka and Bakta find long open reading frames.</li>
<li><b>Assign functions</b> by homology: search each predicted protein against curated databases (BLAST or DIAMOND against UniProt), find domains (InterPro), and attach Gene Ontology terms and pathways.</li>
<li><b>Add non-coding features:</b> transfer RNAs, ribosomal RNAs, other non-coding RNAs, and regulatory elements.</li></ol>
<p>Function is mostly transferred from a few experimentally studied genes to their relatives, so errors propagate: one wrong label can be copied into thousands of genomes. Treat labels such as "putative" or "hypothetical" with care.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: planning coverage</b>
<p>A 5-megabase bacterial genome is sequenced with 150-letter reads. How many reads give 50× coverage? $N=cG/L=50\times5\times10^6/150\approx1.7$ million. Expected letters left uncovered: $5\times10^6\times e^{-50}$, effectively zero; in practice any gaps come from biases, not chance.</p></div>
<div class="ex"><b>Example 2: N50</b>
<p>Contigs of 40, 25, 15, 10, 5 and 5 kb total 100 kb. Running sums: 40, then 65, which passes 50. So N50 = 25 kb. Merging the 40 and 25 kb contigs (if a long read showed they join) would give a 65 kb contig and N50 = 65 kb.</p></div>
<div class="ex"><b>Example 3: reading a de Bruijn branch</b>
<p>In a graph built with $k=31$, a node has two outgoing edges, one supported by 30 reads and one by a single read. The single-read branch is almost certainly a sequencing error, which produces a short dead end; assemblers prune such low-coverage tips. If both branches had about 15 reads, it would more likely be a heterozygous site (the two parental copies differ) or a repeat.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Judging an assembly by N50 alone.</b> Mis-joins raise N50; check completeness (BUSCO), total size and accuracy too.</li>
<li><b>Assuming coverage is uniform.</b> The $e^{-c}$ formula is a best case; GC-extreme and repetitive regions are under-covered.</li>
<li><b>Forgetting to mask repeats before gene prediction.</b> Transposon genes get annotated as host genes.</li>
<li><b>Trusting transferred annotations as facts.</b> Most functional labels are inferred by similarity, and errors propagate.</li>
<li><b>Ignoring heterozygosity.</b> Two haplotypes can inflate assembly size if both copies are kept as separate contigs by accident.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the uncovered fraction $e^{-c}$?</li>
<li>In a de Bruijn graph, what are the nodes and what are the edges?</li>
<li>Why does a repeat longer than every read make the order of the genome ambiguous?</li>
<li>What does N50 measure, and what can it hide?</li>
<li>Why are repeats masked before genes are predicted?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Contigs of length 50, 30, 10, 5 and 5 kb (total 100 kb). N50?</p><details><summary>Show solution</summary><p>Sorted, the first contig (50 kb) already reaches half of 100 kb, so N50 = 50 kb.</p></details></div>
<div class="prob"><p>A 3 Gb genome is sequenced with 600 million reads of 150 bp. Average depth?</p><details><summary>Show solution</summary><p>$9\times10^{10}/3\times10^9=30\times$.</p></details></div>
<div class="prob"><p>At 3× coverage, what fraction of the genome is expected to be uncovered?</p><details><summary>Show solution</summary><p>$e^{-3}\approx0.05$, about 5%.</p></details></div>
<div class="prob"><p>List the edges of the de Bruijn graph (k = 3) for the sequence ACGTCG.</p><details><summary>Show solution</summary><p>3-mers ACG, CGT, GTC, TCG give edges AC→CG, CG→GT, GT→TC, TC→CG.</p></details></div>
<div class="prob"><p>Why do long reads produce far more contiguous assemblies than short reads?</p><details><summary>Show solution</summary><p>They span most repeats along with unique flanking sequence, so the assembler can tell which copy of the repeat leads where.</p></details></div>
<div class="prob"><p>BUSCO reports 97% complete but 20% duplicated for a diploid plant assembly. What might have gone wrong?</p><details><summary>Show solution</summary><p>The two haplotypes were not merged: divergent regions were assembled twice, so single-copy genes appear twice. Purge duplicates or build a haplotype-resolved assembly.</p></details></div>
<div class="prob"><p>An assembly is 3.6 Gb for a species whose genome is estimated at 3.0 Gb. Two possible causes?</p><details><summary>Show solution</summary><p>Retained duplicate haplotypes, or contamination from another organism (or a wrong size estimate). Check BUSCO duplication and screen for foreign sequence.</p></details></div>
<div class="prob"><p>A predicted gene's only annotation is "putative transporter, inferred from similarity". How should you treat it?</p><details><summary>Show solution</summary><p>As a hypothesis: check the alignment quality and coverage, domain content and whether the source annotation was experimentally supported before relying on it.</p></details></div>
</div>
''', ['d8-4', 'd1-30'])
