L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-29', 'Core', r'''
<p>Discrete mathematics studies things you can count rather than measure: true/false values, integers, sets, graphs, algorithms. It's the mathematics of computer science, and logic is the foundation for every proof you'll ever write.</p>

<h2>Core ideas</h2>
<h3>Propositional logic</h3>
<p>Statements combine with $\neg$ (not), $\land$ (and), $\lor$ (or), $\to$ (implies), $\leftrightarrow$ (iff). Truth tables define them. The one people get wrong: $P\to Q$ is false only when $P$ is true and $Q$ false. "If it rains, the ground is wet" isn't broken by a sunny day.</p>
<ul><li><b>Contrapositive:</b> $P\to Q\equiv\neg Q\to\neg P$ (always equivalent).</li>
<li><b>Converse:</b> $Q\to P$ (not equivalent; a classic fallacy).</li>
<li><b>De Morgan:</b> $\neg(P\land Q)\equiv\neg P\lor\neg Q$ and $\neg(P\lor Q)\equiv\neg P\land\neg Q$. You'll use these in every <code>if</code> statement you simplify.</li></ul>

<h3>Predicate logic</h3>
<p>Quantifiers: $\forall x$ (for all) and $\exists x$ (there exists). Negation swaps them: $\neg\forall x\,P(x)\equiv\exists x\,\neg P(x)$. Order matters: $\forall x\,\exists y\,(y&gt;x)$ is true for integers; $\exists y\,\forall x\,(y&gt;x)$ is false.</p>

<h3>Sets and functions</h3>
<p>Union, intersection, complement, Cartesian product $A\times B$, power set (all subsets, $2^{|A|}$ of them). A function is <b>injective</b> (one-to-one), <b>surjective</b> (onto), or both (<b>bijective</b>, so invertible). Bijections are how you prove two sets have the same size, including infinite ones: there are as many even numbers as integers, but strictly more real numbers than integers (Cantor's diagonal argument).</p>

<h3>Proof techniques</h3>
<ul><li><b>Direct:</b> assume $P$, derive $Q$.</li>
<li><b>Contrapositive:</b> assume $\neg Q$, derive $\neg P$.</li>
<li><b>Contradiction:</b> assume the opposite, derive something impossible. Classic: $\sqrt2$ is irrational.</li>
<li><b>Induction:</b> prove a base case $P(1)$ and that $P(k)\Rightarrow P(k+1)$. Then $P(n)$ holds for all $n$, like dominoes. It's the mathematical twin of recursion and loop invariants.</li>
<li><b>Counterexample:</b> one case disproves a "for all" claim.</li></ul>

<h3>Relations</h3>
<p>An <b>equivalence relation</b> (reflexive, symmetric, transitive) partitions a set into classes: "same remainder mod 5" or "same connected component". A <b>partial order</b> (reflexive, antisymmetric, transitive) like "is a prerequisite of" can be topologically sorted, which is how build systems and this curriculum's study order work.</p>

<h3>Boolean algebra</h3>
<p>Logic with 0 and 1 is the algebra of digital circuits: AND, OR and NOT gates, simplified with De Morgan's laws and Karnaugh maps. Every CPU is built from it.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Prove $1+2+\dots+n=\frac{n(n+1)}{2}$ by induction.</p>
<p>Base: $n=1$: $1=1$. Step: assume true for $k$. Then $1+\dots+k+(k+1)=\frac{k(k+1)}{2}+(k+1)=\frac{(k+1)(k+2)}{2}$, which is the formula for $k+1$. ∎</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Negate: "Every student passed some exam."</p><details><summary>Show solution</summary><p>$\neg\forall s\,\exists e\,P(s,e)\equiv\exists s\,\forall e\,\neg P(s,e)$: "Some student failed every exam."</p></details></div>
<div class="prob"><p>Prove $\sqrt2$ is irrational.</p><details><summary>Show solution</summary><p>Suppose $\sqrt2=p/q$ in lowest terms. Then $p^2=2q^2$, so $p$ is even, $p=2m$. Then $4m^2=2q^2\Rightarrow q^2=2m^2$, so $q$ is even too. Contradiction with lowest terms.</p></details></div>
<div class="prob"><p>Simplify <code>not (x &gt; 0 and y &lt;= 5)</code>.</p><details><summary>Show solution</summary><p><code>x &lt;= 0 or y &gt; 5</code>.</p></details></div>
<div class="prob"><p>Prove by induction that $2^n&gt;n$ for all $n\ge1$.</p><details><summary>Show solution</summary><p>Base: $2&gt;1$. Step: $2^{k+1}=2\cdot2^k&gt;2k\ge k+1$ for $k\ge1$.</p></details></div>
<div class="prob"><p>Is "$x\sim y$ iff $|x-y|&lt;1$" an equivalence relation on the reals?</p><details><summary>Show solution</summary><p>No, not transitive: $0\sim0.6$ and $0.6\sim1.2$ but $0\not\sim1.2$.</p></details></div>
</div>
''', ['d1-2'])

add('d1-30', 'Core', r'''
<p>Combinatorics is the art of counting without listing. Graph theory studies networks of things and connections. Together they underpin algorithm design, probability, chemistry (molecular graphs), biology (protein interaction and gene regulatory networks), and logistics.</p>

<h2>Core ideas</h2>
<h3>Counting principles</h3>
<ul><li><b>Product rule:</b> $m$ choices then $n$ choices gives $mn$ outcomes. A DNA sequence of length 10: $4^{10}\approx10^6$.</li>
<li><b>Permutations</b> (order matters): $n!$ arrangements of $n$ items; $P(n,k)=\frac{n!}{(n-k)!}$.</li>
<li><b>Combinations</b> (order doesn't): $\binom nk=\frac{n!}{k!(n-k)!}$.</li>
<li><b>Stars and bars:</b> ways to put $n$ identical items into $k$ bins: $\binom{n+k-1}{k-1}$.</li>
<li><b>Inclusion–exclusion:</b> $|A\cup B\cup C|=\sum|A|-\sum|A\cap B|+|A\cap B\cap C|$.</li>
<li><b>Pigeonhole:</b> $n+1$ items in $n$ boxes means some box holds two. Simple but powerful.</li></ul>
<p><b>Binomial theorem:</b> $(a+b)^n=\sum_k\binom nka^kb^{n-k}$. Pascal's triangle builds the coefficients by $\binom nk=\binom{n-1}{k-1}+\binom{n-1}{k}$.</p>
<p>Combinatorial explosion is why brute force fails: 20 cities have $19!/2\approx6\times10^{16}$ tours, and a 100-residue protein has an astronomical number of conformations.</p>

<h3>Graphs</h3>
<p>A graph $G=(V,E)$ is vertices joined by edges, which may be directed or weighted. Represent it as an adjacency matrix or (for sparse graphs) adjacency lists. Vocabulary: degree, path, cycle, connected, tree (connected, no cycles, $|E|=|V|-1$), bipartite, DAG (directed acyclic graph).</p>
<p><b>Handshake lemma:</b> $\sum\deg(v)=2|E|$, so the number of odd-degree vertices is even.</p>

<h3>Classic problems and algorithms</h3>
<table><tr><th>Problem</th><th>Method</th></tr>
<tr><td>Reachability, connected components</td><td>BFS / DFS, $O(V+E)$</td></tr>
<tr><td>Shortest paths (non-negative weights)</td><td>Dijkstra</td></tr>
<tr><td>Minimum spanning tree (cheapest network connecting everything)</td><td>Kruskal, Prim</td></tr>
<tr><td>Ordering with dependencies</td><td>Topological sort of a DAG</td></tr>
<tr><td>Euler circuit (use every edge once)</td><td>Exists iff connected and all degrees even</td></tr>
<tr><td>Hamiltonian cycle, travelling salesman</td><td>NP-hard; heuristics</td></tr>
<tr><td>Graph colouring (scheduling, register allocation)</td><td>NP-hard in general</td></tr>
<tr><td>Maximum flow / matching</td><td>Ford–Fulkerson</td></tr></table>

<h3>Graphs in science</h3>
<p>Molecules are graphs (atoms and bonds), so graph neural networks predict molecular properties. Protein-interaction and metabolic networks, neural connectomes, citation networks and the internet are all graphs, and the network science lesson studies their large-scale structure. Genome assembly uses de Bruijn graphs and Eulerian paths.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>How many 5-card poker hands are a full house?</p>
<p>Choose the rank for three ($13$), its suits ($\binom43=4$), then the pair's rank ($12$) and suits ($\binom42=6$): $13\cdot4\cdot12\cdot6=3744$ out of $\binom{52}{5}=2{,}598{,}960$, about 0.14%.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How many ways to arrange the letters of BANANA?</p><details><summary>Show solution</summary><p>$\frac{6!}{3!\,2!}=60$.</p></details></div>
<div class="prob"><p>Coefficient of $x^3$ in $(2x-1)^6$?</p><details><summary>Show solution</summary><p>$\binom63(2)^3(-1)^3=20\cdot8\cdot(-1)=-160$.</p></details></div>
<div class="prob"><p>How many non-negative integer solutions to $a+b+c=10$?</p><details><summary>Show solution</summary><p>$\binom{12}{2}=66$.</p></details></div>
<div class="prob"><p>A graph has 10 vertices and 3 connected components, and is a forest (no cycles). How many edges?</p><details><summary>Show solution</summary><p>Each tree has $|V_i|-1$ edges: $10-3=7$.</p></details></div>
<div class="prob"><p>Prove that in any group of 6 people, some 3 are mutual friends or mutual strangers.</p><details><summary>Show solution</summary><p>Pick person A. Of the 5 others, by pigeonhole at least 3 are (say) friends of A. If any two of those are friends, they and A form a friendly triangle; otherwise those 3 are mutual strangers. (This is $R(3,3)=6$, a Ramsey number.)</p></details></div>
</div>
''', ['d1-29'])

add('d1-31', 'Core', r'''
<p>Number theory studies the integers: divisibility, primes, remainders. Once pure mathematics with no applications, it now secures the internet. RSA encryption, hash functions, checksums and random-number generators all rest on it.</p>

<h2>Core ideas</h2>
<h3>Divisibility, primes, and unique factorisation</h3>
<p>$a\mid b$ means $a$ divides $b$. A prime has exactly two divisors. The <b>fundamental theorem of arithmetic</b>: every integer > 1 factors into primes in exactly one way ($360=2^3\cdot3^2\cdot5$). There are infinitely many primes (Euclid: multiply any finite list together, add 1, and the result has a prime factor not on the list).</p>

<h3>GCD and the Euclidean algorithm</h3>
<p>$\gcd(a,b)=\gcd(b,\,a\bmod b)$, repeated until the remainder is 0. $\gcd(252,105)$: $252=2\cdot105+42$, $105=2\cdot42+21$, $42=2\cdot21+0$, so 21. It's one of the oldest algorithms and still one of the fastest, taking logarithmically many steps.</p>
<p><b>Bézout:</b> there are integers $x,y$ with $ax+by=\gcd(a,b)$. The extended Euclidean algorithm finds them, and that's how you compute modular inverses.</p>

<h3>Modular arithmetic</h3>
<p>$a\equiv b\pmod n$ means $n$ divides $a-b$: clock arithmetic. You can add, subtract and multiply freely mod $n$. Division is only possible by numbers coprime to $n$: the inverse of $a$ mod $n$ exists iff $\gcd(a,n)=1$.</p>
<p><b>Fast exponentiation:</b> compute $a^k\bmod n$ by repeated squaring in $O(\log k)$ steps, reducing at each step so numbers stay small. Python's <code>pow(a, k, n)</code> does this.</p>

<h3>Fermat and Euler</h3>
<p><b>Fermat's little theorem:</b> if $p$ is prime and $p\nmid a$, then $a^{p-1}\equiv1\pmod p$. <b>Euler's generalisation:</b> $a^{\varphi(n)}\equiv1\pmod n$ when $\gcd(a,n)=1$, where $\varphi(n)$ counts the numbers up to $n$ coprime to $n$. For $n=pq$, $\varphi(n)=(p-1)(q-1)$.</p>

<h3>RSA in five lines</h3>
<ol><li>Pick large primes $p,q$; let $n=pq$, $\varphi=(p-1)(q-1)$.</li>
<li>Pick $e$ coprime to $\varphi$ (often 65537); compute $d=e^{-1}\bmod\varphi$.</li>
<li>Public key $(n,e)$; private key $d$.</li>
<li>Encrypt: $c=m^e\bmod n$. Decrypt: $m=c^d\bmod n$ (works by Euler's theorem).</li>
<li>Security: computing $d$ needs $\varphi$, which needs the factors of $n$. Multiplying is easy; factoring a 2048-bit number is infeasible classically.</li></ol>
<p>Shor's algorithm on a large quantum computer would factor efficiently, which is why "post-quantum" cryptography is being deployed now.</p>

<h3>Chinese remainder theorem</h3>
<p>If moduli are pairwise coprime, a system $x\equiv a_i\pmod{n_i}$ has a unique solution mod their product. Used to speed up RSA and in computer arithmetic.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Compute $3^{100}\bmod7$.</p>
<p>Fermat: $3^6\equiv1\pmod7$. $100=6\cdot16+4$, so $3^{100}\equiv3^4=81\equiv4\pmod7$.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find $\gcd(1071,462)$.</p><details><summary>Show solution</summary><p>$1071=2\cdot462+147$; $462=3\cdot147+21$; $147=7\cdot21$. GCD 21.</p></details></div>
<div class="prob"><p>Find the inverse of 7 mod 26.</p><details><summary>Show solution</summary><p>$26=3\cdot7+5$, $7=5+2$, $5=2\cdot2+1$. Back-substitute: $1=5-2\cdot2=5-2(7-5)=3\cdot5-2\cdot7=3(26-3\cdot7)-2\cdot7=3\cdot26-11\cdot7$. So $7^{-1}\equiv-11\equiv15$. Check: $105=4\cdot26+1$.</p></details></div>
<div class="prob"><p>Toy RSA: $p=5$, $q=11$, $e=3$. Find $d$ and encrypt $m=2$.</p><details><summary>Show solution</summary><p>$n=55$, $\varphi=40$, $d=27$ ($3\cdot27=81\equiv1$). $c=2^3=8$. Decrypt: $8^{27}\bmod55=2$.</p></details></div>
<div class="prob"><p>What is the last digit of $7^{2026}$?</p><details><summary>Show solution</summary><p>Powers of 7 mod 10 cycle 7, 9, 3, 1. $2026\equiv2\pmod4$, so 9.</p></details></div>
<div class="prob"><p>Find $x$ with $x\equiv2\pmod3$ and $x\equiv3\pmod5$.</p><details><summary>Show solution</summary><p>Candidates $\equiv3\pmod5$: 3, 8, 13… $8\equiv2\pmod3$. So $x\equiv8\pmod{15}$.</p></details></div>
</div>
''', ['d1-29'])

add('d1-32', 'Core', r'''
<p>An ordinary differential equation (ODE) relates a function to its own rates of change. Physics laws are ODEs: Newton's second law, radioactive decay, circuits, chemical kinetics, population dynamics, epidemics and drug pharmacokinetics. Learning to set them up, solve them and simulate them is central to science.</p>

<h2>Core ideas</h2>
<h3>What an ODE says</h3>
<p>$\frac{dy}{dt}=f(t,y)$ tells you the slope of the solution at every point. Draw those slopes as little ticks (a <b>slope field</b>) and solutions are curves that follow the ticks. An initial condition $y(0)=y_0$ picks one curve.</p>
<div class="viz" data-viz="ode"></div>

<h3>First-order equations you can solve</h3>
<ul><li><b>Separable:</b> $\frac{dy}{dt}=g(t)h(y)$. Separate and integrate: $\int\frac{dy}{h(y)}=\int g\,dt$. Example: $y'=ky\Rightarrow\ln|y|=kt+C\Rightarrow y=y_0e^{kt}$.</li>
<li><b>Linear:</b> $y'+p(t)y=q(t)$. Multiply by the integrating factor $\mu=e^{\int p\,dt}$; the left side becomes $(\mu y)'$.</li>
<li><b>Logistic:</b> $y'=ry(1-y/K)$. Growth that saturates at carrying capacity $K$; an S-curve. Models populations, tumour growth, technology adoption.</li></ul>

<h3>Second-order linear equations</h3>
<p>$ay''+by'+cy=0$. Try $y=e^{rt}$: you get the characteristic equation $ar^2+br+c=0$.</p>
<ul><li>Two real roots: $y=c_1e^{r_1t}+c_2e^{r_2t}$ (overdamped).</li>
<li>Repeated root: $y=(c_1+c_2t)e^{rt}$ (critically damped, the fastest return without oscillation; what car suspensions and door closers aim for).</li>
<li>Complex roots $\alpha\pm i\omega$: $y=e^{\alpha t}(c_1\cos\omega t+c_2\sin\omega t)$, a damped oscillation.</li></ul>
<p>The mass–spring–damper $m\ddot x+c\dot x+kx=F(t)$ and the RLC circuit $L\ddot q+R\dot q+q/C=V(t)$ are the same equation. With a periodic driving force near the natural frequency $\omega_0=\sqrt{k/m}$ you get <b>resonance</b>: large amplitude responses, useful in radios and MRI, dangerous in bridges.</p>
<p>For forced equations: general solution = homogeneous solution + one particular solution (guess its form from the forcing, "undetermined coefficients").</p>

<h3>Systems and phase portraits</h3>
<p>Any higher-order ODE can be written as a first-order system $\mathbf x'=\mathbf F(\mathbf x)$. For linear systems $\mathbf x'=A\mathbf x$ the eigenvalues of $A$ decide everything: real negative means a stable node; complex with negative real part means a stable spiral; mixed signs mean a saddle. For nonlinear systems, find equilibria ($\mathbf F=\mathbf0$) and linearise around each with the Jacobian. Classic examples: predator–prey (Lotka–Volterra), the SIR epidemic model, the pendulum.</p>

<h3>Existence, uniqueness and chaos</h3>
<p>If $f$ is smooth, a unique solution exists through each initial condition (Picard–Lindelöf), so solution curves never cross. In three or more dimensions, deterministic systems can still be <b>chaotic</b>: tiny changes in initial conditions grow exponentially (the Lorenz weather model). Predictability has a horizon.</p>

<h3>Numerical solution</h3>
<p>Most ODEs have no formula. <b>Euler's method</b> steps along the slope: $y_{n+1}=y_n+\Delta t\,f(t_n,y_n)$, with error proportional to $\Delta t$. <b>Runge–Kutta 4</b> samples four slopes per step for error proportional to $\Delta t^4$. In Python, <code>scipy.integrate.solve_ivp</code> picks the step size automatically. <b>Stiff</b> problems (fast and slow processes together, common in chemistry) need implicit methods.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A 90 °C coffee in a 20 °C room cools to 70 °C in 10 min (Newton's law of cooling, $T'=-k(T-20)$). When is it 40 °C?</p>
<p>$T-20=70e^{-kt}$. At $t=10$: $50=70e^{-10k}\Rightarrow k=\frac{\ln1.4}{10}\approx0.0336$. For 40 °C: $20=70e^{-kt}\Rightarrow t=\frac{\ln3.5}{0.0336}\approx37.2$ min.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Solve $y'=ty^2$, $y(0)=1$.</p><details><summary>Show solution</summary><p>$-\frac1y=\frac{t^2}{2}+C$, $C=-1$: $y=\frac{2}{2-t^2}$. Blows up at $t=\sqrt2$.</p></details></div>
<div class="prob"><p>Solve $y'+2y=4$, $y(0)=0$.</p><details><summary>Show solution</summary><p>$\mu=e^{2t}$: $(e^{2t}y)'=4e^{2t}\Rightarrow e^{2t}y=2e^{2t}+C$; $y=2(1-e^{-2t})$.</p></details></div>
<div class="prob"><p>Solve $y''+4y'+13y=0$ and describe it.</p><details><summary>Show solution</summary><p>$r=-2\pm3i$: $y=e^{-2t}(c_1\cos3t+c_2\sin3t)$. Damped oscillation, angular frequency 3.</p></details></div>
<div class="prob"><p>For $m\ddot x+c\dot x+kx=0$ with $m=1$, $k=4$, what value of $c$ gives critical damping?</p><details><summary>Show solution</summary><p>Discriminant zero: $c^2=4mk=16$, $c=4$.</p></details></div>
<div class="prob"><p>Do two Euler steps of $y'=y$, $y(0)=1$ with $\Delta t=0.5$, and compare with the exact $y(1)$.</p><details><summary>Show solution</summary><p>$1\to1.5\to2.25$. Exact $e\approx2.718$. Euler underestimates convex growth.</p></details></div>
</div>
''', ['d1-12', 'd1-20'])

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

add('d1-34', 'Advanced', r'''
<p>Computers represent real numbers with finite precision. Numerical analysis is the study of algorithms that give accurate answers anyway, and of how errors arise, grow and can be controlled. Ignore it and your simulations will silently produce nonsense.</p>

<h2>Core ideas</h2>
<h3>Floating point</h3>
<p>A 64-bit double stores a sign, an 11-bit exponent and a 52-bit mantissa: about 16 significant decimal digits, range up to $\sim10^{308}$. <b>Machine epsilon</b> $\varepsilon\approx2.2\times10^{-16}$ is the gap between 1 and the next representable number.</p>
<div class="callout warn"><p><code>0.1 + 0.2 == 0.3</code> is <code>False</code> in Python. 0.1 has no exact binary representation, just as 1/3 has none in decimal. Compare floats with a tolerance: <code>abs(a-b) &lt; 1e-9</code> or <code>math.isclose</code>.</p></div>
<p>Machine learning often uses 16-bit or even 8-bit formats to save memory and time, with only 3 or fewer significant digits, so precision issues are very real there.</p>

<h3>Kinds of error</h3>
<ul><li><b>Round-off:</b> from finite precision.</li>
<li><b>Truncation:</b> from approximating an infinite process (cutting off a Taylor series, using a finite step size).</li>
<li><b>Catastrophic cancellation:</b> subtracting nearly equal numbers destroys significant digits. $\sqrt{x+1}-\sqrt x$ for $x=10^{12}$ loses most digits; rewrite as $\frac{1}{\sqrt{x+1}+\sqrt x}$.</li></ul>
<p>There's a sweet spot: for a finite-difference derivative $\frac{f(x+h)-f(x)}{h}$, truncation error falls with $h$ but round-off grows like $\varepsilon/h$. The best $h$ is around $\sqrt\varepsilon\approx10^{-8}$.</p>

<h3>Conditioning vs stability</h3>
<p><b>Conditioning</b> is a property of the problem: how much the answer changes when the input changes slightly. The condition number $\kappa$ amplifies relative errors: with $\kappa=10^{10}$ you can lose 10 of your 16 digits no matter what algorithm you use.</p>
<p><b>Stability</b> is a property of the algorithm: does it add much error beyond what the conditioning forces? A stable algorithm on a well-conditioned problem gives accurate answers. Example: solving $A\mathbf x=\mathbf b$ via $A^{-1}$ or via the normal equations $A^TA$ (which squares $\kappa$) is less stable than LU or QR.</p>

<h3>Core algorithms</h3>
<ul><li><b>Root finding:</b> bisection (slow, guaranteed), Newton (quadratic convergence, needs a good start and the derivative), secant, Brent (robust hybrid used by SciPy).</li>
<li><b>Linear systems:</b> LU with pivoting, Cholesky for symmetric positive definite matrices, iterative methods (conjugate gradient) for huge sparse systems.</li>
<li><b>Interpolation:</b> splines rather than high-degree polynomials, which oscillate wildly at the edges (Runge's phenomenon).</li>
<li><b>Integration:</b> trapezoid (error $\propto h^2$), Simpson ($h^4$), Gaussian quadrature, Monte Carlo in high dimensions.</li>
<li><b>ODEs:</b> Runge–Kutta; implicit methods for stiff systems.</li></ul>

<h3>Order of convergence</h3>
<p>If error $\approx Ch^p$, the method has order $p$. Halving $h$ divides the error by $2^p$. Check this in your own code by refining the step and watching the error: it's the standard test that a numerical method is implemented correctly.</p>

<h3>Practical rules</h3>
<ul><li>Use well-tested libraries (NumPy, SciPy, LAPACK) for standard tasks.</li>
<li>Sum many small numbers before adding a large one, or use <code>math.fsum</code>.</li>
<li>Work with logarithms of probabilities. Use the <b>log-sum-exp</b> trick: $\log\sum e^{x_i}=m+\log\sum e^{x_i-m}$ with $m=\max x_i$. This is how softmax is computed without overflow.</li>
<li>Non-dimensionalise and rescale variables so values are near 1.</li></ul>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Solve $x^2-10^8x+1=0$ with the quadratic formula in double precision.</p>
<p>The large root $\approx10^8$ is fine. The small root $\frac{10^8-\sqrt{10^{16}-4}}{2}$ subtracts two nearly equal numbers and can come out as 0 or badly wrong. Use $x_1x_2=c/a=1$ instead: $x_2=1/x_1=10^{-8}$, accurate to full precision.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why is $1-\cos x$ inaccurate for small $x$, and how do you fix it?</p><details><summary>Show solution</summary><p>Cancellation: $\cos x\approx1$. Use $2\sin^2(x/2)$, which involves no subtraction.</p></details></div>
<div class="prob"><p>A method's error drops from $4\times10^{-3}$ to $2.5\times10^{-4}$ when $h$ is halved. What's its order?</p><details><summary>Show solution</summary><p>Ratio 16 = $2^4$: fourth order.</p></details></div>
<div class="prob"><p>Compute softmax of $(1000,1001,1002)$ safely.</p><details><summary>Show solution</summary><p>Subtract 1002: $e^{-2},e^{-1},e^0$ = 0.135, 0.368, 1; normalise: (0.090, 0.245, 0.665). Directly, $e^{1000}$ overflows.</p></details></div>
<div class="prob"><p>How many bisection steps are needed to locate a root in $[0,1]$ to within $10^{-6}$?</p><details><summary>Show solution</summary><p>$2^{-n}&lt;10^{-6}\Rightarrow n\ge20$.</p></details></div>
</div>
''', ['d1-11', 'd1-19'])

add('d1-35', 'Advanced', r'''
<p>Optimisation means finding the best choice under constraints: the lightest bridge that holds the load, the cheapest production plan, the drug dose that maximises effect and limits toxicity, or the neural network weights that minimise prediction error. Most of modern engineering and machine learning is optimisation.</p>

<h2>Core ideas</h2>
<h3>The setup</h3>
$$\min_{\mathbf x}f(\mathbf x)\quad\text{subject to }g_i(\mathbf x)\le0,\;h_j(\mathbf x)=0$$
<p>$f$ is the objective (cost, loss), $\mathbf x$ the decision variables. To maximise, minimise $-f$.</p>

<h3>Convexity: the dividing line</h3>
<p>A function is <b>convex</b> if the line segment between any two points on its graph lies above the graph (a bowl). A set is convex if the segment between any two of its points stays inside. For a convex problem, <b>every local minimum is a global minimum</b>, and efficient algorithms with guarantees exist. For non-convex problems (neural networks, protein folding), you can get stuck in local minima and there are generally no guarantees.</p>
<p>Tests: in 1D, $f''\ge0$; in many dimensions, the Hessian is positive semidefinite. Convex examples: linear functions, $x^2$, $e^x$, norms, $-\log x$, least squares, logistic regression loss.</p>

<h3>Unconstrained methods</h3>
<ul><li><b>Gradient descent:</b> $\mathbf x\leftarrow\mathbf x-\eta\nabla f$. Cheap per step; slow on ill-conditioned problems.</li>
<li><b>Momentum, Adam:</b> accumulate velocity or rescale per coordinate; the defaults for deep learning.</li>
<li><b>Stochastic gradient descent:</b> estimate the gradient from a random mini-batch of data. Noisy but scales to billions of examples.</li>
<li><b>Newton's method:</b> $\mathbf x\leftarrow\mathbf x-H^{-1}\nabla f$ uses curvature; converges in few steps but each is expensive. <b>Quasi-Newton (BFGS, L-BFGS)</b> approximates $H$ cheaply: the workhorse for medium-sized smooth problems (<code>scipy.optimize.minimize</code>).</li>
<li><b>Derivative-free:</b> Nelder–Mead, Bayesian optimisation (for expensive experiments), evolutionary algorithms.</li></ul>

<h3>Constraints: Lagrange multipliers and KKT</h3>
<p>For equality constraints, at the optimum $\nabla f=\sum\lambda_j\nabla h_j$. The multiplier $\lambda_j$ has a meaning: how much the optimal value changes per unit relaxation of constraint $j$ (a "shadow price"). For inequality constraints, the <b>Karush–Kuhn–Tucker (KKT)</b> conditions add: $\mu_i\ge0$, and $\mu_ig_i=0$ (complementary slackness: either the constraint is active or its multiplier is zero). For convex problems, KKT conditions are necessary and sufficient.</p>

<h3>Problem classes</h3>
<table><tr><th>Class</th><th>Example</th><th>Solver</th></tr>
<tr><td>Linear programming</td><td>production planning, diet problem</td><td>simplex, interior point</td></tr>
<tr><td>Quadratic programming</td><td>portfolio optimisation, SVMs, MPC control</td><td>interior point</td></tr>
<tr><td>Convex (general)</td><td>many fitting and design problems</td><td>CVXPY</td></tr>
<tr><td>Integer / combinatorial</td><td>scheduling, routing</td><td>branch and bound, heuristics</td></tr>
<tr><td>Nonlinear non-convex</td><td>neural networks, trajectory design</td><td>local methods, multistart</td></tr></table>

<h3>Duality</h3>
<p>Every constrained problem has a dual problem whose optimal value bounds the original (weak duality), and for convex problems usually equals it (strong duality). Duality gives certificates of optimality and sometimes a much easier problem; the kernel trick in SVMs comes from the dual.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Maximise $3x+2y$ subject to $x+y\le4$, $x+3y\le6$, $x,y\ge0$.</p>
<p>An LP's optimum is at a vertex of the feasible region. Vertices: $(0,0)\to0$, $(4,0)\to12$, $(0,2)\to4$, $(3,1)\to11$. Maximum 12 at $(4,0)$.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Is $f(x,y)=x^2+xy+y^2$ convex?</p><details><summary>Show solution</summary><p>Hessian $\begin{pmatrix}2&amp;1\\1&amp;2\end{pmatrix}$, eigenvalues 3 and 1, positive definite. Yes, strictly convex.</p></details></div>
<div class="prob"><p>Minimise $x^2+y^2$ subject to $x+y\ge2$. Which constraint is active and what's the multiplier?</p><details><summary>Show solution</summary><p>Unconstrained minimum $(0,0)$ violates it, so it's active: $x=y=1$, value 2. $\nabla f=(2,2)=\mu(1,1)$, $\mu=2\ge0$.</p></details></div>
<div class="prob"><p>One Newton step on $f(x)=x^4-3x$ from $x_0=1$.</p><details><summary>Show solution</summary><p>$f'=4x^3-3=1$, $f''=12x^2=12$. $x_1=1-1/12\approx0.917$. (True minimum $(3/4)^{1/3}\approx0.909$.)</p></details></div>
<div class="prob"><p>Why does SGD often generalise well in deep learning despite being "worse" at optimisation?</p><details><summary>Show solution</summary><p>Its noise acts as implicit regularisation, steering away from sharp minima toward flatter ones that tend to generalise better. (An active research area.)</p></details></div>
</div>
''', ['d1-15', 'd1-14'])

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
