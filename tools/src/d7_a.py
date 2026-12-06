import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d7-1', 'Foundation', r'''
<p>Linear and logistic regression are the two simplest learning models, and nearly everything in machine learning is a generalisation of them. A neural network's final layer is literally one of these two.</p>
<h2>Core ideas</h2>
<h3>Linear regression as learning</h3>
<p>Predict $\hat y=\mathbf w^\top\mathbf x+b$. Learn $\mathbf w,b$ by minimising mean squared error $\frac1n\sum(\hat y_i-y_i)^2$. Closed form: $\mathbf w=(X^\top X)^{-1}X^\top\mathbf y$ (see statistics and linear algebra). For big data, use gradient descent: the gradient of MSE is $\frac2nX^\top(X\mathbf w-\mathbf y)$.</p>
<h3>Logistic regression for classification</h3>
<p>For yes/no labels, pass the linear score through the sigmoid to get a probability:</p>
$$p(y=1\mid\mathbf x)=\sigma(\mathbf w^\top\mathbf x+b)=\frac{1}{1+e^{-(\mathbf w^\top\mathbf x+b)}}$$
<p>Train by minimising <b>binary cross-entropy</b> (negative log-likelihood):</p>
$$\mathcal L=-\frac1n\sum\left[y_i\log p_i+(1-y_i)\log(1-p_i)\right]$$
<p>Its gradient is beautifully simple: $\frac1nX^\top(\mathbf p-\mathbf y)$. The loss is convex, so gradient descent finds the global optimum. The decision boundary $\mathbf w^\top\mathbf x+b=0$ is a straight line (hyperplane); each coefficient is a log-odds change per unit of feature.</p>
<p>For $K$ classes, <b>softmax regression</b> outputs $K$ scores turned into probabilities with softmax, trained with categorical cross-entropy.</p>
<h3>From scratch in NumPy</h3>
''' + C('''
import numpy as np
def train_logreg(X, y, lr=0.1, epochs=2000, l2=1e-3):
    n, d = X.shape
    w, b = np.zeros(d), 0.0
    for _ in range(epochs):
        p = 1 / (1 + np.exp(-(X @ w + b)))
        w -= lr * (X.T @ (p - y) / n + l2 * w)
        b -= lr * np.mean(p - y)
    return w, b
''') + r'''
<p>Standardise features first (zero mean, unit variance) so gradient descent converges well. In practice, use <code>sklearn.linear_model.LogisticRegression</code>.</p>
<h3>Why they still matter</h3>
<p>Interpretable, fast, strong baselines (always try them before a deep network), well-calibrated probabilities, and the basis of clinical risk scores. With good features (polynomial terms, interactions, embeddings from a pretrained model), they're often hard to beat.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A logistic model gives score $z=2$. Predicted probability?</p><details><summary>Show solution</summary><p>$1/(1+e^{-2})=0.881$.</p></details></div>
<div class="prob"><p>Why is MSE a poor loss for classification probabilities?</p><details><summary>Show solution</summary><p>Combined with the sigmoid it's non-convex and its gradients vanish for confidently wrong predictions; cross-entropy penalises confident errors heavily and gives the clean gradient $p-y$.</p></details></div>
<div class="prob"><p>A coefficient for "smoker" is 0.7. Interpret it.</p><details><summary>Show solution</summary><p>Smoking multiplies the odds of the outcome by $e^{0.7}\approx2.0$, holding other features fixed.</p></details></div>
</div>
''', ['d1-28', 'd1-15'])

add('d7-2', 'Foundation', r'''
<p>Machine learning splits into families by what data you have. Supervised learning learns from labelled examples; unsupervised learning finds structure without labels. Most real projects combine them, and modern AI leans heavily on self-supervised learning, which blurs the line.</p>
<h2>Core ideas</h2>
<h3>Supervised learning</h3>
<p>Given pairs $(\mathbf x_i,y_i)$, learn $f$ with $f(\mathbf x)\approx y$ that <b>generalises</b> to new $\mathbf x$. Regression (continuous $y$: house price, binding affinity) or classification (categories: tumour type, spam). The recipe: choose a model family, a loss, an optimiser; train on a training set; tune on a validation set; report on an untouched test set.</p>
<h3>Unsupervised learning</h3>
<p>Only $\mathbf x_i$. Goals: <b>clustering</b> (group similar samples: cell types), <b>dimensionality reduction</b> (compress or visualise: PCA, UMAP), <b>density estimation</b> (model $p(\mathbf x)$: anomaly detection, generative models), and representation learning.</p>
<h3>In between and beyond</h3>
<ul><li><b>Semi-supervised:</b> few labels, many unlabelled examples.</li>
<li><b>Self-supervised:</b> create labels from the data itself (predict the next word, a masked word, a hidden image patch). This is how large language models and biological foundation models are pretrained.</li>
<li><b>Weak supervision:</b> noisy, programmatic labels.</li>
<li><b>Reinforcement learning:</b> learn from rewards for actions (its own lesson).</li>
<li><b>Active learning:</b> the model picks which examples to label next (useful when labels need costly experiments).</li></ul>
<h3>The core problem: generalisation</h3>
<p>The model sees a finite sample; we care about future data. Fitting training data is easy; doing well on unseen data from the same distribution is the goal, and doing well under distribution shift (new hospital, new cell line, new year) is harder still. Everything in ML practice (validation splits, regularisation, data augmentation, simpler models) serves generalisation.</p>
<h3>The "no free lunch" view</h3>
<p>No algorithm is best for every problem. Inductive biases (convolutions assume locality in images; linear models assume additivity) help when they match the data. Tabular data: gradient-boosted trees usually win. Images, text, sequences: deep networks.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Classify each as supervised or unsupervised: (a) grouping customers by behaviour; (b) predicting drug toxicity from labelled compounds; (c) predicting the next amino acid in a protein.</p><details><summary>Show solution</summary><p>(a) Unsupervised; (b) supervised; (c) self-supervised (labels come from the sequence itself).</p></details></div>
<div class="prob"><p>Why must the test set never be used for model choices?</p><details><summary>Show solution</summary><p>Every decision based on it leaks information, so its score becomes optimistically biased and no longer estimates performance on new data.</p></details></div>
<div class="prob"><p>You have 1 million unlabelled microscope images and 500 labelled ones. Suggest a strategy.</p><details><summary>Show solution</summary><p>Self-supervised pretraining on all images (or use a pretrained model), then fine-tune or fit a simple classifier on embeddings using the 500 labels; consider active learning for further labels.</p></details></div>
</div>
''', ['d7-1'])

add('d7-3', 'Foundation', r'''
<p>Classification predicts categories; regression predicts numbers. They share a workflow but differ in losses, output layers and metrics. Choosing the right metric is often more important than choosing the algorithm.</p>
<h2>Core ideas</h2>
<h3>Regression</h3>
<p>Losses: MSE (penalises large errors; mean-optimal), MAE (robust to outliers; median-optimal), Huber (a blend). Metrics: RMSE, MAE (in the target's units), $R^2$. Predicting skewed positive targets (expression, prices)? Model the log. For uncertainty, predict intervals (quantile regression) or full distributions.</p>
<h3>Classification</h3>
<p>Binary, multi-class (exactly one label: softmax + cross-entropy), or multi-label (several can be true: independent sigmoids). Models output scores or probabilities; a <b>threshold</b> turns them into decisions.</p>
<h3>Classification metrics</h3>
<ul><li><b>Accuracy:</b> misleading with imbalance (99% accuracy by always predicting "healthy" when 1% are ill).</li>
<li><b>Precision</b> TP/(TP+FP): of those flagged, how many are real? <b>Recall</b> (sensitivity) TP/(TP+FN): of the real ones, how many did we catch? <b>F1</b>: their harmonic mean.</li>
<li><b>ROC AUC:</b> threshold-free ranking quality; <b>PR AUC</b> is more informative for rare positives.</li>
<li><b>Confusion matrix</b> for multi-class errors; macro vs micro averaging.</li>
<li><b>Calibration:</b> do predicted 70% events happen 70% of the time? Check reliability diagrams; fix with Platt scaling or isotonic regression. Brier score and log loss reward both discrimination and calibration.</li></ul>
<h3>Class imbalance</h3>
<p>Use appropriate metrics, class weights in the loss, resampling (with care), and choose thresholds by costs. Collect more minority examples if possible.</p>
<h3>Decision thresholds and costs</h3>
<p>The optimal threshold depends on the cost of false positives versus false negatives, not on 0.5. If missing a case costs 10× a false alarm, flag when $p&gt;1/11$.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>100 positives, 9900 negatives. A model flags 150, of which 80 are true positives. Precision and recall?</p><details><summary>Show solution</summary><p>Precision 80/150 = 53%; recall 80/100 = 80%.</p></details></div>
<div class="prob"><p>Predicting a count of reads that ranges from 0 to 100,000. What transformation and loss might you use?</p><details><summary>Show solution</summary><p>Model log(1+count) with MSE, or use a Poisson/negative binomial loss directly on counts.</p></details></div>
<div class="prob"><p>A false negative costs 50, a false positive 5. Threshold on calibrated probability?</p><details><summary>Show solution</summary><p>Flag if $50p&gt;5(1-p)$, i.e. $p&gt;5/55\approx0.09$.</p></details></div>
</div>
''', ['d7-2', 'd5-23'])

add('d7-4', 'Core', r'''
<p>Clustering groups similar data points; dimensionality reduction compresses many features into a few. Both are essential for exploring high-dimensional data like single-cell transcriptomes, images or embeddings, and for visualising what a model has learned.</p>
<h2>Core ideas</h2>
<h3>k-means</h3>
<p>Choose $k$ centres; alternate between assigning points to the nearest centre and moving each centre to its points' mean. Minimises within-cluster squared distances. Fast but assumes roughly spherical, similar-sized clusters, needs $k$, and depends on initialisation (k-means++ helps).</p>
<div class="viz" data-viz="kmeans"></div>
<h3>Other clustering methods</h3>
<ul><li><b>Hierarchical:</b> builds a tree (dendrogram) by merging; cut at any level; linkage choice matters (Ward, average, complete).</li>
<li><b>DBSCAN / HDBSCAN:</b> density-based; finds arbitrary shapes and labels noise; no $k$ needed.</li>
<li><b>Gaussian mixture models:</b> soft, probabilistic clusters with elliptical shapes; fit by expectation–maximisation.</li>
<li><b>Graph-based (Leiden, Louvain):</b> build a k-nearest-neighbour graph and find communities; the standard for single-cell data.</li></ul>
<p>Choosing $k$: elbow plots, silhouette scores, stability under resampling, and above all domain sense. Clusters are hypotheses, not facts.</p>
<h3>Dimensionality reduction</h3>
<ul><li><b>PCA:</b> linear projection onto directions of maximum variance (via SVD). Fast, deterministic, interpretable loadings; first step before most other methods.</li>
<li><b>t-SNE and UMAP:</b> nonlinear embeddings preserving local neighbourhoods for 2D visualisation. Beautiful but treacherous: cluster sizes, distances between clusters and apparent gaps aren't reliably meaningful; results depend on parameters (perplexity, n_neighbors).</li>
<li><b>Autoencoders:</b> neural networks that compress and reconstruct; nonlinear PCA. Variational autoencoders (scVI) model counts probabilistically.</li>
<li>Also: NMF (parts-based, non-negative), ICA, multidimensional scaling.</li></ul>
<h3>The curse of dimensionality</h3>
<p>In high dimensions, volume concentrates at edges, distances become similar, and data are sparse. Reduce dimensions or use models with strong inductive biases.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Two clusters look far apart on a UMAP. Can you conclude they're very different?</p><details><summary>Show solution</summary><p>Not reliably: UMAP preserves local neighbourhoods, not global distances. Check in PCA space or with direct measures.</p></details></div>
<div class="prob"><p>Why does k-means fail on two concentric rings?</p><details><summary>Show solution</summary><p>It assigns by distance to centroids, producing convex (Voronoi) regions; rings aren't separable that way. Use DBSCAN or spectral clustering.</p></details></div>
<div class="prob"><p>The first 10 PCs explain 85% of variance in 20,000-gene data. What does that suggest?</p><details><summary>Show solution</summary><p>The data lie close to a low-dimensional subspace: most variation is driven by a few coordinated programmes.</p></details></div>
</div>
''', ['d7-2', 'd1-22'])

add('d7-5', 'Core', r'''
<p>Decision trees split data with simple yes/no questions. Alone they overfit, but combined into ensembles (random forests, gradient boosting) they're the strongest general-purpose method for tabular data: lab values, clinical records, sensor features, molecular descriptors.</p>
<h2>Core ideas</h2>
<h3>Decision trees</h3>
<p>At each node, choose the feature and threshold that best separates the targets: maximum reduction in impurity (Gini or entropy for classification, variance for regression). Recurse until leaves are pure or a stopping rule (max depth, min samples). Interpretable as rules, handle mixed feature types and nonlinear interactions, need no scaling. But deep trees memorise noise (high variance), and small data changes produce very different trees.</p>
<h3>Bagging and random forests</h3>
<p>Train many deep trees on bootstrap samples of the data, and at each split consider only a random subset of features. Average their predictions. Averaging many decorrelated high-variance models reduces variance dramatically. Out-of-bag samples give a free validation estimate. Random forests are robust and need little tuning.</p>
<h3>Boosting</h3>
<p>Build trees sequentially, each one fitting the errors (gradients of the loss) of the ensemble so far, with a small learning rate:</p>
$$F_m(\mathbf x)=F_{m-1}(\mathbf x)+\eta\,h_m(\mathbf x)$$
<p>Gradient boosting machines (XGBoost, LightGBM, CatBoost) dominate tabular benchmarks and competitions. Key hyperparameters: number of trees, learning rate, tree depth, subsampling, regularisation; use early stopping on a validation set.</p>
''' + C('''
from sklearn.model_selection import train_test_split
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score
Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, stratify=y, random_state=0)
model = HistGradientBoostingClassifier(learning_rate=0.05, max_iter=500,
                                       early_stopping=True, random_state=0)
model.fit(Xtr, ytr)
print(roc_auc_score(yte, model.predict_proba(Xte)[:, 1]))
''') + r'''
<h3>Interpreting ensembles</h3>
<p>Impurity-based feature importance is biased toward high-cardinality features; prefer permutation importance or SHAP values (see interpretability). Partial dependence plots show average effects.</p>
<h3>Bias–variance view</h3>
<p>Bagging mainly reduces variance (works with deep, low-bias trees); boosting mainly reduces bias (works with shallow trees). Stacking combines different model types.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A node has 8 positives and 2 negatives. Gini impurity $1-\sum p_k^2$?</p><details><summary>Show solution</summary><p>$1-(0.64+0.04)=0.32$.</p></details></div>
<div class="prob"><p>Why do random forests subsample features at each split?</p><details><summary>Show solution</summary><p>To decorrelate trees: otherwise strong features dominate every tree, and averaging correlated trees reduces variance less.</p></details></div>
<div class="prob"><p>Boosting validation loss starts rising after 300 trees. What to do?</p><details><summary>Show solution</summary><p>Stop at ~300 (early stopping), or lower the learning rate and add regularisation.</p></details></div>
</div>
''', ['d7-3'])

add('d7-6', 'Core', r'''
<p>Support vector machines (SVMs) find the boundary that separates classes with the widest possible margin, and through the kernel trick they draw curved boundaries using only dot products. They were the dominant method before deep learning and remain useful for small, high-dimensional datasets.</p>
<h2>Core ideas</h2>
<h3>Maximum margin</h3>
<p>For separable data with labels $y_i\in\{-1,+1\}$, many hyperplanes $\mathbf w^\top\mathbf x+b=0$ separate the classes. Choose the one whose closest points (the <b>support vectors</b>) are farthest away. The margin is $2/\|\mathbf w\|$, so:</p>
$$\min_{\mathbf w,b}\tfrac12\|\mathbf w\|^2\quad\text{s.t. }y_i(\mathbf w^\top\mathbf x_i+b)\ge1.$$
<p>A convex quadratic program with a unique solution. Only support vectors determine the boundary.</p>
<h3>Soft margin</h3>
<p>Real data overlap, so allow violations with slack, penalised by $C$:</p>
$$\min\tfrac12\|\mathbf w\|^2+C\sum_i\max(0,1-y_i(\mathbf w^\top\mathbf x_i+b))$$
<p>The second term is the <b>hinge loss</b>. Large $C$: fit training data tightly (low bias, high variance); small $C$: wider margin, more regularised.</p>
<h3>The kernel trick</h3>
<p>The dual formulation depends on data only through dot products $\mathbf x_i^\top\mathbf x_j$. Replace them with a kernel $k(\mathbf x_i,\mathbf x_j)$ equal to a dot product in some (possibly infinite-dimensional) feature space, without ever computing that space. Common kernels: polynomial $(\mathbf x^\top\mathbf z+c)^d$; RBF/Gaussian $\exp(-\gamma\|\mathbf x-\mathbf z\|^2)$ (smooth, flexible; $\gamma$ sets how local). String and graph kernels compare sequences and molecules.</p>
<h3>In practice</h3>
<p>Scale features. Tune $C$ and $\gamma$ by cross-validated grid search. Training scales roughly $O(n^2)$–$O(n^3)$, so SVMs suit up to ~$10^5$ samples. Outputs are scores, not probabilities (calibrate if needed). Variants: SVR for regression, one-class SVM for novelty detection. Kernel ideas live on in Gaussian processes and kernel ridge regression.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>If you delete a training point that isn't a support vector, what happens to the SVM?</p><details><summary>Show solution</summary><p>Nothing: the solution depends only on support vectors.</p></details></div>
<div class="prob"><p>Show that $k(\mathbf x,\mathbf z)=(\mathbf x^\top\mathbf z)^2$ in 2D equals a dot product of features.</p><details><summary>Show solution</summary><p>$(x_1z_1+x_2z_2)^2=x_1^2z_1^2+2x_1x_2z_1z_2+x_2^2z_2^2=\phi(\mathbf x)^\top\phi(\mathbf z)$ with $\phi=(x_1^2,\sqrt2x_1x_2,x_2^2)$.</p></details></div>
<div class="prob"><p>An RBF SVM perfectly fits training data but does poorly on validation. Which hyperparameters to change?</p><details><summary>Show solution</summary><p>Reduce $\gamma$ (smoother boundary) and/or $C$ (more regularisation).</p></details></div>
</div>
''', ['d7-1', 'd1-35', 'd1-4'])

add('d7-7', 'Foundation', r'''
<p>A model is only as trustworthy as its evaluation. Most published ML failures trace back to evaluation mistakes: leakage, wrong splits, tuning on the test set. Cross-validation is the workhorse for honest estimates with limited data.</p>
<h2>Core ideas</h2>
<h3>Train, validation, test</h3>
<p>Train on one part, choose hyperparameters and models on validation, and report final performance once on a held-out test set. The test set should mimic deployment: if the model will be used on future patients, test on later patients; on new hospitals, test on held-out hospitals.</p>
<h3>k-fold cross-validation</h3>
<p>Split data into $k$ folds (typically 5 or 10); train on $k-1$, evaluate on the remaining one; rotate; average. Uses all data for both training and evaluation and gives a spread of scores. Variants: stratified (preserves class ratios), <b>grouped</b> (all samples from the same patient, cell line or molecule scaffold stay in one fold), time-series splits (train on past, test on future), leave-one-out.</p>
<p><b>Nested CV:</b> an inner loop tunes hyperparameters, an outer loop estimates performance. Without it, the reported CV score of the best-tuned model is optimistic.</p>
<h3>Data leakage: the silent killer</h3>
<ul><li>Preprocessing (scaling, feature selection, imputation) fitted on all data before splitting. Fix: put it inside a <code>Pipeline</code> fitted only on training folds.</li>
<li>Duplicates or near-duplicates across splits (same patient twice; similar molecules; overlapping image tiles).</li>
<li>Features that encode the label or are only known after the outcome.</li>
<li>Temporal leakage: using future information.</li></ul>
''' + C('''
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold, cross_val_score
pipe = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
scores = cross_val_score(pipe, X, y, groups=patient_id,
                         cv=GroupKFold(n_splits=5), scoring="roc_auc")
print(scores.mean(), scores.std())
''') + r'''
<h3>Comparing models properly</h3>
<p>Report uncertainty (CV spread, bootstrap confidence intervals). Compare against simple baselines (majority class, linear model). Differences smaller than the noise aren't real. Learning curves (performance vs training size) show whether more data would help.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A dataset has 10 images per patient. Random 80/20 split gives AUC 0.97; patient-grouped split gives 0.78. Which to believe?</p><details><summary>Show solution</summary><p>0.78: the random split leaked patient-specific features across train and test.</p></details></div>
<div class="prob"><p>Why is selecting the top 100 genes by correlation with the label on the full dataset before CV wrong?</p><details><summary>Show solution</summary><p>Selection used test-fold labels, leaking information; even random data would then look predictive. Do selection inside each training fold.</p></details></div>
<div class="prob"><p>You tried 50 hyperparameter settings and report the best 5-fold CV score. Is it unbiased?</p><details><summary>Show solution</summary><p>No, it's optimistically biased by selection; use nested CV or a separate test set.</p></details></div>
</div>
''', ['d7-3'])

add('d7-8', 'Core', r'''
<p>Real data are messy, and in most projects preparing them takes more time and matters more than the model. Feature engineering turns raw data into inputs a model can use; preprocessing makes them clean, consistent and leak-free.</p>
<h2>Core ideas</h2>
<h3>Understand the data first</h3>
<p>Look at distributions, missingness, outliers, duplicates, units, label quality and how the data were collected. Plot everything. Ask how the deployment data will differ.</p>
<h3>Missing values</h3>
<p>Why is it missing? Completely at random, at random given other variables, or not at random (a test wasn't ordered because the patient looked well: missingness itself is informative). Options: drop, impute (median, k-NN, iterative/model-based), and add a "was missing" indicator. Impute within training folds only.</p>
<h3>Numeric features</h3>
<p>Standardise (zero mean, unit variance) or scale to a range for distance- and gradient-based models (not needed for trees). Log-transform skewed positives. Clip or winsorise extreme outliers after checking they aren't errors. Bin when relationships are step-like.</p>
<h3>Categorical features</h3>
<p>One-hot encoding (few categories), ordinal encoding (ordered categories), target encoding (high cardinality; fit within folds to avoid leakage), learned embeddings in neural networks.</p>
<h3>Domain features</h3>
<p>Ratios and differences (BMI from height and weight; eGFR), time features (hour of day, time since last event), aggregations over groups or windows, spectral features of signals, molecular descriptors and fingerprints, k-mer counts for sequences. Good domain features often beat a fancier model.</p>
<h3>Text, images and sequences</h3>
<p>Deep learning largely automates feature extraction: use pretrained embeddings (language models, vision models, protein language models) as features for simple models.</p>
<h3>Feature selection</h3>
<p>Filter (correlation, mutual information), wrapper (recursive elimination), embedded (lasso, tree importances). Mainly for interpretability, cost and reducing overfitting with many features and few samples.</p>
<h3>Pipelines</h3>
<p>Wrap all steps (imputer, scaler, encoder, model) in one pipeline (<code>sklearn.compose.ColumnTransformer</code> + <code>Pipeline</code>) so exactly the same transformations, fitted on training data only, apply at deployment.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Lab test values are missing mostly for healthier patients. Why add a missingness indicator?</p><details><summary>Show solution</summary><p>Missingness carries information about health status; the indicator lets the model use it instead of being misled by the imputed value.</p></details></div>
<div class="prob"><p>A "city" feature has 5000 categories. How would you encode it?</p><details><summary>Show solution</summary><p>Target encoding with regularisation inside CV folds, frequency encoding, grouping rare categories, or learned embeddings.</p></details></div>
<div class="prob"><p>Why don't tree models need feature scaling?</p><details><summary>Show solution</summary><p>Splits depend on order, not scale; monotone transformations don't change which splits are possible.</p></details></div>
</div>
''', ['d7-7'])

add('d7-9', 'Foundation', r'''
<p>A neural network is a stack of simple functions (linear maps plus nonlinearities) whose parameters are learned from data. With enough units and data, such stacks can approximate almost any function, and they power modern vision, language and biology models.</p>
<h2>Core ideas</h2>
<h3>The neuron and the layer</h3>
<p>A unit computes a weighted sum of inputs plus a bias, then applies a nonlinearity: $a=\phi(\mathbf w^\top\mathbf x+b)$. A layer does this for many units at once: $\mathbf h=\phi(W\mathbf x+\mathbf b)$. A multi-layer perceptron (MLP) stacks layers:</p>
$$\mathbf h_1=\phi(W_1\mathbf x+\mathbf b_1),\quad\mathbf h_2=\phi(W_2\mathbf h_1+\mathbf b_2),\quad\hat{\mathbf y}=W_3\mathbf h_2+\mathbf b_3$$
<p>Without nonlinearities, the whole stack collapses into one linear map. With them, each layer bends and folds the space, letting the network carve complicated decision boundaries.</p>
<h3>Universal approximation and depth</h3>
<p>One hidden layer with enough units can approximate any continuous function on a bounded domain. But depth is far more efficient: deep networks build hierarchical features (edges → textures → parts → objects) with far fewer parameters.</p>
<h3>Training in one paragraph</h3>
<p>Define a loss (MSE, cross-entropy); compute it on a mini-batch; compute gradients of the loss with respect to every weight by backpropagation; update weights by gradient descent (usually Adam); repeat for many epochs. Details in the next lessons.</p>
<h3>From scratch</h3>
''' + C('''
import numpy as np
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
print("accuracy", ((forward(X)[1] > 0.5) == y).mean())
''') + r'''
<h3>Frameworks</h3>
<p>PyTorch and JAX compute gradients automatically (autodiff) and run on GPUs; you define the forward pass, they do the rest.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How many parameters in an MLP with layers 784 → 256 → 10?</p><details><summary>Show solution</summary><p>$784\times256+256+256\times10+10=203{,}530$.</p></details></div>
<div class="prob"><p>Why can't a single logistic unit solve XOR?</p><details><summary>Show solution</summary><p>Its decision boundary is a line, and XOR's classes aren't linearly separable.</p></details></div>
<div class="prob"><p>Show that two linear layers without activation equal one linear layer.</p><details><summary>Show solution</summary><p>$W_2(W_1\mathbf x+\mathbf b_1)+\mathbf b_2=(W_2W_1)\mathbf x+(W_2\mathbf b_1+\mathbf b_2)$.</p></details></div>
</div>
''', ['d7-1', 'd1-18'])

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
