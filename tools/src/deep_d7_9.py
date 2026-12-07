import html as _h
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = _h.escape('''import numpy as np
rng = np.random.default_rng(0)
W1, b1 = rng.normal(0, 0.5, (2, 16)), np.zeros(16)
W2, b2 = rng.normal(0, 0.5, (16, 1)), np.zeros(1)
def forward(X):
    h = np.tanh(X @ W1 + b1)
    p = 1 / (1 + np.exp(-(h @ W2 + b2)))
    return h, p
# XOR-like data: not linearly separable, but a 1-hidden-layer MLP learns it
X = rng.uniform(-1, 1, (400, 2)); y = ((X[:, 0] * X[:, 1]) > 0).astype(float)[:, None]
for step in range(3000):
    h, p = forward(X)
    d2 = (p - y) / len(X)                 # dL/dlogit for cross-entropy
    dW2, db2 = h.T @ d2, d2.sum(0)
    dh = d2 @ W2.T * (1 - h**2)           # chain rule through tanh
    dW1, db1 = X.T @ dh, dh.sum(0)
    for P, G in ((W1, dW1), (b1, db1), (W2, dW2), (b2, db2)):
        P -= 1.0 * G
print("accuracy", ((forward(X)[1] > 0.5) == y).mean())''')

add('d7-9', 'Foundation', r'''
<p>Here is a pattern logistic regression cannot learn. Points in a square are labelled "yes" when their two coordinates have the same sign (top-right and bottom-left quarters) and "no" otherwise. This is the XOR problem. No single straight line separates the yeses from the nos, and a logistic model draws only one straight line. But two lines can do it: one model detects "both positive", another "both negative", and a third combines their answers. Stack simple models so that some feed others, learn all their weights together, and you have a <b>neural network</b>. With enough units and data, such stacks can approximate almost any input-output relationship, and they power modern image recognition, language models and protein structure prediction.</p>

<h2>Core ideas</h2>

<h3>1. A neuron is logistic regression</h3>
<p>A single <b>unit</b> (neuron) computes a weighted sum of its inputs plus a bias, then passes it through a nonlinear <b>activation function</b> $\phi$. Networks of such units are what this lesson builds up.</p>
$$a=\phi(\mathbf w^\top\mathbf x+b).$$
<p>With $\phi$ the sigmoid, this is exactly logistic regression. Its weights decide which combination of inputs it responds to; the activation decides how. A <b>layer</b> is many units reading the same inputs, each with its own weights: stack their weight vectors as the rows of a matrix $W$ and the layer computes $\mathbf h=\phi(W\mathbf x+\mathbf b)$, applying $\phi$ to each entry.</p>

<h3>2. Stacking layers</h3>
<p>A <b>multi-layer perceptron</b> (MLP) feeds each layer's outputs into the next:</p>
$$\mathbf h_1=\phi(W_1\mathbf x+\mathbf b_1),\quad\mathbf h_2=\phi(W_2\mathbf h_1+\mathbf b_2),\quad\hat{\mathbf y}=W_3\mathbf h_2+\mathbf b_3.$$
<p>The middle layers are <b>hidden</b>: nobody tells them what to compute. Training discovers useful intermediate features. The last layer matches the task: a linear output for regression, a sigmoid or softmax for classification.</p>

<h3>3. Why the nonlinearity is essential</h3>
<p>Remove $\phi$ and stack two layers: $W_2(W_1\mathbf x+\mathbf b_1)+\mathbf b_2=(W_2W_1)\mathbf x+(W_2\mathbf b_1+\mathbf b_2)$. That is a single linear map. A hundred linear layers are still one linear map and can still draw only one straight boundary. The nonlinearity is what lets each layer bend the space so the next can cut it differently.</p>
<p>Here is XOR solved by hand, using a step activation (1 if the input is positive, else 0) on inputs $x_1,x_2\in\{0,1\}$, where the target is 1 when exactly one input is 1. Hidden unit A computes $\text{step}(x_1+x_2-0.5)$, "at least one is on". Hidden unit B computes $\text{step}(x_1+x_2-1.5)$, "both are on". The output computes $\text{step}(A-B-0.5)$, "at least one but not both". Check: (0,0) gives A = 0, B = 0, out 0; (1,0) gives 1, 0, out 1; (1,1) gives 1, 1, out 0. The hidden layer transformed the inputs into a space, (A, B), where one line suffices. That is what every hidden layer does: re-describe the data so the next step is easier.</p>

<h3>4. How much can a network represent?</h3>
<p>The <b>universal approximation theorem</b> says that one hidden layer with enough units can approximate any continuous function on a bounded region as closely as you like. The intuition in one dimension: two shifted, steep sigmoid units subtracted make a "bump"; enough bumps of the right heights can trace any curve, like a bar chart approximating a smooth graph.</p>
<p>But "enough units" can be astronomically many. <b>Depth</b> is far more efficient for the kinds of functions found in nature, which are built from parts: edges make textures, textures make parts, parts make objects. A deep network reuses lower-level features in many higher-level ones, so it needs exponentially fewer units than a shallow one for such compositional functions. That is why networks with tens or hundreds of layers took over.</p>

<h3>5. Counting parameters</h3>
<p>A fully connected layer from $n_{\text{in}}$ to $n_{\text{out}}$ units has an $n_{\text{out}}\times n_{\text{in}}$ weight matrix plus $n_{\text{out}}$ biases. A network for 28×28 digit images ($784$ inputs) with one hidden layer of 256 units and 10 outputs has $784\times256+256+256\times10+10=203{,}530$ parameters, all learned from data. Large language models have hundreds of billions.</p>

<h3>6. How the weights are learned</h3>
<p>Training is the same recipe as for logistic regression, just bigger:</p>
<ol>
<li>Run a <b>mini-batch</b> of examples (say 64) forward through the network to get predictions.</li>
<li>Compute the loss (cross-entropy for classification, MSE for regression).</li>
<li>Compute the gradient of the loss with respect to every weight, by <b>backpropagation</b>: the chain rule applied backwards through the layers (next lesson).</li>
<li>Nudge every weight a little against its gradient (gradient descent, usually the Adam variant).</li>
<li>Repeat over many passes through the data (<b>epochs</b>).</li>
</ol>
<p>Unlike logistic regression, the loss surface is not one bowl; it has many valleys. Remarkably, gradient descent from a small random starting point reliably finds good ones in large networks. Weights must start random, not zero: if all hidden units start identical, they get identical gradients and stay identical forever.</p>

<h3>7. A network from scratch</h3>
<p>This trains a one-hidden-layer network on XOR-like data in plain NumPy. The backward pass is the chain rule written out by hand:</p>
<pre><code>''' + CODE + r'''</code></pre>
<p>In practice, frameworks such as <b>PyTorch</b> and <b>JAX</b> compute gradients automatically (automatic differentiation) and run on GPUs. You write only the forward pass.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a forward pass</b>
<p>Inputs $\mathbf x=(1,2)$. Hidden layer with ReLU ($\phi(z)=\max(0,z)$), weights $W_1=\begin{pmatrix}1&amp;-1\\0.5&amp;0.5\end{pmatrix}$, biases $(0,-1)$. Output $\hat y=2h_1+3h_2$.</p>
<p>Pre-activations: $1-2+0=-1$ and $0.5+1-1=0.5$. After ReLU: $h=(0,0.5)$. Output $2(0)+3(0.5)=1.5$. The first unit is "off" for this input, so it contributes nothing.</p></div>
<div class="ex"><b>Example 2: parameter count</b>
<p>An MLP with layers $100\to64\to64\to1$.</p>
<p>$100\times64+64=6{,}464$; $64\times64+64=4{,}160$; $64+1=65$. Total 10,689.</p></div>
<div class="ex"><b>Example 3: why zero initialisation fails</b>
<p>A hidden layer of 16 units all start with the same weights. What happens during training?</p>
<p>Every unit computes the same output, so the backward pass gives each the same gradient, so they update identically and remain copies. The layer behaves like a single unit. Random initialisation breaks the symmetry.</p></div>
<div class="ex"><b>Example 4: building a function from ReLU pieces</b>
<p>Use ReLU units to make the "tent" function that is 0 for $x\le0$, rises to 1 at $x=1$, and falls back to 0 at $x=2$.</p>
<p>Each ReLU $\max(0,x-c)$ is a hinge that starts rising at $x=c$. Combine three: $f(x)=\text{ReLU}(x)-2\,\text{ReLU}(x-1)+\text{ReLU}(x-2)$. For $0\le x\le1$: $f=x$. For $1\le x\le2$: $x-2(x-1)=2-x$. For $x\ge2$: $x-2(x-1)+(x-2)=0$. So a hidden layer of three ReLU units with output weights $1,-2,1$ draws the tent. Add more tents of different heights and positions and you can trace any continuous curve as closely as you like, which is the universal approximation theorem in action for ReLU networks.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Forgetting the nonlinearity.</b> Stacked linear layers are one linear layer.</li>
<li><b>Reaching for a network first.</b> On small tabular data, logistic regression or gradient boosting usually does as well or better.</li>
<li><b>Unscaled inputs.</b> Large raw values saturate activations and slow training; standardise inputs.</li>
<li><b>Reading universal approximation as "any network will learn anything".</b> It says a solution exists, not that training will find it or that it will generalise.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>How is a single neuron related to logistic regression?</li>
<li>Why do stacked linear layers collapse into one?</li>
<li>How does the hidden layer in the XOR network make the problem linearly separable?</li>
<li>Why is depth more efficient than width for compositional functions?</li>
<li>Why must weights be initialised randomly?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How many parameters in an MLP with layers 784 → 256 → 10?</p><details><summary>Show solution</summary><p>$784\times256+256+256\times10+10=203{,}530$.</p></details></div>
<div class="prob"><p>Why can't a single logistic unit solve XOR?</p><details><summary>Show solution</summary><p>Its decision boundary is a straight line, and XOR's classes are not linearly separable.</p></details></div>
<div class="prob"><p>Show that two linear layers without activation equal one linear layer.</p><details><summary>Show solution</summary><p>$W_2(W_1\mathbf x+\mathbf b_1)+\mathbf b_2=(W_2W_1)\mathbf x+(W_2\mathbf b_1+\mathbf b_2)$.</p></details></div>
<div class="prob"><p>Design step-activation units computing AND and OR of two 0/1 inputs.</p><details><summary>Show solution</summary><p>AND: $\text{step}(x_1+x_2-1.5)$. OR: $\text{step}(x_1+x_2-0.5)$.</p></details></div>
<div class="prob"><p>Forward pass: $x=2$, hidden unit $h=\max(0,3x-4)$, output $\hat y=-h+1$.</p><details><summary>Show solution</summary><p>$h=\max(0,2)=2$, $\hat y=-1$.</p></details></div>
<div class="prob"><p>A network maps 20 inputs through hidden layers of 50 and 50 to 3 softmax outputs. Count parameters.</p><details><summary>Show solution</summary><p>$20\cdot50+50=1{,}050$; $50\cdot50+50=2{,}550$; $50\cdot3+3=153$. Total 3,753.</p></details></div>
<div class="prob"><p>Sketch how two sigmoid units can make a bump between $x=1$ and $x=2$.</p><details><summary>Show solution</summary><p>$\sigma(k(x-1))-\sigma(k(x-2))$ with large $k$: the first switches on at 1, the second at 2, and their difference is about 1 between them and 0 elsewhere.</p></details></div>
<div class="prob"><p>Which output layer and loss for (a) predicting a patient's age, (b) predicting one of 5 tumour types?</p><details><summary>Show solution</summary><p>(a) One linear output with MSE (or MAE). (b) Five-way softmax with categorical cross-entropy.</p></details></div>
</div>
''', ['d7-1', 'd1-18'])
