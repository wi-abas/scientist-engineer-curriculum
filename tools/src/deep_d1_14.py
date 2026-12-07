L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-14', 'Core', r'''
<p>You are on a hillside in thick fog with a map and an altimeter. You want to get down as fast as possible, but you can only feel the ground under your feet. Which way do you step? The height of the ground depends on two numbers, how far east and how far north you are, and the slope depends on which direction you face. Single-variable calculus, with one input and one slope, can't even phrase the question. Yet this is the situation almost everywhere. Temperature depends on position and time. A robot hand's position depends on several joint angles. A neural network's error depends on millions of weights, and training it is exactly the foggy hillside problem in a million dimensions. <b>Multivariable calculus</b> extends limits, derivatives, approximation and optimisation to functions of several inputs. This lesson gives the big picture; the next three develop gradients, multiple integrals and vector calculus in depth.</p>

<h2>Core ideas</h2>

<h3>1. Functions of several variables, and how to picture them</h3>
<p>A function $f(x,y)$ assigns a number to each point of the plane: the height of a landscape, the temperature on a metal plate. You can picture it as a <b>surface</b> $z=f(x,y)$ floating over the plane. Often clearer is a <b>contour map</b>: draw the curves where $f$ takes a fixed value, $f(x,y)=c$, for evenly spaced values of $c$. These <b>level curves</b> are the elevation lines on a hiking map. Where they crowd together the ground is steep; where they spread out it is gentle. Isobars on a weather chart and equipotential lines in electrostatics are level curves. For $f(x,y)=x^2+2y^2$, the level curves are ellipses around the origin, the bottom of a bowl.</p>
<p>With three inputs, $f(x,y,z)$, there are level <em>surfaces</em> instead (for $x^2+y^2+z^2$, nested spheres). Beyond three you can't draw, but every idea in this lesson works the same with $n$ inputs.</p>

<h3>2. Paths and fields</h3>
<p>Two other kinds of function appear constantly. A <b>path</b> $\mathbf r(t)=(x(t),y(t),z(t))$ has one input (time) and a vector output (position). Differentiate each component to get the velocity $\mathbf r'(t)$, whose length is the speed, and again for the acceleration. A <b>vector field</b> $\mathbf F(x,y,z)$ attaches an arrow to every point: wind velocity, the gravitational pull at each place, an electric field. Vector calculus (two lessons on) studies those.</p>

<h3>3. Limits need every direction</h3>
<p>With one input you can approach a point from only two sides. In the plane there are infinitely many directions, and curved paths too, and a limit must give the same answer along all of them. Take $f(x,y)=\frac{xy}{x^2+y^2}$ near the origin. Along the $x$-axis ($y=0$), $f=0$. Along the line $y=x$, $f=\frac{x^2}{2x^2}=\frac12$. Two different answers, so there is no limit at the origin, even though along each axis everything looks fine. Functions built from polynomials, exponentials and so on are continuous wherever they are defined, which is the usual situation in practice.</p>

<h3>4. Slopes in different directions</h3>
<p>Stand at a point on the landscape. Walk due east (increase $x$, hold $y$ fixed) and the ground has some slope; walk due north and it has another. These are the <b>partial derivatives</b>, $\frac{\partial f}{\partial x}$ and $\frac{\partial f}{\partial y}$ (also written $f_x$, $f_y$): ordinary derivatives taken while the other variable is frozen. For $f=x^2+2y^2$: $f_x=2x$ and $f_y=4y$. At $(1,1)$, the slope eastward is 2 and northward is 4. Collected into a vector, $(f_x,f_y)$ is the <b>gradient</b> $\nabla f$, which points straight uphill. The next lesson shows why and puts it to work.</p>

<h3>5. Near any point, a smooth surface is a plane</h3>
<p>Zoom in on a smooth curve and it looks straight; zoom in on a smooth surface and it looks flat. The flat plane it resembles, the <b>tangent plane</b>, is built from the two slopes. Moving $\Delta x$ east changes the height by about $f_x\,\Delta x$; moving $\Delta y$ north changes it by about $f_y\,\Delta y$; for small steps, the two effects simply add:</p>
$$f(a+\Delta x,\,b+\Delta y)\approx f(a,b)+f_x(a,b)\,\Delta x+f_y(a,b)\,\Delta y.$$
<p>In vector form, $f(\mathbf x)\approx f(\mathbf a)+\nabla f(\mathbf a)\cdot(\mathbf x-\mathbf a)$. This <b>linear approximation</b> is the most-used formula in this subject. It is how scientists estimate how measurement errors propagate into a computed result, how engineers linearise nonlinear systems around an operating point, and the reasoning behind gradient descent: if the function is locally a tilted plane, step down the tilt.</p>

<h3>6. Finding peaks, valleys and saddles</h3>
<p>At the top of a smooth hill or the bottom of a valley, the ground is flat in every direction: both partial derivatives are zero, $\nabla f=\mathbf0$. Such a point is a <b>critical point</b>. But in two dimensions there is a third possibility: a <b>saddle</b>, like a mountain pass or a Pringle crisp, where the ground curves up in one direction and down in another. $f=x^2-y^2$ at the origin is the standard example: along the $x$-axis it's a valley bottom, along the $y$-axis a hilltop.</p>
<p>To tell them apart, look at second derivatives, collected in the <b>Hessian</b> matrix $\begin{pmatrix}f_{xx}&amp;f_{xy}\\f_{xy}&amp;f_{yy}\end{pmatrix}$, which describes how the surface curves. In two variables, compute $D=f_{xx}f_{yy}-f_{xy}^2$ (the Hessian's determinant):</p>
<ul>
<li>$D&gt;0$ and $f_{xx}&gt;0$: curves up in every direction, a <b>minimum</b>;</li>
<li>$D&gt;0$ and $f_{xx}&lt;0$: curves down in every direction, a <b>maximum</b>;</li>
<li>$D&lt;0$: up in some directions and down in others, a <b>saddle</b>;</li>
<li>$D=0$: the test can't decide.</li>
</ul>
<p><b>Why the determinant?</b> The Hessian is symmetric, so it has two real eigenvalues: the curvatures along its two principal directions. Their product is $D$. If $D&gt;0$ they have the same sign (both up or both down); if $D&lt;0$ they have opposite signs, a saddle. In high-dimensional problems such as neural networks, saddles vastly outnumber minima, which is one reason training can stall on plateaus.</p>

<h3>7. Optimising with a constraint: Lagrange multipliers</h3>
<p>Often you can't go anywhere you like. Maximise the area of a rectangle with a fixed perimeter; minimise cost subject to producing a set amount; maximise entropy subject to a fixed energy. The problem is: optimise $f$ while staying on the curve $g=c$.</p>
<p>Picture walking along the constraint curve on the contour map of $f$. While you cross contours of $f$, the value of $f$ is changing, so you are not at the best point. At the optimum you stop crossing them: the constraint curve just <b>touches</b> a level curve of $f$, running parallel to it. Gradients are perpendicular to level curves, so at that point the gradient of $f$ and the gradient of $g$ point along the same line:</p>
$$\nabla f=\lambda\nabla g,\qquad g=c.$$
<p>The number $\lambda$ is the <b>Lagrange multiplier</b>. Solving these equations together finds the candidates. As a bonus, $\lambda$ measures how much the optimum improves if the constraint is relaxed by one unit; in economics it is a "shadow price".</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: largest rectangle with a fixed perimeter</b><p>Find the rectangle of largest area with perimeter 40.</p>
<p>Maximise $f=xy$ subject to $g=2x+2y=40$. $\nabla f=(y,x)$ and $\nabla g=(2,2)$. Setting $\nabla f=\lambda\nabla g$: $y=2\lambda$ and $x=2\lambda$, so $x=y$. Then $4x=40$: a 10 by 10 square, area 100. Here $\lambda=5$: increasing the perimeter by 1 (to 41) increases the best area by about 5 (the exact best area is $10.25^2=105.06$).</p></div>

<div class="ex"><b>Example 2: estimating with the tangent plane</b><p>Use the tangent plane of $f=\sqrt{x^2+y^2}$ at $(3,4)$ to estimate $f(3.1,3.9)$.</p>
<p>$f(3,4)=5$. $f_x=\frac x{\sqrt{x^2+y^2}}=\frac35$ and $f_y=\frac45$. So $f(3.1,3.9)\approx5+0.6(0.1)+0.8(-0.1)=4.98$. The true value is $\sqrt{9.61+15.21}=\sqrt{24.82}=4.9820$. The plane is excellent nearby.</p></div>

<div class="ex"><b>Example 3: classifying critical points</b><p>Find and classify the critical points of $f(x,y)=x^3-3x+y^2$.</p>
<p>$f_x=3x^2-3=0$ gives $x=\pm1$; $f_y=2y=0$ gives $y=0$. Critical points $(1,0)$ and $(-1,0)$. Second derivatives: $f_{xx}=6x$, $f_{yy}=2$, $f_{xy}=0$, so $D=12x$.</p>
<p>At $(1,0)$: $D=12&gt;0$, $f_{xx}=6&gt;0$: a minimum, $f=-2$. At $(-1,0)$: $D=-12&lt;0$: a saddle. (Along $x$ it is a local maximum of $x^3-3x$; along $y$ it curves up.)</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Checking a limit along only a few lines.</b> Agreement along the axes, or every straight line, doesn't prove a limit exists (curved paths can still disagree).</p>
<p><b>Calling every critical point a max or min.</b> In two or more dimensions, check for saddles.</p>
<p><b>Forgetting the constraint equation</b> when using Lagrange multipliers: $\nabla f=\lambda\nabla g$ alone has too many solutions.</p>
<p><b>Using the tangent plane far from the point.</b> It is a local approximation; error grows with the square of the distance.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>How do contour lines show steep and gentle ground?</li>
<li>Why does the tangent-plane formula add the effects of the $x$ and $y$ steps?</li>
<li>Explain what a saddle point is, and why $D&lt;0$ detects it.</li>
<li>Explain with a contour picture why $\nabla f$ and $\nabla g$ are parallel at a constrained optimum.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Describe the level curves of $f(x,y)=x^2+4y^2$.</p><details><summary>Show solution</summary><p>Ellipses $x^2+4y^2=c$, twice as wide in $x$ as in $y$, shrinking to the origin as $c\to0$. The surface is a bowl, steeper in the $y$ direction.</p></details></div>
<div class="prob"><p>A particle moves along $\mathbf r(t)=(\cos t,\sin t,t)$. Find its velocity and speed.</p><details><summary>Show solution</summary><p>$\mathbf r'=(-\sin t,\cos t,1)$, speed $\sqrt{\sin^2t+\cos^2t+1}=\sqrt2$. A helix climbing at constant speed.</p></details></div>
<div class="prob"><p>Find and classify the critical points of $f=x^2-y^2$.</p><details><summary>Show solution</summary><p>$\nabla f=(2x,-2y)=\mathbf0$ only at the origin. $D=(2)(-2)-0=-4&lt;0$: a saddle.</p></details></div>
<div class="prob"><p>Find the minimum of $f=x^2+y^2$ on the line $x+2y=5$.</p><details><summary>Show solution</summary><p>$(2x,2y)=\lambda(1,2)$ gives $y=2x$. Then $x+4x=5$, so $(1,2)$, with $f=5$. (This is the squared distance from the origin to the line.)</p></details></div>
<div class="prob"><p>Use the tangent plane of $f=\sqrt{x^2+y^2}$ at $(3,4)$ to estimate $f(3.1,3.9)$.</p><details><summary>Show solution</summary><p>$5+0.6(0.1)+0.8(-0.1)=4.98$ (true value 4.9820).</p></details></div>
<div class="prob"><p>Show that $\frac{x^2y}{x^2+y^2}$ has limit 0 at the origin. (Hint: $|x^2y|\le(x^2+y^2)|y|$.)</p><details><summary>Show solution</summary><p>$\left|\frac{x^2y}{x^2+y^2}\right|\le|y|$, since $x^2\le x^2+y^2$. As $(x,y)\to(0,0)$, $|y|\to0$, so the function is squeezed to 0 from every direction.</p></details></div>
<div class="prob"><p>A cylinder has radius $r=5$ cm and height $h=10$ cm, each measured to within 0.1 cm. Estimate the largest error in the volume $V=\pi r^2h$.</p><details><summary>Show solution</summary><p>$V_r=2\pi rh=100\pi$, $V_h=\pi r^2=25\pi$. Worst case $\Delta V\approx100\pi(0.1)+25\pi(0.1)=12.5\pi\approx39$ cm³, out of $V=250\pi\approx785$ cm³ (about 5%). The radius error dominates.</p></details></div>
<div class="prob"><p>Find the box with square base and no lid of volume 32 that uses the least material.</p><details><summary>Show solution</summary><p>Base $x\times x$, height $h$: minimise $S=x^2+4xh$ with $x^2h=32$. Substituting $h=\frac{32}{x^2}$: $S=x^2+\frac{128}x$, $S'=2x-\frac{128}{x^2}=0$, so $x^3=64$, $x=4$, $h=2$. Material $16+32=48$.</p></details></div>
</div>
''', ['d1-11', 'd1-12', 'd1-4'])
