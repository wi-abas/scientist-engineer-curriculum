import html as _h
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = _h.escape('''from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold, cross_val_score
pipe = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
scores = cross_val_score(pipe, X, y, groups=patient_id,
                         cv=GroupKFold(n_splits=5), scoring="roc_auc")
print(scores.mean(), scores.std())''')

add('d7-7', 'Foundation', r'''
<p>In 2020 and 2021, hundreds of research papers reported machine-learning models that detected COVID-19 from chest X-rays with near-perfect accuracy. Systematic reviews later found that almost none were fit for clinical use. Many had learned shortcuts: in some datasets the COVID images came from adult hospitals and the healthy images from a children's dataset, so the model learned "adult chest or child chest". Others had images of the same patient in both training and test sets. The models were not the problem; the <em>evaluation</em> was. A model's score is only as honest as the procedure that produced it, and this lesson is about building that procedure so it predicts how the model will actually do in use.</p>

<h2>Core ideas</h2>

<h3>1. Why training error lies</h3>
<p>The question we care about is how the model will do on data it has never seen, drawn from the situation where it will be used. Error on the training data is a biased answer: the model was fitted to make exactly those errors small, including by memorising their noise. A flexible enough model reaches zero training error on random labels. So we must estimate performance on data the model did not learn from, and, more subtly, on data that did not influence any of our choices either.</p>

<h3>2. Three sets, three jobs</h3>
<ul>
<li><b>Training set:</b> fit the parameters (weights).</li>
<li><b>Validation set:</b> make choices: which model, which hyperparameters (settings fixed before training, like tree depth or learning rate), which features, when to stop.</li>
<li><b>Test set:</b> estimate final performance, once, at the end.</li>
</ul>
<p>Why is a validation set not enough? Every choice that improves the validation score fits the model a little to that particular sample. Try 50 settings and keep the best: even if all were equally good, the best of 50 noisy scores is above its true value, a <b>selection bias</b> called the winner's curse. The test set stays honest only if nothing was ever chosen by looking at it.</p>

<h3>3. k-fold cross-validation: using data twice, fairly</h3>
<p>With 500 examples, holding out 100 for validation wastes data and gives a noisy estimate: one unlucky split can shift the score a lot. <b>k-fold cross-validation</b> fixes both. Split the data into $k$ equal parts (folds), typically 5 or 10. Train on $k-1$ folds and score on the remaining one; repeat so each fold is held out exactly once; average the $k$ scores. Every example is used for evaluation exactly once and for training $k-1$ times, and the spread of the $k$ scores shows how stable the estimate is. Leave-one-out ($k=n$) uses the most training data but is slow and gives high-variance estimates.</p>
<p>When the CV score is used to tune hyperparameters, it becomes a validation score and inherits the winner's curse. <b>Nested cross-validation</b> fixes this: an inner CV loop chooses hyperparameters using only the outer training folds, and an outer loop scores the whole procedure (including tuning) on held-out folds.</p>

<h3>4. Split the way the model will be used</h3>
<p>A random split assumes test examples are independent of training examples. Often they are not, and the split must respect the structure:</p>
<ul>
<li><b>Grouped splits.</b> Multiple samples from one patient, cell line, or experiment batch share hidden features. Keep each group entirely within one fold (GroupKFold), or the model scores well by recognising the group.</li>
<li><b>Scaffold or similarity splits.</b> Molecules with the same core structure, or proteins with similar sequences, should not straddle train and test, or you are measuring memory, not chemistry.</li>
<li><b>Time splits.</b> For forecasting or for a model to be used on future patients, train on the past and test on the future. A random split lets the model peek ahead.</li>
<li><b>Site splits.</b> For a model to be deployed at new hospitals, hold out whole hospitals.</li>
<li><b>Stratified splits</b> keep class proportions equal across folds, which matters with rare classes.</li>
</ul>

<h3>5. Data leakage: information from the answer sneaking in</h3>
<p><b>Leakage</b> is any route by which information about the test labels reaches the model during training. It produces scores that look excellent and collapse in deployment. Common routes:</p>
<ul>
<li><b>Preprocessing on all the data.</b> Fitting a scaler, an imputer, or (worst) a feature selector on the full dataset before splitting lets test labels or statistics shape the features. Selecting the 100 genes most correlated with the label on all samples, then cross-validating, gives impressive accuracy even on pure noise. Fix: put every step in a pipeline fitted only on the training folds.</li>
<li><b>Duplicates and near-duplicates</b> across splits: the same patient twice, overlapping image tiles, augmented copies.</li>
<li><b>Features that encode the outcome</b> or are only known afterwards: a "treatment given" field when predicting diagnosis; a hospital ID when one hospital sees the sickest patients.</li>
<li><b>Shortcut features</b> like the COVID example: scanner type, text markers burned into images, recording equipment.</li>
</ul>
<pre><code>''' + CODE + r'''</code></pre>
<p>The pipeline guarantees that within each fold, the scaler is fitted on that fold's training part only. <code>GroupKFold</code> keeps each patient's samples together.</p>

<h3>6. Is the difference real?</h3>
<p>Every score is an estimate with noise. A test set of 200 examples measuring 85% accuracy has a standard error of $\sqrt{0.85\times0.15/200}\approx2.5$ percentage points, so a 95% interval of roughly 80% to 90%. A rival model at 87% is not demonstrably better. Report uncertainty: the spread of CV scores, or bootstrap confidence intervals (resample the test set with replacement many times and recompute). When comparing two models, compare them on the same folds or examples (paired), which cancels much of the noise.</p>
<p>Always compare against <b>baselines</b>: predicting the majority class, a linear model, the current clinical score. Plot a <b>learning curve</b>, performance against training set size: if the validation score is still rising at full size, more data will help; if training and validation scores have converged at a poor level, the model is too simple.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: two splits, two stories</b>
<p>A dataset has 10 images per patient. A random 80/20 split gives AUC 0.97; a patient-grouped split gives 0.78. Which do you report?</p>
<p>0.78. With random splits, nearly every test patient also has images in training, so the model can match patient-specific features (anatomy, scanner settings). New patients will look like the grouped split.</p></div>
<div class="ex"><b>Example 2: leakage from feature selection on noise</b>
<p>100 samples, 10,000 random features, random labels. You pick the 20 features most correlated with the labels on all 100 samples, then run 5-fold CV. What happens?</p>
<p>Among 10,000 random features, some correlate strongly with the labels in this particular sample by chance. Those were chosen using the test folds' labels too, so CV accuracy can come out well above 50%, even though the true accuracy is exactly 50%. Doing the selection inside each training fold brings the CV estimate back to about 50%.</p></div>
<div class="ex"><b>Example 3: how big a test set?</b>
<p>You need to estimate accuracy (around 90%) to within $\pm2$ percentage points with 95% confidence. How many test examples?</p>
<p>The half-width is about $1.96\sqrt{p(1-p)/n}=0.02$. So $n=\frac{1.96^2\times0.9\times0.1}{0.02^2}\approx864$. Precise evaluation needs more data than people expect.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Tuning on the test set,</b> or reporting the best of many test runs.</li>
<li><b>Preprocessing before splitting.</b> Scale, impute and select features inside the training folds.</li>
<li><b>Random splits on grouped or time-ordered data.</b></li>
<li><b>Reporting a single number with no uncertainty,</b> or claiming a difference smaller than the noise.</li>
<li><b>No baseline.</b> 92% accuracy means little if predicting the majority class gives 90%.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the best of many validation scores biased upward?</li>
<li>How does k-fold cross-validation use every example for both training and evaluation?</li>
<li>When should you use grouped, time-based or site-based splits?</li>
<li>Why does feature selection on the full dataset make even noise look predictive?</li>
<li>How large is the uncertainty on an accuracy measured on 200 examples?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A dataset has 10 images per patient. A random split gives AUC 0.97, a patient-grouped split 0.78. Which do you believe?</p><details><summary>Show solution</summary><p>0.78: the random split leaked patient-specific features across train and test.</p></details></div>
<div class="prob"><p>Why is selecting the top 100 genes by correlation with the label on the full dataset before CV wrong?</p><details><summary>Show solution</summary><p>The selection used the test folds' labels, leaking information; even random data would look predictive. Select inside each training fold.</p></details></div>
<div class="prob"><p>You tried 50 hyperparameter settings and report the best 5-fold CV score. Is it unbiased?</p><details><summary>Show solution</summary><p>No, it is optimistically biased by selection; use nested CV or a separate test set.</p></details></div>
<div class="prob"><p>In 5-fold CV on 1,000 examples, how many examples does each model train on, and how many times is each example used for testing?</p><details><summary>Show solution</summary><p>800 for training; each example is tested exactly once.</p></details></div>
<div class="prob"><p>A model to forecast hospital admissions next month is evaluated with random 5-fold CV. What is wrong, and what should you do?</p><details><summary>Show solution</summary><p>Random folds let the model train on months after the ones it predicts. Use a rolling time split: train on months up to $t$, test on $t+1$.</p></details></div>
<div class="prob"><p>Accuracy 80% on 400 test examples. Approximate 95% interval?</p><details><summary>Show solution</summary><p>SE $=\sqrt{0.8\times0.2/400}=0.02$, so about 76% to 84%.</p></details></div>
<div class="prob"><p>A model predicting sepsis includes the feature "antibiotics prescribed". Its AUC is 0.98. Comment.</p><details><summary>Show solution</summary><p>Antibiotics are given because sepsis was suspected, so the feature encodes the clinicians' diagnosis and may come after the prediction time. It is leakage; remove features not available at prediction time.</p></details></div>
<div class="prob"><p>On a learning curve, training accuracy is 99% and validation 75%, and the gap shrinks as data grows. What does that suggest?</p><details><summary>Show solution</summary><p>High variance (overfitting). More data should help, as should more regularisation or a simpler model.</p></details></div>
</div>
''', ['d7-3'])
