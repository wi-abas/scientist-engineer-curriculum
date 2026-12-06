L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d4-11', 'Core', r'''
<p>Every cell in your body has the same genome, yet a neuron and a liver cell are completely different. Gene regulation, deciding which genes are expressed, when and how much, explains development, cell identity, responses to the environment, and much of disease.</p>
<h2>Core ideas</h2>
<h3>Bacterial regulation: the lac operon</h3>
<p>Genes for lactose use are transcribed together. A <b>repressor</b> binds the operator and blocks transcription unless lactose (allolactose) binds and releases it. Glucose shortage raises cAMP, which activates CAP to boost transcription. Result: the genes are on only when lactose is present and glucose absent. Logic gates in molecules, the basis of synthetic gene circuits.</p>
<h3>Levels of control in eukaryotes</h3>
<ol><li><b>Chromatin:</b> DNA wrapped around histones; open (euchromatin) or closed (heterochromatin); see epigenetics.</li>
<li><b>Transcription</b> (the main control point): promoters and distant <b>enhancers</b> (can be 1 Mb away, brought close by DNA looping) bind <b>transcription factors</b> that recruit or block RNA polymerase. Combinations of factors give combinatorial control: a few hundred factors define hundreds of cell types.</li>
<li><b>RNA processing:</b> alternative splicing, polyadenylation sites.</li>
<li><b>mRNA stability and localisation:</b> microRNAs bind 3′ UTRs and silence mRNAs.</li>
<li><b>Translation</b> control (e.g. iron-responsive elements).</li>
<li><b>Protein</b> activity, modification and degradation.</li></ol>
<h3>Transcription factors</h3>
<p>Proteins with DNA-binding domains (zinc fingers, homeodomains, helix-turn-helix, bZIP) recognising short motifs (6–12 bp), and activation or repression domains. Master regulators set identity: MyoD (muscle), Pax6 (eyes). Four factors (Oct4, Sox2, Klf4, c-Myc) reprogram skin cells into stem cells (Yamanaka, Nobel 2012).</p>
<h3>Networks and dynamics</h3>
<p>Genes regulate each other in networks with recurring motifs: negative feedback (stability, oscillations like circadian clocks), positive feedback (bistable switches, irreversible decisions), feed-forward loops (noise filtering). Gene expression is noisy and often occurs in bursts, which single-cell methods reveal.</p>
<h3>Measuring regulation</h3>
<p>RNA-seq (expression), ChIP-seq and CUT&amp;RUN (where factors bind), ATAC-seq (open chromatin), reporter assays, CRISPR screens (which regulators matter), Hi-C (3D genome contacts).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>In the lac operon, predict expression with glucose present and lactose present.</p><details><summary>Show solution</summary><p>Low: the repressor is released, but low cAMP means CAP doesn't activate.</p></details></div>
<div class="prob"><p>An enhancer variant 50 kb from a gene is associated with disease. How might it act?</p><details><summary>Show solution</summary><p>It may alter a transcription-factor binding site, changing how much (or where) the gene is expressed, via DNA looping to its promoter.</p></details></div>
<div class="prob"><p>What network motif would you build to make a cell "remember" a transient signal?</p><details><summary>Show solution</summary><p>Positive feedback (e.g. a factor activating its own gene) creates a bistable switch that stays on after the signal fades.</p></details></div>
</div>
''', ['d4-9', 'd4-10'])

add('d4-12', 'Foundation', r'''
<p>Genetics is the science of heredity: how traits pass from parents to offspring and how genes and environment shape them. It's the foundation for medical genetics, breeding, evolution and genomics.</p>
<h2>Core ideas</h2>
<h3>Genes, alleles, genotype, phenotype</h3>
<p>A <b>gene</b> is a DNA segment with a function; versions are <b>alleles</b>. Diploid organisms carry two copies of each autosomal gene (one from each parent): homozygous if alike, heterozygous if different. Genotype is the allele combination; phenotype is the observed trait, shaped by genotype and environment.</p>
<h3>Meiosis: the physical basis</h3>
<p>Gametes form by meiosis: one round of DNA replication, two divisions, giving four haploid cells. Homologous chromosomes pair and <b>cross over</b> (exchanging segments), and they assort independently. Result: every gamete is genetically unique. Errors in chromosome separation (non-disjunction) cause aneuploidies like trisomy 21.</p>
<h3>Dominance and its variations</h3>
<ul><li><b>Complete dominance:</b> one allele masks the other in heterozygotes.</li>
<li><b>Incomplete dominance:</b> heterozygote is intermediate.</li>
<li><b>Codominance:</b> both expressed (AB blood type).</li>
<li><b>Multiple alleles</b> (ABO), <b>pleiotropy</b> (one gene, many traits), <b>epistasis</b> (one gene masks another), <b>penetrance</b> and <b>expressivity</b> (not everyone with a genotype shows the trait, or equally).</li></ul>
<h3>Patterns of inheritance</h3>
<p>Autosomal dominant (Huntington's: affected in every generation), autosomal recessive (cystic fibrosis: skips generations, carriers are unaffected), X-linked recessive (haemophilia: mostly males, passed through carrier mothers), mitochondrial (maternal). Read pedigrees to infer them.</p>
<h3>Linkage and mapping</h3>
<p>Genes close together on a chromosome tend to be inherited together. Recombination frequency between two loci estimates their distance (1% ≈ 1 centimorgan ≈ ~1 Mb in humans). This was how genes were mapped before sequencing and is still how GWAS signals relate to linkage disequilibrium.</p>
<h3>Complex traits</h3>
<p>Height, diabetes risk, intelligence and most diseases are <b>polygenic</b>: influenced by many variants of small effect plus environment. <b>Heritability</b> is the fraction of trait variance in a population due to genetic differences; it's population-specific and doesn't say how changeable a trait is. Polygenic scores sum many variants' effects to estimate risk.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Two carriers of a recessive disease allele have a child. Probability the child is affected? A carrier?</p><details><summary>Show solution</summary><p>1/4 affected; 1/2 carriers.</p></details></div>
<div class="prob"><p>A father with an X-linked recessive disorder and a non-carrier mother: risk to sons and daughters?</p><details><summary>Show solution</summary><p>Sons: 0 (they get his Y). Daughters: all carriers, unaffected.</p></details></div>
<div class="prob"><p>Blood types: A (genotype AO) × B (BO). Possible children's types and probabilities?</p><details><summary>Show solution</summary><p>AB, A, B, O each 1/4.</p></details></div>
<div class="prob"><p>Two genes show 8% recombination. Distance?</p><details><summary>Show solution</summary><p>About 8 cM.</p></details></div>
</div>
''', ['d4-8'])

add('d4-13', 'Core', r'''
<p>Mendel's laws describe inheritance in families; population genetics scales them up to whole populations and over generations. It's the mathematical core of evolution, and it's used to interpret genetic variants, design association studies and understand disease prevalence.</p>
<h2>Core ideas</h2>
<h3>Mendel's laws</h3>
<p>From pea experiments (1860s): <b>segregation</b> (each parent passes one of its two alleles at random) and <b>independent assortment</b> (genes on different chromosomes are inherited independently). A monohybrid cross Aa × Aa gives 1 AA : 2 Aa : 1 aa (3:1 phenotypes with dominance); a dihybrid cross gives 9:3:3:1. Test with a chi-squared test.</p>
<h3>Hardy–Weinberg equilibrium</h3>
<p>For a locus with allele frequencies $p$ and $q=1-p$, random mating gives genotype frequencies</p>
$$p^2\;(\text{AA}),\quad2pq\;(\text{Aa}),\quad q^2\;(\text{aa}),$$
<p>unchanged across generations if there's no selection, mutation, migration or drift, and the population is large. It's the null model: deviations signal something interesting (or a genotyping error, so it's a standard quality-control check).</p>
<h3>The forces of evolution</h3>
<ul><li><b>Mutation:</b> the ultimate source of new alleles (slow: ~10⁻⁸ per base per generation in humans).</li>
<li><b>Natural selection:</b> alleles that raise fitness increase. With a selective advantage $s$, a beneficial allele's frequency rises roughly logistically.</li>
<li><b>Genetic drift:</b> random sampling of alleles each generation. Strong in small populations: neutral alleles fix or are lost purely by chance; the probability a new neutral mutation fixes is $1/2N$.</li>
<li><b>Gene flow (migration)</b> homogenises populations.</li>
<li><b>Non-random mating</b> (inbreeding raises homozygosity, exposing recessive diseases).</li></ul>
<div class="viz" data-viz="drift"></div>
<h3>Bottlenecks and founder effects</h3>
<p>A population passing through a small size loses variation and can carry unusual allele frequencies, explaining higher rates of specific diseases in founder populations (Ashkenazi Jewish, Finnish, Amish communities).</p>
<h3>Linkage disequilibrium</h3>
<p>Nearby alleles are inherited together over generations, creating correlations (LD) that decay with recombination. GWAS uses LD: a genotyped marker "tags" nearby causal variants.</p>
<h3>Population structure</h3>
<p>Allele frequencies differ between populations; ignoring structure creates false associations. PCA on genotypes reveals ancestry and is routinely included as a covariate.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Cystic fibrosis affects 1 in 2500 births in a population. Carrier frequency?</p><details><summary>Show solution</summary><p>$q^2=1/2500\Rightarrow q=0.02$, $p=0.98$; carriers $2pq\approx0.039$, about 1 in 25.</p></details></div>
<div class="prob"><p>Observed: 50 AA, 20 Aa, 30 aa. Is this in HWE?</p><details><summary>Show solution</summary><p>$p=(100+20)/200=0.6$. Expected 36, 48, 16. Large heterozygote deficit; $\chi^2\approx5.4+16.3+12.3=34$: strongly not in HWE (inbreeding, structure, or genotyping error).</p></details></div>
<div class="prob"><p>In a population of 50, what's the chance a new neutral mutation eventually fixes?</p><details><summary>Show solution</summary><p>$1/(2\times50)=1\%$.</p></details></div>
</div>
''', ['d4-12', 'd1-25'])

add('d4-14', 'Core', r'''
<p>Mutations are changes in DNA. They're the raw material of evolution, the cause of genetic diseases and cancer, and the variants that genomic medicine tries to interpret. Knowing their types and consequences is essential for variant analysis.</p>
<h2>Core ideas</h2>
<h3>Types by scale</h3>
<ul><li><b>Point mutations (SNVs):</b> one base changed. Transitions (purine↔purine, more common) vs transversions.</li>
<li><b>Small insertions/deletions (indels).</b></li>
<li><b>Structural variants:</b> large deletions, duplications, inversions, translocations (the Philadelphia chromosome BCR–ABL in leukaemia), copy-number variants.</li>
<li><b>Aneuploidy and polyploidy:</b> whole chromosomes or genomes gained or lost.</li>
<li><b>Repeat expansions:</b> CAG repeats in Huntington's disease; longer repeats, earlier onset.</li></ul>
<h3>Effects in coding regions</h3>
<table><tr><th>Type</th><th>Effect</th></tr>
<tr><td>Synonymous (silent)</td><td>same amino acid; usually neutral (can affect splicing)</td></tr>
<tr><td>Missense</td><td>different amino acid; neutral to severe depending on position and chemistry</td></tr>
<tr><td>Nonsense</td><td>premature stop; usually loss of function</td></tr>
<tr><td>Frameshift</td><td>indel not divisible by 3; scrambles the rest</td></tr>
<tr><td>Splice-site</td><td>exon skipping or intron retention</td></tr></table>
<p>Non-coding variants can alter promoters, enhancers, UTRs or splicing. Most disease-associated GWAS variants are non-coding.</p>
<h3>Functional consequences</h3>
<p>Loss of function (most recessive diseases), haploinsufficiency (one working copy isn't enough), gain of function, dominant negative (a faulty subunit poisons a complex).</p>
<h3>Causes</h3>
<p>Replication errors, spontaneous chemistry (deamination of cytosine, especially methylated C → T, which is why CpG sites mutate often), reactive oxygen species, UV (thymine dimers), ionising radiation (double-strand breaks), chemical mutagens (tobacco carcinogens). Cancers carry characteristic "mutational signatures" revealing their causes.</p>
<h3>Repair</h3>
<p>Base excision, nucleotide excision (UV damage; defective in xeroderma pigmentosum), mismatch repair, and double-strand break repair by homologous recombination (BRCA1/2; PARP inhibitors exploit its loss) or non-homologous end joining (error-prone; CRISPR editing relies on it).</p>
<h3>Germline vs somatic; rates</h3>
<p>Germline mutations are inherited; somatic ones arise in body cells (cancer, mosaicism). Each human is born with ~60–70 new germline point mutations, more with older fathers. Variant interpretation (ACMG guidelines) classifies variants from benign to pathogenic using population frequency, conservation, computational predictions and functional evidence.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 4-bp deletion in exon 2 of a 10-exon gene. Likely consequence?</p><details><summary>Show solution</summary><p>Frameshift, likely a premature stop and nonsense-mediated decay: loss of function.</p></details></div>
<div class="prob"><p>Why is a Gly→Pro missense in a collagen helix likely damaging, while Leu→Ile on a protein surface may not be?</p><details><summary>Show solution</summary><p>Collagen's triple helix needs Gly every third position and Pro is rigid; Leu→Ile is a conservative hydrophobic swap at a tolerant position.</p></details></div>
<div class="prob"><p>Why are C→T changes at CpG sites so common?</p><details><summary>Show solution</summary><p>Methylated cytosine spontaneously deaminates to thymine, which isn't recognised as foreign the way uracil is.</p></details></div>
</div>
''', ['d4-10', 'd4-12'])

add('d4-15', 'Core', r'''
<p>Epigenetics covers heritable changes in gene activity that don't change the DNA sequence. It's how cells remember their identity through divisions, how the environment leaves marks on gene expression, and a growing target for cancer drugs and ageing research.</p>
<h2>Core ideas</h2>
<h3>Chromatin</h3>
<p>DNA wraps ~1.65 turns around a histone octamer (two each of H2A, H2B, H3, H4) to form a <b>nucleosome</b>. Nucleosomes pack further into chromatin. <b>Euchromatin</b> is open and active; <b>heterochromatin</b> is compact and silent.</p>
<h3>DNA methylation</h3>
<p>Methyl groups added to cytosines, mostly at CpG dinucleotides, by DNMT enzymes. Methylated promoters (especially CpG islands) are usually silenced. DNMT1 copies the pattern after replication, so it's inherited through cell division. TET enzymes remove it. Used for X-chromosome inactivation, genomic imprinting (some genes expressed only from the maternal or paternal copy), and silencing transposons.</p>
<h3>Histone modifications</h3>
<p>Histone tails carry chemical marks: acetylation (H3K27ac: active enhancers; loosens chromatin), methylation (H3K4me3: active promoters; H3K27me3: Polycomb repression; H3K9me3: heterochromatin), phosphorylation and more. Enzymes "write" (HATs, methyltransferases), "erase" (HDACs, demethylases) and "read" marks (bromodomains read acetylation). The combination is sometimes called a histone code.</p>
<h3>Chromatin remodelling and 3D structure</h3>
<p>ATP-dependent remodellers (SWI/SNF) slide or evict nucleosomes. The genome folds into loops and topologically associating domains (TADs) held by cohesin and CTCF, bringing enhancers to the right promoters.</p>
<h3>Non-coding RNAs</h3>
<p>XIST coats and silences one X chromosome in female mammals; piRNAs silence transposons in the germline.</p>
<h3>Development, environment and disease</h3>
<ul><li>Cell differentiation progressively locks in epigenetic states (Waddington's landscape).</li>
<li>Cancer: widespread hypomethylation plus hypermethylation silencing tumour suppressors. Drugs: DNMT inhibitors (azacitidine), HDAC inhibitors, EZH2 inhibitors.</li>
<li><b>Epigenetic clocks:</b> methylation at specific CpGs predicts age accurately.</li>
<li>Diet, stress and toxins can change marks; claims of transgenerational inheritance in humans remain debated (stronger evidence in plants and worms).</li></ul>
<h3>Measuring</h3>
<p>Bisulfite sequencing (converts unmethylated C to U, leaving methylated C), methylation arrays, ChIP-seq/CUT&amp;Tag for histone marks, ATAC-seq for accessibility, long-read sequencing detects methylation directly.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Bisulfite treatment followed by sequencing reads "TG" at a CpG site. Was the C methylated?</p><details><summary>Show solution</summary><p>No: unmethylated C converted to U (read as T). A methylated C would still read C.</p></details></div>
<div class="prob"><p>Why are calico cats almost always female?</p><details><summary>Show solution</summary><p>The orange/black coat gene is on the X. Random X inactivation in females creates patches; males have one X (except rare XXY).</p></details></div>
<div class="prob"><p>An HDAC inhibitor is added to cells. Predicted effect on chromatin and on silenced genes?</p><details><summary>Show solution</summary><p>Histone acetylation rises, chromatin opens, and some silenced genes are re-expressed.</p></details></div>
</div>
''', ['d4-11'])

add('d4-16', 'Core', r'''
<p>Genomes are physically organised into chromosomes, and their sequence is organised into genes, regulatory elements and a surprising amount of repetitive DNA. Knowing this structure is the foundation for interpreting sequencing data and genome variation.</p>
<h2>Core ideas</h2>
<h3>Chromosomes</h3>
<p>Humans have 23 pairs: 22 autosomes plus XX or XY. Each chromosome is one long DNA molecule (chr1: ~248 Mb) with a <b>centromere</b> (attachment point for the spindle during division) and <b>telomeres</b> at the ends. A karyotype images condensed chromosomes; G-banding gives each a recognisable barcode. Bacteria usually have a single circular chromosome plus plasmids.</p>
<h3>Packing</h3>
<p>From 2 nm DNA → 11 nm nucleosome "beads on a string" → chromatin fibres → loops → domains → chromosome territories in the nucleus → fully condensed mitotic chromosomes, compacted ~10,000-fold.</p>
<h3>What's in the human genome</h3>
<table><tr><th>Component</th><th>Share (approx.)</th></tr>
<tr><td>Protein-coding exons</td><td>~1–2% (~20,000 genes)</td></tr>
<tr><td>Introns</td><td>~25%</td></tr>
<tr><td>Regulatory elements (promoters, enhancers)</td><td>a few % (estimates vary)</td></tr>
<tr><td>Non-coding RNA genes</td><td>tens of thousands of genes</td></tr>
<tr><td>Transposable elements (LINEs, SINEs like Alu, LTRs)</td><td>~45%</td></tr>
<tr><td>Satellites, segmental duplications, other repeats</td><td>remainder</td></tr></table>
<p>Genome size doesn't track complexity (the "C-value paradox"): some amoebae and onions have far larger genomes than humans, mostly from repeats. Gene number doesn't either: humans have about as many protein-coding genes as a small worm.</p>
<h3>Gene structure</h3>
<p>Promoter, 5′ UTR, exons and introns, 3′ UTR, polyadenylation signal; plus distant enhancers. Genes can overlap or sit on either strand. Gene families arise by duplication; pseudogenes are dead copies.</p>
<h3>Reference genomes and coordinates</h3>
<p>The human reference (GRCh38; the complete telomere-to-telomere T2T-CHM13 assembly finished in 2022) gives coordinates like chr7:117,559,590. Pangenome references capture diversity across many individuals. Annotation (Ensembl, GENCODE, RefSeq) marks genes and features. Always check which assembly a dataset uses.</p>
<h3>Mitochondrial genome</h3>
<p>16,569 bp, 37 genes, maternally inherited, many copies per cell.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>If the haploid genome is 3.1 Gb and protein-coding sequence is 1.5%, how many bases code for protein?</p><details><summary>Show solution</summary><p>~46 Mb.</p></details></div>
<div class="prob"><p>Why do reads from repetitive regions cause problems in sequencing analysis?</p><details><summary>Show solution</summary><p>Short reads from repeats map equally well to many places, so their origin is ambiguous; long reads or careful filtering are needed.</p></details></div>
<div class="prob"><p>A variant is reported at a position on GRCh37 but your annotation uses GRCh38. What must you do?</p><details><summary>Show solution</summary><p>Lift over the coordinates (e.g. with CrossMap or UCSC liftOver); positions differ between assemblies.</p></details></div>
</div>
''', ['d4-15', 'd4-8'])

add('d4-17', 'Core', r'''
<p>Proteins do almost everything in cells, and their function follows from their 3D shape. Understanding how sequence determines structure and how structure creates function is central to biochemistry, drug design and protein engineering.</p>
<h2>Core ideas</h2>
<h3>Four levels of structure</h3>
<ol><li><b>Primary:</b> the amino-acid sequence, written N- to C-terminus.</li>
<li><b>Secondary:</b> local backbone patterns held by hydrogen bonds: α-helices (3.6 residues per turn) and β-sheets (parallel or antiparallel strands), plus turns and loops. The peptide bond is planar; backbone angles φ and ψ are restricted (Ramachandran plot).</li>
<li><b>Tertiary:</b> the full 3D fold of one chain, driven mainly by burying hydrophobic side chains (the hydrophobic effect), plus hydrogen bonds, salt bridges and disulfides.</li>
<li><b>Quaternary:</b> multiple chains assembled (haemoglobin: α₂β₂).</li></ol>
<p>Folds are built from recurring <b>domains</b> (~50–250 residues) that are often independent folding units and evolutionary modules (kinase domain, SH2, immunoglobulin fold).</p>
<h3>Folding</h3>
<p>Anfinsen showed that sequence alone determines structure: denatured ribonuclease refolds spontaneously. Folding follows a funnel-shaped energy landscape, not a random search (Levinthal's paradox). Folded proteins are only marginally stable (~20–60 kJ/mol). Chaperones prevent aggregation. Misfolding and aggregation cause Alzheimer's, Parkinson's and prion diseases. Intrinsically disordered proteins (~30% of human proteins have long disordered regions) function without a fixed fold, often in signalling and in forming liquid-like condensates.</p>
<h3>Structure enables function</h3>
<ul><li><b>Binding:</b> specificity from shape and chemical complementarity (antibody–antigen, receptor–hormone).</li>
<li><b>Catalysis:</b> active sites position catalytic residues precisely.</li>
<li><b>Allostery:</b> binding at one site changes activity at another through conformational change. Haemoglobin's cooperative O₂ binding gives its sigmoidal curve.</li>
<li><b>Motors and machines:</b> myosin, kinesin, ATP synthase convert chemical energy to motion.</li>
<li><b>Structure:</b> collagen, keratin, actin.</li></ul>
<h3>Determining and predicting structure</h3>
<p>X-ray crystallography, cryo-electron microscopy (Nobel 2017), NMR. The Protein Data Bank holds over 200,000 structures. AlphaFold2 (Nobel 2024) predicts structures from sequence with often near-experimental accuracy, and AlphaFold3 and related models predict complexes with other molecules.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A protein's surface residue changes from Lys to Glu. What might change?</p><details><summary>Show solution</summary><p>Charge flips from + to −, possibly disrupting a salt bridge, a binding interface or solubility.</p></details></div>
<div class="prob"><p>Why does cooking an egg turn it white and solid, irreversibly?</p><details><summary>Show solution</summary><p>Heat unfolds the proteins, exposing hydrophobic cores that stick together into an aggregated network that can't refold.</p></details></div>
<div class="prob"><p>Why is haemoglobin's sigmoidal binding curve useful?</p><details><summary>Show solution</summary><p>It loads O₂ almost fully in the lungs yet releases a large fraction in tissues across a modest pressure drop.</p></details></div>
</div>
''', ['d3-23', 'd4-10'])

add('d4-18', 'Core', r'''
<p>Enzymes are protein (and some RNA) catalysts that make life's chemistry fast and controllable. Enzyme kinetics quantifies how they work and how inhibitors (most drugs among them) affect them.</p>
<h2>Core ideas</h2>
<h3>How enzymes accelerate reactions</h3>
<p>They lower the activation energy by binding and stabilising the transition state more tightly than the substrate. Strategies: proximity and orientation, acid–base catalysis (His, Asp, Glu), covalent catalysis (serine proteases' catalytic triad), metal ions, and strain. Rate enhancements reach 10⁶–10¹⁷. Enzymes are highly specific and work in mild conditions; they don't change equilibrium.</p>
<h3>Michaelis–Menten kinetics</h3>
<p>Model: $\text{E}+\text{S}\rightleftharpoons\text{ES}\to\text{E}+\text{P}$. With the steady-state assumption:</p>
$$v_0=\frac{V_{max}[\text{S}]}{K_m+[\text{S}]}$$
<ul><li>$V_{max}=k_{cat}[\text{E}]_T$: maximum rate when saturated.</li>
<li>$K_m$: substrate concentration at half $V_{max}$; roughly inversely related to affinity.</li>
<li>$k_{cat}$ (turnover number): reactions per active site per second (carbonic anhydrase: ~10⁶ s⁻¹).</li>
<li>$k_{cat}/K_m$: catalytic efficiency; its upper limit ~10⁸–10⁹ M⁻¹s⁻¹ is set by diffusion ("perfect" enzymes).</li></ul>
<p>At low [S] the rate is ~linear in [S]; at high [S] it plateaus. Fit $V_{max}$ and $K_m$ by nonlinear regression (the Lineweaver–Burk double-reciprocal plot is useful for visualising inhibition but poor for fitting).</p>
<h3>Inhibition</h3>
<div class="viz" data-viz="michaelis"></div>
<ul><li><b>Competitive:</b> inhibitor binds the active site; apparent $K_m$ rises by $(1+[I]/K_i)$; $V_{max}$ unchanged. Overcome by excess substrate. Statins compete with HMG-CoA.</li>
<li><b>Non-competitive:</b> binds elsewhere; $V_{max}$ falls, $K_m$ unchanged.</li>
<li><b>Uncompetitive:</b> binds only ES; both fall.</li>
<li><b>Irreversible / covalent:</b> aspirin acetylates COX; penicillin acylates bacterial transpeptidases; many modern covalent kinase inhibitors.</li></ul>
<p>IC₅₀ (concentration giving 50% inhibition) depends on assay conditions; $K_i$ is intrinsic. For competitive inhibitors, $IC_{50}=K_i(1+[S]/K_m)$ (Cheng–Prusoff).</p>
<h3>Regulation</h3>
<p>Allosteric enzymes (often multi-subunit) show sigmoidal kinetics and respond to effectors; feedback inhibition by pathway end products; phosphorylation; zymogens activated by cleavage (digestive proteases, blood clotting); compartmentalisation.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>$V_{max}=100$ µM/min, $K_m=5$ µM. Rate at 5, 15, 45 µM?</p><details><summary>Show solution</summary><p>50, 75, 90 µM/min.</p></details></div>
<div class="prob"><p>A competitive inhibitor at $[I]=K_i$: what substrate concentration restores half of $V_{max}$?</p><details><summary>Show solution</summary><p>Apparent $K_m=2K_m$, so $[S]=2K_m$.</p></details></div>
<div class="prob"><p>$k_{cat}=200$ s⁻¹, $[E]=10$ nM. $V_{max}$?</p><details><summary>Show solution</summary><p>2 µM/s.</p></details></div>
<div class="prob"><p>An inhibitor has $K_i=10$ nM (competitive). In an assay with $[S]=K_m$, what IC₅₀ will you measure?</p><details><summary>Show solution</summary><p>$10(1+1)=20$ nM.</p></details></div>
</div>
''', ['d4-17', 'd3-9'])

add('d4-19', 'Core', r'''
<p>Cells constantly sense and respond to their environment and to each other: hormones, growth factors, neurotransmitters, light, mechanical forces. Signal transduction pathways relay these messages inside the cell, and their errors underlie cancer, diabetes and immune disorders. Most drugs act on signalling proteins.</p>
<h2>Core ideas</h2>
<h3>The basic logic</h3>
<p>Signal (ligand) → receptor → transduction (relay, amplification, integration) → response (change in metabolism, gene expression, movement, division or death) → termination. Signals can be endocrine (hormones via blood), paracrine (nearby cells), autocrine (self), juxtacrine (direct contact), or synaptic.</p>
<h3>Receptor classes</h3>
<ul><li><b>G protein-coupled receptors (GPCRs):</b> 7-transmembrane receptors, ~800 in humans, targets of ~1/3 of approved drugs. Activated receptor makes Gα swap GDP for GTP; Gα and Gβγ regulate effectors. Gs → adenylyl cyclase → cAMP → PKA; Gq → phospholipase C → IP₃ (releases Ca²⁺) and DAG (activates PKC); Gi inhibits cAMP. Examples: adrenaline (β-adrenergic), opioid, dopamine receptors; vision (rhodopsin) and smell.</li>
<li><b>Receptor tyrosine kinases (RTKs):</b> ligand binding dimerises receptors, which phosphorylate each other; phosphotyrosines recruit SH2-domain proteins. EGFR, insulin receptor, HER2. Lead to the <b>Ras–MAPK</b> pathway (Ras → Raf → MEK → ERK → proliferation) and <b>PI3K–AKT–mTOR</b> (growth, survival, metabolism), both mutated in many cancers.</li>
<li><b>Ion channel receptors:</b> fast synaptic signals (acetylcholine, GABA receptors).</li>
<li><b>Nuclear receptors:</b> steroid and thyroid hormones cross the membrane and act as transcription factors.</li>
<li>Others: cytokine receptors with JAK–STAT; TGF-β/SMAD; Notch, Wnt and Hedgehog in development; Toll-like receptors in innate immunity.</li></ul>
<h3>Principles</h3>
<ul><li><b>Amplification:</b> one receptor activates many G proteins; each enzyme makes many second messengers. A single photon can be detected by a rod cell.</li>
<li><b>Second messengers:</b> cAMP, cGMP, Ca²⁺, IP₃, DAG.</li>
<li><b>Switches:</b> phosphorylation by kinases (~500 in humans) and removal by phosphatases; GTPases on/off with GTP/GDP.</li>
<li><b>Scaffolds</b> organise pathway components; <b>crosstalk</b> integrates signals; <b>feedback</b> shapes timing; <b>desensitisation</b> (receptor phosphorylation, arrestin, internalisation) adapts to persistent signals.</li></ul>
<h3>In disease and drugs</h3>
<p>Activating mutations (Ras, BRAF V600E, EGFR) drive cancers; kinase inhibitors (imatinib for BCR-ABL, osimertinib for EGFR) block them. Insulin resistance in type 2 diabetes is defective signalling. Beta blockers, antihistamines, opioids and GLP-1 agonists all act on GPCRs.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Cholera toxin locks Gαs in the GTP-bound state. Predict the effect in gut cells.</p><details><summary>Show solution</summary><p>Constant adenylyl cyclase activity, high cAMP, PKA opens the CFTR chloride channel; chloride and water pour into the gut: severe diarrhoea.</p></details></div>
<div class="prob"><p>Why does mutant Ras that can't hydrolyse GTP cause cancer?</p><details><summary>Show solution</summary><p>Ras stays "on", continuously driving MAPK proliferation signals regardless of growth factors.</p></details></div>
<div class="prob"><p>Steroid hormones act slowly (hours) while adrenaline acts in seconds. Why?</p><details><summary>Show solution</summary><p>Steroids change gene transcription and protein synthesis; adrenaline acts via a GPCR and second messengers that modify existing proteins.</p></details></div>
</div>
''', ['d4-17', 'd4-4'])

add('d4-20', 'Core', r'''
<p>Cells reproduce by duplicating their contents and dividing. The cell cycle is tightly controlled by checkpoints; when that control fails, cells divide unchecked, which is cancer. Many anticancer drugs target division.</p>
<h2>Core ideas</h2>
<h3>Phases</h3>
<p><b>G1</b> (growth; decide whether to divide) → <b>S</b> (DNA replication) → <b>G2</b> (prepare; check replication) → <b>M</b> (mitosis and cytokinesis). Cells can exit to <b>G0</b> (quiescence, like most neurons and resting lymphocytes). A typical human cell in culture cycles in ~24 hours; early embryos much faster.</p>
<h3>Mitosis</h3>
<ol><li><b>Prophase:</b> chromosomes condense (two sister chromatids each); spindle forms from centrosomes.</li>
<li><b>Prometaphase:</b> nuclear envelope breaks down; microtubules attach to kinetochores at centromeres.</li>
<li><b>Metaphase:</b> chromosomes align at the cell's equator.</li>
<li><b>Anaphase:</b> cohesin is cleaved by separase; sister chromatids pulled to opposite poles.</li>
<li><b>Telophase and cytokinesis:</b> nuclei re-form; an actomyosin ring pinches the cell in two (plants build a cell plate).</li></ol>
<p>Result: two genetically identical diploid daughters. Compare <b>meiosis</b>: two divisions, four haploid gametes, crossing over (see genetics).</p>
<h3>Control machinery</h3>
<p><b>Cyclins</b> rise and fall through the cycle and activate <b>cyclin-dependent kinases (CDKs)</b>, which phosphorylate targets to trigger each transition. Key players: cyclin D–CDK4/6 phosphorylates <b>Rb</b>, releasing E2F to start S-phase genes (the "restriction point", after which the cell is committed). CDK inhibitors (p21, p27, p16) apply the brakes. The anaphase-promoting complex (APC/C) destroys cyclins and securin to exit mitosis.</p>
<h3>Checkpoints</h3>
<ul><li><b>G1/S:</b> is the DNA damaged? Are conditions favourable? <b>p53</b> ("guardian of the genome") halts the cycle or triggers apoptosis after damage.</li>
<li><b>G2/M:</b> is replication complete and correct?</li>
<li><b>Spindle assembly checkpoint:</b> are all chromosomes attached? Prevents aneuploidy.</li></ul>
<h3>Cancer and therapy</h3>
<p>Tumours typically have mutations that activate drivers (cyclin D amplification, Ras) and disable brakes (p53, Rb, p16). Therapies: DNA-damaging chemotherapy, antimetabolites (block S phase), microtubule drugs (taxol stabilises, vincristine destabilises; both arrest mitosis), and CDK4/6 inhibitors (palbociclib) in breast cancer.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A cell has 46 chromosomes in G1. How many chromatids in G2? Chromosomes in each daughter?</p><details><summary>Show solution</summary><p>92 chromatids (46 chromosomes, each with 2); 46 in each daughter.</p></details></div>
<div class="prob"><p>Flow cytometry of DNA content shows peaks at 2N and 4N. What do they represent?</p><details><summary>Show solution</summary><p>2N: G1 (and G0) cells; 4N: G2/M; cells between are in S phase.</p></details></div>
<div class="prob"><p>Why does losing p53 make cancer cells more likely to accumulate further mutations?</p><details><summary>Show solution</summary><p>Damaged cells no longer arrest or die, so they keep dividing with errors, accelerating genomic instability.</p></details></div>
</div>
''', ['d4-8', 'd4-19'])
