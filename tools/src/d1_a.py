L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-1', 'Foundation', r'''
<p>Everything else in this curriculum is built from five operations on numbers. You already know how to do them; this lesson is about doing them <em>fluently</em> and seeing the structure behind them, because that structure comes back in algebra, chemistry, finance and machine learning.</p>

<h2>Core ideas</h2>
<h3>Fractions are division you haven't finished yet</h3>
<p>$\frac{a}{b}$ means "$a$ divided by $b$". The rules all follow from that:</p>
<ul>
<li><b>Multiply:</b> tops times tops, bottoms times bottoms. $\frac{2}{3}\cdot\frac{5}{7}=\frac{10}{21}$.</li>
<li><b>Divide:</b> multiply by the reciprocal. $\frac{2}{3}\div\frac{5}{7}=\frac{2}{3}\cdot\frac{7}{5}=\frac{14}{15}$.</li>
<li><b>Add:</b> you can only add pieces of the same size, so get a common denominator first. $\frac{1}{4}+\frac{1}{6}=\frac{3}{12}+\frac{2}{12}=\frac{5}{12}$.</li>
<li><b>Simplify</b> by dividing top and bottom by their greatest common factor: $\frac{18}{24}=\frac{3}{4}$.</li>
</ul>

<h3>Ratios and proportions</h3>
<p>A ratio $a:b$ compares two quantities. A proportion says two ratios are equal, $\frac{a}{b}=\frac{c}{d}$, which you solve by cross-multiplying: $ad=bc$. This is the single most used tool in chemistry (stoichiometry), recipe scaling, map scales and unit conversion.</p>

<h3>Percentages are multipliers</h3>
<p>"Percent" means "per hundred", so $p\%=\frac{p}{100}$. The habit that separates fluent people from everyone else: <b>treat a percent change as a multiplication</b>.</p>
$$\text{increase by }p\% \;\Rightarrow\; \times\left(1+\tfrac{p}{100}\right)\qquad \text{decrease by }p\% \;\Rightarrow\; \times\left(1-\tfrac{p}{100}\right)$$
<p>So a 25% rise then a 20% fall is $1.25\times0.80=1.00$: you're back where you started. Successive changes multiply; they do not add.</p>
<div class="viz" data-viz="percent"></div>

<h3>Exponents</h3>
<p>$a^n$ means $a$ multiplied by itself $n$ times. Every exponent rule comes from counting factors:</p>
$$a^m a^n=a^{m+n}\qquad \frac{a^m}{a^n}=a^{m-n}\qquad (a^m)^n=a^{mn}\qquad (ab)^n=a^nb^n$$
<p>Then the definitions that keep those rules consistent: $a^0=1$ (because $a^n/a^n=a^{0}$ must equal 1), $a^{-n}=\frac{1}{a^n}$, and $a^{1/n}=\sqrt[n]{a}$, so $a^{m/n}=\left(\sqrt[n]{a}\right)^m$.</p>
<h3>Scientific notation and orders of magnitude</h3>
<p>Science handles huge and tiny numbers as $m\times10^k$ with $1\le m&lt;10$. Avogadro's number is $6.022\times10^{23}$; an electron's mass is $9.11\times10^{-31}$ kg. Multiply by multiplying the $m$'s and adding the $k$'s. Thinking in powers of ten ("is this $10^3$ or $10^6$?") is how scientists sanity-check every answer.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b>
<p>A solution is 12% salt by mass. How many grams of salt are in 350 g of solution, and how much water must you add to dilute it to 8%?</p>
<p>Salt $=0.12\times350=42$ g. After dilution the salt is unchanged, but it must be 8% of the new total: $42=0.08\,T$, so $T=525$ g. Add $525-350=175$ g of water.</p></div>

<h2>Where it's used</h2>
<p>Unit conversions and dilutions in the lab, drug dosing in mg/kg, compound interest, growth rates of cell cultures, learning rates and percentages in ML papers, and every "back-of-the-envelope" estimate in engineering.</p>

<h2>Common mistakes</h2>
<div class="callout warn"><p>Adding percentages that should be multiplied. Writing $\frac{a+b}{c+d}$ for $\frac{a}{c}+\frac{b}{d}$. Thinking $(a+b)^2=a^2+b^2$ (it's $a^2+2ab+b^2$). Forgetting that $-3^2=-9$ but $(-3)^2=9$.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Compute $\frac{3}{8}+\frac{5}{12}$ and $\frac{3}{8}\div\frac{5}{12}$.</p><details><summary>Show solution</summary><p>LCD is 24: $\frac{9}{24}+\frac{10}{24}=\frac{19}{24}$. Division: $\frac{3}{8}\cdot\frac{12}{5}=\frac{36}{40}=\frac{9}{10}$.</p></details></div>
<div class="prob"><p>A price rises 10% then 10% again. What is the total percent increase?</p><details><summary>Show solution</summary><p>$1.1\times1.1=1.21$, so 21%, not 20%.</p></details></div>
<div class="prob"><p>Simplify $\dfrac{(2x^3)^2\,x^{-1}}{4x^{2}}$.</p><details><summary>Show solution</summary><p>$(2x^3)^2=4x^6$. Then $\frac{4x^6\cdot x^{-1}}{4x^2}=x^{6-1-2}=x^3$.</p></details></div>
<div class="prob"><p>Evaluate $27^{2/3}$ and $16^{-3/4}$ without a calculator.</p><details><summary>Show solution</summary><p>$27^{2/3}=(\sqrt[3]{27})^2=3^2=9$. $16^{-3/4}=1/(\sqrt[4]{16})^3=1/2^3=1/8$.</p></details></div>
<div class="prob"><p>A bacterial colony grows 8% per hour. Roughly how long does it take to double? (Hint: try multiplying $1.08$ by itself.)</p><details><summary>Show solution</summary><p>$1.08^9\approx1.999$, so about 9 hours. The "rule of 72" gives $72/8=9$ as a shortcut; you'll see why it works in the logarithms lesson.</p></details></div>
<div class="prob"><p>$(3.0\times10^{8})\times(2.5\times10^{-6})=?$</p><details><summary>Show solution</summary><p>$7.5\times10^{2}=750$.</p></details></div>
</div>
''')

add('d1-2', 'Foundation', r'''
<p>Algebra is arithmetic with unknowns. Its whole job is to let you write down a relationship once and then rearrange it to get whatever you need. Every formula in physics, chemistry and engineering is used this way.</p>

<h2>Core ideas</h2>
<h3>Equations: do the same thing to both sides</h3>
<p>An equation is a balance. Any operation applied to both sides (except dividing by zero) keeps it true. To solve, undo operations in reverse order. For $3(x-4)+5=20$: subtract 5, divide by 3, add 4, giving $x=9$.</p>
<p>Rearranging formulas works identically. From $PV=nRT$, solving for $T$ gives $T=\frac{PV}{nR}$.</p>

<h3>Systems of linear equations</h3>
<p>Two unknowns need two independent equations. Eliminate one variable by adding multiples of the equations:</p>
$$\begin{cases}2x+3y=12\\ x-y=1\end{cases}\;\Rightarrow\;\text{multiply 2nd by 3 and add: }5x=15,\;x=3,\;y=2.$$
<p>Geometrically each equation is a line and the solution is where they cross. Parallel lines give no solution; identical lines give infinitely many. This exact picture, scaled up to thousands of variables, is linear algebra.</p>

<h3>Inequalities</h3>
<p>Solve them like equations, with one twist: <b>multiplying or dividing by a negative number flips the inequality</b>. $-2x&lt;6\Rightarrow x&gt;-3$. For absolute values, $|x-a|&lt;r$ means "within $r$ of $a$": $a-r&lt;x&lt;a+r$. That's how tolerances are written in engineering.</p>

<h3>Polynomials</h3>
<p>A polynomial is a sum of terms $a_nx^n+\dots+a_1x+a_0$; its <b>degree</b> is the highest power. You add them by collecting like terms and multiply them by distributing every term over every term.</p>

<h3>Factoring</h3>
<p>Factoring is multiplication run backwards, and it's how you find roots: if a product is zero, one factor is zero. Tools, in the order to try them:</p>
<ol>
<li>Common factor: $6x^3-9x^2=3x^2(2x-3)$.</li>
<li>Special forms: $a^2-b^2=(a-b)(a+b)$, $a^2\pm2ab+b^2=(a\pm b)^2$.</li>
<li>Trinomials $x^2+bx+c$: find two numbers that multiply to $c$ and add to $b$. $x^2-x-6=(x-3)(x+2)$.</li>
<li>When nothing factors nicely, the <b>quadratic formula</b> solves $ax^2+bx+c=0$:</li>
</ol>
$$x=\frac{-b\pm\sqrt{b^2-4ac}}{2a}$$
<p>It comes from completing the square, and the <b>discriminant</b> $b^2-4ac$ tells you whether there are two, one or zero real roots. Move the sliders and watch the roots appear and vanish:</p>
<div class="viz" data-viz="quadratic"></div>
<p>For higher-degree polynomials, the factor theorem helps: if $p(r)=0$ then $(x-r)$ is a factor, and polynomial division gives the rest.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A ball is thrown upward: $h(t)=-4.9t^2+14.7t+2$ metres. When does it hit the ground?</p>
<p>Set $h=0$: $a=-4.9,\;b=14.7,\;c=2$. Discriminant $=14.7^2+4(4.9)(2)=216.09+39.2=255.29$, $\sqrt{\;}\approx15.98$. So $t=\frac{-14.7\pm15.98}{-9.8}$, giving $t\approx3.13$ s (the negative root is before the throw, so discard it).</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><p>Cancelling terms instead of factors: $\frac{x+3}{x}\neq3$. Dividing both sides by a variable that could be zero, which loses solutions: from $x^2=3x$ you must factor $x(x-3)=0$ to keep $x=0$. Forgetting to flip an inequality.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Solve for $r$: $A=\pi r^2 h/3$.</p><details><summary>Show solution</summary><p>$r=\sqrt{3A/(\pi h)}$.</p></details></div>
<div class="prob"><p>Solve $\;3x+2y=7,\;5x-4y=8$.</p><details><summary>Show solution</summary><p>Double the first: $6x+4y=14$; add to the second: $11x=22$, $x=2$, then $y=1/2$.</p></details></div>
<div class="prob"><p>Factor $2x^2+7x+3$ and $x^4-16$.</p><details><summary>Show solution</summary><p>$(2x+1)(x+3)$. $x^4-16=(x^2-4)(x^2+4)=(x-2)(x+2)(x^2+4)$.</p></details></div>
<div class="prob"><p>Solve $|2x-5|\le3$.</p><details><summary>Show solution</summary><p>$-3\le2x-5\le3\Rightarrow2\le2x\le8\Rightarrow1\le x\le4$.</p></details></div>
<div class="prob"><p>For which $k$ does $x^2+kx+9=0$ have exactly one real root?</p><details><summary>Show solution</summary><p>Discriminant zero: $k^2-36=0$, so $k=\pm6$.</p></details></div>
<div class="prob"><p>Show that $x=1$ is a root of $x^3-6x^2+11x-6$ and factor it completely.</p><details><summary>Show solution</summary><p>$1-6+11-6=0$. Dividing by $(x-1)$ gives $x^2-5x+6=(x-2)(x-3)$, so $(x-1)(x-2)(x-3)$.</p></details></div>
</div>
''', ['d1-1'])

add('d1-3', 'Foundation', r'''
<p>A function is a rule that takes an input and gives exactly one output. That idea is the backbone of science: position as a function of time, reaction rate as a function of temperature, a neural network as a function from images to labels.</p>

<h2>Core ideas</h2>
<h3>Definition, domain and range</h3>
<p>We write $f:X\to Y$, $x\mapsto f(x)$. The <b>domain</b> is the set of allowed inputs; the <b>range</b> is the set of outputs that actually occur. For $f(x)=\sqrt{x-2}$ the domain is $x\ge2$ (you can't take a real square root of a negative) and the range is $y\ge0$. For $g(x)=\frac{1}{x}$ the domain excludes $0$.</p>
<p>"Exactly one output" is the key word. A circle $x^2+y^2=1$ is not a function of $x$ because $x=0$ gives two $y$ values. Graphically: a function passes the <b>vertical line test</b>.</p>

<h3>Reading graphs</h3>
<p>The graph of $f$ is all points $(x,f(x))$. From a graph you should be able to read off: zeros (where it crosses the $x$-axis), intercepts, where it increases or decreases, maxima and minima, and behaviour as $x\to\pm\infty$. Learn the shapes of the basic families by heart: lines, $x^2$, $x^3$, $\sqrt{x}$, $1/x$, $|x|$, $e^x$, $\ln x$, $\sin x$.</p>

<h3>Transformations</h3>
<p>Once you know a basic shape, every variation is a transformation of it:</p>
<table><tr><th>Formula</th><th>Effect on graph of $f$</th></tr>
<tr><td>$f(x)+k$</td><td>shift up by $k$</td></tr>
<tr><td>$f(x-h)$</td><td>shift <em>right</em> by $h$</td></tr>
<tr><td>$a\,f(x)$</td><td>vertical stretch by $a$ (flip if $a&lt;0$)</td></tr>
<tr><td>$f(bx)$</td><td>horizontal squeeze by $b$</td></tr>
<tr><td>$f(-x)$</td><td>reflect across the $y$-axis</td></tr></table>
<div class="viz" data-viz="transform"></div>

<h3>Composition</h3>
<p>$(f\circ g)(x)=f(g(x))$: apply $g$ first, then $f$. If $g(x)=x+1$ and $f(x)=x^2$, then $f(g(x))=(x+1)^2$ but $g(f(x))=x^2+1$. Order matters. Composition is how complex systems are built from simple parts, and a deep neural network is literally a long composition of simple functions. The chain rule in calculus is the rule for differentiating compositions.</p>

<h3>Inverses</h3>
<p>The inverse $f^{-1}$ undoes $f$: $f^{-1}(f(x))=x$. To find it, write $y=f(x)$, swap $x$ and $y$, solve for $y$. Its graph is the mirror image of $f$ across the line $y=x$.</p>
<p>Only <b>one-to-one</b> functions (each output from a single input; the horizontal line test) have inverses. $x^2$ isn't one-to-one, so we restrict it to $x\ge0$ to get $\sqrt{x}$ as its inverse. The same trick defines $\arcsin$, $\arccos$ and $\arctan$.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Find the inverse of $f(x)=\dfrac{2x+1}{x-3}$.</p>
<p>$y=\frac{2x+1}{x-3}$. Swap: $x=\frac{2y+1}{y-3}$. Then $x(y-3)=2y+1\Rightarrow xy-2y=3x+1\Rightarrow y=\frac{3x+1}{x-2}$. So $f^{-1}(x)=\frac{3x+1}{x-2}$, with domain $x\neq2$ (which is the range of $f$).</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><p>Confusing $f^{-1}(x)$ (inverse) with $\frac{1}{f(x)}$ (reciprocal). Shifting the wrong direction with $f(x-h)$. Composing in the wrong order.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find the domain of $h(x)=\dfrac{\sqrt{x+4}}{x^2-9}$.</p><details><summary>Show solution</summary><p>Need $x\ge-4$ and $x\neq\pm3$: $[-4,-3)\cup(-3,3)\cup(3,\infty)$.</p></details></div>
<div class="prob"><p>If $f(x)=2x-1$ and $g(x)=x^2$, compute $f(g(3))$, $g(f(3))$, and $f(f(x))$.</p><details><summary>Show solution</summary><p>$f(9)=17$; $g(5)=25$; $f(2x-1)=4x-3$.</p></details></div>
<div class="prob"><p>Describe how to get the graph of $y=-2(x+1)^2+3$ from $y=x^2$.</p><details><summary>Show solution</summary><p>Shift left 1, stretch vertically by 2, reflect over the $x$-axis, shift up 3. Vertex at $(-1,3)$, opening downward.</p></details></div>
<div class="prob"><p>Find $f^{-1}$ for $f(x)=e^{2x}+1$.</p><details><summary>Show solution</summary><p>$x=e^{2y}+1\Rightarrow y=\tfrac12\ln(x-1)$, for $x&gt;1$.</p></details></div>
<div class="prob"><p>Is $f(x)=x^3+x$ invertible? Why?</p><details><summary>Show solution</summary><p>Yes. It's strictly increasing (sum of two increasing functions), so it passes the horizontal line test, even though its inverse has no simple formula.</p></details></div>
</div>
''', ['d1-2'])

add('d1-4', 'Foundation', r'''
<p>Coordinate geometry (also called analytic geometry) is Descartes' great trick: turn shapes into equations so you can solve geometry with algebra. Every computer graphic, CAD model, robot path and GPS fix works this way.</p>

<h2>Core ideas</h2>
<h3>Distance and midpoint</h3>
<p>Between $(x_1,y_1)$ and $(x_2,y_2)$, Pythagoras gives the distance</p>
$$d=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2},\qquad M=\left(\tfrac{x_1+x_2}{2},\tfrac{y_1+y_2}{2}\right).$$
<p>In 3D just add a $(z_2-z_1)^2$ term. In $n$ dimensions, the same formula is the "Euclidean distance" used by k-nearest-neighbours and clustering algorithms.</p>

<h3>Lines</h3>
<p>Slope $m=\frac{\Delta y}{\Delta x}=\frac{y_2-y_1}{x_2-x_1}$ measures steepness. The useful forms:</p>
<ul><li>Slope-intercept: $y=mx+b$</li><li>Point-slope: $y-y_1=m(x-x_1)$ (fastest when you know a point and a slope)</li><li>General: $Ax+By=C$ (handles vertical lines)</li></ul>
<p>Parallel lines share a slope. Perpendicular slopes multiply to $-1$: $m_1m_2=-1$.</p>
<div class="viz" data-viz="line"></div>

<h3>Distance from a point to a line</h3>
$$d=\frac{|Ax_0+By_0-C|}{\sqrt{A^2+B^2}}$$
<p>This shows up in support vector machines, where the "margin" is exactly this distance.</p>

<h3>Circles and conics</h3>
<p>A circle with centre $(h,k)$ and radius $r$ is every point at distance $r$: $(x-h)^2+(y-k)^2=r^2$. If you're given $x^2+y^2-6x+4y-12=0$, complete the square to read off centre $(3,-2)$ and radius $5$.</p>
<p>The other conic sections, all second-degree equations:</p>
<ul><li><b>Ellipse</b> $\frac{x^2}{a^2}+\frac{y^2}{b^2}=1$: planetary orbits.</li>
<li><b>Parabola</b> $y=ax^2$: projectile paths, satellite dishes (the focus collects parallel rays).</li>
<li><b>Hyperbola</b> $\frac{x^2}{a^2}-\frac{y^2}{b^2}=1$: unbound orbits, some navigation systems.</li></ul>

<h3>Intersections</h3>
<p>Where two curves meet is where both equations hold, so solve them simultaneously. A line and a circle can meet 0, 1 (tangent) or 2 times; substitution gives a quadratic, and its discriminant tells you which.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Find the line tangent to the circle $x^2+y^2=25$ at $(3,4)$.</p>
<p>The radius to $(3,4)$ has slope $4/3$. A tangent is perpendicular to the radius, so its slope is $-3/4$. Point-slope: $y-4=-\tfrac34(x-3)$, i.e. $3x+4y=25$.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find the line through $(2,-1)$ perpendicular to $y=4x+7$.</p><details><summary>Show solution</summary><p>Slope $-\tfrac14$: $y+1=-\tfrac14(x-2)$, i.e. $y=-\tfrac14x-\tfrac12$.</p></details></div>
<div class="prob"><p>Centre and radius of $x^2+y^2+8x-2y+8=0$?</p><details><summary>Show solution</summary><p>$(x+4)^2+(y-1)^2=16+1-8=9$. Centre $(-4,1)$, radius 3.</p></details></div>
<div class="prob"><p>Distance from $(1,2)$ to the line $3x-4y=10$.</p><details><summary>Show solution</summary><p>$|3-8-10|/5=15/5=3$.</p></details></div>
<div class="prob"><p>Where does $y=x+1$ meet $x^2+y^2=13$?</p><details><summary>Show solution</summary><p>$x^2+(x+1)^2=13\Rightarrow2x^2+2x-12=0\Rightarrow x^2+x-6=0\Rightarrow x=2$ or $-3$. Points $(2,3)$ and $(-3,-2)$.</p></details></div>
<div class="prob"><p>Show that $A(0,0),\,B(4,0),\,C(2,2\sqrt3)$ form an equilateral triangle.</p><details><summary>Show solution</summary><p>$AB=4$, $AC=\sqrt{4+12}=4$, $BC=\sqrt{4+12}=4$.</p></details></div>
</div>
''', ['d1-2'])

add('d1-5', 'Foundation', r'''
<p>Euclidean geometry is the geometry of flat space, built from a handful of axioms by pure logic. It matters twice: for its results (angles, areas, similar triangles, used everywhere in physics and engineering) and as your first real training in <b>proof</b>.</p>

<h2>Core ideas</h2>
<h3>Angles and parallel lines</h3>
<p>Angles on a straight line sum to $180^\circ$; around a point, $360^\circ$. Vertically opposite angles are equal. When a line crosses two parallel lines, corresponding angles are equal and alternate angles are equal. From this, the angles of any triangle sum to $180^\circ$, and of any $n$-sided polygon to $(n-2)\cdot180^\circ$.</p>

<h3>Triangles</h3>
<p><b>Congruent</b> triangles are identical in shape and size. Enough to prove it: SSS, SAS, ASA, or RHS for right triangles. <b>Similar</b> triangles have the same shape but different size: equal angles, proportional sides. Similarity is the most useful idea here, since it's the basis of scale drawings, trigonometry, and measuring things you can't reach.</p>
<p>If lengths scale by $k$, <b>areas scale by $k^2$ and volumes by $k^3$</b>. This square-cube law explains why ants can lift many times their weight, why large animals need thick legs, and why small devices cool faster.</p>

<h3>Pythagoras</h3>
<p>In a right triangle with legs $a,b$ and hypotenuse $c$: $a^2+b^2=c^2$. One classic proof: arrange four copies of the triangle inside a square of side $a+b$. The leftover hole is a square of side $c$, so $(a+b)^2=4\cdot\tfrac12ab+c^2$, which simplifies to $a^2+b^2=c^2$.</p>

<h3>Circles</h3>
<p>Circumference $2\pi r$, area $\pi r^2$. Arc length $=r\theta$ and sector area $=\tfrac12r^2\theta$ when $\theta$ is in <b>radians</b>, which is why scientists use radians. Key theorems: the angle at the centre is twice the angle at the circumference on the same arc; an angle inscribed in a semicircle is a right angle; a tangent is perpendicular to the radius.</p>

<h3>Areas and volumes</h3>
<table><tr><th>Shape</th><th>Area / volume</th></tr>
<tr><td>Triangle</td><td>$\tfrac12bh$</td></tr><tr><td>Trapezoid</td><td>$\tfrac12(a+b)h$</td></tr>
<tr><td>Cylinder</td><td>$V=\pi r^2h$, surface $2\pi r^2+2\pi rh$</td></tr>
<tr><td>Cone / pyramid</td><td>$V=\tfrac13(\text{base})h$</td></tr>
<tr><td>Sphere</td><td>$V=\tfrac43\pi r^3$, surface $4\pi r^2$</td></tr></table>

<h3>Proof</h3>
<p>A proof is a chain of statements, each justified by an axiom, a definition or an earlier result. Write geometry proofs as two columns: statement and reason. The skill transfers directly to mathematics, algorithms (proving code correct) and scientific argument.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A 1.8 m person casts a 2.4 m shadow while a tree casts a 16 m shadow. How tall is the tree?</p>
<p>Sun rays are parallel, so the triangles are similar: $\frac{h}{16}=\frac{1.8}{2.4}$, giving $h=12$ m.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Each interior angle of a regular hexagon?</p><details><summary>Show solution</summary><p>Sum $=(6-2)180=720^\circ$, so $120^\circ$ each.</p></details></div>
<div class="prob"><p>A TV screen has a 16:9 aspect ratio and a 55-inch diagonal. Find its width and height.</p><details><summary>Show solution</summary><p>Sides $16k,9k$: $k\sqrt{337}=55$, $k\approx2.996$. Width $\approx47.9$ in, height $\approx27.0$ in.</p></details></div>
<div class="prob"><p>A model is built at 1:50 scale. The real building's floor area is 2000 m². What is the model's floor area?</p><details><summary>Show solution</summary><p>Area scales by $(1/50)^2$: $2000/2500=0.8$ m².</p></details></div>
<div class="prob"><p>Prove that the base angles of an isosceles triangle are equal.</p><details><summary>Show solution</summary><p>Let $AB=AC$ and let $M$ be the midpoint of $BC$. Triangles $ABM$ and $ACM$ have $AB=AC$, $BM=CM$, and $AM$ shared, so they're congruent (SSS). Hence $\angle B=\angle C$.</p></details></div>
<div class="prob"><p>A sector has radius 6 cm and angle $\pi/3$. Find the arc length and area.</p><details><summary>Show solution</summary><p>Arc $=6\cdot\pi/3=2\pi\approx6.28$ cm. Area $=\tfrac12\cdot36\cdot\pi/3=6\pi\approx18.85$ cm².</p></details></div>
</div>
''', ['d1-1'])

add('d1-6', 'Foundation', r'''
<p>Trigonometry connects angles to lengths. It starts with triangles, but its real importance is that sine and cosine describe <b>anything that repeats</b>: waves, vibrations, alternating current, orbits, sound, light and signals.</p>

<h2>Core ideas</h2>
<h3>Right-triangle definitions</h3>
<p>For an angle $\theta$ in a right triangle: $\sin\theta=\frac{\text{opp}}{\text{hyp}}$, $\cos\theta=\frac{\text{adj}}{\text{hyp}}$, $\tan\theta=\frac{\text{opp}}{\text{adj}}=\frac{\sin\theta}{\cos\theta}$. By similar triangles these ratios depend only on the angle, not the triangle's size.</p>

<h3>Radians</h3>
<p>A radian is the angle that cuts off an arc equal to the radius. A full turn is $2\pi$ rad $=360^\circ$, so $\pi$ rad $=180^\circ$. Use radians in all calculus and physics. The neat derivative formulas like $\frac{d}{dx}\sin x=\cos x$ only hold in radians.</p>

<h3>The unit circle</h3>
<p>To define trig for any angle, put a point on a circle of radius 1. At angle $\theta$ from the positive $x$-axis, the point is $(\cos\theta,\sin\theta)$. That's the definition. Now negative angles and angles above $90^\circ$ make sense, and the graph of $\sin\theta$ is just the point's height as it goes round:</p>
<div class="viz" data-viz="unitcircle"></div>
<p>Memorise the exact values at $0,\frac{\pi}{6},\frac{\pi}{4},\frac{\pi}{3},\frac{\pi}{2}$: sine goes $0,\frac12,\frac{\sqrt2}{2},\frac{\sqrt3}{2},1$, and cosine runs the same list backwards.</p>

<h3>Identities</h3>
<p>Since the point is on a unit circle, Pythagoras gives the most important identity:</p>
$$\sin^2\theta+\cos^2\theta=1$$
<p>The addition formulas generate almost everything else:</p>
$$\sin(a\pm b)=\sin a\cos b\pm\cos a\sin b\qquad\cos(a\pm b)=\cos a\cos b\mp\sin a\sin b$$
<p>Setting $a=b$ gives the double-angle formulas $\sin2a=2\sin a\cos a$ and $\cos2a=\cos^2a-\sin^2a=1-2\sin^2a$. In the complex numbers lesson you'll see that all of these fall out of one line, $e^{i\theta}=\cos\theta+i\sin\theta$.</p>

<h3>Any triangle</h3>
<p>Law of sines: $\frac{a}{\sin A}=\frac{b}{\sin B}=\frac{c}{\sin C}$. Law of cosines: $c^2=a^2+b^2-2ab\cos C$ (Pythagoras with a correction term). Area $=\tfrac12ab\sin C$.</p>

<h3>Waves</h3>
<p>The general sinusoid $y=A\sin(B(x-C))+D$ has amplitude $A$, period $2\pi/B$, phase shift $C$ and midline $D$. In physics it's usually written $A\sin(\omega t+\phi)$ with angular frequency $\omega=2\pi f$.</p>
<div class="viz" data-viz="sinewave"></div>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Two forces of 30 N and 40 N act on a point with $60^\circ$ between them. How big is the resultant?</p>
<p>The angle opposite the resultant in the force triangle is $180^\circ-60^\circ=120^\circ$: $R^2=30^2+40^2-2(30)(40)\cos120^\circ=900+1600+1200=3700$, so $R\approx60.8$ N.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><p>Calculator in degrees when you need radians (or the reverse). Writing $\sin^{-1}x$ and meaning $1/\sin x$: it means $\arcsin x$. Forgetting that $\arcsin$ only returns angles between $-\pi/2$ and $\pi/2$, so other solutions must be found by symmetry.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Convert $225^\circ$ to radians and find its sine and cosine exactly.</p><details><summary>Show solution</summary><p>$5\pi/4$. Third quadrant, reference angle $\pi/4$: $\sin=\cos=-\frac{\sqrt2}{2}$.</p></details></div>
<div class="prob"><p>Solve $2\sin x=1$ for $0\le x&lt;2\pi$.</p><details><summary>Show solution</summary><p>$\sin x=\tfrac12$: $x=\pi/6$ or $5\pi/6$.</p></details></div>
<div class="prob"><p>Prove $\dfrac{1-\cos2x}{\sin2x}=\tan x$.</p><details><summary>Show solution</summary><p>$\frac{2\sin^2x}{2\sin x\cos x}=\frac{\sin x}{\cos x}$.</p></details></div>
<div class="prob"><p>Find $\cos75^\circ$ exactly.</p><details><summary>Show solution</summary><p>$\cos(45+30)=\frac{\sqrt2}{2}\frac{\sqrt3}{2}-\frac{\sqrt2}{2}\frac12=\frac{\sqrt6-\sqrt2}{4}$.</p></details></div>
<div class="prob"><p>Mains electricity in Europe is $v(t)=325\sin(2\pi\cdot50t)$ volts. Give the amplitude, frequency and period.</p><details><summary>Show solution</summary><p>Amplitude 325 V, frequency 50 Hz, period 0.02 s.</p></details></div>
<div class="prob"><p>From 50 m away, the angle of elevation to a building's top is $38^\circ$. How tall is it?</p><details><summary>Show solution</summary><p>$h=50\tan38^\circ\approx39.1$ m.</p></details></div>
</div>
''', ['d1-5', 'd1-3'])

add('d1-7', 'Foundation', r'''
<p>Exponentials describe anything whose rate of change is proportional to its size: populations, compound interest, radioactive decay, drug clearance, cooling, epidemics, and charging capacitors. Logarithms are their inverse, the tool for asking "how long?" or "what power?"</p>

<h2>Core ideas</h2>
<h3>Exponential functions</h3>
<p>$f(x)=a\cdot b^x$ with $b&gt;0$. If $b&gt;1$ it grows; if $0&lt;b&lt;1$ it decays. The signature property: <b>equal steps in $x$ multiply $y$ by the same factor</b>. Linear growth adds a constant each step; exponential growth multiplies. Over long horizons, any exponential with $b>1$ eventually beats every polynomial.</p>

<h3>The number $e$</h3>
<p>Compound 100% interest $n$ times a year and $(1+\frac1n)^n$ approaches $e\approx2.71828$ as $n\to\infty$. $e$ is special because $e^x$ is the only function equal to its own derivative: its growth rate equals its value. So natural processes are written as $N(t)=N_0e^{kt}$, with $k&gt;0$ for growth and $k&lt;0$ for decay.</p>

<h3>Logarithms</h3>
<p>$\log_b y=x$ means $b^x=y$. A log answers "what power?" So $\log_{10}1000=3$ and $\log_2 32=5$. $\ln$ is $\log_e$.</p>
<div class="viz" data-viz="exp"></div>
<p>The rules mirror the exponent rules:</p>
$$\log(xy)=\log x+\log y\qquad\log\frac{x}{y}=\log x-\log y\qquad\log x^n=n\log x\qquad\log_b x=\frac{\ln x}{\ln b}$$
<p>Logs turn multiplication into addition. That's why slide rules worked, why pH, decibels and the Richter scale are logarithmic, and why ML models maximise log-likelihoods (a product of probabilities becomes a sum that's numerically stable).</p>

<h3>Solving exponential equations</h3>
<p>Take a log of both sides to bring the exponent down. Doubling time for $N_0e^{kt}$: $2=e^{kt}\Rightarrow t_2=\frac{\ln2}{k}\approx\frac{0.693}{k}$. Half-life for decay is the same with $|k|$. The rule of 72 is this formula with $\ln 2\approx0.72$ rounded to work nicely with percentages.</p>

<h3>Log scales</h3>
<p>On a semi-log plot (log $y$ axis), exponentials become straight lines, and the slope is the growth rate. On a log-log plot, power laws $y=ax^k$ become straight lines with slope $k$. Scientists use these plots constantly to spot which kind of relationship their data follows.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Carbon-14 has a half-life of 5730 years. A bone has 30% of its original C-14. How old is it?</p>
<p>$k=\ln2/5730\approx1.21\times10^{-4}$ per year. $0.30=e^{-kt}\Rightarrow t=-\ln0.30/k=1.204/1.21\times10^{-4}\approx9950$ years.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><p>$\log(x+y)\neq\log x+\log y$. $\ln(0)$ and logs of negatives are undefined. Confusing growth rate $k$ with growth factor $e^k$.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Solve $3^{2x-1}=20$.</p><details><summary>Show solution</summary><p>$(2x-1)\ln3=\ln20\Rightarrow x=\frac12\left(1+\frac{\ln20}{\ln3}\right)\approx1.863$.</p></details></div>
<div class="prob"><p>Simplify $\log_2 8+\log_2 4-\log_2 16$.</p><details><summary>Show solution</summary><p>$3+2-4=1$.</p></details></div>
<div class="prob"><p>pH $=-\log_{10}[\text{H}^+]$. How many times more acidic is pH 3 than pH 6?</p><details><summary>Show solution</summary><p>$10^{-3}/10^{-6}=1000$ times.</p></details></div>
<div class="prob"><p>A drug's concentration halves every 6 hours. Starting at 80 mg/L, when does it reach 5 mg/L?</p><details><summary>Show solution</summary><p>$80\to40\to20\to10\to5$: four half-lives, 24 hours.</p></details></div>
<div class="prob"><p>Solve $\ln x+\ln(x-2)=\ln 3$.</p><details><summary>Show solution</summary><p>$x(x-2)=3\Rightarrow x^2-2x-3=0\Rightarrow x=3$ or $-1$. Only $x=3$ is valid, since logs need positive arguments.</p></details></div>
<div class="prob"><p>Show that $\log_b a=1/\log_a b$.</p><details><summary>Show solution</summary><p>$\log_b a=\frac{\ln a}{\ln b}$, and $\log_a b=\frac{\ln b}{\ln a}$.</p></details></div>
</div>
''', ['d1-1', 'd1-3'])

add('d1-8', 'Core', r'''
<p>Complex numbers began as a trick for solving cubic equations and became indispensable. Quantum mechanics is written in them, AC circuit analysis runs on them, and Fourier transforms (the basis of signal processing and MRI) need them. They make rotations and oscillations algebraically simple.</p>

<h2>Core ideas</h2>
<h3>Definition</h3>
<p>Introduce a number $i$ with $i^2=-1$. A complex number is $z=a+bi$ with real part $a$ and imaginary part $b$. Arithmetic is ordinary algebra plus the rule $i^2=-1$:</p>
$$(2+3i)(1-4i)=2-8i+3i-12i^2=14-5i.$$
<p>The <b>conjugate</b> $\bar z=a-bi$ flips the sign of the imaginary part, and $z\bar z=a^2+b^2$ is real. That's how you divide: multiply top and bottom by the conjugate of the denominator.</p>

<h3>The complex plane</h3>
<p>Plot $a+bi$ as the point $(a,b)$. Now a complex number has a <b>modulus</b> $|z|=\sqrt{a^2+b^2}$ (length) and an <b>argument</b> $\arg z=\theta$ (angle from the positive real axis). So</p>
$$z=r(\cos\theta+i\sin\theta).$$
<p>Addition is vector addition. Multiplication is where it gets interesting: <b>multiply the lengths, add the angles</b>. Multiplying by $i$ is a $90^\circ$ rotation. Try it:</p>
<div class="viz" data-viz="complex"></div>

<h3>Euler's formula</h3>
$$e^{i\theta}=\cos\theta+i\sin\theta$$
<p>This is the most important formula in applied mathematics. It follows from the power series of $e^x$, $\sin x$ and $\cos x$ (you'll meet these in sequences and series). It means every complex number can be written $z=re^{i\theta}$, and then multiplication is just exponent rules: $r_1e^{i\theta_1}\cdot r_2e^{i\theta_2}=r_1r_2e^{i(\theta_1+\theta_2)}$. Setting $\theta=\pi$ gives $e^{i\pi}+1=0$.</p>
<p>It also proves your trig identities instantly: $e^{i(a+b)}=e^{ia}e^{ib}$, and expanding both sides and matching real and imaginary parts gives the addition formulas.</p>

<h3>De Moivre and roots</h3>
<p>$(re^{i\theta})^n=r^ne^{in\theta}$. The $n$-th roots of a number are $n$ points equally spaced around a circle. The cube roots of 1 are $1,\;e^{2\pi i/3},\;e^{4\pi i/3}$.</p>

<h3>Why complex numbers are "complete"</h3>
<p>The fundamental theorem of algebra: every polynomial of degree $n$ has exactly $n$ complex roots (counting repeats). Real-coefficient polynomials have non-real roots in conjugate pairs. So $x^2+1=0$ isn't "unsolvable", its roots are $\pm i$.</p>

<h3>Where you'll use them</h3>
<ul><li><b>Oscillations:</b> write $x(t)=\text{Re}(Ae^{i\omega t})$. Differentiating just multiplies by $i\omega$, so differential equations become algebra.</li>
<li><b>Circuits:</b> resistors, capacitors and inductors become complex impedances $R$, $\frac{1}{i\omega C}$, $i\omega L$, and AC circuits obey Ohm's law.</li>
<li><b>Quantum mechanics:</b> wavefunctions are complex; probabilities are $|\psi|^2$.</li>
<li><b>Fourier analysis:</b> any signal is a sum of $e^{i\omega t}$ terms.</li></ul>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Compute $(1+i)^{10}$.</p>
<p>$1+i=\sqrt2\,e^{i\pi/4}$. So $(1+i)^{10}=(\sqrt2)^{10}e^{i10\pi/4}=32\,e^{i5\pi/2}=32\,e^{i\pi/2}=32i$. Expanding with the binomial theorem would take far longer.</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Compute $\dfrac{3+4i}{1-2i}$.</p><details><summary>Show solution</summary><p>$\frac{(3+4i)(1+2i)}{1+4}=\frac{3+6i+4i-8}{5}=-1+2i$.</p></details></div>
<div class="prob"><p>Find $|z|$ and $\arg z$ for $z=-1+\sqrt3 i$.</p><details><summary>Show solution</summary><p>$|z|=2$; second quadrant with reference angle $\pi/3$, so $\arg z=2\pi/3$.</p></details></div>
<div class="prob"><p>Solve $z^2+4z+13=0$.</p><details><summary>Show solution</summary><p>$z=\frac{-4\pm\sqrt{16-52}}{2}=-2\pm3i$.</p></details></div>
<div class="prob"><p>Find all cube roots of $8i$.</p><details><summary>Show solution</summary><p>$8i=8e^{i\pi/2}$. Roots: $2e^{i(\pi/6+2\pi k/3)}$ for $k=0,1,2$: $\sqrt3+i$, $-\sqrt3+i$, $-2i$.</p></details></div>
<div class="prob"><p>Use Euler's formula to show $\cos\theta=\dfrac{e^{i\theta}+e^{-i\theta}}{2}$.</p><details><summary>Show solution</summary><p>$e^{-i\theta}=\cos\theta-i\sin\theta$. Adding to $e^{i\theta}$ cancels the sines: $2\cos\theta$.</p></details></div>
</div>
''', ['d1-6', 'd1-7'])
