L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-6', 'Core', r'''
<p>Scatter red and blue dots on a page so that a straight line could separate them. Usually not one line but infinitely many will do it. Some pass so close to a dot that a slightly different new dot would land on the wrong side; one passes right down the middle of the gap. Which would you trust on new data? Surely the one with the most room to spare on both sides. A <b>support vector machine</b> (SVM) turns that intuition into an optimisation problem with a unique answer. Then a mathematical trick lets the same method draw curved boundaries, in effect working in a space with millions or even infinitely many dimensions without ever computing a coordinate there. SVMs were the leading classifier before deep learning and still work well on small, high-dimensional datasets such as gene-expression profiles or text.</p>

<h2>Core ideas</h2>

<h3>1. How far is a point from a line?</h3>
<p>Label the classes $y=+1$ and $y=-1$. A linear boundary is the set where $\mathbf w^\top\mathbf x+b=0$; we predict $+1$ when the score $\mathbf w^\top\mathbf x+b$ is positive. The vector $\mathbf w$ is perpendicular to the boundary, and the distance from a point $\mathbf x_i$ to it is given by the formula below.</p>
$$\frac{|\mathbf w^\top\mathbf x_i+b|}{|\mathbf w|}.$$
<p>(Moving along $\mathbf w$ by a distance $t$ changes the score by $t|\mathbf w|$, so divide the score by $|\mathbf w|$ to get distance.) A point is correctly classified when $y_i(\mathbf w^\top\mathbf x_i+b)&gt;0$: the score has the same sign as the label.</p>

<h3>2. Maximising the margin</h3>
<p>The <b>margin</b> is the distance from the boundary to the nearest point. Here is a subtlety: multiplying $\mathbf w$ and $b$ by 2 gives the same boundary, so the scale is free. Fix it by requiring the closest points to have score exactly $\pm1$: $y_i(\mathbf w^\top\mathbf x_i+b)\ge1$ for all $i$, with equality for the nearest. Then the nearest points are at distance $\frac1{|\mathbf w|}$, and the gap between the two classes is $\frac2{|\mathbf w|}$. Maximising the gap means minimising $|\mathbf w|$, or equivalently:</p>
$$\min_{\mathbf w,b}\ \tfrac12|\mathbf w|^2\quad\text{subject to}\quad y_i(\mathbf w^\top\mathbf x_i+b)\ge1\ \text{for all }i.$$
<p>This is a <b>convex</b> problem: a bowl-shaped objective with linear constraints, so it has one best answer and reliable solvers. The points that end up exactly on the margin, with $y_i(\mathbf w^\top\mathbf x_i+b)=1$, are the <b>support vectors</b>. They alone fix the boundary; delete any other point and nothing changes. A boundary that depends on only a few points, and keeps the widest buffer from them, tends to generalise well.</p>

<h3>3. Soft margins and the hinge loss</h3>
<p>Real classes overlap, so no line separates them perfectly. Allow violations, but charge for them. For each point the shortfall is $\max(0,\,1-y_i(\mathbf w^\top\mathbf x_i+b))$: zero if it is on the right side with room to spare, growing linearly as it crosses into the margin and beyond. This is the <b>hinge loss</b>. The soft-margin SVM minimises</p>
$$\tfrac12|\mathbf w|^2+C\sum_i\max\left(0,\,1-y_i(\mathbf w^\top\mathbf x_i+b)\right).$$
<p>Read it as a regularised classifier: the first term keeps $\mathbf w$ small (wide margin, simple model), the second fits the data, and $C$ sets the balance. Large $C$: violations are expensive, so the boundary bends to fit training points (low bias, high variance). Small $C$: a wider margin that tolerates errors (more regularised). Compare logistic regression, which uses the smooth log loss $\ln(1+e^{-yz})$ instead: both punish wrong scores roughly linearly, but the hinge is exactly zero once a point is safely classified, which is why only a few points matter to an SVM.</p>

<h3>4. Curved boundaries by adding features</h3>
<p>Suppose class $+1$ sits inside a circle and $-1$ outside. No straight line works in the plane. But add the feature $x_1^2+x_2^2$ (squared distance from the centre) and the classes are separated by a flat cut "$x_1^2+x_2^2&lt;r^2$". In general, map each point to a richer feature vector $\phi(\mathbf x)$ and find a linear boundary there; it appears curved in the original space. The catch is cost: all degree-3 products of 1,000 features already make about 170 million features.</p>

<h3>5. The kernel trick</h3>
<p>The escape comes from how the solution looks. Rewriting the optimisation in its <b>dual</b> form (using Lagrange multipliers) shows that the best $\mathbf w$ is a weighted sum of the training points, $\mathbf w=\sum_i\alpha_iy_i\mathbf x_i$, with $\alpha_i&gt;0$ only for support vectors. So the score of a new point is</p>
$$f(\mathbf x)=\sum_i\alpha_iy_i\,\mathbf x_i^\top\mathbf x+b,$$
<p>and training, too, uses the data only through dot products $\mathbf x_i^\top\mathbf x_j$. In feature space these become $\phi(\mathbf x_i)^\top\phi(\mathbf x_j)$. A <b>kernel</b> is a function $k(\mathbf x,\mathbf z)$ that equals such a dot product but is cheap to compute directly. Example in 2D: $(\mathbf x^\top\mathbf z)^2=(x_1z_1+x_2z_2)^2=x_1^2z_1^2+2x_1x_2z_1z_2+x_2^2z_2^2$, which is $\phi(\mathbf x)^\top\phi(\mathbf z)$ with $\phi(\mathbf x)=(x_1^2,\sqrt2x_1x_2,x_2^2)$. One multiplication and a square replace building the feature vectors.</p>
<p>Common kernels:</p>
<ul>
<li><b>Polynomial</b> $(\mathbf x^\top\mathbf z+c)^d$: all feature products up to degree $d$.</li>
<li><b>RBF (Gaussian)</b> $\exp(-\gamma|\mathbf x-\mathbf z|^2)$: a similarity that is 1 for identical points and decays with distance. Its feature space is infinite-dimensional. The score becomes a sum of bumps centred on the support vectors; $\gamma$ sets their width. Large $\gamma$: narrow bumps, wiggly boundary, risk of overfitting. Small $\gamma$: smooth boundary.</li>
<li><b>Specialised kernels</b> compare strings (protein sequences, by shared substrings) or graphs (molecules), so you can classify objects that are not vectors at all.</li>
</ul>
<p>A function is a valid kernel if every matrix of its values on any set of points, $K_{ij}=k(\mathbf x_i,\mathbf x_j)$, is symmetric with no negative eigenvalues (Mercer's condition).</p>

<h3>6. In practice</h3>
<p>Standardise the features (distances and dot products are scale-sensitive). Tune $C$ and $\gamma$ together by cross-validated grid search over powers of 10. Training cost grows roughly as $n^2$ to $n^3$ in the number of examples, so kernel SVMs suit up to about $10^5$ examples; linear SVMs scale to millions. SVM scores are not probabilities; calibrate them (Platt scaling) if you need probabilities. Variants: <b>support vector regression</b> (ignore errors smaller than $\epsilon$) and <b>one-class SVM</b> (draw a boundary around normal data to flag novelties). The kernel idea lives on in Gaussian processes and kernel ridge regression.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: margin of a given boundary</b>
<p>Boundary $\mathbf w=(3,4)$, $b=-5$. Classify $\mathbf x=(2,1)$ and find its distance. What is the margin width if the support vectors have score $\pm1$?</p>
<p>Score $3(2)+4(1)-5=5$, positive, so class $+1$. $|\mathbf w|=5$, distance $\frac55=1$. Margin width $\frac2{|\mathbf w|}=0.4$.</p></div>
<div class="ex"><b>Example 2: hinge losses</b>
<p>Three points with label $+1$ have scores 2, 0.5 and $-1$. Hinge losses?</p>
<p>$\max(0,1-2)=0$ (safe); $\max(0,1-0.5)=0.5$ (correct side but inside the margin); $\max(0,1+1)=2$ (wrong side). Only the last two affect the solution.</p></div>
<div class="ex"><b>Example 3: an RBF similarity</b>
<p>With $\gamma=0.5$, compute $k$ between $(0,0)$ and $(1,1)$, and between $(0,0)$ and $(3,0)$.</p>
<p>Squared distances 2 and 9. $k=e^{-1}=0.37$ and $e^{-4.5}=0.011$. The far point barely influences predictions near the origin. Double $\gamma$ and the first drops to $e^{-2}=0.14$: influence becomes more local.</p></div>
<div class="ex"><b>Example 4: a kernel SVM prediction by hand</b>
<p>After training, there are two support vectors: $\mathbf x_1=(0,0)$ with $y_1=+1$, $\alpha_1=2$, and $\mathbf x_2=(2,0)$ with $y_2=-1$, $\alpha_2=2$, using an RBF kernel with $\gamma=0.5$ and $b=0$. Classify $\mathbf x=(0.5,0)$.</p>
<p>Squared distances to the support vectors: 0.25 and 2.25. Kernels $e^{-0.125}=0.88$ and $e^{-1.125}=0.32$. Score $f=2(+1)(0.88)+2(-1)(0.32)=1.12&gt;0$, so class $+1$. The new point is classified by a weighted vote of its similarity to each support vector, which is all a kernel SVM ever does. By symmetry, the boundary is the vertical line $x_1=1$, halfway between them.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Forgetting to scale features.</b> A feature in large units dominates distances and dot products.</li>
<li><b>Tuning $C$ and $\gamma$ separately.</b> They interact; search them together.</li>
<li><b>Treating SVM scores as probabilities.</b> They are distances, not calibrated probabilities.</li>
<li><b>Using a kernel SVM on a million examples.</b> Training will be impractically slow; use a linear SVM, gradient boosting or a neural network.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the margin $\frac2{|\mathbf w|}$, and why can we fix the closest scores at $\pm1$?</li>
<li>Why do only the support vectors determine the boundary?</li>
<li>What does $C$ trade off?</li>
<li>Why does the dual form only need dot products, and why does that make kernels possible?</li>
<li>How does $\gamma$ in the RBF kernel affect the boundary?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>If you delete a training point that is not a support vector, what happens to the SVM?</p><details><summary>Show solution</summary><p>Nothing: the solution depends only on the support vectors.</p></details></div>
<div class="prob"><p>Show that $k(\mathbf x,\mathbf z)=(\mathbf x^\top\mathbf z)^2$ in 2D is a dot product of features.</p><details><summary>Show solution</summary><p>$(x_1z_1+x_2z_2)^2=x_1^2z_1^2+2x_1x_2z_1z_2+x_2^2z_2^2=\phi(\mathbf x)^\top\phi(\mathbf z)$ with $\phi=(x_1^2,\sqrt2x_1x_2,x_2^2)$.</p></details></div>
<div class="prob"><p>An RBF SVM fits the training data perfectly but does poorly on validation. Which hyperparameters do you change?</p><details><summary>Show solution</summary><p>Reduce $\gamma$ (smoother boundary) and/or $C$ (more regularisation).</p></details></div>
<div class="prob"><p>Distance from $(1,1)$ to the line $x_1+x_2-4=0$?</p><details><summary>Show solution</summary><p>$\frac{|1+1-4|}{\sqrt2}=\frac2{\sqrt2}=1.41$.</p></details></div>
<div class="prob"><p>An SVM finds $|\mathbf w|=0.5$. What is the margin width?</p><details><summary>Show solution</summary><p>$\frac2{0.5}=4$.</p></details></div>
<div class="prob"><p>Label $-1$, score 0.3. Hinge loss? Is it misclassified?</p><details><summary>Show solution</summary><p>$\max(0,1-(-1)(0.3))=1.3$. Yes: the score is positive but the label is negative.</p></details></div>
<div class="prob"><p>Points on a line: class $+1$ at $x=-1$ and $x=1$, class $-1$ at $x=0$. Why can no linear SVM separate them, and what feature fixes it?</p><details><summary>Show solution</summary><p>No single threshold puts 0 on one side and both $\pm1$ on the other. Add $x^2$: the $+1$ points have $x^2=1$, the $-1$ point $x^2=0$, separable by $x^2=0.5$.</p></details></div>
<div class="prob"><p>Why does the hinge loss give sparse solutions (few support vectors) while logistic regression uses every point?</p><details><summary>Show solution</summary><p>The hinge loss is exactly zero for points beyond the margin, so they exert no pull. The logistic loss $\ln(1+e^{-yz})$ is positive for every point, so every point contributes a little.</p></details></div>
</div>
''', ['d7-1', 'd1-35', 'd1-4'])
