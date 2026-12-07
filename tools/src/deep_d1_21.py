L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-21', 'Advanced', r'''
<p>You measure three points, $(0,1)$, $(1,2)$ and $(2,2)$, and want the straight line that fits them best. No line passes through all three, so "solve the equations" fails. Which line is <em>best</em>, and how do you find it without trial and error? The answer turns out to be pure geometry: the best fit is a perpendicular projection, the same as dropping a shadow onto a floor, but in a space where each axis is one of your data points. To see this you need to look at linear algebra more abstractly. Functions, sound signals, polynomials and quantum states can all be treated as "vectors", and then the same three ideas (bases, lengths and angles, projection) solve problems in curve fitting, Fourier analysis, compression and quantum mechanics. This lesson builds that framework.</p>

<h2>Core ideas</h2>

<h3>1. Vector spaces: anything you can add and scale</h3>
<p>What made arrows useful was just two operations, adding and scaling, obeying the usual rules (order of addition doesn't matter, scaling distributes over addition, there is a zero, and so on). A <b>vector space</b> is any collection of objects with those two operations.</p>
<p>Many things qualify:</p>
<ul>
<li>lists of $n$ numbers, $\mathbb R^n$ (the familiar case);</li>
<li>polynomials of degree at most 3: adding two gives another, and so does scaling;</li>
<li>continuous functions on $[0,1]$, or sound signals, or images of a fixed size;</li>
<li>the solutions of a linear differential equation such as $y''+y=0$ (if $y_1$ and $y_2$ solve it, so does $ay_1+by_2$).</li>
</ul>
<p>A <b>subspace</b> is a part of a vector space that is itself closed under adding and scaling, so it always contains the zero vector. In 3D: a line or plane through the origin. A plane <em>not</em> through the origin is not a subspace (adding two of its points takes you off it).</p>

<h3>2. Span and independence</h3>
<p>The <b>span</b> of some vectors is the set of all their linear combinations: everything you can reach using them. Two non-parallel arrows in 3D span a plane; add a third arrow out of that plane and they span all of space.</p>
<p>Vectors are <b>linearly independent</b> if none of them is a combination of the others. Equivalently, the only way to combine them to get zero is with all coefficients zero: $c_1\mathbf v_1+\cdots+c_k\mathbf v_k=\mathbf0$ forces every $c_i=0$. A dependent vector is redundant: it adds nothing to the span. Example: $(1,2,3)$, $(4,5,6)$, $(7,8,9)$ are dependent, because $(7,8,9)=2(4,5,6)-(1,2,3)$. Together they span only a plane. To test independence, put the vectors in the columns of a matrix and row-reduce: they are independent if the rank equals their number.</p>

<h3>3. Basis and dimension</h3>
<p>A <b>basis</b> is an independent set that spans the whole space: enough vectors to reach everything, with none to spare. Its key property: every vector can be written as a combination of the basis vectors in <b>exactly one way</b>. (If there were two ways, subtracting them would give a combination equal to zero with some nonzero coefficient, contradicting independence.) Those unique coefficients are the vector's <b>coordinates</b> in that basis.</p>
<p>Every basis of a given space has the same number of vectors, called the <b>dimension</b>. $\mathbb R^3$ has dimension 3. Polynomials of degree $\le3$ have basis $\{1,x,x^2,x^3\}$, so dimension 4: the polynomial $5-2x+x^3$ has coordinates $(5,-2,0,1)$. The solutions of $y''+y=0$ form a 2-dimensional space with basis $\{\cos t,\sin t\}$: every solution is $a\cos t+b\sin t$.</p>

<h3>4. The art of choosing a basis</h3>
<p>The same vector has different coordinates in different bases, and a good choice can make a hard problem easy. In a basis of eigenvectors, a matrix becomes a simple stretch (previous lesson). In the basis of sines and cosines, differentiation becomes multiplication by a number, which is why Fourier analysis solves differential equations. In a wavelet basis, typical photographs have mostly near-zero coordinates, which is why they compress well. If $P$ has the new basis vectors as columns, coordinates convert by $\mathbf x_{\text{old}}=P\mathbf x_{\text{new}}$, and a matrix $A$ looks like $P^{-1}AP$ in the new basis: the same transformation, described differently.</p>

<h3>5. Inner products: length and angle for any vector</h3>
<p>The dot product gave arrows lengths and angles. An <b>inner product</b> $\langle\mathbf u,\mathbf v\rangle$ does the same in any vector space. For functions on $[a,b]$, the natural one replaces the sum over entries with an integral over points:</p>
$$\langle f,g\rangle=\int_a^bf(x)\,g(x)\,dx.$$
<p>Now functions have lengths ($\|f\|=\sqrt{\langle f,f\rangle}$) and can be <b>orthogonal</b> (inner product zero). For example, on $[0,2\pi]$, $\langle\sin x,\cos x\rangle=\int_0^{2\pi}\sin x\cos x\,dx=\frac12\int_0^{2\pi}\sin2x\,dx=0$.</p>
<p><b>Why orthonormal bases are wonderful.</b> Suppose $\mathbf q_1,\dots,\mathbf q_n$ are mutually orthogonal unit vectors and $\mathbf v=c_1\mathbf q_1+\cdots+c_n\mathbf q_n$. Take the inner product of both sides with $\mathbf q_i$: every term vanishes except $c_i\langle\mathbf q_i,\mathbf q_i\rangle=c_i$. So</p>
$$c_i=\langle\mathbf v,\mathbf q_i\rangle.$$
<p>No equations to solve: each coordinate is a single inner product. This is exactly how Fourier coefficients are computed: the functions $\sin nx$ and $\cos nx$ are mutually orthogonal, so the amount of each frequency in a signal is its inner product with that sine or cosine.</p>

<h3>6. Projection: the closest point</h3>
<p>Given a subspace $W$ (say a plane through the origin) and a vector $\mathbf b$ outside it, which point $\hat{\mathbf b}$ in $W$ is closest to $\mathbf b$? The one where the error $\mathbf b-\hat{\mathbf b}$ is <b>perpendicular</b> to $W$. <b>Why:</b> take any other point $\mathbf w$ in $W$. The vector from $\mathbf b$ to $\mathbf w$ is $(\mathbf b-\hat{\mathbf b})+(\hat{\mathbf b}-\mathbf w)$, where the first part is perpendicular to $W$ and the second lies in $W$. By Pythagoras, $\|\mathbf b-\mathbf w\|^2=\|\mathbf b-\hat{\mathbf b}\|^2+\|\hat{\mathbf b}-\mathbf w\|^2$, which is larger unless $\mathbf w=\hat{\mathbf b}$. The perpendicular drop is the shortest path, just as in the coordinate geometry lesson.</p>

<h3>7. Least squares: fitting by projection</h3>
<p>Back to the puzzle. We want $y=c+mx$ through $(0,1)$, $(1,2)$, $(2,2)$. Each point gives an equation $c+mx_i=y_i$:</p>
$$\underbrace{\begin{pmatrix}1&amp;0\\1&amp;1\\1&amp;2\end{pmatrix}}_{A}\begin{pmatrix}c\\m\end{pmatrix}=\underbrace{\begin{pmatrix}1\\2\\2\end{pmatrix}}_{\mathbf b}.$$
<p>Three equations, two unknowns: no exact solution. In the column picture, $A\mathbf x$ ranges over a plane (the column space of $A$) inside 3D, and $\mathbf b$ is not on it. The best we can do is the point $A\hat{\mathbf x}$ on that plane closest to $\mathbf b$, which minimises $\|\mathbf b-A\mathbf x\|^2$, the sum of squared errors. By section 6 the error must be perpendicular to the plane, i.e. to every column of $A$. "Dot product with every column is zero" is $A^T(\mathbf b-A\hat{\mathbf x})=\mathbf0$, which rearranges to the <b>normal equations</b>:</p>
$$A^TA\,\hat{\mathbf x}=A^T\mathbf b.$$
<p>That is linear regression, derived entirely from geometry. It is the method behind fitting calibration curves, trend lines, and the linear models at the base of statistics and machine learning.</p>

<h3>8. Gram–Schmidt and QR</h3>
<p>Any basis can be turned into an orthonormal one. Take the vectors in order. Keep the first, scaled to length 1. From the second, subtract its projection onto the first, which leaves only the part perpendicular to it, then normalise. From the third subtract its projections onto the first two, and so on. This is the <b>Gram–Schmidt process</b>. Recording the steps writes $A=QR$, with $Q$ orthonormal and $R$ upper triangular. Solving least squares through $QR$ instead of forming $A^TA$ avoids squaring rounding errors, so it is what numerical libraries do.</p>

<h3>9. The four subspaces of a matrix</h3>
<p>Every $m\times n$ matrix $A$ carries four subspaces: the <b>column space</b> (all outputs $A\mathbf x$), the <b>null space</b> (inputs sent to zero), the <b>row space</b> (spanned by the rows) and the <b>left null space</b> (vectors orthogonal to every column). The row space and the null space are perpendicular to each other and together fill the input space. Likewise the column space and left null space fill the output space. In least squares, the error vector lives in the left null space: it is orthogonal to every column.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the best-fit line</b><p>Fit $y=c+mx$ to $(0,1)$, $(1,2)$, $(2,2)$.</p>
<p>$A^TA=\begin{pmatrix}3&amp;3\\3&amp;5\end{pmatrix}$ (entries: number of points, $\sum x$, $\sum x$, $\sum x^2$). $A^T\mathbf b=(\sum y,\sum xy)=(5,6)$. Solve $3c+3m=5$, $3c+5m=6$: subtracting, $2m=1$, so $m=\frac12$, and $c=\frac76$.</p>
<p>Check perpendicularity. Predictions: $\frac76,\frac53,\frac{13}6$. Errors: $-\frac16,\frac13,-\frac16$. Their sum is 0 (perpendicular to the column of 1s) and $0(-\frac16)+1(\frac13)+2(-\frac16)=0$ (perpendicular to the $x$ column) ✓.</p></div>

<div class="ex"><b>Example 2: Gram–Schmidt</b><p>Make an orthonormal basis from $\mathbf v_1=(1,1,0)$ and $\mathbf v_2=(1,0,1)$.</p>
<p>$\mathbf q_1=\frac1{\sqrt2}(1,1,0)$. Remove $\mathbf v_2$'s component along $\mathbf q_1$: $\mathbf v_2\cdot\mathbf q_1=\frac1{\sqrt2}$, so subtract $\frac1{\sqrt2}\mathbf q_1=\frac12(1,1,0)$, leaving $(\frac12,-\frac12,1)$. Check it is perpendicular to $\mathbf v_1$: $\frac12-\frac12+0=0$ ✓. Normalise (length $\sqrt{\frac32}$): $\mathbf q_2=\frac1{\sqrt6}(1,-1,2)$.</p></div>

<div class="ex"><b>Example 3: coordinates for free</b><p>In the orthonormal basis $\mathbf q_1=\frac1{\sqrt2}(1,1)$, $\mathbf q_2=\frac1{\sqrt2}(1,-1)$, find the coordinates of $\mathbf v=(3,5)$.</p>
<p>$c_1=\mathbf v\cdot\mathbf q_1=\frac8{\sqrt2}=4\sqrt2$, $c_2=\mathbf v\cdot\mathbf q_2=\frac{-2}{\sqrt2}=-\sqrt2$. Check: $4\sqrt2\cdot\frac1{\sqrt2}(1,1)-\sqrt2\cdot\frac1{\sqrt2}(1,-1)=(4,4)-(1,-1)=(3,5)$ ✓.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Calling a shifted line or plane a subspace.</b> It must contain the origin.</p>
<p><b>Using dot products for coordinates in a non-orthonormal basis.</b> The shortcut $c_i=\langle\mathbf v,\mathbf q_i\rangle$ only works when the basis vectors are orthogonal unit vectors.</p>
<p><b>Solving the normal equations by inverting $A^TA$</b> when $A$'s columns are nearly dependent. Use a least-squares routine (<code>np.linalg.lstsq</code>), which uses QR or the SVD.</p>
<p><b>Confusing dimension with the number of entries.</b> The plane $x+y+z=0$ in $\mathbb R^3$ has dimension 2, though its vectors have 3 entries.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why are coordinates in a basis unique?</li>
<li>Show why $c_i=\langle\mathbf v,\mathbf q_i\rangle$ in an orthonormal basis.</li>
<li>Explain with Pythagoras why the perpendicular projection is the closest point.</li>
<li>Derive the normal equations from "the error is perpendicular to every column".</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Are $(1,2,3),(4,5,6),(7,8,9)$ a basis of $\mathbb R^3$?</p><details><summary>Show solution</summary><p>No: $(7,8,9)=2(4,5,6)-(1,2,3)$. They are dependent and span only a plane.</p></details></div>
<div class="prob"><p>What is the dimension of the space of polynomials of degree at most 4? Give a basis.</p><details><summary>Show solution</summary><p>5, with basis $\{1,x,x^2,x^3,x^4\}$.</p></details></div>
<div class="prob"><p>Is the set of vectors $(x,y,z)$ with $x+y+z=1$ a subspace of $\mathbb R^3$? With $x+y+z=0$?</p><details><summary>Show solution</summary><p>The first is not: it doesn't contain $(0,0,0)$. The second is: a plane through the origin, closed under adding and scaling, of dimension 2.</p></details></div>
<div class="prob"><p>Show that $\sin x$ and $\sin2x$ are orthogonal on $[0,2\pi]$.</p><details><summary>Show solution</summary><p>$\sin x\sin2x=\frac12(\cos x-\cos3x)$, and both cosines integrate to 0 over a full period. So $\int_0^{2\pi}\sin x\sin2x\,dx=0$.</p></details></div>
<div class="prob"><p>Find the null space of $\begin{pmatrix}1&amp;2&amp;1\\2&amp;4&amp;2\end{pmatrix}$ and its dimension.</p><details><summary>Show solution</summary><p>Both rows say $x+2y+z=0$. Free choices $y$ and $z$: null space spanned by $(-2,1,0)$ and $(-1,0,1)$, dimension 2. Rank 1, and $1+2=3$ columns ✓.</p></details></div>
<div class="prob"><p>Fit $y=c+mx$ by least squares to $(1,1)$, $(2,3)$, $(3,4)$.</p><details><summary>Show solution</summary><p>$A^TA=\begin{pmatrix}3&amp;6\\6&amp;14\end{pmatrix}$, $A^T\mathbf b=(8,19)$. $3c+6m=8$, $6c+14m=19$: double the first, $6c+12m=16$, subtract: $2m=3$, $m=1.5$, $c=\frac{8-9}3=-\frac13$.</p></details></div>
<div class="prob"><p>Project $\mathbf b=(1,2,3)$ onto the line spanned by $(1,1,1)$, and check that the error is perpendicular.</p><details><summary>Show solution</summary><p>$\frac{\mathbf b\cdot\mathbf a}{\mathbf a\cdot\mathbf a}\mathbf a=\frac63(1,1,1)=(2,2,2)$. Error $(-1,0,1)$, and $(-1,0,1)\cdot(1,1,1)=0$ ✓. (Projecting onto the all-ones direction gives the mean.)</p></details></div>
<div class="prob"><p>Explain why the solutions of $y''+y=0$ form a vector space, and give its dimension.</p><details><summary>Show solution</summary><p>If $y_1''+y_1=0$ and $y_2''+y_2=0$, then $(ay_1+by_2)''+(ay_1+by_2)=a(y_1''+y_1)+b(y_2''+y_2)=0$. So combinations of solutions are solutions. The space has basis $\{\cos t,\sin t\}$: dimension 2.</p></details></div>
</div>
''', ['d1-19'])
