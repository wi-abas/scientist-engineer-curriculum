L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-22', 'Advanced', r'''
<p>Take a photo of 1000 by 1000 grey pixels: a million numbers. Now keep only 100,000 numbers and rebuild the picture so well you can barely see the difference. Which 100,000? Or take a table of a million users rating ten thousand films, mostly blank, and guess the blanks. Or take gene activity for 20,000 genes in 5,000 cells and find the two directions that best separate cell types. All three problems have the same answer: break the matrix into a few simple patterns, sorted by importance, and keep the important ones. The tool that does this, for <em>every</em> matrix, square or not, is the singular value decomposition (SVD).</p>

<h2>Core ideas</h2>

<h3>1. What any matrix does to a circle</h3>
<p>A $2\times2$ matrix $A$ sends each vector $\mathbf x$ to $A\mathbf x$, and the set of all unit vectors (a circle) always lands on an ellipse, possibly squashed flat. That single picture is the whole SVD.</p>
<p>Why an ellipse? The squared length of the output is $|A\mathbf x|^2=\mathbf x^TA^TA\mathbf x$. The matrix $A^TA$ is symmetric, so (by the spectral theorem from the eigenvalue lesson) it has perpendicular unit eigenvectors $\mathbf v_1,\mathbf v_2$ with eigenvalues $\lambda_1\ge\lambda_2\ge0$. They are non-negative because $\mathbf x^TA^TA\mathbf x=|A\mathbf x|^2\ge0$. Along $\mathbf v_i$, the stretch is $|A\mathbf v_i|=\sqrt{\lambda_i}$. Call these stretches the <b>singular values</b>: $\sigma_i=\sqrt{\lambda_i}$.</p>
<p>Here is the surprising part: the outputs $A\mathbf v_1$ and $A\mathbf v_2$ are perpendicular too. Check: $(A\mathbf v_1)\cdot(A\mathbf v_2)=\mathbf v_1^TA^TA\mathbf v_2=\lambda_2\,\mathbf v_1\cdot\mathbf v_2=0$. So there is a pair of perpendicular input directions that map to a pair of perpendicular output directions, stretched by $\sigma_1$ and $\sigma_2$. Those output directions are the axes of the ellipse. Name the unit output directions $\mathbf u_i=A\mathbf v_i/\sigma_i$.</p>

<h3>2. The decomposition</h3>
<p>We have shown $A\mathbf v_i=\sigma_i\mathbf u_i$ for each $i$. Stack the $\mathbf v$'s as the columns of $V$, the $\mathbf u$'s as the columns of $U$, and the $\sigma$'s on the diagonal of $\Sigma$: then $AV=U\Sigma$. Since $V$ has perpendicular unit columns it is orthogonal ($V^{-1}=V^T$), so</p>
$$A=U\Sigma V^T.$$
<p>The same argument works for any $m\times n$ matrix: $V$ is $n\times n$ orthogonal, $U$ is $m\times m$ orthogonal, and $\Sigma$ is $m\times n$ with $\sigma_1\ge\sigma_2\ge\dots\ge0$ on its diagonal and zeros elsewhere. Read it right to left as three steps: <b>$V^T$ rotates</b> the input so the special directions line up with the axes; <b>$\Sigma$ stretches</b> axis $i$ by $\sigma_i$ (and drops or pads dimensions when $m\ne n$); <b>$U$ rotates</b> into the output space. Every linear map, however messy its entries, is rotate, stretch, rotate.</p>
<p>The same reasoning applied to $AA^T$ shows that the $\mathbf u_i$ are its eigenvectors, with the same nonzero eigenvalues $\sigma_i^2$.</p>

<h3>3. A sum of simple patterns</h3>
<p>Multiply out $U\Sigma V^T$ column by column and it becomes a sum:</p>
$$A=\sigma_1\mathbf u_1\mathbf v_1^T+\sigma_2\mathbf u_2\mathbf v_2^T+\cdots+\sigma_r\mathbf u_r\mathbf v_r^T.$$
<p>Each $\mathbf u_i\mathbf v_i^T$ is an <b>outer product</b>: a matrix whose every row is a multiple of the same row $\mathbf v_i^T$. It has rank 1, the simplest pattern possible. In an image, $\mathbf u_1\mathbf v_1^T$ might be "bright in the middle, dark at the edges"; in a ratings table, "people who like action films rate action films highly". The singular value $\sigma_i$ says how much of the matrix that pattern carries. The number $r$ of nonzero singular values is the <b>rank</b>: how many independent patterns the matrix really holds.</p>

<h3>4. Keeping the top $k$ patterns (Eckart–Young)</h3>
<p>Truncate the sum after $k$ terms to get $A_k$. The Eckart–Young theorem says no rank-$k$ matrix is closer to $A$: $A_k$ is the best rank-$k$ approximation, with error (in the Frobenius norm, the square root of the sum of squared entries)</p>
$$\|A-A_k\|=\sqrt{\sigma_{k+1}^2+\cdots+\sigma_r^2}.$$
<p>Why is the error just the leftover $\sigma$'s? The discarded part is $\sum_{i&gt;k}\sigma_i\mathbf u_i\mathbf v_i^T$, and because the $\mathbf u$'s and $\mathbf v$'s are orthonormal, the squared size of this sum is the sum of $\sigma_i^2$, like Pythagoras with perpendicular pieces. The total "energy" of the matrix is $\sum\sigma_i^2$, so the fraction kept is $\frac{\sigma_1^2+\cdots+\sigma_k^2}{\sigma_1^2+\cdots+\sigma_r^2}$.</p>
<p>Real data usually has fast-falling singular values, which is why compression works. Storing $A_k$ takes $k$ vectors $\mathbf u$ (length $m$), $k$ vectors $\mathbf v$ (length $n$) and $k$ numbers: $k(m+n+1)$ in all. For a $1000\times1000$ image at $k=50$ that is about 100,000 numbers instead of a million. Small singular values are often noise, so truncating also <b>denoises</b>. In a ratings table the top singular vectors are hidden "taste" factors, and $A_k$ fills in the blanks (the idea behind the Netflix Prize recommenders). On a word-by-document count table, they are topics (latent semantic analysis).</p>

<h3>5. PCA is the SVD of centred data</h3>
<p>Put data in a matrix $X$ with one row per sample and one column per measured feature, and subtract each column's mean. The sample covariance matrix is $C=\frac{X^TX}{n-1}$. Substituting $X=U\Sigma V^T$ gives $X^TX=V\Sigma^TU^TU\Sigma V^T=V\Sigma^2V^T$, so the eigenvectors of the covariance are the columns of $V$, with variances $\frac{\sigma_i^2}{n-1}$. These are the <b>principal components</b>: $\mathbf v_1$ is the direction along which the data varies most, $\mathbf v_2$ the most of what is left, perpendicular to it, and so on. Each sample's coordinates in the new axes are the rows of $XV=U\Sigma$.</p>
<p>Plotting the first two columns of $U\Sigma$ is the standard first look at any high-dimensional dataset: cell types separating in single-cell RNA data, populations by geography in genotype data. Computing PCA by SVD of $X$, rather than eigenvectors of $X^TX$, is also numerically safer, because forming $X^TX$ squares the condition number (next section).</p>

<h3>6. Pseudo-inverse and condition number</h3>
<p>To solve $A\mathbf x=\mathbf b$, undo each step: rotate back with $U^T$, divide by each $\sigma_i$, rotate back with $V$. Where $\sigma_i=0$ there is nothing to divide by, so set that component to zero. This gives the <b>pseudo-inverse</b> $A^+=V\Sigma^+U^T$, where $\Sigma^+$ inverts the nonzero singular values. $A^+\mathbf b$ is the least-squares solution, and the shortest one if there are many. It works for any matrix, even non-square or rank-deficient ones.</p>
<p>Dividing by a tiny $\sigma$ amplifies whatever noise lies along that direction. The <b>condition number</b> $\kappa=\sigma_1/\sigma_r$ measures how much relative error in $\mathbf b$ can grow in $\mathbf x$. With $\kappa=10^{10}$, measurement errors can be magnified ten billion times. The fix, <b>truncated SVD</b> or ridge regression, ignores or damps the smallest $\sigma$'s, trading a little bias for a lot of stability.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: an SVD by hand</b>
<p>Find the SVD of $A=\begin{pmatrix}3&amp;0\\4&amp;5\end{pmatrix}$.</p>
<p>$A^TA=\begin{pmatrix}25&amp;20\\20&amp;25\end{pmatrix}$. Its eigenvalues solve $(25-\lambda)^2=400$, so $\lambda=45$ and $5$. Hence $\sigma_1=\sqrt{45}=3\sqrt5\approx6.71$, $\sigma_2=\sqrt5\approx2.24$. The eigenvectors are $\mathbf v_1=\frac1{\sqrt2}(1,1)$ and $\mathbf v_2=\frac1{\sqrt2}(-1,1)$.</p>
<p>Then $\mathbf u_1=A\mathbf v_1/\sigma_1=\frac{1}{\sqrt2\cdot3\sqrt5}(3,9)=\frac1{\sqrt{10}}(1,3)$ and $\mathbf u_2=A\mathbf v_2/\sigma_2=\frac1{\sqrt2\sqrt5}(-3,1)=\frac1{\sqrt{10}}(-3,1)$. Checks: $\mathbf u_1\cdot\mathbf u_2=0$, and $\sigma_1\sigma_2=15=|\det A|$ (area scales by the product of the stretches, because rotations do not change area).</p></div>
<div class="ex"><b>Example 2: how much to keep</b>
<p>An image's singular values are 100, 40, 10, 5, then many tiny ones totalling $\sum\sigma_i^2=12{,}000$. What fraction of the energy does rank 2 keep?</p>
<p>$\frac{100^2+40^2}{12{,}000}=\frac{11{,}600}{12{,}000}\approx96.7\%$. Rank 4 adds $100+25$, reaching $\frac{11{,}725}{12{,}000}\approx97.7\%$. The relative error of rank 2 is $\sqrt{400/12{,}000}\approx18\%$. Beyond the first two patterns, each extra one buys little.</p></div>
<div class="ex"><b>Example 3: PCA in two lines</b>
<p>Centred data from 101 samples of two features has singular values 20 and 2. How much variance does PC1 explain, and what are the variances?</p>
<p>Variances are $\frac{400}{100}=4$ and $\frac4{100}=0.04$. PC1 explains $\frac{400}{404}\approx99\%$. The cloud is almost a line along $\mathbf v_1$, so one number per sample describes it well.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Confusing singular values with eigenvalues.</b> For a non-symmetric matrix they differ: singular values are always real and non-negative; eigenvalues can be negative or complex. $\mathrm{diag}(-3,2)$ has eigenvalues $-3,2$ but singular values $3,2$.</li>
<li><b>Forgetting to centre before PCA.</b> Without subtracting the means, the first component just points at the mean of the data.</li>
<li><b>Not scaling features.</b> PCA on features in different units (metres and grams) lets the largest-unit feature dominate. Standardise if units are arbitrary.</li>
<li><b>Inverting tiny singular values.</b> A $\sigma$ of $10^{-12}$ usually means "zero plus rounding error": treat it as zero, or regularise.</li>
<li><b>Mismatching $\mathbf u_i$ and $\mathbf v_i$ signs.</b> You can flip both $\mathbf u_i$ and $\mathbf v_i$ together, but not just one; compute $\mathbf u_i=A\mathbf v_i/\sigma_i$ to keep them consistent.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why are the images $A\mathbf v_1$ and $A\mathbf v_2$ perpendicular?</li>
<li>What does the number of nonzero singular values tell you?</li>
<li>Why is the error of the best rank-$k$ approximation the square root of the sum of the discarded $\sigma_i^2$?</li>
<li>How do the principal components of a dataset relate to its SVD?</li>
<li>Why does a large condition number make solving $A\mathbf x=\mathbf b$ risky?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What are the singular values of an orthogonal matrix? Of $\mathrm{diag}(-3,2)$?</p><details><summary>Show solution</summary><p>An orthogonal matrix preserves lengths, so every $\sigma=1$. For the diagonal: 3 and 2; the minus sign is absorbed into $U$ (a reflection).</p></details></div>
<div class="prob"><p>A matrix has singular values 10, 5, 0.1, 0.01. What is its rank? What is the relative error of the best rank-2 approximation?</p><details><summary>Show solution</summary><p>Rank 4. Error $\sqrt{0.01+0.0001}/\sqrt{100+25+0.0101}\approx0.009$, under 1%. Numerically it is "almost rank 2".</p></details></div>
<div class="prob"><p>Find the singular values of $\begin{pmatrix}1&amp;1\\0&amp;0\end{pmatrix}$.</p><details><summary>Show solution</summary><p>$A^TA=\begin{pmatrix}1&amp;1\\1&amp;1\end{pmatrix}$ with eigenvalues 2 and 0, so $\sigma=\sqrt2,0$. Rank 1: every output is a multiple of $(1,0)$.</p></details></div>
<div class="prob"><p>Why is the rank-1 approximation of a matrix whose rows are nearly identical a good one?</p><details><summary>Show solution</summary><p>Every row is nearly a multiple of one pattern $\mathbf v_1^T$, so the matrix is nearly an outer product. $\sigma_1$ dominates and $\sigma_1\mathbf u_1\mathbf v_1^T$ captures almost all of it.</p></details></div>
<div class="prob"><p>How many numbers does a rank-20 approximation of a $500\times2000$ matrix need, versus the full matrix?</p><details><summary>Show solution</summary><p>$20(500+2000+1)=50{,}020$ versus $1{,}000{,}000$: about 5%.</p></details></div>
<div class="prob"><p>Show that $\sigma_1\sigma_2=|\det A|$ for a $2\times2$ matrix.</p><details><summary>Show solution</summary><p>$\det A=\det U\det\Sigma\det V^T$. Orthogonal matrices have determinant $\pm1$, so $|\det A|=\det\Sigma=\sigma_1\sigma_2$. Geometrically, rotations keep areas and the stretch multiplies area by $\sigma_1\sigma_2$.</p></details></div>
<div class="prob"><p>A system has $\sigma_1=1000$ and $\sigma_r=0.001$. Your right-hand side has 0.01% relative noise. Roughly how large could the relative error in the solution be?</p><details><summary>Show solution</summary><p>$\kappa=10^6$, so up to $10^6\times10^{-4}=100$, i.e. 10,000%: the answer could be meaningless. Use truncated SVD or ridge regularisation.</p></details></div>
<div class="prob"><p>A ratings matrix (users by films) is well approximated by rank 10. Interpret $\mathbf u_i$, $\mathbf v_i$ and $\sigma_i$.</p><details><summary>Show solution</summary><p>Each $i$ is a hidden taste factor (say "likes sci-fi"). $\mathbf v_i$ says how much each film has that factor, $\mathbf u_i$ how much each user cares about it, $\sigma_i$ how important the factor is overall. A predicted rating is $\sum_i\sigma_iu_{\text{user},i}v_{\text{film},i}$.</p></details></div>
</div>
''', ['d1-20', 'd1-21'])
