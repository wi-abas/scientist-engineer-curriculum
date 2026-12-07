L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-34', 'Advanced', r'''
<p>Type <code>0.1 + 0.2 == 0.3</code> into Python and it answers <code>False</code>. In 1991 a Patriot missile battery failed to intercept an incoming missile because its clock, counting tenths of a second in a binary format, drifted by a third of a second after 100 hours of running; 28 soldiers died. In 1996 the Ariane 5 rocket destroyed itself 37 seconds after launch when a 64-bit number was squeezed into a 16-bit slot. Computers do not do real-number arithmetic. They do something close to it, and the small differences can grow, cancel, or explode depending on how a calculation is arranged. Numerical analysis is the study of those differences: where they come from, how they spread, and how to design algorithms that give accurate answers anyway. Every simulation, every fitted model and every neural network depends on it.</p>

<h2>Core ideas</h2>

<h3>1. How computers store real numbers</h3>
<p>A computer stores a real number in <b>floating point</b>, like scientific notation in base 2: $\pm1.b_1b_2\dots b_{52}\times2^e$. A standard 64-bit "double" uses 1 bit for the sign, 11 for the exponent $e$ and 52 for the fraction bits. That gives about 16 significant decimal digits and a range up to about $10^{308}$. Between 1 and 2 the representable numbers are spaced $2^{-52}\approx2.2\times10^{-16}$ apart. This gap is <b>machine epsilon</b>, $\varepsilon$. Every arithmetic result is rounded to the nearest representable number, so each operation can introduce a relative error of up to $\frac\varepsilon2\approx10^{-16}$.</p>
<p>Why does 0.1 + 0.2 fail? In base 10, $\frac13=0.333\dots$ never ends. In base 2, $\frac1{10}$ never ends either: $0.0001100110011\dots$. So 0.1 is stored as the nearest double, slightly off, and so are 0.2 and 0.3. The rounding errors do not happen to cancel, and the sum differs from the stored 0.3 in the 17th digit. The lesson: never test floats for exact equality; compare with a tolerance, such as <code>math.isclose(a, b)</code>.</p>
<p>Machine learning often uses 16-bit formats with only about 3 significant digits, or even 8-bit ones, to save memory and time. At such low precision these issues are not academic.</p>

<h3>2. Catastrophic cancellation</h3>
<p>Rounding errors of $10^{-16}$ usually do no harm. They become dangerous when you subtract two nearly equal numbers. Suppose $a=1.234567890123456$ and $b=1.234567890123401$, each correct to about 16 digits. Their difference is $5.5\times10^{-14}$, but only the last two or three digits of $a$ and $b$ were different, and those are exactly the digits polluted by rounding. The leading 13 matching digits cancel, leaving an answer with perhaps 2 correct digits. The subtraction itself was exact; it simply exposed the error that was already there.</p>
<p>The cure is usually algebra: rearrange to avoid the subtraction. For large $x$, $\sqrt{x+1}-\sqrt x$ cancels badly. Multiply top and bottom by $\sqrt{x+1}+\sqrt x$:</p>
$$\sqrt{x+1}-\sqrt x=\frac1{\sqrt{x+1}+\sqrt x},$$
<p>which only adds positive numbers and is accurate to full precision. Similarly $1-\cos x$ for small $x$ is better computed as $2\sin^2\frac x2$, and libraries provide <code>expm1(x)</code> $=e^x-1$ and <code>log1p(x)</code> $=\ln(1+x)$ for small $x$ for this exact reason.</p>

<h3>3. Truncation error, and the step-size sweet spot</h3>
<p>The second source of error is <b>truncation</b>: replacing an infinite process (a limit, a Taylor series, an integral) by a finite one. To approximate a derivative, use the definition with a small but finite $h$: $f'(x)\approx\frac{f(x+h)-f(x)}h$. Taylor's theorem says $f(x+h)=f(x)+hf'(x)+\frac{h^2}2f''(x)+\dots$, so this estimate is off by about $\frac h2f''(x)$. The truncation error is proportional to $h$: shrink $h$, shrink the error.</p>
<p>But shrinking $h$ forces a subtraction of nearly equal numbers, $f(x+h)-f(x)$. Each value carries a rounding error of about $\varepsilon|f|$, and dividing by $h$ magnifies it to about $\frac{\varepsilon|f|}h$. So the total error is roughly</p>
$$E(h)\approx\frac h2|f''|+\frac{\varepsilon|f|}h.$$
<p>The first term falls with $h$, the second rises. Setting $E'(h)=0$ gives a best $h$ around $\sqrt\varepsilon\approx10^{-8}$ (for $f$ and $f''$ of order 1), with an error of about $10^{-8}$: only half the available digits. Making $h$ smaller after that makes the answer <em>worse</em>. The figure above shows this V shape.</p>
<p>Better formulas push the trade-off further. The central difference $\frac{f(x+h)-f(x-h)}{2h}$ has error proportional to $h^2$ (the $f''$ terms cancel by symmetry), allowing about 11 correct digits. Automatic differentiation, used in every deep-learning library, avoids the trade-off entirely by applying the chain rule to the program itself.</p>

<h3>4. Conditioning: how sensitive is the problem?</h3>
<p>Some problems amplify small input errors whatever method you use. The <b>condition number</b> $\kappa$ measures this: a relative change $\delta$ in the input can cause a relative change of up to about $\kappa\delta$ in the output. Since inputs carry relative errors of at least $\varepsilon\approx10^{-16}$, you can expect to lose about $\log_{10}\kappa$ digits. With $\kappa=10^{10}$, only 6 of your 16 digits are trustworthy.</p>
<p>For solving $A\mathbf x=\mathbf b$, $\kappa(A)$ is the ratio of the largest to smallest singular value. Geometrically, an ill-conditioned matrix squashes some direction almost flat, so recovering the component along that direction means dividing by a tiny number and magnifying any error in it. Two nearly parallel lines have an intersection point that slides a long way when either line is nudged: an ill-conditioned problem.</p>

<h3>5. Stability: does the algorithm add damage?</h3>
<p>Conditioning belongs to the problem; <b>stability</b> belongs to the algorithm. A stable algorithm gives an answer that is the exact answer to a slightly perturbed problem, so its error is no worse than the conditioning forces. An unstable algorithm adds error of its own.</p>
<p>The classic example is least-squares fitting. The textbook solution forms $X^TX$ and solves the normal equations. But $\kappa(X^TX)=\kappa(X)^2$: if $X$ has $\kappa=10^6$ (losing 6 digits), $X^TX$ has $10^{12}$ (losing 12). A QR factorisation solves the same problem working with $X$ directly and loses only about 6. Similarly, never compute $A^{-1}$ to solve $A\mathbf x=\mathbf b$; LU factorisation with row swaps (<b>pivoting</b>, which avoids dividing by small numbers) is faster and more accurate. Library routines like <code>numpy.linalg.solve</code> and <code>lstsq</code> already do the right thing.</p>

<h3>6. Order of convergence: the error test for your code</h3>
<p>For methods with a step size $h$, the error typically behaves like $Ch^p$, and $p$ is the method's <b>order</b>. Halving $h$ divides the error by $2^p$. The trapezoidal rule for integrals has $p=2$; Simpson's rule has $p=4$; the classic fourth-order Runge–Kutta method for differential equations has $p=4$. This gives a powerful check: run your code with $h$, $\frac h2$, $\frac h4$ and compute the ratio of successive errors (or of differences between successive answers). If a method that should be fourth order shows ratios of 2 instead of 16, there is a bug.</p>
<p>Iterative methods converge in a different sense. Bisection halves the interval containing a root each step, gaining one binary digit per step (<b>linear</b> convergence). Newton's method $x_{k+1}=x_k-\frac{f(x_k)}{f'(x_k)}$ roughly <em>doubles</em> the number of correct digits each step near the root (<b>quadratic</b> convergence), but it needs the derivative and a good starting point, and can fly off if started badly. Robust library root finders, such as Brent's method in SciPy, combine a safe bracketing method with fast steps.</p>

<h3>7. Practical rules that prevent most disasters</h3>
<ul>
<li><b>Use tested libraries</b> (NumPy, SciPy, LAPACK) for linear algebra, root finding, integration and differential equations. They embody decades of careful numerical work.</li>
<li><b>Work with logarithms of probabilities.</b> The product of 1000 probabilities of 0.01 is $10^{-2000}$, far below the smallest double, so it becomes 0 (<b>underflow</b>). The sum of logs is just $-4605$.</li>
<li><b>Use the log-sum-exp trick.</b> $\ln\sum_ie^{x_i}$ overflows if any $x_i$ exceeds about 709. Factor out the largest, $m=\max x_i$: $\ln\sum e^{x_i}=m+\ln\sum e^{x_i-m}$. Now every exponent is $\le0$. This is how softmax is computed safely in every ML library.</li>
<li><b>Sum carefully.</b> Adding many small numbers to one large one loses them one by one; use <code>math.fsum</code> or sort before summing.</li>
<li><b>Rescale variables</b> so that values are of order 1, for example by working in natural units or non-dimensionalising equations.</li>
<li><b>For stiff differential equations</b>, where some components change much faster than others, explicit methods need absurdly small steps to stay stable; use an implicit solver (in SciPy, <code>solve_ivp</code> with method "BDF" or "Radau").</li>
</ul>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a quadratic with a tiny root</b><p>Solve $x^2-10^8x+1=0$ in double precision.</p>
<p>The formula gives $x=\frac{10^8\pm\sqrt{10^{16}-4}}2$. The large root, with $+$, is fine: $\approx10^8$. The small root subtracts two numbers that agree to about 16 digits, so it comes out as 0 or badly wrong (it should be $10^{-8}$). Fix: the product of the roots is $\frac ca=1$, so compute the small root as $\frac1{x_{\text{large}}}=10^{-8}$, to full precision. Robust quadratic solvers always compute the root without cancellation first and get the other from the product.</p></div>

<div class="ex"><b>Example 2: checking the order of a method</b><p>A method's error is $4\times10^{-3}$ with step $h$ and $2.5\times10^{-4}$ with $\frac h2$. What is its order? What would the error be with $\frac h4$?</p>
<p>Ratio $\frac{4\times10^{-3}}{2.5\times10^{-4}}=16=2^4$: fourth order. With $\frac h4$: about $\frac{2.5\times10^{-4}}{16}\approx1.6\times10^{-5}$, until round-off takes over.</p></div>

<div class="ex"><b>Example 3: Newton's method in action</b><p>Find $\sqrt2$ as the root of $f(x)=x^2-2$, starting at $x_0=1$.</p>
<p>$x_{k+1}=x_k-\frac{x_k^2-2}{2x_k}=\frac{x_k}2+\frac1{x_k}$. $x_1=1.5$, $x_2=1.41667$, $x_3=1.4142157$, $x_4=1.41421356237469$. Correct digits: 1, 3, 6, 12: roughly doubling each step. Bisection would need about 40 steps for the same accuracy.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Testing floats with <code>==</code>.</b> Use a tolerance.</p>
<p><b>Making $h$ as small as possible.</b> Below the sweet spot, round-off dominates and the answer gets worse.</p>
<p><b>Blaming the algorithm for an ill-conditioned problem.</b> No method can recover digits the problem destroys; reformulate or get better data.</p>
<p><b>Inverting matrices to solve systems</b> or forming $X^TX$ for least squares when accuracy matters.</p>
<p><b>Multiplying many probabilities directly.</b> Work in log space.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why can 0.1 not be stored exactly in binary?</li>
<li>Explain why subtracting nearly equal numbers loses accuracy even though the subtraction itself is exact.</li>
<li>Derive why the best finite-difference step is around $\sqrt\varepsilon$.</li>
<li>What is the difference between conditioning and stability?</li>
<li>How would you use the order of convergence to test your own code?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why is $1-\cos x$ inaccurate for small $x$, and how do you fix it?</p><details><summary>Show solution</summary><p>$\cos x\approx1$, so the subtraction cancels. Use $2\sin^2\frac x2$, which involves no subtraction.</p></details></div>
<div class="prob"><p>Compute softmax of $(1000,1001,1002)$ safely.</p><details><summary>Show solution</summary><p>Subtract 1002: $e^{-2},e^{-1},e^0=0.135,0.368,1$. Sum 1.503; softmax $(0.090,0.245,0.665)$. Directly, $e^{1000}$ overflows.</p></details></div>
<div class="prob"><p>How many bisection steps locate a root in $[0,1]$ to within $10^{-6}$?</p><details><summary>Show solution</summary><p>$2^{-n}&lt;10^{-6}\Rightarrow n\ge20$.</p></details></div>
<div class="prob"><p>A matrix has condition number $10^9$. Roughly how many digits of the solution to $A\mathbf x=\mathbf b$ can you trust in double precision?</p><details><summary>Show solution</summary><p>About $16-9=7$.</p></details></div>
<div class="prob"><p>Rewrite $\frac1x-\frac1{x+1}$ to avoid cancellation for large $x$.</p><details><summary>Show solution</summary><p>$\frac1{x(x+1)}$.</p></details></div>
<div class="prob"><p>The central difference $\frac{f(x+h)-f(x-h)}{2h}$ has truncation error about $\frac{h^2}6|f^{(3)}|$. Estimate the best $h$ and the resulting error.</p><details><summary>Show solution</summary><p>$E\approx\frac{h^2}6+\frac\varepsilon h$ (with $f$-values of order 1). Minimising gives $h=(3\varepsilon)^{1/3}\approx10^{-5}$ and error around $10^{-11}$: better than the forward difference's $10^{-8}$.</p></details></div>
<div class="prob"><p>Why does a 32-bit float counter that adds 1 each step eventually stop increasing?</p><details><summary>Show solution</summary><p>A 32-bit float has 24 significant bits. Above $2^{24}\approx1.7\times10^7$, the gap between representable numbers exceeds 1, so $x+1$ rounds back to $x$. Use integers for counters.</p></details></div>
<div class="prob"><p>Compute the log-probability of 1000 independent events each with probability 0.01, and explain why you should not compute the probability directly.</p><details><summary>Show solution</summary><p>$1000\ln0.01=-4605.2$. The probability $10^{-2000}$ underflows to 0 in double precision (smallest positive ≈ $5\times10^{-324}$).</p></details></div>
</div>
''', ['d1-11', 'd1-19'])
