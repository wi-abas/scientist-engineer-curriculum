L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-23', 'Core', r'''
<p>In 1654 a gambler asked the mathematician Blaise Pascal a puzzle. Betting that at least one six appears in four rolls of a die wins slightly more often than it loses. Betting that at least one double six appears in 24 rolls of two dice seems like the same bet scaled up: a double six is 6 times rarer, and you get 6 times as many tries. Yet the second bet loses money over time. Why? Answering that question properly founded probability theory. Today the same reasoning tells a lab how often a measurement will be off by chance, tells an engineer how reliable a redundant system is, and underlies every statistical test and every machine-learning model you will meet. This lesson builds probability from three simple rules and shows how to calculate with them, step by step.</p>

<h2>Core ideas</h2>

<h3>1. Outcomes, sample spaces and events</h3>
<p>Start with an experiment whose result you cannot predict: roll a die, flip a coin, measure how many cells divide in an hour. Each possible result is an <b>outcome</b>. The set of all outcomes is the <b>sample space</b>, written $\Omega$ (Greek capital omega). For one die, $\Omega=\{1,2,3,4,5,6\}$. An <b>event</b> is any collection of outcomes you care about, a subset of $\Omega$: "even" is $\{2,4,6\}$, "at least 5" is $\{5,6\}$. Saying an event "happened" means the actual outcome landed inside that set.</p>
<p>Because events are sets, we combine them with set language. $A\cap B$ ("A and B") is the outcomes in both; $A\cup B$ ("A or B") is the outcomes in at least one; $A^c$ ("not A", the complement) is everything in $\Omega$ outside $A$. Two events are <b>mutually exclusive</b> (disjoint) if they share no outcomes, so they cannot both happen.</p>

<h3>2. The three axioms, and why they are the right ones</h3>
<p>What should a probability $P(A)$ be? Think of it as the fraction of the time $A$ would happen if you repeated the experiment very many times. Fractions of a total obey three obvious rules, and in 1933 Andrey Kolmogorov took exactly these as the axioms (starting rules) of probability:</p>
<ol>
<li>$P(A)\ge0$ for every event. (A fraction of trials cannot be negative.)</li>
<li>$P(\Omega)=1$. (Something in the sample space always happens.)</li>
<li>If $A$ and $B$ are mutually exclusive, $P(A\cup B)=P(A)+P(B)$. (If they never overlap, the trials where "A or B" happens are simply the A-trials plus the B-trials.)</li>
</ol>
<p>Every other rule is derived from these three. Two examples show how.</p>
<p><b>The complement rule.</b> $A$ and $A^c$ are mutually exclusive and together make up $\Omega$. By axioms 3 and 2, $P(A)+P(A^c)=P(\Omega)=1$, so $P(A^c)=1-P(A)$.</p>
<p><b>Inclusion–exclusion.</b> If $A$ and $B$ can overlap, adding $P(A)+P(B)$ counts the overlap $A\cap B$ twice. Split $A\cup B$ into three disjoint pieces: "A only", "B only" and "both". Then $P(A)=P(A\text{ only})+P(A\cap B)$ and likewise for $B$, so</p>
$$P(A\cup B)=P(A)+P(B)-P(A\cap B).$$
<p>Check with a die: $A=$ even $=\{2,4,6\}$, $B=$ at least 5 $=\{5,6\}$. $P(A\cup B)=\frac36+\frac26-\frac16=\frac46$, and indeed $A\cup B=\{2,4,5,6\}$.</p>

<h3>3. Equally likely outcomes: probability as counting</h3>
<p>When there is a symmetry reason to believe every outcome is equally likely (a fair die, a well-shuffled deck), each of the $|\Omega|$ outcomes gets probability $\frac1{|\Omega|}$ (the axioms force this: they are equal and must sum to 1). An event containing $|A|$ outcomes then has</p>
$$P(A)=\frac{|A|}{|\Omega|}=\frac{\text{favourable outcomes}}{\text{all outcomes}}.$$
<p>So probability becomes counting. Two dice give $6\times6=36$ equally likely ordered pairs. A sum of 7 comes from (1,6), (2,5), (3,4), (4,3), (5,2), (6,1): six pairs, probability $\frac6{36}=\frac16$. Note that (3,4) and (4,3) are different outcomes; forgetting this was a classic early error.</p>
<p>For bigger problems we need counting formulas. Choosing $k$ items from $n$ <b>in order</b>: $n$ choices for the first, $n-1$ for the second, and so on, giving $n(n-1)\cdots(n-k+1)=\frac{n!}{(n-k)!}$. If order does not matter, each unordered group of $k$ was counted $k!$ times (once per ordering), so divide: $\binom nk=\frac{n!}{k!\,(n-k)!}$, read "$n$ choose $k$". The combinatorics lesson develops these further.</p>

<h3>4. Independence: when probabilities multiply</h3>
<p>Two events are <b>independent</b> if knowing that one happened does not change the chance of the other. Why do probabilities then multiply? Suppose $A$ happens in a fraction $P(A)$ of trials. If $B$ is unaffected by $A$, then among those trials $B$ still happens in a fraction $P(B)$. So both happen in a fraction $P(A)\times P(B)$ of all trials. This is the definition:</p>
$$A,B\text{ independent}\iff P(A\cap B)=P(A)\,P(B).$$
<p>Separate rolls of a die, separate coin flips, and genuinely separate components in a machine are reasonably independent. But independence is an assumption about the physical world, and it must be justified. In the 1999 Sally Clark case, an expert squared the chance of one cot death (about 1 in 8500) to get "1 in 73 million" for two in the same family, as if the deaths were independent. Shared genes and environment make them far from independent; the conviction was later overturned. In 2008, models that treated mortgage defaults as nearly independent badly underestimated how many could fail together.</p>
<p>Do not confuse independent with mutually exclusive. Mutually exclusive events are strongly <em>dependent</em>: if one happens, the other certainly did not.</p>

<h3>5. The complement trick for "at least one"</h3>
<p>"At least one six in four rolls" includes exactly one six, two sixes, three or four: four cases to add up. Its complement, "no sixes at all", is one simple case. Each roll avoids a six with probability $\frac56$, and the rolls are independent, so $P(\text{no six})=\left(\frac56\right)^4=0.482$ and</p>
$$P(\text{at least one six})=1-0.482=0.518.$$
<p>Now the gambler's second bet: a double six has probability $\frac1{36}$, so 24 rolls give $1-\left(\frac{35}{36}\right)^{24}=1-0.509=0.491$. Just under one half, so the bet loses. The "scale it up" intuition fails because chances of at least one success do not add: $4\times\frac16$ would suggest $\frac23$, and $24\times\frac1{36}$ would also suggest $\frac23$. Adding counts the overlapping cases (two sixes, three sixes) more than once; the complement handles them exactly.</p>

<h3>6. What probability means, and the law of large numbers</h3>
<p>Two interpretations are both used in science. <b>Frequentist:</b> a probability is the long-run fraction of repeated trials. <b>Bayesian:</b> a probability is a degree of belief, which evidence updates (the next lesson). The axioms and calculations are identical; the interpretations differ in what you are allowed to assign a probability to. A frequentist would not give a probability to "the Higgs boson exists", a Bayesian would.</p>
<p>The <b>law of large numbers</b> links the two pictures: as you repeat independent trials, the observed fraction of times $A$ happens gets closer and closer to $P(A)$. Flip a fair coin 10 times and 7 heads is common; flip it 10,000 times and the fraction of heads will almost certainly lie between 0.49 and 0.51. This is why casinos with a tiny edge always win over millions of bets, why insurance companies can price risk, and why <b>Monte Carlo simulation</b> works: to estimate a probability too hard to calculate, simulate the experiment many times on a computer and count.</p>

<h3>7. Intuition is unreliable: the birthday problem</h3>
<p>How many people must be in a room for a better-than-even chance that two share a birthday? Most people guess around 180. Use the complement. Ignoring leap years and assuming birthdays are equally likely, line the people up: the second avoids the first's birthday with probability $\frac{364}{365}$, the third avoids both with $\frac{363}{365}$, and so on. For 23 people,</p>
$$P(\text{all different})=\frac{365}{365}\cdot\frac{364}{365}\cdots\frac{343}{365}\approx0.493,$$
<p>so the chance of a shared birthday is about 0.507. The reason is that matches can happen between <em>any pair</em>, and 23 people form $\binom{23}2=253$ pairs. The same effect makes hash collisions in computing, and coincidences in large datasets, appear far sooner than expected.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: triple redundancy</b><p>A system has three independent components, each failing with probability 0.1. It works if at least two work. How reliable is it?</p>
<p>Each works with probability 0.9. All three work: $0.9^3=0.729$. Exactly two work: choose which one fails (3 ways), each with probability $0.9^2\times0.1=0.081$, total $0.243$. These cases are mutually exclusive, so add: $0.972$. Redundancy cut the failure rate from 10% to 2.8%, but only because the failures are independent. A shared power supply would break that assumption.</p></div>

<div class="ex"><b>Example 2: inclusion–exclusion with a deck</b><p>Draw one card from 52. What is the probability it is a heart or a face card (J, Q, K)?</p>
<p>Hearts: 13. Face cards: 12. Hearts that are face cards: 3. $P=\frac{13}{52}+\frac{12}{52}-\frac3{52}=\frac{22}{52}\approx0.423$. Without subtracting the overlap you would count the jack, queen and king of hearts twice.</p></div>

<div class="ex"><b>Example 3: a counting problem</b><p>A 5-card hand is dealt from a shuffled deck. What is the probability of exactly 2 aces?</p>
<p>All hands are equally likely: $\binom{52}5=2{,}598{,}960$. Favourable: choose 2 of the 4 aces, $\binom42=6$ ways, and 3 of the 48 non-aces, $\binom{48}3=17{,}296$ ways. So $P=\frac{6\times17{,}296}{2{,}598{,}960}\approx0.040$, about 1 hand in 25.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Adding probabilities that overlap.</b> $P(A\cup B)=P(A)+P(B)$ only for mutually exclusive events. Otherwise subtract $P(A\cap B)$.</p>
<p><b>Multiplying without independence.</b> $P(A\cap B)=P(A)P(B)$ is a claim about the world. Ask what could link the two events.</p>
<p><b>Confusing independent with mutually exclusive.</b> Disjoint events with non-zero probability are never independent.</p>
<p><b>Treating outcomes as equally likely when they are not.</b> The sums of two dice (2 to 12) are not equally likely; the 36 ordered pairs are.</p>
<p><b>The gambler's fallacy.</b> After five reds on a fair roulette wheel, black is not "due". Independent trials have no memory; the law of large numbers works by swamping early streaks, not by correcting them.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Derive $P(A^c)=1-P(A)$ from the three axioms.</li>
<li>Why does inclusion–exclusion subtract $P(A\cap B)$ exactly once?</li>
<li>Explain in words why independent probabilities multiply.</li>
<li>Why is "at least one" usually easier through the complement?</li>
<li>What does the law of large numbers say, and what does it <em>not</em> say about short runs?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Two dice are rolled. What is the probability the sum is 7? That it is at least 10?</p><details><summary>Show solution</summary><p>Sum 7: 6 of 36 pairs, $\frac16$. Sums 10, 11, 12: $3+2+1=6$ pairs, also $\frac16$.</p></details></div>
<div class="prob"><p>$P(A)=0.5$, $P(B)=0.4$, $P(A\cup B)=0.7$. Are $A$ and $B$ independent?</p><details><summary>Show solution</summary><p>$P(A\cap B)=0.5+0.4-0.7=0.2=0.5\times0.4$. Yes.</p></details></div>
<div class="prob"><p>A test has a 1% false-alarm rate. It is run on 200 independent healthy samples. What is the chance of at least one false alarm?</p><details><summary>Show solution</summary><p>$1-0.99^{200}\approx0.866$. This is the multiple-comparisons problem in miniature: run enough tests and some will fire by chance.</p></details></div>
<div class="prob"><p>How many people do you need for a better than 50% chance that someone shares <em>your</em> birthday?</p><details><summary>Show solution</summary><p>$1-\left(\frac{364}{365}\right)^n&gt;0.5\Rightarrow n&gt;\frac{\ln0.5}{\ln(364/365)}\approx253$. Much more than 23, because now only pairs involving you count.</p></details></div>
<div class="prob"><p>A 4-digit PIN is chosen at random (digits 0–9, repeats allowed). What is the probability it has no repeated digit?</p><details><summary>Show solution</summary><p>Ordered choices without repetition: $10\times9\times8\times7=5040$ of $10^4$ PINs, so $0.504$.</p></details></div>
<div class="prob"><p>A coin is flipped 3 times. Let $A$ = "first flip heads" and $B$ = "exactly two heads". Find $P(A)$, $P(B)$, $P(A\cap B)$. Are they independent?</p><details><summary>Show solution</summary><p>8 outcomes. $P(A)=\frac48$. $B=\{HHT,HTH,THH\}$, $P(B)=\frac38$. $A\cap B=\{HHT,HTH\}$, $\frac28$. $P(A)P(B)=\frac3{16}\ne\frac14$, so not independent.</p></details></div>
<div class="prob"><p>An aircraft has two independent engines, each failing on a flight with probability $10^{-4}$. It can fly on one. What is the probability of losing both? Why might the true risk be higher?</p><details><summary>Show solution</summary><p>$10^{-8}$ if independent. Common causes (bird strikes, contaminated fuel shared by both, the same maintenance error) make failures correlated, so the true joint risk is higher.</p></details></div>
<div class="prob"><p>Show that if $A$ and $B$ are independent, so are $A$ and $B^c$.</p><details><summary>Show solution</summary><p>$P(A\cap B^c)=P(A)-P(A\cap B)=P(A)-P(A)P(B)=P(A)(1-P(B))=P(A)P(B^c)$.</p></details></div>
</div>
''', ['d1-1'])
