L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-12', 'Core', r'''
<p>A student memorises the answers to every past exam paper word for word and scores 100% on them. On the real exam, with new questions, they fail. Another student learns the methods and scores 85% on both. A model can do either. Fitting the training data is easy; a flexible enough model can memorise it entirely, noise and all. What we want is <b>generalisation</b>: good performance on data the model has never seen. <b>Regularisation</b> is any technique that pushes a model toward the second student. Yet modern deep networks, with far more parameters than training examples, can memorise random labels perfectly and still generalise well on real ones, which has forced a rethink of what overfitting means.</p>

<h2>Core ideas</h2>

<h3>1. Underfitting and overfitting</h3>
<p>Fit polynomials to 10 noisy points from a smooth curve. A straight line misses the curve's shape: <b>underfitting</b>, poor on training and test data alike. A degree-9 polynomial passes through every point exactly but swings wildly between them: <b>overfitting</b>, perfect on training data and bad on new data. Somewhere in between is a degree that captures the shape and ignores the noise. Try it:</p>
<div class="viz" data-viz="overfit"></div>
<p>The diagnosis comes from comparing errors. High training error means underfitting. Low training error but much higher validation error means overfitting. The gap between them is the <b>generalisation gap</b>.</p>

<h3>2. Bias, variance and noise</h3>
<p>Imagine training the same kind of model on many different training sets drawn from the same source, and looking at its prediction at one point $x$. The expected squared error on a new example splits into three parts:</p>
$$\mathbb E[(y-\hat f(x))^2]=\underbrace{(\bar f(x)-f(x))^2}_{\text{bias}^2}+\underbrace{\mathbb E[(\hat f(x)-\bar f(x))^2]}_{\text{variance}}+\underbrace{\sigma^2}_{\text{noise}},$$
<p>where $f$ is the true function, $\bar f$ the model's average prediction over training sets, and $\sigma^2$ the noise in $y$. (Expand the square around $\bar f(x)$; the cross terms average to zero because the new example's noise is independent of the training set.) <b>Bias</b> is systematic error from a model too simple to represent $f$. <b>Variance</b> is how much the model changes with the particular sample, the price of flexibility. <b>Noise</b> cannot be reduced by any model. Making a model more flexible lowers bias and raises variance; regularisation deliberately accepts a little bias to cut variance a lot.</p>

<h3>3. Penalising large weights: L2 and L1</h3>
<p>Overfitted models tend to have large, finely balanced weights that produce wild swings. Add a penalty to the loss:</p>
$$\mathcal L_{\text{total}}=\mathcal L_{\text{data}}+\lambda|\mathbf w|^2\quad\text{(L2, ridge, weight decay)}.$$
<p>Its gradient adds $2\lambda\mathbf w$, so each step shrinks every weight by a fixed fraction, hence "weight decay". Weights survive only if the data keep pushing them up. The result is a smoother function. For linear regression the solution becomes $\mathbf w=(X^\top X+\lambda I)^{-1}X^\top\mathbf y$: adding $\lambda$ to the diagonal also stabilises the inverse when features are correlated.</p>
<p><b>L1</b> (lasso) penalises $\lambda\sum|w_j|$ instead. Its gradient is a constant $\pm\lambda$, however small the weight, so it pushes small weights all the way to exactly zero; L2's push weakens as the weight shrinks, so weights get small but rarely zero. L1 therefore selects features, useful when you believe only a few of many features matter (say, a few genes out of 20,000). $\lambda$ is chosen by validation.</p>

<h3>4. The best regulariser: more data, real or synthetic</h3>
<p>Variance falls as data grow: with more examples, noise averages out and fewer functions fit them all. When you cannot collect more, <b>data augmentation</b> creates plausible new examples by applying changes that you know do not alter the label: crops, flips, rotations, colour shifts and noise for images; mixup (blending two examples and their labels). Each augmentation encodes knowledge of an <b>invariance</b>. A flipped cat is still a cat, but a flipped "b" is a "d", and a flipped chest X-ray puts the heart on the wrong side: augmentations must preserve the label.</p>

<h3>5. Regularisers for deep networks</h3>
<ul>
<li><b>Dropout:</b> during training, set each hidden unit's output to zero with probability $p$ (say 0.1 to 0.5) and scale the survivors by $\frac1{1-p}$ so the expected signal is unchanged. No unit can rely on any particular other unit being present, so features must be individually useful and redundant. Each step trains a different random sub-network, and at test time (dropout off) the full network approximates an average of all of them, a cheap ensemble.</li>
<li><b>Early stopping:</b> watch validation loss during training and keep the weights from its minimum. Gradient descent fits the broad patterns first and the noise later, so stopping early limits how far the weights travel from their small initial values, an effect similar to L2.</li>
<li><b>Weight decay</b> with AdamW, <b>label smoothing</b> (soft targets discourage overconfidence), <b>normalisation layers</b>, and <b>stochastic depth</b> (randomly skip whole residual blocks).</li>
<li><b>Transfer learning:</b> start from a model pretrained on a large dataset, so the network begins with good general features and needs few examples to adapt.</li>
<li><b>Architecture as regulariser:</b> convolutions share the same weights across positions, building in the assumption that a pattern means the same thing anywhere in an image. Fewer free parameters, matched to the problem, generalise better.</li>
</ul>

<h3>6. Modern surprises: double descent and scale</h3>
<p>The classical picture says test error is U-shaped in model size. Experiments show something stranger. As capacity grows, test error falls, then rises to a peak near the <b>interpolation threshold</b>, where the model has just enough capacity to fit the training data exactly, then falls <em>again</em> as models grow far beyond it: <b>double descent</b>. Why? At the threshold there is essentially one way to fit every point, and it must contort itself. With vastly more parameters, there are infinitely many perfect fits, and gradient descent from small random weights tends to find the smoothest, lowest-norm one: an <b>implicit regularisation</b> built into the training procedure. Networks big enough to memorise random labels still choose simple solutions when real structure is present.</p>
<p>In practice, larger models trained on more data, with sensible regularisation, usually win. <b>Scaling laws</b> describe test loss falling as a smooth power law in parameters, data and compute, which is how large AI models are planned.</p>

<h3>7. Generalisation is not robustness to shift</h3>
<p>Everything above assumes new data come from the same distribution as the training data. Real deployments break that. <b>Covariate shift</b>: inputs change (a new scanner, a different population). <b>Label shift</b>: the base rate changes (a disease becomes more common in winter). <b>Concept shift</b>: the relationship itself changes (a new virus variant presents differently). No amount of regularisation fixes a shift the training data never showed. The defences are diverse training data, validation on held-out sites or time periods, monitoring after deployment, and recalibration.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: reading the curves</b>
<p>(a) Training accuracy 99%, validation 70%. (b) Both 60%, where experts reach 90%. Diagnose each.</p>
<p>(a) Overfitting (high variance): get more data or augmentation, add weight decay or dropout, use early stopping or a smaller model. (b) Underfitting (high bias): a larger model, better features, longer training, less regularisation, and check for bugs such as mismatched labels.</p></div>
<div class="ex"><b>Example 2: weight decay as shrinkage</b>
<p>One weight, loss $(w-3)^2+\lambda w^2$. Find the optimum for $\lambda=0$ and $\lambda=1$.</p>
<p>Derivative $2(w-3)+2\lambda w=0$ gives $w=\frac3{1+\lambda}$: 3 with no penalty, 1.5 with $\lambda=1$. The penalty pulls the weight halfway to zero.</p></div>
<div class="ex"><b>Example 3: L1 sets weights to zero</b>
<p>Loss $(w-0.3)^2+\lambda|w|$ with $\lambda=1$. Optimum?</p>
<p>For $w&gt;0$: $2(w-0.3)+1=0$ gives $w=-0.2$, not positive, so no solution there; similarly none for $w&lt;0$. The minimum is at the kink, $w=0$. The data's pull (at most 0.6 at $w=0$) is weaker than the penalty's constant push of 1. An L2 penalty would only shrink $w$ to $\frac{0.3}{1+\lambda}=0.15$.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Leaving dropout on at test time</b> (forgetting <code>model.eval()</code>): predictions become random and worse.</li>
<li><b>Augmentations that change the label,</b> such as flipping text or medical images with meaningful left and right.</li>
<li><b>Choosing $\lambda$ on the test set.</b> It is a hyperparameter: choose it on validation data.</li>
<li><b>Assuming more parameters always means more overfitting.</b> With modern training, larger models often generalise better.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What do bias and variance each measure, and which does regularisation reduce?</li>
<li>Why does L1 produce exact zeros while L2 does not?</li>
<li>How does dropout act like an ensemble?</li>
<li>Why does early stopping regularise?</li>
<li>What is double descent, and what explains the second descent?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Training accuracy 99%, validation 70%. Diagnosis and three fixes?</p><details><summary>Show solution</summary><p>Overfitting. More data or augmentation; stronger regularisation (weight decay, dropout); a smaller model or early stopping.</p></details></div>
<div class="prob"><p>Training and validation both 60%, far below what is achievable. Diagnosis?</p><details><summary>Show solution</summary><p>Underfitting: increase capacity, train longer, improve features, reduce regularisation, check for bugs.</p></details></div>
<div class="prob"><p>Why does horizontal flipping help a cat classifier but would be wrong for reading text?</p><details><summary>Show solution</summary><p>A mirrored cat is still a cat; mirrored text changes or destroys its meaning. Augmentations must preserve labels.</p></details></div>
<div class="prob"><p>Ridge regression with one feature: minimise $\sum(y_i-wx_i)^2+\lambda w^2$. Find $w$.</p><details><summary>Show solution</summary><p>$w=\frac{\sum x_iy_i}{\sum x_i^2+\lambda}$: the least-squares slope shrunk toward zero.</p></details></div>
<div class="prob"><p>Dropout with $p=0.5$: a unit's output is 4. What values can it take during training, and what is its average?</p><details><summary>Show solution</summary><p>0 (dropped) or $\frac4{0.5}=8$ (kept and scaled), each with probability 0.5; average 4, matching test time.</p></details></div>
<div class="prob"><p>Minimise $(w-2)^2+\lambda|w|$ for $\lambda=1$ and $\lambda=5$.</p><details><summary>Show solution</summary><p>For $w&gt;0$: $w=2-\frac\lambda2$. $\lambda=1$: $w=1.5$. $\lambda=5$: that gives $-0.5$, not positive, so $w=0$.</p></details></div>
<div class="prob"><p>Validation loss is lowest at epoch 12 and rises after. Training loss keeps falling. What do you do?</p><details><summary>Show solution</summary><p>Keep the epoch-12 weights (early stopping); consider more regularisation if you want to train longer.</p></details></div>
<div class="prob"><p>A skin-lesion classifier works well on the hospital's validation set but poorly in a clinic using phone cameras. What happened and what would you do?</p><details><summary>Show solution</summary><p>Covariate shift: different image quality and lighting. Collect or augment with phone-like images, validate on data from the target setting, and monitor after deployment.</p></details></div>
</div>
''', ['d7-11', 'd7-7'])
