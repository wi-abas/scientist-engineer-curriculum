L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-26', 'Advanced', r'''
<p>A model trained to spot pneumonia on chest X-rays scored very well in testing, until researchers noticed it was partly recognising <i>which hospital</i> an image came from, using tiny markings on the film, because one hospital had far more pneumonia cases. Accuracy alone could not reveal this. Only asking "what is the model actually using?" could. <b>Interpretability</b> is the set of methods for answering that question: which inputs drove a prediction, what information is stored inside a network, and, most ambitiously, what algorithm the weights implement. This lesson builds the main tools from their simplest form, shows why each answers a slightly different question, and explains where each can mislead.</p>

<h2>Core ideas</h2>
<p>Interpretability methods sit at three levels of depth: models that are transparent by design, explanations of which inputs mattered for a black-box model, and analysis of the internal mechanisms themselves. Each level answers a different question, and confusing them is the most common error.</p>

<h3>1. Transparent by design</h3>
<p>A linear model, a short decision tree, a rule list or a generalised additive model (a sum of one-feature curves) can be read directly. On many tabular problems they come close to complex models; when stakes are high and the gap is small, choose them and avoid explaining a black box at all.</p>

<h3>2. Permutation importance: what breaks if I scramble a feature?</h3>
<p>The simplest question about a trained model: how much does it rely on feature $j$? Shuffle that column of the test data randomly, breaking its link to the outcome while keeping its distribution, and measure how much performance drops. If accuracy falls from 0.90 to 0.70, the feature's importance is 0.20. The method works for any model. Its blind spot is <b>correlated features</b>: if two features carry the same information, shuffling either one alone barely hurts, because the model can lean on the other, so both look unimportant.</p>

<h3>3. Shapley values: fair credit for one prediction</h3>
<p>To explain a single prediction, we want to split it among the features. The difficulty is interaction: a feature's effect may depend on which others are present. Game theory supplies a principled answer. Treat features as players and the prediction as the payout. For every possible order in which features could be "switched on" (from a baseline value to their actual value), record how much the prediction changes when feature $j$ is added. The <b>Shapley value</b> $\phi_j$ is the average of those contributions over all orders. It is the unique split that satisfies a few fairness rules, most importantly that the contributions add up exactly to the prediction minus the baseline.</p>
<p>Take $f(x_1,x_2)=3x_1+2x_2+x_1x_2$ with baseline 0 and input $(1,1)$, so $f=6$. Possible coalitions: none on gives 0; only $x_1$ gives 3; only $x_2$ gives 2; both give 6. Order "$x_1$ then $x_2$": $x_1$ adds 3, $x_2$ adds 3. Order "$x_2$ then $x_1$": $x_2$ adds 2, $x_1$ adds 4. Averaging, $\phi_1=(3+4)/2=3.5$ and $\phi_2=(3+2)/2=2.5$, which sum to 6. The interaction term $x_1x_2$ (worth 1) has been split evenly. <b>SHAP</b> is the practical toolkit: exact and fast for tree ensembles, approximate (by sampling orders) for other models. Two caveats: results depend on the choice of baseline, and with correlated features, setting one to a baseline while keeping the other creates unrealistic inputs.</p>

<h3>4. Gradients and local surrogates</h3>
<p>For images and text, the gradient of the output with respect to each input pixel or token says how sensitive the prediction is to it, giving a <b>saliency map</b>. Raw gradients are noisy and measure sensitivity at one point only, so <b>integrated gradients</b> add up gradients along a path from a baseline (say a black image) to the actual input, which makes the attributions sum to the change in output, like Shapley values. <b>Grad-CAM</b> produces coarser heatmaps from a convolutional layer. <b>LIME</b> fits a simple linear model to the black box's behaviour on small perturbations of one input. A crucial <b>sanity check</b>: randomise the model's weights and recompute the explanation. If the map barely changes, it was showing image edges, not what the model learned.</p>

<h3>5. Probing versus intervening</h3>
<p>To ask what a network represents internally, train a small classifier, a <b>probe</b>, to predict some property (part of speech, a protein's secondary structure) from a layer's activations. Success shows the information is <i>present</i>. It does not show the model <i>uses</i> it: information can be present by accident. The stronger test is causal: change the activations and see whether the output changes. <b>Activation patching</b> runs the model on two inputs that differ in one respect, copies the activations of one component from one run into the other, and checks whether the output flips. If it does, that component carries the difference.</p>

<h3>6. Mechanistic interpretability: features, superposition and circuits</h3>
<p>The most ambitious aim is to reverse-engineer the algorithm a network implements. A natural guess is "one neuron, one concept", but individual neurons in language models often respond to several unrelated things. The leading explanation is <b>superposition</b>. In a space with $d$ dimensions there are only $d$ exactly perpendicular directions, but vastly more <i>nearly</i> perpendicular ones: two random directions in 1,000 dimensions have a cosine similarity of typically only about $1/\sqrt{1000}\approx0.03$. If most concepts are rarely active at the same time, a network can store many more concepts than it has neurons as nearly perpendicular directions, accepting a little interference. Concepts are then <b>directions</b> in activation space, not individual neurons.</p>
<p><b>Sparse autoencoders</b> try to recover these directions. They map an activation vector $\mathbf x$ to a much larger vector of feature strengths $\mathbf f=\text{ReLU}(W_e\mathbf x+\mathbf b)$ and reconstruct $\hat{\mathbf x}=W_d\mathbf f$, training to minimise $\|\mathbf x-\hat{\mathbf x}\|^2+\lambda\sum_i|f_i|$. The penalty forces only a few features to be active for each input, so each tends to capture one recognisable concept. Researchers have found features for specific places, for code errors, for languages and for abstract notions, and confirmed their role by <b>steering</b>: adding a feature's direction to the activations changes the model's behaviour in the corresponding way. Specific <b>circuits</b> have also been traced, such as induction heads, pairs of attention heads that let a model continue a pattern it saw earlier in the context. These methods are young and explain only part of what large models do.</p>

<h3>7. Why it matters</h3>
<p>Interpretability catches shortcut learning before deployment, supports fairness audits, can point to real biology (which sequence patterns does a genomics model rely on?), and offers a way to check whether an AI system's internal processing matches what it says.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: Shapley values with a stronger interaction</b>
<p>$f(x_1,x_2)=x_1+4x_1x_2$, baseline 0, input $(1,1)$. Compute both Shapley values.</p>
<p>Coalitions: none 0; $x_1$ alone 1; $x_2$ alone 0; both 5. Order $x_1,x_2$: contributions 1 and 4. Order $x_2,x_1$: contributions 0 and 5. $\phi_1=(1+5)/2=3$, $\phi_2=(4+0)/2=2$. Sum 5, as required. Feature 2 has no effect alone but gets credit 2, half of the interaction it enables.</p></div>

<div class="ex"><b>Example 2: two explanations that disagree</b>
<p>A loan model uses income and a highly correlated "postcode wealth" feature. Permutation importance ranks both low. Shapley values give income a large share. Which is right?</p>
<p>They answer different questions. Permutation importance measures the accuracy drop when one feature is scrambled, and the model compensates through the correlated partner. Shapley values split one prediction's output. Whether the model needs postcode requires an intervention: remove it and see what changes.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Reading attributions as causes in the world.</b> They describe what the model uses, not what causes the outcome.</li>
<li><b>Trusting a saliency method without sanity checks;</b> some maps barely depend on the model's weights.</li>
<li><b>Concluding a model uses information because a probe can decode it.</b> Use interventions.</li>
<li><b>Ignoring correlated features,</b> which split or hide credit depending on the method.</li>
<li><b>Expecting one neuron per concept;</b> superposition spreads concepts across directions.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why do correlated features fool permutation importance?</li>
<li>Compute Shapley values for a model with no interactions, $f=2x_1+5x_2$, at $(1,1)$ with baseline 0. What do you notice?</li>
<li>What is the difference between showing information is present and showing it is used?</li>
<li>Explain superposition using nearly perpendicular directions.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A skin-lesion classifier's saliency maps highlight rulers in the images. What does that suggest?</p><details><summary>Show solution</summary><p>Shortcut learning: suspicious lesions were more often photographed with a ruler for scale. The model may fail on images without rulers, and needs retraining with the shortcut removed.</p></details></div>
<div class="prob"><p>Two highly correlated features: why might permutation importance understate both?</p><details><summary>Show solution</summary><p>When one is shuffled the model can rely on the other, so performance barely drops for either.</p></details></div>
<div class="prob"><p>Compute the Shapley values of $f=2x_1+5x_2$ at $(1,1)$ with baseline 0.</p><details><summary>Show solution</summary><p>With no interaction each feature adds the same amount in any order: $\phi_1=2$, $\phi_2=5$. For additive models, Shapley values equal each term's contribution.</p></details></div>
<div class="prob"><p>Compute the Shapley values of $f=x_1x_2$ at $(2,3)$ with baseline $(0,0)$.</p><details><summary>Show solution</summary><p>Alone, each gives 0; together 6. Each order gives the second feature all 6, so $\phi_1=\phi_2=3$.</p></details></div>
<div class="prob"><p>Accuracy is 0.85. Shuffling feature A gives 0.84; shuffling B gives 0.62. Interpret.</p><details><summary>Show solution</summary><p>The model relies heavily on B (importance 0.23) and little on A (0.01), unless A has a correlated partner that substitutes for it, which should be checked.</p></details></div>
<div class="prob"><p>What is the difference between a probe finding information and that information being used?</p><details><summary>Show solution</summary><p>Decodable information may be incidental. Causal interventions, removing or altering it and seeing the output change, test whether the model uses it.</p></details></div>
<div class="prob"><p>Roughly what cosine similarity do two random directions have in 10,000 dimensions, and why does that matter for superposition?</p><details><summary>Show solution</summary><p>About $1/\sqrt{10000}=0.01$. Nearly perpendicular directions are abundant, so a network can store far more features than dimensions with little interference.</p></details></div>
</div>
''', ['d7-16', 'd7-5'])
