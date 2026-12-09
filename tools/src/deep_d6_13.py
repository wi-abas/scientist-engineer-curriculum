import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-13', 'Core', r'''
<p>A function <code>normalise(data)</code> divides every value in a list by the list's maximum. You call it once to make a plot, then call your statistics function on <code>data</code>, and the numbers are all wrong. The cause: <code>normalise</code> changed the list in place, so the "raw" data you passed to the statistics was already normalised. Calling it twice would normalise again, giving different answers from the same call. Nothing in the function's name or signature warned you. Bugs like this, where a function quietly changes something outside itself, are among the hardest to track down, because the effect appears far from the cause. <b>Functional programming</b> is a style that removes them at the source: build programs from functions that only take inputs and return new outputs, never changing anything else. Its ideas run through NumPy, pandas, SQL, JAX, Spark and modern JavaScript.</p>

<h2>Core ideas</h2>

<h3>1. Pure functions</h3>
<p>A function is <b>pure</b> if two things hold: its result depends only on its arguments (same inputs, same output, every time), and it has no <b>side effects</b>, meaning it changes nothing outside itself: no modifying its arguments, no global variables, no printing, no writing files, no reading the clock or a random generator. <code>math.sqrt</code> is pure. The opening <code>normalise</code> is not, because it modifies its argument.</p>
<p>A pure version returns a new list instead:</p>
''' + C('''
def normalise(data):
    m = max(data)
    return [x / m for x in data]     # data itself is untouched
''') + r'''
<p>Why does purity matter so much? Because it makes a function's behaviour visible in its signature. To understand a pure function you read only its body; to test it you call it with inputs and check the output, no setup required. Its result can be <b>cached</b> (if you've computed <code>f(7)</code> before, reuse the answer, which is exactly what <code>functools.lru_cache</code> does). And calls can run in <b>parallel</b> or in any order, because no call can interfere with another through shared state. None of this is safe for impure functions.</p>

<h3>2. Immutable data</h3>
<p>Data is <b>immutable</b> if it can't be changed after it's created: Python's numbers, strings, tuples and frozensets are immutable; lists, dicts and sets are not. With immutable data the opening bug can't happen even by accident, because there is nothing to modify. "Changing" an immutable value means making a new one: <code>s.upper()</code> returns a new string. Isn't that wasteful? Less than you'd think. Immutable structures can share unchanged parts safely (two versions of a long tuple-based tree can share every node except the changed path), and the copying costs are usually tiny compared with the debugging time saved.</p>

<h3>3. Functions as values</h3>
<p>In Python, functions are values like any other: they can be stored in variables, passed as arguments and returned from other functions. A function that takes or returns a function is called <b>higher-order</b>. Three higher-order functions capture most loops over data:</p>
''' + C('''
from functools import reduce
values = [3, 8, 1, 12]
squares = list(map(lambda x: x * x, values))           # [9, 64, 1, 144]
evens   = list(filter(lambda x: x % 2 == 0, values))   # [8, 12]
total   = reduce(lambda acc, x: acc + x, values, 0)     # 24
ranked  = sorted(samples, key=lambda s: s.reads, reverse=True)
''') + r'''
<p><b>map</b> applies a function to every element. <b>filter</b> keeps elements passing a test. <b>reduce</b> combines elements into one value by repeatedly applying a two-argument function: here $((((0+3)+8)+1)+12)=24$. (<code>lambda x: ...</code> is a short way to write a small unnamed function.) In Python, list comprehensions such as <code>[x*x for x in values if x % 2 == 0]</code> express map and filter more readably.</p>
<p>This trio is the idea behind <b>MapReduce</b> and Spark. Because the mapped function is pure, each element can be processed on a different machine; if the reducing function is also <b>associative</b> (grouping doesn't matter: $(a+b)+c=a+(b+c)$), partial results from each machine can be combined in any grouping. That is how a sum over a billion records is split across a thousand machines.</p>
<!--fig-->

<h3>4. Closures and composition</h3>
<p>A function defined inside another function can use the outer function's variables, and keeps them even after the outer function has returned. Such a function is a <b>closure</b>: it "closes over" its environment.</p>
''' + C('''
def make_threshold(t):
    return lambda x: x >= t          # remembers t

is_good = make_threshold(30)         # a quality filter
is_good(35), is_good(12)             # (True, False)

def compose(*fs):
    return lambda x: reduce(lambda acc, f: f(acc), fs, x)

clean = compose(str.strip, str.upper, lambda s: s.replace("U", "T"))
clean("  acgu ")                     # 'ACGT'
''') + r'''
<p><b>Composition</b> builds a big function by chaining small ones, output of one into input of the next. Each piece is pure and testable alone, and the pipeline reads like the steps of a recipe.</p>

<h3>5. Declarative style and laziness</h3>
<p>Functional code tends to be <b>declarative</b>: it says <em>what</em> result you want rather than <em>how</em> to loop. <code>df.groupby("tissue")["tpm"].mean()</code> states the goal; the library chooses the loops. SQL works the same way. Declarative code leaves the system free to optimise, parallelise or reorder.</p>
<p><b>Lazy evaluation</b> computes values only when they are needed. Python's <b>generators</b> are lazy: a generator function uses <code>yield</code> to produce values one at a time, pausing between them. A pipeline of generators can stream a 100 GB file line by line in constant memory, because only one line exists at a time.</p>

<h3>6. Functional ideas in machine learning</h3>
<p><b>JAX</b> is explicitly functional. Model parameters are passed into functions as arguments rather than stored inside objects, so a model is just a pure function <code>loss(params, batch)</code>. This is what allows JAX's <b>transformations</b>: <code>grad(loss)</code> returns a new function computing the gradient; <code>jit(f)</code> returns a compiled version; <code>vmap(f)</code> returns a version that works on a whole batch. These are only correct for pure functions: if <code>f</code> secretly read a global variable or printed, the compiled or differentiated version would not behave the same.</p>
<p>You don't need a purely functional language (Haskell, OCaml, Clojure, Elixir) to benefit. A practical rule in any language: keep the core of your analysis pure, and push side effects (reading files, randomness, plotting, saving) to the edges of the program.</p>
<!--fig-->

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: refactoring to pure functions</b><p>An analysis script reads a CSV, filters low-quality rows, computes means and saves a plot, all in one function that also prints progress. Restructure it.</p>
<p>Edges: <code>load(path) -&gt; rows</code> and <code>save_plot(summary, path)</code> do I/O. Core: <code>filter_quality(rows, min_q) -&gt; rows</code> and <code>summarise(rows) -&gt; dict</code> are pure. <code>main</code> calls <code>save_plot(summarise(filter_quality(load(p), 30)), out)</code>. The two core functions can now be tested with five hand-made rows, without files.</p></div>

<div class="ex"><b>Example 2: a lazy pipeline</b><p>Count sequences longer than 100 bases in a huge FASTA file without loading it.</p>
''' + C('''
def records(path):
    seq = []
    with open(path) as f:
        for line in f:
            if line.startswith(">"):
                if seq: yield "".join(seq)
                seq = []
            else:
                seq.append(line.strip())
    if seq: yield "".join(seq)

n_long = sum(1 for s in records("big.fa") if len(s) > 100)
''') + r'''
<p>Only one record is in memory at a time: <code>sum</code> asks for the next value, the generator reads just enough lines to produce it, and pauses.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Mutating arguments</b> (<code>data.sort()</code>, <code>df.drop(..., inplace=True)</code>) inside functions others call. Return a new value instead (<code>sorted(data)</code>).</p>
<p><b>Hidden dependence on globals,</b> which makes a function impure and breaks <code>jit</code> or caching.</p>
<p><b>Unreadable lambda chains.</b> A named function or a comprehension is often clearer.</p>
<p><b>Consuming a generator twice.</b> It is exhausted after one pass; the second loop sees nothing.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>What two conditions make a function pure?</li>
<li>Why can pure functions be cached and run in parallel safely?</li>
<li>Why must the reducing function be associative for a sum to be split across machines?</li>
<li>What does a closure remember, and when is that useful?</li>
<li>Why do JAX's <code>grad</code> and <code>jit</code> require pure functions?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Is <code>def f(x): print(x); return x * 2</code> pure?</p><details><summary>Show solution</summary><p>No: printing is a side effect. The return value is deterministic, but calling it changes the outside world.</p></details></div>
<div class="prob"><p>Use a comprehension to get the lengths of sequences longer than 100.</p><details><summary>Show solution</summary><p><code>[len(s) for s in seqs if len(s) &gt; 100]</code>.</p></details></div>
<div class="prob"><p>Why are pure functions easy to parallelise?</p><details><summary>Show solution</summary><p>No shared mutable state, so calls can't interfere; the order of execution doesn't matter.</p></details></div>
<div class="prob"><p>Write a generator that yields lines of a file that start with "&gt;".</p><details><summary>Show solution</summary><p><code>def headers(path):</code> then <code>with open(path) as f:</code> then <code>yield from (l for l in f if l.startswith("&gt;"))</code>.</p></details></div>
<div class="prob"><p>Is <code>def g(x): return x + random.random()</code> pure? Why does it matter for caching?</p><details><summary>Show solution</summary><p>No: the same input gives different outputs because it reads hidden state (the random generator). Caching would wrongly return the same value every time.</p></details></div>
<div class="prob"><p>Evaluate <code>reduce(lambda acc, x: acc * x, [1, 2, 3, 4], 1)</code> step by step.</p><details><summary>Show solution</summary><p>$1\cdot1=1$, $1\cdot2=2$, $2\cdot3=6$, $6\cdot4=24$. Result 24.</p></details></div>
<div class="prob"><p>Can a mean be computed in parallel by averaging the means of 4 chunks? What should you reduce instead?</p><details><summary>Show solution</summary><p>Only if chunks are equal in size. In general reduce (sum, count) pairs by adding them, an associative operation, then divide once at the end.</p></details></div>
<div class="prob"><p>What does <code>make_threshold(20)(15)</code> return, and why is the 20 still available?</p><details><summary>Show solution</summary><p><code>False</code>. The inner lambda is a closure that captured <code>t = 20</code> when <code>make_threshold</code> ran.</p></details></div>
</div>
''', ['d6-7'])
