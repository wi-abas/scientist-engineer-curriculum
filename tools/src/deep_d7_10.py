L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-10', 'Core', r'''
<p>A network with a million weights makes a prediction, and the prediction is wrong. Which weights should change, in which direction, and by how much? The naive approach: nudge each weight in turn, rerun the network, and see whether the loss goes up or down. That takes a million forward passes for a single step of learning, and training needs millions of steps. <b>Backpropagation</b> gets the exact answer for every weight at once, for the cost of about two forward passes. It is nothing more than the chain rule from calculus, applied in a clever order. Paired with <b>gradient descent</b>, which uses those answers to improve the weights, it trains every neural network in use, from a tiny classifier to a language model with hundreds of billions of parameters.</p>

<h2>Core ideas</h2>

<h3>1. Gradient descent: walking downhill</h3>
<p>Think of the loss $L(\theta)$ as the height of a landscape over the space of all weights $\theta$. The gradient $\nabla L$ is the vector of partial derivatives $\frac{\partial L}{\partial\theta_j}$: it points in the direction of steepest ascent, and its size says how steep. So step the other way:</p>
$$\theta\leftarrow\theta-\eta\,\nabla L(\theta).$$
<p>Why does this reduce the loss? For a small step $\Delta\theta$, $L(\theta+\Delta\theta)\approx L(\theta)+\nabla L\cdot\Delta\theta$. Choosing $\Delta\theta=-\eta\nabla L$ makes the change $-\eta|\nabla L|^2$, which is negative. The approximation only holds for small steps, which is why the <b>learning rate</b> $\eta$ matters so much. Try it below: too small crawls, too large overshoots the valley and can diverge.</p>
<div class="viz" data-viz="gradient"></div>

<h3>2. The chain rule on a small example</h3>
<p>Take one weight, one input and squared error: $\hat y=wx$, $L=(\hat y-y)^2$, with $x=2$, $y=3$, $w=1$. Compute forward: $\hat y=2$, $L=1$. Now backward. How does $L$ change with $\hat y$? $\frac{\partial L}{\partial\hat y}=2(\hat y-y)=-2$. How does $\hat y$ change with $w$? $\frac{\partial\hat y}{\partial w}=x=2$. The chain rule multiplies them: $\frac{\partial L}{\partial w}=-2\times2=-4$. Negative, so increasing $w$ reduces the loss. A step with $\eta=0.1$ gives $w=1.4$, $\hat y=2.8$, $L=0.04$.</p>
<p>A network is a long chain of such operations: $L=\ell(f_3(f_2(f_1(\mathbf x))))$. The derivative with respect to something deep inside is a product of local derivatives along the chain:</p>
$$\frac{\partial L}{\partial\theta_1}=\frac{\partial L}{\partial f_3}\cdot\frac{\partial f_3}{\partial f_2}\cdot\frac{\partial f_2}{\partial f_1}\cdot\frac{\partial f_1}{\partial\theta_1}.$$

<h3>3. Why backwards is the clever order</h3>
<p>Every weight's gradient starts with the same factor, $\frac{\partial L}{\partial f_3}$, and the weights in early layers share longer and longer common prefixes. Backpropagation starts at the loss and works backward, computing for each layer the gradient of the loss with respect to that layer's output, $\boldsymbol\delta$, and passing it down. Each layer uses the $\boldsymbol\delta$ it receives to get its own weights' gradients, then computes the $\boldsymbol\delta$ for the layer below. Nothing is computed twice. The total cost is a small constant times one forward pass, however many weights there are. Doing it the other way (forward from each weight) would repeat the shared work once per weight. Computing derivatives this way is called <b>reverse-mode automatic differentiation</b>, and PyTorch and JAX do it automatically for any code you write.</p>
<p>The forward pass must <b>store</b> each layer's inputs and activations, because the local derivatives need them. That memory, not the weights, often limits how large a batch fits on a GPU. <b>Activation checkpointing</b> stores only some and recomputes the rest during the backward pass, trading compute for memory.</p>

<h3>4. The three local rules</h3>
<p>Almost every network is built from three pieces. Here is what each does in the backward pass, given the incoming gradient $\boldsymbol\delta=\frac{\partial L}{\partial\mathbf z}$ at its output:</p>
<ul>
<li><b>Linear layer</b> $\mathbf z=W\mathbf x+\mathbf b$. Since $z_i=\sum_jW_{ij}x_j+b_i$, we get $\frac{\partial L}{\partial W_{ij}}=\delta_ix_j$, so $\frac{\partial L}{\partial W}=\boldsymbol\delta\mathbf x^\top$ (each weight's gradient is "error at its output times signal at its input"); $\frac{\partial L}{\partial\mathbf b}=\boldsymbol\delta$; and the gradient passed down is $\frac{\partial L}{\partial\mathbf x}=W^\top\boldsymbol\delta$.</li>
<li><b>Elementwise activation</b> $\mathbf h=\phi(\mathbf z)$: multiply the incoming gradient by $\phi'(\mathbf z)$ entry by entry. For ReLU, that passes the gradient where $z&gt;0$ and blocks it where $z&lt;0$.</li>
<li><b>Softmax with cross-entropy</b>: the gradient with respect to the scores is simply $\mathbf p-\mathbf y$, predicted probabilities minus the one-hot truth.</li>
</ul>

<h3>5. Mini-batches: noisy but fast</h3>
<p>The true gradient averages over the whole training set, which can be millions of examples. <b>Stochastic</b> (mini-batch) gradient descent estimates it from a random batch of, say, 32 to 4,096 examples. The estimate is unbiased (correct on average) but noisy. Taking many cheap noisy steps beats taking a few precise expensive ones, and the noise even helps: it shakes the weights out of sharp, narrow valleys into broad ones that tend to generalise better.</p>

<h3>6. Better steps: momentum and Adam</h3>
<p>Plain gradient descent struggles in a long narrow valley: the gradient points mostly across the valley, so the weights zig-zag from wall to wall while creeping along the floor. <b>Momentum</b> keeps a running "velocity":</p>
$$\mathbf v\leftarrow\beta\mathbf v+\nabla L,\qquad\theta\leftarrow\theta-\eta\mathbf v,$$
<p>with $\beta\approx0.9$. The across-valley components alternate in sign and cancel; the along-valley components agree and accumulate, up to $\frac1{1-\beta}=10$ times. Like a ball rolling downhill, it speeds up along consistent directions.</p>
<p><b>Adam</b> also keeps a running average of each parameter's squared gradient and divides the step by its square root. Parameters with consistently large gradients get smaller steps; rarely updated ones get larger steps. Every parameter moves at a sensible rate without hand-tuning. <b>AdamW</b>, which applies weight decay separately from the gradient scaling, is the default for deep learning.</p>

<h3>7. The learning rate and its schedule</h3>
<p>The learning rate is the most important hyperparameter. For a simple bowl $L=\frac a2w^2$, the update is $w\leftarrow w-\eta aw=(1-\eta a)w$. If $\eta a&lt;1$, $w$ shrinks smoothly; between 1 and 2, it overshoots and oscillates while shrinking; above 2, $|1-\eta a|&gt;1$ and it explodes. So the largest stable rate is set by the steepest curvature. In practice: start with a short <b>warmup</b> (small rates while weights are random and gradients erratic), then <b>decay</b> (cosine or step schedules) so the weights settle into a minimum. A quick <b>range test</b>, raising the rate exponentially over a few hundred steps and watching where the loss starts to blow up, finds a good range.</p>

<h3>8. Vanishing and exploding gradients</h3>
<p>The gradient reaching layer 1 of a 50-layer network is a product of 50 factors. If each is about 0.5, the product is $10^{-15}$: early layers stop learning (<b>vanishing</b>). If each is about 1.5, it is $6\times10^8$: updates blow up (<b>exploding</b>). The fixes all aim to keep each factor near 1: careful initialisation (He or Xavier scaling, which sets weights' variance so signals keep their size layer to layer), ReLU-family activations (derivative 1 where active), normalisation layers, <b>residual connections</b> (which add an identity path so gradients can skip layers), and <b>gradient clipping</b> (cap the gradient's size).</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: backprop through two layers</b>
<p>$h=\text{ReLU}(w_1x)$, $\hat y=w_2h$, $L=\frac12(\hat y-y)^2$, with $x=1$, $y=4$, $w_1=2$, $w_2=1$.</p>
<p>Forward: $z=2$, $h=2$, $\hat y=2$, $L=2$. Backward: $\frac{\partial L}{\partial\hat y}=\hat y-y=-2$. $\frac{\partial L}{\partial w_2}=-2\cdot h=-4$. Passed down: $\frac{\partial L}{\partial h}=-2\cdot w_2=-2$. Through ReLU ($z&gt;0$, derivative 1): $\frac{\partial L}{\partial z}=-2$. $\frac{\partial L}{\partial w_1}=-2\cdot x=-2$. Both gradients negative: increase both weights.</p></div>
<div class="ex"><b>Example 2: checking a gradient numerically</b>
<p>For Example 1, estimate $\frac{\partial L}{\partial w_1}$ with $\epsilon=0.01$.</p>
<p>$w_1=2.01$: $\hat y=2.01$, $L=\frac12(1.99)^2=1.98005$. $w_1=1.99$: $L=\frac12(2.01)^2=2.02005$. $\frac{1.98005-2.02005}{0.02}=-2.0$. It matches. This "gradient check" catches bugs in hand-written backward passes.</p></div>
<div class="ex"><b>Example 3: when the learning rate is too big</b>
<p>Minimise $L=2w^2$ from $w=1$. Compare $\eta=0.1$, $0.4$ and $0.6$.</p>
<p>Gradient $4w$, so $w\leftarrow(1-4\eta)w$. $\eta=0.1$: factor 0.6, smooth convergence. $\eta=0.4$: factor $-0.6$, oscillating but converging. $\eta=0.6$: factor $-1.4$: $1,-1.4,1.96,-2.74,\dots$ diverges. The limit is $\eta&lt;\frac2a=0.5$.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Ignoring a NaN loss.</b> Usually a learning rate too high or an unstable computation (log of 0, exponential of a huge number). Lower the rate, clip gradients, use stable combined loss functions.</li>
<li><b>Forgetting to zero gradients</b> between steps in PyTorch: they accumulate by default.</li>
<li><b>Changing several things at once</b> when training fails. First check the network can overfit a tiny batch; if it cannot, there is a bug.</li>
<li><b>Thinking backprop is a learning algorithm.</b> It only computes gradients; the optimiser decides what to do with them.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does stepping against the gradient lower the loss, and why only for small steps?</li>
<li>Why is computing gradients backward from the loss so much cheaper than forward from each weight?</li>
<li>Why is the gradient of a linear layer's weights "output error times input"?</li>
<li>How does momentum help in a narrow valley?</li>
<li>Why do gradients vanish in deep networks, and how do residual connections help?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>For $L=(wx-y)^2$ with $x=2$, $y=3$, $w=1$, compute $\frac{\partial L}{\partial w}$ and one step with $\eta=0.1$.</p><details><summary>Show solution</summary><p>$2(wx-y)x=2(-1)(2)=-4$; $w\leftarrow1+0.4=1.4$.</p></details></div>
<div class="prob"><p>Training loss becomes NaN after a few hundred steps. Two likely causes?</p><details><summary>Show solution</summary><p>A learning rate too high (divergence), or numerical overflow such as the log of 0 or the exponential of a huge score. Lower the rate, clip gradients, use stable loss functions.</p></details></div>
<div class="prob"><p>Why must backprop store forward activations, and what is the memory trade-off?</p><details><summary>Show solution</summary><p>Local derivatives depend on them (e.g. $\frac{\partial L}{\partial W}=\boldsymbol\delta\mathbf x^\top$ needs $\mathbf x$). Checkpointing recomputes some during the backward pass, trading compute for memory.</p></details></div>
<div class="prob"><p>A linear layer has input $\mathbf x=(1,2)$ and receives $\boldsymbol\delta=(0.5,-1)$. Find $\frac{\partial L}{\partial W}$.</p><details><summary>Show solution</summary><p>$\boldsymbol\delta\mathbf x^\top=\begin{pmatrix}0.5&amp;1\\-1&amp;-2\end{pmatrix}$.</p></details></div>
<div class="prob"><p>In the same layer with $W=\begin{pmatrix}1&amp;0\\2&amp;1\end{pmatrix}$, what gradient is passed down?</p><details><summary>Show solution</summary><p>$W^\top\boldsymbol\delta=\begin{pmatrix}1&amp;2\\0&amp;1\end{pmatrix}\begin{pmatrix}0.5\\-1\end{pmatrix}=(-1.5,-1)$.</p></details></div>
<div class="prob"><p>A ReLU unit has pre-activation $z=-3$. What gradient flows through it? What happens if this is true for every input?</p><details><summary>Show solution</summary><p>Zero. If $z&lt;0$ for every input, the unit never gets a gradient and never recovers: a "dead" ReLU.</p></details></div>
<div class="prob"><p>Each layer multiplies the gradient by about 0.8. How much of it reaches the first of 30 layers?</p><details><summary>Show solution</summary><p>$0.8^{30}\approx0.0012$: early layers learn about a thousand times slower.</p></details></div>
<div class="prob"><p>With momentum $\beta=0.9$ and a constant gradient $g$, what does the velocity approach?</p><details><summary>Show solution</summary><p>$v=\beta v+g$ settles at $v=\frac g{1-\beta}=10g$: an effective step ten times larger along consistent directions.</p></details></div>
</div>
''', ['d7-9', 'd1-15'])
