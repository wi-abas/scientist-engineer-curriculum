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

