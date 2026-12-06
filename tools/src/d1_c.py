L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-18', 'Core', r'''
<p>Linear algebra is the mathematics of many numbers at once. Images, datasets, quantum states, forces in a bridge and the weights of a neural network are all vectors and matrices. It's arguably the most useful branch of maths for a modern scientist-engineer.</p>

<h2>Core ideas</h2>
<h3>Vectors</h3>
<p>A vector $\mathbf v=(v_1,\dots,v_n)$ is a list of numbers, pictured as an arrow in $n$-dimensional space. You can add vectors (tip to tail) and scale them by numbers. Every vector is a <b>linear combination</b> of the standard basis vectors: $(3,2)=3\hat\imath+2\hat\jmath$.</p>
<p><b>Dot product:</b> $\mathbf a\cdot\mathbf b=\sum a_ib_i=|\mathbf a||\mathbf b|\cos\theta$. It measures alignment: zero means perpendicular. It gives lengths ($|\mathbf a|=\sqrt{\mathbf a\cdot\mathbf a}$), angles, projections, and similarity scores between word embeddings ("cosine similarity").</p>
<p><b>Cross product</b> (3D only): $\mathbf a\times\mathbf b$ is perpendicular to both, with length $|\mathbf a||\mathbf b|\sin\theta$ (the parallelogram's area). It gives torque $\boldsymbol\tau=\mathbf r\times\mathbf F$ and magnetic force $q\mathbf v\times\mathbf B$.</p>

<h3>Matrices as transformations</h3>
<p>The single most important insight: <b>a matrix is a function that transforms space linearly</b>, keeping grid lines parallel and evenly spaced and the origin fixed. The columns of the matrix tell you where the basis vectors land:</p>
$$A=\begin{pmatrix}a&amp;b\\c&amp;d\end{pmatrix}:\quad\hat\imath\mapsto\begin{pmatrix}a\\c\end{pmatrix},\;\hat\jmath\mapsto\begin{pmatrix}b\\d\end{pmatrix}$$
<p>Then $A\mathbf x=x_1(\text{col }1)+x_2(\text{col }2)$. Play with the columns and watch the grid deform:</p>
<div class="viz" data-viz="lintrans"></div>
<p>Rotation by $\theta$: $\begin{pmatrix}\cos\theta&amp;-\sin\theta\\\sin\theta&amp;\cos\theta\end{pmatrix}$. Scaling: $\text{diag}(s_x,s_y)$. Shear: $\begin{pmatrix}1&amp;k\\0&amp;1\end{pmatrix}$. Projection onto the $x$-axis: $\begin{pmatrix}1&amp;0\\0&amp;0\end{pmatrix}$.</p>

<h3>Systems of equations as matrices</h3>
<p>Any linear system is $A\mathbf x=\mathbf b$: "which input vector does $A$ send to $\mathbf b$?" You solve it by <b>Gaussian elimination</b>: use row operations to reduce to triangular form, then back-substitute. This is what <code>numpy.linalg.solve</code> does (via LU decomposition). The system has a unique solution, none, or infinitely many, mirroring the two-lines picture from algebra.</p>

<h3>Why this matters</h3>
<ul><li>A dataset of $m$ samples with $n$ features is an $m\times n$ matrix.</li>
<li>A neural network layer is $\mathbf y=\sigma(W\mathbf x+\mathbf b)$: a matrix transformation followed by a nonlinearity.</li>
<li>3D graphics and robotics chain rotation and translation matrices to place objects and joints.</li>
<li>Circuit analysis, structural analysis (finite elements) and chemical equation balancing all reduce to $A\mathbf x=\mathbf b$.</li></ul>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Balance $\text{C}_3\text{H}_8+\text{O}_2\to\text{CO}_2+\text{H}_2\text{O}$ as a linear system.</p>
<p>Unknowns $a,b,c,d$. C: $3a=c$. H: $8a=2d$. O: $2b=2c+d$. Set $a=1$: $c=3$, $d=4$, $2b=10$, $b=5$. So $\text{C}_3\text{H}_8+5\text{O}_2\to3\text{CO}_2+4\text{H}_2\text{O}$. Chemistry software does this with null-space computations.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find the angle between $(1,2,2)$ and $(2,0,-1)$.</p><details><summary>Show solution</summary><p>Dot $=2+0-2=0$: they're perpendicular, $90^\circ$.</p></details></div>
<div class="prob"><p>Compute $(1,0,2)\times(0,3,1)$.</p><details><summary>Show solution</summary><p>$(0\cdot1-2\cdot3,\;2\cdot0-1\cdot1,\;1\cdot3-0)=(-6,-1,3)$.</p></details></div>
<div class="prob"><p>Write the matrix that reflects across the line $y=x$.</p><details><summary>Show solution</summary><p>It swaps $\hat\imath$ and $\hat\jmath$: $\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}$.</p></details></div>
<div class="prob"><p>Solve by elimination: $x+y+z=6$, $2y+5z=-4$, $2x+5y-z=27$.</p><details><summary>Show solution</summary><p>$R_3-2R_1$: $3y-3z=15\Rightarrow y-z=5$. With $2y+5z=-4$: $7z=-14$, $z=-2$, $y=3$, $x=5$.</p></details></div>
<div class="prob"><p>Project $\mathbf b=(3,4)$ onto $\mathbf a=(1,0)$ and onto $(1,1)$.</p><details><summary>Show solution</summary><p>$\text{proj}_\mathbf a\mathbf b=\frac{\mathbf a\cdot\mathbf b}{\mathbf a\cdot\mathbf a}\mathbf a$: $(3,0)$, and $\frac72(1,1)=(3.5,3.5)$.</p></details></div>
</div>
''', ['d1-2', 'd1-4'])

add('d1-19', 'Core', r'''
<p>These are the operations that let you compute with matrices and understand what a transformation does: compose it, undo it, measure how much it squashes space, and count how many dimensions survive.</p>

<h2>Core ideas</h2>
<h3>Matrix multiplication = composition</h3>
<p>$(AB)_{ij}=\sum_kA_{ik}B_{kj}$: row $i$ of $A$ dotted with column $j$ of $B$. It's defined so that $(AB)\mathbf x=A(B\mathbf x)$: apply $B$ first, then $A$. That's why:</p>
<ul><li>Inner dimensions must match: $(m\times n)(n\times p)\to m\times p$.</li>
<li>It's associative, $(AB)C=A(BC)$, but <b>not commutative</b>: rotate-then-shear differs from shear-then-rotate.</li>
<li>$(AB)^T=B^TA^T$ and $(AB)^{-1}=B^{-1}A^{-1}$ (undo in reverse order, like taking off socks and shoes).</li></ul>
<p>A GPU is, at heart, a machine for doing this operation extremely fast; that's why deep learning took off when it did.</p>

<h3>The determinant</h3>
<p>$\det A$ is the factor by which $A$ scales area (2D) or volume (3D). Negative means orientation flips (a mirror image).</p>
$$\det\begin{pmatrix}a&amp;b\\c&amp;d\end{pmatrix}=ad-bc$$
<p>For 3×3, expand along a row with cofactors; for larger matrices, reduce to triangular form (the determinant is then the product of the diagonal). Key facts: $\det(AB)=\det A\det B$, and <b>$\det A=0$ exactly when $A$ squashes space into a lower dimension</b>, so information is lost and $A$ can't be undone.</p>

<h3>The inverse</h3>
<p>$A^{-1}$ undoes $A$: $A^{-1}A=I$. It exists iff $\det A\ne0$. For 2×2:</p>
$$\begin{pmatrix}a&amp;b\\c&amp;d\end{pmatrix}^{-1}=\frac{1}{ad-bc}\begin{pmatrix}d&amp;-b\\-c&amp;a\end{pmatrix}$$
<p>For bigger matrices, row-reduce $[A\,|\,I]$ to $[I\,|\,A^{-1}]$. In practice you <b>almost never compute an inverse</b>; to solve $A\mathbf x=\mathbf b$ you factor $A$ (LU, QR, Cholesky), which is faster and numerically safer.</p>

<h3>Rank</h3>
<p>The rank is the number of dimensions of the output: the number of linearly independent columns. A 3×3 matrix of rank 2 flattens space onto a plane. Equivalent statements for a square $n\times n$ matrix (the "invertible matrix theorem"):</p>
<p>$A$ is invertible $\iff\det A\ne0\iff\text{rank }A=n\iff$ columns are independent $\iff A\mathbf x=\mathbf0$ only for $\mathbf x=\mathbf0\iff$ 0 is not an eigenvalue.</p>
<p><b>Rank–nullity:</b> rank + dimension of the null space = number of columns. Dimensions that don't survive are sent to zero.</p>
<p>Low rank is everywhere in data: a 1000×1000 matrix of user ratings may be well approximated by rank 20, because tastes depend on a few hidden factors. LoRA fine-tuning of large language models exploits exactly this.</p>

<h3>Special matrices</h3>
<ul><li><b>Identity</b> $I$: does nothing. <b>Diagonal</b>: scales each axis.</li>
<li><b>Symmetric</b> $A=A^T$: covariance matrices, Hessians, physical stiffness. They have real eigenvalues and perpendicular eigenvectors.</li>
<li><b>Orthogonal</b> $Q^TQ=I$: rotations and reflections, preserve lengths, and $Q^{-1}=Q^T$.</li>
<li><b>Triangular</b>: easy to solve by substitution.</li></ul>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Is $A=\begin{pmatrix}1&amp;2&amp;3\\4&amp;5&amp;6\\7&amp;8&amp;9\end{pmatrix}$ invertible?</p>
<p>Row reduce: $R_2-4R_1=(0,-3,-6)$, $R_3-7R_1=(0,-6,-12)=2(R_2')$. The third row becomes zero, so rank 2, $\det=0$, not invertible. Column 3 = 2·(column 2) − column 1.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Compute $AB$ and $BA$ for $A=\begin{pmatrix}1&amp;2\\0&amp;1\end{pmatrix}$, $B=\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}$.</p><details><summary>Show solution</summary><p>$AB=\begin{pmatrix}2&amp;1\\1&amp;0\end{pmatrix}$, $BA=\begin{pmatrix}0&amp;1\\1&amp;2\end{pmatrix}$. Different.</p></details></div>
<div class="prob"><p>Invert $\begin{pmatrix}4&amp;7\\2&amp;6\end{pmatrix}$.</p><details><summary>Show solution</summary><p>$\det=10$: $\frac{1}{10}\begin{pmatrix}6&amp;-7\\-2&amp;4\end{pmatrix}$.</p></details></div>
<div class="prob"><p>$\det$ of $\begin{pmatrix}2&amp;0&amp;1\\1&amp;3&amp;2\\1&amp;1&amp;1\end{pmatrix}$.</p><details><summary>Show solution</summary><p>Expand row 1: $2(3-2)-0+1(1-3)=2-2=0$. Singular.</p></details></div>
<div class="prob"><p>If $\det A=3$ and $A$ is 4×4, what is $\det(2A)$ and $\det(A^{-1})$?</p><details><summary>Show solution</summary><p>$2^4\cdot3=48$ (each of 4 dimensions doubles). $1/3$.</p></details></div>
<div class="prob"><p>What is the rank of the outer product $\mathbf u\mathbf v^T$ for nonzero vectors?</p><details><summary>Show solution</summary><p>1. Every column is a multiple of $\mathbf u$.</p></details></div>
</div>
''', ['d1-18'])

add('d1-20', 'Advanced', r'''
<p>Most vectors get knocked off their line when a matrix acts on them. Eigenvectors are the special directions that only get stretched. They reveal the natural "axes" of a transformation, and they're behind vibration modes, quantum energy levels, PageRank, PCA, stability analysis and Markov chains.</p>

<h2>Core ideas</h2>
<h3>Definition</h3>
$$A\mathbf v=\lambda\mathbf v,\quad\mathbf v\ne\mathbf0$$
<p>$\mathbf v$ is an eigenvector, $\lambda$ its eigenvalue (the stretch factor; negative means flipped). Turn the test vector below until $A\mathbf v$ lines up with $\mathbf v$:</p>
<div class="viz" data-viz="eigen"></div>

<h3>Finding them</h3>
<p>$A\mathbf v=\lambda\mathbf v\iff(A-\lambda I)\mathbf v=\mathbf0$. A nonzero solution exists only if $A-\lambda I$ squashes space, i.e.</p>
$$\det(A-\lambda I)=0.$$
<p>This is the <b>characteristic polynomial</b>; its roots are the eigenvalues. For each $\lambda$, solve $(A-\lambda I)\mathbf v=\mathbf0$ for $\mathbf v$.</p>
<p>For $A=\begin{pmatrix}2&amp;1\\1&amp;2\end{pmatrix}$: $(2-\lambda)^2-1=0\Rightarrow\lambda=3,1$, with eigenvectors $(1,1)$ and $(1,-1)$.</p>
<p>Handy checks: sum of eigenvalues = trace (sum of the diagonal); product = determinant.</p>

<h3>Diagonalisation</h3>
<p>If $A$ has $n$ independent eigenvectors, put them in the columns of $P$ and the eigenvalues on a diagonal $D$:</p>
$$A=PDP^{-1}.$$
<p>Read right to left: change to the eigenvector coordinate system, scale each axis, change back. In its own coordinates, $A$ is just stretching. Then powers are trivial, $A^k=PD^kP^{-1}$, which is how you analyse repeated processes: population models, Markov chains, iterated maps. The long-run behaviour is dominated by the largest $|\lambda|$.</p>

<h3>Symmetric matrices: the spectral theorem</h3>
<p>If $A=A^T$, all eigenvalues are real and the eigenvectors can be chosen <b>orthonormal</b>: $A=Q\Lambda Q^T$. Physically: every symmetric system has perpendicular principal axes. Examples: principal stresses in a material, principal axes of inertia of a spinning body, normal modes of coupled springs, and principal components of a dataset (eigenvectors of the covariance matrix).</p>

<h3>Complex eigenvalues mean rotation</h3>
<p>A rotation matrix has no real eigenvectors (nothing stays on its line), and its eigenvalues are $e^{\pm i\theta}$. Complex eigenvalues in a dynamical system signal oscillation.</p>

<h3>Applications</h3>
<ul><li><b>Differential equations:</b> $\mathbf x'=A\mathbf x$ has solutions $e^{\lambda t}\mathbf v$. Eigenvalues with negative real parts mean the system is stable; positive means it blows up. This is the core of control theory.</li>
<li><b>Quantum mechanics:</b> measurable quantities are operators; the possible measurement results are their eigenvalues. Energy levels are eigenvalues of the Hamiltonian.</li>
<li><b>Google PageRank:</b> the ranking is the eigenvector with eigenvalue 1 of the web's link matrix.</li>
<li><b>Power iteration:</b> repeatedly multiply a random vector by $A$ and normalise; it converges to the dominant eigenvector.</li></ul>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Each year 10% of city dwellers move to the suburbs and 20% of suburbanites move to the city. What's the long-run split?</p>
<p>Transition matrix $M=\begin{pmatrix}0.9&amp;0.2\\0.1&amp;0.8\end{pmatrix}$ acting on (city, suburb). The steady state is the eigenvector with $\lambda=1$: $(M-I)\mathbf v=0\Rightarrow-0.1c+0.2s=0\Rightarrow c=2s$. So 2/3 city, 1/3 suburbs. The other eigenvalue is 0.7, so deviations shrink by 30% per year.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Eigenvalues and eigenvectors of $\begin{pmatrix}4&amp;1\\2&amp;3\end{pmatrix}$.</p><details><summary>Show solution</summary><p>$\lambda^2-7\lambda+10=0\Rightarrow\lambda=5,2$. For 5: $(1,1)$. For 2: $(1,-2)$.</p></details></div>
<div class="prob"><p>What are the eigenvalues of a triangular matrix?</p><details><summary>Show solution</summary><p>Its diagonal entries, since $\det(A-\lambda I)$ is the product of $(a_{ii}-\lambda)$.</p></details></div>
<div class="prob"><p>A projection matrix satisfies $P^2=P$. What eigenvalues can it have?</p><details><summary>Show solution</summary><p>$P\mathbf v=\lambda\mathbf v\Rightarrow P^2\mathbf v=\lambda^2\mathbf v=\lambda\mathbf v$, so $\lambda^2=\lambda$: 0 or 1. (Directions that are kept, and directions that are killed.)</p></details></div>
<div class="prob"><p>Using diagonalisation, compute $A^{10}$ for $A=\begin{pmatrix}2&amp;1\\1&amp;2\end{pmatrix}$.</p><details><summary>Show solution</summary><p>$A=Q\,\text{diag}(3,1)Q^T$ with $Q=\frac{1}{\sqrt2}\begin{pmatrix}1&amp;1\\1&amp;-1\end{pmatrix}$. $A^{10}=\frac12\begin{pmatrix}3^{10}+1&amp;3^{10}-1\\3^{10}-1&amp;3^{10}+1\end{pmatrix}=\begin{pmatrix}29525&amp;29524\\29524&amp;29525\end{pmatrix}$.</p></details></div>
<div class="prob"><p>The system $\mathbf x'=A\mathbf x$ has eigenvalues $-1\pm4i$. Describe its behaviour.</p><details><summary>Show solution</summary><p>Spiralling decay: oscillation at angular frequency 4, amplitude shrinking like $e^{-t}$. Stable.</p></details></div>
</div>
''', ['d1-19', 'd1-8'])

add('d1-21', 'Advanced', r'''
<p>This is the abstract framework behind everything in linear algebra. Once you see that functions, signals and quantum states are also "vectors", the same toolkit (bases, projections, orthogonality) solves problems in Fourier analysis, least-squares fitting, compression and quantum mechanics.</p>

<h2>Core ideas</h2>
<h3>Vector spaces</h3>
<p>A vector space is any set where you can add elements and scale them by numbers, with the usual rules. Examples beyond arrows: polynomials of degree ≤ 3; continuous functions on $[0,1]$; all $m\times n$ matrices; solutions of a linear differential equation. A <b>subspace</b> is a subset closed under addition and scaling (always containing $\mathbf0$): a line or plane through the origin.</p>
<p>The four fundamental subspaces of a matrix $A$: column space (all possible outputs $A\mathbf x$), null space (inputs sent to $\mathbf0$), row space, and left null space.</p>

<h3>Span, independence, basis, dimension</h3>
<ul><li>The <b>span</b> of vectors is all their linear combinations.</li>
<li>Vectors are <b>linearly independent</b> if none is a combination of the others (equivalently, $c_1\mathbf v_1+\dots+c_k\mathbf v_k=\mathbf0$ forces all $c_i=0$).</li>
<li>A <b>basis</b> is an independent spanning set: every vector is a unique combination of basis vectors. The coefficients are its <b>coordinates</b>.</li>
<li>The <b>dimension</b> is the number of basis vectors (always the same for a given space).</li></ul>
<p>The same vector has different coordinates in different bases. Choosing a good basis is the art: eigenvectors make a matrix diagonal; sines and cosines make differentiation simple; wavelets make images sparse (JPEG 2000).</p>

<h3>Inner products and orthogonality</h3>
<p>An inner product generalises the dot product. For functions on $[a,b]$:</p>
$$\langle f,g\rangle=\int_a^bf(x)g(x)\,dx.$$
<p>Vectors are orthogonal when $\langle\mathbf u,\mathbf v\rangle=0$. In an <b>orthonormal</b> basis, finding coordinates needs no equation solving, just inner products: $c_i=\langle\mathbf v,\mathbf q_i\rangle$. That's exactly how Fourier coefficients are computed, since $\sin(nx)$ and $\sin(mx)$ are orthogonal on $[0,2\pi]$ for $n\ne m$.</p>

<h3>Projection and least squares</h3>
<p>The closest point to $\mathbf b$ in a subspace is its orthogonal projection: the error $\mathbf b-\hat{\mathbf b}$ is perpendicular to the subspace. When $A\mathbf x=\mathbf b$ has no solution (more equations than unknowns, as with noisy data), find the $\hat{\mathbf x}$ that makes $A\hat{\mathbf x}$ closest to $\mathbf b$. Perpendicular error means $A^T(\mathbf b-A\hat{\mathbf x})=\mathbf0$:</p>
$$A^TA\hat{\mathbf x}=A^T\mathbf b\qquad\text{(the normal equations)}$$
<p>This is linear regression, derived from pure geometry.</p>

<h3>Gram–Schmidt and QR</h3>
<p>Turn any basis into an orthonormal one: take each vector, subtract its projections onto the ones already processed, normalise. Recording the steps gives $A=QR$ ($Q$ orthonormal, $R$ upper triangular), the numerically stable way to solve least squares.</p>

<h3>Change of basis</h3>
<p>If $P$ has the new basis vectors as columns, then coordinates convert as $\mathbf x_{\text{old}}=P\mathbf x_{\text{new}}$, and a transformation $A$ looks like $P^{-1}AP$ in the new basis. Same transformation, different description.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Fit a line $y=c+mx$ to $(0,1),(1,2),(2,2)$ by least squares.</p>
<p>$A=\begin{pmatrix}1&amp;0\\1&amp;1\\1&amp;2\end{pmatrix}$, $\mathbf b=(1,2,2)$. $A^TA=\begin{pmatrix}3&amp;3\\3&amp;5\end{pmatrix}$, $A^T\mathbf b=(5,6)$. Solve: $3c+3m=5$, $3c+5m=6\Rightarrow m=\frac12$, $c=\frac76$.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Are $(1,2,3),(4,5,6),(7,8,9)$ a basis of $\mathbb R^3$?</p><details><summary>Show solution</summary><p>No: $(7,8,9)=2(4,5,6)-(1,2,3)$. They span only a plane.</p></details></div>
<div class="prob"><p>What is the dimension of the space of polynomials of degree ≤ 4? Give a basis.</p><details><summary>Show solution</summary><p>5: $\{1,x,x^2,x^3,x^4\}$.</p></details></div>
<div class="prob"><p>Apply Gram–Schmidt to $(1,1,0),(1,0,1)$.</p><details><summary>Show solution</summary><p>$\mathbf q_1=\frac{1}{\sqrt2}(1,1,0)$. $\mathbf v_2-(\mathbf v_2\cdot\mathbf q_1)\mathbf q_1=(1,0,1)-\frac12(1,1,0)=(\frac12,-\frac12,1)$; normalise: $\mathbf q_2=\frac{1}{\sqrt6}(1,-1,2)$.</p></details></div>
<div class="prob"><p>Show $\sin x$ and $\cos x$ are orthogonal on $[0,2\pi]$.</p><details><summary>Show solution</summary><p>$\int_0^{2\pi}\sin x\cos x\,dx=\frac12\int_0^{2\pi}\sin2x\,dx=0$.</p></details></div>
<div class="prob"><p>Find the null space of $\begin{pmatrix}1&amp;2&amp;1\\2&amp;4&amp;2\end{pmatrix}$ and its dimension.</p><details><summary>Show solution</summary><p>One equation $x+2y+z=0$: null space spanned by $(-2,1,0)$ and $(-1,0,1)$; dimension 2. Rank 1, and 1 + 2 = 3 columns.</p></details></div>
</div>
''', ['d1-19'])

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
