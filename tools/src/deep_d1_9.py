L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-9', 'Core', r'''
<p>Cut a pizza in half and eat one half. Eat half of what is left (a quarter of the pizza), then half of that (an eighth), and keep going forever. The pieces you eat are $\frac12,\frac14,\frac18,\dots$, infinitely many of them, each one real. Do you end up eating an infinite amount? Obviously not: there was only one pizza to begin with, and you can never eat more than that. So an infinite list of positive numbers can add up to a finite total. This is the paradox the ancient Greek philosopher Zeno turned into an argument that motion is impossible, and resolving it properly took until the 1800s. The payoff is huge. Infinite sums are how a calculator computes $\sin$ and $e^x$ using nothing but addition and multiplication, and they let you replace almost any function with a polynomial you can actually compute. This lesson builds the tools step by step.</p>

<h2>Core ideas</h2>

<h3>1. Sequences, and two patterns that matter</h3>
<p>A <b>sequence</b> is an ordered list $a_1,a_2,a_3,\dots$. It can be given by a formula ($a_n=\frac1{n^2}$: 1, $\frac14$, $\frac19$, ...) or by a recipe that builds each term from the last ($a_{n+1}=2a_n+1$, starting at $a_1=1$: 1, 3, 7, 15, ...).</p>
<p><b>Arithmetic sequences</b> add a constant $d$ each time: $a_n=a_1+(n-1)d$. For example 3, 7, 11, 15, ... has $d=4$. To add up the first $n$ terms, use the trick attributed to the young Gauss, who was asked to add $1+2+\dots+100$. Write the sum forwards and backwards and add the two lines term by term:</p>
$$\begin{aligned}S&=a_1+a_2+\cdots+a_n\\ S&=a_n+a_{n-1}+\cdots+a_1\\ 2S&=(a_1+a_n)+(a_2+a_{n-1})+\cdots=n(a_1+a_n)\end{aligned}$$
<p>Every column adds to the same total $a_1+a_n$ (as you move right one term gets bigger by $d$ and the other smaller by $d$), and there are $n$ columns. So $S_n=\frac n2(a_1+a_n)$: the number of terms times the average of the first and last. Gauss: $\frac{100}2(1+100)=5050$.</p>
<p><b>Geometric sequences</b> multiply by a constant $r$: $a_n=a_1r^{n-1}$, like 5, 10, 20, 40, ... ($r=2$). To add them up, use a different trick: multiply the sum by $r$ and subtract. With $S_n=a_1+a_1r+a_1r^2+\dots+a_1r^{n-1}$:</p>
$$rS_n=a_1r+a_1r^2+\cdots+a_1r^{n}.$$
<p>Subtracting, almost everything cancels: $S_n-rS_n=a_1-a_1r^n$. So</p>
$$S_n=a_1\,\frac{1-r^n}{1-r}\qquad(r\ne1).$$

<h3>2. When does an infinite sum make sense?</h3>
<p>An infinite sum cannot be added term by term, since you would never finish. What we <em>can</em> do is add the first $N$ terms, for bigger and bigger $N$, and watch where those <b>partial sums</b> $S_N$ are heading. For the pizza ($a_1=\frac12$, $r=\frac12$):</p>
<table>
<tr><th>terms added $N$</th><th>1</th><th>2</th><th>3</th><th>4</th><th>10</th><th>20</th></tr>
<tr><td>partial sum $S_N$</td><td>0.5</td><td>0.75</td><td>0.875</td><td>0.9375</td><td>0.99902</td><td>0.999999</td></tr>
</table>
<p>The partial sums approach 1 and stay within any distance of it if you take enough terms. We <em>define</em> the value of the infinite sum to be that limit. If the partial sums settle to a number, the series <b>converges</b> to it. If they run off to infinity or keep wobbling, it <b>diverges</b>. This is exactly the same "look at where a sequence is going" move that defines limits and derivatives.</p>
<!--fig-->
<p>For the geometric series the formula tells us directly. Since $S_N=a_1\frac{1-r^N}{1-r}$, we need to know what $r^N$ does. If $|r|&lt;1$, $r^N\to0$ (a number smaller than 1 in size shrinks when you keep multiplying it). Then</p>
$$\sum_{n=0}^{\infty}a\,r^n=\frac{a}{1-r}\qquad\text{when }|r|&lt;1.$$
<p>The pizza: $a=\frac12$, $r=\frac12$ gives $\frac{1/2}{1/2}=1$. ✓. If $|r|\ge1$ the terms do not shrink and the series diverges. Try it:</p>
<div class="viz" data-viz="series"></div>

<h3>3. Terms going to zero is not enough</h3>
<p>If a series converges, its terms must go to zero (otherwise you keep adding chunks of fixed size). So if $a_n\not\to0$, the series diverges: this is the <b>divergence test</b>. But the converse is false. Consider the <b>harmonic series</b></p>
$$1+\tfrac12+\tfrac13+\tfrac14+\tfrac15+\tfrac16+\tfrac17+\tfrac18+\cdots$$
<p>whose terms do go to zero. Group them: $1+\tfrac12+(\tfrac13+\tfrac14)+(\tfrac15+\tfrac16+\tfrac17+\tfrac18)+\cdots$. The first bracket is at least $\tfrac14+\tfrac14=\tfrac12$. The second is at least four terms of $\tfrac18$, which is $\tfrac12$ again. Each bracket is at least $\tfrac12$ and there are infinitely many, so the sum is infinite. It grows incredibly slowly (the sum is only about 19 after a hundred million terms), but it never stops.</p>
<p>The difference between $\sum\frac1n$ (diverges) and $\sum\frac1{n^2}$ (converges) is how fast the terms shrink. To see that the second converges, compare with a series we can add. For $n\ge2$, $\frac1{n^2}&lt;\frac1{n(n-1)}=\frac1{n-1}-\frac1n$. Adding these up, the pieces cancel in pairs (a <b>telescoping</b> sum): $(1-\frac12)+(\frac12-\frac13)+\dots$, which equals 1 in the limit. So $\sum_{n=1}^\infty\frac1{n^2}\le1+1=2$. Increasing and bounded above, it must converge. (Its exact value is $\frac{\pi^2}6\approx1.645$.) In general, the <b>$p$-series</b> $\sum\frac1{n^p}$ converges exactly when $p&gt;1$.</p>
<!--fig-->

<h3>4. A toolkit for deciding convergence</h3>
<ul>
<li><b>Divergence test:</b> if $a_n\not\to0$, it diverges.</li>
<li><b>Comparison:</b> if $0\le a_n\le b_n$ and $\sum b_n$ converges, then $\sum a_n$ does too (it is smaller, so it can't be infinite). If $a_n\ge b_n\ge0$ and $\sum b_n$ diverges, so does $\sum a_n$.</li>
<li><b>Ratio test:</b> look at $\left|\frac{a_{n+1}}{a_n}\right|\to L$. If $L&lt;1$ it converges, if $L&gt;1$ it diverges. <em>Why:</em> if the ratio of neighbouring terms is eventually about $L&lt;1$, then the tail is about $a\cdot L^k$, a geometric series that converges. If $L&gt;1$ the terms grow. If $L=1$ the test is silent. It works well when terms involve factorials or powers.</li>
<li><b>Alternating series test:</b> if the signs alternate and the sizes $b_n$ decrease to 0, then $\sum(-1)^nb_n$ converges. Think of walking back and forth with steps that keep getting shorter: you home in on a point. Example: $1-\frac12+\frac13-\frac14+\cdots=\ln2$.</li>
</ul>

<h3>5. A polynomial that imitates $e^x$</h3>
<p>A calculator can only add, subtract, multiply and divide. How does it get $e^{0.5}$? It replaces the function with a polynomial. Here is a derivation of the polynomial for $e^x$ from the compounding limit in the exponentials lesson: $e^x=\lim_{n\to\infty}\left(1+\frac xn\right)^n$. Expand with the binomial theorem:</p>
$$\left(1+\frac xn\right)^n=1+n\cdot\frac xn+\frac{n(n-1)}{2!}\frac{x^2}{n^2}+\frac{n(n-1)(n-2)}{3!}\frac{x^3}{n^3}+\cdots$$
<p>Look at the $k$-th term: $\frac{x^k}{k!}\cdot\frac{n(n-1)\cdots(n-k+1)}{n^k}=\frac{x^k}{k!}\cdot1\cdot\left(1-\frac1n\right)\cdots\left(1-\frac{k-1}n\right)$. As $n\to\infty$ every bracket goes to 1, leaving just $\frac{x^k}{k!}$. So</p>
$$e^x=1+x+\frac{x^2}{2!}+\frac{x^3}{3!}+\frac{x^4}{4!}+\cdots=\sum_{k=0}^{\infty}\frac{x^k}{k!}.$$
<p>The factorials in the denominators make the terms shrink very fast, so the series converges for <em>every</em> $x$ (ratio test: $\frac{|x|}{k+1}\to0$). For $x=1$: partial sums 1, 2, 2.5, 2.667, 2.7083, 2.7167, 2.71806, ... Seven terms already give $e$ correct to three decimal places.</p>

<h3>6. Taylor series in general</h3>
<p>The same idea works for other functions. The goal: build a polynomial $p(x)=c_0+c_1x+c_2x^2+c_3x^3+\cdots$ that has the same value, same slope, same curvature, and so on, as $f$ at $x=0$. (Slopes and curvatures are derivatives, covered in the calculus lessons, so skim this part if you have not met them yet.) Matching the value at 0: $c_0=f(0)$. The slope of $p$ at 0 is $c_1$, the next derivative is $2c_2$, then $3\cdot2\,c_3$, and in general the $n$th derivative of $p$ at 0 is $n!\,c_n$. Setting each equal to the same derivative of $f$ gives the <b>Taylor series</b></p>
$$f(x)=\sum_{n=0}^\infty\frac{f^{(n)}(0)}{n!}x^n.$$
<p>(Around another point $a$, replace $x$ by $x-a$.) For $e^x$ every derivative is $e^0=1$, giving $\frac1{n!}$, as we found. The most-used ones are:</p>
$$\sin x=x-\frac{x^3}{3!}+\frac{x^5}{5!}-\cdots\qquad\cos x=1-\frac{x^2}{2!}+\frac{x^4}{4!}-\cdots$$
$$\frac1{1-x}=1+x+x^2+\cdots\;(|x|&lt;1)\qquad\ln(1+x)=x-\frac{x^2}2+\frac{x^3}3-\cdots\;(-1&lt;x\le1)$$
<p>Why sine has only odd powers: its derivatives at 0 cycle through $0,1,0,-1,0,1,\dots$, so the even terms vanish and the odd ones alternate in sign. And $\frac1{1-x}$ is just the geometric series. Unlike $e^x$, these last two only work for $x$ in a limited range: the geometric series needs $|x|&lt;1$, which is a warning that a Taylor series is not always valid everywhere. The range where it works is the <b>radius of convergence</b>.</p>
<p><b>Why this matters.</b> Near $x=0$ the first term or two are excellent approximations: $\sin x\approx x$ (the small-angle approximation behind the pendulum formula), $e^x\approx1+x$, $(1+x)^n\approx1+nx$ and $\cos x\approx1-\frac{x^2}2$. Physics uses these constantly. In the complex numbers lesson you will see that plugging $ix$ into the series for $e^x$ and separating real from imaginary parts gives $\cos x+i\sin x$, which is Euler's formula.</p>
<!--fig-->

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a bouncing ball</b><p>A ball is dropped from 10 m. Each bounce returns it to 60% of its previous height. What total distance does it travel?</p>
<p>Down 10 m first. Then it goes up 6, down 6, up 3.6, down 3.6, and so on: every bounce after the first contributes <em>twice</em> its height (up and down). The heights 6, 3.6, 2.16, ... form a geometric series with $a=6$, $r=0.6$, sum $\frac{6}{1-0.6}=15$. Total $=10+2\times15=40$ m.</p>
<p>The ball makes infinitely many bounces but travels a finite distance. (It also stops in finite time, since the time for each bounce shrinks geometrically too.)</p></div>

<div class="ex"><b>Example 2: repeating decimals are geometric series</b><p>Write $0.\overline{27}=0.272727\dots$ as a fraction.</p>
<p>$0.27+0.0027+0.000027+\cdots$: first term $0.27$, ratio $0.01$. The sum is $\frac{0.27}{1-0.01}=\frac{0.27}{0.99}=\frac{27}{99}=\frac3{11}$. Check: $3\div11=0.2727\ldots$ ✓.</p></div>

<div class="ex"><b>Example 3: saving 100 USD a month</b><p>You deposit 100 USD at the end of each month into an account paying 1% per month. What is it worth after 12 months?</p>
<p>The first deposit earns interest for 11 months, so it is worth $100(1.01)^{11}$; the second $100(1.01)^{10}$; ... the last, deposited at the end, is worth $100$. Total $=100(1+1.01+1.01^2+\cdots+1.01^{11})$, a finite geometric sum with $r=1.01$ and 12 terms:</p>
<p>$100\cdot\frac{1.01^{12}-1}{0.01}=100\cdot\frac{0.12683}{0.01}\approx1268.25$ USD. You deposited 1200, so interest contributed 68.25.</p></div>

<div class="ex"><b>Example 4: estimating a sine without a calculator</b><p>Use the first three terms of the series to estimate $\sin0.5$.</p>
<p>$\sin0.5\approx0.5-\frac{0.5^3}{6}+\frac{0.5^5}{120}=0.5-0.020833+0.000260=0.479427$. The true value is $0.4794255\ldots$, so three terms are accurate to about six decimal places. Because this is an alternating series with shrinking terms, the error is smaller than the first omitted term, $\frac{0.5^7}{5040}\approx1.6\times10^{-6}$.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>"Terms go to zero, so it converges."</b> Not true: the harmonic series is the classic counterexample. Only the converse holds.</p>
<p><b>Using $\frac{a}{1-r}$ when $|r|\ge1$.</b> The formula is meaningless there. $1+2+4+8+\cdots$ does not equal $-1$.</p>
<p><b>Off-by-one counts.</b> The sequence 3, 7, ..., 99 with $d=4$ has $n=25$ terms, not 24. Solve $a_n=a_1+(n-1)d$ for $n$ rather than guessing.</p>
<p><b>Using a Taylor series outside its range.</b> $\frac1{1-x}$ at $x=2$ gives $-1$, while the series $1+2+4+\cdots$ diverges.</p>
<p><b>Misreading the ratio test.</b> $L=1$ tells you nothing: both $\sum\frac1n$ (diverges) and $\sum\frac1{n^2}$ (converges) give $L=1$.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>In your own words, what does it mean for an infinite series to have a sum? What are you actually taking the limit of?</li>
<li>Derive the geometric sum formula by "multiply by $r$ and subtract", then say what happens as $N\to\infty$ when $|r|&lt;1$.</li>
<li>Why can the harmonic series diverge even though its terms shrink to 0?</li>
<li>Why does $\sin x$ have only odd powers in its series?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find $3+7+11+\cdots+99$.</p><details><summary>Show solution</summary><p>$a_n=3+4(n-1)=99\Rightarrow n=25$. $S=\frac{25}2(3+99)=1275$.</p></details></div>
<div class="prob"><p>Find the sum $\sum_{n=0}^{\infty}4\left(\tfrac23\right)^n$ and the sum of the first 5 terms.</p><details><summary>Show solution</summary><p>Infinite: $\frac4{1-2/3}=12$. First five: $4\cdot\frac{1-(2/3)^5}{1/3}=12\left(1-\frac{32}{243}\right)=12\cdot\frac{211}{243}\approx10.42$.</p></details></div>
<div class="prob"><p>Write $0.\overline{36}$ and $0.1\overline{6}$ as fractions.</p><details><summary>Show solution</summary><p>$0.\overline{36}=\frac{36}{99}=\frac4{11}$. $0.1\overline6=0.1+0.0666\ldots$, and $0.0666\ldots=0.06+0.006+\cdots=\frac{0.06}{1-0.1}=\frac1{15}$, so the total is $\frac1{10}+\frac1{15}=\frac{3+2}{30}=\frac16$.</p></details></div>
<div class="prob"><p>Does $\sum\frac{n!}{10^n}$ converge? Does $\sum\frac{10^n}{n!}$?</p><details><summary>Show solution</summary><p>First: the ratio is $\frac{n+1}{10}\to\infty$, so it diverges. Second: the ratio is $\frac{10}{n+1}\to0$, so it converges (to $e^{10}$).</p></details></div>
<div class="prob"><p>Use the first two nonzero terms of the series for $\cos x$ to estimate $\cos0.2$, and say how close you are.</p><details><summary>Show solution</summary><p>$1-\frac{0.04}{2}=0.98$. The next term is $\frac{0.2^4}{24}=0.0000667$, giving $0.980067$, which matches the true value $0.980067$.</p></details></div>
<div class="prob"><p>Find the first four nonzero terms of the series for $e^{-x^2}$.</p><details><summary>Show solution</summary><p>Substitute $u=-x^2$ in $e^u=1+u+\frac{u^2}2+\frac{u^3}6+\cdots$: $1-x^2+\frac{x^4}2-\frac{x^6}6+\cdots$. (This is the bell-curve function; its integral has no closed form, but integrating the series term by term gives numbers.)</p></details></div>
<div class="prob"><p>A pendulum of length $L$ swings with period $T=2\pi\sqrt{L/g}\,\big(1+\tfrac{\theta_0^2}{16}+\cdots\big)$ for a starting angle $\theta_0$ in radians. By what percentage does the period exceed the small-angle value when $\theta_0=0.3$ rad ($\approx17^\circ$)?</p><details><summary>Show solution</summary><p>$\frac{0.09}{16}=0.0056$, so about 0.56% longer. Small-angle physics is accurate to better than 1% here, which is why $\sin\theta\approx\theta$ is trusted for modest swings.</p></details></div>
<div class="prob"><p>Show that $1+\frac12+\frac13+\cdots+\frac1n$ exceeds $\frac{k}{2}$ when $n=2^k$. What does this say about how many terms are needed to pass 10?</p><details><summary>Show solution</summary><p>Using the grouping from section 3, the sum up to $2^k$ is at least $1+\frac k2$. To pass 10 it is enough that $1+\frac k2\ge10$, i.e. $k=18$ and $n=2^{18}\approx262{,}000$ terms. (The true requirement is about 12,367 terms; this bound is safe but not tight.)</p></details></div>
</div>
''', ['d1-7'])
