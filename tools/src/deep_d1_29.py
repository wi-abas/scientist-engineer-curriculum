L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-29', 'Core', r'''
<p>Four cards lie on a table. Each has a letter on one side and a number on the other. You can see <b>E</b>, <b>K</b>, <b>4</b> and <b>7</b>. The rule to test is: "If a card has a vowel on one side, then it has an even number on the other." Which cards must you turn over to check whether the rule is broken? Most people say E and 4. The right answer is E and 7, and in experiments fewer than one person in ten gets it. The difficulty is not intelligence. Everyday language is vague about what "if ... then" commits you to, and this lesson makes it precise. Precise logic is what proofs are made of, what every <code>if</code> statement in a program computes, and what digital circuits are built from. Along with it come the other foundations of "discrete" mathematics, the maths of things you count rather than measure: sets, functions, relations and proof techniques.</p>

<h2>Core ideas</h2>

<h3>1. Propositions and connectives</h3>
<p>A <b>proposition</b> is a statement that is either true or false: "7 is prime", "it is raining". We combine propositions $p$ and $q$ with <b>connectives</b>: $\neg p$ (not $p$), $p\land q$ (and: true when both are), $p\lor q$ (or: true when at least one is, including both), $p\to q$ (if $p$ then $q$) and $p\leftrightarrow q$ (if and only if: true when they have the same truth value). Each is completely defined by a <b>truth table</b> that lists its value for every combination of inputs.</p>

<h3>2. What "if ... then" really promises</h3>
<p>The connective people get wrong is $p\to q$. It is false in exactly one case: $p$ true and $q$ false. Think of it as a promise: "If you finish your homework, I'll take you to the cinema." When is the promise broken? Only if you finish the homework and I don't take you. If you don't finish, I haven't broken my promise whatever I do. So $p\to q$ is true whenever $p$ is false. This is called being <em>vacuously</em> true.</p>
<p>Now the card puzzle. The rule is "vowel $\to$ even". It can only be broken by a card with a vowel <em>and</em> an odd number. <b>E</b> could hide an odd number: turn it. <b>K</b> is not a vowel, so the rule makes no claim about it. <b>4</b> is even: whatever is on the back, the "then" part is satisfied, so it can't break the rule. <b>7</b> is odd: if its back is a vowel, the rule is broken. Turn E and 7.</p>

<h3>3. Equivalent forms, and one famous non-equivalence</h3>
<p>Two statements are <b>logically equivalent</b> ($\equiv$) if they have the same truth table. Three equivalences do most of the work:</p>
<ul>
<li><b>Contrapositive:</b> $p\to q\equiv\neg q\to\neg p$. "If it's a vowel, it's even" says the same as "if it's odd, it's not a vowel". Both are false only when $p$ is true and $q$ false. That is why the 7 card mattered.</li>
<li><b>The converse is different:</b> $q\to p$ is <em>not</em> equivalent to $p\to q$. "If it rains, the ground is wet" does not mean "if the ground is wet, it rained" (a sprinkler could have done it). Treating them as the same is one of the most common reasoning errors in science and everyday life.</li>
<li><b>De Morgan's laws:</b> $\neg(p\land q)\equiv\neg p\lor\neg q$ and $\neg(p\lor q)\equiv\neg p\land\neg q$. "Not (both)" means "at least one fails"; "not (either)" means "both fail". In code, <code>not (x &gt; 0 and y &lt;= 5)</code> is the same as <code>x &lt;= 0 or y &gt; 5</code>.</li>
</ul>
<p>You can check any equivalence mechanically by writing out both truth tables: with two variables there are only four rows.</p>

<h3>4. Quantifiers: "for all" and "there exists"</h3>
<p>Many statements are about a whole collection: "every prime greater than 2 is odd". <b>Predicate logic</b> adds variables and two <b>quantifiers</b>: $\forall x$ ("for all $x$") and $\exists x$ ("there exists an $x$"). The statement above is $\forall p\,\big(\text{prime}(p)\land p&gt;2\to\text{odd}(p)\big)$.</p>
<p><b>Negating swaps them.</b> "Not every swan is white" means "some swan is not white": $\neg\forall x\,P(x)\equiv\exists x\,\neg P(x)$. And "there is no unicorn" means "everything is not a unicorn": $\neg\exists x\,P(x)\equiv\forall x\,\neg P(x)$. This is why one counterexample disproves a "for all" claim.</p>
<p><b>Order matters.</b> Over the integers, $\forall x\,\exists y\,(y&gt;x)$ says "for every number there's a bigger one": true (take $y=x+1$). But $\exists y\,\forall x\,(y&gt;x)$ says "there is one number bigger than every number": false. Same symbols, different order, opposite truth. In the first, $y$ may depend on $x$; in the second it must be chosen first, once for all.</p>

<h3>5. Sets and functions, and sizes of infinity</h3>
<p>A <b>set</b> is a collection of distinct objects. The basic operations are union $A\cup B$ (in either), intersection $A\cap B$ (in both), complement, and the Cartesian product $A\times B$ (all pairs). The <b>power set</b> of $A$ is the set of all its subsets; a set of $n$ elements has $2^n$ subsets, because each element is independently in or out.</p>
<p>A function $f:A\to B$ is <b>injective</b> (one-to-one) if different inputs give different outputs, <b>surjective</b> (onto) if every element of $B$ is hit, and <b>bijective</b> if both. A bijection pairs the elements of $A$ and $B$ perfectly, so they have the same size. That idea extends to infinite sets with surprising results. The map $n\mapsto2n$ pairs the integers with the even integers, so there are "as many" even numbers as integers. But <b>Cantor's diagonal argument</b> shows there are strictly more real numbers than integers. Suppose you could list all real numbers between 0 and 1. Build a new number by making its $n$th decimal digit different from the $n$th digit of the $n$th number on the list. It differs from every listed number in at least one place, so it isn't on the list. Every list misses some reals, so no such list exists.</p>

<h3>6. Proof techniques</h3>
<p>A proof is a chain of steps, each following from definitions, axioms or earlier results. Five patterns cover most of what you will meet.</p>
<ul>
<li><b>Direct:</b> assume $p$, derive $q$. Claim: the sum of two even numbers is even. Proof: write them as $2a$ and $2b$; their sum is $2(a+b)$, which is even.</li>
<li><b>Contrapositive:</b> to show $p\to q$, show $\neg q\to\neg p$ instead (they are equivalent). Claim: if $n^2$ is even then $n$ is even. Direct is awkward; contrapositive is easy. If $n$ is odd, $n=2k+1$, then $n^2=4k^2+4k+1$, which is odd.</li>
<li><b>Contradiction:</b> assume the statement is false and derive something impossible. Since a true statement can't lead to a contradiction, the assumption must be wrong.</li>
<li><b>Induction:</b> to prove $P(n)$ for every $n\ge1$, prove the <em>base case</em> $P(1)$ and the <em>step</em> "if $P(k)$ then $P(k+1)$". Why is this valid? Suppose $P$ failed for some $n$; take the smallest such $n$. It can't be 1 (the base case holds), so $n-1\ge1$ and $P(n-1)$ is true. But then the step gives $P(n)$, a contradiction. Think of dominoes: the first falls, and each knocks over the next. Induction is the mathematical twin of recursion and of loop invariants in programming.</li>
<li><b>Counterexample:</b> to disprove a "for all", one failing case is enough. "$n^2+n+41$ is always prime" holds for $n=0,\dots,39$ but fails at $n=40$: $40^2+40+41=41^2$.</li>
</ul>

<h3>7. Relations: grouping and ordering</h3>
<p>A <b>relation</b> on a set says which pairs are related. Two kinds matter most.</p>
<p>An <b>equivalence relation</b> is reflexive ($a\sim a$), symmetric ($a\sim b\Rightarrow b\sim a$) and transitive ($a\sim b$ and $b\sim c\Rightarrow a\sim c$). It splits the set into non-overlapping <b>classes</b> of mutually related elements. "Has the same remainder when divided by 5" splits the integers into 5 classes; "is connected by a road to" splits towns into regions.</p>
<p>A <b>partial order</b> is reflexive, antisymmetric ($a\preceq b$ and $b\preceq a\Rightarrow a=b$) and transitive. "Is a prerequisite of" is one (for distinct lessons). Unlike $\le$ on numbers, some pairs may be unrelated: neither comes before the other. Any finite partial order can be laid out in a line consistent with it, a <b>topological sort</b>, which is how build systems decide compile order and how a study path through a curriculum is planned.</p>

<h3>8. Boolean algebra: logic as circuits</h3>
<p>Write true as 1 and false as 0, and the connectives become arithmetic-like operations: AND is multiplication ($1\cdot0=0$), OR is "add, but cap at 1", NOT swaps 0 and 1. This is <b>Boolean algebra</b>, and it is exactly what logic gates in a chip compute. Simplifying a Boolean expression, with laws like De Morgan's, means building a circuit with fewer gates. Every CPU is a vast Boolean expression.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: proof by induction</b><p>Prove $1+2+\cdots+n=\frac{n(n+1)}2$ for all $n\ge1$.</p>
<p><b>Base case</b> $n=1$: the left side is 1 and the right is $\frac{1\cdot2}2=1$ ✓.</p>
<p><b>Step.</b> Assume it holds for $n=k$: $1+\cdots+k=\frac{k(k+1)}2$. Then</p>
$$1+\cdots+k+(k+1)=\frac{k(k+1)}2+(k+1)=(k+1)\left(\frac k2+1\right)=\frac{(k+1)(k+2)}2,$$
<p>which is the formula with $n=k+1$. By induction it holds for every $n\ge1$. $\blacksquare$</p></div>

<div class="ex"><b>Example 2: proof by contradiction</b><p>Prove that $\sqrt2$ is irrational.</p>
<p>Suppose instead $\sqrt2=\frac pq$ with $p,q$ whole numbers and the fraction in lowest terms (no common factor). Square: $p^2=2q^2$. So $p^2$ is even, and by the contrapositive proof in section 6, $p$ is even: $p=2m$. Substitute: $4m^2=2q^2$, so $q^2=2m^2$, so $q$ is even too. But then $p$ and $q$ share the factor 2, contradicting "lowest terms". So the assumption was false. $\blacksquare$</p></div>

<div class="ex"><b>Example 3: negating a statement precisely</b><p>Negate "Every student passed some exam."</p>
<p>In symbols: $\forall s\,\exists e\,\text{Passed}(s,e)$. Negating flips each quantifier and negates the inside: $\exists s\,\forall e\,\neg\text{Passed}(s,e)$. In words: "Some student failed every exam." Not "every student failed some exam", which is a different (and weaker) claim.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Affirming the converse.</b> From $p\to q$ and $q$, you cannot conclude $p$. A positive test result does not prove a disease if healthy people can also test positive.</p>
<p><b>Thinking "or" means "one but not both".</b> In logic and programming, $p\lor q$ is true when both are true. Exclusive or is a separate connective (XOR).</p>
<p><b>Induction without the base case</b>, or with a step that secretly fails for small $k$. Both parts are required.</p>
<p><b>Proving "for all" with examples.</b> Checking 1000 cases proves nothing about case 1001 (see $n^2+n+41$).</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Explain, with the promise analogy, why $p\to q$ is true when $p$ is false.</li>
<li>Why is the contrapositive equivalent to the original statement but the converse is not?</li>
<li>Explain why the order of $\forall$ and $\exists$ matters, with your own example.</li>
<li>Why does proving a base case and a step prove a statement for every $n$?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Write the truth table of $p\to q$ and of $\neg p\lor q$. What do you notice?</p><details><summary>Show solution</summary><p>Rows (p,q) = TT, TF, FT, FF give T, F, T, T for both. They are equivalent: "if $p$ then $q$" means "either $p$ fails or $q$ holds".</p></details></div>
<div class="prob"><p>Simplify <code>not (x &gt; 0 and y &lt;= 5)</code>.</p><details><summary>Show solution</summary><p>De Morgan: <code>not (x &gt; 0) or not (y &lt;= 5)</code>, i.e. <code>x &lt;= 0 or y &gt; 5</code>.</p></details></div>
<div class="prob"><p>Prove by induction that $2^n&gt;n$ for all $n\ge1$.</p><details><summary>Show solution</summary><p>Base: $2^1=2&gt;1$. Step: if $2^k&gt;k$ then $2^{k+1}=2\cdot2^k&gt;2k=k+k\ge k+1$ (since $k\ge1$).</p></details></div>
<div class="prob"><p>Is "$x\sim y$ if $|x-y|&lt;1$" an equivalence relation on the real numbers?</p><details><summary>Show solution</summary><p>It is reflexive and symmetric but not transitive: $0\sim0.6$ and $0.6\sim1.2$, but $|0-1.2|=1.2$, so $0\not\sim1.2$. Not an equivalence relation.</p></details></div>
<div class="prob"><p>Negate "There is a drug that cures every patient."</p><details><summary>Show solution</summary><p>$\neg\exists d\,\forall p\,\text{Cures}(d,p)\equiv\forall d\,\exists p\,\neg\text{Cures}(d,p)$: "Every drug fails to cure at least one patient."</p></details></div>
<div class="prob"><p>Prove: if $n^2$ is odd then $n$ is odd.</p><details><summary>Show solution</summary><p>Contrapositive: if $n$ is even, $n=2k$, then $n^2=4k^2=2(2k^2)$ is even. So "$n$ even $\to n^2$ even", which is equivalent to the claim.</p></details></div>
<div class="prob"><p>How many subsets does $\{a,b,c,d\}$ have? How many functions are there from a 3-element set to a 2-element set, and how many of them are injective?</p><details><summary>Show solution</summary><p>$2^4=16$ subsets. Functions: each of 3 inputs picks one of 2 outputs, $2^3=8$. None are injective: 3 inputs can't map to 2 outputs without a repeat (pigeonhole).</p></details></div>
<div class="prob"><p>Prove there are infinitely many primes.</p><details><summary>Show solution</summary><p>Suppose there were finitely many, $p_1,\dots,p_k$. Let $N=p_1p_2\cdots p_k+1$. Dividing $N$ by any $p_i$ leaves remainder 1, so no $p_i$ divides $N$. But $N&gt;1$ has some prime factor, which is then not on the list. Contradiction.</p></details></div>
</div>
''', ['d1-2'])
