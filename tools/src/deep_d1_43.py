L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-43', 'Advanced', r'''
<p>Everyone knows the shortest path between two points is a straight line. But how would you <em>prove</em> it? In ordinary calculus you find a minimum by setting a derivative to zero, but here the unknown is not a number; it is an entire curve, and there are infinitely many curves to choose from, each needing infinitely many numbers to describe. The same kind of question hides everywhere: which shape of slide gets a bead to the bottom fastest, which path does light take through glass, which motion does a pendulum actually follow, which function best fits a PDE on a finite element mesh. The way through is to treat functions as <b>vectors</b> in a space with infinitely many dimensions, and then do linear algebra and calculus there. That is <b>functional analysis</b>, and its calculus of minimising over functions is the <b>calculus of variations</b>. This lesson builds both from concrete examples.</p>

<h2>Core ideas</h2>

<h3>1. Functions are vectors</h3>
<p>A vector in $\mathbb R^3$ is a list of three numbers you can add and scale. A function $f$ on $[0,\pi]$ is like a list with one entry for every $x$, and you can add and scale functions in the same way. To do geometry you need a dot product. For lists it is $\sum_ia_ib_i$; for functions, replace the sum with an integral.</p>
<p>The inner product and the length (norm) of functions on $[0,\pi]$ are</p>
$$\langle f,g\rangle=\int_0^\pi f(x)g(x)\,dx,\qquad\|f\|=\sqrt{\langle f,f\rangle}.$$
<p>Now ordinary geometry carries over. Are $\sin x$ and $\sin2x$ perpendicular? $\int_0^\pi\sin x\sin2x\,dx=\int_0^\pi2\sin^2x\cos x\,dx=\left[\frac23\sin^3x\right]_0^\pi=0$. Yes. The length of $\sin x$ is $\sqrt{\int_0^\pi\sin^2x\,dx}=\sqrt{\pi/2}$.</p>
<p>Projection also carries over. The best approximation of $f(x)=x$ by a multiple $c\sin x$ is the projection $c=\frac{\langle x,\sin x\rangle}{\langle\sin x,\sin x\rangle}$. By parts, $\int_0^\pi x\sin x\,dx=\pi$, so $c=\frac{\pi}{\pi/2}=2$. That is exactly the first Fourier sine coefficient of $x$. Fourier series are nothing more than expanding a vector in an orthogonal basis $\{\sin nx\}$, one coordinate at a time.</p>

<h3>2. Infinite dimensions bring new subtleties</h3>
<p>A space with a length (a <b>norm</b>) is a normed space. Different norms measure different things: $\|f\|_\infty=\max|f|$ cares about the worst point, $\|f\|_2=\sqrt{\int|f|^2}$ about average size. In finite dimensions all norms are equivalent; in infinite dimensions they are not, so a sequence can converge in one and not another.</p>
<p><b>Completeness.</b> Take continuous ramps that rise from 0 to 1 over an ever shorter interval around $x=\frac12$. In the $\|\cdot\|_2$ norm they get closer and closer to each other, but their limit is a step function, which is not continuous. So continuous functions with this norm have "holes", as the rationals do. A complete normed space (every Cauchy sequence converges inside it) is a <b>Banach space</b>; a complete space with an inner product is a <b>Hilbert space</b>. Filling the holes in the example gives $L^2$, the square-integrable functions, the Hilbert space of Fourier analysis and quantum mechanics.</p>
<p><b>Compactness fails.</b> The orthonormal functions $e_n=\sqrt{2/\pi}\sin nx$ all have length 1, so they form a bounded set. But any two are at distance $\|e_n-e_m\|=\sqrt{1+1}=\sqrt2$ (Pythagoras), so no subsequence ever converges. In infinite dimensions, closed and bounded no longer implies compact, and existence proofs must work harder.</p>

<h3>3. Operators: infinite matrices, some of them wild</h3>
<p>A linear <b>operator</b> maps functions to functions linearly: $\frac{d}{dx}$, the Laplacian, or an integral $(Kf)(x)=\int k(x,y)f(y)\,dy$, the continuous version of matrix multiplication with $k(x,y)$ as the "matrix entries". An operator is <b>bounded</b> if $\|Af\|\le C\|f\|$ for some constant $C$; bounded operators are exactly the continuous ones. Integral operators with nice kernels are bounded. Differentiation is not: $\sin nx$ has $L^2$ norm $\sqrt{\pi/2}$ on $[0,\pi]$, but its derivative $n\cos nx$ has norm $n\sqrt{\pi/2}$. The ratio is $n$, unbounded. Differentiation amplifies wiggles without limit, which is why differential equations need more careful theory than matrices do, and why numerical differentiation of noisy data is dangerous.</p>

<h3>4. Self-adjoint operators and their eigenfunctions</h3>
<p>A symmetric matrix satisfies $\mathbf x\cdot A\mathbf y=A\mathbf x\cdot\mathbf y$. The function-space version is <b>self-adjoint</b>: $\langle Af,g\rangle=\langle f,Ag\rangle$. Check it for $A=-\frac{d^2}{dx^2}$ on functions vanishing at 0 and $\pi$. Integrating by parts twice, $\int_0^\pi(-f'')g\,dx=\left[-f'g\right]_0^\pi+\int f'g'\,dx=0+\left[fg'\right]_0^\pi-\int fg''\,dx=\int f(-g'')\,dx$. The boundary terms vanish because $f$ and $g$ are zero at the ends. So the boundary conditions are part of the operator.</p>
<p>Two facts follow, exactly as for symmetric matrices. <b>Eigenvalues are real:</b> if $Af=\lambda f$, then $\lambda\langle f,f\rangle=\langle Af,f\rangle=\langle f,Af\rangle=\bar\lambda\langle f,f\rangle$, so $\lambda=\bar\lambda$. <b>Eigenfunctions with different eigenvalues are orthogonal:</b> $\lambda\langle f,g\rangle=\langle Af,g\rangle=\langle f,Ag\rangle=\mu\langle f,g\rangle$, so if $\lambda\neq\mu$ then $\langle f,g\rangle=0$. For $-\frac{d^2}{dx^2}$, the eigenfunctions are $\sin nx$ with eigenvalues $n^2$, which is why the heat and wave equations are solved by sine series. In quantum mechanics, observables are self-adjoint operators, and this is why measured values are real.</p>

<h3>5. Three theorems that do a lot of work</h3>
<ul><li><b>Riesz representation:</b> every continuous linear map from a Hilbert space to numbers is "take the inner product with some fixed $g$". This is the basis of Dirac's bra–ket notation, where a bra $\langle g|$ is exactly such a map.</li>
<li><b>Banach fixed-point theorem:</b> if a map $T$ on a complete space shrinks all distances by at least a factor $k&lt;1$ (a <b>contraction</b>), it has exactly one fixed point, and iterating $T$ from anywhere converges to it. Example: $T(x)=\cos x$ on $[0,1]$ shrinks distances by at most $\sin1=0.84$. Iterating from 1 gives 0.540, 0.858, 0.654, 0.794, 0.701, … converging to 0.739. The same theorem proves that ODEs have unique solutions (Picard iteration) and that value iteration in reinforcement learning converges (the Bellman update contracts by the discount factor $\gamma$).</li>
<li><b>Lax–Milgram:</b> guarantees that weak formulations of elliptic PDEs (idea 8) have unique solutions; it is the theorem behind the finite element method.</li></ul>

<h3>6. The calculus of variations: setting a derivative to zero over functions</h3>
<p>A <b>functional</b> takes a whole function and returns a number, such as the length of a curve, $J[y]=\int_a^b\sqrt{1+y'^2}\,dx$. In general $J[y]=\int_a^bL(x,y,y')\,dx$ for some <b>Lagrangian</b> $L$. Suppose $y$ is the minimiser with fixed endpoints. Perturb it: $y+\varepsilon\eta$, where $\eta$ is any smooth function with $\eta(a)=\eta(b)=0$ (so the ends stay put). Then $J(\varepsilon)$ is an ordinary function of one number, minimised at $\varepsilon=0$, so $\frac{dJ}{d\varepsilon}\big|_0=0$:</p>
$$\int_a^b\left(\frac{\partial L}{\partial y}\eta+\frac{\partial L}{\partial y'}\eta'\right)dx=0.$$
<p>Integrate the second term by parts; the boundary term vanishes because $\eta$ is zero at both ends: $\int_a^b\left(\frac{\partial L}{\partial y}-\frac{d}{dx}\frac{\partial L}{\partial y'}\right)\eta\,dx=0$. This must hold for every $\eta$. If the bracket were positive somewhere, an $\eta$ that is a bump there would make the integral positive. So the bracket is zero everywhere:</p>
$$\frac{\partial L}{\partial y}-\frac{d}{dx}\frac{\partial L}{\partial y'}=0\qquad\text{(Euler–Lagrange equation)}.$$
<p><b>Shortest path.</b> $L=\sqrt{1+y'^2}$ has no $y$ dependence, so $\frac{d}{dx}\frac{y'}{\sqrt{1+y'^2}}=0$: $\frac{y'}{\sqrt{1+y'^2}}$ is constant, so $y'$ is constant, a straight line. Numerically, from $(0,0)$ to $(1,1)$ the line has length $\sqrt2=1.4142$, while the bent path $y=x+0.1\sin\pi x$ has length 1.4231. The excess is only 0.009, second order in the size of the bend, as expected at a minimum where the first-order change is zero.</p>

<h3>7. Least action: Newton's laws as a minimisation</h3>
<p>Take $L=T-V$, kinetic minus potential energy, with time as the variable. For a particle on a spring, $L=\frac12m\dot x^2-\frac12kx^2$. Then $\frac{\partial L}{\partial x}=-kx$ and $\frac{d}{dt}\frac{\partial L}{\partial\dot x}=m\ddot x$, so Euler–Lagrange gives $m\ddot x=-kx$: Newton's second law. The true motion makes the <b>action</b> $\int L\,dt$ stationary. This is more than a curiosity. It works in any coordinates (angles, not just $x,y,z$), it makes conservation laws follow from symmetries (Noether's theorem), and it is the form in which field theory, quantum mechanics (via Feynman's path integral) and general relativity are written. Fermat's principle (light takes the path of least time) gives Snell's law the same way, and soap films minimise area.</p>

<h3>8. Weak forms and finite elements</h3>
<p>Consider $-u''=f$ on $[0,1]$ with $u(0)=u(1)=0$ (a loaded string, or steady heat with a source). Multiply by any test function $v$ with $v(0)=v(1)=0$ and integrate by parts once:</p>
$$\int_0^1u'v'\,dx=\int_0^1fv\,dx\quad\text{for all }v.$$
<p>This <b>weak form</b> needs only one derivative of $u$, not two, so it accepts kinked solutions, and it is equivalent to minimising the energy $\int(\frac12u'^2-fu)\,dx$. The <b>finite element method</b> restricts $u$ and $v$ to combinations of "hat" functions: piecewise straight lines, each rising to 1 at one grid node and falling to 0 at its neighbours. The weak form then becomes a matrix system $K\mathbf u=\mathbf f$. With $f=1$ and a single interior node at $x=\frac12$ (spacing $h=\frac12$), the hat has slope $\pm2$, so $K=\int(\varphi')^2=4\times1=4$ and the load is $\int\varphi=\frac12$. So $u(\frac12)=\frac18$. The exact solution is $u=\frac{x(1-x)}2$, which also gives $\frac18$ at the midpoint. Refining the mesh adds more hats and a bigger, sparse matrix; this is how bridges, engine blocks and antennas are simulated.</p>
<p>In machine learning the same ideas reappear: kernel methods and Gaussian processes live in reproducing kernel Hilbert spaces, neural operators learn maps between function spaces, and variational inference minimises a functional over probability distributions.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a pendulum from the action</b><p>Derive the pendulum's equation of motion.</p>
<p>With angle $\theta$, the bob's speed is $\ell\dot\theta$ and its height below the pivot is $\ell\cos\theta$. $L=\frac12m\ell^2\dot\theta^2+mg\ell\cos\theta$. $\frac{\partial L}{\partial\theta}=-mg\ell\sin\theta$; $\frac{d}{dt}\frac{\partial L}{\partial\dot\theta}=m\ell^2\ddot\theta$. Euler–Lagrange: $\ddot\theta=-\frac g\ell\sin\theta$. No force diagrams, no tension to eliminate.</p></div>

<div class="ex"><b>Example 2: estimating an eigenvalue by minimisation</b><p>Estimate the smallest eigenvalue of $-\frac{d^2}{dx^2}$ on $[0,1]$ with zero ends, using the trial function $u=x(1-x)$.</p>
<p>The smallest eigenvalue is the minimum of the <b>Rayleigh quotient</b> $\frac{\int u'^2}{\int u^2}$ over allowed $u$ (the function-space version of the smallest eigenvalue of a symmetric matrix). Here $u'=1-2x$, $\int_0^1(1-2x)^2dx=\frac13$, and $\int_0^1x^2(1-x)^2dx=\frac1{30}$. The quotient is 10. The exact answer is $\pi^2=9.87$ (eigenfunction $\sin\pi x$). A crude guess is within 1.3%, and always above the truth. Quantum chemists use exactly this variational principle to estimate ground-state energies.</p></div>

<div class="ex"><b>Example 3: an Euler–Lagrange equation with a twist</b><p>Find the extremals of $J=\int(y'^2+y^2)\,dx$.</p>
<p>$\frac{\partial L}{\partial y}=2y$, $\frac{\partial L}{\partial y'}=2y'$. Euler–Lagrange: $2y-2y''=0$, so $y''=y$ and $y=Ae^x+Be^{-x}$. With $y(0)=0$, $y(1)=1$: $y=\frac{\sinh x}{\sinh1}$.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Forgetting boundary conditions in self-adjointness.</b> $-\frac{d^2}{dx^2}$ is self-adjoint only together with conditions that kill the boundary terms.</p>
<p><b>Assuming finite-dimensional intuition always transfers.</b> Bounded sequences need not have convergent subsequences, and differentiation is unbounded.</p>
<p><b>Dropping the boundary term in the variation without justification.</b> It vanishes because $\eta(a)=\eta(b)=0$. With free ends you get extra "natural" boundary conditions.</p>
<p><b>Thinking Euler–Lagrange guarantees a minimum.</b> It finds stationary functions: minima, maxima or saddles. The action in mechanics is often only stationary.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>How is a Fourier coefficient a projection onto a basis vector?</li>
<li>Why is differentiation an unbounded operator?</li>
<li>Prove that eigenfunctions of a self-adjoint operator with different eigenvalues are orthogonal.</li>
<li>Derive the Euler–Lagrange equation, explaining where the boundary term goes.</li>
<li>How does the weak form turn a differential equation into a matrix equation?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Is $\{\sin nx/\sqrt\pi\}$ orthonormal in $L^2[0,2\pi]$?</p><details><summary>Show solution</summary><p>Yes: $\int_0^{2\pi}\sin^2nx\,dx=\pi$, so each has norm 1, and $\int_0^{2\pi}\sin mx\sin nx\,dx=0$ for $m\neq n$.</p></details></div>
<div class="prob"><p>Find the Euler–Lagrange equation for $J=\int(y'^2-y^2)dx$.</p><details><summary>Show solution</summary><p>$-2y-2y''=0$, so $y''=-y$: $y=A\cos x+B\sin x$. (This is a spring's action with $m=k=1$.)</p></details></div>
<div class="prob"><p>Show that $\frac{d}{dx}$ is not bounded on $L^2[0,2\pi]$.</p><details><summary>Show solution</summary><p>$f_n=\sin nx/\sqrt\pi$ has norm 1; $f_n'=n\cos nx/\sqrt\pi$ has norm $n$. No constant $C$ satisfies $\|f'\|\le C\|f\|$ for all $n$.</p></details></div>
<div class="prob"><p>Show that the eigenvalues of a self-adjoint operator are real.</p><details><summary>Show solution</summary><p>$\lambda\langle f,f\rangle=\langle Af,f\rangle=\langle f,Af\rangle=\bar\lambda\langle f,f\rangle$ (the inner product is conjugate-linear in the second slot). Since $\langle f,f\rangle&gt;0$, $\lambda=\bar\lambda$.</p></details></div>
<div class="prob"><p>Find the best approximation of $f(x)=1$ on $[0,\pi]$ by $c\sin x$.</p><details><summary>Show solution</summary><p>$c=\frac{\int_0^\pi\sin x\,dx}{\pi/2}=\frac{2}{\pi/2}=\frac4\pi\approx1.27$.</p></details></div>
<div class="prob"><p>Is $T(x)=\frac{x}{2}+1$ a contraction on $\mathbb R$? Find its fixed point by iteration from 0.</p><details><summary>Show solution</summary><p>$|T(x)-T(y)|=\frac12|x-y|$: yes, factor $\frac12$. Iterates: 0, 1, 1.5, 1.75, … → 2. Check $T(2)=2$.</p></details></div>
<div class="prob"><p>Use Fermat's principle to explain why light reflecting off a mirror has equal angles of incidence and reflection.</p><details><summary>Show solution</summary><p>Path from $A$ to mirror point $x$ to $B$: time $\propto\sqrt{a^2+x^2}+\sqrt{b^2+(d-x)^2}$. Setting the derivative to zero: $\frac{x}{\sqrt{a^2+x^2}}=\frac{d-x}{\sqrt{b^2+(d-x)^2}}$, i.e. equal sines of the two angles, so equal angles.</p></details></div>
<div class="prob"><p>Estimate the lowest eigenvalue of $-\frac{d^2}{dx^2}$ on $[0,1]$ (zero ends) with the trial function $u=\sin\pi x$. Why is the estimate exact?</p><details><summary>Show solution</summary><p>$\int u'^2=\pi^2\cdot\frac12$, $\int u^2=\frac12$, quotient $\pi^2$. The trial function is the true eigenfunction, so the Rayleigh quotient hits the minimum exactly.</p></details></div>
</div>
''', ['d1-21', 'd1-40', 'd1-33'])
