L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d8-21', 'Advanced', r'''
<p>Look at a gram of soil or a drop of gut contents under a microscope and you see thousands of bacterial cells. Try to grow them on lab plates and most of them refuse: by common estimates, the large majority of microbial species have never been cultured. For a century, microbiology could only study the minority that grew. <b>Metagenomics</b> sidesteps culture entirely: extract all the DNA from the sample, sequence it, and work out computationally who is there and what genes they carry. It has revealed whole branches of the tree of life, tracked antibiotic resistance through hospital wastewater and diagnosed infections nobody could identify. But it comes with a statistical trap at its core: sequencing reports proportions, not amounts, and proportions behave in counter-intuitive ways. This lesson builds the methods and the statistics from small numerical examples.</p>

<h2>Core ideas</h2>

<h3>1. Two ways to sequence a community</h3>
<p><b>Amplicon sequencing</b> uses PCR to copy one marker gene from every organism and sequences only that. For bacteria and archaea the marker is the <b>16S ribosomal RNA gene</b>: every one of them has it, because ribosomes are essential, and it contains highly conserved stretches (where universal PCR primers bind) alternating with variable stretches (which differ between taxa and so identify them). Fungi use the ITS region, eukaryotes 18S. Amplicon sequencing is cheap and sensitive, usually resolving genera. But it reveals no functions, and PCR distorts abundances: primers match some taxa better, and taxa carry different numbers of 16S copies (1 to about 15 per genome), so a taxon with 10 copies looks 10 times more abundant than one with 1.</p>
<p><b>Shotgun metagenomics</b> sequences random fragments of all DNA in the sample. It identifies species and even strains, sees viruses and fungi as well as bacteria, and, crucially, shows which genes are present: metabolic pathways, antibiotic resistance, toxins. The costs are price and host contamination: in a human tissue or blood sample, over 99% of the DNA may be human, leaving few microbial reads.</p>

<h3>2. From amplicon reads to taxa</h3>
<p>Sequencing errors make thousands of slightly different reads from what was one true sequence. Older methods grouped reads within 97% identity into "operational taxonomic units". Modern <b>denoising</b> (DADA2, for example) learns the error profile of the run and infers the exact original sequences, called <b>amplicon sequence variants</b> (ASVs). The logic: a rare sequence that differs by one letter from a very abundant one, at a frequency consistent with that run's error rate, is probably an error copy; a sequence far more abundant than errors could produce is real. Each ASV is then assigned a name by comparison with reference databases (SILVA, GTDB).</p>

<h3>3. Shotgun analysis: profiling and assembly</h3>
<p>After quality control and removal of host reads, there are two routes.</p>
<ul><li><b>Read-based profiling.</b> Classify each read directly. Kraken2 looks up each of a read's k-mers in a database that records which taxa contain it, and assigns the read to the most specific taxon consistent with its k-mers; Bracken then re-estimates species abundances. MetaPhlAn instead uses marker genes unique to each clade. For functions, HUMAnN maps reads to gene families and pathways. Fast, but blind to organisms absent from the databases.</li>
<li><b>Assembly-based.</b> Assemble reads into contigs (MEGAHIT, metaSPAdes; metaFlye for long reads), then group contigs that came from the same genome, called <b>binning</b>. Two signals do it. <b>Coverage:</b> all contigs of one genome come from cells of the same abundance, so they have similar read depth, and that depth rises and falls together across samples. <b>Composition:</b> each genome has a characteristic GC content and k-mer usage. Contigs alike in both are binned together (MetaBAT2, SemiBin) into <b>metagenome-assembled genomes</b> (MAGs). This finds species nobody has cultured or named.</li></ul>
<p>How good is a MAG? CheckM counts genes that occur once in nearly every genome of the lineage. If 95% of them are found, the MAG is about 95% <b>complete</b>; if some appear twice, the bin probably mixes two genomes, and the excess estimates <b>contamination</b>. High-quality MAGs are typically more than 90% complete with less than 5% contamination.</p>

<h3>4. Detection depends on depth</h3>
<p>A taxon making up a fraction $f$ of the DNA contributes each read with probability $f$. With $N$ reads, the expected number from it is $Nf$, and the chance of seeing none is about $e^{-Nf}$. A taxon at 0.01% ($f=10^{-4}$) with $N=10{,}000$ reads: expected 1 read, missed with probability $e^{-1}=37\%$. With a million reads: expected 100, essentially never missed. So a taxon's "absence" at low depth means little, and samples sequenced to different depths cannot be compared for richness (number of taxa) without correction, for example by <b>rarefying</b> (randomly subsampling every sample to the same depth) or by estimators that account for unseen taxa.</p>

<h3>5. The compositional trap</h3>
<p>Sequencing returns a fixed number of reads per sample regardless of how many microbes were there, so the data are <b>relative abundances</b>: proportions that sum to 1. Consider three taxa with absolute amounts A 60, B 30, C 10 (in any units). Proportions: 60%, 30%, 10%. A treatment kills two thirds of A and leaves B and C untouched: now 20, 30, 10, proportions 33%, 50%, 17%. B "rose" from 30% to 50% and C from 10% to 17%, though neither changed at all. Any test on proportions would report them as increased.</p>
<p>What survives? <b>Ratios between taxa</b>. B/C is 3 before and after, because neither moved. That is why compositional methods work with logarithms of ratios. The <b>centred log-ratio</b> (CLR) transform takes each taxon's log abundance relative to the geometric mean of all taxa in the sample. Methods such as ANCOM-BC and ALDEx2 build on log-ratios, and still need an assumption (for example, that most taxa did not change) to translate them into statements about absolute change. The direct fix is to measure total microbial load as well: by qPCR of the 16S gene, flow-cytometry cell counts, or a known amount of "spike-in" DNA added to each sample. Multiplying proportions by load recovers absolute abundances.</p>

<h3>6. Diversity: within and between samples</h3>
<p><b>Alpha diversity</b> describes one sample. Richness counts taxa. The <b>Shannon index</b> $H=-\sum_ip_i\ln p_i$ also weighs evenness: four taxa at 25% each give $H=\ln4=1.39$, while proportions 85%, 5%, 5%, 5% give $H=0.59$. $e^H$ is the "effective number" of equally common taxa: 4 versus 1.8. The <b>Simpson index</b> $1-\sum p_i^2$ is the probability that two randomly chosen reads come from different taxa: 0.75 versus 0.27.</p>
<p><b>Beta diversity</b> compares samples. <b>Bray–Curtis dissimilarity</b> is $\sum_i|x_i-y_i|/\sum_i(x_i+y_i)$: 0 for identical profiles, 1 for no taxa in common. For abundances (40, 30, 20, 10) and (10, 20, 30, 40), it is $(30+10+10+30)/200=0.4$. <b>UniFrac</b> also uses the phylogenetic tree, so swapping one taxon for a close relative counts less than swapping it for a distant one. A matrix of pairwise dissimilarities is visualised with <b>principal coordinates analysis</b> (PCoA) and tested with <b>PERMANOVA</b>, which asks whether samples from different groups are more dissimilar than samples within groups, using label permutations to judge significance.</p>

<h3>7. Contamination and controls</h3>
<p>Extraction kits and lab reagents contain traces of bacterial DNA, the "kitome". In a stool sample with billions of bacteria per gram this is negligible. In <b>low-biomass</b> samples (blood, placenta, tumour tissue, clean-room air), the reagent DNA can be most of what is sequenced. Several high-profile claims of microbiomes in such places did not survive careful reanalysis. Defences: sequence <b>negative controls</b> (blank extractions) alongside samples; remove taxa whose frequency is inversely related to sample DNA concentration (a contaminant's share grows as true DNA shrinks), as tools such as decontam do; and include positive controls of known composition.</p>

<h3>8. Applications</h3>
<p>Microbiome studies of the gut and other body sites (with all the caveats of the microbiome lesson about causation); <b>clinical metagenomics</b>, sequencing cerebrospinal fluid or blood to identify an infection when standard tests fail; <b>wastewater surveillance</b> of pathogens and resistance genes across a whole city; environmental and ocean ecology; and discovery of new enzymes, antibiotics and CRISPR systems in uncultured organisms.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: did the taxon decline?</b>
<p>Taxon X goes from 10% to 5% after treatment. qPCR shows total bacterial load tripled. Absolute: before $0.10L$, after $0.05\times3L=0.15L$. X actually increased by half. Relative data alone pointed the wrong way.</p></div>
<div class="ex"><b>Example 2: depth for a pathogen</b>
<p>In a blood sample, 99.9% of reads are human, and a pathogen makes up 1% of the remaining microbial DNA. Its share of all reads is $10^{-3}\times10^{-2}=10^{-5}$. To expect at least 20 pathogen reads you need $2\times10^6$ reads; at 200,000 reads you expect only 2, and the chance of seeing none is $e^{-2}=14\%$.</p></div>
<div class="ex"><b>Example 3: binning by coverage</b>
<p>Across five samples, contig 1 has depths 10, 40, 5, 22, 60 and contig 2 has 11, 38, 6, 20, 63; contig 3 has 30, 30, 31, 29, 30. Contigs 1 and 2 rise and fall together, likely the same genome; contig 3 does not. If GC content also matches for 1 and 2, they go in one bin.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Reading relative abundance as absolute.</b> A taxon's share can fall while its numbers rise.</li>
<li><b>Comparing richness across samples of different depths.</b> Rare taxa are found in proportion to reads.</li>
<li><b>Using 16S to ask about genes.</b> It identifies taxa, not their resistance or metabolic genes.</li>
<li><b>Skipping negative controls in low-biomass samples.</b> Reagent contaminants become "discoveries".</li>
<li><b>Trusting a MAG with high contamination.</b> It may be a chimera of two genomes.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does the 16S gene work as a universal barcode for bacteria?</li>
<li>Why do proportions of untouched taxa rise when one taxon declines?</li>
<li>Why are log-ratios between taxa robust to that effect?</li>
<li>What two signals group contigs into genomes?</li>
<li>Why are low-biomass samples especially vulnerable to contamination?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Which approach would you use to ask whether gut communities carry a specific resistance gene?</p><details><summary>Show solution</summary><p>Shotgun metagenomics: 16S sequencing does not see gene content.</p></details></div>
<div class="prob"><p>Taxon A goes from 10% to 5% relative abundance after treatment. Did A decline in absolute terms?</p><details><summary>Show solution</summary><p>Not necessarily: other taxa may have grown. You need total load or spike-ins to tell.</p></details></div>
<div class="prob"><p>A MAG has 95% completeness and 15% contamination. Usable?</p><details><summary>Show solution</summary><p>Contamination is high, likely a mix of genomes; refine the bin. High-quality MAGs typically have over 90% completeness and under 5% contamination.</p></details></div>
<div class="prob"><p>Compute the Shannon index for proportions 0.5, 0.25, 0.25.</p><details><summary>Show solution</summary><p>$-(0.5\ln0.5+2\times0.25\ln0.25)=0.347+0.693=1.04$; effective number $e^{1.04}\approx2.8$.</p></details></div>
<div class="prob"><p>Compute Bray–Curtis dissimilarity for samples (50, 30, 20, 0) and (50, 30, 0, 20).</p><details><summary>Show solution</summary><p>$(0+0+20+20)/200=0.2$.</p></details></div>
<div class="prob"><p>A taxon is at 0.1% of reads. With 5,000 reads, what is the chance it is missed entirely?</p><details><summary>Show solution</summary><p>Expected $5$ reads; $P(0)\approx e^{-5}\approx0.7\%$.</p></details></div>
<div class="prob"><p>Taxa B and C each have the same absolute abundance before and after a treatment that halves taxon A. What happens to their proportions and to the ratio B/C?</p><details><summary>Show solution</summary><p>Both proportions rise, because A's share fell; the ratio B/C is unchanged. Log-ratio methods are therefore not fooled.</p></details></div>
<div class="prob"><p>A "placental microbiome" study finds the same genera in placentas as in blank extraction controls. What should you conclude?</p><details><summary>Show solution</summary><p>The signal is likely reagent contamination. Taxa must be clearly above control levels, and ideally confirmed by independent methods such as culture or imaging, before claiming a resident microbiome.</p></details></div>
</div>
''', ['d4-32', 'd8-5'])
