L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-24', 'Core', r'''
<p>A disease affects 1 person in 100. A test for it catches 95% of sick people and correctly clears 95% of healthy ones. You test positive. How worried should you be? Most people, including many doctors in surveys, say about 95%. The real answer is about 16%. Nothing is wrong with the test; the surprise comes from mixing up two different questions: "how likely is a positive result if you are sick?" and "how likely are you to be sick if your result is positive?". Conditional probability makes the difference precise, and Bayes' theorem converts one into the other. The same reasoning powers spam filters, GPS tracking, genome variant calling and the way scientists weigh evidence.</p>

<h2>Core ideas</h2>

<h3>1. Conditional probability: shrinking the world</h3>
<p>$P(A\mid B)$, read "the probability of $A$ given $B$", is the chance of $A$ once you know $B$ happened. Knowing $B$ rules out every outcome outside $B$, so the world shrinks to $B$. Inside that smaller world, the outcomes where $A$ also happens are $A\cap B$. So the new probability is the share of $B$ taken up by $A\cap B$:</p>
$$P(A\mid B)=\frac{P(A\cap B)}{P(B)}\qquad(P(B)&gt;0).$$
<p>Dividing by $P(B)$ rescales so that the probabilities inside the new world add up to 1 again. Check with a die: given the roll is even ($B=\{2,4,6\}$), what is the chance it is at least 5 ($A=\{5,6\}$)? $A\cap B=\{6\}$, so $P(A\mid B)=\frac{1/6}{3/6}=\frac13$. That matches counting directly: one of the three even faces.</p>
<p>Rearranging gives the <b>multiplication rule</b>, $P(A\cap B)=P(A\mid B)\,P(B)$: the chance both happen is the chance $B$ happens times the chance $A$ then happens. If $A$ and $B$ are independent, $P(A\mid B)=P(A)$ and this becomes the product rule from the previous lesson.</p>

<h3>2. Order matters: $P(A\mid B)\ne P(B\mid A)$</h3>
<p>Most professional basketball players are over 1.90 m tall, so $P(\text{tall}\mid\text{player})$ is high. But almost nobody over 1.90 m plays professional basketball, so $P(\text{player}\mid\text{tall})$ is tiny. The two conditionals have the same intersection on top but different denominators: one divides by the small number of players, the other by the large number of tall people.</p>
<p>Swapping them is called the <b>prosecutor's fallacy</b> in court: "if the defendant were innocent, there would be only a 1 in a million chance of this DNA match" is $P(\text{match}\mid\text{innocent})$. It is not the chance the defendant is innocent. In a city of 10 million people, about 10 innocent people would also match.</p>

<h3>3. The law of total probability: split into cases</h3>
<p>Often $P(A)$ is hard to find directly but easy once you know which "case" you are in. If $B_1,\dots,B_n$ are mutually exclusive and cover every possibility (a <b>partition</b>), then $A$ splits into the disjoint pieces $A\cap B_i$. Adding them and using the multiplication rule on each:</p>
$$P(A)=\sum_iP(A\mid B_i)\,P(B_i).$$
<p>For the test: a positive result happens either to a sick person or a healthy one. $P(+)=P(+\mid\text{sick})P(\text{sick})+P(+\mid\text{healthy})P(\text{healthy})=0.95\times0.01+0.05\times0.99=0.0095+0.0495=0.059$.</p>

<h3>4. Bayes' theorem: reversing the conditional</h3>
<p>Write the multiplication rule both ways round: $P(H\cap E)=P(H\mid E)P(E)=P(E\mid H)P(H)$. Divide by $P(E)$:</p>
$$P(H\mid E)=\frac{P(E\mid H)\,P(H)}{P(E)}.$$
<p>That is all Bayes' theorem is: two ways of writing the same intersection. The letters suggest how it is used, with $H$ a hypothesis and $E$ evidence. Each piece has a name:</p>
<ul>
<li>$P(H)$, the <b>prior</b>: how plausible $H$ was before the evidence.</li>
<li>$P(E\mid H)$, the <b>likelihood</b>: how strongly $H$ predicts this evidence.</li>
<li>$P(E)$, the <b>evidence</b> or normaliser: how likely the evidence is overall, from total probability.</li>
<li>$P(H\mid E)$, the <b>posterior</b>: the updated plausibility.</li>
</ul>
<p>For the test: $P(\text{sick}\mid+)=\frac{0.95\times0.01}{0.059}=0.161$. About 16%.</p>

<h3>5. Why base rates dominate: count people, not percentages</h3>
<p>The fastest way to make Bayes intuitive is to imagine 1000 people. About 10 are sick, and the test flags 9 or 10 of them. 990 are healthy, and 5% of them, about 50, are flagged by mistake. So roughly 60 people test positive, and only about 10 of them are sick: one in six. The false positives win because they come from a group 99 times bigger. Change the base rate and sensitivity with the sliders and watch the posterior move:</p>
<div class="viz" data-viz="bayes"></div>
<p>The lesson: a test's accuracy alone does not tell you what a positive result means. You also need the prior. This is why screening for rare conditions is followed by a second, more specific test; why fraud and security systems drown in false alarms; and why a surprising "significant" result for an implausible scientific hypothesis is weak evidence.</p>

<h3>6. The odds form and updating step by step</h3>
<p>Divide Bayes' theorem for $H$ by Bayes' theorem for "not $H$". The awkward $P(E)$ cancels:</p>
$$\underbrace{\frac{P(H\mid E)}{P(H^c\mid E)}}_{\text{posterior odds}}=\underbrace{\frac{P(H)}{P(H^c)}}_{\text{prior odds}}\times\underbrace{\frac{P(E\mid H)}{P(E\mid H^c)}}_{\text{likelihood ratio}}.$$
<p>Odds of $\frac pq$ mean "$p$ for every $q$ against". For the test, prior odds are $1:99$ and the likelihood ratio is $\frac{0.95}{0.05}=19$, so posterior odds are $19:99$, a probability of $\frac{19}{118}=0.161$. Same answer, easy to do in your head.</p>
<p>Evidence accumulates by multiplication. Today's posterior becomes tomorrow's prior. If a second, independent test is also positive, multiply by 19 again: odds $361:99$, probability 78%. A third positive takes it to over 98%. Each independent piece of evidence contributes its own likelihood ratio.</p>

<h3>7. Where you will meet it</h3>
<ul>
<li><b>Naive Bayes classifiers:</b> spam filters multiply the likelihood ratios of each word, assuming (naively) that words are independent given the class.</li>
<li><b>Bayesian statistics:</b> instead of one best estimate, compute a whole posterior distribution over unknown parameters.</li>
<li><b>Kalman filters</b> in GPS and robotics: at every time step, Bayes' theorem combines a prediction (prior) with a noisy sensor reading (likelihood).</li>
<li><b>Variant calling</b> in genomics: is this unusual base a real mutation, or a sequencing error? The prior is how rare mutations are.</li>
</ul>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: which factory?</b><p>Factory A makes 60% of a company's parts with a 2% defect rate; factory B makes 40% with a 5% rate. A part is defective. What is the probability it came from B?</p>
<p>Total probability: $P(D)=0.6\times0.02+0.4\times0.05=0.012+0.020=0.032$. Bayes: $P(B\mid D)=\frac{0.020}{0.032}=0.625$. B makes fewer parts but is responsible for most defects. In counts: of 1000 parts, 12 defective ones from A, 20 from B.</p></div>

<div class="ex"><b>Example 2: Monty Hall</b><p>A car is behind one of three doors. You pick door 1. The host, who knows where the car is and always opens a door with a goat, opens door 3. Should you switch to door 2?</p>
<p>Priors are $\frac13$ each. Likelihood of "host opens 3": if the car is behind 1, he chooses 2 or 3 at random, $\frac12$; behind 2, he is forced to open 3, probability 1; behind 3, 0. Posterior for door 2: $\frac{\frac13\times1}{\frac13\times\frac12+\frac13\times1+0}=\frac23$. Switch. The host's choice carries information because he is constrained.</p></div>

<div class="ex"><b>Example 3: a two-children puzzle</b><p>A family has two children and at least one is a girl. What is the probability both are girls?</p>
<p>The four equally likely orders are GG, GB, BG, BB. "At least one girl" removes BB, leaving three. Only GG has two girls, so $P=\frac13$, not $\frac12$. Conditioning shrinks the world to the cases consistent with what you know, and here the world has three cases, not two.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Swapping the conditional.</b> $P(E\mid H)$ is not $P(H\mid E)$. A test's sensitivity is not the chance a positive is real.</p>
<p><b>Ignoring the base rate.</b> Rare things stay fairly unlikely even after fairly good evidence. Always ask: out of how many?</p>
<p><b>Forgetting the normaliser.</b> $P(E)$ must include every way the evidence can arise, including false positives.</p>
<p><b>Multiplying likelihood ratios for evidence that is not independent.</b> Repeating the same test on the same sample twice does not give two independent pieces of evidence if the error comes from the sample.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does conditioning on $B$ mean dividing by $P(B)$?</li>
<li>Derive Bayes' theorem from the multiplication rule in one line.</li>
<li>In the 1000-people picture, where do the false positives come from, and why do they outnumber true positives?</li>
<li>Why does the odds form not need $P(E)$?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>30% of email is spam. "Free" appears in 40% of spam and 5% of normal email. An email contains "free". What is the probability it is spam?</p><details><summary>Show solution</summary><p>$\frac{0.3\times0.4}{0.3\times0.4+0.7\times0.05}=\frac{0.12}{0.155}\approx0.774$.</p></details></div>
<div class="prob"><p>Show that if $A$ and $B$ are independent, $P(A\mid B)=P(A)$.</p><details><summary>Show solution</summary><p>$P(A\mid B)=\frac{P(A)P(B)}{P(B)}=P(A)$.</p></details></div>
<div class="prob"><p>A disease affects 1 in 10,000. The test has 99% sensitivity and 99% specificity. What is the probability of disease after a positive result?</p><details><summary>Show solution</summary><p>$\frac{0.99\times0.0001}{0.99\times0.0001+0.01\times0.9999}\approx0.0098$. Under 1%: about 100 false positives per true one.</p></details></div>
<div class="prob"><p>In the previous problem, what is the posterior after two independent positive tests? Use odds.</p><details><summary>Show solution</summary><p>Prior odds $1:9999$, likelihood ratio 99 per test. Odds $99^2:9999=9801:9999$, probability $\approx0.495$.</p></details></div>
<div class="prob"><p>Draw two cards without replacement. What is the probability both are aces? Use the multiplication rule.</p><details><summary>Show solution</summary><p>$P(\text{1st ace})\,P(\text{2nd ace}\mid\text{1st ace})=\frac4{52}\times\frac3{51}=\frac1{221}\approx0.0045$.</p></details></div>
<div class="prob"><p>An urn is chosen at random: urn 1 has 3 red and 1 blue ball, urn 2 has 1 red and 3 blue. You draw a red ball. What is the probability it came from urn 1?</p><details><summary>Show solution</summary><p>$P(R)=\frac12\cdot\frac34+\frac12\cdot\frac14=\frac12$. $P(U_1\mid R)=\frac{3/8}{1/2}=\frac34$.</p></details></div>
<div class="prob"><p>A DNA profile occurs in 1 in a million people. A suspect from a city of 5 million matches, and there is no other evidence. Roughly what is the chance the suspect is the source?</p><details><summary>Show solution</summary><p>About 5 other people in the city would also match, so with no other evidence, roughly $\frac16$. The "1 in a million" is $P(\text{match}\mid\text{innocent})$, not $P(\text{innocent}\mid\text{match})$.</p></details></div>
<div class="prob"><p>A weather model predicts rain on 80% of the days it actually rains and on 20% of the days it stays dry. It rains on 10% of days. The model says rain. Posterior?</p><details><summary>Show solution</summary><p>Prior odds $1:9$, likelihood ratio $\frac{0.8}{0.2}=4$, posterior odds $4:9$, probability $\frac4{13}\approx0.31$.</p></details></div>
</div>
''', ['d1-23'])
