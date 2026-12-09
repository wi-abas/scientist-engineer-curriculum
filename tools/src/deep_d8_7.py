import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = html.escape('''# Salmon: index the transcript sequences, then quantify one paired-end sample
salmon index -t transcripts.fa -i salmon_idx
salmon quant -i salmon_idx -l A -1 S1_R1.fq.gz -2 S1_R2.fq.gz -o quant/S1 --validateMappings
# in R: tximport sums transcript estimates to gene-level counts for DESeq2''')

add('d8-7', 'Core', r'''
<p>A liver cell and a brain cell carry the same genome, yet one makes albumin by the bucketful and the other makes neurotransmitter receptors. The difference lies in which genes are switched on, and how strongly: which messenger RNAs (mRNAs) are being made. RNA sequencing (<b>RNA-seq</b>) measures all of them at once by turning the cell's RNA into DNA fragments, reading tens of millions of them and counting which gene each came from. It sounds like simple counting, but a puzzle appears at once. Gene A has 1,000 reads and gene B has 2,000. Is B more active? Not necessarily: B might just be a longer molecule, which breaks into more fragments. Or this sample might simply have been sequenced twice as deeply. This lesson builds RNA-seq from the experiment upwards and works out each correction from small numbers: lengths, depth, reads that fit several transcripts, and why replicates beat depth.</p>

<h2>Core ideas</h2>

<h3>1. From RNA to reads</h3>
<p>The steps of the experiment explain the shape of the data. RNA is extracted from cells. Most of it (around 80%) is ribosomal RNA, which is not what we want, so mRNA is either selected by its poly-A tail (a run of A letters added to the end of most mRNAs) or the ribosomal RNA is removed. Removal is needed for degraded samples and for RNAs without tails. The RNA is broken into fragments a few hundred letters long, copied into DNA by reverse transcriptase (sequencers read DNA, not RNA), tagged with short adapter sequences, amplified by PCR and sequenced, typically 20–50 million reads per sample for gene-level work. "Stranded" protocols record which DNA strand the RNA came from, which matters where genes overlap on opposite strands. Integrity is checked first: RNA degrades quickly, and an integrity score (RIN) of at least 7 out of 10 is a common requirement.</p>
<p>The key consequence is this: each mRNA molecule is cut into many fragments, and a longer molecule yields more of them. A read count is therefore proportional to (number of molecules) × (length), scaled by how deeply the sample was sequenced.</p>

<h3>2. Turning reads into counts</h3>
<p>Each read must be assigned to the gene or transcript it came from. Two routes exist.</p>
<ul><li><b>Align to the genome</b> with a splice-aware aligner (STAR, HISAT2). Because introns were removed from mRNA, a read may start in one exon and finish in the next, thousands of letters away in the genome; these aligners allow such split alignments. A tool such as featureCounts then counts reads overlapping each gene.</li>
<li><b>Pseudo-align to the transcriptome</b> (Salmon, kallisto). Instead of computing exact alignments, ask only which transcripts are compatible with each read, by matching its k-mers against an index of all transcript sequences. This is much faster and handles ambiguous reads with a statistical model (section 4).</li></ul>
<p>Quality control brackets these steps: before (read quality, adapter content: FastQC, MultiQC) and after (fraction of reads mapped, ribosomal RNA fraction, whether reads cover genes evenly from end to end or pile up at one end, a sign of degradation).</p>

<h3>3. Correcting for length and depth: TPM, built step by step</h3>
<p>Take one sample with three genes:</p>
<table><tr><th>gene</th><th>length</th><th>reads</th></tr>
<tr><td>A</td><td>1 kb</td><td>1,000</td></tr>
<tr><td>B</td><td>5 kb</td><td>2,000</td></tr>
<tr><td>C</td><td>2 kb</td><td>1,000</td></tr></table>
<p>Step 1, length: divide each count by length in kilobases to get reads per kilobase, a quantity proportional to the number of molecules. A: 1,000; B: 400; C: 500. Gene A, not B, has the most molecules. Step 2, depth: so that samples sequenced to different depths can be compared, rescale so the values sum to one million. The total is 1,900, so A gets $1{,}000/1{,}900\times10^6\approx526{,}000$, B $\approx211{,}000$, C $\approx263{,}000$. These are <b>transcripts per million</b> (TPM): out of every million transcripts in the sample, about 526,000 were A.</p>
<p>The older units RPKM and FPKM did the two steps in the opposite order (depth first, then length). The difference sounds cosmetic but is not: with TPM every sample sums to the same total, so a gene's TPM can be read as a share of the transcriptome; with RPKM the totals differ between samples, so the same RPKM value means different shares.</p>
<p>Even TPM has a catch for comparing samples. It is a share. If one sample has a few hugely expressed genes, every other gene's share shrinks even though its molecule count did not change. This <b>composition effect</b> is why differential expression tools do not use TPM but raw counts with their own between-sample normalisation (size factors in DESeq2, TMM in edgeR), which assume most genes do not change and scale samples to line those genes up. TPM is good for "which genes are high in this sample"; counts plus a statistical model are needed for "which genes changed".</p>
<!--fig-->

<h3>4. Reads that fit several transcripts: a small EM</h3>
<p>Most human genes make several <b>isoforms</b> (transcripts with different combinations of exons), and many reads fall in exons the isoforms share. How should shared reads be split? Suppose isoforms T1 and T2 have equal length. 60 reads are compatible only with T1, 20 only with T2, and 40 with both.</p>
<p>A sensible rule: split each shared read in proportion to how abundant each isoform is. But abundance is what we are trying to estimate. Solve it by alternating, an algorithm called <b>expectation–maximisation</b> (EM). Start by guessing equal abundance: the 40 shared reads split 20/20, giving T1 $=80$, T2 $=40$. Update the abundance to $2/3$ and $1/3$ and split again: T1 gets $26.7$ of the shared reads, so T1 $=86.7$, T2 $=33.3$. Repeat. The estimates converge to the point where the rule agrees with itself: if T1's share is $\theta$, then T1's total is $60+40\theta$ out of 120, so $\theta=(60+40\theta)/120$, giving $\theta=0.75$. T1 gets 90 reads, T2 30. Salmon and kallisto do this for every gene at once, also accounting for length and fragment biases. Discarding all shared reads instead would throw away a third of the data and bias genes with many isoforms downward.</p>
<!--fig-->

<h3>5. Why replicates beat depth</h3>
<p>Two sources of variation affect a count. <b>Technical</b> sampling noise: even if the true share were fixed, which fragments get sequenced is random, and the count behaves like a Poisson variable whose standard deviation is $\sqrt\mu$ for mean $\mu$. For a gene with 1,000 reads, that is about 32, a coefficient of variation (standard deviation divided by mean) of about 3%. <b>Biological</b> variation: different mice, patients or culture dishes really do express genes at different levels, typically with coefficients of variation of 10–40%.</p>
<p>The two add as variances: squared coefficient of variation $\approx1/\mu+\phi$, where $\phi$ is the biological part. With $\mu=1{,}000$ and biological CV 20% ($\phi=0.04$), the total is $0.001+0.04$. Sequencing ten times deeper shrinks only the 0.001. Adding replicates is the only way to average down the 0.04. Hence the rule: at least three biological replicates per condition, more when effects are small. Six replicates at 30 million reads usually beat two at 100 million.</p>
<!--fig-->
<p>The other design rules follow the same logic. Process samples in a randomised order, and spread conditions across days, kits and sequencing runs (<b>balanced batches</b>), so that technical differences cannot masquerade as biology. A principal component analysis of all samples before any testing shows whether samples group by condition, as hoped, or by batch or an outlier.</p>
<pre><code>''' + CODE + r'''</code></pre>

<h3>6. Beyond gene counts</h3>
<p>The same reads answer more questions. Which isoforms change (<b>alternative splicing</b>, with tools such as rMATS, or directly from long-read RNA-seq, where each read is a whole transcript)? Is one parental copy expressed more than the other (<b>allele-specific expression</b>)? Are there fusion genes, a hallmark of some cancers, where reads span two genes that are normally far apart? Small-RNA sequencing measures microRNAs; single-cell and spatial methods (later lessons) measure expression cell by cell or position by position.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: which gene has more molecules?</b>
<p>Gene A (1 kb) has 1,000 reads and gene B (5 kb) has 2,000. Per kilobase, A has 1,000 and B 400. A has about 2.5 times as many transcript molecules as B, despite half the reads.</p></div>
<div class="ex"><b>Example 2: the composition effect</b>
<p>Sample 1 has genes X, Y, Z with 100, 100, 800 molecules. In sample 2 only Z changes, to 3,800 molecules. X's share falls from 10% to $100/4{,}000=2.5\%$. A share-based comparison says X dropped fourfold, though nothing happened to X. Normalisation methods that assume most genes are unchanged would scale sample 2 so X and Y match, correctly detecting only Z.</p></div>
<div class="ex"><b>Example 3: depth or replicates?</b>
<p>A gene has 500 reads per sample, and biological CV is 30%. Technical part: $1/500=0.002$; biological part: $0.09$. Doubling depth changes the total variance from 0.092 to 0.091; doubling replicates halves the variance of the group mean from 0.092/n to 0.046/n. Spend the budget on replicates.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Comparing raw counts between genes.</b> Longer genes get more reads per molecule; use TPM for within-sample comparisons.</li>
<li><b>Feeding TPM or FPKM into differential expression tools.</b> They need raw counts (or estimated counts) to model noise correctly.</li>
<li><b>Too few replicates.</b> Two per group cannot estimate biological variation reliably; depth does not substitute.</li>
<li><b>Confounding batch with condition.</b> If all treated samples were prepared on one day, the day's effect and the treatment cannot be separated.</li>
<li><b>Ignoring sample QC.</b> A degraded sample or an outlier on the PCA can drive most of the "results".</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a longer transcript produce more reads per molecule?</li>
<li>What does a TPM value of 50,000 mean in words?</li>
<li>Why do differential expression methods normalise differently from TPM?</li>
<li>In the EM example, why does the answer stop changing at 90 and 30?</li>
<li>Why does extra sequencing depth help little once a gene has hundreds of reads?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Gene A (1 kb) has 1,000 reads and gene B (5 kb) has 2,000. Which is more highly expressed in molecules?</p><details><summary>Show solution</summary><p>A: 1,000 reads per kb versus 400 for B.</p></details></div>
<div class="prob"><p>Compute TPM for genes P (2 kb, 400 reads) and Q (0.5 kb, 400 reads), the only two genes.</p><details><summary>Show solution</summary><p>Reads per kb: 200 and 800, total 1,000. TPM: P 200,000; Q 800,000.</p></details></div>
<div class="prob"><p>In the EM example, suppose 30 reads are unique to T1, 30 unique to T2 and 60 shared. What split results?</p><details><summary>Show solution</summary><p>By symmetry $\theta=0.5$: each gets 30 + 30 = 60 reads. Check: $\theta=(30+60\theta)/120$ gives $\theta=0.5$.</p></details></div>
<div class="prob"><p>PCA of 12 samples separates them by processing date rather than treatment. What does that indicate?</p><details><summary>Show solution</summary><p>A batch effect. Include batch in the statistical model if the design is balanced across batches; if batch and treatment are confounded, the experiment must be redone.</p></details></div>
<div class="prob"><p>Why are 2 replicates at 100 million reads usually worse than 6 replicates at 30 million?</p><details><summary>Show solution</summary><p>Biological variability, not counting noise, limits power for most genes; only replicates estimate and average it.</p></details></div>
<div class="prob"><p>A gene has 100 reads. What is its Poisson coefficient of variation?</p><details><summary>Show solution</summary><p>$\sqrt{100}/100=10\%$. For lowly expressed genes, counting noise does matter.</p></details></div>
<div class="prob"><p>Why does a degraded RNA sample from poly-A selection show reads piled up at the 3′ end of genes?</p><details><summary>Show solution</summary><p>Poly-A selection captures fragments attached to the tail at the 3′ end; in broken molecules, the 5′ pieces have lost their tail and are not captured.</p></details></div>
<div class="prob"><p>You want to know whether a drug changes which exons are included in a gene. What data and analysis do you need?</p><details><summary>Show solution</summary><p>Enough depth over the gene, ideally paired-end or long reads, and an isoform- or splicing-level analysis (for example rMATS on junction reads or transcript-level quantification), with replicates per condition.</p></details></div>
</div>
''', ['d8-4', 'd4-9'])
