import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-16', 'Core', r'''
<p>A study's spreadsheet has one row per patient and columns <code>sample1_date</code>, <code>sample1_value</code>, <code>sample2_date</code>, <code>sample2_value</code>, all the way to <code>sample6</code>. It worked until patient 112 gave a seventh sample. Now someone must add two columns for everyone, and every script that loops over "samples 1 to 6" silently ignores the seventh. Asking "what is the mean value across all samples?" requires stitching six column pairs together. Meanwhile, gene names were typed as symbols, and spreadsheet software turned SEPT2 and MARCH1 into dates (a problem common enough that the official gene names were changed). None of this is a coding error. It is a <b>data modelling</b> error: the shape chosen for the data before any code was written. Good data models make analysis easy and mistakes hard; bad ones haunt a project for years.</p>

<h2>Core ideas</h2>

<h3>1. Entities, attributes and relationships</h3>
<p>Before choosing files or databases, describe the world the data comes from. <b>Entities</b> are the kinds of things you record: Patient, Sample, Assay. <b>Attributes</b> are facts about each: a patient's birth year, a sample's collection date. <b>Relationships</b> connect entities and have a <b>cardinality</b>, which says how many of one can relate to how many of the other. One patient gives many samples, but each sample comes from one patient: one-to-many (1:N). A sample can be measured by many assays and an assay applied to many samples: many-to-many (N:M). Drawing these as boxes and lines, an <b>entity–relationship diagram</b>, takes ten minutes and prevents the spreadsheet above.</p>
<p>Each kind of relationship maps to tables in a fixed way. A 1:N relationship puts a foreign key on the "many" side: <code>samples(id, patient_id, date, value)</code>. An N:M relationship can't be stored with one foreign key in either table (a sample would need a variable-length list of assays), so it gets its own <b>link table</b>: <code>measurements(sample_id, assay_id, result)</code>, one row per pair. The opening spreadsheet was a 1:N relationship squeezed into a single row, which is why it broke at the seventh sample.</p>

<h3>2. Normalisation: store each fact once</h3>
<p>If a patient's sex is stored on every one of her sample rows, a correction made to some rows but not others leaves the data contradicting itself: an <b>update anomaly</b>. <b>Normalisation</b> removes such redundancy by a series of rules called normal forms. <b>First normal form</b> (1NF): each cell holds one value, and there are no repeating groups like sample1, sample2. <b>Second</b> (2NF): every non-key column depends on the <em>whole</em> key. In <code>measurements(sample_id, assay_id, result, assay_name)</code>, <code>assay_name</code> depends only on <code>assay_id</code>, so it belongs in an <code>assays</code> table. <b>Third</b> (3NF): non-key columns depend <em>only</em> on the key, not on each other. If a samples table holds <code>patient_id</code> and <code>patient_sex</code>, sex depends on the patient, not the sample, so it moves to the patients table. A short summary: every non-key column should depend on "the key, the whole key, and nothing but the key".</p>
<p>For analytics, data is often deliberately <b>denormalised</b>: copied into wide, read-only tables so queries need no joins. A common layout is the <b>star schema</b>: one big <b>fact table</b> of events or measurements (each row a measurement, with foreign keys) surrounded by small <b>dimension tables</b> describing patients, assays and dates. Normalise where data is edited; denormalise copies made for reading.</p>

<h3>3. Tidy data</h3>
<p>For analysis in pandas, R or plotting libraries, a related standard is <b>tidy data</b>: each variable is a column, each observation a row, and each type of observational unit a table. A gene expression matrix with genes as rows and samples as columns is compact, but "sample" is a variable hiding in the column headers. The tidy, or <b>long</b>, form has three columns, <code>(gene, sample, value)</code>, one row per measurement. Long form works directly with <code>groupby</code>, joins and plotting ("colour by sample"); wide form suits linear algebra. Both are useful, so know how to pivot: <code>df.melt()</code> goes wide to long, <code>df.pivot()</code> long to wide.</p>

<h3>4. Row versus column storage</h3>
<p>The same table can be laid out on disk in two ways, and the choice changes speed by orders of magnitude. A <b>row store</b> writes each row's values together: row 1's fields, then row 2's. A <b>column store</b> writes each column's values together: all of column 1, then all of column 2. Which is faster depends on the question. "Fetch everything about patient 4711" touches one row, which is contiguous in a row store; ideal for transactional databases like PostgreSQL. "Average one column over a billion rows" touches one column; in a row store you must read every row in full and discard most of it, while a column store reads just that column. Column stores also compress far better, because a column holds similar values (all dates, or a tissue name repeated a million times).</p>
<p>Numbers: a table of $10^8$ rows by 200 columns of 8-byte values is 160 GB. Averaging 2 columns from a row store reads all 160 GB; from a column store, $2\times10^8\times8=1.6$ GB, a hundred times less before compression.</p>

<h3>5. Formats and storage systems</h3>
<table><tr><th>Format</th><th>Use</th></tr>
<tr><td>CSV/TSV</td><td>simple, human-readable; no types, slow, ambiguous</td></tr>
<tr><td>JSON</td><td>nested records, APIs</td></tr>
<tr><td>Parquet</td><td>columnar, compressed, typed; the default for tabular analytics</td></tr>
<tr><td>HDF5 / Zarr</td><td>large n-dimensional arrays, chunked; Zarr is cloud-friendly</td></tr>
<tr><td>AnnData (.h5ad)</td><td>single-cell matrices with annotations</td></tr>
<tr><td>Domain formats</td><td>FASTQ, BAM, VCF, DICOM, NetCDF</td></tr></table>
<p>Systems follow the same logic of matching structure to access pattern. <b>Relational databases</b> for structured data that is edited concurrently. <b>Document stores</b> (MongoDB) for flexible nested records. <b>Key-value stores</b> (Redis) for caches and fast lookups by one key. <b>Object storage</b> (S3, GCS) for huge files: cheap, durable, accessed over HTTP, the base of "data lakes". <b>Vector databases</b> for searching embeddings by similarity, as in retrieval-augmented AI systems.</p>

<h3>6. Metadata and provenance</h3>
<p>A number without its units, version and origin can't be trusted or reused. Record units, the software and reference versions that produced each file, and where each input came from (its <b>provenance</b>). Use stable identifiers: Ensembl gene IDs such as ENSG00000141510 don't change or get mangled, while symbols do. The <b>FAIR</b> principles summarise the goal: data should be Findable, Accessible, Interoperable and Reusable.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: fixing the spreadsheet</b><p>Redesign <code>patient, sex, sample1_date, sample1_value, ..., sample6_value</code>.</p>
<p>Two tables: <code>patients(id, sex, birth_year)</code> and <code>samples(id, patient_id, date, value)</code>, one row per sample. A seventh sample is just another row; the mean over all samples is <code>AVG(value)</code>; no script needs to know the maximum number of samples. If samples go through several assays, add <code>assays(id, name, unit)</code> and <code>measurements(sample_id, assay_id, result)</code>.</p></div>

<div class="ex"><b>Example 2: spotting a 3NF violation</b><p><code>samples(id, patient_id, patient_birth_year, tissue, freezer_id, freezer_room)</code>. What's wrong?</p>
<p><code>patient_birth_year</code> depends on <code>patient_id</code>, not on the sample; <code>freezer_room</code> depends on <code>freezer_id</code>. Both are facts about other entities, repeated on every sample. Move them to <code>patients</code> and <code>freezers</code> tables. Otherwise moving a freezer to another room means updating hundreds of sample rows.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Repeating column groups</b> (value1, value2, ...) instead of extra rows.</p>
<p><b>Storing lists in one cell</b> (<code>"TP53;MYC;EGFR"</code>), which defeats filtering and joining; use a link table.</p>
<p><b>Using CSV for large analytical data.</b> Parquet is smaller, typed, and much faster to read selectively.</p>
<p><b>Gene symbols as identifiers,</b> and opening gene lists in spreadsheet software that converts them to dates.</p>
<p><b>No units or versions recorded,</b> making results impossible to reproduce.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does an N:M relationship need its own table?</li>
<li>Give an example of an update anomaly and the normal form that prevents it.</li>
<li>What makes the long form of an expression matrix "tidy"?</li>
<li>Why does a column store read a few columns of a wide table so much faster than a row store?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A spreadsheet has columns <code>patient, sample1_date, sample1_value, sample2_date, sample2_value, ...</code>. Redesign it.</p><details><summary>Show solution</summary><p>Two tables: <code>patients(id, ...)</code> and <code>samples(id, patient_id, date, value)</code>, one row per sample. Long/tidy form.</p></details></div>
<div class="prob"><p>Why does reading 2 columns from a 200-column Parquet file beat CSV?</p><details><summary>Show solution</summary><p>Parquet stores columns separately, so only those 2 are read and decompressed; CSV must parse every row in full.</p></details></div>
<div class="prob"><p>Model students, courses and enrolments with grades.</p><details><summary>Show solution</summary><p><code>students(id, ...)</code>, <code>courses(id, ...)</code>, <code>enrolments(student_id, course_id, grade)</code> with the pair as a composite primary key.</p></details></div>
<div class="prob"><p>What is the cardinality between (a) patient and sample; (b) gene and pathway; (c) person and passport (one country)?</p><details><summary>Show solution</summary><p>(a) 1:N. (b) N:M (a gene is in many pathways, a pathway has many genes). (c) 1:1 (or 1:0..1).</p></details></div>
<div class="prob"><p>An expression matrix has 20,000 genes and 50 samples. How many rows and columns does its long form have?</p><details><summary>Show solution</summary><p>$20{,}000\times50=10^6$ rows and 3 columns (gene, sample, value).</p></details></div>
<div class="prob"><p>In <code>orders(order_id, product_id, quantity, product_price)</code> with key (order_id, product_id), which normal form is violated?</p><details><summary>Show solution</summary><p>2NF: <code>product_price</code> depends only on <code>product_id</code>, part of the key. Move it to a <code>products</code> table (and store the price actually charged on the order separately if it can differ).</p></details></div>
<div class="prob"><p>A row-store table has $10^9$ rows of 50 columns, 8 bytes each. How many bytes must be read to sum one column, versus a column store?</p><details><summary>Show solution</summary><p>Row store: $10^9\times50\times8=400$ GB. Column store: $8$ GB before compression, 50 times less.</p></details></div>
<div class="prob"><p>Which storage system: (a) 40 TB of raw sequencing files; (b) the lab's sample-tracking records edited by many people; (c) a cache of recent API responses?</p><details><summary>Show solution</summary><p>(a) Object storage (S3 or similar). (b) A relational database. (c) A key-value store such as Redis.</p></details></div>
</div>
''', ['d6-15'])
