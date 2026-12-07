L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-28', 'Core', r'''
<p>In the 1880s Francis Galton measured the heights of hundreds of parents and their grown children. Tall parents had tall children, but on average not quite as tall as themselves; short parents had children who were short, but less so. He called it "regression towards mediocrity", and the name stuck to the method he used: drawing the best straight line through a cloud of points. Today regression answers questions like "how much does crop yield rise per kilogram of fertiliser?", "how does drug dose affect response once age is accounted for?" and "what is the probability this tumour is malignant?". This lesson derives the best-fit line from scratch, explains what "best" means and why, and builds up to the models used across science and machine learning.</p>

<h2>Core ideas</h2>

<h3>1. The model: a line plus noise</h3>
<p>We have pairs $(x_i,y_i)$: dose and response, study hours and exam score. The simplest model says $y$ is a straight-line function of $x$ plus random scatter:</p>
$$y_i=\beta_0+\beta_1x_i+\varepsilon_i.$$
<p>$\beta_0$ is the intercept (the predicted $y$ when $x=0$), $\beta_1$ the slope (the change in $y$ per unit change in $x$), and $\varepsilon_i$ the noise: everything the line does not capture. For any proposed line, the <b>residual</b> $e_i=y_i-(\beta_0+\beta_1x_i)$ is the vertical gap between a point and the line. A good line makes the residuals small. Try placing a line by hand and watch the sum of squared residuals:</p>
<div class="viz" data-viz="regression"></div>

<h3>2. Why squared residuals?</h3>
<p>We need one number measuring total misfit. Adding raw residuals fails: positives and negatives cancel, so a terrible line can score zero. We could add absolute values, but the usual choice is the <b>sum of squared residuals</b>, $S=\sum e_i^2$, for three reasons. It is smooth, so calculus finds the minimum with a clean formula. It is the <b>maximum-likelihood</b> choice when the noise is normal: the Gaussian density contains $e^{-e_i^2/2\sigma^2}$, so maximising the probability of the data means minimising $\sum e_i^2$. And it has a geometric meaning: the fitted values are the projection of the data onto the space of possible lines, the same projection as in linear algebra. The price: squaring makes large residuals count heavily, so outliers have a strong pull.</p>

<h3>3. Deriving the least-squares line</h3>
<p>Minimise $S(\beta_0,\beta_1)=\sum(y_i-\beta_0-\beta_1x_i)^2$ by setting both partial derivatives to zero.</p>
<p>With respect to $\beta_0$: $-2\sum(y_i-\beta_0-\beta_1x_i)=0$, so $\sum y_i=n\beta_0+\beta_1\sum x_i$. Dividing by $n$:</p>
$$\bar y=\beta_0+\beta_1\bar x.$$
<p>So the best line always passes through the centre of the data, $(\bar x,\bar y)$, and the residuals sum to zero. Substitute $\beta_0=\bar y-\beta_1\bar x$, which turns the model into $y_i-\bar y=\beta_1(x_i-\bar x)+e_i$. Now differentiate with respect to $\beta_1$: $-2\sum(x_i-\bar x)\big[(y_i-\bar y)-\beta_1(x_i-\bar x)\big]=0$. Solve:</p>
$$\hat\beta_1=\frac{\sum(x_i-\bar x)(y_i-\bar y)}{\sum(x_i-\bar x)^2},\qquad\hat\beta_0=\bar y-\hat\beta_1\bar x.$$
<p>Read the slope formula: the top measures how $x$ and $y$ move together (it is $n-1$ times the sample covariance), the bottom how much $x$ varies. Dividing gives "change in $y$ per unit of $x$". In terms of the correlation $r$ and the standard deviations, $\hat\beta_1=r\frac{s_y}{s_x}$.</p>

<h3>4. Regression to the mean, explained</h3>
<p>Standardise both variables (measure each in SDs from its mean). Then the slope is just $r$. Since $|r|\le1$, someone 2 SD above average in $x$ is predicted to be only $2r$ SD above average in $y$. With $r=0.5$, that is 1 SD. Galton's tall parents had children closer to average, not because heights are shrinking toward the middle over generations, but because height is partly heritable and partly chance: an extreme parent is extreme partly through luck that is not passed on.</p>
<p>The same effect fools people constantly. Patients enrol in a trial when their symptoms are at their worst, and many improve with no treatment at all. A sports team that has its best season ever usually does worse next year. Any group selected for being extreme on a noisy measure will look less extreme when measured again. That is why trials need a control group, which regresses to the mean by the same amount.</p>

<h3>5. Multiple regression: holding other things fixed</h3>
<p>Real outcomes depend on several things. With $p$ predictors, $y_i=\beta_0+\beta_1x_{i1}+\dots+\beta_px_{ip}+\varepsilon_i$. In matrix form, $\mathbf y=X\boldsymbol\beta+\boldsymbol\varepsilon$, where each row of $X$ is one observation (with a leading 1 for the intercept) and each column one predictor. Minimising $\|\mathbf y-X\boldsymbol\beta\|^2$ in the same way gives the <b>normal equations</b> $X^TX\boldsymbol\beta=X^T\mathbf y$, so</p>
$$\hat{\boldsymbol\beta}=(X^TX)^{-1}X^T\mathbf y.$$
<p>The crucial interpretation: each coefficient $\beta_j$ is the change in $y$ per unit of $x_j$ <b>with the other predictors held fixed</b>. This is how regression "adjusts for" a confounder you have measured. If older people both take more of a drug and have higher blood pressure, a model with dose alone mixes the two effects; adding age as a predictor separates them. It cannot adjust for confounders you did not measure.</p>
<p>"Linear" means linear in the coefficients, not in $x$. You can include $x^2$ to fit a curve, $\log x$, a product $x_1x_2$ (an <b>interaction</b>: the effect of one variable depends on the other), or 0/1 <b>dummy variables</b> for categories like sex or treatment group.</p>

<h3>6. Is the model any good?</h3>
<p><b>$R^2$</b> is the fraction of the variation in $y$ explained by the model: $1-\frac{\sum e_i^2}{\sum(y_i-\bar y)^2}$. For simple regression it equals $r^2$. A high $R^2$ does not mean the model is correct or causal, and a low one can still come with an important, precisely estimated slope.</p>
<p><b>Residual plots</b> are the real check. Plot residuals against fitted values. If the model is right, they look like patternless noise. A U-shape means curvature you have not modelled; a funnel (spread growing with the fitted value) means the noise is not constant and the standard errors are unreliable.</p>
<p><b>Uncertainty in the coefficients.</b> Each $\hat\beta_j$ has a standard error, so you can test $H_0:\beta_j=0$ with $t=\frac{\hat\beta_j}{\mathrm{SE}}$ and give a confidence interval, exactly as in the previous lesson. For simple regression, $\mathrm{SE}(\hat\beta_1)=\frac{s_e}{\sqrt{\sum(x_i-\bar x)^2}}$, where $s_e$ is the residual SD: slopes are pinned down better when the noise is small and the $x$ values are spread out.</p>
<p><b>Leverage.</b> A point with an extreme $x$ value acts like a long lever on the line; if it is also off-trend, it can swing the slope by itself. Check whether conclusions survive removing it.</p>

<h3>7. Generalised linear models and regularisation</h3>
<p>For a yes/no outcome, a straight line would predict probabilities below 0 or above 1. <b>Logistic regression</b> instead models the <b>log-odds</b> as linear: $\ln\frac p{1-p}=\beta_0+\beta_1x$, so $p=\frac1{1+e^{-(\beta_0+\beta_1x)}}$, an S-shaped curve between 0 and 1. Each unit of $x$ multiplies the odds by $e^{\beta_1}$. For counts, <b>Poisson</b> or <b>negative binomial regression</b> models $\ln(\text{mean count})$ as linear; the standard RNA-sequencing tool DESeq2 is a negative binomial model of this kind. These are <b>generalised linear models</b>: a linear predictor, passed through a <b>link function</b>, with a noise distribution that suits the data. They are fitted by maximum likelihood.</p>
<p>With many predictors and limited data, least squares fits the noise as well as the signal (<b>overfitting</b>), and the model predicts new data badly. <b>Ridge regression</b> adds a penalty $\lambda\sum\beta_j^2$ to the loss, shrinking coefficients toward zero; <b>lasso</b> adds $\lambda\sum|\beta_j|$, which sets many coefficients exactly to zero and so selects features. Choose $\lambda$ by <b>cross-validation</b>: hold out part of the data, and pick the value that predicts the held-out part best. This is the bridge to machine learning.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: fitting by hand</b><p>Fit a line to $(1,1),(2,3),(3,2),(4,5)$.</p>
<p>$\bar x=2.5$, $\bar y=2.75$. Deviations in $x$: $-1.5,-0.5,0.5,1.5$; in $y$: $-1.75,0.25,-0.75,2.25$. Products: $2.625,-0.125,-0.375,3.375$, sum 5.5. $\sum(x-\bar x)^2=5$. So $\hat\beta_1=1.1$ and $\hat\beta_0=2.75-1.1\times2.5=0$. Line: $y=1.1x$. Residuals: $-0.1,0.8,-1.3,0.6$, summing to 0 as they must.</p></div>

<div class="ex"><b>Example 2: from summary statistics</b><p>Exam data: $r=0.8$, $s_x=2$ hours, $s_y=10$ marks, $\bar x=5$, $\bar y=50$. Find the line and interpret it.</p>
<p>$\hat\beta_1=0.8\times\frac{10}2=4$ marks per hour; $\hat\beta_0=50-4\times5=30$. $y=30+4x$. A student 1 SD above average in study time (7 hours) is predicted 58 marks: $0.8$ SD above average, regression to the mean in action. $R^2=0.64$: study time accounts for 64% of the variation in marks in this data, which says nothing yet about cause.</p></div>

<div class="ex"><b>Example 3: logistic regression</b><p>A model gives $\ln(\text{odds})=-3+0.5x$ for a disease, with $x$ a biomarker level. Find $P$ at $x=6$ and $x=10$, and interpret $\beta_1$.</p>
<p>At $x=6$: log-odds 0, odds 1, $P=0.5$. At $x=10$: log-odds 2, $P=\frac1{1+e^{-2}}\approx0.88$. Each unit of the biomarker multiplies the odds by $e^{0.5}\approx1.65$. Note it multiplies the odds, not the probability.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Reading coefficients causally.</b> A slope is an association, adjusted only for the variables in the model.</p>
<p><b>Extrapolating.</b> The line is supported only over the range of $x$ in the data.</p>
<p><b>Trusting $R^2$ instead of residual plots.</b> A curved pattern can have a high $R^2$ and still be the wrong model.</p>
<p><b>Adding predictors to raise $R^2$.</b> $R^2$ never falls when a predictor is added; judge with cross-validation, adjusted $R^2$ or AIC.</p>
<p><b>Mistaking regression to the mean for a real effect.</b> Without a control group, selected extremes always "improve".</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why minimise squared residuals rather than plain residuals?</li>
<li>Show that the least-squares line passes through $(\bar x,\bar y)$.</li>
<li>Explain regression to the mean using the standardised slope $r$.</li>
<li>What does "holding the other predictors fixed" mean for a coefficient in multiple regression?</li>
<li>Why is a straight line a poor model for a yes/no outcome, and what does logistic regression do instead?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>$r=0.6$, $s_x=5$, $s_y=3$, $\bar x=20$, $\bar y=10$. Find the regression line of $y$ on $x$.</p><details><summary>Show solution</summary><p>$\hat\beta_1=0.6\times\frac35=0.36$, $\hat\beta_0=10-7.2=2.8$: $y=2.8+0.36x$.</p></details></div>
<div class="prob"><p>Residuals form a U-shape against fitted values. What should you try?</p><details><summary>Show solution</summary><p>Add a quadratic term, or transform a variable (for example, take logs). The linear model is missing curvature.</p></details></div>
<div class="prob"><p>Why does adding a predictor never decrease $R^2$ on the training data, and what is the fix?</p><details><summary>Show solution</summary><p>Least squares could always set the new coefficient to 0, so the fit cannot get worse. Use adjusted $R^2$, AIC/BIC, or cross-validated prediction error.</p></details></div>
<div class="prob"><p>Fit a line to $(0,1),(1,3),(2,5)$.</p><details><summary>Show solution</summary><p>$\bar x=1$, $\bar y=3$. $\sum(x-\bar x)(y-\bar y)=2+0+2=4$, $\sum(x-\bar x)^2=2$. $\beta_1=2$, $\beta_0=1$: $y=1+2x$, a perfect fit.</p></details></div>
<div class="prob"><p>Pilots praised after an excellent landing usually do worse next time; those criticised after a bad one usually do better. Does criticism work better than praise?</p><details><summary>Show solution</summary><p>Not from this evidence. Landings vary by chance, so extreme ones are followed by more average ones whatever the feedback: regression to the mean.</p></details></div>
<div class="prob"><p>A model predicts salary from years of experience and age. Why might the coefficient of experience change a lot when age is removed?</p><details><summary>Show solution</summary><p>Age and experience are strongly correlated. With both in the model, each coefficient is the effect holding the other fixed; without age, experience absorbs part of age's effect.</p></details></div>
<div class="prob"><p>A logistic model has $\beta_1=-0.7$ for a treatment indicator. What does treatment do to the odds of the outcome?</p><details><summary>Show solution</summary><p>Multiplies them by $e^{-0.7}\approx0.50$: halves the odds.</p></details></div>
<div class="prob"><p>Why does spreading out the $x$ values in an experiment give a more precise slope?</p><details><summary>Show solution</summary><p>$\mathrm{SE}(\hat\beta_1)=\frac{s_e}{\sqrt{\sum(x_i-\bar x)^2}}$: a larger spread in $x$ makes the denominator bigger. Intuitively, the same noise tilts a long lever less than a short one.</p></details></div>
</div>
''', ['d1-27', 'd1-21'])
