L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-20', 'Advanced', r'''
<p>Write down the Fibonacci numbers, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, ..., each the sum of the two before, and divide each by the one before it: 1, 2, 1.5, 1.667, 1.6, 1.625, 1.615, 1.619, 1.6176, ... The ratios settle on $1.6180\ldots$, the golden ratio. Why that number, and why do they settle at all? Here is another version of the same puzzle. Each year 10% of a city's residents move to the suburbs and 20% of suburbanites move to the city. Start with any split you like, and after a few decades the population always ends up two-thirds in the city. In both cases one rule is applied over and over, and the result is drawn towards one special direction. Those special directions are <b>eigenvectors</b>, and the numbers that go with them are <b>eigenvalues</b>. They reveal the natural axes of a transformation, and they are behind vibration modes, quantum energy levels, Google's PageRank, principal component analysis and the stability of every control system.</p>

<h2>Core ideas</h2>

<h3>1. Directions that don't turn</h3>
<p>Apply a matrix to a typical vector and it gets knocked off its line: both its length and its direction change. But for most matrices there are a few special directions where the output lies along the same line as the input, just stretched or shrunk:</p>
$$A\mathbf v=\lambda\mathbf v,\qquad\mathbf v\ne\mathbf0.$$
<p>$\mathbf v$ is an <b>eigenvector</b> and the number $\lambda$ (lambda) its <b>eigenvalue</b>: the stretch factor. $\lambda=2$ doubles it, $\lambda=0.5$ halves it, $\lambda=-1$ flips it round, $\lambda=0$ crushes it to zero. ("Eigen" is German for "own": the matrix's own directions.) Rotate the test vector until $A\mathbf v$ lines up with $\mathbf v$:</p>
<div class="viz" data-viz="eigen"></div>
<p>Take $A=\begin{pmatrix}2&amp;1\\1&amp;2\end{pmatrix}$. Try $(1,1)$: $A(1,1)=(3,3)=3(1,1)$. An eigenvector with $\lambda=3$. Try $(1,-1)$: $A(1,-1)=(1,-1)$. An eigenvector with $\lambda=1$. Try $(1,0)$: $A(1,0)=(2,1)$, which is not along $(1,0)$, so it is not an eigenvector.</p>

<h3>2. Finding them</h3>
<p>Rewrite $A\mathbf v=\lambda\mathbf v$ as $(A-\lambda I)\mathbf v=\mathbf0$. We want a <em>nonzero</em> $\mathbf v$ sent to zero by the matrix $A-\lambda I$. From the previous lesson, that happens exactly when $A-\lambda I$ flattens space, i.e. when its determinant is zero:</p>
$$\det(A-\lambda I)=0.$$
<p>This is the <b>characteristic equation</b>, a polynomial equation in $\lambda$ whose roots are the eigenvalues. For each eigenvalue, solve $(A-\lambda I)\mathbf v=\mathbf0$ to get its eigenvectors.</p>
<p>For $A=\begin{pmatrix}2&amp;1\\1&amp;2\end{pmatrix}$: $\det\begin{pmatrix}2-\lambda&amp;1\\1&amp;2-\lambda\end{pmatrix}=(2-\lambda)^2-1=0$, so $2-\lambda=\pm1$ and $\lambda=3$ or $1$. For $\lambda=3$: $\begin{pmatrix}-1&amp;1\\1&amp;-1\end{pmatrix}\mathbf v=\mathbf0$ gives $v_1=v_2$, so $\mathbf v=(1,1)$, as found by guessing. Any multiple of an eigenvector is also one, so we quote just a direction.</p>
<p><b>Two checks.</b> For a 2×2 matrix the characteristic polynomial is $\lambda^2-(\text{trace})\lambda+\det$, where the trace is the sum of the diagonal. So the eigenvalues add up to the trace and multiply to the determinant. Here: $3+1=4=2+2$ ✓ and $3\times1=3=4-1$ ✓. (Both facts hold for any size.) For a triangular matrix, the eigenvalues are simply the diagonal entries.</p>

<h3>3. In its own coordinates, a matrix just stretches</h3>
<p>Suppose an $n\times n$ matrix has $n$ independent eigenvectors. Use them as a coordinate system. In those coordinates the matrix does nothing but stretch each axis by its eigenvalue: no rotation, no shear. Write the eigenvectors as the columns of $P$ and the eigenvalues on the diagonal of $D$. Then</p>
$$A=PDP^{-1}.$$
<p>Read it right to left: convert to eigen-coordinates ($P^{-1}$), stretch each axis ($D$), convert back ($P$). This is <b>diagonalisation</b>, and it makes repeated application easy, because the middle conversions cancel:</p>
$$A^k=PDP^{-1}PDP^{-1}\cdots PDP^{-1}=PD^kP^{-1},$$
<p>and $D^k$ just raises each diagonal entry to the power $k$.</p>

<h3>4. Why repeated application settles: the dominant eigenvalue</h3>
<p>Now the opening puzzles. Write any starting vector as a mix of eigenvectors, $\mathbf x_0=c_1\mathbf v_1+c_2\mathbf v_2$. Each application of $A$ multiplies each part by its own eigenvalue:</p>
$$A^k\mathbf x_0=c_1\lambda_1^k\mathbf v_1+c_2\lambda_2^k\mathbf v_2.$$
<p>If $|\lambda_1|&gt;|\lambda_2|$, the first term grows faster (or shrinks slower) than the second, so after many steps the vector points along $\mathbf v_1$, whatever you started with (as long as $c_1\ne0$). The largest eigenvalue <b>dominates</b>, and the ratio $\frac{|\lambda_2|}{|\lambda_1|}$ says how fast the other directions fade.</p>
<p><b>Fibonacci.</b> The step "new pair = (sum, old first)" is $\begin{pmatrix}F_{n+1}\\F_n\end{pmatrix}=\begin{pmatrix}1&amp;1\\1&amp;0\end{pmatrix}\begin{pmatrix}F_n\\F_{n-1}\end{pmatrix}$. The characteristic equation is $\lambda^2-\lambda-1=0$, so $\lambda=\frac{1\pm\sqrt5}2$: $1.618$ and $-0.618$. The dominant eigenvector is $(1.618,1)$. So the pair $(F_{n+1},F_n)$ swings round to that direction, and $\frac{F_{n+1}}{F_n}\to1.618$, the golden ratio. The other part shrinks by a factor of 0.618 each step, alternating in sign, which is why the ratios overshoot and undershoot as they converge.</p>
<p>This is also how large eigenvector problems are solved in practice: <b>power iteration</b> repeatedly multiplies a random vector by $A$ and rescales it, and it converges to the dominant eigenvector. Google's original PageRank is the dominant eigenvector (eigenvalue 1) of a matrix describing a random surfer clicking links, found exactly this way on a matrix with billions of rows.</p>

<h3>5. Symmetric matrices: perpendicular axes</h3>
<p>If $A$ is symmetric ($A=A^T$), something especially nice happens: all eigenvalues are real, and eigenvectors for different eigenvalues are <b>perpendicular</b>. (Notice $(1,1)$ and $(1,-1)$ above.) So the eigenvectors can be chosen as an orthonormal basis $Q$, and $A=Q\Lambda Q^T$: the <b>spectral theorem</b>. A symmetric matrix is a pure stretch along perpendicular axes.</p>
<p>Symmetric matrices are everywhere in science, so this is everywhere too. The principal axes of a spinning body, the principal stresses in a loaded beam, the normal modes of coupled oscillators (each mode vibrating at its own frequency), and the principal components of a dataset (the eigenvectors of its covariance matrix, used in PCA) are all eigenvectors of a symmetric matrix.</p>

<h3>6. Complex eigenvalues mean rotation</h3>
<p>A rotation by $90^\circ$, $\begin{pmatrix}0&amp;-1\\1&amp;0\end{pmatrix}$, turns every vector, so no real direction stays on its line. Its characteristic equation is $\lambda^2+1=0$: $\lambda=\pm i$. In general a rotation by $\theta$ has eigenvalues $e^{\pm i\theta}$. So when a real matrix has complex eigenvalues $re^{\pm i\theta}$, it is rotating (by $\theta$ per step) and scaling (by $r$). In a dynamical system, complex eigenvalues signal oscillation.</p>

<h3>7. Eigenvalues decide stability</h3>
<p>Many systems evolve by $\frac{d\mathbf x}{dt}=A\mathbf x$: coupled populations, circuits, a linearised aircraft. If $\mathbf v$ is an eigenvector, then $\mathbf x(t)=e^{\lambda t}\mathbf v$ is a solution (its derivative is $\lambda e^{\lambda t}\mathbf v=Ae^{\lambda t}\mathbf v$). Every solution is a mix of these. So:</p>
<ul>
<li>all eigenvalues with <b>negative real part</b>: every solution decays to zero, the system is <b>stable</b>;</li>
<li>any eigenvalue with <b>positive real part</b>: some solutions grow without bound, <b>unstable</b>;</li>
<li>an imaginary part makes the solutions oscillate as they grow or decay.</li>
</ul>
<p>This is the core calculation of control engineering. In quantum mechanics, too, eigenvalues are physical: the possible results of a measurement are the eigenvalues of an operator, and the energy levels of an atom are the eigenvalues of its Hamiltonian.</p>

<h3>8. When it fails</h3>
<p>Not every matrix can be diagonalised. The shear $\begin{pmatrix}1&amp;1\\0&amp;1\end{pmatrix}$ has the single eigenvalue 1 (repeated), but only one eigenvector direction, $(1,0)$: a shear tilts everything except the horizontal. There aren't enough eigenvectors to make a basis. Such "defective" matrices are rare in practice, and the Jordan form or the singular value decomposition handles them.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: where the population settles</b><p>Each year 10% of city dwellers move to the suburbs and 20% of suburbanites move to the city. What is the long-run split, and how fast is it reached?</p>
<p>The vector (city, suburbs) is multiplied each year by $M=\begin{pmatrix}0.9&amp;0.2\\0.1&amp;0.8\end{pmatrix}$ (columns: where city and suburb residents go). Eigenvalues: trace $1.7$, determinant $0.72-0.02=0.7$, so $\lambda^2-1.7\lambda+0.7=0$, giving $\lambda=1$ and $0.7$.</p>
<p>For $\lambda=1$: $(M-I)\mathbf v=\mathbf0$ gives $-0.1c+0.2s=0$, so $c=2s$: two-thirds city, one-third suburbs. That component never changes, so it is the steady state. The other component shrinks by a factor 0.7 per year, so any initial imbalance falls by 30% a year: after 10 years only $0.7^{10}\approx3\%$ of it remains.</p></div>

<div class="ex"><b>Example 2: a matrix power, the easy way</b><p>Compute $A^{10}$ for $A=\begin{pmatrix}2&amp;1\\1&amp;2\end{pmatrix}$.</p>
<p>Eigenvalues 3 and 1, with orthonormal eigenvectors $\frac1{\sqrt2}(1,1)$ and $\frac1{\sqrt2}(1,-1)$. So $A=QDQ^T$ with $Q=\frac1{\sqrt2}\begin{pmatrix}1&amp;1\\1&amp;-1\end{pmatrix}$, $D=\text{diag}(3,1)$, and $A^{10}=Q\,\text{diag}(3^{10},1)\,Q^T$:</p>
$$A^{10}=\frac12\begin{pmatrix}3^{10}+1&amp;3^{10}-1\\3^{10}-1&amp;3^{10}+1\end{pmatrix}=\begin{pmatrix}29525&amp;29524\\29524&amp;29525\end{pmatrix}.$$
<p>Nine matrix multiplications replaced by two powers of numbers.</p></div>

<div class="ex"><b>Example 3: reading stability</b><p>A system $\mathbf x'=A\mathbf x$ has $A=\begin{pmatrix}-1&amp;4\\-4&amp;-1\end{pmatrix}$. Describe its behaviour.</p>
<p>$\det(A-\lambda I)=(-1-\lambda)^2+16=0$, so $-1-\lambda=\pm4i$ and $\lambda=-1\pm4i$. Real part $-1$: amplitudes decay like $e^{-t}$. Imaginary part 4: oscillation at angular frequency 4 rad/s. The state spirals into the origin. Stable.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Allowing $\mathbf v=\mathbf0$.</b> The zero vector satisfies $A\mathbf0=\lambda\mathbf0$ for every $\lambda$; it is excluded by definition.</p>
<p><b>Expecting a unique eigenvector.</b> Any nonzero multiple works. Software usually returns unit-length ones, sometimes with flipped signs.</p>
<p><b>Assuming eigenvalues are real.</b> Real matrices can have complex eigenvalues (rotations).</p>
<p><b>Assuming every matrix is diagonalisable.</b> Shears are not.</p>
<p><b>Eigenvalues of $A+B$.</b> In general they are not the sums of the eigenvalues of $A$ and $B$.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does $\det(A-\lambda I)=0$ find the eigenvalues?</li>
<li>Explain, using $c_1\lambda_1^k\mathbf v_1+c_2\lambda_2^k\mathbf v_2$, why repeated multiplication settles onto one direction.</li>
<li>Why does the Fibonacci ratio approach $\frac{1+\sqrt5}2$?</li>
<li>What do the real and imaginary parts of an eigenvalue tell you about $\mathbf x'=A\mathbf x$?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find the eigenvalues and eigenvectors of $\begin{pmatrix}4&amp;1\\2&amp;3\end{pmatrix}$.</p><details><summary>Show solution</summary><p>$\lambda^2-7\lambda+10=0$, so $\lambda=5,2$. For 5: $-v_1+v_2=0$, $\mathbf v=(1,1)$. For 2: $2v_1+v_2=0$, $\mathbf v=(1,-2)$.</p></details></div>
<div class="prob"><p>What are the eigenvalues of a triangular matrix? Why?</p><details><summary>Show solution</summary><p>Its diagonal entries. $A-\lambda I$ is still triangular, so its determinant is the product of $(a_{ii}-\lambda)$, which is zero exactly when $\lambda$ equals a diagonal entry.</p></details></div>
<div class="prob"><p>A projection matrix satisfies $P^2=P$. What eigenvalues can it have?</p><details><summary>Show solution</summary><p>$P\mathbf v=\lambda\mathbf v$ gives $P^2\mathbf v=\lambda^2\mathbf v$, which must equal $P\mathbf v=\lambda\mathbf v$. So $\lambda^2=\lambda$: 0 or 1 (directions killed and directions kept).</p></details></div>
<div class="prob"><p>Using diagonalisation, compute $A^{10}$ for $A=\begin{pmatrix}2&amp;1\\1&amp;2\end{pmatrix}$.</p><details><summary>Show solution</summary><p>$\frac12\begin{pmatrix}3^{10}+1&amp;3^{10}-1\\3^{10}-1&amp;3^{10}+1\end{pmatrix}=\begin{pmatrix}29525&amp;29524\\29524&amp;29525\end{pmatrix}$.</p></details></div>
<div class="prob"><p>The system $\mathbf x'=A\mathbf x$ has eigenvalues $-1\pm4i$. Describe its behaviour.</p><details><summary>Show solution</summary><p>Spiralling decay: oscillation at angular frequency 4, amplitude shrinking like $e^{-t}$. Stable.</p></details></div>
<div class="prob"><p>Find the eigenvalues of $\begin{pmatrix}0&amp;1\\-2&amp;-3\end{pmatrix}$ and say whether $\mathbf x'=A\mathbf x$ is stable.</p><details><summary>Show solution</summary><p>Trace $-3$, determinant $2$: $\lambda^2+3\lambda+2=0$, $\lambda=-1,-2$. Both negative: stable, decaying without oscillation.</p></details></div>
<div class="prob"><p>Show that if $A\mathbf v=\lambda\mathbf v$ and $A$ is invertible, then $A^{-1}\mathbf v=\frac1\lambda\mathbf v$.</p><details><summary>Show solution</summary><p>Apply $A^{-1}$ to both sides: $\mathbf v=\lambda A^{-1}\mathbf v$. Since $A$ is invertible, $\lambda\ne0$, so divide: $A^{-1}\mathbf v=\frac1\lambda\mathbf v$. Same eigenvectors, reciprocal eigenvalues.</p></details></div>
<div class="prob"><p>In the city–suburb example, start with everyone in the city: $(1,0)$. What is the split after 1 year, and after many years?</p><details><summary>Show solution</summary><p>After 1 year $M(1,0)=(0.9,0.1)$. Long run: $(\frac23,\frac13)$, the $\lambda=1$ eigenvector scaled to sum to 1. The gap from steady state, $(1-\frac23)=\frac13$, shrinks by 0.7 a year: after 1 year the city share is $\frac23+\frac13(0.7)=0.9$ ✓.</p></details></div>
</div>
''', ['d1-19', 'd1-8'])
