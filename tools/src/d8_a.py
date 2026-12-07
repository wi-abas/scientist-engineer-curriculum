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
