L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-11', 'Core', r'''
<p>A derivative answers one question: <b>how fast is something changing right now?</b> Not on average over an hour, but at this exact instant. That sounds simple, and it hides a real puzzle, because "change" needs two moments and "right now" is only one. Solving that puzzle is what calculus is. Once you have it, you can find the speed of a falling stone from its position, the rate a drug clears the blood, the cheapest shape for a can, and the direction that makes a neural network less wrong. This lesson builds the idea from scratch, then shows <em>why</em> every rule works, so you never have to memorise one blindly.</p>

<h2>Core ideas</h2>

<h3>1. The puzzle: speed at an instant</h3>
<p>You drive 120 km in 2 hours. Your <b>average</b> speed is easy:</p>
$$\text{average speed}=\frac{\text{change in distance}}{\text{change in time}}=\frac{120\text{ km}}{2\text{ h}}=60\text{ km/h}.$$
<p>But your speedometer showed different numbers all the way: 0 at the lights, 100 on the motorway. What does it mean to say you were doing 100 km/h <em>at 14:32:07 exactly</em>? In that single instant you travel zero distance in zero time, and $\frac00$ means nothing.</p>
<p>The way out is to stop asking about the instant directly and instead ask about tiny intervals <em>around</em> it, then watch what happens as they shrink. That is the whole idea of a derivative.</p>

<h3>2. Watching the average settle down</h3>
<p>A stone is dropped from a cliff. After $t$ seconds it has fallen $s(t)=5t^2$ metres (that's gravity, roughly). How fast is it going at exactly $t=2$ s?</p>
<p>Take the average speed between $t=2$ and a slightly later time $t=2+h$:</p>
<table>
<tr><th>gap $h$ (s)</th><th>distance at $2+h$</th><th>average speed $\frac{s(2+h)-s(2)}{h}$</th></tr>
<tr><td>1</td><td>$5(3)^2=45$</td><td>$\frac{45-20}{1}=25$ m/s</td></tr>
<tr><td>0.1</td><td>$5(2.1)^2=22.05$</td><td>$\frac{2.05}{0.1}=20.5$ m/s</td></tr>
<tr><td>0.01</td><td>$5(2.01)^2=20.2005$</td><td>$\frac{0.2005}{0.01}=20.05$ m/s</td></tr>
<tr><td>0.001</td><td>$20.020005$</td><td>$20.005$ m/s</td></tr>
</table>
<p>The averages are closing in on <b>20 m/s</b>. They never quite reach it for any real gap, but they get as close as you like. That target value, the number the averages are heading for, is what we <em>define</em> as the speed at $t=2$. We don't divide zero by zero; we look at where the sequence of honest averages is going. That "where it's going" is a <b>limit</b> (you met these in the previous lesson).</p>
<p>We can do this with algebra instead of a table, which shows <em>why</em> the answer is 20:</p>
$$\frac{s(2+h)-s(2)}{h}=\frac{5(4+4h+h^2)-20}{h}=\frac{20h+5h^2}{h}=20+5h.$$
<p>Now it's obvious: the average speed over a gap $h$ is exactly $20+5h$. The $5h$ part is the error from using a gap at all, and it vanishes as $h\to0$. The leftover 20 is the instantaneous speed.</p>

<h3>3. The definition, and what it looks like</h3>
<p>Do the same thing for any function $f$ at any point $x$:</p>
$$f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h}.$$
<p>Read it as: "the change in output, divided by the change in input, for smaller and smaller changes in input." It's the same <b>rise over run</b> you know from straight lines. On a graph, $\frac{f(x+h)-f(x)}{h}$ is the slope of a <b>secant</b>, a line through two points of the curve. As $h$ shrinks, the second point slides toward the first, and the secant swings round until it just touches the curve: the <b>tangent</b>. So:</p>
<div class="callout"><p><b>The derivative at a point is the slope of the tangent line there</b>, which is the same thing as the instantaneous rate of change. Steep curve, big derivative. Flat curve, zero derivative. Going downhill, negative derivative.</p></div>
<p>Drag the gap $h$ toward zero and watch the secant become the tangent:</p>
<div class="viz" data-viz="tangent"></div>
<p>Another way to see it: zoom in on any smooth curve far enough and it looks like a straight line. The derivative is the slope of that line. Calculus works because smooth things are locally straight.</p>
<p><b>Notation.</b> You'll see $f'(x)$, $\frac{df}{dx}$, $\frac{dy}{dx}$ and $\dot x$ (for time). $\frac{dy}{dx}$ is Leibniz's notation, and it's handy because it reminds you a derivative <em>is</em> a ratio of tiny changes: a tiny change in $y$ over the tiny change in $x$ that caused it.</p>

<h3>4. Computing derivatives from the definition</h3>
<p>Before any shortcuts, do a few by hand. This is where the rules come from.</p>
<p><b>$f(x)=x^2$.</b></p>
$$\frac{(x+h)^2-x^2}{h}=\frac{x^2+2xh+h^2-x^2}{h}=\frac{2xh+h^2}{h}=2x+h\;\to\;2x.$$
<p>So the slope of $y=x^2$ at $x$ is $2x$: zero at the bottom of the bowl, 2 at $x=1$, 6 at $x=3$, steeper and steeper. Check it against the stone: $s=5t^2$ gives $s'=10t$, and at $t=2$ that's 20 m/s. Same answer as the table.</p>
<p><b>$f(x)=x^3$.</b> Expand $(x+h)^3=x^3+3x^2h+3xh^2+h^3$:</p>
$$\frac{3x^2h+3xh^2+h^3}{h}=3x^2+3xh+h^2\;\to\;3x^2.$$
<p><b>$f(x)=c$ (a constant).</b> $\frac{c-c}{h}=0$. A flat line has slope zero. <b>$f(x)=mx+b$.</b> $\frac{m(x+h)+b-mx-b}{h}=m$. A straight line's slope is the same everywhere, as it should be.</p>
<p><b>$f(x)=\frac1x$.</b></p>
$$\frac{\frac{1}{x+h}-\frac1x}{h}=\frac{\frac{x-(x+h)}{x(x+h)}}{h}=\frac{-h}{x(x+h)h}=\frac{-1}{x(x+h)}\;\to\;-\frac{1}{x^2}.$$
<p>Negative everywhere, because $\frac1x$ always slopes downward.</p>

<h3>5. The power rule, and why it's true</h3>
<p>Look at the pattern: $x^2\to2x$, $x^3\to3x^2$, $x^{-1}\to-x^{-2}$. The exponent comes down in front and drops by one:</p>
$$\frac{d}{dx}x^n=nx^{n-1}.$$
<p><b>Why?</b> Expand $(x+h)^n$. The first term is $x^n$, which cancels. The next term is $nx^{n-1}h$ (there are $n$ ways to pick one $h$ and $x$ from all the rest). Every other term contains $h^2$ or more. Divide by $h$: you get $nx^{n-1}$ plus terms that still contain $h$, and those vanish in the limit. That's the whole proof. It works for negative and fractional powers too, so $\sqrt x=x^{1/2}$ has derivative $\frac12x^{-1/2}=\frac{1}{2\sqrt x}$.</p>

<h3>6. Sums and constants: derivatives are linear</h3>
<p>If $f$ changes at rate $f'$ and $g$ at rate $g'$, then $f+g$ changes at rate $f'+g'$. Rates of change just add. And tripling a function triples its slope. So:</p>
$$(af+bg)'=af'+bg'.$$
<p>That lets you differentiate any polynomial term by term: $(4x^3-5x^2+7x-2)'=12x^2-10x+7$.</p>

<h3>7. The product rule, from a picture</h3>
<p>Here's the trap: the derivative of a product is <b>not</b> the product of the derivatives. Think of a rectangle with sides $f$ and $g$, so its area is $fg$. Now both sides grow a little: $f$ by $\Delta f$ and $g$ by $\Delta g$. How much does the area grow?</p>
<p>The new area is $(f+\Delta f)(g+\Delta g)=fg+f\,\Delta g+g\,\Delta f+\Delta f\,\Delta g$. The growth is two thin strips, $f\,\Delta g$ along one side and $g\,\Delta f$ along the other, plus a tiny corner square $\Delta f\,\Delta g$. Divide by the small change in $x$ and shrink it: the strips give $fg'$ and $f'g$, while the corner is a small thing times a small thing and disappears.</p>
<!--fig-->
$$(fg)'=f'g+fg'.$$
<p>In words: each factor's change, weighted by the size of the other. Example: $(x^2\sin x)'=2x\sin x+x^2\cos x$.</p>
<p>The <b>quotient rule</b>, $\left(\frac fg\right)'=\frac{f'g-fg'}{g^2}$, follows from writing $\frac fg=f\cdot g^{-1}$ and using the product and chain rules, so you don't need to memorise it separately.</p>

<h3>8. The chain rule: rates multiply</h3>
<p>This is the most important rule in the lesson. It handles functions inside functions, like $\sin(3x)$ or $e^{x^2}$ or $(1+x^2)^{10}$.</p>
<p>Think of gears. Gear A turns gear B three times for each of its turns; gear B turns gear C twice for each of its turns. How many times does C turn per turn of A? $3\times2=6$. Rates through a chain <b>multiply</b>.</p>
<p>Functions work the same way. If $y$ depends on $u$, and $u$ depends on $x$, then a small nudge in $x$ changes $u$ by about $\frac{du}{dx}$ times as much, and that changes $y$ by about $\frac{dy}{du}$ times <em>that</em>:</p>
$$\frac{dy}{dx}=\frac{dy}{du}\cdot\frac{du}{dx}.$$
<p>In practice: <b>differentiate the outside function, leave the inside alone, then multiply by the derivative of the inside.</b></p>
<ul>
<li>$\sin(3x)$: outside is $\sin$, inside is $3x$. Derivative: $\cos(3x)\cdot3$.</li>
<li>$(1+x^2)^{10}$: outside is $(\;)^{10}$, inside is $1+x^2$. Derivative: $10(1+x^2)^9\cdot2x$.</li>
<li>$e^{x^2}$: outside is $e^{(\;)}$, inside is $x^2$. Derivative: $e^{x^2}\cdot2x$.</li>
</ul>
<p>Why it matters far beyond calculus class: a neural network is a long chain of functions inside functions. Training it means finding how the final error changes when you nudge each weight deep inside the chain. That is the chain rule applied over and over, and it has a name: <b>backpropagation</b>.</p>

<h3>9. Exponentials, logs and trig: where their derivatives come from</h3>
<p><b>$e^x$ is its own derivative.</b> For $f(x)=a^x$, the definition gives $\frac{a^{x+h}-a^x}{h}=a^x\cdot\frac{a^h-1}{h}$. So the derivative of any exponential is the exponential itself, times a constant $\frac{a^h-1}{h}$ (as $h\to0$) that depends only on $a$. For $a=2$ that constant is about 0.693; for $a=3$, about 1.099. The number $e\approx2.718$ is <em>defined</em> as the base where that constant is exactly 1. So $(e^x)'=e^x$: a quantity that grows at a rate equal to its own size. That's why $e$ appears in every growth and decay problem.</p>
<p><b>$\ln x$.</b> Since $\ln$ undoes $e$, and the graphs are mirror images across $y=x$, their slopes are reciprocals: $(\ln x)'=\frac1x$.</p>
<p><b>$\sin x$.</b> For a small angle $h$ (in radians), $\sin h\approx h$ and $\cos h\approx1$. Using $\sin(x+h)=\sin x\cos h+\cos x\sin h\approx\sin x+h\cos x$, the difference quotient is about $\cos x$. So $(\sin x)'=\cos x$ and, similarly, $(\cos x)'=-\sin x$. Picture a point going round the unit circle: its height is $\sin x$, and its upward speed is greatest when it's at the side, where $\cos x=1$. This only works in radians, which is why calculus always uses them.</p>
<table><tr><th>Function</th><th>Derivative</th><th>Why, in one line</th></tr>
<tr><td>$x^n$</td><td>$nx^{n-1}$</td><td>one $h$ survives from expanding $(x+h)^n$</td></tr>
<tr><td>$e^x$</td><td>$e^x$</td><td>$e$ is chosen so this is true</td></tr>
<tr><td>$a^x$</td><td>$a^x\ln a$</td><td>$a^x=e^{x\ln a}$, then chain rule</td></tr>
<tr><td>$\ln x$</td><td>$\frac1x$</td><td>inverse of $e^x$: slopes flip</td></tr>
<tr><td>$\sin x$</td><td>$\cos x$</td><td>small angles: $\sin h\approx h$</td></tr>
<tr><td>$\cos x$</td><td>$-\sin x$</td><td>same argument, shifted a quarter turn</td></tr>
</table>

<h3>10. Reading a graph with derivatives</h3>
<p>Because $f'$ is the slope, its sign tells you the direction:</p>
<ul>
<li>$f'(x)&gt;0$: the function is going <b>up</b> there.</li>
<li>$f'(x)&lt;0$: going <b>down</b>.</li>
<li>$f'(x)=0$: momentarily <b>flat</b>. This is a <b>critical point</b>: the top of a hill, the bottom of a valley, or a flat ledge.</li>
</ul>
<p>The <b>second derivative</b> $f''$ is the derivative of the derivative: how fast the slope itself is changing. For position, $f'$ is velocity and $f''$ is acceleration. On a graph:</p>
<ul>
<li>$f''&gt;0$: slope increasing, curve bends upward like a cup. A flat point here is a <b>minimum</b>.</li>
<li>$f''&lt;0$: slope decreasing, curve bends downward like a cap. A flat point here is a <b>maximum</b>.</li>
</ul>
<p>Why: at the bottom of a valley the slope goes from negative (downhill) through zero to positive (uphill), so the slope is increasing, $f''&gt;0$. The hilltop is the reverse.</p>

<h3>11. Optimisation: the payoff</h3>
<p>The best (biggest or smallest) value of a smooth function happens either where it's flat or at the edge of the allowed range. So to optimise: write the quantity as a function of one variable, set its derivative to zero, solve, and check the endpoints. This is how engineers size beams, how economists find the profit-maximising price, and (in thousands of dimensions at once) how machine learning finds good model weights.</p>

<h3>12. Linear approximation and Newton's method</h3>
<p>Since a curve looks straight up close, near a point $a$ we can replace it by its tangent line:</p>
$$f(x)\approx f(a)+f'(a)(x-a).$$
<p>Example: $\sqrt{4.1}$. Use $f=\sqrt x$, $a=4$, $f'(4)=\frac{1}{2\sqrt4}=0.25$. So $\sqrt{4.1}\approx2+0.25(0.1)=2.025$. The true value is 2.02485. Not bad for mental arithmetic.</p>
<p>Turn this around to <b>solve equations</b>. To find where $f(x)=0$, start with a guess $x_n$, follow the tangent line down to where it crosses zero, and use that as your next guess:</p>
$$x_{n+1}=x_n-\frac{f(x_n)}{f'(x_n)}.$$
<p>This is <b>Newton's method</b>. For $\sqrt2$, solve $x^2-2=0$ starting from $x_0=1$: you get $1.5$, then $1.41667$, then $1.4142157$. The number of correct digits roughly doubles each step. Your calculator does something very like this.</p>
<!--fig-->

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: chain and product together</b><p>Differentiate $y=x^2e^{3x}$.</p>
<p>It's a product of $x^2$ and $e^{3x}$, so start with the product rule: (derivative of first)×(second) + (first)×(derivative of second).</p>
<p>Derivative of $x^2$ is $2x$. Derivative of $e^{3x}$ needs the chain rule: outside $e^{(\;)}$ stays $e^{3x}$, times the inside's derivative 3, giving $3e^{3x}$.</p>
<p>$y'=2x\cdot e^{3x}+x^2\cdot3e^{3x}=xe^{3x}(2+3x)$.</p>
<p>Sanity check: at $x=0$ the function is 0 and flat-ish; $y'(0)=0$. Good.</p></div>

<div class="ex"><b>Example 2: the open box</b><p>A 30 cm × 30 cm sheet of card. Cut a square of side $x$ from each corner and fold up the sides. What $x$ gives the biggest box?</p>
<p><b>Set up.</b> The base becomes $(30-2x)$ on each side and the height is $x$, so $V(x)=x(30-2x)^2$, for $0\le x\le15$.</p>
<p><b>Think first.</b> $x=0$ gives no height; $x=15$ gives no base. Both have $V=0$, so the best box is somewhere in between, where the graph is flat.</p>
<p><b>Differentiate</b> (product rule, chain rule on the square): $V'=1\cdot(30-2x)^2+x\cdot2(30-2x)(-2)=(30-2x)\big[(30-2x)-4x\big]=(30-2x)(30-6x)$.</p>
<p><b>Solve</b> $V'=0$: $x=15$ (no box) or $x=5$.</p>
<p><b>Answer.</b> $V(5)=5\times20^2=2000$ cm³. Try $x=4$ (1936) and $x=6$ (1944) to confirm it's a maximum.</p></div>
<!--fig-->

<div class="ex"><b>Example 3: related rates</b><p>A ladder 5 m long leans against a wall. Its foot slides away at 0.5 m/s. How fast is the top sliding down when the foot is 3 m from the wall?</p>
<p>Let $x$ = foot distance, $y$ = top height. Pythagoras holds at every moment: $x^2+y^2=25$. Both change with time, so differentiate both sides with respect to $t$ (chain rule on each): $2x\frac{dx}{dt}+2y\frac{dy}{dt}=0$.</p>
<p>When $x=3$, $y=4$. Plug in: $2(3)(0.5)+2(4)\frac{dy}{dt}=0$, so $\frac{dy}{dt}=-0.375$ m/s. The top is falling at 37.5 cm/s, and it speeds up as the ladder gets flatter.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Forgetting the inside derivative.</b> $(\sin3x)'=3\cos3x$, not $\cos3x$. Whenever there's something other than plain $x$ inside, multiply by its derivative.</p>
<p><b>Product of derivatives.</b> $(fg)'\ne f'g'$. Remember the rectangle: two strips.</p>
<p><b>Assuming flat means max or min.</b> $x^3$ is flat at 0 but just keeps rising: a flat ledge, neither. Always check with $f''$ or nearby values.</p>
<p><b>Degrees.</b> $(\sin x)'=\cos x$ only in radians.</p>
<p><b>Forgetting endpoints</b> in optimisation: sometimes the best value is at the edge, where the graph isn't flat.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Explain, without symbols, why the speed of the stone at $t=2$ isn't $\frac00$.</li>
<li>Draw the rectangle and explain where both terms of the product rule come from, and why the corner piece disappears.</li>
<li>Explain the chain rule using gears, then apply it to $\cos(x^2)$.</li>
<li>Why does a minimum have $f''&gt;0$?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Using the definition (no rules), find the derivative of $f(x)=3x^2+x$.</p><details><summary>Show solution</summary><p>$\frac{3(x+h)^2+(x+h)-3x^2-x}{h}=\frac{6xh+3h^2+h}{h}=6x+3h+1\to6x+1$.</p></details></div>
<div class="prob"><p>Differentiate $x^3e^{2x}$.</p><details><summary>Show solution</summary><p>Product rule with chain rule on $e^{2x}$: $3x^2e^{2x}+2x^3e^{2x}=x^2e^{2x}(3+2x)$.</p></details></div>
<div class="prob"><p>Differentiate $\ln(\cos x)$ and $\sqrt{1+x^4}$.</p><details><summary>Show solution</summary><p>Chain rule each time. $\frac{1}{\cos x}\cdot(-\sin x)=-\tan x$. $\frac12(1+x^4)^{-1/2}\cdot4x^3=\frac{2x^3}{\sqrt{1+x^4}}$.</p></details></div>
<div class="prob"><p>The sigmoid used in machine learning is $\sigma(x)=\frac{1}{1+e^{-x}}$. Show $\sigma'=\sigma(1-\sigma)$.</p><details><summary>Show solution</summary><p>Write $\sigma=(1+e^{-x})^{-1}$. Chain rule: $\sigma'=-(1+e^{-x})^{-2}\cdot(-e^{-x})=\frac{e^{-x}}{(1+e^{-x})^2}=\frac{1}{1+e^{-x}}\cdot\frac{e^{-x}}{1+e^{-x}}$. The second factor is $1-\sigma$.</p></details></div>
<div class="prob"><p>A spherical balloon's radius grows at 2 cm/s. How fast is its volume growing when $r=10$ cm?</p><details><summary>Show solution</summary><p>$V=\frac43\pi r^3$, so $\frac{dV}{dt}=4\pi r^2\frac{dr}{dt}=4\pi(100)(2)\approx2513$ cm³/s. Note $4\pi r^2$ is the surface area: the volume grows by a thin shell.</p></details></div>
<div class="prob"><p>Find and classify the critical points of $f(x)=x^3-3x$.</p><details><summary>Show solution</summary><p>$f'=3x^2-3=0\Rightarrow x=\pm1$. $f''=6x$: at $x=-1$, $f''&lt;0$, a maximum ($f=2$); at $x=1$, $f''&gt;0$, a minimum ($f=-2$).</p></details></div>
<div class="prob"><p>Estimate $\sqrt[3]{8.3}$ with a linear approximation.</p><details><summary>Show solution</summary><p>$f=x^{1/3}$, $a=8$, $f'(8)=\frac13\cdot8^{-2/3}=\frac1{12}$. $2+\frac{0.3}{12}=2.025$ (true: 2.0247).</p></details></div>
<div class="prob"><p>Do two Newton steps for $\cos x=x$ starting at $x_0=1$.</p><details><summary>Show solution</summary><p>$g=\cos x-x$, $g'=-\sin x-1$. $x_1=1-\frac{-0.4597}{-1.8415}=0.7504$, $x_2\approx0.7391$.</p></details></div>
</div>
''', ['d1-10'])
