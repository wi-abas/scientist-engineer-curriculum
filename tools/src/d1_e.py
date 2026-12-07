L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-33', 'Advanced', r'''
<p>Partial differential equations (PDEs) govern quantities that vary in both space and time: heat in a metal rod, vibrations of a drum, pressure in air, electric potential, concentration of a diffusing drug, the quantum wavefunction, airflow over a wing. Three equations cover a surprising amount of physics.</p>

<h2>Prerequisites</h2>
<p>ODEs, partial derivatives, the Laplacian $\nabla^2$, and Fourier series (it helps to read that lesson alongside this one).</p>

<h2>Core ideas</h2>
<h3>The big three</h3>
<table><tr><th>Equation</th><th>Form</th><th>Behaviour</th></tr>
<tr><td>Heat / diffusion (parabolic)</td><td>$u_t=\alpha\nabla^2u$</td><td>smooths out; information spreads instantly but fades</td></tr>
<tr><td>Wave (hyperbolic)</td><td>$u_{tt}=c^2\nabla^2u$</td><td>propagates at finite speed $c$ without smoothing</td></tr>
<tr><td>Laplace / Poisson (elliptic)</td><td>$\nabla^2u=0$ or $=f$</td><td>steady states; each value is the average of its surroundings</td></tr></table>
<p>Read $\nabla^2u$ as "neighbourhood average minus value". The heat equation says: a point warms if its neighbours are warmer on average. That single idea explains why diffusion smooths, why soap films are minimal surfaces, and why the Laplacian appears in so many places.</p>

<h3>Deriving the heat equation</h3>
<p>Fourier's law: heat flows from hot to cold, flux $\mathbf q=-k\nabla u$. Conservation of energy in a small volume: $\rho c\,u_t=-\nabla\cdot\mathbf q=k\nabla^2u$. Same structure for diffusion of molecules (Fick's law) and for probability in a random walk. Most PDEs come from <b>conservation law + constitutive law</b>.</p>

<h3>Boundary and initial conditions</h3>
<p>A PDE alone has infinitely many solutions. You need initial conditions (for time-dependent problems) and boundary conditions: <b>Dirichlet</b> (fix the value, like an edge held at 0 °C), <b>Neumann</b> (fix the flux, like an insulated edge with $\partial u/\partial n=0$), or periodic. A well-posed problem has exactly one solution that depends continuously on the data.</p>

<h3>Separation of variables</h3>
<p>For $u_t=\alpha u_{xx}$ on $0&lt;x&lt;L$ with $u=0$ at both ends, try $u=X(x)T(t)$. Then $\frac{T'}{\alpha T}=\frac{X''}{X}=-\lambda$, a constant (left depends only on $t$, right only on $x$). The boundary conditions force $X_n=\sin\frac{n\pi x}{L}$, $\lambda_n=\left(\frac{n\pi}{L}\right)^2$, and $T_n=e^{-\alpha\lambda_nt}$. So</p>
$$u(x,t)=\sum_{n=1}^\infty b_n\sin\frac{n\pi x}{L}\,e^{-\alpha(n\pi/L)^2t}$$
<p>with $b_n$ the Fourier sine coefficients of the initial temperature. High-frequency wiggles (large $n$) decay fastest, which is exactly "smoothing". For the wave equation, the time part is $\cos$ and $\sin$ instead: standing waves, harmonics of a guitar string.</p>

<h3>Other famous PDEs</h3>
<ul><li><b>Schrödinger:</b> $i\hbar\psi_t=-\frac{\hbar^2}{2m}\nabla^2\psi+V\psi$. A wave equation with complex values.</li>
<li><b>Navier–Stokes:</b> fluid motion; nonlinear, and whether smooth solutions always exist in 3D is a million-dollar open problem.</li>
<li><b>Maxwell's equations:</b> combine to give wave equations for light.</li>
<li><b>Reaction–diffusion:</b> $u_t=D\nabla^2u+f(u)$. Turing patterns (animal stripes and spots), nerve impulses, spreading of species.</li>
<li><b>Black–Scholes:</b> option pricing, a heat equation in disguise.</li></ul>

<h3>Numerical methods</h3>
<ul><li><b>Finite differences:</b> replace derivatives with differences on a grid, $u_{xx}\approx\frac{u_{i+1}-2u_i+u_{i-1}}{\Delta x^2}$. Simple; explicit time-stepping of the heat equation is stable only if $\alpha\Delta t/\Delta x^2\le\tfrac12$.</li>
<li><b>Finite elements (FEM):</b> split complex geometry into small elements. The standard in structural, thermal and electromagnetic engineering.</li>
<li><b>Finite volumes:</b> conserve fluxes exactly; standard in fluid dynamics (CFD).</li>
<li><b>Spectral methods:</b> expand in Fourier modes; very accurate for smooth periodic problems.</li></ul>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A rod of length $\pi$ starts at $u(x,0)=\sin x+0.5\sin3x$ with ends held at 0 and $\alpha=1$. Find $u(x,t)$.</p>
<p>It's already a sum of modes: $u=e^{-t}\sin x+0.5e^{-9t}\sin3x$. After $t=0.5$, the second mode has shrunk by a factor $e^{-4.5}\approx0.011$ versus $e^{-0.5}\approx0.61$ for the first: the sharp features vanish first.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Verify that $u=f(x-ct)+g(x+ct)$ solves $u_{tt}=c^2u_{xx}$ (d'Alembert).</p><details><summary>Show solution</summary><p>$u_{tt}=c^2f''+c^2g''$, $u_{xx}=f''+g''$. Equal after multiplying by $c^2$. Two shapes travelling left and right at speed $c$.</p></details></div>
<div class="prob"><p>What is the steady-state temperature in a rod with $u(0)=10$, $u(L)=50$?</p><details><summary>Show solution</summary><p>Steady: $u_{xx}=0$, so linear: $u=10+40x/L$.</p></details></div>
<div class="prob"><p>Classify $u_t=u_{xx}$, $u_{xx}+u_{yy}=0$, $u_{tt}=u_{xx}$.</p><details><summary>Show solution</summary><p>Parabolic, elliptic, hyperbolic.</p></details></div>
<div class="prob"><p>A guitar string of length 0.65 m has wave speed 400 m/s. What's its fundamental frequency?</p><details><summary>Show solution</summary><p>Modes $\sin(n\pi x/L)\cos(n\pi ct/L)$; $f_1=\frac{c}{2L}\approx308$ Hz.</p></details></div>
<div class="prob"><p>For explicit finite differences with $\alpha=10^{-4}$ m²/s and $\Delta x=1$ mm, what's the largest stable time step?</p><details><summary>Show solution</summary><p>$\Delta t\le\frac{\Delta x^2}{2\alpha}=\frac{10^{-6}}{2\times10^{-4}}=5$ ms.</p></details></div>
</div>
''', ['d1-32', 'd1-17'])

add('d1-36', 'Advanced', r'''
<p>Information theory, founded by Claude Shannon in 1948, measures information precisely. It sets the limits of data compression and communication, and its quantities (entropy, cross-entropy, KL divergence, mutual information) are everywhere in machine learning, statistical physics and neuroscience.</p>

<h2>Core ideas</h2>
<h3>Surprise and entropy</h3>
<p>The information in an outcome of probability $p$ is $-\log_2p$ bits: rare events are more surprising. A fair coin flip carries 1 bit; a 1-in-1024 event carries 10. <b>Entropy</b> is the average surprise:</p>
$$H(X)=-\sum_xp(x)\log_2p(x)$$
<p>It's maximised by the uniform distribution ($\log_2n$ bits for $n$ outcomes) and zero when the outcome is certain. A biased coin with $p=0.9$ has $H\approx0.47$ bits.</p>

<h3>Source coding: the compression limit</h3>
<p>Shannon proved you can't losslessly compress data below $H$ bits per symbol on average, and you can get arbitrarily close. Huffman and arithmetic coding approach the limit by giving frequent symbols short codes. English text has about 1–1.5 bits of entropy per character given context, which is why it compresses well. A language model's predictive power is literally its compression ability.</p>

<h3>Cross-entropy and KL divergence</h3>
<p>If the true distribution is $p$ but you code (or predict) with $q$:</p>
$$H(p,q)=-\sum p\log q\qquad D_{KL}(p\|q)=\sum p\log\frac pq=H(p,q)-H(p)\ge0$$
<p>KL divergence is the extra cost of using the wrong model; it's zero only if $q=p$, and it's not symmetric. <b>Training a classifier with cross-entropy loss is minimising KL divergence</b> from the true labels to the model's predictions, equivalent to maximum likelihood. Variational autoencoders and RLHF in language models both use KL terms explicitly.</p>

<h3>Mutual information</h3>
$$I(X;Y)=H(X)-H(X\mid Y)$$
<p>How much knowing $Y$ reduces uncertainty about $X$. Unlike correlation, it catches any kind of dependence, nonlinear included, and it's zero iff independent. Used for feature selection, in neuroscience (how much a neuron's spikes tell you about a stimulus), and in genetics.</p>

<h3>Channel capacity</h3>
<p>A noisy channel has a capacity $C$ (bits per use). Shannon's noisy-channel theorem: below $C$ you can communicate with arbitrarily small error using clever error-correcting codes; above $C$ you can't. For a bandwidth-limited channel with Gaussian noise, $C=B\log_2(1+\text{SNR})$, the Shannon–Hartley law that sets the limits of Wi-Fi and 5G.</p>

<h3>Links to physics</h3>
<p>Shannon's entropy has the same form as Gibbs' entropy in statistical mechanics, $S=-k_B\sum p_i\ln p_i$. Landauer's principle: erasing one bit costs at least $k_BT\ln2$ of energy. Information is physical.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A DNA position is A, C, G, T with probabilities 0.5, 0.25, 0.125, 0.125. Entropy? Design an optimal code.</p>
<p>$H=0.5(1)+0.25(2)+0.125(3)+0.125(3)=1.75$ bits. Code: A=0, C=10, G=110, T=111. Average length $=1.75$, exactly hitting the limit. (Sequence logos in bioinformatics show $2-H$ as the information content of each position.)</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Entropy of a fair 8-sided die?</p><details><summary>Show solution</summary><p>$\log_28=3$ bits.</p></details></div>
<div class="prob"><p>True label distribution $p=(1,0,0)$; model predicts $q=(0.7,0.2,0.1)$. Cross-entropy (natural log)?</p><details><summary>Show solution</summary><p>$-\ln0.7\approx0.357$ nats. That's the per-example loss a classifier minimises.</p></details></div>
<div class="prob"><p>Compute $D_{KL}(p\|q)$ and $D_{KL}(q\|p)$ for $p=(0.5,0.5)$, $q=(0.9,0.1)$ in bits.</p><details><summary>Show solution</summary><p>$p\|q$: $0.5\log_2\frac{0.5}{0.9}+0.5\log_2\frac{0.5}{0.1}=-0.424+1.161=0.737$. $q\|p$: $0.9\log_21.8+0.1\log_20.2=0.763-0.232=0.531$. Not symmetric.</p></details></div>
<div class="prob"><p>A channel has 1 MHz bandwidth and SNR of 15. Capacity?</p><details><summary>Show solution</summary><p>$10^6\log_216=4$ Mbit/s.</p></details></div>
</div>
''', ['d1-25', 'd1-7'])
