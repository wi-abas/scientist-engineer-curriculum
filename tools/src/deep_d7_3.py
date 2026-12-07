L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-3', 'Foundation', r'''
<p>A screening test for a rare disease is 99% accurate. Sounds excellent. But if 1 person in 100 has the disease, a "test" that simply says "healthy" to everyone is also 99% accurate, and catches nobody. A score is only as meaningful as the question it answers. Classification (predicting a category) and regression (predicting a number) share the same machinery of model, loss and optimiser, but they differ in what the model outputs and, most importantly, in how you judge it. Choosing the right measure of success is often more important than choosing the algorithm.</p>

<h2>Core ideas</h2>

<h3>1. Regression losses: what does "close" mean?</h3>
<p>The loss you train with decides which single number the model aims for when the outcome is uncertain. Suppose, for one set of features, the true targets vary: 1, 2, 3, 4 and 100.</p>
<ul>
<li><b>Mean squared error (MSE)</b>, $\frac1n\sum(\hat y-y)^2$, is minimised by the <b>mean</b>, here 22. Why: the derivative of $\sum(c-y_i)^2$ is $2\sum(c-y_i)$, zero when $c$ is the average. Squaring makes big errors dominate, so one outlier drags the prediction a long way.</li>
<li><b>Mean absolute error (MAE)</b>, $\frac1n\sum|\hat y-y|$, is minimised by the <b>median</b>, here 3. Moving $c$ up by a little increases the loss for every point below and decreases it for every point above, so the best $c$ has equal numbers on each side. Outliers count only by which side they are on, so MAE is <b>robust</b>.</li>
<li><b>Huber loss</b> is squared for small errors and absolute for large ones: smooth near the target, robust to outliers.</li>
</ul>
<p>Report <b>RMSE</b> ($\sqrt{\text{MSE}}$) or MAE, in the target's units, and $R^2=1-\frac{\text{MSE}}{\text{variance of }y}$, the fraction of variance explained compared with always predicting the mean. For skewed positive targets like gene expression or prices, model the <b>logarithm</b>: errors become relative ("off by 20%") rather than absolute, and the long tail stops dominating. For uncertainty, predict intervals (quantile regression) or whole distributions.</p>

<h3>2. Classification outputs</h3>
<p>Three kinds of problem need three kinds of output layer:</p>
<ul>
<li><b>Binary</b> (disease or not): one sigmoid probability.</li>
<li><b>Multi-class</b> (exactly one of several: tumour type): softmax over classes, trained with cross-entropy.</li>
<li><b>Multi-label</b> (any number can be true: which of 20 proteins does this drug bind?): one independent sigmoid per label.</li>
</ul>
<p>The model outputs scores or probabilities. A <b>threshold</b> turns a probability into a decision.</p>

<h3>3. Counting errors: the confusion matrix</h3>
<p>For a binary decision, each example lands in one of four boxes: <b>true positive</b> (TP, flagged and ill), <b>false positive</b> (FP, flagged but healthy), <b>false negative</b> (FN, missed), <b>true negative</b> (TN). Every metric is a ratio of these:</p>
<ul>
<li><b>Accuracy</b> $=\frac{TP+TN}{\text{all}}$. Dominated by the majority class when classes are imbalanced, as the opening shows.</li>
<li><b>Precision</b> $=\frac{TP}{TP+FP}$: of those flagged, what fraction are real? Matters when false alarms are costly.</li>
<li><b>Recall</b> (sensitivity) $=\frac{TP}{TP+FN}$: of the real cases, what fraction did we catch? Matters when misses are costly.</li>
<li><b>Specificity</b> $=\frac{TN}{TN+FP}$: of the healthy, what fraction were cleared?</li>
<li><b>F1</b> $=\frac{2PR}{P+R}$, the harmonic mean of precision and recall. The harmonic mean is pulled toward the smaller value, so you cannot score well by being excellent on one and terrible on the other.</li>
</ul>
<p>Raising the threshold flags fewer examples: precision usually rises and recall falls. There is no free improvement, only a trade-off.</p>

<h3>4. Threshold-free summaries: ROC and PR curves</h3>
<p>Sweep the threshold from 1 down to 0 and plot recall (true-positive rate) against the false-positive rate: that is the <b>ROC curve</b>. The area under it, <b>ROC AUC</b>, has a neat meaning: the probability that a randomly chosen positive gets a higher score than a randomly chosen negative. 0.5 is random guessing; 1 is perfect ranking.</p>
<p>With rare positives, ROC AUC can look great while most flagged cases are false alarms, because the false-positive rate is divided by the huge number of negatives. The <b>precision–recall curve</b> and its area (PR AUC, or average precision) expose this, so prefer them for rare-event problems like screening or fraud.</p>

<h3>5. Calibration: can you trust the probabilities?</h3>
<p>A model is <b>calibrated</b> if, among all cases it scores at 70%, about 70% are actually positive. Ranking (AUC) and calibration are different things: multiplying every score by 0.5 keeps the ranking but wrecks calibration. Check with a reliability diagram (predicted versus observed frequency in bins) and fix with Platt scaling or isotonic regression on validation data. The <b>Brier score</b> (MSE of the probabilities) and <b>log loss</b> reward both good ranking and good calibration. Calibration matters whenever someone acts on the probability itself, as in clinical risk.</p>

<h3>6. Choosing the threshold from costs</h3>
<p>The threshold 0.5 is not special. Suppose a missed case costs $C_{FN}$ and a false alarm costs $C_{FP}$. For an example with calibrated probability $p$, flagging it costs on average $(1-p)C_{FP}$; not flagging costs $pC_{FN}$. Flag when the second is larger:</p>
$$pC_{FN}&gt;(1-p)C_{FP}\iff p&gt;\frac{C_{FP}}{C_{FP}+C_{FN}}.$$
<p>If a miss costs 10 times a false alarm, flag when $p&gt;\frac1{11}\approx0.09$. For class imbalance in general: use metrics that respect it, weight the rare class more in the loss, resample carefully (only the training set), and, best of all, collect more examples of the rare class.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: precision and recall</b>
<p>100 patients are ill, 9,900 are well. A model flags 150, of whom 80 are ill. Compute accuracy, precision, recall and F1.</p>
<p>TP = 80, FP = 70, FN = 20, TN = 9,830. Accuracy $=\frac{9{,}910}{10{,}000}=99.1\%$, barely above the 99% of "everyone is well". Precision $\frac{80}{150}=53\%$; recall $\frac{80}{100}=80\%$; F1 $=\frac{2(0.53)(0.8)}{1.33}=0.64$.</p></div>
<div class="ex"><b>Example 2: mean versus median</b>
<p>House prices in a street, in thousands: 200, 210, 220, 230, 2,000. What does a model trained with MSE versus MAE predict for this street?</p>
<p>MSE gives the mean, 572; MAE gives the median, 220. One mansion makes the MSE prediction wrong for every other house. Modelling the log of the price is another way to tame the tail.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Reporting accuracy on imbalanced data.</b> Report precision, recall, PR AUC, or a cost-based measure instead.</li>
<li><b>Using 0.5 as the threshold by default.</b> Pick it from costs and calibrated probabilities.</li>
<li><b>Resampling before splitting.</b> Duplicating rare examples and then splitting puts copies in both train and test, inflating scores.</li>
<li><b>Using softmax for multi-label problems.</b> Softmax forces labels to compete; use independent sigmoids.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does MSE aim for the mean and MAE for the median?</li>
<li>What happens to precision and recall as the threshold rises?</li>
<li>Why can ROC AUC look good when most alarms are false?</li>
<li>Derive the cost-based threshold.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>100 positives, 9,900 negatives. A model flags 150, 80 correctly. Precision and recall?</p><details><summary>Show solution</summary><p>Precision $80/150=53\%$; recall $80/100=80\%$.</p></details></div>
<div class="prob"><p>A false negative costs 50, a false positive 5. Threshold on a calibrated probability?</p><details><summary>Show solution</summary><p>Flag if $50p&gt;5(1-p)$, i.e. $p&gt;\frac5{55}\approx0.09$.</p></details></div>
<div class="prob"><p>You predict read counts ranging from 0 to 100,000. What transformation and loss might you use?</p><details><summary>Show solution</summary><p>Model $\log(1+\text{count})$ with MSE, or use a Poisson or negative binomial loss on the counts directly.</p></details></div>
<div class="prob"><p>Precision 0.9, recall 0.1. Compute F1 and compare with the arithmetic mean.</p><details><summary>Show solution</summary><p>$F1=\frac{2(0.9)(0.1)}{1.0}=0.18$, far below the arithmetic mean 0.5: F1 punishes the weak side.</p></details></div>
<div class="prob"><p>Which output layer: (a) predicting one of 10 digits; (b) tagging a photo with any of "dog", "outdoors", "night"?</p><details><summary>Show solution</summary><p>(a) Softmax over 10 classes; (b) three independent sigmoids.</p></details></div>
<div class="prob"><p>A model predicts 0.8 for 100 cases, of which 50 turn out positive. Is it calibrated there? What would you do?</p><details><summary>Show solution</summary><p>No: it is overconfident (0.8 predicted, 0.5 observed). Recalibrate with Platt scaling or isotonic regression on a validation set.</p></details></div>
</div>
''', ['d7-2', 'd5-23'])
