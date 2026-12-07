L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-11', 'Core', r'''
<p>In the 1990s, networks deeper than three or four layers simply refused to learn. Around 2011, swapping one tiny function inside every unit, from the smooth S-shaped sigmoid to the blunt $\max(0,x)$, was one of the changes that suddenly made deep networks trainable. Why should such a small choice matter so much? And at the other end of the network, why do classifiers use cross-entropy, regression uses squared error, and count models something else again? The <b>activation function</b> decides whether gradients can flow through a deep network; the <b>loss function</b> decides what the network is actually trying to achieve. This lesson derives both from what training needs.</p>

<h2>Core ideas</h2>

<h3>1. What an activation function must do</h3>
<p>The activation $\phi$ is applied to each unit's weighted sum. It must be <b>nonlinear</b>, or the whole network collapses to one linear map. During training, backpropagation multiplies the gradient by $\phi'(z)$ at every unit it passes through, layer after layer. So a good hidden-layer activation also needs a derivative that is neither tiny nor huge over the inputs it typically sees. Each activation below is a different answer to that requirement.</p>
<div class="viz" data-viz="activation"></div>

<h3>2. Sigmoid and tanh: smooth but saturating</h3>
<p>The sigmoid $\sigma(z)=\frac1{1+e^{-z}}$ squashes any input into $(0,1)$. Its derivative is $\sigma'(z)=\sigma(z)(1-\sigma(z))$. (Differentiate $(1+e^{-z})^{-1}$ to get $\frac{e^{-z}}{(1+e^{-z})^2}$, which factors as $\sigma\cdot(1-\sigma)$.) That product is largest at $z=0$, where it equals $0.5\times0.5=0.25$, and is near zero when $|z|$ is large: the unit is <b>saturated</b>. Through 10 sigmoid layers the gradient shrinks by at least $0.25^{10}\approx10^{-6}$. That is the vanishing gradient that stalled deep learning.</p>
<p><b>Tanh</b>, $\tanh z=2\sigma(2z)-1$, ranges over $(-1,1)$ and is zero-centred, with peak derivative 1. It helps, but still saturates. Today sigmoids are used where their (0, 1) range is the point: output probabilities, and "gates" that decide how much of a signal to let through (in LSTMs and gated layers).</p>

<h3>3. ReLU and its descendants</h3>
<p>The <b>rectified linear unit</b> $\text{ReLU}(z)=\max(0,z)$ has derivative exactly 1 for $z&gt;0$ and 0 for $z&lt;0$. Active units pass gradients through unchanged, however deep the network. It is also very cheap to compute. The network as a whole is piecewise linear: each unit adds a "hinge", and many hinges can trace any curve.</p>
<p>The weakness: a unit whose input is negative for every example receives no gradient and can never recover, a <b>dead ReLU</b> (often caused by a too-high learning rate). <b>Leaky ReLU</b> ($0.01z$ for negative $z$) and <b>ELU</b> keep a small gradient there. <b>GELU</b>, $z\Phi(z)$ with $\Phi$ the normal distribution's cumulative function, and <b>SiLU/Swish</b>, $z\sigma(z)$, are smooth versions that behave like ReLU for large inputs and dip slightly below zero near the origin. They are the standard in transformers. Many large language models use <b>SwiGLU</b>, where one linear projection, passed through SiLU, gates another by multiplying it entry by entry.</p>

<h3>4. Softmax: an activation for the output</h3>
<p>For $K$ classes the last layer outputs $K$ scores (logits), and $p_k=\frac{e^{z_k}}{\sum_je^{z_j}}$ turns them into probabilities. Adding the same constant to every score changes nothing (it cancels top and bottom), so in code we subtract the largest score before exponentiating, which prevents overflow. Dividing scores by a <b>temperature</b> $T$ before the softmax sharpens ($T&lt;1$) or flattens ($T&gt;1$) the distribution; language models use this to control how adventurous their sampling is.</p>

<h3>5. Where losses come from: negative log-likelihood</h3>
<p>A loss could be any measure of error, but most good ones come from one principle. Treat the network's output as defining a probability distribution for the target, and maximise the probability of the observed data. For independent examples the likelihood is a product; its log is a sum; negate it to get a loss to minimise. Different assumptions about the noise give the familiar losses:</p>
<ul>
<li><b>Gaussian noise</b> around the prediction, $y\sim\mathcal N(\hat y,\sigma^2)$: $-\ln p(y)=\frac{(y-\hat y)^2}{2\sigma^2}+\text{const}$. That is <b>MSE</b>. Predict $\sigma$ as well and you get Gaussian NLL, a regression model that knows its own uncertainty.</li>
<li><b>Laplace noise</b> (heavier tails): $-\ln p\propto|y-\hat y|$, which is <b>MAE</b>, robust to outliers.</li>
<li><b>Categorical outcome</b> with predicted probabilities $\mathbf p$: $-\ln p_{\text{true}}$, <b>cross-entropy</b>.</li>
<li><b>Counts</b> from a Poisson process with predicted rate $\lambda$: $\lambda-y\ln\lambda$, the <b>Poisson NLL</b>; negative binomial for overdispersed counts like sequencing reads.</li>
</ul>
<p>So choosing a loss is choosing a model of how the data vary. Ask what kind of quantity the target is, and the right loss usually follows.</p>

<h3>6. Matching output layer and loss</h3>
<table><tr><th>Task</th><th>Output layer</th><th>Loss</th></tr>
<tr><td>Regression</td><td>linear</td><td>MSE, MAE, Huber; Gaussian NLL for uncertainty</td></tr>
<tr><td>Binary classification</td><td>1 logit</td><td>binary cross-entropy (with logits)</td></tr>
<tr><td>Multi-class</td><td>K logits</td><td>categorical cross-entropy (softmax inside)</td></tr>
<tr><td>Multi-label</td><td>K logits</td><td>K independent binary cross-entropies</td></tr>
<tr><td>Imbalanced detection</td><td>logits</td><td>weighted cross-entropy, focal loss</td></tr>
<tr><td>Segmentation</td><td>per-pixel logits</td><td>cross-entropy + Dice loss</td></tr>
<tr><td>Embeddings / similarity</td><td>vectors</td><td>contrastive (InfoNCE), triplet</td></tr>
<tr><td>Counts</td><td>log-rate</td><td>Poisson, negative binomial NLL</td></tr>
<tr><td>Language modelling</td><td>vocabulary logits</td><td>next-token cross-entropy</td></tr></table>
<p>Pairing the output activation with its matching loss is not a coincidence: softmax with cross-entropy (and sigmoid with binary cross-entropy) gives the gradient $\mathbf p-\mathbf y$, which never vanishes when the model is confidently wrong. Always compute them together with a numerically stable library function (<code>F.cross_entropy</code>, <code>BCEWithLogitsLoss</code>) that takes raw logits, rather than applying softmax and then a log yourself, which can produce $\log0$.</p>

<h3>7. Specialised losses and what they fix</h3>
<p><b>Focal loss</b> multiplies cross-entropy by $(1-p_{\text{true}})^\gamma$, so easy, already-correct examples count for little and training focuses on hard ones; useful when rare objects are swamped by easy background. <b>Dice loss</b> directly rewards overlap between predicted and true regions in image segmentation, where the object may be a tiny fraction of pixels. <b>Contrastive losses</b> pull representations of matching pairs (an image and its caption) together and push non-matching ones apart. <b>Label smoothing</b> replaces the one-hot target with, say, 0.9 on the true class and the rest spread out, discouraging overconfidence.</p>

<h3>8. The loss is not the goal</h3>
<p>Training needs a differentiable loss, but the measure you care about (accuracy, F1, AUC, clinical benefit) is often not differentiable. So we optimise a <b>surrogate</b> loss and monitor the real metric on validation data. If they disagree (the loss falls but F1 does not improve), reconsider the loss: class weights, a ranking loss, or a different threshold.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: gradient flow through sigmoids versus ReLUs</b>
<p>A signal passes through 6 layers with pre-activations around $z=2$. Compare the product of activation derivatives.</p>
<p>Sigmoid: $\sigma(2)=0.88$, $\sigma'=0.88\times0.12=0.105$; product $0.105^6\approx1.3\times10^{-6}$. ReLU: derivative 1; product 1. (Weights also enter the product, but the activation factor alone dooms the sigmoid network.)</p></div>
<div class="ex"><b>Example 2: stable softmax</b>
<p>Scores $(1000,1001,1002)$. Computing $e^{1000}$ overflows. Subtract the maximum, 1002: $(-2,-1,0)$, exponentials $(0.135,0.368,1)$, total 1.503, giving $(0.090,0.245,0.665)$. Same answer, no overflow.</p></div>
<div class="ex"><b>Example 3: choosing a loss</b>
<p>You predict the number of RNA reads for a gene, which ranges from 0 to tens of thousands with variance much larger than the mean.</p>
<p>Counts suggest Poisson; variance much greater than mean says overdispersed, so a negative binomial NLL with the network predicting the log of the mean (so the mean stays positive), and perhaps the dispersion too.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Applying softmax before a loss that already includes it</b> (e.g. PyTorch's cross-entropy expects raw logits). The double softmax trains badly.</li>
<li><b>Softmax for multi-label tasks.</b> It forces labels to compete; use independent sigmoids.</li>
<li><b>Sigmoid or tanh in deep hidden layers</b> without normalisation or residual connections.</li>
<li><b>MSE on probabilities</b> for classification: slow learning when confidently wrong.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the sigmoid's derivative at most 0.25, and why does that matter in deep networks?</li>
<li>What is a dead ReLU, and how do leaky variants avoid it?</li>
<li>Why is MSE the negative log-likelihood of Gaussian noise?</li>
<li>Why should softmax and cross-entropy be computed together?</li>
<li>Why do we monitor a metric separate from the training loss?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why do sigmoid hidden layers make deep networks hard to train?</p><details><summary>Show solution</summary><p>Its derivative is at most 0.25 and near zero when saturated; multiplying many such factors through the layers makes gradients vanish.</p></details></div>
<div class="prob"><p>A model predicts probabilities $(0.7,0.2,0.1)$; the true class is the second. Cross-entropy loss?</p><details><summary>Show solution</summary><p>$-\ln0.2=1.61$.</p></details></div>
<div class="prob"><p>Which output and loss for predicting all diseases present in a chest X-ray (several possible at once)?</p><details><summary>Show solution</summary><p>One logit per disease, each with a sigmoid and binary cross-entropy (multi-label).</p></details></div>
<div class="prob"><p>Compute $\sigma'(0)$ and $\sigma'(4)$.</p><details><summary>Show solution</summary><p>$\sigma(0)=0.5$, so $0.25$. $\sigma(4)=0.982$, so $0.982\times0.018=0.018$.</p></details></div>
<div class="prob"><p>Softmax of $(2,2,2)$? Of $(2,2,2)$ divided by temperature $0.1$?</p><details><summary>Show solution</summary><p>Both $(\frac13,\frac13,\frac13)$: equal scores stay equal at any temperature.</p></details></div>
<div class="prob"><p>Softmax of $(1,0)$ at temperatures 1 and 0.5?</p><details><summary>Show solution</summary><p>$T=1$: $\frac{e}{e+1}=0.73$. $T=0.5$: scores $(2,0)$, $\frac{e^2}{e^2+1}=0.88$. Lower temperature sharpens.</p></details></div>
<div class="prob"><p>Show that the Poisson NLL, $\lambda-y\ln\lambda$, is minimised at $\lambda=y$.</p><details><summary>Show solution</summary><p>Derivative $1-\frac y\lambda=0$ gives $\lambda=y$; the second derivative $\frac y{\lambda^2}&gt;0$, so it is a minimum.</p></details></div>
<div class="prob"><p>In a dataset, 1% of pixels belong to a tumour. Why might plain per-pixel cross-entropy give a model that predicts "no tumour" everywhere, and what helps?</p><details><summary>Show solution</summary><p>Predicting background everywhere already gets 99% of pixels right, so the loss is low. Class weighting, focal loss or Dice loss (which measures overlap with the small tumour region) force attention to the rare class.</p></details></div>
</div>
''', ['d7-10'])
