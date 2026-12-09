import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = html.escape('''sc.pp.pca(adata, n_comps=40)
sc.pp.neighbors(adata, n_neighbors=15)          # k-nearest-neighbour graph
sc.tl.leiden(adata, resolution=0.8)              # communities
sc.tl.umap(adata)                                # for display only
sc.tl.rank_genes_groups(adata, "leiden", method="wilcoxon")
sc.pl.dotplot(adata, ["CD3E", "MS4A1", "CD14", "NKG7", "PPBP"], groupby="leiden")''')

add('d8-11', 'Advanced', r'''
<p>After quality control you hold a table of 8,000 blood cells by 20,000 genes, and a promise that it contains T cells, B cells, monocytes, natural killer cells and perhaps something nobody has described. No cell came with a label. How do you sort them, and once sorted, how do you know what each group is? Clustering groups cells that look alike; annotation names the groups by the genes that set them apart. Both steps involve choices that can make the same data tell different stories: how many groups, which genes count as markers, whether a group is a real cell type or an artefact. This lesson builds the standard pipeline from a small graph and a small rank test, so that you can see what each choice does.</p>

<h2>Core ideas</h2>

<h3>1. From expression table to neighbour graph</h3>
<p>Comparing cells directly on 20,000 noisy genes is unreliable: most genes contribute only sampling noise. So the pipeline first reduces each cell to 20–50 numbers with <b>principal component analysis</b> (PCA) on the highly variable genes. Each principal component is a weighted combination of genes, such as a "T-cell programme"; summarising many genes averages away their individual noise. The number of components is chosen where the explained variance levels off.</p>
<p>Next, for each cell find its $k$ nearest neighbours in that space (often $k=15$) and link them, giving a <b>k-nearest-neighbour graph</b>: a network whose nodes are cells and whose edges connect similar cells. Why a graph instead of, say, k-means on the coordinates? k-means assumes round clusters of similar size and needs the number of clusters in advance. A graph only asks "who is near whom", so it follows clusters of any shape and size, including a rare population of 30 cells next to a common one of 3,000. Many pipelines reweight edges by shared neighbours: two cells that share most of their 15 neighbours are more firmly linked than two that are merely close.</p>

<h3>2. Communities and modularity, worked out on a tiny graph</h3>
<p>A cluster in a graph is a <b>community</b>: a set of nodes with many edges inside and few edges leaving. To score a proposed split, compare the edges inside each community with what you would expect if edges were placed at random while keeping every node's number of edges (its <b>degree</b>). That score is <b>modularity</b>:</p>
$$Q=\sum_c\left[\frac{e_c}{m}-\gamma\left(\frac{d_c}{2m}\right)^2\right],$$
<p>where $m$ is the total number of edges, $e_c$ the edges inside community $c$, $d_c$ the sum of degrees of its nodes, and $\gamma$ the <b>resolution</b> (1 by default). The first term is the fraction of edges that fall inside; the second is the fraction expected by chance.</p>
<p>Take two triangles joined by one bridge edge: 6 nodes, $m=7$. Split into the two triangles: each contains 3 edges, and its degrees are 2, 2 and 3 (the bridge node), summing to 7. So $Q=2\times\left[\frac37-\left(\frac7{14}\right)^2\right]=2\times(0.429-0.25)=0.357$. Putting everything in one community gives $Q=1-1=0$. Moving one node of a triangle into a community of its own drops $Q$ to 0.19. The two triangles win, as intuition says.</p>
<!--fig-->
<p>The <b>Leiden</b> algorithm (an improved version of Louvain) searches for a high-modularity split efficiently: it moves single nodes between communities when that raises $Q$, refines communities so they stay well connected, then merges each community into one node and repeats. Raising $\gamma$ increases the penalty for large communities, so higher resolution gives more, smaller clusters. At $\gamma=2$ the two-triangle split scores $2\times(0.429-0.5)=-0.14$, still the best this tiny graph allows; but in a large graph, where big communities contain tighter sub-groups, the doubled penalty on big communities makes splitting them pay off.</p>

<h3>3. How many clusters? There is no single answer</h3>
<p>Biology is hierarchical: immune cell, then T cell, then CD8 T cell, then exhausted CD8 T cell. Each resolution reveals a different level, and none is "the" right one. Practical checks: do clusters persist when the random seed, the number of neighbours or the number of components changes slightly (stability)? Do they have distinct marker genes? Do known biological groups map cleanly onto them? A good approach is to cluster coarsely, annotate the major types, then sub-cluster each type separately with its own variable genes.</p>
<p>The 2D <b>UMAP</b> plot is for display. It preserves local neighbourhoods but distorts distances and sizes, so clusters should be computed on the neighbour graph, not drawn by eye on UMAP coordinates.</p>

<h3>4. Marker genes: a rank test, by hand</h3>
<p>To name a cluster, find genes that are higher in it than in all other cells. The default test in many tools is the <b>Wilcoxon rank-sum test</b>, which uses ranks rather than raw values, so it is not thrown off by a few extreme counts. Example: a gene's normalised expression in cluster A is 5, 7, 8 and in the rest 1, 2, 3, 6. Rank all seven values from smallest: 1, 2, 3 get ranks 1–3; 5 is rank 4; 6 rank 5; 7 rank 6; 8 rank 7. Cluster A's rank sum is $4+6+7=17$. Subtract the smallest possible rank sum for 3 values ($1+2+3=6$) to get $U=11$. The maximum possible is $3\times4=12$, reached if every A value beats every other value.</p>
<!--fig-->
<p>So $U/12=0.92$ is the probability that a random A cell has higher expression than a random other cell, known as the <b>AUC</b> (area under the receiver operating characteristic curve). An AUC near 1 means a clean marker; 0.5 means no difference. Good markers are both <b>specific</b> (rarely expressed elsewhere) and <b>sensitive</b> (expressed in most cells of the cluster). A <b>dot plot</b> shows both at a glance: dot size is the fraction of cells expressing the gene, colour the average level.</p>

<h3>5. Naming clusters</h3>
<ul><li><b>Manual annotation with canonical markers.</b> CD3E marks T cells; MS4A1 and CD79A mark B cells; CD14 and LYZ classical monocytes; NKG7 and GNLY natural killer cells; PPBP platelets; PTPRC all immune cells; PECAM1 endothelium; EPCAM epithelium; COL1A1 fibroblasts. Requires domain knowledge and the literature.</li>
<li><b>Reference mapping.</b> Project the new cells into the space of an annotated atlas and transfer labels from the nearest reference cells, by majority vote or a trained classifier (CellTypist, Azimuth, scArches, SingleR). If 12 of a cell's 15 nearest reference neighbours are CD8 T cells, it is labelled CD8 T with 80% agreement. Fast and consistent, but it can only assign types the reference contains: a novel cell type gets forced into the nearest known label, so check for low-confidence cells.</li>
<li><b>Foundation-model embeddings</b> trained on tens of millions of cells, used for label transfer in the same way.</li></ul>
<p>Combine approaches, report confidence, and use standard names from the Cell Ontology so that results can be compared between studies.</p>

<h3>6. Clusters that are not cell types</h3>
<p>Clustering finds whatever differences dominate the data, biological or not. Common impostors: cells grouped by <b>cell-cycle</b> phase (dividing cells of several types clustering together on proliferation genes); a <b>dissociation stress</b> signature (FOS, JUN and heat-shock genes such as HSPA1A switch on within minutes when tissue is digested at 37 °C); high mitochondrial or low-count cells that slipped through QC; and <b>doublets</b>, which express markers of two unrelated types. Conversely, a continuous process can be chopped into arbitrary discrete "types" (over-clustering), and a rare population can be absorbed into a larger one (under-clustering).</p>

<h3>7. The double-dipping trap</h3>
<p>Here is a subtle error. Take a perfectly uniform population and force it into two clusters. The algorithm will split it along whatever random differences exist. Now test genes between the two clusters: many will be hugely "significant", because the clusters were <em>defined</em> to differ in expression. Using the same data both to form groups and to test differences between them is called <b>double dipping</b>, and the resulting p-values are invalid. Treat marker p-values as a ranking tool, not as proof that clusters are distinct. Real evidence comes from independent data: a second dataset, protein markers, or held-out genes.</p>
<pre><code>''' + CODE + r'''</code></pre>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: reading a dot plot</b>
<p>Cluster 3 shows CD3E in 90% of cells, NKG7 in 70%, and no MS4A1 or CD14. T-cell identity plus cytotoxic genes suggests cytotoxic (CD8) T cells; check CD8A versus CD4 to confirm, and GNLY with absence of CD3E would point to NK cells instead.</p></div>
<div class="ex"><b>Example 2: resolution changes the story</b>
<p>At resolution 0.4 there are 8 clusters; at 1.2 there are 19, and the former "monocyte" cluster splits in three. Two of the new clusters differ only in FOS and JUN levels. They are one monocyte population with and without a stress response; merge them. The third differs in FCGR3A (CD16) and is the known non-classical monocyte subset: keep it.</p></div>
<div class="ex"><b>Example 3: a suspicious hybrid</b>
<p>A small cluster of 120 cells expresses both CD3E and CD14 at high levels and has about twice the median UMI count. Two markers of unrelated lineages plus doubled RNA content is the doublet signature. Check doublet scores before claiming a new "T-monocyte" cell.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Clustering on UMAP coordinates.</b> UMAP distorts distances; cluster on the neighbour graph.</li>
<li><b>Believing there is one correct number of clusters.</b> Explore resolutions and check stability.</li>
<li><b>Trusting marker p-values as proof.</b> Clusters defined from the data guarantee small p-values.</li>
<li><b>Annotating stress, cycle or doublet clusters as cell types.</b> Inspect their top genes and QC metrics.</li>
<li><b>Accepting reference labels blindly.</b> A cell type missing from the reference gets mislabelled.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a neighbour graph handle clusters of different shapes and sizes better than k-means?</li>
<li>What do the two terms of modularity compare?</li>
<li>Why does raising the resolution give more clusters?</li>
<li>What does an AUC of 0.92 mean for a marker gene?</li>
<li>Why are p-values for genes distinguishing clusters not evidence that the clusters are real?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A cluster expresses both CD3E and CD14 strongly. Likely explanation?</p><details><summary>Show solution</summary><p>T cell–monocyte doublets (or, rarely, real physically interacting pairs); check doublet scores and total counts.</p></details></div>
<div class="prob"><p>A cluster is defined mainly by high FOS, JUN and HSPA1A. Interpretation?</p><details><summary>Show solution</summary><p>Likely a dissociation-induced stress signature rather than a distinct cell type.</p></details></div>
<div class="prob"><p>Why should p-values for cluster markers not be read as confirming that the clusters are real?</p><details><summary>Show solution</summary><p>The clusters were defined from the same data to differ in expression (double dipping), so significance is guaranteed.</p></details></div>
<div class="prob"><p>Compute modularity ($\gamma=1$) for a graph of two separate triangles (no bridge), split into the two triangles.</p><details><summary>Show solution</summary><p>$m=6$; each triangle has 3 edges and degree sum 6. $Q=2\times[3/6-(6/12)^2]=2\times0.25=0.5$.</p></details></div>
<div class="prob"><p>A gene's values are 4, 9, 10 in cluster A and 1, 5, 6, 7 elsewhere. Compute $U$ and the AUC.</p><details><summary>Show solution</summary><p>Ranks: 1→1, 4→2, 5→3, 6→4, 7→5, 9→6, 10→7. A's rank sum is $2+6+7=15$, $U=15-6=9$, AUC $=9/12=0.75$.</p></details></div>
<div class="prob"><p>15 nearest reference neighbours of a cell are 6 CD4 T, 5 CD8 T and 4 NK. What label and confidence would majority vote give, and what would you conclude?</p><details><summary>Show solution</summary><p>CD4 T with only 40% agreement: an uncertain call. The cell may be a type poorly represented in the reference or a doublet; inspect its markers.</p></details></div>
<div class="prob"><p>Why might dividing T cells and dividing B cells end up in the same cluster?</p><details><summary>Show solution</summary><p>Strong cell-cycle gene programmes dominate the variable genes and pull dividing cells together; regress out or exclude cycle genes, or sub-cluster.</p></details></div>
<div class="prob"><p>Clusters change substantially when you rerun with a different random seed. What does that suggest?</p><details><summary>Show solution</summary><p>The split is not stable: probably over-clustering a continuum or noise. Lower the resolution or report only robust clusters.</p></details></div>
</div>
''', ['d8-10', 'd7-4'])
