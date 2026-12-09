import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-11', 'Core', r'''
<p>Your analysis script runs in one second on a test set of 1,000 samples. The real dataset has 1,000,000. Should you wait for it, or go home? It depends entirely on how the running time <em>grows</em>. If the work is proportional to the number of samples, the full run takes 1000 seconds: about 17 minutes. If the script compares every sample with every other, the work grows as the square, a million times more: 12 days. If it does something with every triple, a billion times more: 32 years. Same script on the small test, wildly different fates on real data. <b>Complexity analysis</b> predicts this before you run anything, by counting how the number of steps scales with the input size. This lesson builds that skill, then explains the handful of algorithm design ideas that turn hopeless running times into fast ones.</p>

<h2>Core ideas</h2>

<h3>1. Counting steps, not seconds</h3>
<p>Seconds depend on the machine, the language and what else is running. So we count basic steps (a comparison, an addition, a memory access) as a function of the input size $n$. Summing a list of $n$ numbers takes about $n$ additions. Comparing every pair in a list takes $\binom n2=\frac{n(n-1)}2$ comparisons. What matters is the shape of that function for large $n$, because that is what decides the opening question.</p>

<h3>2. Big-O: keeping only what matters</h3>
<p>Take $f(n)=3n^2+10n+7$. At $n=10$ the terms are 300, 100 and 7. At $n=1000$ they are 3,000,000, 10,000 and 7: the $n^2$ term is 99.7% of the total. For large $n$ only the fastest-growing term matters, and its constant factor (3) depends on details like the machine. So we write $f(n)=O(n^2)$, read "order $n$ squared". Formally, $f(n)=O(g(n))$ means that for large enough $n$, $f(n)\le c\,g(n)$ for some constant $c$: $f$ grows no faster than $g$. There are also $\Omega$ (grows at least as fast: a lower bound) and $\Theta$ (both: a tight bound).</p>
<p>The constant is not irrelevant in practice; an algorithm 100 times slower per step loses for small inputs. But as $n$ grows, a better growth rate always wins eventually, and usually soon.</p>
<table><tr><th>Growth</th><th>Example</th><th>Steps for $n=10^6$</th><th>At $10^9$ steps/s</th></tr>
<tr><td>$O(1)$</td><td>hash table lookup</td><td>1</td><td>instant</td></tr>
<tr><td>$O(\log n)$</td><td>binary search</td><td>20</td><td>instant</td></tr>
<tr><td>$O(n)$</td><td>scan a list</td><td>$10^6$</td><td>1 ms</td></tr>
<tr><td>$O(n\log n)$</td><td>good sorting</td><td>$2\times10^7$</td><td>20 ms</td></tr>
<tr><td>$O(n^2)$</td><td>all pairs</td><td>$10^{12}$</td><td>17 minutes</td></tr>
<tr><td>$O(2^n)$</td><td>all subsets</td><td>about $10^{301{,}030}$</td><td>never</td></tr>
</table>
<div class="viz" data-viz="bigo"></div>

<h3>3. Binary search: the power of halving</h3>
<p>Guess a number between 1 and 1000, being told "higher" or "lower" each time. Guessing 1, 2, 3, ... takes up to 1000 guesses. Guessing the middle each time halves the range: 1000, 500, 250, ..., 1. After $k$ guesses the range is $\frac{1000}{2^k}$, which reaches 1 when $2^k=1000$, i.e. $k=\log_21000\approx10$. That is <b>binary search</b> on sorted data: $O(\log n)$. Doubling the data adds just one step. A billion sorted items need only 30 comparisons.</p>
<p>Binary search works on anything <em>monotone</em>, not just sorted lists. "What is the smallest learning rate at which training diverges?" If it diverges at some rate, it diverges at every larger one, so you can binary-search the rate.</p>

<h3>4. Divide and conquer: merge sort</h3>
<p>Split a problem in half, solve each half (recursively), and combine. <b>Merge sort</b> splits a list in two, sorts each half, then merges the two sorted halves by repeatedly taking the smaller front item: a merge of $n$ items takes $n$ steps.</p>
<p>How much work in total? Draw the recursion as a tree. The top level merges $n$ items. The next level has two merges of $\frac n2$ items each: $n$ in total again. Every level does $n$ work in total, and halving from $n$ down to 1 takes $\log_2n$ levels. So the total is $n\log_2n$, i.e. $O(n\log n)$. In recurrence form, $T(n)=2T(\frac n2)+n$. Compare a simple sort that repeatedly finds the minimum: $n+(n-1)+\cdots+1\approx\frac{n^2}2$. For a million items that is $2\times10^7$ steps against $5\times10^{11}$.</p>
<!--fig-->

<h3>5. You can't sort faster than $n\log n$ (by comparing)</h3>
<p>Is there a sorting algorithm faster than $n\log n$? Not one that works only by comparing items. Each comparison is a yes/no question, and the algorithm has to tell apart all $n!$ possible orderings of the input. With $k$ yes/no answers you can distinguish at most $2^k$ cases, so you need $2^k\ge n!$, i.e. $k\ge\log_2(n!)$. Since $n!$ is roughly $(n/e)^n$, $\log_2(n!)\approx n\log_2n$. So every comparison sort needs on the order of $n\log n$ comparisons in the worst case. Merge sort is optimal. (Sorts that aren't purely comparison-based, like counting sort on small integers, can beat this.)</p>
<p>In practice: <b>quicksort</b> (pick a pivot, split into smaller and larger, recurse) is $O(n\log n)$ on average and very fast, though $O(n^2)$ in a bad worst case. Python uses <b>Timsort</b>, a merge sort that detects already-sorted runs and is very fast on partly sorted data. Watch them scale:</p>
<div class="viz" data-viz="sort"></div>

<h3>6. Greedy algorithms: sometimes right, sometimes not</h3>
<p>A <b>greedy</b> algorithm makes the best-looking choice at each step and never reconsiders. Giving change with coins of 1, 5, 10 and 25: always take the largest coin that fits. For these coins it gives the fewest coins. But with coins 1, 3 and 4, making 6 greedily gives $4+1+1$ (three coins), while $3+3$ uses two. Greedy is correct only when the problem has a structure that guarantees local best choices add up to a global best. It does for shortest paths with non-negative weights (Dijkstra), minimum spanning trees and Huffman compression codes. Each needs a proof.</p>

<h3>7. Dynamic programming: never solve the same problem twice</h3>
<p>The Fibonacci numbers satisfy $F(n)=F(n-1)+F(n-2)$. The direct recursive code is shockingly slow, because it recomputes the same values over and over: computing $F(5)$ computes $F(3)$ twice and $F(2)$ three times, and the number of calls grows like $1.6^n$. $F(50)$ takes about 40 billion calls. But there are only 50 distinct subproblems. Store each answer the first time (<b>memoisation</b>), or build up from the bottom in a table, and it's 50 steps.</p>
<!--fig-->
<p>That is <b>dynamic programming</b>: when a problem breaks into subproblems that <em>overlap</em>, solve each once and store it. It powers sequence alignment in bioinformatics, edit distance (spell checkers), shortest paths, the knapsack problem, and the Viterbi algorithm for hidden Markov models. The hard part is always the same: define the subproblem so that each one's answer follows from smaller ones.</p>

<h3>8. Graph search</h3>
<p><b>Breadth-first search</b> explores a graph in rings around the start, using a queue: first all neighbours, then their unvisited neighbours, and so on. It finds shortest paths in unweighted graphs. <b>Depth-first search</b> follows one path as far as it can before backing up, using a stack (or recursion); it detects cycles and produces topological orders. Both touch every vertex and edge once: $O(|V|+|E|)$.</p>

<h3>9. Easy to check, hard to find: P versus NP</h3>
<p>A filled-in Sudoku is easy to <em>check</em>: scan rows, columns and boxes. Finding the solution seems much harder. <b>P</b> is the class of problems solvable in polynomial time ($O(n^k)$ for some $k$). <b>NP</b> is the class whose solutions can be <em>checked</em> in polynomial time. Every problem in P is in NP. The open question, the most famous in computer science, is whether every quickly-checkable problem is also quickly solvable: does P equal NP?</p>
<p>Some problems in NP are <b>NP-complete</b>: the hardest of all, in that a fast algorithm for any one would give a fast algorithm for every problem in NP. Examples: the travelling salesman (decision version), Boolean satisfiability (SAT), graph colouring, many scheduling and protein-design problems. No polynomial algorithm is known for any of them. In practice, you don't give up: you use heuristics, approximation algorithms with guarantees, or exact solvers that are fast on typical (not worst-case) inputs.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: predicting the run time</b><p>A script takes 1 s for $n=10^3$. Predict $n=10^6$ if it is $O(n)$, $O(n\log n)$, $O(n^2)$ or $O(n^3)$.</p>
<p>$n$ grows 1000×. $O(n)$: 1000 s $\approx$ 17 min. $O(n\log n)$: $1000\times\frac{\log10^6}{\log10^3}=2000$ s $\approx$ 33 min. $O(n^2)$: $10^6$ s $\approx$ 12 days. $O(n^3)$: $10^9$ s $\approx$ 32 years. To find out which you have, time $n=1000$ and $n=2000$: doubling $n$ doubles the time for $O(n)$, and multiplies it by 4 for $O(n^2)$ and by 8 for $O(n^3)$.</p></div>

<div class="ex"><b>Example 2: edit distance by dynamic programming</b><p>How many single-letter insertions, deletions or substitutions turn CAT into ACT?</p>
<p>Let $D[i][j]$ be the cost of turning the first $i$ letters of CAT into the first $j$ of ACT. The last step is either a deletion ($D[i-1][j]+1$), an insertion ($D[i][j-1]+1$) or a match/substitution ($D[i-1][j-1]$, plus 1 if the letters differ). Take the minimum. The first row and column are $0,1,2,3$ (insert or delete everything).</p>
<table><tr><th></th><th>""</th><th>A</th><th>C</th><th>T</th></tr>
<tr><th>""</th><td>0</td><td>1</td><td>2</td><td>3</td></tr>
<tr><th>C</th><td>1</td><td>1</td><td>1</td><td>2</td></tr>
<tr><th>A</th><td>2</td><td>1</td><td>2</td><td>2</td></tr>
<tr><th>T</th><td>3</td><td>2</td><td>2</td><td>2</td></tr></table>
<p>The answer, bottom-right, is 2 (substitute C→A and A→C). The table has $(m+1)(n+1)$ cells, each $O(1)$, so the cost is $O(mn)$. Trying all edit sequences instead would be exponential. "kitten" to "sitting" is 3. Aligning DNA or protein sequences is this same table with biological scores.</p></div>

<div class="ex"><b>Example 3: memoising Fibonacci</b><p>Make the recursive Fibonacci fast.</p>
''' + C('''
from functools import lru_cache

@lru_cache(maxsize=None)        # remember every answer
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

fib(90)   # instant: 91 distinct calls instead of ~10**19
''') + r'''
<p>Same code, one line added. Each $F(k)$ is computed once and then read from the cache, so the cost is $O(n)$.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Hidden loops.</b> <code>x in list</code>, <code>list.index</code>, <code>list.remove</code>, string concatenation in a loop and <code>list.pop(0)</code> are all $O(n)$. Inside another loop they make $O(n^2)$.</p>
<p><b>Ignoring constants for small $n$.</b> For 20 items, a simple $O(n^2)$ method may beat a clever $O(n\log n)$ one. Big-O is about growth.</p>
<p><b>Assuming greedy is optimal</b> without a proof. Test it against brute force on small cases.</p>
<p><b>Confusing average and worst case.</b> Hash tables and quicksort are fast on average but have bad worst cases.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why do we drop constants and lower-order terms in big-O?</li>
<li>Explain why binary search needs about $\log_2n$ steps.</li>
<li>Draw the recursion tree of merge sort and explain where $n\log n$ comes from.</li>
<li>What property of a problem makes dynamic programming useful?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What is the complexity of checking whether a list has duplicates by comparing all pairs? With a set? By sorting first?</p><details><summary>Show solution</summary><p>All pairs: $O(n^2)$. Set: $O(n)$ on average. Sorting then scanning neighbours: $O(n\log n)$.</p></details></div>
<div class="prob"><p>How many steps does binary search need for $10^9$ sorted items?</p><details><summary>Show solution</summary><p>$\lceil\log_210^9\rceil=30$, since $2^{30}\approx1.07\times10^9$.</p></details></div>
<div class="prob"><p>Solve the recurrence $T(n)=T(n/2)+O(1)$, and $T(n)=2T(n/2)+O(1)$.</p><details><summary>Show solution</summary><p>First: one subproblem per level, constant work, $\log n$ levels: $O(\log n)$ (binary search). Second: the number of subproblems doubles each level, $1+2+4+\cdots+n\approx2n$: $O(n)$.</p></details></div>
<div class="prob"><p>The naive recursive Fibonacci makes about $1.6^n$ calls. Make it $O(n)$ in two different ways.</p><details><summary>Show solution</summary><p>Memoise (cache each $F(k)$), or iterate keeping only the last two values: <code>a, b = 0, 1</code>, then <code>a, b = b, a + b</code> $n$ times.</p></details></div>
<div class="prob"><p>An $O(n^2)$ algorithm takes 1 s for $n=10^4$. Estimate for $n=10^5$.</p><details><summary>Show solution</summary><p>$n$ grows 10×, so time grows 100×: about 100 s.</p></details></div>
<div class="prob"><p>Show that greedy change-making fails for coins 1, 6 and 10 when making 12.</p><details><summary>Show solution</summary><p>Greedy: $10+1+1$, three coins. Optimal: $6+6$, two coins.</p></details></div>
<div class="prob"><p>Compute the edit distance between "GO" and "GOAT".</p><details><summary>Show solution</summary><p>"GO" is a prefix of "GOAT", so two insertions suffice; fewer is impossible because the lengths differ by 2. Distance 2.</p></details></div>
<div class="prob"><p>Explain why a comparison sort needs at least about $n\log_2n$ comparisons, and compute the bound for $n=10$.</p><details><summary>Show solution</summary><p>Each comparison has 2 outcomes and the algorithm must distinguish $n!$ orderings, so it needs $2^k\ge n!$. For $n=10$: $10!=3{,}628{,}800$ and $\log_2(10!)\approx21.8$, so at least 22 comparisons in the worst case.</p></details></div>
</div>
''', ['d6-10', 'd1-30'])
