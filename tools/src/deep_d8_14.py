L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d8-14', 'Core', r'''
<p>One lab describes a gene as "involved in programmed cell death", another as "pro-apoptotic", a third as "a regulator of cell suicide". A computer cannot tell these mean the same thing, so it cannot count how many genes in your list do it. The <b>Gene Ontology</b> (GO) solves this by giving every biological concept one fixed name and ID, and by recording how concepts relate: "positive regulation of apoptosis" is a kind of "regulation of apoptosis", which is part of "apoptosis". This structure makes annotations countable and comparable across thousands of studies and hundreds of species, and it also explains why GO enrichment results look the way they do.</p>

<h2>Core ideas</h2>

<h3>1. Three separate vocabularies</h3>
<p>An <b>ontology</b> is a controlled vocabulary of terms plus defined relationships between them. GO has three, because "what does this gene do?" has three different answers.</p>
<ul><li><b>Molecular function</b> (MF): the activity of the gene product itself, such as "protein kinase activity" or "ATP binding".</li>
<li><b>Biological process</b> (BP): the larger programme the activity serves, such as "apoptotic process" or "T cell activation".</li>
<li><b>Cellular component</b> (CC): where it acts, such as "mitochondrial inner membrane" or "spliceosomal complex".</li></ul>
<p>Each term has a stable ID (GO:0006915 is "apoptotic process"), a written definition and links to other terms. A single gene usually carries many terms in all three.</p>

<h3>2. A graph, not a tree</h3>
<p>Terms are linked by relations such as <i>is_a</i> (a kind of) and <i>part_of</i>. A term can have several parents: "mitochondrial DNA repair" is a kind of "DNA repair" and also a kind of "mitochondrial DNA metabolic process". So the structure is a <b>directed acyclic graph</b> (DAG): arrows go from specific to general, a node may have many parents, and no path loops back to where it started.</p>
<p>The key consequence is the <b>true path rule</b>: if a gene is annotated to a term, it is implicitly annotated to every ancestor of that term. A gene doing "positive regulation of apoptotic process" also does "regulation of apoptotic process", "regulation of biological process" and, at the root, "biological process". Enrichment tools propagate each annotation up the graph before counting.</p>
<p>Follow the consequence with numbers. Suppose 12 genes in your list are annotated to a specific term T. T has parent P, and P's other children contribute 3 more list genes. Then P counts at least $12+3=15$ list genes, and P's own parent counts at least those 15. If T is enriched, its ancestors will tend to be enriched as well, driven by the same 12 genes. That is why a GO enrichment table often lists a specific term and a chain of increasingly broad parents: it is one signal echoed up the graph, not several discoveries. Methods such as topGO correct for this by testing a parent only on genes not already explained by its significant children.</p>

<h3>3. Annotations carry evidence codes</h3>
<p>The ontology is just the vocabulary; <b>annotations</b> link specific genes to terms, each with an <b>evidence code</b> saying how the link was established.</p>
<ul><li><b>Experimental:</b> IDA (inferred from direct assay), IMP (mutant phenotype), IPI (physical interaction), IGI (genetic interaction), IEP (expression pattern).</li>
<li><b>Phylogenetic:</b> inferred from the known function of related genes in a gene family tree.</li>
<li><b>Computational:</b> IEA (inferred from electronic annotation), assigned automatically by sequence similarity, domains or keyword mapping and not reviewed by a curator. This is by far the largest category.</li>
<li><b>Author and curator statements</b> (TAS, NAS, IC).</li></ul>
<p>A "NOT" qualifier records evidence that a gene does <em>not</em> have a function, useful when a family member was expected to. For high-confidence analyses, such as clinical interpretation, filter to experimental evidence; for broad screens, electronic annotations add valuable coverage.</p>

<h3>4. How specific is a term? Information content</h3>
<p>"Biological process" is annotated (after propagation) to nearly every gene and tells you nothing. "Mitochondrial DNA repair" is annotated to few genes and tells you a lot. One way to quantify this is <b>information content</b>, $\text{IC}=-\ln p$, where $p$ is the fraction of genes annotated to the term. A term covering 50 of 20,000 genes has $p=0.0025$ and $\text{IC}=6.0$; the root has $p\approx1$ and IC near 0. The <b>semantic similarity</b> of two terms can then be measured by the IC of their most informative common ancestor: two terms that meet only at a broad ancestor are dissimilar, two that share a specific parent are similar. Tools such as REVIGO and the <code>simplify()</code> function in clusterProfiler use such similarities to group redundant terms, and GO slims (small, high-level subsets of terms) summarise results at a coarse level.</p>

<h3>5. Using GO well</h3>
<ul><li>Run enrichment (over-representation or GSEA, previous lesson) with clusterProfiler, g:Profiler, PANTHER or topGO, using an appropriate background universe.</li>
<li>Collapse redundant terms before interpreting.</li>
<li>Remember uneven annotation: roughly a fifth of human protein-coding genes are poorly characterised, the "ignorome", so results are biased toward famous genes and well-studied processes.</li>
<li>Record the GO release and annotation date; both change monthly, and results can shift between versions.</li></ul>

<h3>6. Other ontologies</h3>
<p>The same approach standardises many domains: the Cell Ontology (cell types), Uberon (anatomy across species), the Human Phenotype Ontology (HPO, clinical features, used to match a patient's symptoms to candidate disease genes in rare disease diagnosis), the Disease Ontology, ChEBI (chemicals) and the Sequence Ontology (genomic features such as exon or enhancer). Shared IDs let datasets from different labs be combined by computer.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: assigning aspects</b>
<p>A protein binds ATP, adds phosphate groups to other proteins, sits at the plasma membrane and is required for T-cell activation. MF: ATP binding, protein kinase activity. CC: plasma membrane. BP: T cell activation.</p></div>
<div class="ex"><b>Example 2: an echoing enrichment table</b>
<p>Top results: "regulation of T cell activation" (18 genes), "regulation of lymphocyte activation" (20), "regulation of leukocyte activation" (22), "regulation of immune system process" (40). The first three nest inside each other and share 18 genes. The story is one: T-cell activation regulators changed. The fourth adds 18 more immune genes and may reflect a broader effect worth a separate look.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Counting nested terms as separate findings.</b> Annotations propagate up the graph.</li>
<li><b>Ignoring evidence codes</b> when confidence matters; most annotations are electronic.</li>
<li><b>Reading a gene's lack of annotation as lack of function.</b> Many genes are simply unstudied.</li>
<li><b>Mixing GO versions</b> between analyses being compared.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does GO need three separate vocabularies?</li>
<li>What is the true path rule, and what does it do to enrichment results?</li>
<li>Why is GO a DAG rather than a tree?</li>
<li>What does a high information content mean for a term?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Which GO aspect does "ATP binding" belong to? "Spliceosomal complex"?</p><details><summary>Show solution</summary><p>Molecular function; cellular component.</p></details></div>
<div class="prob"><p>Why does a GO enrichment often list both a specific term and its broad parents?</p><details><summary>Show solution</summary><p>Annotations propagate to ancestors, so the genes driving the specific term also count toward every parent term.</p></details></div>
<div class="prob"><p>For a clinical-grade annotation, which evidence codes would you exclude?</p><details><summary>Show solution</summary><p>Unreviewed electronic annotations (IEA), and possibly other computational codes, keeping experimental evidence.</p></details></div>
<div class="prob"><p>A term is annotated to 200 of 20,000 genes. Compute its information content (natural log).</p><details><summary>Show solution</summary><p>$p=0.01$, $\text{IC}=-\ln0.01\approx4.6$.</p></details></div>
<div class="prob"><p>A gene is annotated only to "positive regulation of apoptotic process". To how many of these terms does it count: "regulation of apoptotic process", "apoptotic process", "biological process", "cell cycle"?</p><details><summary>Show solution</summary><p>The first and third are ancestors through is_a relations, so it counts for them. Through the regulates relation it is usually counted for "apoptotic process" too, depending on the tool's propagation settings. It does not count for "cell cycle", which is not an ancestor.</p></details></div>
<div class="prob"><p>A rare-disease patient has seizures, developmental delay and small head size. How does HPO help find the cause?</p><details><summary>Show solution</summary><p>Encoding the symptoms as HPO terms lets software rank genes whose known disease phenotypes are semantically similar, prioritising the patient's variants in those genes.</p></details></div>
</div>
''', ['d8-13'])
