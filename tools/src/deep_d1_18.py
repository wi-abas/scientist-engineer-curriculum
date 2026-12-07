L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-18', 'Core', r'''
<p>A video game rotates, stretches and tilts millions of points every frame. How can it describe a transformation of the <em>whole plane</em>, infinitely many points, with a handful of numbers? Here is the surprising answer: for a large and very useful family of transformations, if you tell me where just two arrows land, I can tell you where <em>every</em> point lands. Those two landing spots, written as four numbers in a grid, are a <b>matrix</b>. Linear algebra is the mathematics of these transformations and of the lists of numbers they act on. Images, datasets, quantum states, the forces in a bridge and the weights of a neural network are all vectors and matrices, which makes this arguably the most useful branch of maths for a modern scientist or engineer. This lesson builds the core ideas from geometry.</p>

<h2>Core ideas</h2>

<h3>1. Vectors: lists of numbers, and arrows</h3>
<p>A <b>vector</b> is an ordered list of numbers, $\mathbf v=(v_1,v_2,\dots,v_n)$. In 2D or 3D you can picture it as an arrow from the origin to that point. Two operations define everything:</p>
<ul>
<li><b>Addition</b>, entry by entry: $(1,2)+(3,-1)=(4,1)$. Geometrically, place the arrows tip to tail.</li>
<li><b>Scaling</b> by a number: $3(1,2)=(3,6)$. The arrow stretches (or flips, for a negative number).</li>
</ul>
<p>Combining both gives a <b>linear combination</b>, $a\mathbf u+b\mathbf v$. Every 2D vector is a combination of the two <b>standard basis vectors</b> $\hat\imath=(1,0)$ and $\hat\jmath=(0,1)$: $(3,2)=3\hat\imath+2\hat\jmath$. The coordinates are just the amounts of each basis vector. Hold on to that; it is the key to section 4.</p>
<p>Vectors need not be geometric. A patient's measurements (age, weight, blood pressure) form a vector; so does an image (one number per pixel), or a gene-expression profile with 20,000 entries. Arrows in 20,000 dimensions can't be drawn, but the algebra is identical.</p>

<h3>2. The dot product: measuring alignment</h3>
<p>The <b>dot product</b> of two vectors multiplies matching entries and adds: $\mathbf a\cdot\mathbf b=a_1b_1+a_2b_2+\cdots+a_nb_n$. It is a single number. A vector dotted with itself gives its squared length (Pythagoras): $|\mathbf a|^2=\mathbf a\cdot\mathbf a$.</p>
<p>Its meaning comes from a geometric identity:</p>
$$\mathbf a\cdot\mathbf b=|\mathbf a|\,|\mathbf b|\cos\theta,$$
<p>where $\theta$ is the angle between the arrows. <b>Why.</b> The third side of the triangle formed by $\mathbf a$ and $\mathbf b$ is $\mathbf a-\mathbf b$. Expanding with the dot product: $|\mathbf a-\mathbf b|^2=(\mathbf a-\mathbf b)\cdot(\mathbf a-\mathbf b)=|\mathbf a|^2+|\mathbf b|^2-2\,\mathbf a\cdot\mathbf b$. The law of cosines says the same length is $|\mathbf a|^2+|\mathbf b|^2-2|\mathbf a||\mathbf b|\cos\theta$. Comparing the two gives the identity.</p>
<p>So the dot product measures how much two vectors point the same way. Positive: roughly the same direction. Zero: <b>perpendicular</b> (orthogonal). Negative: opposing. Uses:</p>
<ul>
<li><b>Angles:</b> $\cos\theta=\frac{\mathbf a\cdot\mathbf b}{|\mathbf a||\mathbf b|}$. In machine learning this "cosine similarity" compares documents or word embeddings.</li>
<li><b>Projection:</b> the shadow of $\mathbf b$ on the line of $\mathbf a$ has length $|\mathbf b|\cos\theta=\frac{\mathbf a\cdot\mathbf b}{|\mathbf a|}$, so the projected vector is $\text{proj}_{\mathbf a}\mathbf b=\frac{\mathbf a\cdot\mathbf b}{\mathbf a\cdot\mathbf a}\,\mathbf a$.</li>
<li><b>Work</b> in physics: $W=\mathbf F\cdot\mathbf d$, only the part of the force along the motion counts.</li>
</ul>

<h3>3. The cross product (3D only)</h3>
<p>In three dimensions there is also a product that gives a <em>vector</em>:</p>
$$\mathbf a\times\mathbf b=(a_2b_3-a_3b_2,\;a_3b_1-a_1b_3,\;a_1b_2-a_2b_1).$$
<p>It is perpendicular to both $\mathbf a$ and $\mathbf b$ (check: its dot product with $\mathbf a$ is zero), its length is $|\mathbf a||\mathbf b|\sin\theta$, which is the area of the parallelogram they span, and its direction follows the right-hand rule. Reversing the order flips the sign. Physics uses it for anything with a "turning" character: torque $\boldsymbol\tau=\mathbf r\times\mathbf F$, angular momentum, and the magnetic force $q\mathbf v\times\mathbf B$.</p>

<h3>4. Linear transformations, and why two arrows are enough</h3>
<p>A transformation $T$ takes vectors to vectors. It is <b>linear</b> if it respects the two basic operations:</p>
$$T(\mathbf u+\mathbf v)=T(\mathbf u)+T(\mathbf v),\qquad T(c\mathbf u)=c\,T(\mathbf u).$$
<p>Geometrically, linear transformations keep the origin fixed and keep grid lines straight, parallel and evenly spaced. Rotations, stretches, reflections and shears are linear; shifting everything sideways is not (it moves the origin).</p>
<p>Now the opening puzzle. Any vector is $(x,y)=x\hat\imath+y\hat\jmath$. Linearity gives</p>
$$T(x,y)=x\,T(\hat\imath)+y\,T(\hat\jmath).$$
<p>So once you know where the two basis vectors land, you know where everything lands. Record those two landing spots as the <b>columns</b> of a matrix:</p>
$$A=\begin{pmatrix}a&amp;b\\c&amp;d\end{pmatrix}:\qquad T(\hat\imath)=\begin{pmatrix}a\\c\end{pmatrix},\quad T(\hat\jmath)=\begin{pmatrix}b\\d\end{pmatrix}.$$
<p>Applying the transformation to $(x,y)$ is then "$x$ of the first column plus $y$ of the second":</p>
$$A\begin{pmatrix}x\\y\end{pmatrix}=x\begin{pmatrix}a\\c\end{pmatrix}+y\begin{pmatrix}b\\d\end{pmatrix}=\begin{pmatrix}ax+by\\cx+dy\end{pmatrix}.$$
<p>That is the rule for multiplying a matrix by a vector, and now you know why it has that shape. (Each output entry is also a row of $A$ dotted with $\mathbf x$, which is the same arithmetic read the other way.) Change the columns and watch the whole grid deform:</p>
<div class="viz" data-viz="lintrans"></div>

<h3>5. A gallery, built from the columns</h3>
<p>To write down the matrix of any linear transformation, just ask where $\hat\imath$ and $\hat\jmath$ go.</p>
<ul>
<li><b>Rotation by $\theta$:</b> $\hat\imath=(1,0)$ rotates to $(\cos\theta,\sin\theta)$; $\hat\jmath=(0,1)$ rotates to $(-\sin\theta,\cos\theta)$. So $R_\theta=\begin{pmatrix}\cos\theta&amp;-\sin\theta\\\sin\theta&amp;\cos\theta\end{pmatrix}$.</li>
<li><b>Scaling</b> the axes by $s_x$ and $s_y$: $\begin{pmatrix}s_x&amp;0\\0&amp;s_y\end{pmatrix}$.</li>
<li><b>Shear:</b> $\hat\imath$ stays put, $\hat\jmath$ leans over to $(k,1)$: $\begin{pmatrix}1&amp;k\\0&amp;1\end{pmatrix}$. Squares become parallelograms.</li>
<li><b>Reflection</b> in the line $y=x$ swaps the axes: $\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}$.</li>
<li><b>Projection</b> onto the $x$-axis keeps $\hat\imath$ and flattens $\hat\jmath$ to zero: $\begin{pmatrix}1&amp;0\\0&amp;0\end{pmatrix}$. Information is lost: you can't undo it.</li>
</ul>
<p>An $m\times n$ matrix (with $m$ rows and $n$ columns) works the same way, taking $n$-dimensional inputs to $m$-dimensional outputs. Its $n$ columns are where the $n$ input basis vectors land.</p>

<h3>6. Systems of equations are matrix equations</h3>
<p>The system $2x+y=5$, $x+3y=10$ is $A\mathbf x=\mathbf b$ with $A=\begin{pmatrix}2&amp;1\\1&amp;3\end{pmatrix}$ and $\mathbf b=(5,10)$. There are two ways to picture it. The <b>row picture</b>: each equation is a line and the solution is where they cross (as in the algebra lesson). The <b>column picture</b>: which combination $x(\text{column 1})+y(\text{column 2})$ produces $\mathbf b$? Equivalently: which input does the transformation $A$ send to $\mathbf b$?</p>
<p>The standard solution method is <b>Gaussian elimination</b>: subtract multiples of one equation from others to clear the unknowns below the diagonal (a triangular system), then solve from the bottom up by back-substitution. Libraries such as <code>numpy.linalg.solve</code> do exactly this (as an "LU decomposition"). There are three possible outcomes: one solution, none (the target lies outside every combination of the columns), or infinitely many (some columns are redundant).</p>

<h3>7. Why this is everywhere</h3>
<ul>
<li>A dataset with $m$ samples and $n$ features is an $m\times n$ matrix.</li>
<li>A neural network layer computes $\mathbf y=\sigma(W\mathbf x+\mathbf b)$: a matrix transformation, a shift, and a simple nonlinearity, repeated layer after layer.</li>
<li>3D graphics and robot arms chain rotation matrices to place objects and joints.</li>
<li>Circuits, structural engineering (finite elements), chemical equation balancing and economic models all reduce to $A\mathbf x=\mathbf b$, often with millions of unknowns.</li>
</ul>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: rotating a point</b><p>Rotate the point $(4,2)$ by $30^\circ$ anticlockwise about the origin.</p>
<p>$\cos30^\circ=\frac{\sqrt3}2\approx0.866$, $\sin30^\circ=0.5$. $R\begin{pmatrix}4\\2\end{pmatrix}=\begin{pmatrix}0.866\cdot4-0.5\cdot2\\0.5\cdot4+0.866\cdot2\end{pmatrix}=\begin{pmatrix}2.464\\3.732\end{pmatrix}$.</p>
<p>Check: rotation preserves length. $|(4,2)|^2=20$ and $2.464^2+3.732^2=6.07+13.93=20.0$ ✓.</p></div>

<div class="ex"><b>Example 2: balancing a chemical equation</b><p>Balance $a\,\text{C}_3\text{H}_8+b\,\text{O}_2\to c\,\text{CO}_2+d\,\text{H}_2\text{O}$.</p>
<p>Atoms are conserved, one linear equation per element. Carbon: $3a=c$. Hydrogen: $8a=2d$. Oxygen: $2b=2c+d$. Three equations, four unknowns, so there are infinitely many solutions (any multiple of a balanced equation is balanced). Fix $a=1$: $c=3$, $d=4$, and $2b=6+4$, so $b=5$. Result: $\text{C}_3\text{H}_8+5\text{O}_2\to3\text{CO}_2+4\text{H}_2\text{O}$.</p></div>

<div class="ex"><b>Example 3: a projection</b><p>A force $\mathbf F=(3,4)$ N pulls a box along a track in the direction $(1,1)$. How much of the force acts along the track, and how much work is done over 2 m?</p>
<p>$\text{proj}=\frac{(3,4)\cdot(1,1)}{(1,1)\cdot(1,1)}(1,1)=\frac72(1,1)=(3.5,3.5)$, of length $3.5\sqrt2\approx4.95$ N. The displacement is 2 m along $(1,1)$, i.e. $\mathbf d=\sqrt2(1,1)$, so $W=\mathbf F\cdot\mathbf d=\sqrt2(3+4)\approx9.9$ J, which equals $4.95\times2$ ✓.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Rows versus columns.</b> The columns of a matrix are where the basis vectors go. Writing the images as rows gives the transpose, a different transformation.</p>
<p><b>Mismatched sizes.</b> $A\mathbf x$ needs as many entries in $\mathbf x$ as $A$ has columns.</p>
<p><b>Assuming any "nice" transformation is linear.</b> A translation (shift) is not linear: it moves the origin. (Graphics handles it with a trick called homogeneous coordinates.)</p>
<p><b>Cross product order.</b> $\mathbf a\times\mathbf b=-\mathbf b\times\mathbf a$.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does knowing $T(\hat\imath)$ and $T(\hat\jmath)$ determine a linear transformation completely?</li>
<li>Derive $\mathbf a\cdot\mathbf b=|\mathbf a||\mathbf b|\cos\theta$ from the law of cosines.</li>
<li>Build the rotation matrix for $90^\circ$ from scratch, and check it on $(1,0)$.</li>
<li>Give the row picture and the column picture of a 2×2 system.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find the angle between $(1,2,2)$ and $(2,0,-1)$.</p><details><summary>Show solution</summary><p>Dot product $=2+0-2=0$, so they are perpendicular: $90^\circ$.</p></details></div>
<div class="prob"><p>Compute $(1,0,2)\times(0,3,1)$ and check it is perpendicular to both.</p><details><summary>Show solution</summary><p>$(0\cdot1-2\cdot3,\;2\cdot0-1\cdot1,\;1\cdot3-0\cdot0)=(-6,-1,3)$. Dot with $(1,0,2)$: $-6+0+6=0$ ✓. With $(0,3,1)$: $0-3+3=0$ ✓.</p></details></div>
<div class="prob"><p>Write the matrix that reflects across the line $y=x$, and the one that rotates by $90^\circ$.</p><details><summary>Show solution</summary><p>Reflection swaps $\hat\imath$ and $\hat\jmath$: $\begin{pmatrix}0&amp;1\\1&amp;0\end{pmatrix}$. Rotation sends $\hat\imath\to(0,1)$ and $\hat\jmath\to(-1,0)$: $\begin{pmatrix}0&amp;-1\\1&amp;0\end{pmatrix}$.</p></details></div>
<div class="prob"><p>Solve by elimination: $x+y+z=6$, $2y+5z=-4$, $2x+5y-z=27$.</p><details><summary>Show solution</summary><p>$R_3-2R_1$: $3y-3z=15$, so $y-z=5$. With $2y+5z=-4$: substitute $y=z+5$: $2z+10+5z=-4$, $z=-2$, $y=3$, $x=5$.</p></details></div>
<div class="prob"><p>Project $\mathbf b=(3,4)$ onto $\mathbf a=(1,0)$ and onto $(1,1)$.</p><details><summary>Show solution</summary><p>$\frac{\mathbf a\cdot\mathbf b}{\mathbf a\cdot\mathbf a}\mathbf a$: onto $(1,0)$ gives $(3,0)$; onto $(1,1)$ gives $\frac72(1,1)=(3.5,3.5)$.</p></details></div>
<div class="prob"><p>A linear map sends $(1,0)\to(2,1)$ and $(0,1)\to(-1,3)$. Where does it send $(3,-2)$?</p><details><summary>Show solution</summary><p>$3(2,1)-2(-1,3)=(6+2,3-6)=(8,-3)$.</p></details></div>
<div class="prob"><p>Find the area of the triangle with vertices $(0,0,0)$, $(1,2,0)$ and $(3,1,1)$.</p><details><summary>Show solution</summary><p>$(1,2,0)\times(3,1,1)=(2\cdot1-0\cdot1,\;0\cdot3-1\cdot1,\;1\cdot1-2\cdot3)=(2,-1,-5)$, length $\sqrt{4+1+25}=\sqrt{30}$. The triangle is half the parallelogram: $\frac{\sqrt{30}}2\approx2.74$.</p></details></div>
<div class="prob"><p>Is $T(x,y)=(x+1,\,y)$ linear? Is $T(x,y)=(2x-y,\,x)$?</p><details><summary>Show solution</summary><p>The first is not: $T(0,0)=(1,0)\ne(0,0)$. The second is: it is $\begin{pmatrix}2&amp;-1\\1&amp;0\end{pmatrix}\begin{pmatrix}x\\y\end{pmatrix}$.</p></details></div>
</div>
''', ['d1-2', 'd1-4'])
