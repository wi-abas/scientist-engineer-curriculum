L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-4', 'Core', r'''
<p>A single-cell experiment hands you a table: 10,000 cells, and for each one the activity of 20,000 genes. Nobody told you which cells are neurons, which are immune cells, which are something nobody has named yet. How do you even look at it? You cannot plot 20,000 axes. Two questions come first. Which cells are similar to which (<b>clustering</b>)? And can each cell be described by a handful of numbers instead of 20,000, so we can see the data (<b>dimensionality reduction</b>)? Both are unsupervised: there are no labels to learn from, only the shape of the data cloud. And both are full of traps, because the methods always return an answer, whether or not the structure is real.</p>

<h2>Core ideas</h2>

<h3>1. k-means: the simplest clustering, derived</h3>
<p>Say what a good clustering is, then find it. Give each of $k$ clusters a centre $\boldsymbol\mu_j$, and measure the total squared distance from each point to its own cluster's centre:</p>
$$J=\sum_i|\mathbf x_i-\boldsymbol\mu_{c(i)}|^2,$$
<p>where $c(i)$ is the cluster of point $i$. Small $J$ means tight clusters. Minimising over both the assignments and the centres at once is hard, but each alone is easy:</p>
<ul>
<li><b>Fix the centres; choose assignments.</b> Each point's term depends only on its own assignment, so send each point to its nearest centre.</li>
<li><b>Fix the assignments; choose centres.</b> The point $\boldsymbol\mu$ minimising $\sum|\mathbf x_i-\boldsymbol\mu|^2$ over a cluster is its mean (set the derivative $-2\sum(\mathbf x_i-\boldsymbol\mu)$ to zero). So move each centre to the mean of its points.</li>
</ul>
<p>Alternate the two steps. Neither step can increase $J$, and there are finitely many possible assignments, so the algorithm must stop. But it stops at a <em>local</em> minimum that depends on where the centres started, so run it several times, or use <b>k-means++</b>, which spreads the starting centres out. Watch it run:</p>
<div class="viz" data-viz="kmeans"></div>
<p>What k-means assumes follows from the derivation. Using squared distance to a centre means each cluster claims the region closer to its centre than to any other, so the boundaries are straight and the regions convex. Clusters are expected to be round blobs of similar size. Two concentric rings, or a long curved band, defeat it. And you must choose $k$.</p>

<h3>2. Other ways to define a cluster</h3>
<p>Each method embodies a different idea of what a cluster <em>is</em>:</p>
<ul>
<li><b>Hierarchical clustering:</b> start with every point alone and repeatedly merge the two closest groups, recording a tree (dendrogram). Cut the tree at any height to get any number of clusters. "Closest groups" needs a definition: nearest members (single linkage, makes long chains), farthest members (complete), average, or the merge that increases $J$ least (Ward).</li>
<li><b>Density-based (DBSCAN, HDBSCAN):</b> a cluster is a dense region separated by sparse ones. Points in sparse areas are labelled noise. Finds rings and odd shapes; no $k$ needed.</li>
<li><b>Gaussian mixture models:</b> assume each cluster is a bell-shaped (Gaussian) blob, possibly elongated, and give each point a <em>probability</em> of belonging to each. Fitted by expectation–maximisation, which is k-means with soft assignments.</li>
<li><b>Graph-based (Louvain, Leiden):</b> connect each point to its nearest neighbours, then find communities: groups with many links inside and few between. The standard for single-cell data.</li>
</ul>
<p><b>How many clusters?</b> $J$ always falls as $k$ grows (with $k=n$ it is zero), so you cannot just minimise it. Look for an "elbow" where adding clusters stops helping much; compute the <b>silhouette</b> (how much closer each point is to its own cluster than to the next one); check <b>stability</b> (do the same clusters appear on resampled data?); and above all, check whether the clusters mean something, such as known marker genes. Clusters are hypotheses, not discoveries.</p>

<h3>3. PCA: the best flat view</h3>
<p>To reduce dimensions linearly, project the data onto a few directions. Which directions keep the most information? The ones along which the data varies most, because a direction in which every point has the same value tells you nothing about how they differ. Centre the data and find the unit vector $\mathbf v$ maximising the variance of the projections $\mathbf x_i\cdot\mathbf v$. As shown in the SVD lesson, the answer is the top eigenvector of the covariance matrix, which is the first right singular vector of the centred data matrix. The next component is the best direction perpendicular to the first, and so on.</p>
<p>The <b>explained variance</b> of component $j$ is $\frac{\sigma_j^2}{\sum\sigma_i^2}$. If the first 10 components of 20,000-gene data explain 85% of the variance, the cells lie close to a 10-dimensional flat subspace: a few coordinated gene programmes drive most variation. PCA is fast, deterministic, and its directions (<b>loadings</b>) say which original features matter. Equivalently, it finds the flat subspace with the smallest total squared distance from the points to their projections, so it is also the best linear compression.</p>

<h3>4. Nonlinear maps: t-SNE and UMAP</h3>
<p>Data often lie on a curved surface inside the high-dimensional space, like a rolled-up sheet. PCA can only flatten it by squashing, overlapping distant parts. <b>t-SNE</b> and <b>UMAP</b> instead try to keep each point's nearest neighbours as neighbours in 2D, ignoring larger distances. They make beautiful maps where cell types separate clearly.</p>
<p>They are also easy to misread, because preserving <em>local</em> neighbourhoods says nothing reliable about anything else. Distances between clusters, cluster sizes and apparent gaps depend on parameters (perplexity, number of neighbours) and random seeds. Even random data can show "clusters" at low perplexity. Use these maps to look, then confirm structure in PCA space or with direct measures. Standard practice for single-cell data: PCA to 30–50 components first, then cluster on a neighbour graph, then UMAP for display only.</p>

<h3>5. Learned compression: autoencoders</h3>
<p>An <b>autoencoder</b> is a neural network trained to reproduce its input through a narrow middle layer: an encoder squeezes 20,000 numbers into, say, 10, and a decoder rebuilds the original from them. Whatever the 10 numbers hold must be what matters. With purely linear layers and squared error, it learns the same subspace as PCA; with nonlinear layers it can follow curved structure. <b>Variational autoencoders</b> (such as scVI for single-cell counts) make the code probabilistic and can model count noise and batch effects. Other linear methods: <b>NMF</b> (non-negative parts, like gene programmes that add up) and <b>ICA</b> (statistically independent sources, like separating voices in a recording).</p>

<h3>6. The curse of dimensionality</h3>
<p>High-dimensional space behaves strangely. Take a cube of side 1 and the inner cube of side 0.9. In 1D the inner part holds 90% of the length; in 100 dimensions it holds $0.9^{100}\approx0.00003$ of the volume: almost everything is near the surface. Similarly, for random points the nearest and farthest neighbours end up at nearly the same distance, so "nearest" stops meaning much. To fill space evenly at 10 points per axis takes $10^d$ points. That is why we reduce dimensions first and why methods that rely on distances degrade with many irrelevant features. Real data usually escape the curse because they lie near a low-dimensional structure; finding that structure is what this lesson is about.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: one round of k-means</b>
<p>Points on a line: 1, 2, 3, 10, 11, 12. Start with centres 1 and 3 ($k=2$).</p>
<p>Assign: 1 and 2 go to centre 1; 3, 10, 11, 12 go to centre 3 (2 is equidistant, broken toward the first). New centres: 1.5 and 9. Reassign: 1, 2, 3 to 1.5; 10, 11, 12 to 9. New centres: 2 and 11. Reassign: no change, so it has converged with $J=1+0+1+1+0+1=4$.</p></div>
<div class="ex"><b>Example 2: reading explained variance</b>
<p>Singular values of a centred dataset are 30, 20, 10, 5, 5, 5. How many components keep 90% of the variance?</p>
<p>Squares: 900, 400, 100, 25, 25, 25, total 1,475. Cumulative: 61%, 88%, 95%. Three components keep 95%, two only 88%; three are needed for 90%.</p></div>
<div class="ex"><b>Example 3: a misleading map</b>
<p>On a UMAP, cluster A sits far from B and C, and C looks twice as big as B. What can you conclude?</p>
<p>Very little: UMAP does not preserve between-cluster distances or cluster sizes. Count cells to compare sizes; compute distances between cluster centres in PCA space to compare separation.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Not scaling features.</b> Distances are dominated by whichever feature has the largest units; standardise first (or log-transform counts).</li>
<li><b>Reading global structure from t-SNE or UMAP.</b> Only local neighbourhoods are meaningful.</li>
<li><b>Choosing $k$ by minimising $J$.</b> It always decreases with $k$.</li>
<li><b>Trusting one k-means run.</b> Results depend on the starting centres; use several restarts.</li>
<li><b>Clustering and then "discovering" that clusters differ.</b> Testing for differences between clusters defined from the same data is circular; the p-values are invalid.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does each of the two k-means steps never increase $J$?</li>
<li>Why does k-means fail on two concentric rings while DBSCAN succeeds?</li>
<li>Why does PCA choose directions of maximum variance?</li>
<li>What does UMAP preserve, and what does it not?</li>
<li>Why do nearest-neighbour distances lose meaning in very high dimensions?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Two clusters look far apart on a UMAP. Can you conclude they are very different?</p><details><summary>Show solution</summary><p>Not reliably: UMAP preserves local neighbourhoods, not global distances. Check in PCA space or with direct measures.</p></details></div>
<div class="prob"><p>Why does k-means fail on two concentric rings?</p><details><summary>Show solution</summary><p>Assigning each point to the nearest centre produces convex regions separated by straight boundaries; a ring cannot be cut from its inner ring that way. Use DBSCAN or spectral clustering.</p></details></div>
<div class="prob"><p>The first 10 PCs explain 85% of variance in 20,000-gene data. What does that suggest?</p><details><summary>Show solution</summary><p>The data lie near a 10-dimensional subspace: most variation comes from a few coordinated programmes.</p></details></div>
<div class="prob"><p>Run k-means on 0, 1, 5, 6 with $k=2$, starting centres 0 and 1.</p><details><summary>Show solution</summary><p>Assign: {0} and {1,5,6}; centres 0 and 4. Assign: {0,1} and {5,6}; centres 0.5 and 5.5. Assign: unchanged. Converged with $J=0.25\times4=1$.</p></details></div>
<div class="prob"><p>Show that the mean minimises $\sum_i(x_i-\mu)^2$.</p><details><summary>Show solution</summary><p>Derivative $-2\sum(x_i-\mu)=0$ gives $\mu=\frac1n\sum x_i$; the second derivative $2n&gt;0$, so it is a minimum.</p></details></div>
<div class="prob"><p>In a 50-dimensional cube, what fraction of the volume lies within 0.05 of the surface (inner cube side 0.9)?</p><details><summary>Show solution</summary><p>$1-0.9^{50}=1-0.005=99.5\%$.</p></details></div>
<div class="prob"><p>Your features are height in metres and income in dollars. What goes wrong with k-means unscaled?</p><details><summary>Show solution</summary><p>Income differences (thousands) swamp height differences (fractions of a metre), so clusters are effectively by income alone. Standardise both.</p></details></div>
<div class="prob"><p>A linear autoencoder with a 3-unit middle layer is trained with squared error. What does it learn?</p><details><summary>Show solution</summary><p>The same 3-dimensional subspace as the top 3 principal components (though not necessarily the same individual axes).</p></details></div>
</div>
''', ['d7-2', 'd1-22'])
