L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-2', 'Foundation', r'''
<p>Here are two piles of data. The first is 10,000 chest X-rays, each tagged by a radiologist as "pneumonia" or "clear". The second is 10,000 X-rays with no tags at all. What can a computer learn from each? From the first it can learn to <em>imitate the radiologist</em>. From the second it cannot learn the word "pneumonia", but it can still discover that the images fall into groups, that some look unlike all the others, and which features vary together. These two situations, learning with answers and learning without them, are the two main families of machine learning. Most of the AI built since 2018 sits in a clever middle ground: it makes its own answers out of unlabelled data.</p>

<h2>Core ideas</h2>

<h3>1. Supervised learning: learning from examples with answers</h3>
<p>You are given pairs $(\mathbf x_i,y_i)$: inputs and the correct outputs (<b>labels</b>). The goal is a function $f$ with $f(\mathbf x)\approx y$, not just on these examples but on new ones. If $y$ is a number (house price, drug binding strength) it is <b>regression</b>; if it is a category (tumour type, spam or not) it is <b>classification</b>.</p>
<p>The working recipe is always the same: choose a model family (say, logistic regression), a loss (cross-entropy), and an optimiser (gradient descent); split the data into three parts; fit on the <b>training set</b>; make choices such as model size on the <b>validation set</b>; and report the final score once on an untouched <b>test set</b>. Why three? Every choice you make while looking at a dataset quietly tunes the model to that dataset. The test set is only honest if it never influenced anything.</p>

<h3>2. Unsupervised learning: finding structure without answers</h3>
<p>You have only the $\mathbf x_i$. There is no right answer to imitate, so the goal is to describe the data itself:</p>
<ul>
<li><b>Clustering:</b> group similar examples, such as cells into types from their gene activity (k-means, hierarchical clustering).</li>
<li><b>Dimensionality reduction:</b> describe each example with far fewer numbers while keeping most of the information (PCA, UMAP), to compress data or plot it in 2D.</li>
<li><b>Density estimation:</b> learn $p(\mathbf x)$, how likely each kind of example is. Rare-looking examples are <b>anomalies</b> (fraud, faulty sensors), and a model of $p(\mathbf x)$ you can sample from is a <b>generative model</b>.</li>
</ul>
<p>The catch: without labels there is no single score of success. Whether three clusters or five is "right" depends on what you want to use them for.</p>

<h3>3. The middle ground</h3>
<p>Labels are expensive (a radiologist's hour, a wet-lab experiment); unlabelled data is cheap. Several approaches exploit this:</p>
<ul>
<li><b>Self-supervised learning</b> invents labels from the data itself. Hide the next word of a sentence and predict it; hide a patch of an image; mask an amino acid in a protein. To predict well, the model must learn grammar, shapes or biochemistry. This is how large language models and protein models are pretrained, on billions of examples nobody labelled.</li>
<li><b>Semi-supervised learning</b> uses a few labels and many unlabelled examples, for instance by training on its own confident guesses.</li>
<li><b>Transfer learning</b> takes a model pretrained (often self-supervised) on a huge dataset and fine-tunes it, or fits a simple classifier on its internal representations, using a small labelled set.</li>
<li><b>Active learning</b> lets the model choose which examples to label next, the ones it is most unsure about, so each costly label teaches the most.</li>
<li><b>Reinforcement learning</b> learns from rewards for actions rather than correct answers (its own lesson).</li>
</ul>

<h3>4. The real goal: generalisation</h3>
<p>Fitting the training data is easy: a lookup table memorises it perfectly. The goal is to do well on <em>new</em> data from the same source. A model that memorises noise does well in training and badly on new data, which is <b>overfitting</b>. Validation splits, regularisation, data augmentation and simpler models all exist to improve generalisation.</p>
<p>Harder still is <b>distribution shift</b>: new data that differs systematically from the training data. A model trained on one hospital's scanner may fail at another's; a model trained on 2019 data may fail in 2021. The test set should resemble the use case. If the model will be used in new hospitals, hold out whole hospitals, not random patients.</p>

<h3>5. No free lunch: why we have many algorithms</h3>
<p>The "no free lunch" theorem says no learning algorithm beats all others on every possible problem. An algorithm wins when its built-in assumptions, its <b>inductive bias</b>, match the data. Convolutional networks assume nearby pixels matter together, which suits images. Linear models assume effects add up, which suits many tabular problems. In practice: for tables of measured features, gradient-boosted trees are usually strongest; for images, text, audio and sequences, deep networks.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: naming the setting</b>
<p>(a) Group customers by shopping behaviour. (b) Predict drug toxicity from compounds tested in the lab. (c) Train a model to predict the next amino acid in millions of protein sequences.</p>
<p>(a) Unsupervised (clustering). (b) Supervised (classification or regression). (c) Self-supervised: the labels are the sequences themselves.</p></div>
<div class="ex"><b>Example 2: a leaky test set</b>
<p>A team tries 50 model variants and reports the one with the best test accuracy, 91%. Why is 91% probably too optimistic?</p>
<p>Even if all 50 were equally good, random variation means the best of 50 test scores is above its true value: the test set was used to choose. The fix is to choose on a validation set and evaluate only the final model on the test set.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Tuning on the test set.</b> Any decision made by looking at test scores leaks information and inflates the result.</li>
<li><b>Splitting at the wrong level.</b> Multiple images from one patient in both training and test sets let the model recognise patients, not disease. Split by patient.</li>
<li><b>Treating clusters as truth.</b> Clustering always returns clusters, even from random noise. Check that they are stable and meaningful.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What do you need for supervised learning that you do not need for unsupervised learning?</li>
<li>Why is the test set used only once?</li>
<li>How does self-supervised learning get labels for free?</li>
<li>What is distribution shift, and how should it change how you split data?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Classify: (a) detecting unusual credit-card transactions without fraud labels; (b) predicting house prices from past sales; (c) learning image features by predicting a missing patch.</p><details><summary>Show solution</summary><p>(a) Unsupervised anomaly detection; (b) supervised regression; (c) self-supervised.</p></details></div>
<div class="prob"><p>Why must the test set never be used for model choices?</p><details><summary>Show solution</summary><p>Each choice based on it fits the model to that particular sample, so the test score becomes optimistically biased and no longer estimates performance on new data.</p></details></div>
<div class="prob"><p>You have 1 million unlabelled microscope images and 500 labelled ones. Suggest a strategy.</p><details><summary>Show solution</summary><p>Self-supervised pretraining on all images (or start from a pretrained model), then fine-tune or fit a simple classifier on its embeddings with the 500 labels. Use active learning to choose which images to label next.</p></details></div>
<div class="prob"><p>A model for detecting disease from blood tests will be deployed in new countries. How should you build the test set?</p><details><summary>Show solution</summary><p>Hold out entire countries (or sites) so the test measures performance under the shift the model will face.</p></details></div>
<div class="prob"><p>Why might gradient-boosted trees beat a neural network on a spreadsheet of 30 lab measurements?</p><details><summary>Show solution</summary><p>Trees' inductive bias (thresholds on individual features, interactions built up step by step) suits heterogeneous tabular features, and they need less data and tuning. Neural networks' advantages come from structure like images or sequences.</p></details></div>
<div class="prob"><p>k-means on a dataset gives 4 clusters. Name two checks before calling them cell types.</p><details><summary>Show solution</summary><p>Re-run on resampled data and with different starting points to see if the clusters are stable; check that they differ in known marker genes or other independent information.</p></details></div>
</div>
''', ['d7-1'])
