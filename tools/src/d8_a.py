import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d8-1', 'Foundation', r'''
<p>Bioinformatics runs on public data. Knowing which databases hold what, and the file formats they use, is the first practical skill: almost every analysis starts by downloading a reference genome, annotations, sequences or structures.</p>
<h2>Core ideas</h2>
<h3>Major databases</h3>
<table><tr><th>Data</th><th>Resources</th></tr>
<tr><td>Nucleotide sequences</td><td>GenBank / ENA / DDBJ (synchronised archives), RefSeq (curated)</td></tr>
<tr><td>Raw sequencing reads</td><td>SRA, ENA, GEO (expression studies)</td></tr>
<tr><td>Genomes and annotation</td><td>Ensembl, UCSC Genome Browser, NCBI Genome, GENCODE</td></tr>
<tr><td>Proteins</td><td>UniProt (Swiss-Prot curated, TrEMBL automatic)</td></tr>
<tr><td>Structures</td><td>PDB, AlphaFold Protein Structure Database</td></tr>
<tr><td>Variants</td><td>dbSNP, gnomAD (population frequencies), ClinVar (clinical), COSMIC (cancer)</td></tr>
<tr><td>Expression atlases</td><td>GTEx, Human Protein Atlas, CELLxGENE (single-cell)</td></tr>
<tr><td>Pathways and function</td><td>Gene Ontology, KEGG, Reactome, STRING (interactions)</td></tr>
<tr><td>Chemistry</td><td>PubChem, ChEMBL (bioactivity), DrugBank</td></tr>
<tr><td>Literature</td><td>PubMed, Europe PMC</td></tr></table>
<h3>Identifiers</h3>
<p>Use stable IDs, not names: Ensembl gene IDs (ENSG00000141510 = TP53), RefSeq accessions (NM_000546.6, with version numbers), UniProt accessions (P04637). Gene symbols change and collide (and spreadsheets have famously converted symbols like SEPT2 into dates). Map between ID systems carefully (BioMart, mygene, UniProt ID mapping).</p>
<h3>Common formats</h3>
<table><tr><th>Format</th><th>Holds</th></tr>
<tr><td>FASTA / FASTQ</td><td>sequences / reads with qualities (next lesson)</td></tr>
<tr><td>SAM / BAM / CRAM</td><td>reads aligned to a reference</td></tr>
<tr><td>VCF</td><td>variants with genotypes</td></tr>
<tr><td>BED</td><td>genomic intervals (0-based, half-open)</td></tr>
<tr><td>GTF / GFF3</td><td>gene annotations (1-based, closed)</td></tr>
<tr><td>bigWig / bedGraph</td><td>signal tracks (coverage)</td></tr>
<tr><td>PDB / mmCIF</td><td>3D structures</td></tr>
<tr><td>h5ad, loom, MTX</td><td>single-cell count matrices</td></tr></table>
<p>The coordinate conventions bite everyone: BED is 0-based half-open (the first base is 0, end is exclusive), while GTF, VCF and SAM are 1-based. Always check the genome assembly (GRCh37 vs GRCh38) and chromosome naming ("chr1" vs "1").</p>
<h3>Accessing data programmatically</h3>
<p>Most databases have REST APIs (Ensembl REST, NCBI E-utilities, UniProt), plus bulk FTP downloads. Tools: Biopython's Entrez, <code>pysam</code>, <code>pyranges</code>, <code>bedtools</code>, SRA Toolkit / fasterq-dump.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A BED line reads <code>chr1 99 200</code>. What 1-based positions does it cover, and how many bases?</p><details><summary>Show solution</summary><p>Positions 100–200 inclusive (1-based); 101 bases.</p></details></div>
<div class="prob"><p>Where would you find how common a variant is in the general population?</p><details><summary>Show solution</summary><p>gnomAD.</p></details></div>
<div class="prob"><p>Why record transcript versions (NM_000546.6 vs .5) in variant reports?</p><details><summary>Show solution</summary><p>Transcript sequences change between versions, which can shift coordinates and protein-change notation.</p></details></div>
</div>
''', ['d4-16'])

add('d8-2', 'Foundation', r'''
<p>FASTA and FASTQ are the most common text formats in bioinformatics: FASTA for sequences, FASTQ for sequencing reads with per-base quality scores. Every pipeline reads and writes them, so you should be able to parse them in your sleep.</p>
<h2>Core ideas</h2>
<h3>FASTA</h3>
<p>Each record is a header line starting with <code>&gt;</code> (ID and optional description) followed by one or more lines of sequence.</p>
''' + C('''
>sp|P04637|P53_HUMAN Cellular tumor antigen p53
MEEPQSDPSVEPPLSQETFSDLWKLLPENNVLSPLPSQAMDDLMLSPDDIEQWFTEDPGP
RMPEAAPPVAPAPAAPTPAAPAPAPSWPLSSSVPSQKTYQGSYGFRLGFLHSGTAKSVTC
''') + r'''
<p>Used for genomes, transcripts, proteins and primers. Large genome FASTAs are indexed (<code>samtools faidx</code> creates a .fai) for random access to regions. Soft-masked genomes mark repeats in lowercase.</p>
<h3>FASTQ</h3>
<p>Four lines per read: <code>@</code>ID, sequence, <code>+</code> (optionally repeated ID), and a quality string with one character per base.</p>
''' + C('''
@A00123:45:HXXXX:1:1101:1000:2000 1:N:0:ACGT
GATTTGGGGTTCAAAGCAGTATCGATCAAATAGTAAATCCATTTGTTCAACTCACAGTTT
+
!''*((((***+))%%%++)(%%%%).1***-+*''))**55CCF>>>>>>CCCCCCC65
''') + r'''
<h3>Phred quality scores</h3>
<p>$Q=-10\log_{10}P_{error}$: Q10 = 1 in 10 error, Q20 = 1 in 100, Q30 = 1 in 1000, Q40 = 1 in 10,000. Encoded as ASCII characters with offset 33 (Phred+33): character code − 33 = Q. So "I" (73) is Q40 and "5" (53) is Q20. Quality usually drops along Illumina reads.</p>
<h3>Paired-end reads</h3>
<p>Two files (R1, R2) with reads from both ends of each DNA fragment, in the same order. Keep them synchronised through every step. The distance between mates (insert size) helps alignment and structural variant detection.</p>
<h3>Working with them</h3>
''' + C('''
from Bio import SeqIO
import gzip
n, total = 0, 0
with gzip.open("sample_R1.fastq.gz", "rt") as fh:
    for rec in SeqIO.parse(fh, "fastq"):
        q = rec.letter_annotations["phred_quality"]
        n += 1; total += sum(q) / len(q)
print(n, "reads, mean quality", total / n)
''') + r'''
<p>For speed on big files use dedicated tools: <code>seqkit stats</code>, <code>seqtk</code>, FastQC for quality reports, fastp or Trim Galore for adapter and quality trimming. Files are almost always gzip-compressed.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What error probability does quality character "+" (ASCII 43) represent?</p><details><summary>Show solution</summary><p>Q = 10, so 10%.</p></details></div>
<div class="prob"><p>A FASTQ file has 40,000,000 lines. How many reads?</p><details><summary>Show solution</summary><p>10 million.</p></details></div>
<div class="prob"><p>Why can't you identify a FASTQ record just by looking for lines starting with "@"?</p><details><summary>Show solution</summary><p>"@" is a valid quality character (Q31), so quality lines can start with it. Parse in groups of four lines.</p></details></div>
</div>
''', ['d8-1'])

add('d8-3', 'Foundation', r'''
<p>Sequence analysis extracts biological meaning from strings of nucleotides and amino acids: finding genes and motifs, translating, computing properties, and comparing sequences. It's the foundation for everything else in bioinformatics.</p>
<h2>Core ideas</h2>
<h3>Basic operations on DNA</h3>
<ul><li><b>Reverse complement:</b> DNA is double-stranded, so a feature may be on either strand.</li>
<li><b>GC content:</b> affects melting temperature, sequencing bias and gene density.</li>
<li><b>Translation</b> in six reading frames (three per strand); <b>open reading frames</b> (ORFs) from start to stop codon suggest protein-coding regions.</li>
<li><b>k-mer counting:</b> the frequency of every length-k substring; used for genome size estimation, assembly, contamination detection and alignment-free comparison.</li></ul>
''' + C('''
from Bio.Seq import Seq
s = Seq("ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG")
print(s.reverse_complement())
print(s.translate(to_stop=True))      # MAIVMGR
gc = (s.count("G") + s.count("C")) / len(s)
''') + r'''
<h3>Motifs</h3>
<p>Short recurring patterns with function: transcription-factor binding sites, splice sites, restriction sites, protein domains. Represented as consensus strings with ambiguity codes (IUPAC: N = any, R = A/G, Y = C/T), regular expressions, or <b>position weight matrices</b> (log-odds scores of each base at each position), visualised as sequence logos. Tools: MEME for discovery, FIMO/HOMER for scanning, JASPAR databases of TF motifs.</p>
<h3>Protein sequence analysis</h3>
<p>Molecular weight, isoelectric point, hydrophobicity profiles (transmembrane helices), signal peptides (SignalP), domains (Pfam, InterPro), disordered regions, post-translational modification sites. Protein language model embeddings now predict many properties directly.</p>
<h3>Gene prediction</h3>
<p>In prokaryotes, mostly finding long ORFs with ribosome binding sites (Prodigal). In eukaryotes, much harder because of introns: combine ab initio models (hidden Markov models capturing exon/intron structure), RNA-seq evidence and protein homology.</p>
<h3>Statistics of sequences</h3>
<p>Is a pattern significant? Compare with background models: shuffled sequences preserving composition, Markov models. A 6-bp motif occurs by chance about every $4^6=4096$ bases, so it appears ~750,000 times in the human genome.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Expected occurrences of a specific 8-mer in a random 1 Mb sequence (both strands)?</p><details><summary>Show solution</summary><p>$2\times10^6/4^8\approx30$.</p></details></div>
<div class="prob"><p>Which reading frames must you search to find all possible ORFs in a DNA sequence?</p><details><summary>Show solution</summary><p>Six: three on the given strand and three on its reverse complement.</p></details></div>
<div class="prob"><p>Write a regular expression for the EcoRI site GAATTC and explain why it's its own reverse complement.</p><details><summary>Show solution</summary><p><code>GAATTC</code>; reverse complement of GAATTC is GAATTC (a palindrome), so it matches on both strands at once.</p></details></div>
</div>
''', ['d8-2', 'd4-10'])

add('d8-4', 'Core', r'''
<p>Sequence alignment arranges two or more sequences to identify regions of similarity, which suggest shared ancestry or function. BLAST made fast similarity search of huge databases routine and is still one of the most used tools in biology.</p>
<h2>Core ideas</h2>
<h3>Scoring an alignment</h3>
<p>Matches and mismatches are scored by a <b>substitution matrix</b>; gaps by penalties. For DNA, simple match/mismatch scores. For proteins, <b>BLOSUM62</b> or PAM matrices give log-odds scores of amino acid substitutions observed in real alignments (Leu↔Ile scores positive; Trp↔Gly strongly negative). <b>Affine gap penalties</b> (open cost + smaller extension cost) reflect that one long indel is more likely than many short ones.</p>
<h3>Dynamic programming</h3>
<ul><li><b>Global (Needleman–Wunsch):</b> align sequences end to end; for similar-length homologs.</li>
<li><b>Local (Smith–Waterman):</b> best-scoring matching region; for finding domains or a gene within a genome. Same recurrence but scores can't go below 0 and you start traceback from the maximum.</li></ul>
$$F(i,j)=\max\begin{cases}F(i-1,j-1)+s(a_i,b_j)\\F(i-1,j)-d\\F(i,j-1)-d\\0\;\text{(local only)}\end{cases}$$
<p>$O(mn)$ time: fine for two genes, far too slow for searching billions of residues.</p>
<h3>BLAST</h3>
<p>A heuristic: find short exact or high-scoring "seed" word hits between query and database, extend them without gaps, then with gaps, and report high-scoring segment pairs. Variants: blastn (DNA–DNA), blastp (protein–protein), blastx (translated DNA vs protein), tblastn. Faster successors for big data: DIAMOND, MMseqs2.</p>
<h3>Statistical significance</h3>
<p>The <b>E-value</b> is the expected number of hits with at least this score by chance in a database of this size: $E=Kmne^{-\lambda S}$. E &lt; 10⁻⁵ is usually meaningful; E = 1 means you'd expect one such hit at random. Percent identity alone misleads for short alignments. Rule of thumb: proteins with &gt; 30% identity over 100+ residues are likely homologous; below ~25% is the "twilight zone".</p>
<h3>Read alignment and multiple alignment</h3>
<p>Mapping millions of short reads to a genome uses indexed methods (Burrows–Wheeler transform/FM-index: BWA, Bowtie2; splice-aware STAR/HISAT2 for RNA; minimap2 for long reads). Multiple sequence alignment (Clustal Omega, MAFFT, MUSCLE) aligns families of sequences, revealing conserved residues; it's the input for phylogenetics and for structure prediction (AlphaFold uses MSAs).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Score the alignment ACGT / AC-T with match +1, mismatch −1, gap −2.</p><details><summary>Show solution</summary><p>1 + 1 − 2 + 1 = 1.</p></details></div>
<div class="prob"><p>A BLAST hit has E = 0.5. Is it significant?</p><details><summary>Show solution</summary><p>No: you'd expect half a hit this good by chance.</p></details></div>
<div class="prob"><p>Why does searching a database twice as large roughly double the E-value of the same alignment?</p><details><summary>Show solution</summary><p>$E$ is proportional to database size $n$: more sequences give more chances for random matches.</p></details></div>
</div>
''', ['d8-3', 'd6-11'])

add('d8-5', 'Core', r'''
<p>Genome assembly reconstructs a complete genome sequence from millions of short or long reads; annotation then labels where the genes and other features are. Together they turn raw sequencing data into a reference that a whole field can use.</p>
<h2>Core ideas</h2>
<h3>The assembly problem</h3>
<p>Sequencers read fragments (Illumina: 150 bp, very accurate; PacBio HiFi: 15–25 kb at &gt;99.9% accuracy; Oxford Nanopore: up to megabases, improving accuracy). Assembly finds overlaps between reads to rebuild the original. The main obstacle is <b>repeats</b> longer than the reads: reads from repeat copies are indistinguishable, so the assembly breaks or collapses there.</p>
<h3>Algorithms</h3>
<ul><li><b>Overlap–layout–consensus:</b> compute overlaps between long reads, build a graph, find a path, call a consensus sequence (Canu, hifiasm for HiFi).</li>
<li><b>de Bruijn graphs:</b> break reads into k-mers; nodes are (k−1)-mers and edges are k-mers; the genome is a path using every edge (an Eulerian path). Efficient for huge numbers of short reads (SPAdes, MEGAHIT).</li></ul>
<p>Sequencing errors, heterozygosity (two parental haplotypes) and uneven coverage complicate graphs. Modern long-read assemblies are often haplotype-resolved and telomere-to-telomere (the human T2T genome, 2022).</p>
<h3>Scaffolding and quality</h3>
<p>Contigs (continuous sequences) are ordered and oriented into scaffolds using Hi-C (chromatin contacts), optical maps or long reads. Quality metrics: <b>N50</b> (half of the assembly is in contigs at least this long), total length versus expected genome size, <b>BUSCO</b> completeness (fraction of conserved single-copy genes found), base accuracy (QV), and contamination checks.</p>
<h3>Annotation</h3>
<ol><li>Mask repeats (RepeatMasker, transposon libraries).</li>
<li>Predict genes using evidence (RNA-seq, long-read transcripts, protein alignments) and ab initio models (BRAKER, AUGUSTUS; Prokka/Bakta for bacteria).</li>
<li>Assign functions by homology (BLAST/DIAMOND to UniProt), domains (InterPro), GO terms and pathways.</li>
<li>Non-coding RNAs, regulatory elements.</li></ol>
<p>Functional annotation propagates from experimentally studied genes; errors spread too, so treat "putative" annotations with care.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Contigs of length 50, 30, 10, 5, 5 kb (total 100 kb). N50?</p><details><summary>Show solution</summary><p>Sorted cumulative: 50 reaches 50% of 100, so N50 = 50 kb.</p></details></div>
<div class="prob"><p>Why do long reads produce far more contiguous assemblies than short reads?</p><details><summary>Show solution</summary><p>They span most repeats, so the assembler can tell where each repeat copy belongs.</p></details></div>
<div class="prob"><p>Coverage: 3 Gb genome, 600 million reads of 150 bp. Average depth?</p><details><summary>Show solution</summary><p>$9\times10^{10}/3\times10^9=30\times$.</p></details></div>
</div>
''', ['d8-4', 'd1-30'])

add('d8-6', 'Core', r'''
<p>Genomics studies whole genomes: their content, variation and function. Comparative genomics compares genomes across species or strains to find what's conserved (and so likely functional), what's new, and how genomes evolved.</p>
<h2>Core ideas</h2>
<h3>Sequencing technologies</h3>
<p>Short-read sequencing by synthesis (Illumina) dominates for resequencing and counting assays; long reads (PacBio, Nanopore) for assembly, structural variants, phasing, methylation and full-length transcripts. Costs fell from about 3 billion US dollars for the first human genome to a few hundred dollars today, faster than Moore's law.</p>
<h3>Population and functional genomics</h3>
<p>Large projects (1000 Genomes, gnomAD, UK Biobank, All of Us) catalogue human variation: each person differs from the reference at ~4–5 million sites, mostly common SNPs, plus thousands of structural variants. ENCODE and related projects map functional elements (open chromatin, TF binding, histone marks) across cell types.</p>
<h3>Comparative genomics</h3>
<ul><li><b>Synteny:</b> conserved gene order across species reveals rearrangements and helps identify orthologs.</li>
<li><b>Orthologs</b> (separated by speciation; usually same function) vs <b>paralogs</b> (by duplication; may diverge). Tools: OrthoFinder, Ensembl Compara.</li>
<li><b>Conservation scores</b> (phyloP, phastCons, GERP) across many vertebrate genomes highlight constrained elements; ~5–10% of the human genome appears under purifying selection, more than the ~1.5% that codes protein.</li>
<li><b>Gene family expansions and losses</b>, horizontal gene transfer in microbes, <b>pangenomes</b> (core genes shared by all strains plus accessory genes), whole-genome duplications.</li>
<li>Genome alignment tools: minimap2, Cactus for many genomes.</li></ul>
<h3>Applications</h3>
<p>Finding disease genes (constraint metrics like LOEUF flag genes intolerant of loss of function), tracking outbreaks by pathogen genome sequencing (real-time SARS-CoV-2 variant surveillance), identifying antibiotic resistance genes, agricultural breeding, conservation genetics, and evolutionary insights (what makes humans different: accelerated regions, gene duplications).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A non-coding region is nearly identical between human, mouse and chicken. What does that suggest?</p><details><summary>Show solution</summary><p>Strong purifying selection over ~300 million years: likely functional, e.g. an enhancer.</p></details></div>
<div class="prob"><p>Gene A in human and gene A′ in mouse arose by speciation. Ortholog or paralog?</p><details><summary>Show solution</summary><p>Ortholog.</p></details></div>
<div class="prob"><p>Why sequence pathogen genomes during an outbreak?</p><details><summary>Show solution</summary><p>Genomic differences reveal transmission chains, introductions, variants and resistance, guiding control measures.</p></details></div>
</div>
''', ['d8-5', 'd4-24'])

add('d8-7', 'Core', r'''
<p>RNA sequencing (RNA-seq) measures which genes are expressed and how much, across the whole transcriptome. It's the most widely used functional genomics assay, applied to disease, development, drug responses and more.</p>
<h2>Core ideas</h2>
<h3>The experiment</h3>
<p>Extract RNA (check integrity: RIN ≥ 7 usually), enrich mRNA by poly-A selection or deplete ribosomal RNA (needed for degraded samples and non-polyadenylated RNAs), fragment, reverse-transcribe to cDNA, add adapters, amplify, sequence (typically 20–50 million reads per sample for gene-level analysis). Strand-specific protocols record which strand was transcribed. Design matters most: enough <b>biological replicates</b> (at least 3, preferably more), randomised processing, and balanced batches.</p>
<h3>The computational workflow</h3>
<ol><li><b>QC</b> raw reads (FastQC, MultiQC); trim adapters if needed.</li>
<li><b>Quantify:</b> either align to the genome with a splice-aware aligner (STAR, HISAT2) and count reads per gene (featureCounts), or pseudo-align directly to transcripts (Salmon, kallisto: fast, accurate, handles multi-mapping reads probabilistically).</li>
<li><b>QC again:</b> mapping rate, rRNA fraction, gene body coverage, library size, sample correlation, PCA to spot outliers and batch effects.</li>
<li><b>Normalise and analyse</b> (differential expression, next lesson).</li></ol>
<h3>Units</h3>
<p>Raw <b>counts</b> are what statistical models need. For comparing expression within a sample, use length-normalised units: <b>TPM</b> (transcripts per million: normalise by gene length first, then scale to a million). RPKM/FPKM are older and not comparable across samples. Counts depend on library size and composition, so between-sample normalisation (DESeq2 size factors, TMM) is essential.</p>
''' + C('''
# Salmon quantification then aggregation to genes
salmon index -t transcripts.fa -i salmon_idx
salmon quant -i salmon_idx -l A -1 S1_R1.fq.gz -2 S1_R2.fq.gz -o quant/S1 --validateMappings
# in R: tximport aggregates transcript estimates to gene-level counts for DESeq2
''') + r'''
<h3>Beyond gene counts</h3>
<p>Alternative splicing and isoform usage (rMATS, long-read RNA-seq), allele-specific expression, fusion genes in cancer, novel transcripts, RNA editing, small RNA-seq, and single-cell and spatial versions (later lessons).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Gene A (1 kb) has 1000 reads and gene B (5 kb) has 2000. Which is more highly expressed in molecules?</p><details><summary>Show solution</summary><p>A: per kilobase, A has 1000 vs B's 400, so more transcripts of A (longer genes yield more fragments per molecule).</p></details></div>
<div class="prob"><p>PCA of 12 samples separates them by processing date rather than treatment. What does that indicate?</p><details><summary>Show solution</summary><p>A batch effect; include batch in the statistical model (if design is balanced) or reconsider the experiment.</p></details></div>
<div class="prob"><p>Why are 2 replicates with 100M reads each usually worse than 6 replicates with 30M?</p><details><summary>Show solution</summary><p>Biological variability, not read depth, limits power for most genes; replicates estimate it.</p></details></div>
</div>
''', ['d8-4', 'd4-9'])

add('d8-8', 'Core', r'''
<p>Differential expression (DE) analysis finds genes whose expression changes between conditions (treated vs control, tumour vs normal) beyond what random variation explains. Doing it properly requires count-aware statistics, good normalisation and multiple-testing correction.</p>
<h2>Core ideas</h2>
<h3>Why special statistics</h3>
<p>Counts are discrete, non-negative and their variance grows with the mean, more than Poisson would predict (<b>overdispersion</b>) because of biological variability. Most tools model counts with a <b>negative binomial</b> distribution: $\text{Var}=\mu+\alpha\mu^2$, where $\alpha$ is the dispersion. With few replicates, per-gene dispersion estimates are noisy, so tools <b>share information across genes</b> (empirical Bayes shrinkage toward a trend).</p>
<h3>The standard tools</h3>
<ul><li><b>DESeq2:</b> negative binomial GLM, median-of-ratios size factors, dispersion shrinkage, Wald or likelihood-ratio tests, log fold change shrinkage.</li>
<li><b>edgeR:</b> similar model with TMM normalisation; quasi-likelihood F-tests.</li>
<li><b>limma-voom:</b> transforms counts to log-CPM with precision weights and uses linear models; fast and flexible.</li></ul>
<h3>Design formulas</h3>
<p>Write the experiment as a model: <code>~ batch + condition</code> adjusts for batch while testing condition; paired designs <code>~ patient + treatment</code>; interactions <code>~ genotype * treatment</code> test whether a treatment effect differs by genotype. Confounding (all treated samples in one batch) can't be fixed afterward.</p>
<h3>Results and multiple testing</h3>
<p>For each gene: log₂ fold change, p-value, and adjusted p-value controlling the <b>false discovery rate</b> (Benjamini–Hochberg). Typical cut-off: padj &lt; 0.05, sometimes with a minimum fold change (better tested formally than filtered after). Visualise with <b>volcano plots</b> (log fold change vs −log₁₀ p), MA plots (fold change vs mean expression) and heatmaps of top genes.</p>
''' + C('''
library(DESeq2)
dds <- DESeqDataSetFromMatrix(counts, colData = meta, design = ~ batch + condition)
dds <- dds[rowSums(counts(dds) >= 10) >= 3, ]     # filter low counts
dds <- DESeq(dds)
res <- results(dds, contrast = c("condition", "treated", "control"), alpha = 0.05)
res <- lfcShrink(dds, coef = "condition_treated_vs_control", type = "apeglm")
''') + r'''
<h3>Interpretation</h3>
<p>Statistical significance isn't biological importance; a gene list is a starting point for pathway analysis and validation (qPCR, protein, functional experiments). Watch for composition effects (a few huge genes changing) and cell-type proportion changes masquerading as expression changes in bulk tissue.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A gene has log₂FC = −1.5. What's the fold change?</p><details><summary>Show solution</summary><p>$2^{-1.5}=0.35$: about 2.8-fold down.</p></details></div>
<div class="prob"><p>20,000 genes tested, 1000 with padj &lt; 0.05. About how many are false discoveries?</p><details><summary>Show solution</summary><p>Up to ~5%, i.e. ~50 (FDR control is on average).</p></details></div>
<div class="prob"><p>All control samples were sequenced in run 1 and all treated in run 2. Can you include "run" in the model?</p><details><summary>Show solution</summary><p>No: run and condition are perfectly confounded; their effects can't be separated.</p></details></div>
</div>
''', ['d8-7', 'd1-27'])

add('d8-9', 'Advanced', r'''
<p>Single-cell RNA sequencing (scRNA-seq) measures gene expression in thousands to millions of individual cells, revealing cell types, states and transitions that bulk RNA-seq averages away. It has reshaped immunology, developmental biology, neuroscience and cancer research.</p>
<h2>Core ideas</h2>
<h3>Technologies</h3>
<ul><li><b>Droplet-based</b> (10x Genomics Chromium): cells captured in oil droplets with barcoded beads; thousands to tens of thousands of cells per run; 3′ or 5′ counting.</li>
<li><b>Combinatorial indexing</b> (split-pool barcoding): scales to millions of cells without special hardware.</li>
<li><b>Plate-based</b> (Smart-seq3): full-length transcripts, fewer cells, more genes per cell.</li>
<li>Single-nucleus RNA-seq for frozen tissue and hard-to-dissociate cells (neurons).</li></ul>
<h3>Barcodes and UMIs</h3>
<p>Each read carries a <b>cell barcode</b> (which cell) and a <b>unique molecular identifier</b> (which original mRNA molecule), so PCR duplicates collapse and you count molecules. Processing (Cell Ranger, STARsolo, alevin-fry, kallisto|bustools) produces a sparse cells × genes count matrix.</p>
<h3>Data characteristics</h3>
<p>Very sparse (often &gt;90% zeros), because each cell yields only ~1,000–10,000 detected molecules. Most zeros reflect sampling, not absent expression. Technical artefacts: empty droplets containing ambient RNA, <b>doublets</b> (two cells in one droplet), dying cells, and batch effects between samples.</p>
<h3>The standard workflow</h3>
<ol><li>QC and filtering (next lesson).</li><li>Normalisation and log transform.</li><li>Highly variable gene selection.</li><li>PCA, then a k-nearest-neighbour graph.</li><li>Batch integration if needed.</li><li>Clustering (Leiden) and UMAP visualisation.</li><li>Cell-type annotation.</li><li>Downstream: differential expression, compositional changes, trajectories, cell–cell communication, gene regulatory networks.</li></ol>
<h3>Trajectories and dynamics</h3>
<p>Differentiation is continuous: <b>pseudotime</b> methods order cells along developmental paths (Monocle, PAGA, Slingshot). <b>RNA velocity</b> uses the ratio of unspliced to spliced reads to infer the direction cells are moving.</p>
<h3>Statistics for comparing conditions</h3>
<p>Cells from the same donor aren't independent: treating each cell as a replicate gives wildly inflated significance. Use <b>pseudobulk</b> (sum counts per donor per cell type, then DESeq2/edgeR) or mixed models; compare cell-type proportions with compositional methods.</p>
<h3>Large atlases and multi-modal</h3>
<p>Human Cell Atlas, Tabula Sapiens, CELLxGENE Census (tens of millions of cells). Multi-modal assays: CITE-seq (surface proteins), scATAC-seq (chromatin), multiome, Perturb-seq (CRISPR perturbations with single-cell readout).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why are UMIs needed?</p><details><summary>Show solution</summary><p>PCR amplifies molecules unevenly; counting unique UMIs per gene per cell counts original molecules, not copies.</p></details></div>
<div class="prob"><p>A study compares 3 patients vs 3 controls with 5000 cells each and finds 8000 DE genes using cell-level tests. Concern?</p><details><summary>Show solution</summary><p>Pseudoreplication: n is 3 vs 3, not 15,000 cells. Use pseudobulk or mixed models.</p></details></div>
<div class="prob"><p>What does a doublet look like in the data?</p><details><summary>Show solution</summary><p>A barcode with high counts expressing markers of two distinct cell types; often forms small "intermediate" clusters.</p></details></div>
</div>
''', ['d8-7', 'd7-4'])

add('d8-10', 'Advanced', r'''
<p>Single-cell data are noisy and full of technical artefacts. Quality control removes bad barcodes; normalisation makes cells comparable. Mistakes here propagate into fake cell types and false differences, so these steps deserve real attention.</p>
<h2>Core ideas</h2>
<h3>Cell-level QC metrics</h3>
<ul><li><b>Total counts</b> (UMIs) per cell and <b>number of genes detected</b>: very low suggests empty droplets or broken cells; very high suggests doublets.</li>
<li><b>Mitochondrial fraction:</b> high (e.g. &gt;10–20%, tissue-dependent) indicates damaged or dying cells that lost cytoplasmic mRNA. Some cell types (cardiomyocytes) naturally have high values.</li>
<li>Ribosomal and haemoglobin gene fractions; complexity (genes per UMI).</li></ul>
<p>Prefer data-driven thresholds (e.g. median absolute deviations per sample) over fixed cut-offs, and check what you're removing: filtering can delete real biology (small or quiescent cells).</p>
<h3>Specific artefacts</h3>
<ul><li><b>Empty droplets:</b> distinguish real cells from ambient RNA (EmptyDrops, Cell Ranger's algorithm).</li>
<li><b>Ambient RNA contamination:</b> free-floating transcripts in every droplet (e.g. haemoglobin in every cell); estimate and remove (SoupX, CellBender).</li>
<li><b>Doublets:</b> detect by simulating artificial doublets and scoring similarity (scDblFinder, Scrublet). Expected rate rises with cells loaded (~0.8% per 1000 cells captured on 10x).</li>
<li><b>Gene filtering:</b> drop genes detected in very few cells.</li></ul>
<h3>Normalisation</h3>
<p>Cells differ in capture efficiency and sequencing depth. Common approaches:</p>
<ul><li><b>Library-size normalisation + log:</b> scale each cell to a common total (e.g. 10,000), then $\log(1+x)$. Simple and widely used.</li>
<li><b>Pearson residuals / sctransform:</b> fit a regularised negative binomial model per gene with depth as covariate; use residuals as normalised values. Handles mean–variance relationships better.</li>
<li><b>Scran pooling:</b> size factors estimated from pools of cells to handle sparsity.</li></ul>
<p>Feature selection follows: choose ~2000–5000 highly variable genes for dimensionality reduction.</p>
<h3>Batch effects and integration</h3>
<p>Different samples, donors or runs differ technically. Integration methods (Harmony, scVI, Seurat anchors, BBKNN) align shared cell types across batches. Over-correction can erase real biological differences (e.g. disease-specific states); check with known markers and benchmark metrics.</p>
''' + C('''
import scanpy as sc
adata.var["mt"] = adata.var_names.str.startswith("MT-")
sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], inplace=True)
adata = adata[(adata.obs.n_genes_by_counts > 300) & (adata.obs.pct_counts_mt < 15)].copy()
sc.pp.normalize_total(adata, target_sum=1e4); sc.pp.log1p(adata)
sc.pp.highly_variable_genes(adata, n_top_genes=3000, batch_key="sample")
''') + r'''
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A cluster has low gene counts and 40% mitochondrial reads. What is it likely to be?</p><details><summary>Show solution</summary><p>Damaged or dying cells, not a real cell type.</p></details></div>
<div class="prob"><p>Every cell in a blood-derived sample shows some haemoglobin expression, including T cells. Cause and fix?</p><details><summary>Show solution</summary><p>Ambient RNA from lysed red cells; estimate and subtract with SoupX or CellBender.</p></details></div>
<div class="prob"><p>Why log-transform after normalisation?</p><details><summary>Show solution</summary><p>To stabilise variance and reduce the dominance of highly expressed genes in PCA and distances.</p></details></div>
</div>
''', ['d8-9'])
