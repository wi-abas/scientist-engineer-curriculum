import html as _h
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = _h.escape('''from sklearn.model_selection import train_test_split
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=0)
model = HistGradientBoostingClassifier(learning_rate=0.05, max_iter=500,
                                       early_stopping=True, random_state=0)
model.fit(Xtr, ytr)
print(roc_auc_score(yte, model.predict_proba(Xte)[:, 1]))''')

add('d7-5', 'Core', r'''
<p>A doctor triaging chest pain asks a chain of questions: Is the patient over 50? Is the pain spreading to the arm? Is the ECG abnormal? Each answer narrows things down until a decision is reached. A decision tree learns exactly this kind of flowchart from data. On its own a tree is clear but unreliable: change a few patients in the training data and you may get a completely different tree. Yet put hundreds of trees together in the right way and you get the most dependable method there is for tables of measurements: lab values, clinical records, sensor readings, molecular descriptors. Why can a crowd of unreliable trees be so reliable? That is the main idea of this lesson.</p>

<h2>Core ideas</h2>

<h3>1. Growing a tree: choosing the best question</h3>
<p>A tree splits the data with one yes/no question at a time, such as "age &gt; 50?". To choose the question, we need to measure how mixed a group is, called its <b>impurity</b>, and pick the split that reduces it most.</p>
<p>For classification, the usual measure is the <b>Gini impurity</b> $G=1-\sum_kp_k^2$, where $p_k$ is the fraction of class $k$ in the node. It is the chance that two examples drawn at random from the node have different classes. A pure node has $G=0$; a 50/50 node has $G=0.5$. Entropy, $-\sum p_k\log_2p_k$, works similarly. For regression, impurity is the variance of the targets in the node, and a leaf predicts their mean.</p>
<p>The algorithm is greedy: try every feature and every threshold, compute the size-weighted impurity of the two children, and keep the best. Then repeat inside each child until leaves are pure or a stopping rule (maximum depth, minimum examples per leaf) is hit. Trees handle mixed feature types, need no scaling (only the order of values matters), and capture interactions naturally: "age over 50 <em>and</em> smoker" is just two splits in a row.</p>

<h3>2. Why a single tree overfits</h3>
<p>Grow a tree deep enough and every leaf holds one training example: training error zero. But many of those splits are fitting noise. The tree is a <b>high-variance</b> model: small changes in the data change the first split, and every split below it changes too. You can limit depth or prune, but that makes the tree too simple to capture real patterns (<b>high bias</b>). The way out is not a better single tree but many trees.</p>

<h3>3. Averaging reduces variance</h3>
<p>Here is the key fact. If $B$ models each make an error with variance $\sigma^2$, and the errors are <em>independent</em>, their average has variance $\frac{\sigma^2}B$. Averaging cancels random mistakes while keeping what they agree on. If the errors are correlated with correlation $\rho$, the variance of the average is</p>
$$\rho\sigma^2+\frac{1-\rho}B\sigma^2.$$
<p>As $B$ grows, the second term vanishes but the first stays. So adding trees helps, but only lowering the correlation between them helps beyond a point.</p>

<h3>4. Bagging and random forests</h3>
<p><b>Bagging</b> (bootstrap aggregating) makes many different trees from one dataset: draw a <b>bootstrap sample</b> (n examples drawn with replacement from the n you have), grow a deep tree on it, repeat a few hundred times, and average the predictions (or take a majority vote). Each bootstrap sample leaves out about 37% of the examples, because the chance a given example is never drawn is $(1-\frac1n)^n\approx e^{-1}=0.37$. These <b>out-of-bag</b> examples give a free validation estimate for each tree.</p>
<p>Bootstrap trees are still highly correlated: if one feature is very strong, every tree splits on it first. A <b>random forest</b> lowers $\rho$ by letting each split consider only a random subset of features (often $\sqrt d$ of $d$ features for classification). Sometimes the strong feature is not on offer, so other trees discover other patterns. Random forests are robust, hard to break, and need little tuning.</p>

<h3>5. Boosting: each tree fixes the last one's mistakes</h3>
<p>Bagging grows trees independently and averages them. <b>Boosting</b> grows them in sequence. Start with a constant prediction $F_0$ (the mean). Compute the <b>residuals</b> $y_i-F_0(\mathbf x_i)$, what the model still gets wrong. Fit a small tree $h_1$ to the residuals, and add a fraction of it:</p>
$$F_m(\mathbf x)=F_{m-1}(\mathbf x)+\eta\,h_m(\mathbf x).$$
<p>Repeat hundreds of times. Each tree corrects what the ensemble so far misses. For squared error, the residual is exactly minus the gradient of the loss with respect to the prediction, $-\frac{\partial}{\partial F}\frac12(y-F)^2=y-F$. That is why it is called <b>gradient boosting</b>: it is gradient descent, but each step is a tree. For other losses (cross-entropy, ranking) fit each tree to the negative gradient of that loss.</p>
<p>The small <b>learning rate</b> $\eta$ (say 0.05) makes each tree contribute only a little, so later trees can correct earlier ones. Smaller $\eta$ needs more trees but generalises better. Boosting keeps reducing training error forever, so use <b>early stopping</b>: stop adding trees when the validation loss stops falling. XGBoost, LightGBM and CatBoost are fast, regularised implementations that win most tabular benchmarks.</p>
<pre><code>''' + CODE + r'''</code></pre>

<h3>6. Bias and variance: why the two ensembles use different trees</h3>
<p>Bagging reduces variance, so it starts with deep, low-bias, high-variance trees and averages away their noise. Boosting reduces bias, so it starts with shallow, high-bias trees (often depth 3 to 6) and adds them up until the combination is flexible enough. <b>Stacking</b> goes one step further: train a simple model to combine the predictions of different model types.</p>

<h3>7. What did the ensemble learn?</h3>
<p>Hundreds of trees are not readable. Built-in "impurity importance" counts how much each feature reduced impurity, but it is biased toward features with many distinct values (like an ID number). Prefer <b>permutation importance</b>: shuffle one feature in the validation data and measure how much performance drops. <b>SHAP values</b> split each individual prediction into contributions from each feature, and <b>partial dependence plots</b> show how the average prediction changes as one feature varies.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: choosing a split</b>
<p>A node has 10 patients: 5 ill, 5 well. Split A gives (4 ill, 1 well) and (1 ill, 4 well). Split B gives (5 ill, 3 well) and (0 ill, 2 well). Which is better by Gini?</p>
<p>Parent: $1-0.25-0.25=0.5$. A: each child $1-0.64-0.04=0.32$; weighted $0.32$. B: left $1-(\frac58)^2-(\frac38)^2=0.469$, right 0; weighted $\frac8{10}(0.469)=0.375$. A reduces impurity more (0.5 to 0.32 versus 0.375), so choose A.</p></div>
<div class="ex"><b>Example 2: the value of decorrelation</b>
<p>Each tree's error has variance 1. With 500 trees, compare correlation 0.6 and 0.2.</p>
<p>$\rho=0.6$: $0.6+\frac{0.4}{500}\approx0.60$. $\rho=0.2$: $0.2+\frac{0.8}{500}\approx0.20$. Adding trees beyond a few dozen barely helps; cutting correlation from 0.6 to 0.2 cuts the error variance by a factor of three. That is what feature subsampling buys.</p></div>
<div class="ex"><b>Example 3: two rounds of boosting</b>
<p>Targets $y=(1,3,8)$ for three examples, $\eta=0.5$, and suppose each tree fits its residuals exactly.</p>
<p>$F_0=4$ (the mean). Residuals $(-3,-1,4)$. $F_1=4+0.5(-3,-1,4)=(2.5,3.5,6)$. Residuals $(-1.5,-0.5,2)$. $F_2=(1.75,3.25,7)$. Each round halves the remaining error; in practice trees cannot fit residuals exactly, and the shrinkage stops any one tree from overreacting to noise.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Trusting impurity-based importance.</b> It favours high-cardinality features; use permutation importance or SHAP.</li>
<li><b>Boosting without early stopping.</b> Training error keeps falling while validation error rises.</li>
<li><b>Expecting trees to extrapolate.</b> A tree predicts leaf averages, so beyond the training range its predictions are flat. A model trained on temperatures up to 30°C cannot predict a trend at 40°C.</li>
<li><b>Using a deep single tree for decisions.</b> Its rules look convincing but change with small data changes.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What does the Gini impurity measure, and why is a pure node zero?</li>
<li>Why does averaging many trees reduce error, and what limits the improvement?</li>
<li>Why does a random forest subsample features at each split?</li>
<li>Why is boosting a form of gradient descent?</li>
<li>Why does bagging use deep trees and boosting shallow ones?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A node has 8 positives and 2 negatives. Gini impurity?</p><details><summary>Show solution</summary><p>$1-(0.64+0.04)=0.32$.</p></details></div>
<div class="prob"><p>Entropy (in bits) of a node with 8 positives and 2 negatives?</p><details><summary>Show solution</summary><p>$-0.8\log_20.8-0.2\log_20.2=0.258+0.464=0.72$ bits.</p></details></div>
<div class="prob"><p>Why do random forests subsample features at each split?</p><details><summary>Show solution</summary><p>To decorrelate the trees. Otherwise strong features dominate every tree, and averaging correlated trees reduces variance much less.</p></details></div>
<div class="prob"><p>With $n=1000$, about how many examples are out-of-bag for a given tree?</p><details><summary>Show solution</summary><p>$(1-\frac1{1000})^{1000}\approx0.368$, so about 368.</p></details></div>
<div class="prob"><p>Boosting validation loss starts rising after 300 trees. What do you do?</p><details><summary>Show solution</summary><p>Stop at about 300 (early stopping), or lower the learning rate and add regularisation (shallower trees, subsampling).</p></details></div>
<div class="prob"><p>A regression tree leaf contains targets 3, 5, 10. What does it predict, and what is its impurity?</p><details><summary>Show solution</summary><p>The mean, 6. Variance $\frac{9+1+16}3=8.67$.</p></details></div>
<div class="prob"><p>A random forest predicts house prices trained on houses up to 500k. What does it predict for a far larger mansion?</p><details><summary>Show solution</summary><p>Something at most around the top of the training range: trees cannot extrapolate beyond the leaf values they learned.</p></details></div>
<div class="prob"><p>For the logistic (cross-entropy) loss, what does each boosting tree fit?</p><details><summary>Show solution</summary><p>The negative gradient with respect to the score, which is $y-p$: the difference between the label and the current predicted probability.</p></details></div>
</div>
''', ['d7-3'])
