L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-19', 'Core', r'''
<p>A robot arm has three joints. To find where the hand is, you rotate by the first joint's angle, then by the second's, then by the third's. Done naively, that is three matrix transformations applied to every point, every time the arm moves. Could you combine the three into a single matrix and apply that once? Yes, and the rule for combining them is matrix multiplication, which explains its odd-looking definition. Then come the natural follow-up questions about any transformation. Can it be undone? By how much does it stretch or squash space? Does it flatten some dimensions away completely? This lesson answers them with the inverse, the determinant and the rank: the tools for computing with matrices and for understanding what one does.</p>

<h2>Core ideas</h2>

<h3>1. Multiplying matrices means doing one transformation after another</h3>
<p>Apply $B$ to a vector, then apply $A$ to the result: $A(B\mathbf x)$. We want a single matrix, called $AB$, that does both at once. Recall from the previous lesson that a matrix's columns are where the basis vectors land. Where does the combined map send the first basis vector? $B$ sends it to $B$'s first column, $\mathbf b_1$; then $A$ sends that to $A\mathbf b_1$. So <b>the columns of $AB$ are $A$ applied to the columns of $B$</b>, and each entry is a row of $A$ dotted with a column of $B$.</p>
<p>In symbols:</p>
$$AB=\begin{pmatrix}A\mathbf b_1&amp;A\mathbf b_2&amp;\cdots\end{pmatrix}.$$
<p>Work out what that means entry by entry: the entry in row $i$, column $j$ of $AB$ is row $i$ of $A$ dotted with column $j$ of $B$, $(AB)_{ij}=\sum_kA_{ik}B_{kj}$.</p>
$$\begin{pmatrix}1&amp;2\\3&amp;4\end{pmatrix}\begin{pmatrix}5&amp;6\\7&amp;8\end{pmatrix}=\begin{pmatrix}1\cdot5+2\cdot7&amp;1\cdot6+2\cdot8\\3\cdot5+4\cdot7&amp;3\cdot6+4\cdot8\end{pmatrix}=\begin{pmatrix}19&amp;22\\43&amp;50\end{pmatrix}.$$
<p>Consequences of "multiplication is composition":</p>
<ul>
<li><b>Sizes must match.</b> An $(m\times n)$ times an $(n\times p)$ gives $m\times p$: $B$'s outputs ($n$ numbers) must be valid inputs for $A$.</li>
<li><b>Order matters.</b> $AB$ means "$B$ first, then $A$" (read right to left), and in general $AB\ne BA$. Rotating then shearing a square gives a different shape from shearing then rotating.</li>
<li><b>Grouping doesn't matter:</b> $(AB)C=A(BC)$, because both mean "do $C$, then $B$, then $A$".</li>
</ul>
<p>Multiplying two $n\times n$ matrices takes about $n^3$ multiply-adds. Much of modern computing, from graphics to training neural networks, is exactly this operation, and GPUs are built to do it extremely fast.</p>

<h3>2. The determinant: how much area changes</h3>
<p>A linear transformation turns the unit square into a parallelogram, spanned by the two columns. Because grid lines stay evenly spaced, <em>every</em> region's area is multiplied by the same factor as the unit square's. That factor is the <b>determinant</b>.</p>
<p><b>Deriving the 2×2 formula.</b> Take columns $(a,c)$ and $(b,d)$ with all entries positive. The parallelogram sits inside a rectangle of size $(a+b)\times(c+d)$. The rest of the rectangle is two triangles of area $\frac12ac$, two of area $\frac12bd$, and two rectangles of area $bc$. Subtract:</p>
$$(a+b)(c+d)-ac-bd-2bc=ad-bc.$$
$$\det\begin{pmatrix}a&amp;b\\c&amp;d\end{pmatrix}=ad-bc.$$
<p>The determinant can be negative. That means the transformation flips orientation, like a mirror: an anticlockwise loop becomes clockwise. In 3D, the determinant is the factor by which volumes change.</p>
<p>Two facts follow from the meaning. First, $\det(AB)=\det A\cdot\det B$: if $B$ triples areas and $A$ doubles them, doing both multiplies by 6. Second, <b>$\det A=0$ exactly when $A$ squashes space flat</b> (a plane onto a line, or onto a point). Then distinct points land on top of each other, and there is no way to undo it.</p>
<p>For bigger matrices, row-reduce to triangular form; the determinant of a triangular matrix is the product of its diagonal entries (adding a multiple of one row to another doesn't change it; swapping two rows flips its sign).</p>

<h3>3. The inverse: undoing a transformation</h3>
<p>The <b>identity</b> matrix $I$ (1s on the diagonal, 0s elsewhere) does nothing: $I\mathbf x=\mathbf x$. The <b>inverse</b> $A^{-1}$ undoes $A$: $A^{-1}A=AA^{-1}=I$. By section 2 it exists exactly when $\det A\ne0$. For 2×2:</p>
$$\begin{pmatrix}a&amp;b\\c&amp;d\end{pmatrix}^{-1}=\frac1{ad-bc}\begin{pmatrix}d&amp;-b\\-c&amp;a\end{pmatrix}.$$
<p>Check by multiplying: $\begin{pmatrix}a&amp;b\\c&amp;d\end{pmatrix}\begin{pmatrix}d&amp;-b\\-c&amp;a\end{pmatrix}=\begin{pmatrix}ad-bc&amp;0\\0&amp;ad-bc\end{pmatrix}$, and dividing by $ad-bc$ leaves $I$. The division by the determinant is no accident: if $A$ multiplies areas by $\det A$, its inverse must divide them by it, and when $\det A=0$ there is nothing to divide by.</p>
<p>To undo a composition, undo the steps in reverse order: $(AB)^{-1}=B^{-1}A^{-1}$ (socks and shoes again). For large matrices you can find $A^{-1}$ by row-reducing $[A\,|\,I]$ to $[I\,|\,A^{-1}]$. But in practice you rarely compute an inverse at all: to solve $A\mathbf x=\mathbf b$, elimination (LU factorisation) is about three times faster and loses less accuracy to rounding.</p>

<h3>4. Rank: how many dimensions survive</h3>
<p>Consider $A=\begin{pmatrix}1&amp;2\\2&amp;4\end{pmatrix}$. Its second column is twice its first. Every output $x(1,2)+y(2,4)=(x+2y)(1,2)$ lies on one line: the whole plane is flattened onto a line. The <b>rank</b> of a matrix is the dimension of its output space: here 1. Equivalently, it is the number of <b>linearly independent</b> columns, columns that are not combinations of the others.</p>
<p>The flattened dimensions don't vanish into nowhere: they are sent to zero. Here every multiple of $(2,-1)$ goes to $(0,0)$. The set of inputs sent to zero is the <b>null space</b>. Dimensions are accounted for exactly: <b>rank + dimension of null space = number of columns</b> (the rank–nullity theorem). Every input direction either survives into the output or is crushed to zero.</p>

<h3>5. One idea, many faces</h3>
<p>For a square $n\times n$ matrix, all of the following say the same thing: the transformation loses nothing.</p>
<ul>
<li>$A$ is invertible.</li>
<li>$\det A\ne0$.</li>
<li>$\text{rank}\,A=n$; the columns are independent.</li>
<li>$A\mathbf x=\mathbf0$ only for $\mathbf x=\mathbf0$ (the null space is just the origin).</li>
<li>$A\mathbf x=\mathbf b$ has exactly one solution for every $\mathbf b$.</li>
</ul>
<p>If any one fails, all fail. This "invertible matrix theorem" lets you check whichever condition is easiest.</p>

<h3>6. Low rank in real data</h3>
<p>Low rank is not just a degenerate case; it is one of the most useful ideas in data science. A table of 1000 users' ratings of 1000 films has a million entries, but people's tastes depend on a few hidden factors (likes action, likes comedy, ...). So the matrix is close to rank 20 or so, and can be stored and predicted from far fewer numbers. Image compression, recommendation systems and "LoRA" fine-tuning of large language models (which updates a weight matrix by adding a low-rank matrix) all exploit this.</p>

<h3>7. Special matrices</h3>
<ul>
<li><b>Diagonal:</b> scales each axis separately. Easy to multiply, invert and raise to powers.</li>
<li><b>Triangular:</b> zero above (or below) the diagonal. Systems solve by back-substitution.</li>
<li><b>Symmetric</b>, $A=A^T$ (the transpose $A^T$ swaps rows and columns): covariance matrices, stiffness matrices, Hessians. They have especially nice eigenvectors (next lesson).</li>
<li><b>Orthogonal</b>, $Q^TQ=I$: the columns are perpendicular unit vectors. Such matrices preserve lengths and angles (rotations and reflections), and their inverse is just $Q^T$, free to compute.</li>
</ul>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: order matters</b><p>Let $R=\begin{pmatrix}0&amp;-1\\1&amp;0\end{pmatrix}$ (rotate $90^\circ$) and $S=\begin{pmatrix}2&amp;0\\0&amp;1\end{pmatrix}$ (stretch horizontally). Compare $RS$ and $SR$ on the point $(1,0)$.</p>
<p>$RS$: stretch first, $(1,0)\to(2,0)$, then rotate, $\to(0,2)$. $SR$: rotate first, $(1,0)\to(0,1)$, then stretch (which only affects $x$), $\to(0,1)$. Different results. As matrices, $RS=\begin{pmatrix}0&amp;-1\\2&amp;0\end{pmatrix}$ and $SR=\begin{pmatrix}0&amp;-2\\1&amp;0\end{pmatrix}$. Both have determinant 2: the area scaling is the same either way, since $\det R\cdot\det S=1\cdot2$.</p></div>

<div class="ex"><b>Example 2: is it invertible?</b><p>Is $A=\begin{pmatrix}1&amp;2&amp;3\\4&amp;5&amp;6\\7&amp;8&amp;9\end{pmatrix}$ invertible?</p>
<p>Row reduce: $R_2-4R_1=(0,-3,-6)$ and $R_3-7R_1=(0,-6,-12)$, which is twice the new $R_2$. Subtracting gives a zero row. So the rank is 2, $\det A=0$, and $A$ is not invertible: it flattens 3D space onto a plane. Indeed column 3 = 2 × column 2 − column 1, so the columns are dependent.</p></div>

<div class="ex"><b>Example 3: solving with an inverse</b><p>Solve $4x+7y=1$, $2x+6y=3$.</p>
<p>$A=\begin{pmatrix}4&amp;7\\2&amp;6\end{pmatrix}$, $\det A=24-14=10$, $A^{-1}=\frac1{10}\begin{pmatrix}6&amp;-7\\-2&amp;4\end{pmatrix}$. So $\mathbf x=A^{-1}\begin{pmatrix}1\\3\end{pmatrix}=\frac1{10}\begin{pmatrix}6-21\\-2+12\end{pmatrix}=\begin{pmatrix}-1.5\\1\end{pmatrix}$. Check: $4(-1.5)+7(1)=1$ ✓, $2(-1.5)+6(1)=3$ ✓.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Assuming $AB=BA$.</b> Matrix multiplication is not commutative; keep track of order.</p>
<p><b>Multiplying entry by entry.</b> That is a different operation (the Hadamard product, <code>A * B</code> in NumPy); matrix multiplication is <code>A @ B</code>.</p>
<p><b>$(AB)^{-1}=A^{-1}B^{-1}$.</b> Wrong order: it is $B^{-1}A^{-1}$.</p>
<p><b>$\det(2A)=2\det A$.</b> For $n\times n$, scaling every entry by 2 scales each of $n$ dimensions: $\det(2A)=2^n\det A$.</p>
<p><b>Inverting to solve.</b> Use <code>np.linalg.solve(A, b)</code>, not <code>np.linalg.inv(A) @ b</code>.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Explain why the columns of $AB$ are $A$ times the columns of $B$.</li>
<li>Derive $ad-bc$ as the area of a parallelogram.</li>
<li>Why does $\det A=0$ mean $A$ cannot be undone?</li>
<li>State rank–nullity in words, and check it on $\begin{pmatrix}1&amp;2\\2&amp;4\end{pmatrix}$.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Compute $AB$ and $BA$ for $A=\begin{pmatrix}1&amp;2\\0&amp;1\end{pmatrix}$, $B=\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}$.</p><details><summary>Show solution</summary><p>$AB=\begin{pmatrix}2&amp;1\\1&amp;0\end{pmatrix}$, $BA=\begin{pmatrix}0&amp;1\\1&amp;2\end{pmatrix}$. Different.</p></details></div>
<div class="prob"><p>Invert $\begin{pmatrix}4&amp;7\\2&amp;6\end{pmatrix}$.</p><details><summary>Show solution</summary><p>$\det=10$: $\frac1{10}\begin{pmatrix}6&amp;-7\\-2&amp;4\end{pmatrix}$.</p></details></div>
<div class="prob"><p>Find $\det\begin{pmatrix}2&amp;0&amp;1\\1&amp;3&amp;2\\1&amp;1&amp;1\end{pmatrix}$. What does the answer tell you?</p><details><summary>Show solution</summary><p>Expand along row 1: $2(3\cdot1-2\cdot1)-0+1(1\cdot1-3\cdot1)=2-2=0$. The matrix is singular: it flattens space, so it has no inverse.</p></details></div>
<div class="prob"><p>If $A$ is 4×4 with $\det A=3$, find $\det(2A)$, $\det(A^{-1})$ and $\det(A^2)$.</p><details><summary>Show solution</summary><p>$2^4\cdot3=48$; $\frac13$; $3^2=9$.</p></details></div>
<div class="prob"><p>What is the rank of $\mathbf u\mathbf v^T$ for nonzero vectors $\mathbf u,\mathbf v\in\mathbb R^3$? What is the dimension of its null space?</p><details><summary>Show solution</summary><p>Every column is a multiple of $\mathbf u$, so rank 1. Rank–nullity: null space has dimension $3-1=2$ (all vectors perpendicular to $\mathbf v$).</p></details></div>
<div class="prob"><p>A transformation rotates by $30^\circ$ and then doubles all lengths. What is its determinant? What does that mean for the area of a 3 cm² shape?</p><details><summary>Show solution</summary><p>Rotation has determinant 1, doubling has $2^2=4$, so the product is 4. The shape's area becomes 12 cm².</p></details></div>
<div class="prob"><p>Show that an orthogonal matrix preserves lengths.</p><details><summary>Show solution</summary><p>$|Q\mathbf x|^2=(Q\mathbf x)^T(Q\mathbf x)=\mathbf x^TQ^TQ\mathbf x=\mathbf x^T\mathbf x=|\mathbf x|^2$.</p></details></div>
<div class="prob"><p>For which $k$ is $\begin{pmatrix}1&amp;k\\k&amp;4\end{pmatrix}$ not invertible? What is its rank then?</p><details><summary>Show solution</summary><p>$\det=4-k^2=0$, so $k=\pm2$. Then the second column is $\pm2$ times the first: rank 1.</p></details></div>
</div>
''', ['d1-18'])
