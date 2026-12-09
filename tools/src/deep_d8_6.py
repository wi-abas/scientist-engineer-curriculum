L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d8-6', 'Core', r'''
<p>Only about 1.5% of the human genome codes for protein. Is the other 98.5% junk, or does some of it matter? You cannot test three billion letters one by one in the lab. But evolution has already run the experiment for you. For tens of millions of years, random mutations have struck every position in the genomes of humans, mice, dogs and chickens. Where a change damaged something important, its carriers left fewer offspring and the change vanished. So the letters that stayed the same across species, much more than chance would allow, are the ones that matter. Comparing genomes turns time into a giant mutation screen. This lesson develops that logic with numbers: how sequencing made whole genomes cheap, how to tell orthologs from paralogs, how to measure constraint, and how the same reasoning ranks human genes and tracks outbreaks.</p>

<h2>Core ideas</h2>

<h3>1. Whole genomes became cheap</h3>
<p><b>Genomics</b> studies whole genomes rather than one gene at a time: their content, their variation between individuals and their function. It became possible because sequencing costs collapsed. The first human genome (finished 2003) cost about 3 billion US dollars; a human genome now costs a few hundred, a fall far faster than the doubling of computer power. Short-read sequencing (Illumina) dominates for re-sequencing individuals against a known reference and for counting assays such as RNA-seq; long reads (PacBio, Nanopore) are used for new assemblies, large structural changes, reading both parental copies separately (<b>phasing</b>) and even detecting chemical marks such as DNA methylation directly.</p>

<h3>2. How much do two genomes differ?</h3>
<p>Any two humans differ at roughly one position in a thousand. Across a 3.1 billion-letter genome, that is about 3 million single-letter differences between you and another person. Compared with the reference genome, a typical person carries 4–5 million differing sites. Most are common <b>single-nucleotide polymorphisms</b> (SNPs, positions where two or more letters are each seen in at least about 1% of people), plus hundreds of thousands of small insertions and deletions and thousands of larger <b>structural variants</b> (deletions, duplications, inversions of hundreds to millions of letters), which affect more total letters than SNPs do.</p>
<p>Between species the differences grow with time since the common ancestor. Humans and chimpanzees differ at about 1.2% of aligned positions: $0.012\times3.1\times10^9\approx37$ million single-letter differences. Large projects (1000 Genomes, gnomAD with hundreds of thousands of people, UK Biobank, All of Us) catalogue human variation, while ENCODE and related projects map elements such as open chromatin and transcription factor binding sites across cell types.</p>

<h3>3. Orthologs and paralogs</h3>
<p>To compare genomes you must decide which gene in one corresponds to which in the other. Genes that share an ancestor are <b>homologs</b>, and there are two ways to become homologs. If a single gene in an ancestral species was inherited by two descendant species after they split, the two copies are <b>orthologs</b> (separated by speciation). If a gene was duplicated within one genome, the two copies are <b>paralogs</b> (separated by duplication).</p>
<p>The distinction matters because function behaves differently. Orthologs usually keep the ancestral job, since each species still needs it done. After duplication, one copy is free to change: it may specialise, take on a new role or decay. So if you want to predict a human gene's function from a mouse experiment, you need the mouse ortholog, not a paralog. Tools such as OrthoFinder and Ensembl Compara infer orthologs by building gene trees and asking whether each split is a speciation or a duplication. <b>Synteny</b>, conserved gene order along chromosomes, provides independent support: an ortholog usually sits among the orthologs of its neighbours.</p>
<!--fig-->

<h3>4. Measuring constraint from conservation</h3>
<p>Here is the logic of the opening puzzle as a calculation. First, estimate how fast DNA changes when nothing constrains it, using sequence believed to be neutral (for example old, decayed transposon copies). Suppose that over the human–mouse split, neutral DNA accumulates differences at a rate that predicts 30 differences in a 100-letter stretch. Now examine a 100-letter non-coding region and find only 5 differences.</p>
<p>Is that just luck? Model the number of differences as Poisson with mean 30 (many positions, each with a small chance of changing). The probability of seeing 5 or fewer is about $2\times10^{-8}$. Chance is not a credible explanation; the region is under <b>purifying selection</b>: mutations there were harmful and removed. Methods such as phyloP, phastCons and GERP perform this comparison along whole alignments of dozens to hundreds of species, scoring every position. With many species, even a single letter's conservation can be measured, because the total branch length of the tree is large.</p>
<!--fig-->
<p>Genome-wide, roughly 5–10% of the human genome appears constrained, several times the 1.5% that codes for protein. The excess includes enhancers (switch regions that control when genes are on), non-coding RNAs and structural elements. Some regions are "ultra-conserved", identical across human, mouse and rat over hundreds of letters. The flip side is also informative: human accelerated regions changed unusually fast on the human branch after millions of years of conservation, and are candidates for human-specific traits.</p>

<h3>5. Selection inside genes: comparing two kinds of change</h3>
<p>Within protein-coding genes there is a built-in control. The genetic code is redundant: many changes at the third letter of a codon leave the amino acid unchanged (<b>synonymous</b> changes), while others change it (<b>nonsynonymous</b>). Synonymous changes are nearly neutral, so their rate serves as the background. Count the differences between orthologs of each kind and divide by the number of sites where each kind could occur.</p>
<p>Example: a gene has about 300 nonsynonymous sites and 100 synonymous sites. Between human and dog orthologs you see 6 nonsynonymous and 10 synonymous differences. Rates: $p_N=6/300=0.02$, $p_S=10/100=0.10$, ratio $0.2$. Amino-acid changes survived at one fifth the neutral rate, so 80% of them were removed: purifying selection. A ratio near 1 suggests no constraint (or a pseudogene), and a ratio above 1 suggests <b>positive selection</b> for change, as seen in some immune and reproductive genes in an evolutionary arms race. (Careful analyses correct the raw proportions for multiple hits at one site.)</p>

<h3>6. The same logic inside one species: gene constraint</h3>
<p>With hundreds of thousands of human genomes, you can ask the same question within humans. Using a model of mutation rates, predict how many <b>loss-of-function</b> variants (changes that break the protein, such as premature stop codons) a gene should carry in gnomAD if they were harmless. Suppose a gene is expected to have 40 and has 2. The ratio of observed to expected is 0.05; the Poisson probability of 2 or fewer when 40 are expected is about $4\times10^{-15}$. People who lost one copy of this gene were strongly selected against, so it is <b>intolerant</b> to loss of function. The metric LOEUF (the upper bound of a confidence interval on that ratio) ranks all human genes this way, and clinical geneticists use it: a new damaging variant in a highly constrained gene is a more plausible cause of a severe childhood disease.</p>

<h3>7. Gene content, pangenomes and microbes</h3>
<p>Comparing whole gene sets also tells stories. Gene families expand (smell receptors in mice) or shrink (the same family in primates, which rely more on vision). Whole-genome duplications doubled every gene at once in the ancestors of vertebrates and of many plants. Bacteria swap genes between unrelated species by <b>horizontal gene transfer</b>, which is how antibiotic resistance spreads. So for bacteria one genome is not enough: the <b>pangenome</b> of a species is its <b>core</b> genes, present in every strain, plus <b>accessory</b> genes present in some, which often carry resistance and virulence. Human genomics is moving the same way, with a human pangenome reference built from many individuals instead of a single reference sequence. Genome alignment tools (minimap2 for pairs, Cactus for many genomes) underpin these comparisons.</p>

<h3>8. Applications</h3>
<p>Pathogen genomics tracks outbreaks: because a virus mutates at a roughly steady rate, cases whose genomes are identical or differ by one or two letters are probably linked, while distant genomes point to separate introductions. During the COVID-19 pandemic, sequencing of SARS-CoV-2 identified new variants within weeks. Other uses include finding resistance genes, guiding crop and livestock breeding, conservation genetics of endangered species, and finding the human genes behind rare diseases.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: is a region conserved?</b>
<p>The neutral expectation for a 200-letter region across a set of mammals is 40 substitutions; you observe 10. Poisson probability of 10 or fewer with mean 40: about $1.6\times10^{-8}$. The region is strongly constrained, a good candidate for a regulatory element, worth testing experimentally (for example in a reporter assay).</p></div>
<div class="ex"><b>Example 2: ortholog or paralog?</b>
<p>Humans have genes A1 and A2 that arose by a duplication in an early primate; mice have a single gene A. The duplication happened after the human and mouse lineages split. Then A1 and A2 are paralogs of each other, and both are orthologs of mouse A (a "one-to-many" relationship). Predicting the function of A1 from mouse A is reasonable, but A1 and A2 may have divided the original job.</p></div>
<div class="ex"><b>Example 3: outbreak genomes</b>
<p>Ten patients' bacterial isolates differ by 0–2 letters across the whole genome; an eleventh differs by 150. With a mutation rate of a few letters per genome per year, the ten likely form one transmission cluster within months, while the eleventh was acquired separately.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Calling every homolog an ortholog.</b> Paralogs may have different functions; check gene trees and synteny.</li>
<li><b>Equating "not conserved" with "not functional".</b> Recently evolved or species-specific elements can matter without long-term conservation.</li>
<li><b>Ignoring the neutral rate.</b> Similarity between close species (human and chimp) says little, since there was little time for change.</li>
<li><b>Reading low sequence divergence as selection without a test.</b> Always compare with the expected count under neutrality.</li>
<li><b>Assuming one reference genome represents a species.</b> Structural variants and accessory genes are missed.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does conservation across distant species indicate function?</li>
<li>What is the difference between orthologs and paralogs, and why does it matter for predicting function?</li>
<li>Why are synonymous changes used as the neutral baseline?</li>
<li>What does a nonsynonymous-to-synonymous ratio of 0.2 mean?</li>
<li>How does gnomAD let you measure constraint inside one species?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A non-coding region is nearly identical between human, mouse and chicken. What does that suggest?</p><details><summary>Show solution</summary><p>Strong purifying selection over about 300 million years: it is likely functional, for example an enhancer.</p></details></div>
<div class="prob"><p>Gene A in human and gene A′ in mouse arose by speciation from one ancestral gene. Ortholog or paralog?</p><details><summary>Show solution</summary><p>Ortholog.</p></details></div>
<div class="prob"><p>Two humans differ at about 1 in 1,000 positions. Roughly how many single-letter differences across 3.1 billion positions?</p><details><summary>Show solution</summary><p>About 3.1 million.</p></details></div>
<div class="prob"><p>A gene has 600 nonsynonymous and 200 synonymous sites. Between two species you count 3 nonsynonymous and 20 synonymous differences. Compute the ratio and interpret.</p><details><summary>Show solution</summary><p>$p_N=0.005$, $p_S=0.10$, ratio 0.05: very strong purifying selection; nearly all amino-acid changes were removed.</p></details></div>
<div class="prob"><p>A gene has nonsynonymous-to-synonymous ratio 2.5 on one lineage. Interpretation?</p><details><summary>Show solution</summary><p>Amino-acid changes accumulated faster than neutral: evidence of positive selection, common in immune genes in arms races with pathogens.</p></details></div>
<div class="prob"><p>A gene is expected to carry 20 loss-of-function variants in gnomAD but has 3. Is it constrained?</p><details><summary>Show solution</summary><p>Observed/expected = 0.15, and $P(X\le3)$ with mean 20 is about $3\times10^{-6}$: yes, likely intolerant to loss of function.</p></details></div>
<div class="prob"><p>Why sequence pathogen genomes during an outbreak?</p><details><summary>Show solution</summary><p>Genomic differences reveal transmission chains, separate introductions, new variants and resistance genes, guiding control measures.</p></details></div>
<div class="prob"><p>A bacterial species' core genome has 3,000 genes and its pangenome 15,000. What does that say about the species?</p><details><summary>Show solution</summary><p>Strains share 3,000 genes but each carries a variable selection from 12,000 accessory genes: high gene turnover, likely by horizontal transfer. One reference strain misses most of the gene diversity.</p></details></div>
</div>
''', ['d8-5', 'd4-24'])
