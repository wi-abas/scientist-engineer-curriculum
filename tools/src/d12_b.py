import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

def P(*items):
    out = '<h2>Practice</h2><div class="probs">'
    for q, a in items:
        out += f'<div class="prob"><p>{q}</p><details><summary>Show solution</summary><p>{a}</p></details></div>'
    return out + '</div>'

add('d12-7', 'Foundation', r'''
<p>scikit-learn is the standard Python library for classical machine learning: a consistent API for dozens of algorithms, plus the pipelines, preprocessing and model-selection tools that make analyses correct rather than merely runnable.</p>
<h2>Core ideas</h2>
<h3>The consistent API</h3>
<p>Every estimator has <code>fit(X, y)</code>; predictors add <code>predict</code> (and <code>predict_proba</code>); transformers add <code>transform</code>. This uniformity means swapping models is a one-line change.</p>
<h3>Pipelines prevent leakage</h3>
<p>Put every preprocessing step inside a <code>Pipeline</code> so it's fitted only on training folds during cross-validation.</p>
''' + C('''
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.model_selection import StratifiedKFold, cross_validate, GridSearchCV

num = Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())])
cat = Pipeline([("imp", SimpleImputer(strategy="most_frequent")),
                ("oh", OneHotEncoder(handle_unknown="ignore"))])
pre = ColumnTransformer([("num", num, num_cols), ("cat", cat, cat_cols)])
pipe = Pipeline([("pre", pre), ("clf", HistGradientBoostingClassifier())])

cv = StratifiedKFold(5, shuffle=True, random_state=0)
scores = cross_validate(pipe, X, y, cv=cv, scoring=["roc_auc", "average_precision"])
search = GridSearchCV(pipe, {"clf__max_depth": [3, 6, None]}, cv=cv, scoring="roc_auc")
''') + r'''
<h3>What's included</h3>
<p>Linear and logistic regression (with ridge, lasso, elastic net), SVMs, k-NN, naive Bayes, decision trees, random forests, gradient boosting (<code>HistGradientBoosting</code> is fast and strong), clustering (k-means, DBSCAN, hierarchical, Gaussian mixtures), dimensionality reduction (PCA, NMF, t-SNE, manifold methods), feature selection, calibration (<code>CalibratedClassifierCV</code>), metrics, and model inspection (permutation importance, partial dependence).</p>
<h3>Good practice</h3>
<ul><li>Choose the right CV splitter: stratified for imbalance, <code>GroupKFold</code> for repeated measures, <code>TimeSeriesSplit</code> for time.</li>
<li>Always compare against <code>DummyClassifier</code> and a simple linear model.</li>
<li>Set <code>random_state</code> for reproducibility; report variability across folds.</li>
<li>For tabular data, gradient boosting usually beats neural networks; reach for deep learning for images, text and sequences.</li>
<li>Related tools: XGBoost/LightGBM/CatBoost, imbalanced-learn, SHAP, Optuna for hyperparameter search, scikit-survival, statsmodels for inference-oriented statistics.</li></ul>
''' + P(('Why scale inside the pipeline rather than before splitting?', 'Scaling on all data leaks test-set statistics into training, inflating cross-validation scores.'),
('Which splitter when each patient contributes several samples?', '<code>GroupKFold</code> (or <code>StratifiedGroupKFold</code>) with patient ID as the group.'),
('Your classifier has 0.97 accuracy on 3% positives. What should you report instead?', 'Precision, recall, PR AUC and the confusion matrix; compare with a majority-class baseline, which already reaches 0.97.')), ['d7-7', 'd12-3'])

add('d12-8', 'Core', r'''
<p>Biopython is the standard toolkit for biological computing in Python: parsing sequence and structure files, running and reading alignments, querying databases, and handling the formats that fill bioinformatics.</p>
<h2>Core ideas</h2>
<h3>Sequences</h3>
''' + C('''
from Bio.Seq import Seq
from Bio import SeqIO

dna = Seq("ATGGCCATTGTAATGGGCCGCTGAAAGGGTGCCCGATAG")
dna.reverse_complement()
dna.translate(to_stop=True)                      # protein until the first stop
gc = 100 * (dna.count("G") + dna.count("C")) / len(dna)

# Stream a large FASTA without loading it all into memory
long_seqs = (r for r in SeqIO.parse("genome.fa", "fasta") if len(r) > 10_000)
SeqIO.write(long_seqs, "filtered.fa", "fasta")
''') + r'''
<p><code>SeqIO</code> reads and writes FASTA, FASTQ, GenBank, EMBL and more with one interface; <code>SeqRecord</code> objects carry the sequence plus id, description and annotated features (genes, CDS, with locations).</p>
<h3>Alignments and phylogenetics</h3>
<p><code>Bio.Align.PairwiseAligner</code> does global and local alignment with substitution matrices; <code>AlignIO</code> reads multiple alignments; <code>Bio.Phylo</code> reads, manipulates and draws trees (Newick, Nexus); wrappers run external tools (BLAST, Clustal, MAFFT).</p>
''' + C('''
from Bio import Align
aligner = Align.PairwiseAligner(mode="local", open_gap_score=-10, extend_gap_score=-0.5)
aligner.substitution_matrix = Align.substitution_matrices.load("BLOSUM62")
best = aligner.align(prot_a, prot_b)[0]
print(best.score)
''') + r'''
<h3>Databases and structures</h3>
<p><code>Bio.Entrez</code> searches and fetches from NCBI (set your email; respect rate limits). <code>Bio.PDB</code> parses PDB and mmCIF files into a structure → model → chain → residue → atom hierarchy, with tools for superposition, distances, DSSP secondary structure and neighbour searching.</p>
<h3>The wider ecosystem</h3>
<p>pysam (BAM/VCF), pyranges and bedtools (intervals), scikit-bio, Biotite (fast, modern alternative), scanpy and AnnData (single cell), RDKit (chemistry), ete3 (trees), and the Bioconductor world in R. Use Biopython for parsing and glue; for heavy computation, call specialised tools and read their outputs.</p>
''' + P(('How do you avoid loading a 3 GB FASTA into memory?', 'Iterate with <code>SeqIO.parse</code> (a generator) and process records one at a time, or index with <code>SeqIO.index</code> for random access.'),
('Why set <code>Entrez.email</code> before querying NCBI?', 'NCBI requires it to contact you about excessive usage; without it your access may be blocked.'),
('You need the distance between two residues\' alpha carbons in a PDB file. Which module?', '<code>Bio.PDB</code>: parse the structure and subtract the two <code>CA</code> atom coordinates (or use the built-in subtraction operator on atoms).')), ['d8-2', 'd12-1'])

