L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-15', 'Core', r'''
<p>Back on the foggy hillside. Suppose you can measure only two slopes: how steeply the ground rises if you step due east, and how steeply if you step due north. Is that enough to know the slope in <em>every</em> direction, north-east, south-south-west, any heading at all? And to know which heading is steepest? Surprisingly, yes: two numbers determine all of it. Packed into one arrow, they form the <b>gradient</b>, arguably the most important object in optimisation. Every neural network is trained by computing a gradient, with millions of entries, and stepping against it, millions of times. This lesson derives what the gradient is, why it points uphill, and how the chain rule computes it through long chains of functions.</p>

<h2>Core ideas</h2>

<h3>1. Partial derivatives: freeze everything else</h3>
<p>A <b>partial derivative</b> is an ordinary derivative taken with respect to one variable while every other variable is held fixed. For $f(x,y)=x^2y+\sin y$:</p>
<ul>
<li>treat $y$ as a constant: $\frac{\partial f}{\partial x}=2xy$ (the $\sin y$ is a constant, so it disappears);</li>
<li>treat $x$ as a constant: $\frac{\partial f}{\partial y}=x^2+\cos y$.</li>
</ul>
<p>Geometrically, $f_x$ is the slope of the surface along a slice in the $x$-direction. Its definition is the familiar limit with only $x$ nudged:</p>
$$f_x(a,b)=\lim_{h\to0}\frac{f(a+h,b)-f(a,b)}h.$$
<p>That also gives a numerical estimate: evaluate $f$ at a slightly shifted point and divide. A computer can check any hand-calculated partial derivative this way.</p>
<p><b>Second partials</b> are partials of partials: $f_{xx}$, $f_{yy}$, and the mixed $f_{xy}$ (first $x$, then $y$). For smooth functions, the order doesn't matter: $f_{xy}=f_{yx}$ (Clairaut's theorem). For the example, $f_{xy}=\frac\partial{\partial y}(2xy)=2x$ and $f_{yx}=\frac\partial{\partial x}(x^2+\cos y)=2x$ ✓.</p>

<h3>2. The slope in any direction</h3>
<p>Now answer the opening question. Face a direction given by a unit vector $\mathbf u=(u_1,u_2)$ and take a small step of length $h$. You move $hu_1$ east and $hu_2$ north. From the tangent-plane approximation (previous lesson), the height changes by about $f_x\cdot hu_1+f_y\cdot hu_2$. Divide by the step length $h$ to get the slope in that direction, the <b>directional derivative</b>:</p>
$$D_{\mathbf u}f=f_xu_1+f_yu_2=\nabla f\cdot\mathbf u,\qquad\text{where }\nabla f=(f_x,f_y).$$
<p>So the two partial derivatives, collected into the <b>gradient</b> vector $\nabla f$ ("del f"), give the slope in every direction by one dot product. With $n$ variables, $\nabla f=\left(\frac{\partial f}{\partial x_1},\dots,\frac{\partial f}{\partial x_n}\right)$ and the same formula holds.</p>

<h3>3. Why the gradient points straight uphill</h3>
<p>Write the dot product with the angle $\theta$ between $\nabla f$ and the direction you face: $D_{\mathbf u}f=|\nabla f|\,|\mathbf u|\cos\theta=|\nabla f|\cos\theta$. This is largest when $\cos\theta=1$, i.e. when you face exactly along $\nabla f$. So:</p>
<ul>
<li><b>$\nabla f$ points in the direction of steepest ascent</b>, and its length $|\nabla f|$ is the slope in that direction.</li>
<li>$-\nabla f$ points in the direction of steepest descent.</li>
<li>Facing at right angles to $\nabla f$ ($\cos\theta=0$), the slope is zero: you are walking along a level curve. So <b>the gradient is perpendicular to the level curves</b>, pointing straight across the contours of a map. Where contours crowd together, $|\nabla f|$ is large.</li>
</ul>
<p>In 3D the same argument shows $\nabla f$ is perpendicular to level <em>surfaces</em>, which gives normal vectors to surfaces for free.</p>

<h3>4. Gradient descent</h3>
<p>To find the lowest point of a function you can't solve for, start somewhere and repeatedly step downhill:</p>
$$\mathbf x\leftarrow\mathbf x-\eta\,\nabla f(\mathbf x).$$
<p>The step size $\eta$ is the <b>learning rate</b>. Too small and progress is painfully slow. Too large and each step overshoots the valley floor, bouncing from side to side or flying off. Training a neural network is this loop: $\mathbf x$ is the list of weights, $f$ is the loss (how wrong the network is on the training data), and $\nabla f$ is computed by backpropagation.</p>
<div class="viz" data-viz="gradient"></div>
<p>Watch the path in a stretched valley: it zig-zags. The gradient points across the contours, which in a long narrow valley is mostly across the valley rather than along it. The steps bounce between the walls and make slow progress along the floor. This is called <b>poor conditioning</b>, and it is why practical optimisers add momentum (keep moving in the average direction) or rescale each direction (as Adam does).</p>

<h3>5. The chain rule with several variables</h3>
<p>Suppose $z=f(x,y)$ and you move along a path, so $x$ and $y$ depend on time $t$. How fast does $z$ change? In a small time $dt$, $x$ changes by $x'\,dt$ and $y$ by $y'\,dt$. The tangent plane says the changes in $z$ from each simply add:</p>
$$\frac{dz}{dt}=\frac{\partial f}{\partial x}\frac{dx}{dt}+\frac{\partial f}{\partial y}\frac{dy}{dt}=\nabla f\cdot\mathbf r'(t).$$
<p><b>Every path of dependence contributes, and the contributions add.</b> Each contribution is a product of rates along the path, just as in the single-variable chain rule ("rates multiply"). In general, for a vector function $\mathbf F:\mathbb R^n\to\mathbb R^m$, collect all its first partials in the <b>Jacobian</b> matrix $J_{ij}=\frac{\partial F_i}{\partial x_j}$, the best linear approximation to $\mathbf F$ near a point. The chain rule then says: the Jacobian of a composition is the product of the Jacobians. A neural network is a long composition of layers, and <b>backpropagation</b> is this chain rule, multiplying Jacobians from the output backwards so that one backward pass gives the derivative of the loss with respect to every weight at once.</p>

<h3>6. The Hessian and Newton's method</h3>
<p>The <b>Hessian</b> $H_{ij}=\frac{\partial^2f}{\partial x_i\partial x_j}$ collects the second partials: it describes how the surface curves. Near a point, $f$ looks like a bowl (a quadratic) given by the gradient and Hessian. Newton's method jumps straight to that bowl's bottom: $\mathbf x\leftarrow\mathbf x-H^{-1}\nabla f$. It converges in very few steps near a minimum, but needs the Hessian, an $n\times n$ matrix; with a million variables that is $10^{12}$ entries, which is why neural networks use gradient descent instead.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a hot plate</b><p>The temperature on a plate is $T(x,y)=100-x^2-2y^2$ (°C, positions in cm). At $(3,1)$, in which direction does it warm fastest, and how fast? What is the rate of change heading toward the point $(4,2)$?</p>
<p>$\nabla T=(-2x,-4y)=(-6,-4)$. It warms fastest heading along $(-6,-4)$, back towards the hot centre, at $|\nabla T|=\sqrt{36+16}=\sqrt{52}\approx7.21$ °C per cm.</p>
<p>Toward $(4,2)$ the direction is $(1,1)$, so $\mathbf u=\frac1{\sqrt2}(1,1)$ and $D_{\mathbf u}T=\frac{-6-4}{\sqrt2}\approx-7.07$ °C/cm: it gets colder that way, almost as fast as possible.</p></div>

<div class="ex"><b>Example 2: two steps of gradient descent</b><p>Minimise $f=x^2+3y^2$ starting at $(2,1)$ with $\eta=0.1$.</p>
<p>$\nabla f=(2x,6y)$. At $(2,1)$: $\nabla f=(4,6)$. Step: $(2,1)-0.1(4,6)=(1.6,0.4)$, and $f$ drops from 7 to $2.56+0.48=3.04$. At $(1.6,0.4)$: $\nabla f=(3.2,2.4)$. Step: $(1.28,0.16)$, $f=1.64+0.08=1.72$. Notice $y$ shrinks by a factor $1-0.6=0.4$ per step and $x$ only by $1-0.2=0.8$: the steep direction is solved fast, the shallow one slowly. With $\eta=0.4$, the $y$ factor would be $1-2.4=-1.4$: $y$ flips sign and grows each step, and the method diverges.</p></div>

<div class="ex"><b>Example 3: chain rule along a path</b><p>A drone flies along $\mathbf r(t)=(t,t^2)$ through the temperature field of Example 1. How fast is the temperature it measures changing at $t=1$?</p>
<p>At $t=1$ the drone is at $(1,1)$ with velocity $\mathbf r'=(1,2t)=(1,2)$. $\nabla T(1,1)=(-2,-4)$. So $\frac{dT}{dt}=(-2,-4)\cdot(1,2)=-10$ °C per second. Check directly: $T(t)=100-t^2-2t^4$, $T'=-2t-8t^3=-10$ at $t=1$ ✓.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Forgetting to hold the other variables constant.</b> In $\frac\partial{\partial x}(x^2y)$, $y$ is a constant: the answer is $2xy$, not $2xy+x^2y'$.</p>
<p><b>Using a non-unit direction.</b> $D_{\mathbf u}f=\nabla f\cdot\mathbf u$ needs $|\mathbf u|=1$; normalise first.</p>
<p><b>Thinking the gradient points toward the maximum.</b> It points steepest uphill <em>locally</em>, which may not be toward the summit.</p>
<p><b>A learning rate that's too large.</b> If the loss grows or oscillates, reduce $\eta$.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Derive $D_{\mathbf u}f=\nabla f\cdot\mathbf u$ from the tangent-plane approximation.</li>
<li>Why is the gradient perpendicular to level curves?</li>
<li>Explain why gradient descent zig-zags in a long narrow valley.</li>
<li>State the multivariable chain rule in words: what gets multiplied and what gets added?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find all first partials of $f=xe^{yz}$.</p><details><summary>Show solution</summary><p>$f_x=e^{yz}$, $f_y=xze^{yz}$, $f_z=xye^{yz}$.</p></details></div>
<div class="prob"><p>Verify $f_{xy}=f_{yx}$ for $f=x^3y^2+\ln(xy)$.</p><details><summary>Show solution</summary><p>$f_x=3x^2y^2+\frac1x$, so $f_{xy}=6x^2y$. $f_y=2x^3y+\frac1y$, so $f_{yx}=6x^2y$ ✓.</p></details></div>
<div class="prob"><p>Find the gradient of the loss $L(w,b)=(wx+b-y)^2$ for a single data point $(x,y)$.</p><details><summary>Show solution</summary><p>Chain rule: $\partial_wL=2(wx+b-y)x$ and $\partial_bL=2(wx+b-y)$. This is exactly what training a linear regression by gradient descent computes.</p></details></div>
<div class="prob"><p>Find a normal vector to the sphere $x^2+y^2+z^2=9$ at $(1,2,2)$.</p><details><summary>Show solution</summary><p>$\nabla(x^2+y^2+z^2)=(2x,2y,2z)=(2,4,4)$, parallel to the radius $(1,2,2)$, as expected for a sphere.</p></details></div>
<div class="prob"><p>For $f=x^2+3y^2$ starting at $(2,1)$ with $\eta=0.1$, do one gradient-descent step.</p><details><summary>Show solution</summary><p>$\nabla f=(4,6)$. New point $(1.6,0.4)$; $f$ falls from 7 to 3.04.</p></details></div>
<div class="prob"><p>For $f(x,y)=xy$ at $(2,3)$, find the directional derivative toward $(5,7)$ and the maximum rate of increase.</p><details><summary>Show solution</summary><p>$\nabla f=(y,x)=(3,2)$. Direction $(3,4)$, unit $\mathbf u=(0.6,0.8)$: $D_{\mathbf u}f=1.8+1.6=3.4$. Maximum rate $|\nabla f|=\sqrt{13}\approx3.61$.</p></details></div>
<div class="prob"><p>For $f=x^2+3y^2$, what is the largest learning rate for which gradient descent converges?</p><details><summary>Show solution</summary><p>Each step multiplies $x$ by $1-2\eta$ and $y$ by $1-6\eta$. Both need size below 1: $|1-6\eta|&lt;1$ gives $\eta&lt;\frac13$ (the steepest direction sets the limit).</p></details></div>
<div class="prob"><p>Find the Jacobian of $\mathbf F(r,\theta)=(r\cos\theta,\,r\sin\theta)$ and its determinant.</p><details><summary>Show solution</summary><p>$J=\begin{pmatrix}\cos\theta&amp;-r\sin\theta\\\sin\theta&amp;r\cos\theta\end{pmatrix}$, $\det J=r\cos^2\theta+r\sin^2\theta=r$. This $r$ is the extra factor in polar integrals (next lesson).</p></details></div>
</div>
''', ['d1-14'])
