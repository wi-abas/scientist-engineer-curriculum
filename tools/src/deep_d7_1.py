import html as _h
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = _h.escape('''import numpy as np
def train_logreg(X, y, lr=0.1, epochs=2000, l2=1e-3):
    n, d = X.shape
    w, b = np.zeros(d), 0.0
    for _ in range(epochs):
        p = 1 / (1 + np.exp(-(X @ w + b)))   # predicted probabilities
        w -= lr * (X.T @ (p - y) / n + l2 * w)
        b -= lr * np.mean(p - y)
    return w, b''')

add('d7-1', 'Foundation', r'''
<p>A hospital has records of 1,000 patients: age, blood pressure, cholesterol, and whether each had a heart attack within ten years. A new patient walks in. What is their risk? You could eyeball the table, but with ten measurements per person that is hopeless. Instead, let the data choose a formula: give each measurement a weight, add them up, and tune the weights until the formula agrees with the records as well as possible. That is <b>learning</b> in its simplest form. Predicting a number (blood pressure next year) gives <b>linear regression</b>; predicting a yes/no probability (heart attack or not) gives <b>logistic regression</b>. Almost everything else in machine learning, neural networks included, is built from these two ideas, and a neural network's final layer is literally one of them.</p>

<h2>Core ideas</h2>

<h3>1. A model, a loss, and a way to minimise it</h3>
<p>Every supervised learning method has three parts, and seeing them clearly in the simplest case makes every later method easier.</p>
<ul>
<li><b>Model:</b> a formula with adjustable numbers (parameters). For linear regression, $\hat y=w_1x_1+w_2x_2+\dots+w_dx_d+b=\mathbf w^\top\mathbf x+b$, where $\mathbf x$ is the list of features (measurements) for one example and $\hat y$ ("y-hat") is the prediction.</li>
<li><b>Loss:</b> a single number saying how wrong the predictions are on the training data. For regression, the <b>mean squared error</b> $\text{MSE}=\frac1n\sum_i(\hat y_i-y_i)^2$.</li>
<li><b>Optimiser:</b> a procedure for finding the parameters with the smallest loss.</li>
</ul>
<p>Why squared errors? Squaring makes every error positive, punishes big misses more than small ones, and gives a smooth bowl-shaped loss whose minimum can be found exactly. It is also what maximum likelihood gives if the noise is normally distributed.</p>

<h3>2. Linear regression: two ways to find the best weights</h3>
<p><b>Exactly.</b> Put the training examples as rows of a matrix $X$ (add a column of 1s to absorb $b$) and the targets in a vector $\mathbf y$. The predictions are $X\mathbf w$. At the minimum of the bowl, the gradient is zero:</p>
$$\nabla_{\mathbf w}\tfrac1n|X\mathbf w-\mathbf y|^2=\tfrac2nX^\top(X\mathbf w-\mathbf y)=0\ \Rightarrow\ X^\top X\mathbf w=X^\top\mathbf y.$$
<p>These are the <b>normal equations</b>, and their solution $\mathbf w=(X^\top X)^{-1}X^\top\mathbf y$ is the least-squares fit you met in statistics. Geometrically, $X\mathbf w$ is the projection of $\mathbf y$ onto the space spanned by the feature columns: the residual $\mathbf y-X\mathbf w$ is perpendicular to every feature.</p>
<p><b>Iteratively.</b> With millions of examples or features, forming and inverting $X^\top X$ is too slow. Instead, start with $\mathbf w=0$ and repeatedly step downhill: $\mathbf w\leftarrow\mathbf w-\eta\cdot\frac2nX^\top(X\mathbf w-\mathbf y)$, where the <b>learning rate</b> $\eta$ sets the step size. This is <b>gradient descent</b>, and it is how every neural network is trained. Because the MSE bowl has a single bottom, it reaches the same answer as the exact formula.</p>

<h3>3. From scores to probabilities: the sigmoid</h3>
<p>For a yes/no outcome we want a probability, between 0 and 1. A linear score $z=\mathbf w^\top\mathbf x+b$ can be any number. Squash it with the <b>sigmoid</b> (logistic) function:</p>
$$p=\sigma(z)=\frac1{1+e^{-z}}.$$
<p>At $z=0$, $p=\frac12$; large positive $z$ gives $p$ near 1; large negative gives $p$ near 0. Why this particular squashing function? Solve for $z$: $\frac p{1-p}=e^z$, so</p>
$$z=\ln\frac p{1-p}.$$
<p>The quantity $\frac p{1-p}$ is the <b>odds</b> (a probability of 0.8 is odds of 4 to 1), and $z$ is the <b>log-odds</b>. Logistic regression assumes the log-odds are a linear function of the features. So each weight has a clean meaning: increasing $x_j$ by 1 adds $w_j$ to the log-odds, which multiplies the odds by $e^{w_j}$. A weight of 0.7 for "smoker" means smoking roughly doubles the odds ($e^{0.7}\approx2.0$). The <b>decision boundary</b>, where $p=\frac12$, is where $z=0$: a straight line in 2D, a flat plane (hyperplane) in general.</p>

<h3>4. The right loss for probabilities: cross-entropy</h3>
<p>How should we score a probability? Use likelihood: the probability the model gave to what actually happened. For an example with $y=1$ that is $p$; for $y=0$ it is $1-p$. Over independent examples, multiply them; to make a sum, take logs; to make a loss to minimise, negate. This gives <b>binary cross-entropy</b>:</p>
$$\mathcal L=-\frac1n\sum_i\left[y_i\ln p_i+(1-y_i)\ln(1-p_i)\right].$$
<p>Predicting 0.9 for a true positive costs $-\ln0.9=0.11$; predicting 0.01 for it costs $-\ln0.01=4.6$. Confident mistakes are punished hard.</p>
<p><b>Why not MSE?</b> Through the sigmoid, MSE gives a bumpy (non-convex) loss, and when the model is confidently wrong its gradient almost vanishes, so it learns slowest exactly when it is most wrong. Cross-entropy cancels the sigmoid's flattening. Using $\frac{d\sigma}{dz}=\sigma(1-\sigma)$, the derivative for one example works out to</p>
$$\frac{\partial\mathcal L}{\partial z}=p-y,$$
<p>so the full gradient is $\frac1nX^\top(\mathbf p-\mathbf y)$: the same form as linear regression, prediction minus truth, times the features. The loss is convex (one bowl), so gradient descent finds the global best. There is no closed-form solution here, which is why we need the iterative method.</p>

<h3>5. More than two classes: softmax</h3>
<p>For $K$ classes (cat, dog, fox), compute one score per class, $z_k=\mathbf w_k^\top\mathbf x+b_k$, and turn the scores into probabilities with the <b>softmax</b>:</p>
$$p_k=\frac{e^{z_k}}{\sum_je^{z_j}}.$$
<p>Exponentials make everything positive; dividing by the total makes them add to 1. Train with categorical cross-entropy, $-\ln p_{\text{true class}}$. With $K=2$ this reduces to the sigmoid. This is exactly the output layer of an image classifier or a language model choosing the next word.</p>

<h3>6. Building it from scratch</h3>
<p>The whole learning algorithm fits in a few lines:</p>
<pre><code>''' + CODE + r'''</code></pre>
<p>The extra term <code>l2 * w</code> is <b>L2 regularisation</b>: it adds $\frac\lambda2|\mathbf w|^2$ to the loss, gently pulling weights toward zero so the model doesn't chase noise (and so weights stay finite when the classes are perfectly separable). <b>Standardise</b> features first (subtract the mean, divide by the standard deviation) so that all weights are on comparable scales and gradient descent converges quickly. In practice use <code>sklearn.linear_model.LogisticRegression</code>.</p>

<h3>7. Why these simple models still matter</h3>
<p>They are fast, their weights are interpretable, their probabilities are usually well calibrated, and they are the basis of clinical risk scores. They are the <b>baseline</b> any fancier model must beat; it is surprisingly common for a carefully tuned deep network to fail to. With good features (polynomial terms, interactions, or embeddings from a pretrained network), a linear model on top is often hard to beat.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a one-feature fit by hand</b>
<p>Hours studied $x=(1,2,3)$, scores $y=(2,4,5)$. Fit $\hat y=wx+b$.</p>
<p>Means $\bar x=2$, $\bar y=\frac{11}3$. Slope $w=\frac{\sum(x-\bar x)(y-\bar y)}{\sum(x-\bar x)^2}=\frac{(-1)(-\frac53)+0+(1)(\frac43)}{2}=\frac32$. Intercept $b=\bar y-w\bar x=\frac{11}3-3=\frac23$. Predictions $2.17,3.67,5.17$; residuals $-0.17,0.33,-0.17$, which sum to zero, as least squares guarantees whenever there is an intercept.</p></div>
<div class="ex"><b>Example 2: reading a logistic model</b>
<p>A model for heart-attack risk has $z=-5+0.05\cdot\text{age}+0.7\cdot\text{smoker}$. Risk for a 60-year-old smoker?</p>
<p>$z=-5+3+0.7=-1.3$, $p=\frac1{1+e^{1.3}}=\frac1{1+3.67}=0.21$. A non-smoker of the same age: $z=-2$, $p=0.12$. Odds ratio $e^{0.7}=2.0$: the odds double, $\frac{0.21}{0.79}=0.27$ versus $\frac{0.12}{0.88}=0.135$.</p></div>
<div class="ex"><b>Example 3: one gradient step</b>
<p>One example, $x=2$, $y=1$, current $w=0$, $b=0$, learning rate 0.5. Update?</p>
<p>$z=0$, $p=0.5$, error $p-y=-0.5$. Gradients: $w$: $-0.5\times2=-1$; $b$: $-0.5$. New $w=0+0.5=0.5$, $b=0.25$. Now $z=1.25$, $p=0.78$: closer to the truth.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Calling logistic regression a regression of 0/1 labels.</b> It models probabilities through log-odds; fitting a straight line to 0/1 labels gives "probabilities" below 0 or above 1.</li>
<li><b>Forgetting to standardise.</b> Features on wildly different scales make gradient descent zig-zag and make L2 regularisation unfair across weights.</li>
<li><b>Reading weights causally.</b> A weight describes association while holding the other features fixed, in this data. Correlated features can split or flip weights.</li>
<li><b>Interpreting a weight as a change in probability.</b> It changes the log-odds; the effect on probability depends on where you start.</li>
<li><b>Skipping the baseline.</b> Always fit a linear or logistic model before a deep network, so you know what the extra complexity buys.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What are the three parts of every supervised learning method?</li>
<li>Why is the least-squares residual perpendicular to every feature column?</li>
<li>What does the sigmoid's inverse tell you about what logistic regression assumes?</li>
<li>Why is cross-entropy, not MSE, used to train logistic regression?</li>
<li>What does regularisation do, and why does it help?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A logistic model gives score $z=2$. Predicted probability? And for $z=-2$?</p><details><summary>Show solution</summary><p>$\frac1{1+e^{-2}}=0.881$; by symmetry $1-0.881=0.119$.</p></details></div>
<div class="prob"><p>A probability of 0.75: what are the odds and log-odds?</p><details><summary>Show solution</summary><p>Odds $\frac{0.75}{0.25}=3$; log-odds $\ln3=1.10$.</p></details></div>
<div class="prob"><p>A coefficient for "smoker" is 0.7. Interpret it.</p><details><summary>Show solution</summary><p>Smoking multiplies the odds of the outcome by $e^{0.7}\approx2.0$, holding the other features fixed.</p></details></div>
<div class="prob"><p>Fit $\hat y=wx+b$ to $(0,1),(1,3),(2,5)$.</p><details><summary>Show solution</summary><p>The points lie exactly on $y=2x+1$, so $w=2$, $b=1$ with zero error.</p></details></div>
<div class="prob"><p>Why is MSE a poor loss for classification probabilities?</p><details><summary>Show solution</summary><p>Through the sigmoid it is non-convex, and its gradient vanishes for confidently wrong predictions. Cross-entropy punishes confident errors heavily and gives the clean gradient $p-y$.</p></details></div>
<div class="prob"><p>Cross-entropy loss for one example: true $y=0$, predicted $p=0.8$?</p><details><summary>Show solution</summary><p>$-\ln(1-0.8)=-\ln0.2=1.61$ nats.</p></details></div>
<div class="prob"><p>Softmax of scores $(2,1,0)$?</p><details><summary>Show solution</summary><p>$e^2,e^1,e^0=7.39,2.72,1$, total 11.11, so $(0.665,0.245,0.090)$.</p></details></div>
<div class="prob"><p>Two features are nearly identical copies (say, height in cm and in inches). What happens to their weights without regularisation, and with L2?</p><details><summary>Show solution</summary><p>Without it, the fit cannot tell them apart: weights may become huge and opposite (+1000 and -999) and unstable between runs. L2 prefers small weights and splits the effect evenly between them.</p></details></div>
</div>
''', ['d1-28', 'd1-15'])
