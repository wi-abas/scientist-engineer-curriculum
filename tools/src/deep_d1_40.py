L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-40', 'Advanced', r'''
<p>Throw a perfectly random dart at the interval $[0,1]$. What is the probability that it lands on a rational number, a fraction like $\frac{3}{7}$? Rationals are everywhere: between any two points, however close, there are infinitely many of them. Yet the answer is exactly 0. Even stranger, the familiar Riemann integral from school calculus cannot compute this at all: ask it for the area under the function that is 1 on rationals and 0 elsewhere and it has no answer. These are not idle puzzles. Probability, quantum mechanics, signal processing and the theory of machine learning all need to take limits of functions and swap limits with integrals, and the school integral breaks exactly there. <b>Real analysis</b> rebuilds calculus on solid ground, and <b>measure theory</b> builds a better integral by first answering a deceptively simple question: how big is a set?</p>

<h2>Core ideas</h2>

<h3>1. The real numbers have no gaps</h3>
<p>Calculus needs limits to exist. In the rational numbers they often do not. The sequence 1, 1.4, 1.41, 1.414, 1.4142, … consists of rationals that get closer and closer together, but the number they approach, $\sqrt2$, is not rational. The rationals have holes. The real numbers are defined so that they do not, through the <b>completeness axiom</b>: every non-empty set of reals that is bounded above has a <b>least upper bound</b>, or <b>supremum</b>. For the set $\{1-\frac1n:n=1,2,3,\dots\}=\{0,\frac12,\frac23,\frac34,\dots\}$ the supremum is 1: every element is below 1, and nothing smaller than 1 works as a bound. Note that 1 is not in the set; a supremum need not be attained.</p>
<p>Everything in calculus leans on this axiom. A sequence that only increases and stays below some bound converges (to its supremum). The intermediate value theorem holds: a continuous function that is negative at $a$ and positive at $b$ crosses zero, because the supremum of the points where it is negative is exactly a crossing.</p>

<h3>2. Convergence without knowing the limit</h3>
<p>A sequence is <b>Cauchy</b> if its terms eventually get arbitrarily close to <em>each other</em>: for every tolerance $\varepsilon&gt;0$, beyond some index all pairs differ by less than $\varepsilon$. In the reals, Cauchy sequences always converge. That lets you prove an algorithm converges without knowing the answer in advance, which is how existence theorems for differential equations work.</p>
<p><b>Bolzano–Weierstrass:</b> every bounded sequence has a convergent subsequence. Proof by halving: if infinitely many terms lie in $[0,1]$, then one half, $[0,\frac12]$ or $[\frac12,1]$, contains infinitely many. Halve that one, and so on. The nested intervals shrink to a single point, and picking one term from each gives a subsequence converging to it. A set in $\mathbb R^n$ that is closed and bounded is called <b>compact</b>, and on a compact set every continuous function attains a maximum and a minimum. This is the theorem that guarantees an optimisation problem on a bounded, closed region has a solution at all.</p>

<h3>3. Pointwise is not enough: uniform convergence</h3>
<p>Let $f_n(x)=x^n$ on $[0,1]$. For each fixed $x&lt;1$, $x^n\to0$; at $x=1$, $f_n=1$. So the limit is 0 everywhere except a jump to 1 at the end. Every $f_n$ is continuous, but the limit is not. This is <b>pointwise convergence</b>: each point converges on its own schedule, and points near 1 converge arbitrarily slowly ($0.999^{1000}\approx0.37$).</p>
<p><b>Uniform convergence</b> demands one schedule for all points: $\sup_x|f_n(x)-f(x)|\to0$. Here $\sup_{x\in[0,1)}x^n=1$ for every $n$, so the convergence is not uniform. When convergence is uniform, the limit of continuous functions is continuous, and you may swap limit and integral on a bounded interval. That is the fact that justifies differentiating and integrating power series term by term inside their radius of convergence.</p>

<h3>4. Where the Riemann integral breaks</h3>
<p>The Riemann integral chops the $x$-axis into small intervals and adds up rectangles. For the <b>Dirichlet function</b> $D(x)$, equal to 1 on rationals and 0 on irrationals, every interval contains both kinds of number, so every upper sum is 1 and every lower sum is 0. They never meet: no integral.</p>
<p>Worse, the problem arises as a limit of perfectly good functions. List the rationals in $[0,1]$ as $q_1,q_2,q_3,\dots$ (they can be listed, because they are countable). Let $f_n$ be 1 at $q_1,\dots,q_n$ and 0 elsewhere. Each $f_n$ differs from 0 at finitely many points, so it is Riemann-integrable with integral 0. The $f_n$ increase pointwise to $D$, whose integral should obviously be 0 too, but the Riemann integral cannot say so. The class of Riemann-integrable functions is not closed under limits, and analysis is all about limits.</p>

<h3>5. Measuring sets: why the rationals have size zero</h3>
<p>Lebesgue's idea was to measure the size of complicated sets, not just intervals. The <b>Lebesgue measure</b> $\mu$ of a set is the smallest total length of countably many intervals that cover it. Now cover the rationals. Put $q_1$ inside an interval of length $\frac{\varepsilon}{2}$, $q_2$ inside one of length $\frac{\varepsilon}{4}$, $q_k$ inside one of length $\frac{\varepsilon}{2^k}$. The total length is $\varepsilon\left(\frac12+\frac14+\frac18+\dots\right)=\varepsilon$. Since $\varepsilon$ can be as small as you like, the rationals have measure 0. Any countable set does. That answers the dart puzzle: a uniformly random point lands in a set of measure 0 with probability 0.</p>
<p>Measure zero does not mean small in count. The <b>Cantor set</b> (remove the middle third of $[0,1]$, then the middle third of each remaining piece, forever) is uncountable, yet the removed lengths add to $\frac13+\frac29+\frac4{27}+\dots=\frac{1/3}{1-2/3}=1$, so what remains has measure 0. A property that holds everywhere except on a set of measure zero is said to hold <b>almost everywhere</b>.</p>

<h3>6. Why only some sets are measurable</h3>
<p>Could we assign a length to every subset of $[0,1)$, consistent with translations and with countable additivity (the measure of a countable disjoint union is the sum of the measures)? No. Group the points of $[0,1)$ into classes whose members differ by a rational, and build a set $V$ (the <b>Vitali set</b>) by choosing one point from each class. Shifting $V$ by each rational in $[0,1)$ (wrapping around) gives countably many disjoint copies that together fill $[0,1)$. If $V$ had measure $m$, all copies would too, and their total would be $m+m+m+\dots$, which is 0 if $m=0$ and infinite if $m&gt;0$, never 1. So $V$ cannot be measured. The fix is to declare in advance which sets are measurable: a <b>σ-algebra</b>, a collection of sets that contains the whole space and is closed under complements and countable unions. A <b>measure</b> is then a function $\mu$ on that collection with $\mu\ge0$, $\mu(\varnothing)=0$, and countable additivity: $\mu\left(\bigcup A_i\right)=\sum\mu(A_i)$ for disjoint $A_i$. All intervals, open sets, closed sets and their countable combinations are measurable, which covers everything you meet in practice.</p>

<h3>7. The Lebesgue integral: slice the range, not the domain</h3>
<p>Imagine counting a pile of coins. Riemann goes left to right, adding each coin's value as it comes. Lebesgue sorts first: all the 1p coins, all the 2p coins, and so on, then adds (value × how many). For a function, that means: for each value level, measure the set where $f$ takes that value. For a <b>simple function</b> taking values $c_1,\dots,c_k$ on measurable sets $A_1,\dots,A_k$, define $\int f\,d\mu=\sum c_i\,\mu(A_i)$. For a non-negative $f$, the integral is the supremum of integrals of simple functions lying below it; general $f$ splits into positive and negative parts.</p>
<p>For the Dirichlet function: value 1 on the rationals (measure 0) and value 0 on the irrationals (measure 1). So $\int D\,d\mu=1\times0+0\times1=0$. The answer we wanted. For any function the Riemann integral can handle, the two integrals agree, so nothing is lost.</p>

<h3>8. The convergence theorems: when may you swap limit and integral?</h3>
<p>The payoff is a set of clean rules.</p>
<ul><li><b>Monotone convergence:</b> if $0\le f_1\le f_2\le\dots$ and $f_n\to f$, then $\int f_n\to\int f$. (Our $f_n$ climbing to $D$: integrals 0, limit 0.)</li>
<li><b>Dominated convergence:</b> if $f_n\to f$ almost everywhere and $|f_n|\le g$ for one fixed $g$ with $\int g&lt;\infty$, then $\int f_n\to\int f$. This is the most used theorem in analysis; it justifies differentiating under an integral sign and taking limits inside expectations.</li>
<li><b>Fubini–Tonelli:</b> for non-negative functions, or when $\int|f|&lt;\infty$, you may swap the order of a double integral.</li></ul>
<p>The hypotheses matter: see Example 1, where the swap fails.</p>

<h3>9. Probability is measure theory</h3>
<p>A probability space is a triple $(\Omega,\mathcal F,P)$: a set of outcomes $\Omega$, a σ-algebra $\mathcal F$ of events, and a measure $P$ with $P(\Omega)=1$. A random variable is a measurable function $X:\Omega\to\mathbb R$, and expectation is a Lebesgue integral, $E[X]=\int X\,dP$. A probability density is the rate of one measure relative to another (a Radon–Nikodym derivative). One framework covers discrete, continuous and mixed distributions, infinite sequences of coin flips and continuous-time processes like Brownian motion. The function spaces $L^p$, of functions with $\int|f|^p&lt;\infty$, are built here too; $L^2$ is the Hilbert space of quantum mechanics and Fourier analysis.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a limit that cannot be swapped</b><p>Let $f_n=n$ on $(0,\frac1n)$ and 0 elsewhere on $[0,1]$: a spike of height $n$ and width $\frac1n$. Does $\lim\int f_n=\int\lim f_n$?</p>
<p>For each fixed $x&gt;0$, once $\frac1n&lt;x$ we have $f_n(x)=0$, so $f_n\to0$ pointwise and $\int\lim f_n=0$. But $\int f_n=n\times\frac1n=1$ for every $n$. So $\lim\int f_n=1\neq0$. The area does not disappear; it concentrates on a vanishing set. Dominated convergence fails because the smallest dominating function, $\sup_nf_n(x)$, behaves like $\frac1x$, whose integral near 0 is infinite.</p></div>

<div class="ex"><b>Example 2: using dominated convergence</b><p>Find $\lim_{n\to\infty}\int_0^\infty e^{-x}\cos\frac xn\,dx$.</p>
<p>Pointwise, $\cos\frac xn\to1$, so the integrand tends to $e^{-x}$. It is dominated: $|e^{-x}\cos\frac xn|\le e^{-x}$, and $\int_0^\infty e^{-x}dx=1&lt;\infty$. So the limit is $\int_0^\infty e^{-x}dx=1$. (Directly: the integral equals $\frac{1}{1+1/n^2}\to1$. ✓)</p></div>

<div class="ex"><b>Example 3: expectation as an integral</b><p>A random variable is 0 with probability $\frac12$ and otherwise uniform on $[0,2]$. Compute $E[X]$.</p>
<p>The distribution is mixed: a point mass of $\frac12$ at 0 plus a spread of total weight $\frac12$ with density $\frac14$ on $[0,2]$. $E[X]=0\times\frac12+\int_0^2x\cdot\frac14\,dx=\frac14\times2=\frac12$. Neither a sum alone nor an ordinary density integral alone handles this; the measure-theoretic integral handles both at once.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Swapping limits and integrals without a reason.</b> Example 1 shows it can fail. Check monotonicity or find a dominating integrable function.</p>
<p><b>Thinking measure zero means finite or countable.</b> The Cantor set is uncountable with measure 0.</p>
<p><b>Thinking dense means big.</b> The rationals are dense but have measure 0; their complement, the irrationals, has full measure.</p>
<p><b>Confusing supremum and maximum.</b> The supremum always exists for bounded sets of reals; the maximum may not.</p>
<p><b>Assuming pointwise limits of continuous functions are continuous.</b> $x^n$ on $[0,1]$ is the standard counterexample.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why do the rationals fail completeness, and what does the supremum axiom add?</li>
<li>Explain why $x^n$ converges pointwise but not uniformly on $[0,1]$.</li>
<li>Prove that any countable set has Lebesgue measure 0.</li>
<li>How does the Lebesgue integral differ from the Riemann integral, and why does it handle the Dirichlet function?</li>
<li>State dominated convergence and explain why it fails for the moving spike.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What is $\sup\{1-\frac1n:n\in\mathbb N\}$? Is it attained? What is the infimum?</p><details><summary>Show solution</summary><p>Supremum 1, not attained. Infimum 0 (at $n=1$), attained, so it is also the minimum.</p></details></div>
<div class="prob"><p>What is the Lebesgue measure of the Cantor set? Of the irrationals in $[0,1]$?</p><details><summary>Show solution</summary><p>The removed lengths sum to 1, so the Cantor set has measure 0. The irrationals have measure $1-0=1$.</p></details></div>
<div class="prob"><p>Does $f_n(x)=\frac xn$ converge uniformly on $\mathbb R$? On $[0,1]$?</p><details><summary>Show solution</summary><p>On $\mathbb R$ no: $\sup|x/n|=\infty$ for every $n$. On $[0,1]$ yes: $\sup=\frac1n\to0$.</p></details></div>
<div class="prob"><p>Does $f_n(x)=\frac{\sin nx}{n}$ converge uniformly on $\mathbb R$? Does $f_n'$ converge?</p><details><summary>Show solution</summary><p>$\sup|f_n|=\frac1n\to0$: uniformly to 0. But $f_n'=\cos nx$ does not converge at all. Uniform convergence of functions does not imply convergence of derivatives.</p></details></div>
<div class="prob"><p>Use dominated convergence to find $\lim_{n\to\infty}\int_0^1\frac{nx}{1+n^2x^2}\,dx$, then check by direct integration.</p><details><summary>Show solution</summary><p>For each $x&gt;0$ the integrand behaves like $\frac{1}{nx}\to0$. Its peak is $\frac12$ (at $x=\frac1n$), so it is dominated by the constant $\frac12$, which is integrable on $[0,1]$. Dominated convergence gives limit 0. Directly, substituting $u=nx$: $\frac{1}{2n}\ln(1+n^2)\to0$. ✓</p></details></div>
<div class="prob"><p>Show that $\int_0^1x^n\,dx\to0$ even though $x^n$ does not converge uniformly.</p><details><summary>Show solution</summary><p>Directly, $\frac1{n+1}\to0$. Or by dominated convergence: $|x^n|\le1$, integrable on $[0,1]$, and $x^n\to0$ almost everywhere (everywhere except $x=1$, a set of measure 0).</p></details></div>
<div class="prob"><p>A dart lands uniformly in $[0,1]$. What is the probability its decimal expansion contains no digit 7?</p><details><summary>Show solution</summary><p>Each digit avoids 7 with probability $\frac9{10}$, independently. For the first $n$ digits: $0.9^n\to0$. So the probability is 0: almost every number contains a 7, even though uncountably many do not.</p></details></div>
<div class="prob"><p>Why is the set $\{x\in[0,1]:x$ is rational or $x&gt;\frac12\}$ measurable, and what is its measure?</p><details><summary>Show solution</summary><p>It is the union of a countable set (measurable, measure 0) and an interval (measurable), and σ-algebras are closed under unions. Measure at most $0+\frac12$ and at least $\frac12$: exactly $\frac12$.</p></details></div>
</div>
''', ['d1-10', 'd1-29', 'd1-25'])
