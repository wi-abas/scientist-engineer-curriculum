L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-35', 'Advanced', r'''
<p>A drinks company wants a can that holds 330 ml using as little aluminium as possible. An airline must assign crews to thousands of flights at the lowest cost while respecting rest rules. A neural network must find the billion weights that make its predictions least wrong. These look like different problems, but they share one shape: choose some numbers to make something as small (or large) as possible, while obeying some rules. That is <b>optimisation</b>. Calculus gives the first tools, but real problems bring constraints, millions of variables and landscapes with many valleys. This lesson builds up why some optimisation problems are easy and others are hard, how the main algorithms work, and what the famous Lagrange multipliers actually mean.</p>

<h2>Core ideas</h2>

<h3>1. The general problem</h3>
<p>Every optimisation problem has three parts: <b>decision variables</b> $\mathbf x$ (the numbers you choose), an <b>objective</b> $f(\mathbf x)$ (cost, loss, error, to be minimised), and <b>constraints</b> (rules $\mathbf x$ must obey). In standard form,</p>
$$\min_{\mathbf x}\;f(\mathbf x)\quad\text{subject to}\quad g_i(\mathbf x)\le0,\;\;h_j(\mathbf x)=0.$$
<p>To maximise something, minimise its negative. The set of $\mathbf x$ that satisfy all constraints is the <b>feasible region</b>. A <b>global minimum</b> is the lowest point in the whole feasible region; a <b>local minimum</b> is lower than everything nearby but perhaps not the lowest overall. The central difficulty of optimisation is that algorithms only ever see the landscape nearby.</p>

<h3>2. Convexity: when local means global</h3>
<p>A function is <b>convex</b> if the straight line between any two points on its graph never dips below the graph: the shape is a bowl, perhaps tilted or stretched, but with no separate valleys. Why does this matter so much? Suppose $\mathbf x$ is a local minimum of a convex $f$, and some other point $\mathbf y$ were lower. The line from $(\mathbf x,f(\mathbf x))$ to $(\mathbf y,f(\mathbf y))$ slopes downward, and convexity puts the graph on or below that line. So points just next to $\mathbf x$ in the direction of $\mathbf y$ are lower than $\mathbf x$, contradicting it being a local minimum. Therefore, <b>for a convex function on a convex feasible region, every local minimum is global.</b> (A set is convex if the segment between any two of its points stays inside it: no dents or holes.)</p>
<p>So for convex problems, "go downhill until you can't" finds the true answer, and efficient algorithms come with guarantees. For non-convex problems (training neural networks, protein folding, most engineering design), there can be many valleys and no general guarantee.</p>
<p><b>How to recognise convexity.</b> In one variable, $f''(x)\ge0$ everywhere: the slope never decreases. In many variables, the Hessian matrix of second derivatives is positive semidefinite everywhere (all its eigenvalues are $\ge0$): the function curves upward in every direction. Useful convex functions: linear functions, $x^2$, $e^x$, $-\ln x$, any norm $\|\mathbf x\|$, the least-squares loss $\|A\mathbf x-\mathbf b\|^2$ and the logistic-regression loss. Sums of convex functions, and the maximum of convex functions, are convex.</p>

<h3>3. Gradient descent and its relatives</h3>
<p>Without constraints, a smooth minimum has $\nabla f=\mathbf 0$. Solving that directly is often impossible, so we walk downhill. The gradient $\nabla f$ points in the direction of steepest increase, so step the other way:</p>
$$\mathbf x_{k+1}=\mathbf x_k-\eta\,\nabla f(\mathbf x_k),$$
<p>with a <b>step size</b> (learning rate) $\eta$. Too large and you overshoot and may diverge; too small and progress crawls. Each step is cheap: one gradient. The weakness is <b>ill-conditioning</b>. On a long narrow valley, the gradient points mostly across the valley rather than along it, so gradient descent zigzags from wall to wall and makes slow progress along the floor. The number of steps grows with the ratio of the steepest to the shallowest curvature.</p>
<p><b>Momentum</b> fixes much of this by remembering past steps, like a heavy ball rolling: the back-and-forth components cancel while the consistent along-the-valley component builds up speed. <b>Adam</b>, the default in deep learning, combines momentum with a separate step size for each variable, scaled by how large that variable's gradients have been. <b>Stochastic gradient descent</b> (SGD) estimates the gradient from a small random batch of training examples instead of all of them: each step is noisy but very cheap, which is what makes training on billions of examples possible.</p>

<h3>4. Newton's method: using curvature</h3>
<p>Near a minimum, approximate $f$ by its second-order Taylor expansion, a quadratic bowl: $f(\mathbf x+\mathbf d)\approx f+\nabla f\cdot\mathbf d+\frac12\mathbf d^TH\mathbf d$. The bottom of that bowl is at $H\mathbf d=-\nabla f$, so jump there:</p>
$$\mathbf x_{k+1}=\mathbf x_k-H^{-1}\nabla f(\mathbf x_k).$$
<p>Because it uses curvature, Newton's method automatically takes long steps along gentle directions and short steps along steep ones, so narrow valleys do not slow it down. Near the minimum, the number of correct digits roughly doubles each step. But each step needs the Hessian (with $n$ variables, $n^2$ second derivatives) and solving an $n\times n$ system, which is impossible for a million variables. <b>Quasi-Newton</b> methods such as <b>BFGS</b> and its low-memory version <b>L-BFGS</b> build up an approximation to $H^{-1}$ from the changes in gradient between steps. They are the workhorse for smooth problems of moderate size; <code>scipy.optimize.minimize</code> uses BFGS by default. When gradients are unavailable or the function is a costly experiment, derivative-free methods (Nelder–Mead, Bayesian optimisation, evolutionary algorithms) are used instead.</p>

<h3>5. Equality constraints: Lagrange multipliers</h3>
<p>Minimise $f(\mathbf x)$ subject to $h(\mathbf x)=0$. Picture the constraint as a curve and the objective's contour lines (curves of equal $f$) crossing it. Walk along the constraint curve. Wherever a contour line crosses the curve at an angle, you can move along the curve into lower contours, so you are not at the optimum. At the optimum the contour must just <em>touch</em> the constraint curve. Touching curves share a tangent, so their perpendicular directions are parallel, and the gradient of a function is perpendicular to its level curves. So at the optimum,</p>
$$\nabla f=\lambda\,\nabla h$$
<p>for some number $\lambda$, the <b>Lagrange multiplier</b>. Together with $h(\mathbf x)=0$, this gives enough equations to solve for $\mathbf x$ and $\lambda$. With several constraints, $\nabla f=\sum_j\lambda_j\nabla h_j$.</p>
<p>The multiplier has a meaning: it is the rate at which the best achievable $f$ changes if the constraint is loosened by one unit. Economists call it a <b>shadow price</b>: the value of one more unit of a scarce resource. In physics, multipliers turn out to be the forces that enforce constraints, such as the tension in a pendulum rod.</p>

<h3>6. Inequality constraints: the KKT conditions</h3>
<p>For a constraint $g(\mathbf x)\le0$, there are two cases. If the optimum lies strictly inside ($g&lt;0$), the constraint is <b>inactive</b>: it does not matter, and $\nabla f=\mathbf 0$ there as usual. If the optimum is on the boundary ($g=0$), the constraint is <b>active</b> and acts like an equality, except that it can only push one way: it stops you moving outward, never inward. The <b>Karush–Kuhn–Tucker (KKT) conditions</b> capture both cases at once:</p>
$$\nabla f+\sum_i\mu_i\nabla g_i+\sum_j\lambda_j\nabla h_j=\mathbf 0,\qquad\mu_i\ge0,\qquad\mu_i\,g_i(\mathbf x)=0.$$
<p>The last condition, <b>complementary slackness</b>, says that for each inequality either it is active ($g_i=0$) or its multiplier is zero (it exerts no force). The sign condition $\mu_i\ge0$ says the constraint can only push $\mathbf x$ back into the feasible region. For convex problems (with mild conditions), the KKT conditions are not only necessary but also sufficient: any point satisfying them is the global optimum.</p>

<h3>7. A map of problem types</h3>
<table><tr><th>Class</th><th>Example</th><th>Typical solver</th></tr>
<tr><td>Linear programming (linear objective and constraints)</td><td>production planning, the diet problem, logistics</td><td>simplex, interior point</td></tr>
<tr><td>Quadratic programming</td><td>portfolio optimisation, support vector machines, model predictive control</td><td>interior point</td></tr>
<tr><td>General convex</td><td>many fitting and engineering design problems</td><td>interior point; CVXPY in Python</td></tr>
<tr><td>Integer and combinatorial</td><td>scheduling, routing, crew assignment</td><td>branch and bound, heuristics</td></tr>
<tr><td>Non-convex, smooth</td><td>neural networks, trajectory design</td><td>local methods, many random restarts</td></tr></table>
<p>In linear programming, the feasible region is a polygon (in many dimensions, a polytope) and a linear objective is a tilted plane, so the optimum is always at a corner. The simplex method walks from corner to better corner. Integer problems are hard for a different reason: requiring whole-number answers breaks convexity, and the number of combinations can explode.</p>
<p>Every constrained problem also has a <b>dual</b> problem, built from the multipliers, whose optimal value gives a bound on the original. For convex problems the two values are usually equal, so a solver can prove its answer is optimal by exhibiting a matching dual solution. The "kernel trick" in support vector machines comes from working with the dual.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the cheapest can</b><p>A cylindrical can must hold volume $V$. What shape uses the least metal?</p>
<p>Minimise surface area $A=2\pi r^2+2\pi rh$ subject to $\pi r^2h=V$. Lagrange: $\nabla A=\lambda\nabla(\pi r^2h)$ gives $4\pi r+2\pi h=\lambda\cdot2\pi rh$ and $2\pi r=\lambda\pi r^2$. The second gives $\lambda=\frac2r$; put it in the first: $4\pi r+2\pi h=4\pi h$, so $h=2r$. The best can is as tall as it is wide. (Real cans are taller, because the lids are made of thicker metal and cost more.)</p></div>

<div class="ex"><b>Example 2: a linear program</b><p>Maximise profit $3x+2y$ subject to $x+y\le4$, $x+3y\le6$, $x,y\ge0$.</p>
<p>The optimum is at a corner of the feasible region. Corners: $(0,0)\to0$; $(4,0)\to12$; $(0,2)\to4$; and the intersection of $x+y=4$ with $x+3y=6$, which is $(3,1)\to11$. Maximum 12 at $(4,0)$. The second constraint is inactive there ($4&lt;6$), so its shadow price is 0: more of that resource would not help.</p></div>

<div class="ex"><b>Example 3: an active inequality</b><p>Minimise $x^2+y^2$ subject to $x+y\ge2$.</p>
<p>The unconstrained minimum $(0,0)$ violates the constraint, so it must be active: $x+y=2$. Write it as $g=2-x-y\le0$. KKT: $(2x,2y)+\mu(-1,-1)=\mathbf 0$, so $x=y=\frac\mu2$; with $x+y=2$, $x=y=1$ and $\mu=2\ge0$ ✓. Minimum value 2. The multiplier says: tighten the constraint to $x+y\ge2.1$ and the minimum rises by about $2\times0.1=0.2$ (exactly, $2\times1.05^2=2.205$).</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Assuming a local minimum is global</b> without checking convexity.</p>
<p><b>Using a learning rate that is too large.</b> If the loss oscillates or grows, reduce $\eta$.</p>
<p><b>Forgetting to check which inequalities are active.</b> Try each case, or use complementary slackness systematically.</p>
<p><b>Sign errors in KKT.</b> Write constraints in the standard form $g\le0$ before applying the conditions.</p>
<p><b>Rounding a continuous answer to get an integer solution.</b> The rounded point may be infeasible or far from the true integer optimum.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Prove in words that a local minimum of a convex function is global.</li>
<li>Why does gradient descent zigzag in a narrow valley, and how does momentum help?</li>
<li>Explain geometrically why $\nabla f$ is parallel to $\nabla h$ at a constrained optimum.</li>
<li>What does a Lagrange multiplier measure?</li>
<li>State complementary slackness and explain what it means for an inactive constraint.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Is $f(x,y)=x^2+xy+y^2$ convex?</p><details><summary>Show solution</summary><p>Hessian $\begin{pmatrix}2&amp;1\\1&amp;2\end{pmatrix}$, eigenvalues 3 and 1, positive definite. Yes, strictly convex.</p></details></div>
<div class="prob"><p>Take one Newton step on $f(x)=x^4-3x$ from $x_0=1$.</p><details><summary>Show solution</summary><p>$f'=4x^3-3=1$, $f''=12x^2=12$. $x_1=1-\frac1{12}\approx0.917$. The true minimum is $(3/4)^{1/3}\approx0.909$.</p></details></div>
<div class="prob"><p>Run gradient descent on $f(x)=x^2$ from $x_0=1$ with $\eta=0.1$, $0.9$ and $1.1$. What happens?</p><details><summary>Show solution</summary><p>$x_{k+1}=(1-2\eta)x_k$. $\eta=0.1$: factor 0.8, steady convergence. $\eta=0.9$: factor $-0.8$, converges while oscillating. $\eta=1.1$: factor $-1.2$, diverges.</p></details></div>
<div class="prob"><p>Maximise $xy$ subject to $x+y=10$ with a Lagrange multiplier.</p><details><summary>Show solution</summary><p>$(y,x)=\lambda(1,1)$, so $x=y=5$, $\lambda=5$, maximum 25. Loosening to $x+y=11$ raises the maximum to 30.25, about $\lambda=5$ more.</p></details></div>
<div class="prob"><p>Is $f(x)=x^4$ convex? Is $f(x)=x^3$?</p><details><summary>Show solution</summary><p>$x^4$: $f''=12x^2\ge0$, convex. $x^3$: $f''=6x$ is negative for $x&lt;0$, not convex.</p></details></div>
<div class="prob"><p>Minimise $(x-3)^2$ subject to $x\le1$. Find the multiplier.</p><details><summary>Show solution</summary><p>Unconstrained minimum 3 is infeasible, so $x=1$ is active. $g=x-1$: $2(x-3)+\mu=0\Rightarrow\mu=4\ge0$. Minimum 4.</p></details></div>
<div class="prob"><p>Why does SGD often generalise well in deep learning despite being a "worse" optimiser?</p><details><summary>Show solution</summary><p>Its noise acts as implicit regularisation, tending to steer away from sharp minima toward flatter ones, which often generalise better. This is an active research area.</p></details></div>
<div class="prob"><p>Show that the maximum of two convex functions is convex.</p><details><summary>Show solution</summary><p>Let $h=\max(f,g)$. For $t\in[0,1]$: $f(t\mathbf x+(1-t)\mathbf y)\le tf(\mathbf x)+(1-t)f(\mathbf y)\le th(\mathbf x)+(1-t)h(\mathbf y)$, and the same for $g$. So their maximum is also $\le th(\mathbf x)+(1-t)h(\mathbf y)$.</p></details></div>
</div>
''', ['d1-15', 'd1-14'])
