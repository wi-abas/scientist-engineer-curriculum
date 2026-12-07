import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d7-10', 'Core', r'''
<p>Backpropagation computes the gradient of the loss with respect to every parameter in one backward sweep; gradient descent uses those gradients to improve the parameters. Together they train every neural network, from tiny MLPs to trillion-parameter language models.</p>
<h2>Core ideas</h2>
<h3>Computation graphs and the chain rule</h3>
<p>A network is a composition of operations. For $L=\ell(f_3(f_2(f_1(\mathbf x))))$, the chain rule multiplies local derivatives: $\frac{\partial L}{\partial\theta_1}=\frac{\partial L}{\partial f_3}\frac{\partial f_3}{\partial f_2}\frac{\partial f_2}{\partial f_1}\frac{\partial f_1}{\partial\theta_1}$. <b>Backpropagation</b> evaluates this right-to-left from the loss, reusing each intermediate gradient: the cost of a full gradient is only a small constant multiple of one forward pass. This is reverse-mode automatic differentiation.</p>
<h3>Local rules</h3>
<p>For a linear layer $\mathbf z=W\mathbf x+\mathbf b$ receiving upstream gradient $\boldsymbol\delta=\partial L/\partial\mathbf z$: $\partial L/\partial W=\boldsymbol\delta\mathbf x^\top$, $\partial L/\partial\mathbf b=\boldsymbol\delta$, and $\partial L/\partial\mathbf x=W^\top\boldsymbol\delta$ passes back. Through an elementwise activation, multiply by $\phi'(\mathbf z)$. Softmax + cross-entropy gives the simple $\mathbf p-\mathbf y$.</p>
<h3>Gradient descent variants</h3>
<ul><li><b>Batch GD:</b> full dataset per step; precise, slow.</li>
<li><b>Stochastic / mini-batch GD:</b> 32–4096 examples per step; noisy but fast and the noise helps generalisation.</li>
<li><b>Momentum:</b> accumulate a velocity to roll through ravines: $\mathbf v\leftarrow\beta\mathbf v+\nabla L$, $\theta\leftarrow\theta-\eta\mathbf v$.</li>
<li><b>Adam / AdamW:</b> per-parameter step sizes from running averages of gradients and squared gradients; the default for deep learning (AdamW decouples weight decay).</li></ul>
<div class="viz" data-viz="gradient"></div>
<h3>Learning rate: the most important hyperparameter</h3>
<p>Too high diverges, too low crawls. Use warmup (start small) and decay schedules (cosine, step). A learning-rate range test (increase it exponentially and watch the loss) finds a good range quickly.</p>
<h3>Practical issues</h3>
<p><b>Vanishing/exploding gradients</b> in deep nets: products of many factors shrink or blow up. Fixes: good initialisation (He, Xavier), ReLU-family activations, normalisation layers (BatchNorm, LayerNorm), residual connections, gradient clipping. Check gradients numerically on small cases when writing custom layers; monitor loss curves, gradient norms and the update/weight ratio.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>For $L=(wx-y)^2$ with $x=2,y=3,w=1$, compute $\partial L/\partial w$ and one GD step with $\eta=0.1$.</p><details><summary>Show solution</summary><p>$2(wx-y)x=2(-1)(2)=-4$; $w\leftarrow1+0.4=1.4$.</p></details></div>
<div class="prob"><p>Training loss becomes NaN after a few hundred steps. Two likely causes?</p><details><summary>Show solution</summary><p>Learning rate too high (divergence) or numerical overflow (e.g. log of 0, exp of large logits); fix with lower LR, clipping, stable loss functions.</p></details></div>
<div class="prob"><p>Why does backprop need to store forward activations, and what's the memory trade-off?</p><details><summary>Show solution</summary><p>Local derivatives depend on them. Activation checkpointing recomputes some during the backward pass, trading compute for memory.</p></details></div>
</div>
''', ['d7-9', 'd1-15'])
