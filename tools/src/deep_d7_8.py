L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-8', 'Core', r'''
<p>You want to predict kidney trouble, and you have each patient's height, weight, age and blood creatinine. Give a model height and weight separately and it has to discover for itself that what matters is weight relative to height. Hand it body mass index, $\frac{\text{weight}}{\text{height}^2}$, and the pattern is one step away. Give it a lab-based estimate of kidney filtration rate, a formula doctors already trust, and it may need hardly any learning at all. In most real projects, how the data are cleaned and represented matters more than which algorithm you pick. <b>Feature engineering</b> turns raw records into inputs that make the pattern easy to find; <b>preprocessing</b> makes them clean, consistent and free of leakage.</p>

<h2>Core ideas</h2>

<h3>1. Look before you model</h3>
<p>Before any model, plot every variable and ask how the data came to be. Check distributions, ranges and units (a height of 175 next to 1.75 means mixed cm and m), duplicates, impossible values, how labels were assigned and by whom, and how the data you will meet in use will differ from this sample. Most catastrophic modelling errors are visible in a histogram.</p>

<h3>2. Missing values: first ask why</h3>
<p>What you should do depends on <em>why</em> a value is missing:</p>
<ul>
<li><b>Missing completely at random</b> (a sample tube broke): the gaps carry no information, and filling them in is safe.</li>
<li><b>Missing at random given other variables</b> (older patients skip a questionnaire, and you know their age): imputation using those variables works.</li>
<li><b>Missing not at random</b> (a lab test was not ordered because the patient looked well): the fact of missingness is itself information about the outcome.</li>
</ul>
<p>Options: drop rows (wasteful and can bias the sample), impute with the median (simple), with nearest neighbours or a model of the other features (better), and add a <b>missing-indicator</b> feature so the model can learn what "not measured" means. Impute using statistics from the training data only.</p>

<h3>3. Numeric features: scale and shape</h3>
<p>Methods based on distances or gradients (k-NN, SVMs, neural networks, regularised linear models) need features on comparable scales: <b>standardise</b> each to mean 0 and standard deviation 1, $z=\frac{x-\bar x}{s}$. Trees do not care, because their splits depend only on the order of values.</p>
<p>For skewed positive quantities (incomes, gene counts, concentrations spanning orders of magnitude), use the <b>logarithm</b>: it turns multiplicative differences into additive ones, so a doubling counts the same anywhere on the scale, and it stops a few huge values from dominating. Check extreme outliers: if they are errors, fix or remove them; if real, consider clipping (winsorising) for models sensitive to them.</p>

<h3>4. Categories: turning names into numbers</h3>
<p>A model needs numbers, but coding "red, green, blue" as 1, 2, 3 invents an order and spacing that are not there. <b>One-hot encoding</b> makes one 0/1 column per category. For truly ordered categories (mild, moderate, severe), an ordinal code 1, 2, 3 is fine. With thousands of categories (postcodes, hospital IDs), one-hot gets huge and sparse: use <b>target encoding</b> (replace each category by the average outcome for it, computed within training folds and shrunk toward the overall mean for rare categories), frequency encoding, grouping of rare levels, or learned <b>embeddings</b> in a neural network.</p>

<h3>5. Domain features: where knowledge pays</h3>
<p>The most valuable features usually come from understanding the problem: ratios and differences (BMI, waist-to-hip ratio, a change since the last visit), time features (hour of day, days since the last admission), aggregates over windows (the mean heart rate over the past 6 hours), frequency content of signals, molecular fingerprints and descriptors, k-mer counts for DNA. A good feature can make a simple model beat a complex one, and it makes the model easier to explain. For images, text and sequences, pretrained deep networks now produce strong general features: use their <b>embeddings</b> as inputs to a simple model.</p>

<h3>6. Selecting features</h3>
<p>With many features and few samples, removing irrelevant ones reduces overfitting and cost and helps interpretation. <b>Filter</b> methods rank features by a simple score (correlation, mutual information); <b>wrapper</b> methods test subsets with the model itself (recursive feature elimination); <b>embedded</b> methods select while fitting (lasso shrinks useless weights to exactly zero). Any selection that uses the labels must happen inside the training folds.</p>

<h3>7. Pipelines: one recipe, fitted once</h3>
<p>Every step that learns something from data (imputer medians, scaler means, encoder categories, selected features) must be fitted on training data and then applied unchanged to validation, test and real-world data. Wrapping all steps with the model in a single pipeline (scikit-learn's <code>ColumnTransformer</code> and <code>Pipeline</code>) makes this automatic and makes deployment use exactly the same transformations.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: standardising without leakage</b>
<p>Training ages: 30, 40, 50 (mean 40, sd 10). A test patient is 60. Standardised value?</p>
<p>$\frac{60-40}{10}=2$, using the <em>training</em> mean and sd. Recomputing with the test patient included would let test data shape the transformation.</p></div>
<div class="ex"><b>Example 2: why log helps</b>
<p>Gene counts of 10, 100, 1,000 and 10,000. On the raw scale, the last is 1,000 times the first and dominates any squared error. After $\log_{10}$: 1, 2, 3, 4, evenly spaced, so each tenfold change counts equally. Add 1 before the log, $\log(1+x)$, when zeros occur.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Fitting preprocessing on all data before splitting.</b> Fit every step on training data only.</li>
<li><b>Imputing and forgetting.</b> Without a missing indicator, the model cannot tell a real median value from a filled-in one.</li>
<li><b>Integer-coding unordered categories</b> for linear or distance-based models.</li>
<li><b>Target encoding without folds.</b> Using an example's own label to encode its category leaks the answer.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does the reason a value is missing decide how to handle it?</li>
<li>Which models need scaled features, and why don't trees?</li>
<li>When is a log transform appropriate?</li>
<li>Why must every preprocessing step be fitted only on training data?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Lab values are missing mostly for healthier patients. Why add a missingness indicator?</p><details><summary>Show solution</summary><p>Missingness carries information about health; the indicator lets the model use it rather than being misled by the imputed value.</p></details></div>
<div class="prob"><p>A "city" feature has 5,000 categories. How would you encode it?</p><details><summary>Show solution</summary><p>Target encoding with shrinkage inside CV folds, frequency encoding, grouping rare categories, or learned embeddings.</p></details></div>
<div class="prob"><p>Why don't tree models need feature scaling?</p><details><summary>Show solution</summary><p>Splits depend on the order of values, not their scale; any increasing transformation leaves the possible splits unchanged.</p></details></div>
<div class="prob"><p>You have timestamps of hospital admissions. Suggest three features.</p><details><summary>Show solution</summary><p>Hour of day, day of week, days since the previous admission (also: number of admissions in the past year).</p></details></div>
<div class="prob"><p>A category "blood group" (A, B, AB, O) is coded 1–4 for logistic regression. What is wrong?</p><details><summary>Show solution</summary><p>It forces an order and equal spacing, so the model must treat O as "more" than A. Use one-hot encoding.</p></details></div>
<div class="prob"><p>Training incomes have median 30k; a test row has a missing income. With what do you fill it?</p><details><summary>Show solution</summary><p>30k, the training median (plus a missing-indicator of 1), not a median recomputed with test data.</p></details></div>
</div>
''', ['d7-7'])
