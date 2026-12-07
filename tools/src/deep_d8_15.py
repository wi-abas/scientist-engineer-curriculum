import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = html.escape('''bwa mem -t 16 -R '@RG\\tID:S1\\tSM:S1' ref.fa S1_R1.fq.gz S1_R2.fq.gz | samtools sort -o S1.bam
samtools index S1.bam
gatk HaplotypeCaller -R ref.fa -I S1.bam -O S1.g.vcf.gz -ERC GVCF''')

add('d8-15', 'Core', r'''
<p>A child has a severe disorder that no test has explained. Sequencing her genome finds about 4.5 million positions where she differs from the reference human genome. Somewhere among them may be the one change that broke an important gene, or the cause may not be in the list at all, hidden in a stretch the sequencer read poorly. Two problems must be solved in turn. First, <b>variant calling</b>: at each position, decide from noisy reads whether a real difference exists and whether she carries one copy or two. Second, <b>interpretation</b>: whittle millions of real differences down to the few that could matter. This lesson derives the core calculation of the first step, a small Bayesian computation you can do by hand, and the filtering logic of the second.</p>

<h2>Core ideas</h2>

<h3>1. From reads to a pile-up</h3>
<p>Reads are first <b>aligned</b> to the reference genome (BWA-MEM for short reads, minimap2 for long reads) and sorted by position into a BAM file. Stack all reads covering one position and you get a <b>pile-up</b>: say 30 reads, of which 16 show the reference letter G and 14 show A. Before calling, two clean-ups. <b>Duplicate marking</b>: PCR can copy one DNA fragment many times, and those copies are not independent evidence; reads with identical start and end positions are flagged so they count once. <b>Base quality</b>: the sequencer reports, for each letter, its confidence as a <b>Phred score</b> $Q=-10\log_{10}p$, where $p$ is the probability that the letter is wrong. Q20 means a 1% error chance, Q30 means 0.1%.</p>

<h3>2. Genotypes and what each predicts</h3>
<p>Humans are <b>diploid</b>: two copies of each chromosome, one from each parent. At a position with reference letter R and alternative letter A, a person's <b>genotype</b> is one of three: 0/0 (both copies R), 0/1 (heterozygous, one of each) or 1/1 (both A). Each genotype predicts a different pattern of reads. Under 0/0, an A read can only be a sequencing error, probability $e$. Under 0/1, each read comes from either copy with equal chance, so it shows A with probability about 1/2. Under 1/1, an R read requires an error.</p>

<h3>3. The genotype likelihood, computed</h3>
<p>Reads are treated as independent, so the probability of all the reads under a genotype, the <b>likelihood</b>, is a product. Take 10 reads, 7 R and 3 A, all with error rate $e=0.01$:</p>
<ul><li>0/0: $0.99^7\times0.01^3\approx9.3\times10^{-7}$ (three errors needed).</li>
<li>0/1: $0.5^{10}\approx9.8\times10^{-4}$.</li>
<li>1/1: $0.01^7\times0.99^3\approx10^{-14}$ (seven errors needed).</li></ul>
<p>The heterozygous genotype explains the reads about 1,000 times better than 0/0. Real callers use each read's own base quality instead of one $e$, and account for mapping quality (how sure we are the read belongs here at all).</p>

<h3>4. Adding prior knowledge with Bayes' rule</h3>
<p>Likelihood is not the whole story. Before looking at reads, a random position is very unlikely to be variant: about 1 in 1,000 positions is heterozygous in a typical person. <b>Bayes' rule</b> combines the two: the posterior probability of each genotype is proportional to prior × likelihood. Take priors 0.9985 for 0/0, 0.001 for 0/1 and 0.0005 for 1/1:</p>
<ul><li>0/0: $0.9985\times9.3\times10^{-7}=9.3\times10^{-7}$</li>
<li>0/1: $0.001\times9.8\times10^{-4}=9.8\times10^{-7}$</li>
<li>1/1: negligible.</li></ul>
<p>Normalise by their sum: 0/0 has posterior 0.49, 0/1 0.51. With only 10 reads, the evidence barely outweighs the prior: a coin flip. Now take 30 reads, 15 R and 15 A. The 0/0 likelihood becomes $0.99^{15}\times0.01^{15}\approx10^{-30}$ while 0/1 is $0.5^{30}\approx9\times10^{-10}$; the posterior for 0/1 is essentially 1. This is the mathematical reason for sequencing to 30×: enough reads to overwhelm the prior at almost every true variant. The confidence in the chosen genotype is reported as <b>genotype quality</b> (GQ), again on the Phred scale.</p>
<p>Now take 30 reads with 28 R and 2 A. For a true heterozygote, seeing 2 or fewer A reads out of 30 has probability $4\times10^{-7}$; for 0/0, two errors among 30 reads at 1% has probability about 0.04. The call is 0/0: the two A reads are probably errors. If the sample were a tumour, though, the same reads could be a real <b>somatic</b> mutation present in a minority of cells (section 7), which is why tumour callers use different models.</p>

<h3>5. Indels, joint calling and filtering</h3>
<p>Insertions and deletions confuse aligners, which may place a gap in slightly different spots in different reads. Modern callers (GATK HaplotypeCaller) therefore reassemble the reads locally in each active region, build candidate haplotypes (full local sequences), and compute likelihoods of each read against each haplotype. DeepVariant takes a different route: it renders each pile-up as an image and uses a convolutional neural network trained on genomes with known truth, achieving very high accuracy.</p>
<p>When many people are sequenced, each sample is first processed into a gVCF recording evidence at every position, then <b>joint genotyping</b> calls all samples together, so that a variant seen clearly in some people helps decide borderline calls in others. Finally, filters remove likely artefacts: low quality, low or extremely high depth (the latter suggests a collapsed repeat), <b>strand bias</b> (the alternative letter appears only on reads from one DNA strand, typical of chemistry errors), and low mapping quality.</p>

<h3>6. The VCF file</h3>
<p>Calls are stored in the <b>Variant Call Format</b> (VCF): one line per variant with columns CHROM, POS, ID, REF, ALT, QUAL, FILTER, INFO, FORMAT, then one column per sample with fields such as GT (genotype, e.g. 0/1), AD (reads supporting each allele, e.g. 16,14), DP (depth) and GQ. One subtlety: the same indel inside a repeat can be written in several ways (deleting any one A from AAAA gives the same sequence), so before comparing two VCFs, <b>normalise</b> them: shift indels to the leftmost possible position and split sites with several alternative alleles into separate lines.</p>
<pre><code>''' + CODE + r'''</code></pre>

<h3>7. Cancer: somatic variants and allele fractions</h3>
<p>A tumour's mutations are <b>somatic</b>: acquired in a body cell, not inherited. Callers (Mutect2, Strelka2) compare tumour with the same person's normal tissue, keeping variants present in the tumour only. The expected fraction of reads showing the mutation, the <b>variant allele fraction</b> (VAF), follows from mixing. If tumour purity is $p$ (the fraction of cells that are cancer) and the region has two copies everywhere, a heterozygous mutation present in every cancer cell sits on 1 of 2 copies in a fraction $p$ of cells, so VAF $=p/2$. At 40% purity, VAF is 20%. Copy number changes this: with purity 0.6 and the tumour carrying 4 copies, of which 1 is mutated, VAF $=\frac{0.6\times1}{0.6\times4+0.4\times2}=0.19$; if 3 of 4 copies are mutated, $1.8/3.2=0.56$. Mutations present in only a subset of cancer cells (subclones) have lower VAFs still, which is how tumour evolution is reconstructed. Larger changes are found too: copy-number alterations from read depth, and structural variants from read pairs that map too far apart or reads split across a breakpoint, both far easier with long reads.</p>

<h3>8. Interpretation: from millions to a handful</h3>
<p>Annotation tools (VEP, SnpEff, ANNOVAR) label each variant with its consequence (synonymous, missense, stop-gained, splice site), its frequency in population databases such as gnomAD, its conservation and computational pathogenicity scores (CADD, REVEL, AlphaMissense). Then filter, each step with a reason. A severe childhood disorder that is rare cannot be caused by a variant that 5% of healthy people carry, so keep rare variants. Damaging consequences are more likely to matter, so prioritise loss-of-function and predicted-damaging missense changes. The gene should fit the symptoms, encoded as Human Phenotype Ontology terms. Inheritance must fit: a variant absent from both healthy parents (<b>de novo</b>) in a dominant-disease gene is a strong candidate. Classification follows the ACMG/AMP criteria into pathogenic, likely pathogenic, uncertain, likely benign or benign, with ClinVar recording other labs' classifications.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: Phred arithmetic</b>
<p>A base with Q30 has error probability $10^{-3}$; Q10 has $10^{-1}$. A read with ten Q10 bases supporting a variant is far weaker evidence than ten Q30 bases: the probability that all ten are errors in the same direction differs by many orders of magnitude.</p></div>
<div class="ex"><b>Example 2: trio filtering</b>
<p>A child has 4.5 million variants. Keeping those with population frequency below 0.1% leaves tens of thousands; keeping protein-altering ones a few hundred; keeping those absent from both parents (de novo) typically leaves one or two true events; one lies in a gene known to cause a matching developmental syndrome. That variant becomes the leading candidate, to be confirmed by an independent method.</p></div>
<div class="ex"><b>Example 3: reading a VAF</b>
<p>In a tumour of estimated purity 80%, a mutation has VAF 40% in a two-copy region. Expected for a clonal heterozygous mutation: $0.8/2=40\%$. So it is present in essentially all cancer cells (clonal). A second mutation at VAF 10% is likely in a subclone of about a quarter of the cancer cells.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Calling a heterozygote from 2 of 30 reads.</b> That is consistent with errors or a low-level mosaic, not a germline 0/1.</li>
<li><b>Comparing VCFs without normalising indels.</b> The same variant written two ways looks like a disagreement.</li>
<li><b>Ignoring purity and copy number</b> when interpreting tumour allele fractions.</li>
<li><b>Treating a pathogenicity score as a diagnosis.</b> Scores are one piece of evidence within the ACMG framework.</li>
<li><b>Forgetting what short reads cannot see.</b> Repeats, large structural variants and some genes with close copies elsewhere are poorly called.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What read pattern does each genotype predict, and why?</li>
<li>Why does the prior matter more at low depth?</li>
<li>What does Q20 mean?</li>
<li>Why does tumour purity lower the variant allele fraction?</li>
<li>Why is a common variant an unlikely cause of a rare, severe disease?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>At a site, 28 reads show the reference and 2 the alternative. Heterozygous germline variant?</p><details><summary>Show solution</summary><p>Unlikely: a heterozygote would show about 15. Probably sequencing errors, or a low-level mosaic or somatic variant.</p></details></div>
<div class="prob"><p>A tumour is 40% pure. Expected allele fraction of a clonal heterozygous somatic mutation in a two-copy region?</p><details><summary>Show solution</summary><p>$0.4\times0.5=20\%$.</p></details></div>
<div class="prob"><p>Why left-align and normalise indels before comparing two VCFs?</p><details><summary>Show solution</summary><p>The same indel in a repeat can be written at different positions; normalisation gives one canonical form.</p></details></div>
<div class="prob"><p>Convert Q40 to an error probability, and an error probability of 0.05 to a Phred score.</p><details><summary>Show solution</summary><p>Q40: $10^{-4}$. $p=0.05$: $Q=-10\log_{10}0.05\approx13$.</p></details></div>
<div class="prob"><p>With 4 reads, 2 R and 2 A, $e=0.01$, compute the likelihoods for 0/0 and 0/1.</p><details><summary>Show solution</summary><p>0/0: $0.99^2\times0.01^2\approx9.8\times10^{-5}$. 0/1: $0.5^4=0.0625$, about 640 times higher. With a prior ratio of about 1,000 to 1 in favour of 0/0, the posterior is still uncertain; more depth is needed.</p></details></div>
<div class="prob"><p>Purity 50%, tumour region with 3 copies of which 2 carry a mutation. Expected VAF?</p><details><summary>Show solution</summary><p>$\frac{0.5\times2}{0.5\times3+0.5\times2}=1/2.5=40\%$.</p></details></div>
<div class="prob"><p>A variant shows the alternative letter only on forward-strand reads (20 of 20) and none on the 20 reverse-strand reads. Real?</p><details><summary>Show solution</summary><p>Suspicious: strong strand bias is typical of chemistry or alignment artefacts. A true heterozygote would show the alternative on both strands.</p></details></div>
<div class="prob"><p>A missense variant in a candidate gene has frequency 2% in gnomAD. The child's disorder affects 1 in 100,000 people and is dominant. Plausible cause?</p><details><summary>Show solution</summary><p>No: if 2% of people carried it and it caused a dominant disease, the disease would be far more common than 1 in 100,000.</p></details></div>
</div>
''', ['d8-4', 'd4-14', 'd1-24'])
