L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-22', 'Advanced', r'''
<p>The singular value decomposition (SVD) works for <em>every</em> matrix, square or not, and tells you everything about it: its rank, its most important directions, and the best low-rank approximation. It powers PCA, image compression, recommender systems, pseudo-inverses, noise reduction, and analysis of neural network weights.</p>

<h2>Core ideas</h2>
<h3>The statement</h3>
<p>Any $m\times n$ matrix factors as</p>
$$A=U\Sigma V^T$$
<p>where $U$ ($m\times m$) and $V$ ($n\times n$) are orthogonal and $\Sigma$ is diagonal with non-negative <b>singular values</b> $\sigma_1\ge\sigma_2\ge\dots\ge0$.</p>

<h3>The geometric meaning</h3>
<p>Every linear map is: <b>rotate, stretch along axes, rotate</b>. $V^T$ rotates the input so its special directions line up with the axes; $\Sigma$ stretches each axis by $\sigma_i$ (and drops or adds dimensions); $U$ rotates into the output space. A unit circle always maps to an ellipse whose semi-axes have lengths $\sigma_i$ along the directions $\mathbf u_i$.</p>

<h3>As a sum of rank-one pieces</h3>
$$A=\sigma_1\mathbf u_1\mathbf v_1^T+\sigma_2\mathbf u_2\mathbf v_2^T+\cdots+\sigma_r\mathbf u_r\mathbf v_r^T$$
<p>Each term is a simple "pattern" (an outer product), weighted by its importance $\sigma_i$. The number of nonzero $\sigma_i$ is the rank.</p>

<h3>Best low-rank approximation (Eckart–Young)</h3>
<p>Keep only the top $k$ terms. The result $A_k$ is the <b>closest rank-$k$ matrix to $A$</b> in the least-squares sense, with error $\sqrt{\sigma_{k+1}^2+\cdots+\sigma_r^2}$. If singular values drop off fast, a few terms capture almost everything.</p>
<ul><li><b>Image compression:</b> a 1000×1000 grayscale image stored at rank 50 needs $50\times(1000+1000+1)\approx100{,}000$ numbers instead of $10^6$.</li>
<li><b>Recommender systems:</b> the user × movie ratings matrix is approximately low-rank; the singular vectors are hidden "taste" factors.</li>
<li><b>Denoising:</b> small singular values are often noise; drop them.</li>
<li><b>Latent semantic analysis:</b> SVD of a word–document matrix finds topics.</li></ul>

<h3>Connection to eigenvalues</h3>
<p>$A^TA=V\Sigma^2V^T$, so the $\mathbf v_i$ are eigenvectors of $A^TA$ and $\sigma_i=\sqrt{\lambda_i(A^TA)}$. Similarly $\mathbf u_i$ are eigenvectors of $AA^T$. That's how you compute a small SVD by hand.</p>

<h3>PCA is SVD</h3>
<p>Centre a data matrix $X$ (rows = samples) by subtracting the column means. Then the SVD $X=U\Sigma V^T$ gives: principal directions = columns of $V$; variance along each = $\sigma_i^2/(n-1)$; projected coordinates = $U\Sigma$. Plotting the top two components is the standard first look at single-cell RNA data, genetic population structure, or any high-dimensional dataset.</p>

<h3>Pseudo-inverse and conditioning</h3>
<p>$A^+=V\Sigma^+U^T$ (invert the nonzero $\sigma$'s) gives the least-squares solution of any system, even rank-deficient ones. The <b>condition number</b> $\sigma_1/\sigma_r$ measures sensitivity: if it's $10^{10}$, tiny measurement errors can be magnified ten billion times in the answer.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>SVD of $A=\begin{pmatrix}3&amp;0\\4&amp;5\end{pmatrix}$.</p>
<p>$A^TA=\begin{pmatrix}25&amp;20\\20&amp;25\end{pmatrix}$, eigenvalues 45 and 5. So $\sigma_1=\sqrt{45}=3\sqrt5$, $\sigma_2=\sqrt5$, with $\mathbf v_1=\frac{1}{\sqrt2}(1,1)$, $\mathbf v_2=\frac{1}{\sqrt2}(-1,1)$. Then $\mathbf u_i=A\mathbf v_i/\sigma_i$: $\mathbf u_1=\frac{1}{\sqrt{10}}(1,3)$, $\mathbf u_2=\frac{1}{\sqrt{10}}(-3,1)$. Check: $\sigma_1\sigma_2=15=|\det A|$.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What are the singular values of an orthogonal matrix? Of $\text{diag}(-3,2)$?</p><details><summary>Show solution</summary><p>All 1 (it preserves lengths). For the diagonal: 3 and 2, since singular values are non-negative; the sign goes into $U$.</p></details></div>
<div class="prob"><p>A matrix has singular values 10, 5, 0.1, 0.01. What's its rank? What's the relative error of the best rank-2 approximation?</p><details><summary>Show solution</summary><p>Rank 4. Error $\sqrt{0.01+0.0001}/\sqrt{100+25+0.01+0.0001}\approx0.009$, under 1%.</p></details></div>
<div class="prob"><p>Explain why the rank-1 approximation of a matrix whose rows are nearly identical is good.</p><details><summary>Show solution</summary><p>Nearly identical rows mean every row ≈ a multiple of one pattern $\mathbf v_1^T$. So $\sigma_1$ dominates and $\sigma_1\mathbf u_1\mathbf v_1^T$ captures almost all of it.</p></details></div>
<div class="prob"><p>How many numbers does storing a rank-$k$ approximation of an $m\times n$ matrix take?</p><details><summary>Show solution</summary><p>$k(m+n+1)$: $k$ vectors $\mathbf u$, $k$ vectors $\mathbf v$, $k$ singular values.</p></details></div>
<div class="prob"><p>For a 2D dataset, the singular values of the centred data matrix are 20 and 2 (with $n=101$ samples). What fraction of the variance does the first principal component explain?</p><details><summary>Show solution</summary><p>$\frac{400}{400+4}\approx99\%$. The data lies almost on a line.</p></details></div>
</div>
''', ['d1-20', 'd1-21'])
