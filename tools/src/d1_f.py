L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-37', 'Advanced', r'''
<p>Fourier's insight: any reasonable signal is a sum of sine waves of different frequencies. The Fourier transform switches between "what the signal does over time" and "which frequencies it contains". It underlies audio, image compression (JPEG, MP3), MRI, X-ray crystallography, spectroscopy, solving PDEs, and fast multiplication of huge numbers.</p>

<h2>Core ideas</h2>
<h3>Fourier series (periodic signals)</h3>
<p>A function with period $2\pi$ can be written</p>
$$f(x)=\frac{a_0}{2}+\sum_{n=1}^\infty\left(a_n\cos nx+b_n\sin nx\right),\qquad a_n=\frac1\pi\int_{-\pi}^{\pi}f(x)\cos nx\,dx,\;b_n=\frac1\pi\int_{-\pi}^{\pi}f(x)\sin nx\,dx.$$
<p>The coefficient formulas work because sines and cosines of different frequencies are <b>orthogonal</b>: integrating $f$ against $\sin nx$ picks out only the $\sin nx$ component, exactly like taking a dot product with a basis vector. Watch a square wave being assembled:</p>
<div class="viz" data-viz="fourier"></div>
<p>Smooth functions have coefficients that decay fast; jumps make them decay slowly ($\sim1/n$), and the partial sums overshoot by about 9% near each jump (the Gibbs phenomenon).</p>

<h3>Complex form</h3>
<p>Using $e^{inx}=\cos nx+i\sin nx$: $f(x)=\sum_{n=-\infty}^\infty c_ne^{inx}$ with $c_n=\frac{1}{2\pi}\int f(x)e^{-inx}dx$. Cleaner, and how it's done in practice.</p>

<h3>The Fourier transform (non-periodic signals)</h3>
<p>Let the period go to infinity and the discrete frequencies merge into a continuum:</p>
$$\hat f(\omega)=\int_{-\infty}^\infty f(t)e^{-i\omega t}dt,\qquad f(t)=\frac{1}{2\pi}\int_{-\infty}^\infty\hat f(\omega)e^{i\omega t}d\omega.$$
<p>$|\hat f(\omega)|$ is the amplitude at frequency $\omega$ and its angle is the phase.</p>

<h3>Properties that make it powerful</h3>
<ul><li><b>Derivatives become multiplication:</b> $\widehat{f'}=i\omega\hat f$. Linear differential equations turn into algebra.</li>
<li><b>Convolution becomes multiplication:</b> $\widehat{f*g}=\hat f\hat g$. Filtering, blurring and the response of any linear time-invariant system are convolutions.</li>
<li><b>Uncertainty principle:</b> a signal can't be narrow in both time and frequency. A short pulse has a broad spectrum. The same maths gives Heisenberg's uncertainty principle, since position and momentum wavefunctions are Fourier transforms of each other.</li>
<li><b>A Gaussian transforms into a Gaussian.</b></li></ul>

<h3>The discrete Fourier transform and the FFT</h3>
<p>Sampled data $x_0,\dots,x_{N-1}$ has DFT $X_k=\sum_nx_ne^{-2\pi ikn/N}$. Computed directly it costs $O(N^2)$; the <b>Fast Fourier Transform</b> (Cooley–Tukey) does it in $O(N\log N)$ by splitting into even and odd halves recursively. For a million points that's about 50,000 times faster. Use <code>numpy.fft</code>.</p>
<p><b>Sampling theorem (Nyquist–Shannon):</b> to capture frequencies up to $f_{\max}$, sample faster than $2f_{\max}$. Otherwise high frequencies masquerade as low ones (<b>aliasing</b>: wagon wheels appearing to spin backwards in films). CD audio samples at 44.1 kHz to cover human hearing up to ~20 kHz.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Find the Fourier series of $f(x)=x$ on $(-\pi,\pi)$.</p>
<p>$f$ is odd, so $a_n=0$. $b_n=\frac1\pi\int_{-\pi}^\pi x\sin nx\,dx=\frac{2(-1)^{n+1}}{n}$. So $x=2\left(\sin x-\frac{\sin2x}{2}+\frac{\sin3x}{3}-\cdots\right)$. Set $x=\pi/2$: $\frac\pi4=1-\frac13+\frac15-\cdots$, the Leibniz series for $\pi$.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A signal is $3\sin(2\pi\cdot50t)+\sin(2\pi\cdot120t)$. What would its spectrum show?</p><details><summary>Show solution</summary><p>Two peaks: at 50 Hz (amplitude 3) and 120 Hz (amplitude 1), mirrored at negative frequencies.</p></details></div>
<div class="prob"><p>You sample a 700 Hz tone at 1000 Hz. At what frequency does it appear?</p><details><summary>Show solution</summary><p>Aliased to $|700-1000|=300$ Hz.</p></details></div>
<div class="prob"><p>Show $\int_{-\pi}^{\pi}\sin mx\sin nx\,dx=0$ for $m\ne n$.</p><details><summary>Show solution</summary><p>$\sin mx\sin nx=\frac12[\cos(m-n)x-\cos(m+n)x]$; each cosine integrates to zero over a full period.</p></details></div>
<div class="prob"><p>Why does convolution become multiplication useful for blurring a 4000×4000 image with a large kernel?</p><details><summary>Show solution</summary><p>Direct convolution with a $k\times k$ kernel costs $O(N^2k^2)$. FFT both, multiply pointwise, inverse FFT: $O(N^2\log N)$, independent of kernel size.</p></details></div>
</div>
''', ['d1-21', 'd1-8', 'd1-12'])

add('d1-38', 'Advanced', r'''
<p>The Laplace transform turns linear differential equations into algebraic equations, including initial conditions and sudden inputs like switches and impulses. It's the native language of control engineering and circuit analysis, where it's called the "$s$-domain".</p>

<h2>Core ideas</h2>
<h3>Definition</h3>
$$F(s)=\mathcal L\{f(t)\}=\int_0^\infty f(t)e^{-st}dt$$
<p>Think of it as a Fourier transform with an extra decaying factor $e^{-\sigma t}$ (where $s=\sigma+i\omega$), which lets it handle growing signals and start at $t=0$.</p>

<h3>The table you'll use</h3>
<table><tr><th>$f(t)$</th><th>$F(s)$</th></tr>
<tr><td>$1$ (unit step)</td><td>$1/s$</td></tr><tr><td>$t^n$</td><td>$n!/s^{n+1}$</td></tr>
<tr><td>$e^{at}$</td><td>$1/(s-a)$</td></tr><tr><td>$\sin\omega t$</td><td>$\omega/(s^2+\omega^2)$</td></tr>
<tr><td>$\cos\omega t$</td><td>$s/(s^2+\omega^2)$</td></tr><tr><td>$\delta(t)$ (impulse)</td><td>$1$</td></tr>
<tr><td>$e^{at}f(t)$</td><td>$F(s-a)$</td></tr><tr><td>$f(t-a)u(t-a)$ (delay)</td><td>$e^{-as}F(s)$</td></tr></table>

<h3>The key property</h3>
$$\mathcal L\{f'\}=sF(s)-f(0)\qquad\mathcal L\{f''\}=s^2F(s)-sf(0)-f'(0)$$
<p>Differentiation becomes multiplication by $s$, and the initial conditions appear automatically. The recipe: transform the ODE, solve for $F(s)$ with algebra, split into partial fractions, look up each piece in the table to transform back.</p>

<h3>Transfer functions</h3>
<p>For a linear system with zero initial conditions, output $=G(s)\times$ input. $G(s)$ is the <b>transfer function</b>, a complete description of the system. For a mass–spring–damper: $G(s)=\frac{1}{ms^2+cs+k}$.</p>
<ul><li><b>Poles</b> (roots of the denominator) determine behaviour. Poles in the left half-plane ($\text{Re}\,s&lt;0$) mean decaying responses: <b>stable</b>. Any pole in the right half-plane: unstable. Poles on the imaginary axis: sustained oscillation.</li>
<li>Complex poles $-\alpha\pm i\omega$ give damped oscillation at frequency $\omega$ decaying like $e^{-\alpha t}$.</li>
<li>Connected systems: series multiply, feedback gives $\frac{G}{1+GH}$. Block diagrams are algebra.</li>
<li>Setting $s=i\omega$ gives the frequency response (Bode plots).</li></ul>

<h3>Final value theorem</h3>
<p>If the system is stable, $\lim_{t\to\infty}f(t)=\lim_{s\to0}sF(s)$. Quickly gives steady-state values, like the steady-state error of a controller.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Solve $y''+3y'+2y=0$, $y(0)=1$, $y'(0)=0$.</p>
<p>Transform: $s^2Y-s+3(sY-1)+2Y=0\Rightarrow Y=\frac{s+3}{(s+1)(s+2)}=\frac{2}{s+1}-\frac{1}{s+2}$. So $y=2e^{-t}-e^{-2t}$. Poles at $-1,-2$: stable, no oscillation.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find $\mathcal L\{3e^{-2t}\sin4t\}$.</p><details><summary>Show solution</summary><p>$\frac{12}{(s+2)^2+16}$.</p></details></div>
<div class="prob"><p>Invert $\frac{5}{s(s+5)}$.</p><details><summary>Show solution</summary><p>$\frac1s-\frac{1}{s+5}$: $1-e^{-5t}$. Step response of a first-order system with time constant 0.2.</p></details></div>
<div class="prob"><p>Is $G(s)=\frac{1}{s^2-s+4}$ stable?</p><details><summary>Show solution</summary><p>Poles $\frac{1\pm i\sqrt{15}}{2}$, real part $+\frac12$: unstable, growing oscillation.</p></details></div>
<div class="prob"><p>An RC circuit has $G(s)=\frac{1}{RCs+1}$. Steady-state output for a unit step input?</p><details><summary>Show solution</summary><p>$\lim_{s\to0}s\cdot\frac1s\cdot G(s)=1$.</p></details></div>
<div class="prob"><p>A unity feedback loop has plant $G=\frac{K}{s+1}$. Closed-loop transfer function and its pole?</p><details><summary>Show solution</summary><p>$\frac{K}{s+1+K}$; pole at $-(1+K)$. Higher gain makes it faster.</p></details></div>
</div>
''', ['d1-32', 'd1-37'])

add('d1-39', 'Advanced', r'''
<p>Tensors generalise scalars, vectors and matrices to any number of indices, with rules for how their components change when you change coordinates. They're the language of stress in materials, general relativity, continuum mechanics, and (in a looser sense) the multi-dimensional arrays that deep learning frameworks are named after.</p>

<h2>Core ideas</h2>
<h3>Two meanings of "tensor"</h3>
<p><b>In ML and programming,</b> a tensor is just an $n$-dimensional array: a batch of RGB images is a 4D tensor of shape (batch, channel, height, width). Operations are broadcasting, reshaping and contractions.</p>
<p><b>In physics and geometry,</b> a tensor is a quantity that exists independently of coordinates; its components transform in a specific way when you rotate or change coordinates. That's what guarantees physical laws written with tensors look the same in every frame.</p>

<h3>Rank (order) and examples</h3>
<ul><li>Order 0: scalar (temperature, mass).</li>
<li>Order 1: vector (velocity, force).</li>
<li>Order 2: matrix-like. The <b>stress tensor</b> $\sigma_{ij}$ gives the force per area in direction $i$ on a surface with normal $j$; the inertia tensor; the conductivity of an anisotropic crystal.</li>
<li>Order 4: the elasticity tensor $C_{ijkl}$ linking stress to strain, $\sigma_{ij}=C_{ijkl}\varepsilon_{kl}$; the Riemann curvature tensor.</li></ul>

<h3>Index notation and Einstein summation</h3>
<p>Repeated indices are summed: $a_ib_i=\sum_ia_ib_i$ (dot product); $A_{ij}x_j$ is matrix-vector multiplication; $A_{ik}B_{kj}$ is matrix multiplication; $A_{ii}$ is the trace. Two special symbols:</p>
<ul><li>Kronecker delta $\delta_{ij}$: 1 if $i=j$, else 0 (the identity).</li>
<li>Levi-Civita $\varepsilon_{ijk}$: $+1$ for even permutations of (1,2,3), $-1$ for odd, 0 if any index repeats. Then $(\mathbf a\times\mathbf b)_i=\varepsilon_{ijk}a_jb_k$.</li></ul>
<p>The identity $\varepsilon_{ijk}\varepsilon_{imn}=\delta_{jm}\delta_{kn}-\delta_{jn}\delta_{km}$ proves most vector-calculus identities in a few lines. NumPy and PyTorch implement this notation directly: <code>np.einsum('ik,kj-&gt;ij', A, B)</code>.</p>

<h3>Transformation rules</h3>
<p>Under a rotation $R$, vectors transform as $v'_i=R_{ij}v_j$ and order-2 tensors as $T'_{ij}=R_{ik}R_{jl}T_{kl}$, i.e. $T'=RTR^T$. Contracting all indices gives a scalar that every observer agrees on (an invariant): the trace of the stress tensor relates to pressure, and $\sigma_{ij}\sigma_{ij}$ appears in failure criteria.</p>

<h3>Covariant and contravariant, and the metric</h3>
<p>In curved or non-orthogonal coordinates, there are two kinds of components: upper indices (contravariant, like displacement $dx^\mu$) and lower indices (covariant, like the gradient $\partial_\mu\phi$). The <b>metric tensor</b> $g_{\mu\nu}$ defines distances, $ds^2=g_{\mu\nu}dx^\mu dx^\nu$, and raises and lowers indices. In special relativity $g=\text{diag}(-1,1,1,1)$; in general relativity it's the gravitational field itself.</p>

<h3>Tensor calculus</h3>
<p>Ordinary derivatives of tensor components aren't tensors in curved coordinates, because the basis vectors themselves change from point to point. The <b>covariant derivative</b> $\nabla_\mu$ adds correction terms (Christoffel symbols) to fix this. Curvature measures whether covariant derivatives commute, and Einstein's field equations $G_{\mu\nu}=8\pi GT_{\mu\nu}/c^4$ relate curvature to energy and momentum.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Prove $\mathbf a\times(\mathbf b\times\mathbf c)=\mathbf b(\mathbf a\cdot\mathbf c)-\mathbf c(\mathbf a\cdot\mathbf b)$.</p>
<p>$[\mathbf a\times(\mathbf b\times\mathbf c)]_i=\varepsilon_{ijk}a_j\varepsilon_{kmn}b_mc_n=\varepsilon_{kij}\varepsilon_{kmn}a_jb_mc_n=(\delta_{im}\delta_{jn}-\delta_{in}\delta_{jm})a_jb_mc_n=b_ia_jc_j-c_ia_jb_j$. ∎</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Write $\mathbf x^TA\mathbf x$ in index notation.</p><details><summary>Show solution</summary><p>$x_iA_{ij}x_j$.</p></details></div>
<div class="prob"><p>Evaluate $\delta_{ii}$ in 3D and $\delta_{ij}\delta_{jk}$.</p><details><summary>Show solution</summary><p>3; $\delta_{ik}$.</p></details></div>
<div class="prob"><p>Write the <code>einsum</code> string for a batched matrix multiply of shapes (b,i,k) and (b,k,j).</p><details><summary>Show solution</summary><p><code>'bik,bkj-&gt;bij'</code>.</p></details></div>
<div class="prob"><p>A stress tensor is $\begin{pmatrix}50&amp;30\\30&amp;-10\end{pmatrix}$ MPa. Find the principal stresses.</p><details><summary>Show solution</summary><p>Eigenvalues: $\lambda^2-40\lambda-1400=0\Rightarrow\lambda=20\pm\sqrt{400+1400}=20\pm42.4$: 62.4 and −22.4 MPa.</p></details></div>
</div>
''', ['d1-20', 'd1-17'])

add('d1-40', 'Advanced', r'''
<p>Real analysis rebuilds calculus with full rigour: what real numbers are, when limits exist, when you can swap a limit and an integral. Measure theory generalises "length" and "area" so you can integrate far wilder functions, and it's the foundation of modern probability theory. You need this for serious work in probability, stochastic processes, functional analysis and theoretical machine learning.</p>

<h2>Core ideas</h2>
<h3>The real numbers and completeness</h3>
<p>The rationals have gaps ($\sqrt2$ is missing). The reals fill them. The <b>completeness axiom</b>: every non-empty set bounded above has a least upper bound (supremum). Everything in calculus depends on it: the intermediate value theorem, existence of maxima, convergence of monotone bounded sequences.</p>

<h3>Sequences, Cauchy sequences and compactness</h3>
<ul><li>A sequence is <b>Cauchy</b> if its terms get arbitrarily close to <em>each other</em>. In $\mathbb R$, Cauchy ⇔ convergent; this lets you prove convergence without knowing the limit.</li>
<li><b>Bolzano–Weierstrass:</b> every bounded sequence has a convergent subsequence.</li>
<li>A subset of $\mathbb R^n$ is <b>compact</b> iff closed and bounded (Heine–Borel). Continuous functions on compact sets attain their max and min: the theorem that guarantees optimisation problems have solutions.</li></ul>

<h3>Uniform convergence</h3>
<p>Functions $f_n\to f$ <b>pointwise</b> if each $f_n(x)\to f(x)$. Not enough: $x^n$ on $[0,1]$ converges pointwise to a discontinuous function. <b>Uniform</b> convergence ($\sup_x|f_n-f|\to0$) preserves continuity and lets you swap limits with integrals. This is why "differentiate a power series term by term" is allowed inside its radius of convergence.</p>

<h3>Why we need measure theory</h3>
<p>The Riemann integral fails for functions like the indicator of the rationals on $[0,1]$ (1 on rationals, 0 on irrationals): upper and lower sums never meet. It also handles limits badly. Lebesgue's idea: instead of slicing the <em>domain</em> into intervals, slice the <em>range</em> and ask how big the set is where $f$ takes each range of values. That requires measuring the size of complicated sets.</p>

<h3>Measures</h3>
<p>A <b>σ-algebra</b> is a collection of "measurable" subsets closed under complements and countable unions. A <b>measure</b> $\mu$ assigns a non-negative size to each, with countable additivity: $\mu(\bigcup A_i)=\sum\mu(A_i)$ for disjoint sets. Lebesgue measure extends length; the rationals have measure 0 (countable sets are "negligible"), so the indicator of the rationals integrates to 0. "Almost everywhere" means "except on a set of measure zero".</p>
<p>Not every set can be measured consistently (the Vitali set, the Banach–Tarski paradox); that's why σ-algebras are needed.</p>

<h3>The convergence theorems</h3>
<ul><li><b>Monotone convergence:</b> if $0\le f_n\uparrow f$, then $\int f_n\to\int f$.</li>
<li><b>Dominated convergence:</b> if $f_n\to f$ almost everywhere and $|f_n|\le g$ with $\int g&lt;\infty$, then $\int f_n\to\int f$. The most used theorem in analysis; it justifies differentiating under the integral sign.</li>
<li><b>Fubini–Tonelli:</b> conditions for swapping the order of integration.</li></ul>

<h3>Probability is measure theory</h3>
<p>A probability space is $(\Omega,\mathcal F,P)$ with $P(\Omega)=1$. A random variable is a measurable function; expectation is a Lebesgue integral $E[X]=\int X\,dP$. A density is a Radon–Nikodym derivative of one measure with respect to another. This framework handles discrete, continuous and mixed distributions, and infinite sequences of coin flips, all at once, and makes stochastic calculus possible.</p>

<h3>$L^p$ spaces</h3>
<p>$L^p$ is the space of functions with $\int|f|^p&lt;\infty$. $L^2$ (square-integrable functions) is a Hilbert space, the setting for Fourier analysis and quantum mechanics.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Let $f_n=n\cdot\mathbf 1_{(0,1/n)}$ on $[0,1]$: a spike of height $n$ and width $1/n$. Does $\lim\int f_n=\int\lim f_n$?</p>
<p>For every fixed $x$, eventually $1/n&lt;x$, so $f_n(x)\to0$: the pointwise limit is 0 and its integral is 0. But $\int f_n=n\cdot\frac1n=1$ for every $n$. So $\lim\int f_n=1\ne0$. Dominated convergence doesn't apply because no single integrable $g$ sits above all the spikes ($\sup_nf_n(x)\approx1/x$, which isn't integrable near 0). Swapping a limit and an integral always needs justification.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What is $\sup\{1-1/n:n\in\mathbb N\}$? Is it attained?</p><details><summary>Show solution</summary><p>1; not attained.</p></details></div>
<div class="prob"><p>What is the Lebesgue measure of the Cantor set?</p><details><summary>Show solution</summary><p>Removed lengths: $\frac13+\frac29+\frac4{27}+\dots=\frac{1/3}{1-2/3}=1$. So the Cantor set has measure 0, yet it's uncountable.</p></details></div>
<div class="prob"><p>Does $f_n(x)=x/n$ converge uniformly on $\mathbb R$? On $[0,1]$?</p><details><summary>Show solution</summary><p>On $\mathbb R$ no ($\sup|x/n|=\infty$). On $[0,1]$ yes ($\sup=1/n\to0$).</p></details></div>
<div class="prob"><p>Use dominated convergence to find $\lim\int_0^\infty e^{-x}\cos(x/n)\,dx$.</p><details><summary>Show solution</summary><p>Integrand → $e^{-x}$, dominated by $e^{-x}$ which is integrable. Limit $=\int_0^\infty e^{-x}dx=1$.</p></details></div>
</div>
''', ['d1-10', 'd1-29', 'd1-25'])

add('d1-41', 'Advanced', r'''
<p>Complex analysis is calculus for functions of a complex variable. Differentiability in the complex sense turns out to be an incredibly strong condition, and the resulting theory is beautiful and practical: it evaluates hard real integrals, analyses stability in control theory, models 2D fluid flow and electrostatics, and underpins Fourier and Laplace inversion.</p>

<h2>Core ideas</h2>
<h3>Holomorphic (analytic) functions</h3>
<p>$f(z)$ is complex-differentiable at $z_0$ if $\lim_{h\to0}\frac{f(z_0+h)-f(z_0)}{h}$ exists, where $h$ can approach 0 from <em>any</em> direction in the plane. Writing $f=u+iv$ with $z=x+iy$, this forces the <b>Cauchy–Riemann equations</b>:</p>
$$u_x=v_y,\qquad u_y=-v_x.$$
<p>Polynomials, $e^z$, $\sin z$ and $\log z$ (on a suitable domain) are holomorphic; $\bar z$ and $|z|$ are not.</p>

<h3>Consequences: rigidity</h3>
<ul><li>A function differentiable once is differentiable infinitely many times, and equals its Taylor series.</li>
<li>$u$ and $v$ are <b>harmonic</b> ($\nabla^2u=0$), so holomorphic functions solve Laplace's equation in 2D: ideal fluid flow, electrostatics, steady heat.</li>
<li>Holomorphic maps preserve angles (<b>conformal</b>). Used to map complicated domains to simple ones (the Joukowski map turns a circle into an aerofoil).</li>
<li>Liouville: a bounded function holomorphic on the whole plane is constant. One-line consequence: the fundamental theorem of algebra.</li></ul>

<h3>Contour integration</h3>
<p>Integrals along paths in the plane: $\int_\gamma f(z)\,dz=\int_a^bf(\gamma(t))\gamma'(t)\,dt$.</p>
<p><b>Cauchy's theorem:</b> if $f$ is holomorphic inside and on a closed curve, $\oint f\,dz=0$. <b>Cauchy's integral formula:</b> $f(z_0)=\frac{1}{2\pi i}\oint\frac{f(z)}{z-z_0}dz$. The values on a boundary determine everything inside.</p>
<p>The key computation: $\oint_{|z|=1}\frac{dz}{z}=2\pi i$, while $\oint z^n\,dz=0$ for every other integer $n$.</p>

<h3>Laurent series, singularities and residues</h3>
<p>Near an isolated singularity, $f(z)=\sum_{n=-\infty}^\infty a_n(z-z_0)^n$. The coefficient $a_{-1}$ is the <b>residue</b>. Since only the $1/(z-z_0)$ term survives integration around the point:</p>
$$\oint_\gamma f\,dz=2\pi i\sum\text{Res}(f,z_k)\qquad\text{(residue theorem)}$$
<p>For a simple pole, $\text{Res}=\lim_{z\to z_0}(z-z_0)f(z)$. This turns many impossible-looking real integrals into a few lines of algebra.</p>

<h3>Applications</h3>
<ul><li>Evaluating integrals like $\int_{-\infty}^\infty\frac{dx}{1+x^2}$, $\int\frac{\cos x}{x^2+a^2}dx$, Fourier and Laplace inversions.</li>
<li><b>Control theory:</b> the Nyquist stability criterion is the argument principle (counting zeros and poles by how many times $f$ winds around 0).</li>
<li>Analytic continuation: the Riemann zeta function and the Riemann hypothesis.</li>
<li>Quantum field theory and signal processing use the poles of response functions as resonances.</li></ul>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Evaluate $\int_{-\infty}^\infty\frac{dx}{1+x^2}$ with residues.</p>
<p>Close the contour with a large upper semicircle (its contribution → 0). The only enclosed pole is $z=i$, with residue $\lim_{z\to i}\frac{z-i}{(z-i)(z+i)}=\frac{1}{2i}$. Integral $=2\pi i\cdot\frac1{2i}=\pi$. (Check: $[\arctan x]_{-\infty}^\infty=\pi$.)</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Check Cauchy–Riemann for $f(z)=z^2$.</p><details><summary>Show solution</summary><p>$u=x^2-y^2$, $v=2xy$. $u_x=2x=v_y$, $u_y=-2y=-v_x$. ✓</p></details></div>
<div class="prob"><p>Is $f(z)=\bar z$ holomorphic?</p><details><summary>Show solution</summary><p>$u=x$, $v=-y$: $u_x=1\ne v_y=-1$. No.</p></details></div>
<div class="prob"><p>Residue of $\frac{e^z}{z^2}$ at 0.</p><details><summary>Show solution</summary><p>$\frac{1+z+z^2/2+\cdots}{z^2}$; coefficient of $1/z$ is 1.</p></details></div>
<div class="prob"><p>$\oint_{|z|=2}\frac{dz}{z(z-1)}$.</p><details><summary>Show solution</summary><p>Residues: at 0, $-1$; at 1, $+1$. Sum 0, so the integral is 0.</p></details></div>
<div class="prob"><p>Evaluate $\int_{-\infty}^\infty\frac{dx}{(x^2+1)(x^2+4)}$.</p><details><summary>Show solution</summary><p>Upper poles $i$ and $2i$. Residues: $\frac{1}{2i\cdot3}$ and $\frac{1}{(-3)(4i)}$. Sum $\frac{1}{6i}-\frac{1}{12i}=\frac{1}{12i}$. Integral $=2\pi i\cdot\frac{1}{12i}=\frac\pi6$.</p></details></div>
</div>
''', ['d1-8', 'd1-17', 'd1-9'])

add('d1-42', 'Advanced', r'''
<p>Stochastic processes are random quantities evolving in time: stock prices, molecules jostled by thermal noise, gene expression bursts in single cells, queues at a server, neuron spikes. Stochastic calculus extends ordinary calculus to the extremely jagged paths of Brownian motion, and it underlies quantitative finance, diffusion models in generative AI, and models of noisy biological systems.</p>

<h2>Core ideas</h2>
<h3>Markov chains</h3>
<p>A process where the future depends only on the present state, not the history. Described by transition probabilities $P_{ij}$. Key questions: the <b>stationary distribution</b> $\pi=\pi P$ (an eigenvector!), how fast it's reached (the spectral gap), and hitting times. Applications: PageRank, DNA sequence models, hidden Markov models for gene finding, and <b>MCMC</b> (Markov chain Monte Carlo), which designs a chain whose stationary distribution is a Bayesian posterior you want to sample.</p>

<h3>Poisson processes</h3>
<p>Events at random times with constant rate $\lambda$: counts in an interval are Poisson, gaps are exponential. Radioactive decays, mutations along a genome, customer arrivals. Generalisations (birth–death processes, the Gillespie algorithm) simulate chemical reactions molecule by molecule, essential when copy numbers are small, as in gene expression.</p>

<h3>Random walks and Brownian motion</h3>
<p>Take a random walk with tiny steps and rescale: you get <b>Brownian motion</b> $W_t$ (the Wiener process). Defining properties: $W_0=0$; independent increments; $W_t-W_s\sim N(0,t-s)$; continuous paths. Its typical displacement grows like $\sqrt t$, not $t$, which is the signature of diffusion. Einstein used this in 1905 to prove atoms exist. Paths are continuous everywhere but differentiable nowhere.</p>

<h3>Stochastic differential equations</h3>
$$dX_t=\mu(X_t,t)\,dt+\sigma(X_t,t)\,dW_t$$
<p>Drift plus noise. Examples: the <b>Ornstein–Uhlenbeck</b> process $dX=-\theta X\,dt+\sigma\,dW$ (noise with a restoring force: velocity of a particle in a fluid, mean-reverting interest rates); <b>geometric Brownian motion</b> $dS=\mu S\,dt+\sigma S\,dW$ (stock prices in Black–Scholes); Langevin dynamics for molecular simulation.</p>

<h3>Itô's lemma: why ordinary calculus breaks</h3>
<p>Because $dW\sim\sqrt{dt}$, the term $(dW)^2$ is of order $dt$, not negligible. Taylor-expanding $f(X_t)$ to second order and using $(dW)^2=dt$:</p>
$$df=\left(f'\mu+\tfrac12f''\sigma^2\right)dt+f'\sigma\,dW.$$
<p>The extra $\frac12f''\sigma^2$ term is the whole difference from ordinary calculus. Applied to $\ln S$ for geometric Brownian motion, it shows the typical growth rate is $\mu-\sigma^2/2$, not $\mu$: volatility drags down long-run growth.</p>

<h3>Fokker–Planck: from paths to densities</h3>
<p>The probability density $p(x,t)$ of an SDE obeys a deterministic PDE, $p_t=-\partial_x(\mu p)+\frac12\partial_{xx}(\sigma^2p)$. Pure noise gives the heat equation.</p>

<h3>Diffusion models</h3>
<p>Image generators like Stable Diffusion define a forward SDE that gradually turns images into noise, then train a neural network to approximate the <b>score</b> $\nabla\log p$, which lets them run the process in reverse, turning noise into images. That's stochastic calculus at the heart of generative AI.</p>

<h3>Simulating</h3>
<p>Euler–Maruyama: $X_{n+1}=X_n+\mu\Delta t+\sigma\sqrt{\Delta t}\,Z_n$ with $Z_n\sim N(0,1)$. Note the $\sqrt{\Delta t}$.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A pollen grain has diffusion coefficient $D=0.5\,\mu\text{m}^2/\text{s}$. How far does it typically move in 1 minute in 1D?</p>
<p>$\langle x^2\rangle=2Dt=60\,\mu\text{m}^2$, so RMS displacement $\approx7.7\,\mu$m. To go 10 times farther takes 100 times longer, which is why cells need active transport over long distances.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 2-state chain: from A stay with prob 0.7, from B stay with prob 0.6. Stationary distribution?</p><details><summary>Show solution</summary><p>Balance: $0.3\pi_A=0.4\pi_B$, so $\pi=(4/7,3/7)$.</p></details></div>
<div class="prob"><p>Use Itô's lemma on $f=W_t^2$.</p><details><summary>Show solution</summary><p>$\mu=0,\sigma=1$: $d(W^2)=dt+2W\,dW$. So $E[W_t^2]=t$, consistent with variance $t$.</p></details></div>
<div class="prob"><p>A stock has $\mu=8\%$, $\sigma=30\%$ per year. Median long-run growth rate?</p><details><summary>Show solution</summary><p>$\mu-\sigma^2/2=0.08-0.045=3.5\%$ per year.</p></details></div>
<div class="prob"><p>Write one Euler–Maruyama step for the OU process with $\theta=2,\sigma=1,\Delta t=0.01$, $X=1$, $Z=0.5$.</p><details><summary>Show solution</summary><p>$1-2(1)(0.01)+1\cdot0.1\cdot0.5=1-0.02+0.05=1.03$.</p></details></div>
</div>
''', ['d1-25', 'd1-32', 'd1-40'])

add('d1-43', 'Advanced', r'''
<p>Functional analysis is linear algebra in infinite dimensions: the "vectors" are functions and the "matrices" are operators like differentiation or integration. Variational methods find functions that minimise a quantity (an integral). Together they're the rigorous foundation of quantum mechanics, PDE theory, finite element methods, optimal control and much of theoretical machine learning.</p>

<h2>Core ideas</h2>
<h3>Function spaces</h3>
<ul><li><b>Normed space:</b> a vector space with a length $\|f\|$ (e.g. $\|f\|_\infty=\sup|f|$, or $\|f\|_2=\sqrt{\int|f|^2}$).</li>
<li><b>Banach space:</b> a complete normed space (Cauchy sequences converge). Examples: $C[a,b]$ with the sup norm, $L^p$.</li>
<li><b>Hilbert space:</b> a complete inner product space, like $L^2$. Geometry works as in $\mathbb R^n$: orthogonality, projections, Pythagoras, orthonormal bases (Fourier series are expansions in an orthonormal basis of $L^2$).</li></ul>
<p>In infinite dimensions, subtle things change: closed and bounded no longer implies compact, and not all norms are equivalent, so the choice of space matters.</p>

<h3>Operators</h3>
<p>A linear operator maps functions to functions: $\frac{d}{dx}$, $\nabla^2$, integration against a kernel $(Kf)(x)=\int k(x,y)f(y)dy$. Bounded operators are continuous. Differentiation is <b>unbounded</b> ($\sin nx$ has norm 1 but derivative of norm $\sim n$), which is why PDEs need careful treatment.</p>
<p><b>Self-adjoint</b> operators ($\langle Af,g\rangle=\langle f,Ag\rangle$) are the infinite-dimensional symmetric matrices. The <b>spectral theorem</b> carries over: they have real spectra and orthogonal eigenfunctions. In quantum mechanics, observables are self-adjoint operators on a Hilbert space and measurement outcomes are their eigenvalues. $-\frac{d^2}{dx^2}$ on $[0,\pi]$ with zero boundary values has eigenfunctions $\sin nx$ and eigenvalues $n^2$: the basis of the heat and wave equation solutions.</p>

<h3>Key theorems</h3>
<ul><li><b>Riesz representation:</b> every continuous linear functional on a Hilbert space is an inner product with some fixed element. (Basis of the bra–ket notation.)</li>
<li><b>Lax–Milgram:</b> guarantees weak solutions of elliptic PDEs exist; the foundation of the finite element method.</li>
<li><b>Banach fixed-point theorem:</b> a contraction has a unique fixed point and iteration finds it. Proves ODE existence and the convergence of value iteration in reinforcement learning.</li></ul>

<h3>Calculus of variations</h3>
<p>Find the function $y(x)$ that minimises a <b>functional</b> $J[y]=\int_a^bL(x,y,y')\,dx$. Perturb $y\to y+\varepsilon\eta$ and require the first-order change to vanish for every $\eta$. Integration by parts gives the <b>Euler–Lagrange equation</b>:</p>
$$\frac{\partial L}{\partial y}-\frac{d}{dx}\frac{\partial L}{\partial y'}=0.$$
<ul><li>Shortest path: $L=\sqrt{1+y'^2}$ gives $y''=0$, a straight line.</li>
<li>Brachistochrone (fastest slide under gravity): a cycloid.</li>
<li><b>Principle of least action:</b> with $L=T-V$ (kinetic minus potential energy), Euler–Lagrange gives Newton's laws. Lagrangian mechanics, field theory and general relativity are all formulated this way.</li>
<li>Soap films minimise area; light minimises travel time (Fermat's principle gives Snell's law).</li></ul>

<h3>Weak formulations and finite elements</h3>
<p>Instead of requiring $-u''=f$ pointwise, require $\int u'v'=\int fv$ for all test functions $v$. This weak form needs less smoothness, and restricting $u$ and $v$ to a finite basis of piecewise polynomials turns it into a matrix system $K\mathbf u=\mathbf f$. That's the finite element method used in structural engineering, heat transfer and electromagnetics.</p>

<h3>In machine learning</h3>
<p>Reproducing kernel Hilbert spaces underlie kernel methods and Gaussian processes. Neural operators learn maps between function spaces to solve PDEs fast. Variational inference minimises a functional over probability distributions.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Derive the equation of motion for a pendulum from the action.</p>
<p>$L=\frac12m\ell^2\dot\theta^2+mg\ell\cos\theta$. $\frac{\partial L}{\partial\theta}=-mg\ell\sin\theta$; $\frac{d}{dt}\frac{\partial L}{\partial\dot\theta}=m\ell^2\ddot\theta$. Euler–Lagrange: $\ddot\theta=-\frac g\ell\sin\theta$. No forces or free-body diagrams needed.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Is $\{\sin nx/\sqrt\pi\}$ orthonormal in $L^2[0,2\pi]$?</p><details><summary>Show solution</summary><p>Yes: $\int_0^{2\pi}\sin^2nx\,dx=\pi$, and different $n$ are orthogonal.</p></details></div>
<div class="prob"><p>Find the Euler–Lagrange equation for $J=\int(y'^2+y^2)dx$.</p><details><summary>Show solution</summary><p>$2y-\frac{d}{dx}(2y')=0\Rightarrow y''=y$: $y=Ae^x+Be^{-x}$.</p></details></div>
<div class="prob"><p>Show that $\frac{d}{dx}$ is not bounded on $L^2[0,2\pi]$.</p><details><summary>Show solution</summary><p>$f_n=\sin nx/\sqrt\pi$ has norm 1, derivative $n\cos nx/\sqrt\pi$ has norm $n\to\infty$. No constant $C$ with $\|f'\|\le C\|f\|$.</p></details></div>
<div class="prob"><p>Show the eigenvalues of a self-adjoint operator are real.</p><details><summary>Show solution</summary><p>$\lambda\langle f,f\rangle=\langle Af,f\rangle=\langle f,Af\rangle=\bar\lambda\langle f,f\rangle$, so $\lambda=\bar\lambda$.</p></details></div>
</div>
''', ['d1-21', 'd1-40', 'd1-33'])
