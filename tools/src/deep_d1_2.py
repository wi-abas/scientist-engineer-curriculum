L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-2', 'Foundation', r'''
<p>A taxi charges 3 USD to get in plus 2 USD per kilometre, and you have 25 USD. How far can you go? You can answer by <em>undoing</em> the fare: take off the 3 to get 22, then divide by 2 to get 11 km. That reverse-the-steps thinking is all of algebra. Algebra is arithmetic with a letter standing in for the number you do not know yet, so that you can write a relationship <em>once</em> and rearrange it to answer whichever question you need. Every formula in physics, chemistry and engineering is used this way. This lesson explains why the standard moves are legal, and derives the quadratic formula so it is no longer a magic spell.</p>

<h2>Core ideas</h2>

<h3>1. Equations are balances</h3>
<p>An equation says two things are equal, like the two pans of a balance. If you do exactly the same thing to both pans, they stay level. That is the only rule. Add 5 to both sides, multiply both sides by 3, take the square root of both sides: the equation stays true. The one forbidden move is dividing by zero, since "what number times 0 gives 5?" has no answer.</p>
<p>To solve $3(x-4)+5=20$, undo the operations in reverse order: subtract 5 (giving $3(x-4)=15$), divide by 3 ($x-4=5$), add 4 ($x=9$). Check by substituting: $3(5)+5=20$ ✓. Rearranging a formula is the same job with letters. From $PV=nRT$, divide both sides by $nR$ to get $T=\frac{PV}{nR}$.</p>

<h3>2. Two unknowns need two equations</h3>
<p>One equation with two unknowns, like $x-y=1$, has endless solutions: $(2,1)$, $(5,4)$, $(0,-1)$, ... Each equation is a line, and every point on it is a solution. A second equation is a second line, and the solution to both is where the lines cross.</p>
<p><b>Why elimination works.</b> If $A=B$ and $C=D$ then adding the equations gives $A+C=B+D$, which is also true (balance again). So you can add or subtract equations, or multiples of them, to cancel one unknown:</p>
$$\begin{cases}2x+3y=12\\ x-y=1\end{cases}\quad\xrightarrow{\;3\times\text{second}\;}\quad\begin{cases}2x+3y=12\\ 3x-3y=3\end{cases}\quad\xrightarrow{\text{add}}\quad5x=15.$$
<p>So $x=3$, and from $x-y=1$ we get $y=2$. Check in the first: $6+6=12$ ✓.</p>
<!--fig-->
<p>Lines usually cross once. If they are parallel (same slope, different position) there is no solution; if they are the same line there are infinitely many. In the algebra, the first case shows up as a contradiction like $0=5$ and the second as $0=0$. This picture, scaled to thousands of unknowns, is linear algebra.</p>

<h3>3. Inequalities and the flip</h3>
<p>Solve inequalities like equations, with one twist: <b>multiplying or dividing by a negative number reverses the inequality.</b> Why? Take $-2x&lt;6$. Add $2x$ to both sides, which is legal: $0&lt;6+2x$. Subtract 6: $-6&lt;2x$. Divide by the positive 2: $-3&lt;x$. So $x&gt;-3$, the same as dividing by $-2$ and flipping. On the number line, multiplying by $-1$ reflects it, and a reflection turns every "left of" into "right of". Check: $x=0$ gives $0&lt;6$ ✓, and $x=-5$ gives $10&lt;6$ ✗.</p>
<p><b>Absolute value</b> measures distance from 0, so $|x-a|$ is the distance from $x$ to $a$. Then $|x-a|&lt;r$ means "within $r$ of $a$", i.e. $a-r&lt;x&lt;a+r$. This is how engineering tolerances are written: a 10 mm rod, $\pm0.05$, is $|L-10|\le0.05$.</p>

<h3>4. Polynomials and factoring</h3>
<p>A polynomial is a sum of powers of $x$ with number coefficients, $a_nx^n+\dots+a_1x+a_0$; the highest power is its <b>degree</b>. To multiply, distribute every term over every term: $(x+2)(x-5)=x^2-5x+2x-10=x^2-3x-10$.</p>
<p><b>Factoring</b> is multiplication in reverse, and it matters because of the <b>zero-product rule</b>: if $A\cdot B=0$ then $A=0$ or $B=0$ (no number times a nonzero number gives zero). So once a polynomial is factored, its roots can be read off: $(x-5)(x+2)=0$ gives $x=5$ or $x=-2$. Try these in order:</p>
<ol>
<li>Common factor: $6x^3-9x^2=3x^2(2x-3)$.</li>
<li>Special forms: $a^2-b^2=(a-b)(a+b)$ and $a^2\pm2ab+b^2=(a\pm b)^2$.</li>
<li>Trinomials: for $x^2+bx+c$, find two numbers that multiply to $c$ and add to $b$ (since $(x+p)(x+q)=x^2+(p+q)x+pq$). For $x^2-x-6$: $-3$ and $2$, so $(x-3)(x+2)$.</li>
<li>Otherwise, use the quadratic formula.</li>
</ol>

<h3>5. Where the quadratic formula comes from</h3>
<p>The trick is <b>completing the square</b>: turning half of the equation into $(\;\cdot\;)^2$ so that you can take a square root. Start with $ax^2+bx+c=0$. Divide by $a$ and move the constant:</p>
$$x^2+\frac bax=-\frac ca.$$
<p>A square $(x+p)^2=x^2+2px+p^2$ has middle term $2px$. Here $2p=\frac ba$, so $p=\frac b{2a}$. Add $p^2=\frac{b^2}{4a^2}$ to both sides:</p>
$$\left(x+\frac b{2a}\right)^2=\frac{b^2}{4a^2}-\frac ca=\frac{b^2-4ac}{4a^2}.$$
<p>Take the square root of both sides (remembering $\pm$) and solve for $x$:</p>
$$x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}.$$
<p>That is the whole formula. The expression under the root, the <b>discriminant</b> $D=b^2-4ac$, tells you what kind of roots there are. If $D&gt;0$ there are two real roots, if $D=0$ one repeated root (the parabola just touches the axis), and if $D&lt;0$ no real roots, since you cannot take a real square root of a negative. Move the sliders and see the roots merge and disappear:</p>
<div class="viz" data-viz="quadratic"></div>
<p><b>Factor theorem.</b> For higher-degree polynomials, divide $p(x)$ by $(x-r)$: you get $p(x)=q(x)(x-r)+R$ with $R$ a constant. Put $x=r$: $p(r)=R$. So $(x-r)$ divides $p(x)$ exactly when $p(r)=0$. To factor a cubic, hunt for a root $r$ among small integers, then divide it out and finish with the quadratic.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: when does the ball land?</b><p>A ball is thrown upward: $h(t)=-4.9t^2+14.7t+2$ metres. When does it hit the ground?</p>
<p>Set $h=0$ with $a=-4.9,\ b=14.7,\ c=2$. The discriminant is $14.7^2-4(-4.9)(2)=216.09+39.2=255.29$, and $\sqrt{255.29}\approx15.98$. Then $t=\frac{-14.7\pm15.98}{-9.8}$, giving $t\approx3.13$ s or $t\approx-0.13$ s. The negative root is a moment before the throw, so we discard it. The ball lands after about 3.13 s.</p></div>
<!--fig-->

<div class="ex"><b>Example 2: completing the square to find a maximum</b><p>A farmer has 40 m of fence for a rectangular pen against a long wall (no fence needed on the wall side). What dimensions give the biggest area?</p>
<p>Let the two sides perpendicular to the wall be $x$ each; the side parallel to it is $40-2x$. Area $A=x(40-2x)=-2x^2+40x$. Complete the square: $A=-2(x^2-20x)=-2\big[(x-10)^2-100\big]=200-2(x-10)^2$. The square is never negative, so $A$ is biggest when $x=10$, giving $A=200$ m². The pen is 10 m by 20 m.</p></div>

<div class="ex"><b>Example 3: factoring a cubic</b><p>Factor $x^3-6x^2+11x-6$.</p>
<p>Try small integer roots: $p(1)=1-6+11-6=0$, so $(x-1)$ is a factor. Divide: $x^3-6x^2+11x-6=(x-1)(x^2-5x+6)$. The quadratic factors: two numbers multiplying to 6 and adding to $-5$ are $-2$ and $-3$. So $(x-1)(x-2)(x-3)$, with roots 1, 2 and 3.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Cancelling terms instead of factors.</b> $\frac{x+3}{x}\ne3$. You can only cancel something that multiplies the whole numerator and the whole denominator.</p>
<p><b>Dividing by a variable that could be zero.</b> From $x^2=3x$, dividing by $x$ loses the solution $x=0$. Factor instead: $x(x-3)=0$.</p>
<p><b>Forgetting to flip.</b> $-2x&lt;6$ becomes $x&gt;-3$.</p>
<p><b>Dropping the $\pm$</b> when you take a square root, and <b>forgetting to check</b> solutions in the original equation when you squared both sides (squaring can invent answers).</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Explain why adding two equations together is a legal step.</li>
<li>Why does $|x-5|&lt;2$ mean $3&lt;x&lt;7$?</li>
<li>Complete the square on $x^2+6x$ and say what number you added and why.</li>
<li>What does the discriminant being negative tell you about the graph of the parabola?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Solve for $r$: $V=\frac13\pi r^2h$.</p><details><summary>Show solution</summary><p>Multiply by 3: $3V=\pi r^2h$. Divide by $\pi h$: $r^2=\frac{3V}{\pi h}$. So $r=\sqrt{\frac{3V}{\pi h}}$ (positive, since a radius is a length).</p></details></div>
<div class="prob"><p>Solve $3x+2y=7$, $5x-4y=8$.</p><details><summary>Show solution</summary><p>Double the first: $6x+4y=14$. Add to the second: $11x=22$, so $x=2$ and $y=\frac12$.</p></details></div>
<div class="prob"><p>Factor $2x^2+7x+3$ and $x^4-16$.</p><details><summary>Show solution</summary><p>$(2x+1)(x+3)$ (check: $2x^2+6x+x+3$). $x^4-16=(x^2-4)(x^2+4)=(x-2)(x+2)(x^2+4)$; the last factor has no real roots.</p></details></div>
<div class="prob"><p>Solve $|2x-5|\le3$.</p><details><summary>Show solution</summary><p>$-3\le2x-5\le3$. Add 5: $2\le2x\le8$. So $1\le x\le4$.</p></details></div>
<div class="prob"><p>For which $k$ does $x^2+kx+9=0$ have exactly one real root?</p><details><summary>Show solution</summary><p>Discriminant zero: $k^2-36=0$, so $k=\pm6$ (roots $x=\mp3$).</p></details></div>
<div class="prob"><p>Solve $x^2-6x+2=0$ by completing the square, then check with the formula.</p><details><summary>Show solution</summary><p>$x^2-6x=-2\Rightarrow(x-3)^2=7\Rightarrow x=3\pm\sqrt7$. Formula: $\frac{6\pm\sqrt{36-8}}2=3\pm\sqrt7$ ✓.</p></details></div>
<div class="prob"><p>Solve $\dfrac{3}{x-1}+\dfrac{2}{x+1}=1$.</p><details><summary>Show solution</summary><p>Multiply by $(x-1)(x+1)$: $3(x+1)+2(x-1)=x^2-1$, so $5x+1=x^2-1$, i.e. $x^2-5x-2=0$. $x=\frac{5\pm\sqrt{33}}2\approx5.37$ or $-0.37$. Neither is $\pm1$, so both are valid.</p></details></div>
</div>
''', ['d1-1'])
