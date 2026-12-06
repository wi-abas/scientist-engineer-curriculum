L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-30', 'Core', r'''
<p>In a lottery you pick 6 numbers from 1 to 49. Your chance of winning is 1 in 13,983,816. Where does that oddly exact number come from? Nobody listed 14 million tickets; it comes from a few lines of reasoning about choices. That is <b>combinatorics</b>: counting without listing. Its partner is <b>graph theory</b>, the study of things and the connections between them, which began in 1736 with a puzzle about whether you could walk across each of the seven bridges of Königsberg exactly once. Together they are the language of algorithms, networks, molecules, genomes and probability. This lesson derives each counting formula from one or two simple principles, then builds the basic ideas of graphs.</p>

<h2>Core ideas</h2>

<h3>1. The product rule</h3>
<p>If a task has two stages, with $m$ ways to do the first and, for each of those, $n$ ways to do the second, there are $m\times n$ ways in total. Picture a tree: $m$ branches, each splitting into $n$. A 4-digit PIN has $10\times10\times10\times10=10^4$ possibilities. A DNA sequence of length 10 has $4^{10}\approx10^6$. A password of 8 lowercase letters has $26^8\approx2\times10^{11}$. Almost every counting formula is the product rule plus a correction for what you are over-counting.</p>

<h3>2. Arrangements: permutations</h3>
<p>How many ways can 5 people stand in a line? Five choices for the first place, then 4 left for the second, 3, 2, 1: $5\times4\times3\times2\times1=120$, written $5!$ ("5 factorial"). In general $n$ distinct items can be ordered in $n!$ ways. If only the first $k$ places are filled (a podium of 3 from 10 runners), you stop after $k$ factors:</p>
$$P(n,k)=n(n-1)\cdots(n-k+1)=\frac{n!}{(n-k)!}.\qquad P(10,3)=10\cdot9\cdot8=720.$$

<h3>3. Selections: combinations, and the lottery</h3>
<p>Now suppose order doesn't matter: choosing a committee of 3 from 10 people. $P(10,3)=720$ counts ordered lists, but each committee of 3 appears in $3!=6$ different orders (ABC, ACB, BAC, ...). So we have over-counted by exactly a factor of 6, and the number of committees is $\frac{720}6=120$. In general:</p>
$$\binom nk=\frac{P(n,k)}{k!}=\frac{n!}{k!\,(n-k)!},$$
<p>read "$n$ choose $k$". The lottery: $\binom{49}6=\frac{49\cdot48\cdot47\cdot46\cdot45\cdot44}{6\cdot5\cdot4\cdot3\cdot2\cdot1}=13{,}983{,}816$. Note $\binom nk=\binom n{n-k}$: choosing who is in is the same as choosing who is out.</p>
<p>The key question in every counting problem: <b>does order matter, and can items repeat?</b> Order matters and repetition allowed: $n^k$. Order matters, no repetition: $P(n,k)$. Order doesn't matter, no repetition: $\binom nk$.</p>

<h3>4. Dividing out repeats, and stars and bars</h3>
<p><b>Repeated letters.</b> How many distinct arrangements of BANANA? If all six letters were different there would be $6!=720$. But the three A's can be swapped among themselves ($3!$ ways) and the two N's ($2!$ ways) without changing the word, so each distinct word was counted $3!\cdot2!=12$ times: $\frac{720}{12}=60$.</p>
<p><b>Stars and bars.</b> How many ways to give 10 identical sweets to 3 children (some may get none)? Represent a distribution as 10 stars and 2 bars, the bars splitting the stars into 3 groups: <code>***|*****|**</code> means 3, 5, 2. Every distribution is one such string, and vice versa. A string has 12 positions, and we just choose which 2 are bars: $\binom{12}2=66$. In general, $n$ identical items into $k$ bins: $\binom{n+k-1}{k-1}$.</p>

<h3>5. Pascal's triangle and the binomial theorem</h3>
<p>Why does $\binom nk=\binom{n-1}{k-1}+\binom{n-1}k$? Fix one particular person, Alice, among the $n$. A committee of $k$ either includes Alice (then choose the other $k-1$ from the remaining $n-1$) or doesn't (choose all $k$ from the other $n-1$). Adding the two cases gives the identity. Each number in Pascal's triangle is the sum of the two above it, for exactly this reason.</p>
<p>Now expand $(a+b)^n=(a+b)(a+b)\cdots(a+b)$. Each term in the expansion comes from picking either $a$ or $b$ from each of the $n$ brackets. A term $a^kb^{n-k}$ arises once for each way of choosing which $k$ brackets supply the $a$: that is $\binom nk$ ways. So</p>
$$(a+b)^n=\sum_{k=0}^n\binom nk a^kb^{n-k}.$$
<p>Setting $a=b=1$ gives $\sum_k\binom nk=2^n$: the total number of subsets, counted by size.</p>

<h3>6. Inclusion–exclusion and the pigeonhole principle</h3>
<p><b>Inclusion–exclusion.</b> In a class, 18 study physics and 15 study chemistry. How many study at least one? Not 33: anyone doing both was counted twice. If 7 do both, the answer is $18+15-7=26$. In general $|A\cup B|=|A|+|B|-|A\cap B|$. For three sets, subtracting the pairwise overlaps removes the triple overlap three times after adding it three times, so you add it back once: $|A\cup B\cup C|=\sum|A|-\sum|A\cap B|+|A\cap B\cap C|$.</p>
<p><b>Pigeonhole.</b> If $n+1$ pigeons sit in $n$ holes, some hole has at least two. Obvious, yet powerful: among any 13 people, two share a birth month. In a city of a million people, at least two have exactly the same number of hairs on their head (people have fewer than 200,000 hairs).</p>

<h3>7. Combinatorial explosion</h3>
<p>Counting tells you when brute force is hopeless. A delivery route through 20 cities can be travelled in $\frac{19!}2\approx6\times10^{16}$ distinct round trips; checking a billion per second would take two years. With 30 cities, the age of the universe isn't enough. This is why algorithm design matters: clever methods avoid examining every possibility.</p>

<h3>8. Graphs</h3>
<p>A <b>graph</b> $G=(V,E)$ is a set of <b>vertices</b> (nodes) and <b>edges</b> joining pairs of them. Edges can be <b>directed</b> (one-way, like "cites" or "depends on") and <b>weighted</b> (distances, costs). The <b>degree</b> of a vertex is the number of edges touching it. A <b>path</b> is a sequence of edges joining one vertex to another; a <b>cycle</b> is a path that returns to its start; a graph is <b>connected</b> if every vertex can reach every other. Computers store graphs as an <b>adjacency matrix</b> ($|V|\times|V|$ table of 0s and 1s, good for dense graphs) or <b>adjacency lists</b> (each vertex lists its neighbours, much better for the sparse graphs common in practice).</p>
<p><b>Handshake lemma.</b> Add up all the degrees. Each edge has two ends and contributes 1 to the degree of each, so $\sum_v\deg(v)=2|E|$. A consequence: the number of odd-degree vertices is always even (otherwise the sum would be odd).</p>

<h3>9. The bridges of Königsberg</h3>
<p>The city had four land masses joined by seven bridges. Can you walk crossing each bridge exactly once and return home? Euler turned land into vertices and bridges into edges, and reasoned: every time your walk passes <em>through</em> a vertex, it uses one edge in and one edge out. So in a closed walk using every edge once, every vertex must have <b>even degree</b>. In Königsberg all four land masses had odd degree (5, 3, 3, 3), so no such walk exists. Euler also showed the converse: a connected graph with all degrees even always has such a circuit. This was the first theorem of graph theory, and the same idea is used today to assemble genomes from short DNA reads.</p>

<h3>10. Trees</h3>
<p>A <b>tree</b> is a connected graph with no cycles. A tree with $|V|$ vertices always has exactly $|V|-1$ edges. Why: start with one vertex and no edges. Build the tree by repeatedly attaching a new vertex with one edge; you can't add an edge between two existing vertices without making a cycle (they are already connected). Each step adds one vertex and one edge, so edges stay one fewer than vertices. Family trees, file systems, evolutionary trees and the decision trees of machine learning are all trees.</p>

<h3>11. Classic graph problems</h3>
<table><tr><th>Problem</th><th>Method (and cost)</th></tr>
<tr><td>Is $B$ reachable from $A$? Connected components</td><td>Breadth- or depth-first search, $O(|V|+|E|)$</td></tr>
<tr><td>Shortest path with non-negative weights</td><td>Dijkstra's algorithm</td></tr>
<tr><td>Cheapest network connecting everything</td><td>Minimum spanning tree: Kruskal, Prim</td></tr>
<tr><td>Order tasks with dependencies</td><td>Topological sort of a directed acyclic graph (DAG)</td></tr>
<tr><td>Use every edge once</td><td>Euler circuit: exists iff connected, all degrees even</td></tr>
<tr><td>Visit every vertex once; travelling salesman</td><td>No efficient method known (NP-hard); heuristics</td></tr>
<tr><td>Colour vertices so neighbours differ (timetabling)</td><td>NP-hard in general</td></tr>
</table>
<p>Breadth-first search explores in rings: first all neighbours of the start, then all their unvisited neighbours, and so on. Because it reaches vertices in order of distance, it finds shortest paths (by number of edges) in unweighted graphs. Graphs are everywhere in science: molecules (atoms and bonds), protein-interaction and metabolic networks, brain connectomes, food webs, the internet.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a full house</b><p>How many 5-card poker hands are a full house (three of one rank and two of another)?</p>
<p>Build it in stages (product rule). Choose the rank for the three: 13 ways. Choose 3 of its 4 suits: $\binom43=4$. Choose a different rank for the pair: 12. Choose 2 of its 4 suits: $\binom42=6$. Total $13\cdot4\cdot12\cdot6=3744$. Out of $\binom{52}5=2{,}598{,}960$ hands, that is about 0.14%.</p></div>

<div class="ex"><b>Example 2: inclusion–exclusion</b><p>How many integers from 1 to 100 are divisible by 2, 3 or 5?</p>
<p>By 2: 50. By 3: 33. By 5: 20. Both 2 and 3 (i.e. by 6): 16; 2 and 5 (by 10): 10; 3 and 5 (by 15): 6. All three (by 30): 3. Total $50+33+20-16-10-6+3=74$.</p></div>

<div class="ex"><b>Example 3: counting edges</b><p>A molecule's graph has 6 carbon atoms of degree 4 and 12 hydrogens of degree 1 (count a double bond as two edges). How many bonds are there? Could a graph have exactly 5 vertices of odd degree?</p>
<p>Sum of degrees $=6\cdot4+12\cdot1=36=2|E|$, so 18 bonds. Five odd-degree vertices would make the degree sum odd, but it must equal $2|E|$, which is even. Impossible.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Using permutations when order doesn't matter</b> (or the reverse). Ask: would swapping two chosen items give a different outcome?</p>
<p><b>Forgetting to divide out repeats</b>, as in BANANA, or double-counting overlaps that inclusion–exclusion would correct.</p>
<p><b>Adding when you should multiply.</b> Independent stages multiply; separate, non-overlapping cases add.</p>
<p><b>Assuming a path that visits every vertex is easy to find</b> because one using every edge is. Euler circuits are easy; Hamiltonian cycles are hard.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Explain why $\binom nk$ is $P(n,k)$ divided by $k!$.</li>
<li>Why is $\binom nk$ the coefficient of $a^kb^{n-k}$ in $(a+b)^n$?</li>
<li>Explain why a closed walk using every edge once needs every vertex to have even degree.</li>
<li>Why does a tree on $n$ vertices have exactly $n-1$ edges?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How many distinct arrangements are there of the letters of BANANA? Of MISSISSIPPI?</p><details><summary>Show solution</summary><p>BANANA: $\frac{6!}{3!\,2!}=60$. MISSISSIPPI (11 letters: 4 I, 4 S, 2 P, 1 M): $\frac{11!}{4!\,4!\,2!}=34{,}650$.</p></details></div>
<div class="prob"><p>What is the coefficient of $x^3$ in $(2x-1)^6$?</p><details><summary>Show solution</summary><p>$\binom63(2x)^3(-1)^3=20\cdot8\cdot(-1)x^3=-160x^3$. Coefficient $-160$.</p></details></div>
<div class="prob"><p>How many non-negative integer solutions does $a+b+c=10$ have? How many if each variable must be at least 1?</p><details><summary>Show solution</summary><p>Stars and bars: $\binom{12}2=66$. With each $\ge1$, give one to each first, leaving 7 to distribute freely: $\binom92=36$.</p></details></div>
<div class="prob"><p>A forest (graph with no cycles) has 10 vertices and 3 connected components. How many edges does it have?</p><details><summary>Show solution</summary><p>Each component is a tree with $|V_i|-1$ edges. Summing: $10-3=7$.</p></details></div>
<div class="prob"><p>Prove that in any group of 6 people, some 3 are mutual friends or mutual strangers.</p><details><summary>Show solution</summary><p>Pick person A. Of the other 5, by pigeonhole at least 3 are friends of A or at least 3 are strangers to A; say 3 friends (the other case is symmetric). If any two of those 3 are friends, they and A form a friendly triangle. If not, those 3 are mutual strangers.</p></details></div>
<div class="prob"><p>How many different 5-card hands contain at least one ace?</p><details><summary>Show solution</summary><p>Count the complement: hands with no ace are $\binom{48}5=1{,}712{,}304$. So $2{,}598{,}960-1{,}712{,}304=886{,}656$.</p></details></div>
<div class="prob"><p>A complete graph $K_n$ has an edge between every pair of $n$ vertices. How many edges? Does $K_5$ have an Euler circuit? Does $K_4$?</p><details><summary>Show solution</summary><p>$\binom n2=\frac{n(n-1)}2$. In $K_5$ each vertex has degree 4 (even), so yes. In $K_4$ each has degree 3 (odd), so no.</p></details></div>
<div class="prob"><p>A protein is a chain of 100 amino acids, each one of 20 types. How many possible sequences? Compare with about $10^{80}$ atoms in the observable universe.</p><details><summary>Show solution</summary><p>$20^{100}=10^{100\log_{10}20}\approx10^{130}$, vastly more than the number of atoms. Evolution and protein design can only ever explore a tiny fraction of sequence space.</p></details></div>
</div>
''', ['d1-29'])
