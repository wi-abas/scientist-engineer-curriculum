L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-39', 'Advanced', r'''
<p>Two engineers inspect the same loaded steel plate. One lines her axes up with the plate's edges and writes the stress as the table $\begin{pmatrix}50&amp;30\\30&amp;-10\end{pmatrix}$ MPa. The other tilts his axes by about 37° and writes $\begin{pmatrix}57.2&amp;-20.4\\-20.4&amp;-17.2\end{pmatrix}$ MPa. Every single number is different, yet they are describing one physical state, and they had better agree on whether the plate breaks. So what exactly is the "thing" they are both describing, and which numbers can they agree on? The answer is a <b>tensor</b>: an object that exists independently of any choice of axes, whose components change in a precise, predictable way when the axes change. Once you know that rule, you can tell which quantities are real (the same for everyone) and which are artefacts of your coordinate system. This lesson builds the rule from a single vector, then extends it to stress, to curved coordinates and finally to derivatives.</p>

<h2>Core ideas</h2>

<h3>1. A vector is not its list of numbers</h3>
<p>Take a displacement of 3 m east and 4 m north. In axes $x$ (east) and $y$ (north) its components are $(3,4)$. Now rotate the axes anticlockwise by an angle $\theta$ with $\cos\theta=0.8$, $\sin\theta=0.6$ (about 36.9°). The new unit vectors are $\mathbf e'_1=(0.8,0.6)$ and $\mathbf e'_2=(-0.6,0.8)$. A component is the projection onto a unit vector, so the new components are dot products.</p>
<p>The first component is $v'_1=\mathbf v\cdot\mathbf e'_1=0.8\times3+0.6\times4=4.8$. The second is $v'_2=\mathbf v\cdot\mathbf e'_2=-0.6\times3+0.8\times4=1.4$. The arrow has not moved; only its description has. Check what survives: $\sqrt{4.8^2+1.4^2}=\sqrt{23.04+1.96}=5$, exactly the original length $\sqrt{3^2+4^2}$. Length is an <b>invariant</b>; components are not.</p>
<p>Collect the dot products into a matrix $R=\begin{pmatrix}0.8&amp;0.6\\-0.6&amp;0.8\end{pmatrix}$, whose rows are the new axes. Then $v'_i=\sum_jR_{ij}v_j$. This is the defining property of a vector (an order-1 tensor): under a rotation of axes its components mix through one factor of $R$. Because the rows of $R$ are perpendicular unit vectors, $RR^T=I$, which is exactly why lengths are preserved.</p>

<h3>2. Index notation and the summation convention</h3>
<p>Writing $\sum$ signs everywhere gets tiring, so Einstein adopted a rule: <b>an index that appears twice in a term is summed over</b>. Then $v'_i=R_{ij}v_j$ means "for each $i$, sum over $j$". Two kinds of index appear:</p>
<ul><li>A <b>free index</b> appears once in every term and labels which equation you mean ($i$ above: there is one equation for $i=1$ and one for $i=2$).</li>
<li>A <b>dummy index</b> appears twice and is summed away; you can rename it freely ($R_{ij}v_j=R_{ik}v_k$).</li></ul>
<p>Familiar operations become short strings of symbols. The dot product is $a_ib_i$. A matrix times a vector is $A_{ij}x_j$. A matrix product is $(AB)_{ij}=A_{ik}B_{kj}$. The trace is $A_{ii}$. The quadratic form $\mathbf x^TA\mathbf x$ is $x_iA_{ij}x_j$, a single number because no index is left free. A quick sanity check for any equation: every term must have the same free indices, and no index may appear three times. NumPy and PyTorch implement exactly this notation in <code>einsum</code>: <code>np.einsum('ik,kj-&gt;ij', A, B)</code> is $A_{ik}B_{kj}$, and a batch of matrix products over an extra index $b$ is <code>'bik,bkj-&gt;bij'</code>.</p>

<h3>3. Why stress needs two indices</h3>
<p>Cut a loaded plate along some line and ask: what force per unit area (the <b>traction</b> $\mathbf t$) does one side exert on the other? The answer depends on which way you cut. Cauchy showed, by balancing forces on a tiny triangle of material, that the traction is a linear function of the cut's unit normal $\mathbf n$:</p>
$$t_i=\sigma_{ij}n_j.$$
<p>So stress is the machine that turns a direction (the normal) into a vector (the force). It needs one index for the normal and one for the force, hence two. With $\sigma=\begin{pmatrix}50&amp;30\\30&amp;-10\end{pmatrix}$ MPa, a cut with normal $\mathbf n=(1,0)$ feels traction $(50,30)$ MPa: 50 MPa pulling straight out and 30 MPa of shear along the cut.</p>
<p>Now derive how $\sigma$ must transform. Both $\mathbf t$ and $\mathbf n$ are vectors, so in new axes $\mathbf t'=R\mathbf t$ and $\mathbf n'=R\mathbf n$, which means $\mathbf n=R^T\mathbf n'$. Substitute: $\mathbf t'=R\mathbf t=R\sigma\mathbf n=R\sigma R^T\mathbf n'$. The matrix that maps $\mathbf n'$ to $\mathbf t'$ in the new axes is therefore</p>
$$\sigma'=R\sigma R^T,\qquad\sigma'_{ij}=R_{ik}R_{jl}\sigma_{kl}.$$
<p>One factor of $R$ per index. That is the general pattern: <b>an order-$n$ tensor transforms with $n$ factors of $R$</b>. Apply it to our plate with the 36.9° rotation: $\sigma'_{11}=0.64\times50+2\times0.48\times30+0.36\times(-10)=32+28.8-3.6=57.2$ MPa, and similarly $\sigma'_{12}=-20.4$, $\sigma'_{22}=-17.2$. That is the second engineer's table from the opening.</p>

<h3>4. Invariants: the numbers everyone agrees on</h3>
<p>Compare the two tables. The traces are $50+(-10)=40$ and $57.2+(-17.2)=40$. The determinants are $50\times(-10)-30^2=-1400$ and $57.2\times(-17.2)-20.4^2=-983.84-416.16=-1400$. These agree because $\text{tr}(R\sigma R^T)=\text{tr}(\sigma R^TR)=\text{tr}\,\sigma$ and $\det(R\sigma R^T)=\det R\det\sigma\det R^T=\det\sigma$. In index language, an invariant is what you get when <b>every index is summed</b>: $\sigma_{ii}$ (the trace) and $\sigma_{ij}\sigma_{ij}$ (the sum of squares) carry no free index, so nothing is left to transform.</p>
<p>The deepest invariants are the eigenvalues, the <b>principal stresses</b>. They solve $\lambda^2-(\text{tr}\,\sigma)\lambda+\det\sigma=0$, here $\lambda^2-40\lambda-1400=0$, so $\lambda=20\pm\sqrt{400+1400}=20\pm42.4$: 62.4 MPa of tension and 22.4 MPa of compression. Rotating to the eigenvector axes (at 22.5°, from $\tan2\theta=\frac{2\times30}{50-(-10)}=1$) makes the table diagonal: no shear at all on those cuts. Failure criteria for metals (von Mises, Tresca) are written in terms of these invariants, which is why both engineers predict the same outcome.</p>

<h3>5. Two special symbols</h3>
<p>The <b>Kronecker delta</b> $\delta_{ij}$ is 1 if $i=j$ and 0 otherwise: the components of the identity matrix. It "renames" an index: $\delta_{ij}v_j=v_i$. In 3D, $\delta_{ii}=1+1+1=3$.</p>
<p>The <b>Levi-Civita symbol</b> $\varepsilon_{ijk}$ is $+1$ if $(i,j,k)$ is an even rearrangement of $(1,2,3)$ (that is, 123, 231 or 312), $-1$ if odd (132, 213, 321), and 0 if any index repeats. It packages the cross product: $(\mathbf a\times\mathbf b)_i=\varepsilon_{ijk}a_jb_k$. Check the first component: the only nonzero terms have $(j,k)=(2,3)$ or $(3,2)$, giving $a_2b_3-a_3b_2$, the familiar formula.</p>
<p>The key identity is $\varepsilon_{kij}\varepsilon_{kmn}=\delta_{im}\delta_{jn}-\delta_{in}\delta_{jm}$. Why it holds: for the left side to be nonzero, $i,j$ must be the two indices different from $k$, and so must $m,n$. So $\{m,n\}=\{i,j\}$. If $m=i,n=j$ the two epsilons are equal and the product is $+1$; if $m=j,n=i$ they differ by one swap and the product is $-1$. The right side gives exactly these values. This one line replaces pages of component bookkeeping in vector calculus.</p>

<h3>6. Higher orders, and the "other" meaning of tensor</h3>
<p>Some laws link two order-2 tensors. Hooke's law for a crystal says stress is linear in strain: $\sigma_{ij}=C_{ijkl}\varepsilon_{kl}$. The <b>elasticity tensor</b> $C$ needs four indices, so it has $3^4=81$ components in 3D. Symmetry cuts this down: $\sigma$ and $\varepsilon$ are symmetric, and $C$ comes from an energy, leaving 21 independent constants for the least symmetric crystal and just 2 (the Lamé constants) for an isotropic material like glass. It transforms with four factors of $R$.</p>
<p>In machine learning, "tensor" usually means just a multi-dimensional array: a batch of 32 RGB images of 224×224 pixels is an array of shape (32, 3, 224, 224). There is no transformation rule attached, and the "rank" means the number of axes. The operations (reshaping, broadcasting, contracting indices with <code>einsum</code>) are the same index gymnastics, which is why the name stuck.</p>

<h3>7. Skewed axes: upper and lower indices, and the metric</h3>
<p>So far the axes were perpendicular unit vectors. Real geometry is often messier: crystal lattices are skewed, and coordinates on a sphere or in curved spacetime cannot be orthonormal everywhere. Take basis vectors $\mathbf e_1=(1,0)$ and $\mathbf e_2=(1,1)$ and our vector $\mathbf v=(3,4)$. There are now two natural ways to get components.</p>
<ul><li><b>Contravariant components</b> $v^i$ (upper index): the coefficients in $\mathbf v=v^1\mathbf e_1+v^2\mathbf e_2$. Matching $y$: $v^2=4$; matching $x$: $v^1+v^2=3$, so $v^1=-1$.</li>
<li><b>Covariant components</b> $v_i$ (lower index): the projections $v_i=\mathbf v\cdot\mathbf e_i$. So $v_1=3$ and $v_2=3+4=7$.</li></ul>
<p>For perpendicular unit vectors the two lists coincide, which is why you never noticed the difference. The bridge between them is the <b>metric tensor</b> $g_{ij}=\mathbf e_i\cdot\mathbf e_j=\begin{pmatrix}1&amp;1\\1&amp;2\end{pmatrix}$. Lowering an index: $v_i=g_{ij}v^j$, giving $v_1=1(-1)+1(4)=3$ and $v_2=1(-1)+2(4)=7$, as found directly. The length squared is $g_{ij}v^iv^j=v^iv_i=(-1)(3)+(4)(7)=25$, the same 25 as before. The metric is what turns coordinate differences into real distances: $ds^2=g_{ij}dx^idx^j$. In special relativity the metric of spacetime is $\text{diag}(-1,1,1,1)$ (with $c=1$); in general relativity $g_{\mu\nu}$ varies from place to place, and it <em>is</em> the gravitational field.</p>

<h3>8. Derivatives when the axes move: the covariant derivative</h3>
<p>Use polar coordinates $(r,\theta)$, where $ds^2=dr^2+r^2d\theta^2$. The coordinate basis vectors $\mathbf e_r=(\cos\theta,\sin\theta)$ and $\mathbf e_\theta=(-r\sin\theta,r\cos\theta)$ point in different directions at different places. Take the constant field $\mathbf v=\hat{\mathbf x}$, the same arrow everywhere. Solving $\hat{\mathbf x}=v^r\mathbf e_r+v^\theta\mathbf e_\theta$ gives $v^r=\cos\theta$ and $v^\theta=-\frac{\sin\theta}{r}$.</p>
<p>The field is constant, but $\partial_\theta v^r=-\sin\theta\neq0$. The ordinary derivative of the components is not zero because the basis itself rotates as you move. The fix is to add a term for the basis change. The rates at which basis vectors change are the <b>Christoffel symbols</b> $\Gamma^i_{jk}$; for polar coordinates the nonzero ones are $\Gamma^r_{\theta\theta}=-r$ and $\Gamma^\theta_{r\theta}=\Gamma^\theta_{\theta r}=\frac1r$. The <b>covariant derivative</b> is</p>
$$\nabla_jv^i=\partial_jv^i+\Gamma^i_{jk}v^k.$$
<p>Check: $\nabla_\theta v^r=-\sin\theta+(-r)\left(-\frac{\sin\theta}{r}\right)=0$ and $\nabla_\theta v^\theta=-\frac{\cos\theta}{r}+\frac1r\cos\theta=0$. The covariant derivative correctly reports that the field does not change. It is a genuine tensor, so equations written with it hold in every coordinate system.</p>
<p>On a flat plane, these corrections are artefacts of bad coordinates. On a curved surface like a sphere they cannot be removed: carry a vector around a closed loop, keeping it "as parallel as possible", and it comes back rotated. The <b>Riemann curvature tensor</b> $R^\rho{}_{\sigma\mu\nu}$ measures that rotation; it is built from Christoffel symbols and their derivatives, and it vanishes only if space is flat. Einstein's field equations, $G_{\mu\nu}=\frac{8\pi G}{c^4}T_{\mu\nu}$, set a contraction of this curvature equal to the energy and momentum present. That is tensor calculus at full strength: one equation, true in every coordinate system.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: rotating a stress tensor</b><p>Rotate $\sigma=\begin{pmatrix}50&amp;30\\30&amp;-10\end{pmatrix}$ MPa by 22.5° and show the shear vanishes.</p>
<p>With $c=\cos22.5°=0.924$, $s=\sin22.5°=0.383$: $\sigma'_{12}=R_{1k}R_{2l}\sigma_{kl}=-cs\,\sigma_{11}+(c^2-s^2)\sigma_{12}+cs\,\sigma_{22}=cs(\sigma_{22}-\sigma_{11})+(c^2-s^2)\sigma_{12}$. Using $cs=\frac12\sin45°=0.354$ and $c^2-s^2=\cos45°=0.707$: $\sigma'_{12}=0.354\times(-60)+0.707\times30=-21.2+21.2=0$. The diagonal entries are then the principal stresses, 62.4 and $-22.4$ MPa, and their sum is still 40.</p></div>

<div class="ex"><b>Example 2: a vector identity in three lines</b><p>Prove $\mathbf a\times(\mathbf b\times\mathbf c)=\mathbf b(\mathbf a\cdot\mathbf c)-\mathbf c(\mathbf a\cdot\mathbf b)$.</p>
<p>Component $i$: $[\mathbf a\times(\mathbf b\times\mathbf c)]_i=\varepsilon_{ijk}a_j(\varepsilon_{kmn}b_mc_n)$. Cyclically rotate $\varepsilon_{ijk}=\varepsilon_{kij}$ (a cyclic shift is an even permutation) and apply the identity: $(\delta_{im}\delta_{jn}-\delta_{in}\delta_{jm})a_jb_mc_n$. The deltas rename indices: $b_ia_jc_j-c_ia_jb_j=b_i(\mathbf a\cdot\mathbf c)-c_i(\mathbf a\cdot\mathbf b)$. ∎</p></div>

<div class="ex"><b>Example 3: distances in skewed coordinates</b><p>With the metric $g=\begin{pmatrix}1&amp;1\\1&amp;2\end{pmatrix}$ from idea 7, how long is the displacement with contravariant components $(2,-1)$?</p>
<p>$ds^2=g_{ij}dx^idx^j=1(2)(2)+2\times1(2)(-1)+2(-1)(-1)=4-4+2=2$, so the length is $\sqrt2$. Check directly: $2\mathbf e_1-\mathbf e_2=(2,0)-(1,1)=(1,-1)$, of length $\sqrt2$. ✓ The metric did the geometry for us without ever converting to Cartesian components.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking any table of numbers is a tensor.</b> A tensor is defined by how it transforms. A table of prices or a list of exam scores has no transformation rule, so it is an array, not a physical tensor.</p>
<p><b>Repeating an index three times.</b> $a_ib_ic_i$ is meaningless in the summation convention. Rename a dummy index first.</p>
<p><b>Mismatched free indices.</b> In $x_i=A_{ij}y_j+b_k$ the last term has the wrong free index; the equation cannot be right.</p>
<p><b>Differentiating components naively in curvilinear coordinates.</b> In polar or spherical coordinates, $\partial_jv^i$ is not a tensor; you need the Christoffel correction.</p>
<p><b>Confusing upper and lower indices in non-Cartesian settings.</b> They coincide only for orthonormal axes. In relativity the sign of the time component flips when you lower an index.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Derive the transformation rule $\sigma'=R\sigma R^T$ from the facts that traction and normal are both vectors.</li>
<li>Why are the trace and determinant of a stress tensor the same in every rotated frame?</li>
<li>In the summation convention, what distinguishes a free index from a dummy index?</li>
<li>For a skewed basis, explain the difference between $v^i$ and $v_i$ and how the metric converts one into the other.</li>
<li>Why does a constant vector field have non-zero ordinary derivatives of its polar components?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Write $\mathbf x^TA\mathbf x$ and $\text{tr}(AB)$ in index notation.</p><details><summary>Show solution</summary><p>$x_iA_{ij}x_j$ and $A_{ij}B_{ji}$. Both have no free index, so both are scalars.</p></details></div>
<div class="prob"><p>Evaluate $\delta_{ii}$ in 3D, $\delta_{ij}\delta_{jk}$, and $\delta_{ij}a_ib_j$.</p><details><summary>Show solution</summary><p>3; $\delta_{ik}$ (the inner delta renames $j$ to $k$); $a_ib_i=\mathbf a\cdot\mathbf b$.</p></details></div>
<div class="prob"><p>Write the <code>einsum</code> string for a batched matrix multiply of shapes (b,i,k) and (b,k,j), and for the trace of each matrix in a batch of shape (b,i,i).</p><details><summary>Show solution</summary><p><code>'bik,bkj-&gt;bij'</code> and <code>'bii-&gt;b'</code>.</p></details></div>
<div class="prob"><p>Rotate the vector $(3,4)$ by the axes rotation with $\cos\theta=0,\sin\theta=1$ (90°). Check the length.</p><details><summary>Show solution</summary><p>$R=\begin{pmatrix}0&amp;1\\-1&amp;0\end{pmatrix}$, so $v'=(4,-3)$. Length $\sqrt{16+9}=5$. ✓</p></details></div>
<div class="prob"><p>A stress tensor is $\begin{pmatrix}80&amp;0\\0&amp;20\end{pmatrix}$ MPa. Find the normal and shear traction on a cut whose normal is at 45°, $\mathbf n=\frac1{\sqrt2}(1,1)$.</p><details><summary>Show solution</summary><p>$\mathbf t=\sigma\mathbf n=\frac1{\sqrt2}(80,20)$. Normal part $\mathbf t\cdot\mathbf n=\frac12(80+20)=50$ MPa. Along the cut, $\mathbf s=\frac1{\sqrt2}(-1,1)$: $\mathbf t\cdot\mathbf s=\frac12(-80+20)=-30$ MPa, so 30 MPa of shear. The maximum shear is always half the difference of principal stresses.</p></details></div>
<div class="prob"><p>Show using $\varepsilon_{ijk}$ that $\mathbf a\cdot(\mathbf a\times\mathbf b)=0$.</p><details><summary>Show solution</summary><p>$a_i\varepsilon_{ijk}a_jb_k$. Swapping the dummy names $i\leftrightarrow j$ gives $a_j\varepsilon_{jik}a_ib_k=-a_i\varepsilon_{ijk}a_jb_k$. A number equal to its own negative is 0.</p></details></div>
<div class="prob"><p>How many independent components does a symmetric order-2 tensor have in 3D? An antisymmetric one?</p><details><summary>Show solution</summary><p>Symmetric: 3 diagonal + 3 off-diagonal = 6. Antisymmetric: diagonal must be 0, leaving 3, which is why an antisymmetric tensor in 3D can be represented by a vector (as with $\varepsilon_{ijk}$ and the cross product).</p></details></div>
<div class="prob"><p>In polar coordinates, find the length of the small step $dr=0.1$, $d\theta=0.05$ at $r=2$.</p><details><summary>Show solution</summary><p>$ds^2=dr^2+r^2d\theta^2=0.01+4\times0.0025=0.02$, so $ds\approx0.141$. The same $d\theta$ is a longer step at larger $r$, which is what the $r^2$ in the metric encodes.</p></details></div>
</div>
''', ['d1-20', 'd1-17'])
