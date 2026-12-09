L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-10', 'Core', r'''
<p>What is $\frac{\sin x}{x}$ when $x=0$? Your calculator says "error": it is $\frac00$, which has no value. But try numbers <em>near</em> 0: at $x=0.1$ you get $0.99833$; at $0.01$, $0.9999833$; at $0.001$, $0.999999833$. The values are closing in on 1 so convincingly that it would be perverse to say "there's no answer". The value <em>at</em> 0 doesn't exist, but there is clearly a value the function is <em>heading for</em>. That target is a <b>limit</b>, and it is the single idea that all of calculus rests on. A derivative is a limit (of average speeds over shrinking intervals) and so is an integral (of sums of thinner and thinner strips). This lesson makes "heading for" precise, shows how to compute limits, and uses them to say what it means for a function to be continuous, unbroken.</p>

<h2>Core ideas</h2>

<h3>1. The idea: what the function approaches, not what it equals</h3>
<p>We write $\lim_{x\to a}f(x)=L$ and say "the limit of $f(x)$ as $x$ approaches $a$ is $L$" when $f(x)$ can be made as close to $L$ as you like by taking $x$ close enough to $a$, <b>but not equal to it</b>. The value $f(a)$ itself plays no role: it might be different from $L$, or not exist at all.</p>
<p>Example: $f(x)=\frac{x^2-4}{x-2}$. At $x=2$ it's $\frac00$, undefined. Everywhere else, factor the top: $\frac{(x-2)(x+2)}{x-2}=x+2$. So the graph is the line $y=x+2$ with a single point missing, a hole at $(2,4)$. As $x$ approaches 2 from either side, $f(x)$ approaches 4. So $\lim_{x\to2}f(x)=4$, even though $f(2)$ doesn't exist. Drag the point and watch the values close in:</p>
<div class="viz" data-viz="limit"></div>

<h3>2. Computing limits</h3>
<ol>
<li><b>Just plug in</b>, if the function is well-behaved at $a$ (continuous, see section 7). $\lim_{x\to3}(x^2+1)=10$.</li>
<li><b>If you get $\frac00$, simplify algebraically.</b> The $\frac00$ means a factor like $(x-a)$ is hiding in both top and bottom. Cancel it. This is legal because the limit only looks at $x\ne a$, where the factor is not zero. $\lim_{x\to3}\frac{x^2-x-6}{x^2-9}=\lim_{x\to3}\frac{(x-3)(x+2)}{(x-3)(x+3)}=\frac56$.</li>
<li><b>Square roots:</b> multiply by the conjugate to clear them (see Example 1).</li>
<li><b>Known limits</b>, derived below or in earlier lessons: $\lim_{x\to0}\frac{\sin x}x=1$, $\lim_{x\to0}\frac{e^x-1}x=1$, $\lim_{n\to\infty}\left(1+\frac1n\right)^n=e$.</li>
</ol>
<p>Later, once you have derivatives, <b>L'Hôpital's rule</b> gives another tool: for a $\frac00$ or $\frac\infty\infty$ form, $\lim\frac fg=\lim\frac{f'}{g'}$.</p>

<h3>3. Why $\frac{\sin x}{x}\to1$: squeezing</h3>
<p>No algebra cancels a factor here, so we use geometry. Draw the unit circle and an angle $x$ (in radians, small and positive). Compare three areas, nested inside each other: the triangle from the origin to $(1,0)$ to $(\cos x,\sin x)$, with area $\frac12\sin x$; the sector of the circle with angle $x$, area $\frac12x$; and the larger right triangle reaching up to the tangent line at $(1,0)$, height $\tan x$, area $\frac12\tan x$. Since each fits inside the next,</p>
$$\sin x\le x\le\tan x.$$
<!--fig-->
<p>Divide through by $\sin x$ (positive) and flip: $\cos x\le\frac{\sin x}x\le1$. As $x\to0$, $\cos x\to1$. The ratio is trapped between something heading to 1 and 1 itself, so it must go to 1 too. This is the <b>squeeze theorem</b>: if $g\le f\le h$ near $a$ and $g$ and $h$ have the same limit $L$, then so does $f$. (Negative $x$ gives the same, since $\frac{\sin x}x$ is symmetric.) This limit is the reason the derivative of $\sin x$ is $\cos x$, and the reason it only works in radians.</p>

<h3>4. Limits at infinity and infinite limits</h3>
<p>$\lim_{x\to\infty}f(x)=L$ means $f(x)$ gets as close to $L$ as you like for all large enough $x$. For a ratio of polynomials, the highest powers dominate, so divide top and bottom by the highest power of $x$:</p>
$$\lim_{x\to\infty}\frac{3x^2+1}{5x^2-x}=\lim_{x\to\infty}\frac{3+1/x^2}{5-1/x}=\frac35.$$
<p>The graph levels off at $y=\frac35$: a <b>horizontal asymptote</b>. Separately, a function can blow up near a point: $\frac1{x^2}$ grows without bound as $x\to0$. We write $\lim_{x\to0}\frac1{x^2}=\infty$, meaning "it exceeds any number you name"; the graph has a <b>vertical asymptote</b>. "$=\infty$" is shorthand for a particular way of having no finite limit.</p>

<h3>5. One-sided limits</h3>
<p>Sometimes a function approaches different values from the two sides. $\frac{|x|}x$ is $-1$ for every negative $x$ and $+1$ for every positive $x$. So $\lim_{x\to0^-}\frac{|x|}x=-1$ (from the left) and $\lim_{x\to0^+}\frac{|x|}x=1$ (from the right). The two-sided limit exists only when both one-sided limits exist and agree; here it does not exist. Step changes like this are common in physics and engineering: a switch turning on, a valve closing.</p>

<h3>6. The precise definition</h3>
<p>"As close as you like" and "close enough" can be made exact. $\lim_{x\to a}f(x)=L$ means:</p>
$$\text{for every }\varepsilon&gt;0\text{ there is a }\delta&gt;0\text{ such that }0&lt;|x-a|&lt;\delta\implies|f(x)-L|&lt;\varepsilon.$$
<p>Read it as a game. A sceptic names an output tolerance $\varepsilon$ ("get within 0.001 of $L$"). You must reply with an input tolerance $\delta$ ("then keep $x$ within $\delta$ of $a$") that guarantees it. If you can always win, whatever $\varepsilon$ the sceptic names, the limit is $L$.</p>
<p>Example: show $\lim_{x\to2}(3x+1)=7$. We need $|3x+1-7|&lt;\varepsilon$, i.e. $3|x-2|&lt;\varepsilon$, i.e. $|x-2|&lt;\frac\varepsilon3$. So choose $\delta=\frac\varepsilon3$. For $\varepsilon=0.003$, keeping $x$ within $0.001$ of 2 works. The definition is the foundation of real analysis and is how every limit rule is proved.</p>

<h3>7. Continuity</h3>
<p>A function is <b>continuous</b> at $a$ if you can draw its graph through $a$ without lifting your pen. Precisely, three things must hold: $f(a)$ exists, $\lim_{x\to a}f(x)$ exists, and they are equal:</p>
$$\lim_{x\to a}f(x)=f(a).$$
<p>Each way of failing is a kind of break: a <b>hole</b> (the limit exists but $f(a)$ is missing or different, like $\frac{x^2-4}{x-2}$ at 2), a <b>jump</b> (one-sided limits disagree, like $\frac{|x|}x$ at 0), or a <b>blow-up</b> (like $\frac1x$ at 0).</p>
<!--fig-->
<p>Polynomials, $e^x$, $\sin x$ and $\cos x$ are continuous everywhere; $\ln x$ for $x&gt;0$; a fraction wherever its denominator isn't zero. Sums, products and compositions of continuous functions are continuous, because limits respect these operations. For continuous functions, finding limits is just plugging in, which is why that was step 1.</p>

<h3>8. What continuity guarantees</h3>
<p><b>Intermediate value theorem (IVT).</b> If $f$ is continuous on $[a,b]$, it takes every value between $f(a)$ and $f(b)$. In particular, if $f(a)$ and $f(b)$ have opposite signs, $f$ has a root in between: an unbroken curve can't get from below the axis to above it without crossing. (If you walk up a mountain from 1000 m to 2000 m, at some moment you were at exactly 1500 m.)</p>
<p>This guarantees the <b>bisection method</b> for solving equations works. Check the sign at the midpoint, keep the half where the sign changes, repeat. Each step halves the interval, so 10 steps narrow it by a factor of about 1000 and 30 steps by a billion. It is slow but never fails, which is why numerical libraries use it as a safety net.</p>
<p><b>Extreme value theorem.</b> A continuous function on a closed interval $[a,b]$ reaches a maximum and a minimum somewhere on it. (On an open interval it may not: $\frac1x$ on $(0,1)$ has no maximum.) This is what makes optimisation problems on a closed range well posed.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: clearing a square root</b><p>Find $\lim_{x\to0}\dfrac{\sqrt{x+9}-3}{x}$.</p>
<p>Plugging in gives $\frac00$. Multiply top and bottom by the conjugate $\sqrt{x+9}+3$; the top becomes a difference of squares:</p>
$$\frac{(x+9)-9}{x(\sqrt{x+9}+3)}=\frac{x}{x(\sqrt{x+9}+3)}=\frac1{\sqrt{x+9}+3}\to\frac1{3+3}=\frac16.$$
<p>Check numerically: at $x=0.01$, $\frac{\sqrt{9.01}-3}{0.01}=\frac{0.0016662}{0.01}=0.16662$ ✓.</p></div>

<div class="ex"><b>Example 2: making a piecewise function continuous</b><p>For which $c$ is $f(x)=\begin{cases}cx+1&amp;x&lt;2\\x^2&amp;x\ge2\end{cases}$ continuous?</p>
<p>Both pieces are polynomials, so the only question is the join at $x=2$. From the right, $f\to4$ and $f(2)=4$. From the left, $f\to2c+1$. For no jump we need $2c+1=4$, so $c=\frac32$.</p></div>

<div class="ex"><b>Example 3: bisection</b><p>Show $x^3+x-1=0$ has a root between 0 and 1, and narrow it down.</p>
<p>$f(0)=-1&lt;0$ and $f(1)=1&gt;0$, and $f$ is a polynomial, so continuous: by the IVT there is a root in $(0,1)$. Midpoint 0.5: $f=0.125+0.5-1=-0.375&lt;0$, so the root is in $(0.5,1)$. Midpoint 0.75: $f=0.422+0.75-1=0.172&gt;0$: root in $(0.5,0.75)$. Midpoint 0.625: $f=0.244+0.625-1=-0.131$: root in $(0.625,0.75)$. Continuing converges to $x\approx0.6823$.</p></div>
<!--fig-->

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Confusing the limit with the value.</b> $\lim_{x\to a}f(x)$ ignores $f(a)$. A function can have a limit at a point where it is undefined.</p>
<p><b>Treating $\frac00$ as an answer.</b> It is a signal to simplify, not a value. Different $\frac00$ forms give different limits ($\frac{2x}x\to2$, $\frac{x^2}x\to0$).</p>
<p><b>Ignoring one side.</b> Check both sides when a function changes formula or involves $|x|$ or a square root.</p>
<p><b>Applying the IVT to a discontinuous function.</b> $\frac1x$ is negative at $-1$ and positive at $1$ but has no root: it is not continuous on $[-1,1]$.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is it legal to cancel $(x-2)$ when computing $\lim_{x\to2}\frac{x^2-4}{x-2}$?</li>
<li>Explain the three areas behind $\sin x\le x\le\tan x$, and how they give $\frac{\sin x}x\to1$.</li>
<li>Describe the $\varepsilon$–$\delta$ definition as a game between two players.</li>
<li>What are the three conditions for continuity at a point, and what kind of break does each failure cause?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>$\lim_{x\to3}\dfrac{x^2-x-6}{x^2-9}$</p><details><summary>Show solution</summary><p>$\frac{(x-3)(x+2)}{(x-3)(x+3)}=\frac{x+2}{x+3}\to\frac56$.</p></details></div>
<div class="prob"><p>$\lim_{x\to0}\dfrac{\sin5x}{x}$</p><details><summary>Show solution</summary><p>Write it as $5\cdot\frac{\sin5x}{5x}$. With $u=5x\to0$, $\frac{\sin u}u\to1$, so the limit is 5.</p></details></div>
<div class="prob"><p>$\lim_{x\to\infty}\left(\sqrt{x^2+x}-x\right)$</p><details><summary>Show solution</summary><p>Multiply by the conjugate: $\frac{x^2+x-x^2}{\sqrt{x^2+x}+x}=\frac{x}{\sqrt{x^2+x}+x}=\frac1{\sqrt{1+1/x}+1}\to\frac12$.</p></details></div>
<div class="prob"><p>$\lim_{x\to\infty}\dfrac{2x^3-x}{7x^3+4x^2}$ and $\lim_{x\to\infty}\dfrac{x^2}{x^3+1}$</p><details><summary>Show solution</summary><p>Divide by $x^3$: $\frac{2-1/x^2}{7+4/x}\to\frac27$. The second: $\frac{1/x}{1+1/x^3}\to0$.</p></details></div>
<div class="prob"><p>Show $x^3+x-1=0$ has a root between 0 and 1.</p><details><summary>Show solution</summary><p>$f(0)=-1&lt;0$, $f(1)=1&gt;0$, and $f$ is continuous, so by the IVT there is a root in $(0,1)$.</p></details></div>
<div class="prob"><p>Find $\lim_{x\to1^-}\dfrac{|x-1|}{x-1}$ and $\lim_{x\to1^+}\dfrac{|x-1|}{x-1}$. Does the two-sided limit exist?</p><details><summary>Show solution</summary><p>From the left, $x-1&lt;0$, so the ratio is $-1$. From the right it is $+1$. They differ, so the two-sided limit does not exist.</p></details></div>
<div class="prob"><p>Using $\varepsilon$–$\delta$, prove $\lim_{x\to1}(5x-2)=3$.</p><details><summary>Show solution</summary><p>$|5x-2-3|=5|x-1|$. This is less than $\varepsilon$ whenever $|x-1|&lt;\frac\varepsilon5$, so take $\delta=\frac\varepsilon5$.</p></details></div>
<div class="prob"><p>How many bisection steps are needed to locate a root within $10^{-6}$, starting from an interval of length 1?</p><details><summary>Show solution</summary><p>After $k$ steps the interval has length $2^{-k}$. Need $2^{-k}\le10^{-6}$, so $k\ge\log_2(10^6)\approx19.9$: 20 steps.</p></details></div>
</div>
''', ['d1-3', 'd1-9'])
