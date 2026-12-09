L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-3', 'Foundation', r'''
<p>Here is a small puzzle. Look at a weather chart for one day: 10&deg;C at 6 am, climbing to 20&deg;C at 3 pm, then falling back to 12&deg;C at midnight. If I tell you the <em>time</em>, you can tell me the temperature. But if I tell you the <em>temperature</em> is 15&deg;C, can you tell me the time? No: it was 15&deg;C once on the way up and once on the way down. Going forwards (time $\to$ temperature) has exactly one answer. Going backwards (temperature $\to$ time) does not. That asymmetry is the whole idea of this lesson. A <b>function</b> is a rule where every input has exactly one output, and an <b>inverse</b> only exists when the backwards direction is also unambiguous. Along the way you will learn to read graphs, to reshape one graph into another without recomputing anything, and to chain rules together, which is how everything from unit conversions to deep neural networks is built.</p>

<h2>Core ideas</h2>

<h3>1. A function is a machine with one rule</h3>
<p>Take the rule "square the input, then add 1". Feed in 3 and out comes 10. Feed in $-3$ and out comes 10 again. Feed in 0 and out comes 1. We name the rule $f$ and write $f(x)=x^2+1$, so $f(3)=10$, $f(-3)=10$, $f(0)=1$.</p>
<p>Two different inputs can give the same output (3 and $-3$ both give 10), and that is allowed. What is <em>not</em> allowed is one input giving two outputs. That single requirement, <b>each input has exactly one output</b>, is the definition. We write $f:X\to Y$ to say the rule takes inputs from a set $X$ and produces outputs in a set $Y$.</p>
<p>Two sets matter. The <b>domain</b> is the set of inputs the rule can accept. The <b>range</b> is the set of outputs that actually come out. For $f(x)=x^2+1$ any real number can go in, so the domain is all real numbers. But $x^2\ge0$, so $f(x)\ge1$ always, and the range is $y\ge1$. Nothing you feed in will ever produce 0.5.</p>

<h3>2. Where domains come from</h3>
<p>Domains are not arbitrary. They are the places where the rule actually makes sense, and each restriction has a reason.</p>
<ul>
<li><b>Division:</b> $g(x)=\frac1x$. To compute $\frac1x$ you ask "what number times $x$ gives 1?" If $x=0$ the answer would have to satisfy $0\cdot?=1$, and nothing does. So $0$ is excluded.</li>
<li><b>Even roots:</b> $f(x)=\sqrt{x-2}$. A square root asks "what number squared gives this?" Real numbers squared are never negative, so we need $x-2\ge0$, i.e. $x\ge2$. The output of $\sqrt{\;}$ is by convention the non-negative root, so the range is $y\ge0$.</li>
<li><b>Logarithms</b> (later in this course) need a positive input, for a similar reason.</li>
<li><b>Real-world limits:</b> if $A(r)=\pi r^2$ is the area of a circular puddle, a radius of $-3$ cm is meaningless, so the domain is $r\ge0$ even though the formula would accept it.</li>
</ul>
<p>To find the domain, scan the formula for the three danger signs: a denominator, an even root, a log. Then solve for where each is safe.</p>

<h3>3. Is it a function? The vertical line test, and why it works</h3>
<p>Take the circle $x^2+y^2=1$. At $x=0$, both $y=1$ and $y=-1$ satisfy it. One input, two outputs, so $y$ is <em>not</em> a function of $x$. On a graph, "one input" means a vertical line at that $x$-value, and "two outputs" means that line hits the curve twice. So a curve is the graph of a function exactly when <b>no vertical line crosses it more than once</b>. The top half of the circle, $y=\sqrt{1-x^2}$, passes the test and is a function.</p>
<!--fig-->

<h3>4. Reading a graph</h3>
<p>The graph of $f$ is the set of all points $(x,f(x))$. It is a picture of the whole table of values at once. Things to read off:</p>
<ul>
<li><b>Zeros:</b> where the curve meets the $x$-axis ($f(x)=0$).</li>
<li><b>Intercept:</b> where it meets the $y$-axis, the value $f(0)$.</li>
<li><b>Increasing / decreasing:</b> where the curve rises or falls as you move right.</li>
<li><b>Highest and lowest points</b> (maxima and minima).</li>
<li><b>End behaviour:</b> what happens as $x$ gets very large or very negative.</li>
</ul>
<p>Learn the basic shapes: the straight line, $x^2$ (bowl), $x^3$ (S-shape), $\sqrt x$ (half a sideways bowl), $\frac1x$ (two branches), $|x|$ (V-shape), $e^x$ and $\ln x$, $\sin x$ (wave). Every other graph in this course is built from these by the next two ideas.</p>

<h3>5. Transformations: why $f(x-3)$ moves right</h3>
<p>Suppose you know the graph of $f(x)=x^2$. How do you get the graph of $(x-3)^2$ without computing a new table? Work out where the bottom of the bowl goes. For $f$, the lowest value 0 happens at input $0$. For $g(x)=(x-3)^2$, the output is 0 when the <em>inside</em> is zero, $x-3=0$, so $x=3$. The bowl's bottom moved from 0 to 3: <b>right</b>, even though there is a minus sign. In general, $g(x)=f(x-h)$ does at input $x$ whatever $f$ did at input $x-h$. Whatever $f$ did at $u$, $g$ now does at $u+h$. Everything is delayed by $h$, so it shifts right.</p>
<p>The same thinking explains $f(bx)$. Let $g(x)=f(2x)$. Then $g(1)=f(2)$ and $g(3)=f(6)$: $g$ reaches at $x=1$ what $f$ reaches at $x=2$. Everything happens twice as soon, so the graph is <b>squeezed</b> horizontally by a factor of 2. Conversely $f(x/2)$ is stretched out.</p>
<p>Changes made to the <em>output</em> do what you would naively expect: $f(x)+k$ lifts the graph by $k$, and $a\,f(x)$ scales every height by $a$ (and flips it upside down if $a&lt;0$). Changes made to the <em>input</em>, inside the brackets, act in the opposite sense. That is the one rule to hold on to.</p>
<table>
<tr><th>New formula</th><th>What happens to the graph of $f$</th><th>Why</th></tr>
<tr><td>$f(x)+k$</td><td>up by $k$</td><td>every output gets $k$ added</td></tr>
<tr><td>$a\,f(x)$</td><td>vertical stretch by $a$; flip if $a&lt;0$</td><td>every output is multiplied by $a$</td></tr>
<tr><td>$f(x-h)$</td><td>right by $h$</td><td>$g$ does at $x$ what $f$ did at $x-h$</td></tr>
<tr><td>$f(bx)$</td><td>horizontal squeeze by factor $b$</td><td>$g$ reaches $f$'s values $b$ times sooner</td></tr>
<tr><td>$f(-x)$</td><td>mirror image in the $y$-axis</td><td>$g(x)$ uses the value $f$ had at $-x$</td></tr>
</table>
<div class="viz" data-viz="transform"></div>

<h3>6. Composition: connecting machines</h3>
<p>If the output of one machine feeds the input of another, you get a new machine. Write $(f\circ g)(x)=f(g(x))$: do $g$ first, then $f$. Take $g(x)=x+1$ ("add one") and $f(x)=x^2$ ("square"):</p>
$$f(g(3))=f(4)=16,\qquad g(f(3))=g(9)=10.$$
<p>The order matters, because adding one then squaring is a different process from squaring then adding one. In symbols, $f(g(x))=(x+1)^2$ but $g(f(x))=x^2+1$.</p>
<p>The domain of $f\circ g$ is the set of $x$ that $g$ accepts <em>and</em> whose output $f$ then accepts. For $f=\sqrt{\;}$ and $g(x)=x-5$, we need $x-5\ge0$.</p>
<p>Composition is how complicated rules are built from simple ones: a unit conversion followed by another, a physical law followed by a measurement, or the layers of a neural network, each a simple function feeding the next. The chain rule from calculus is the rule for how fast a composition changes.</p>

<h3>7. Inverses: running the machine backwards</h3>
<p>An <b>inverse</b> $f^{-1}$ undoes $f$: $f^{-1}(f(x))=x$ and $f(f^{-1}(y))=y$. Think of a function as a sequence of steps. $f(x)=2x+3$ means "double, then add 3". To undo it you undo each step <b>in reverse order</b> with the opposite operation: subtract 3, then halve. So $f^{-1}(y)=\frac{y-3}{2}$. (You undo putting on socks then shoes by taking off shoes then socks.) The general version: $(f\circ g)^{-1}=g^{-1}\circ f^{-1}$.</p>
<p><b>The swap method.</b> The inverse takes <em>outputs</em> of $f$ as its inputs. So write $y=f(x)$, swap the letters $x$ and $y$ (so the new input is called $x$ again), and solve for $y$. For $y=2x+3$: swap to $x=2y+3$, solve to get $y=\frac{x-3}{2}$.</p>
<p><b>The mirror picture.</b> If $(a,b)$ is on the graph of $f$ then $f(a)=b$, so $f^{-1}(b)=a$ and $(b,a)$ is on the graph of $f^{-1}$. Swapping coordinates is exactly reflection in the line $y=x$, so the two graphs are mirror images across that diagonal.</p>
<!--fig-->
<p><b>When does an inverse exist?</b> Remember the temperature puzzle. $f(x)=x^2$ sends both 2 and $-2$ to 4, so given the output 4 you cannot say which input it came from. A function can only be undone if different inputs always give different outputs: it must be <b>one-to-one</b>. On a graph, no horizontal line may cross it twice (the <b>horizontal line test</b>). The usual fix is to restrict the domain: if we only allow $x\ge0$, then $x^2$ is one-to-one and its inverse is $\sqrt x$. This is exactly how $\arcsin$, $\arccos$ and $\arctan$ are defined, by restricting the sine, cosine and tangent to a stretch where they never repeat a value.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: domain, range and the circle again</b><p>Find the domain and range of $f(x)=\sqrt{9-x^2}$.</p>
<p><b>Domain.</b> We need $9-x^2\ge0$, i.e. $x^2\le9$, i.e. $-3\le x\le3$.</p>
<p><b>Range.</b> At $x=0$ the output is $\sqrt9=3$, the largest value. At $x=\pm3$ it is 0. A square root is never negative, so the range is $0\le y\le3$.</p>
<p><b>Meaning.</b> Square both sides of $y=\sqrt{9-x^2}$ to get $x^2+y^2=9$: this is the <em>upper half</em> of the circle of radius 3. It passes the vertical line test. The whole circle would not.</p></div>

<div class="ex"><b>Example 2: building a graph from $x^2$</b><p>Describe the graph of $y=-2(x+1)^2+3$.</p>
<p>Track one point, the bottom of the bowl, $(0,0)$ on $y=x^2$, through the formula. Work from the inside out, the order a calculator would use.</p>
<p>$x+1$: shift left 1, so $(0,0)\to(-1,0)$. Square: the bowl is now centred at $x=-1$. Multiply by $-2$: stretch heights by 2 and flip upside down. The vertex stays at height 0. Add 3: lift everything by 3, so the vertex is at $(-1,3)$.</p>
<p><b>Result:</b> an upside-down, narrow bowl with its top at $(-1,3)$. Check one point: at $x=0$ we are 1 unit to the right of the top, so the curve should have dropped $2\times1^2=2$ below the top height of 3. Direct substitution agrees: $y=-2(1)^2+3=1$.</p></div>
<!--fig-->

<div class="ex"><b>Example 3: composition and inverse together</b><p>Build a rule that converts kelvin $K$ to degrees Fahrenheit, then undo it.</p>
<p>Kelvin to Celsius: $C=K-273.15$. Celsius to Fahrenheit: $F=1.8C+32$. Compose: $F=1.8(K-273.15)+32$. Test: $K=300$ gives $C=26.85$ and $F=1.8(26.85)+32=80.33$.</p>
<p>To invert, undo the steps in reverse order with opposite operations: subtract 32, divide by 1.8, then add 273.15. So $K=\frac{F-32}{1.8}+273.15$. Check: $F=80.33$ gives $\frac{48.33}{1.8}+273.15=26.85+273.15=300$. It works.</p></div>

<div class="ex"><b>Example 4: the swap method on a fraction</b><p>Find the inverse of $f(x)=\dfrac{2x+1}{x-3}$ and check it.</p>
<p>Write $y=\frac{2x+1}{x-3}$ and swap: $x=\frac{2y+1}{y-3}$. Clear the fraction: $x(y-3)=2y+1$, so $xy-3x=2y+1$. Collect the $y$ terms on one side: $xy-2y=3x+1$, so $y(x-2)=3x+1$ and $y=\frac{3x+1}{x-2}$.</p>
<p><b>Check by composing:</b> $f\!\left(\frac{3x+1}{x-2}\right)=\dfrac{\frac{2(3x+1)}{x-2}+1}{\frac{3x+1}{x-2}-3}=\dfrac{(6x+2+x-2)/(x-2)}{(3x+1-3x+6)/(x-2)}=\dfrac{7x}{7}=x$.</p>
<p><b>Domains swap too.</b> $f$ cannot take $x=3$, and it never outputs 2 (setting $\frac{2x+1}{x-3}=2$ gives $1=-6$, impossible). So $f$ has domain $x\ne3$ and range $y\ne2$, while $f^{-1}$ has domain $x\ne2$ and range $y\ne3$. The domain of the inverse is the range of the original.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>$f^{-1}$ is not a reciprocal.</b> $f^{-1}(x)$ means the inverse function; $\frac1{f(x)}$ is the reciprocal. For $f(x)=2x$, $f^{-1}(x)=\frac x2$ but $\frac1{f(x)}=\frac1{2x}$.</p>
<p><b>Shifting the wrong way.</b> $f(x-3)$ moves right, not left. If in doubt, find where a special point (like the bottom of a bowl) goes.</p>
<p><b>Wrong order in composition.</b> $f\circ g$ means $g$ first. Read it from the inside out.</p>
<p><b>Forgetting to restrict.</b> "The inverse of $x^2$ is $\sqrt x$" is only true on $x\ge0$. On the whole line, $x^2$ has no inverse.</p>
<p><b>Mixing up domain and range.</b> Domain: what goes in. Range: what comes out.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>In your own words, why does a function need exactly one output per input, and why is "two inputs, one output" fine?</li>
<li>Explain why the graph of $(x+2)^2$ is the graph of $x^2$ shifted <em>left</em>, using a specific point.</li>
<li>For $f(x)=3x-2$, say the steps of the machine in words, then write the inverse as steps in reverse order.</li>
<li>Why does $y=x^3$ have an inverse on all real numbers but $y=x^2$ does not?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find the domain of $h(x)=\dfrac{\sqrt{x+4}}{x^2-9}$.</p><details><summary>Show solution</summary><p>The root needs $x+4\ge0$, so $x\ge-4$. The denominator is zero when $x^2=9$, i.e. $x=\pm3$. Excluding these: $[-4,-3)\cup(-3,3)\cup(3,\infty)$.</p></details></div>
<div class="prob"><p>If $f(x)=2x-1$ and $g(x)=x^2$, compute $f(g(3))$, $g(f(3))$ and $f(f(x))$.</p><details><summary>Show solution</summary><p>$g(3)=9$, $f(9)=17$. $f(3)=5$, $g(5)=25$. $f(f(x))=2(2x-1)-1=4x-3$.</p></details></div>
<div class="prob"><p>Describe how the graph of $y=\sqrt{4-x}$ comes from $y=\sqrt x$, and state its domain.</p><details><summary>Show solution</summary><p>Write $\sqrt{4-x}=\sqrt{-(x-4)}$. First reflect in the $y$-axis ($x\to-x$), then shift right 4. The start point $(0,0)$ moves to $(4,0)$ and the curve opens to the left. Domain: $4-x\ge0$, so $x\le4$.</p></details></div>
<div class="prob"><p>Find the range of $f(x)=x^2-4x+7$, then find its inverse on the domain $x\ge2$.</p><details><summary>Show solution</summary><p>Complete the square: $f(x)=(x-2)^2+3\ge3$, with 3 reached at $x=2$. Range: $y\ge3$. Swap and solve: $x=(y-2)^2+3\Rightarrow y-2=\sqrt{x-3}$ (positive root, since $y\ge2$), so $f^{-1}(x)=2+\sqrt{x-3}$.</p></details></div>
<div class="prob"><p>Find $f^{-1}$ for $f(x)=e^{2x}+1$ and state its domain.</p><details><summary>Show solution</summary><p>$x=e^{2y}+1\Rightarrow e^{2y}=x-1\Rightarrow y=\tfrac12\ln(x-1)$, defined for $x&gt;1$ (the range of $f$).</p></details></div>
<div class="prob"><p>Is $f(x)=x^3+x$ invertible? Why?</p><details><summary>Show solution</summary><p>Yes. Both $x^3$ and $x$ increase as $x$ increases, so their sum is strictly increasing. A strictly increasing function never repeats a value, so it passes the horizontal line test. The inverse exists even though it has no simple formula.</p></details></div>
<div class="prob"><p>Is $f(x)=|x-1|$ one-to-one? If not, restrict it so it is, and find the inverse of the restricted function.</p><details><summary>Show solution</summary><p>No: $f(0)=f(2)=1$. Restrict to $x\ge1$, where $f(x)=x-1$. Then $y=x-1\Rightarrow$ swap: $x=y-1\Rightarrow f^{-1}(x)=x+1$, with domain $x\ge0$.</p></details></div>
<div class="prob"><p>Show that $f(x)=3x-2$ and $g(x)=\dfrac{x+2}{3}$ are inverses of each other, and explain what this means for their graphs.</p><details><summary>Show solution</summary><p>$g(f(x))=\frac{(3x-2)+2}{3}=x$ and $f(g(x))=3\cdot\frac{x+2}{3}-2=x$. Each undoes the other. Their graphs are mirror images in the line $y=x$: the point $(2,4)$ is on $f$ and its mirror $(4,2)$ is on $g$.</p></details></div>
</div>
''', ['d1-2'])
