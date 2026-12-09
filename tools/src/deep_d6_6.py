import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-6', 'Foundation', r'''
<p>Try writing instructions for making a cup of tea for someone who follows them <em>exactly</em> and knows nothing else. "Boil water": in what? How much? "Add a tea bag": to the kettle? Every gap you leave, they fill with nonsense. A computer is that literal follower, at a billion steps a second. Programming is the craft of writing instructions so precise that a machine can follow them. Happily, the building blocks are few and the same in every language. Learn them, and the reasons behind them, once, and a new language is mostly new spelling.</p>

<h2>Core ideas</h2>

<h3>1. Values and types</h3>
<p>A program works on <b>values</b>: numbers, text, true/false, and collections of these. Every value has a <b>type</b> that says what it is and what you can do with it: integers (<code>42</code>), floating-point numbers (<code>3.14</code>), booleans (<code>True</code>/<code>False</code>), strings (<code>"BRCA1"</code>), lists, dictionaries.</p>
<p>Why do types exist? Because underneath, everything is bits, and the same bits mean different things depending on how you read them (see the data representation lesson). The type tells the computer which reading and which operations apply. That is why <code>2 + 2</code> is <code>4</code> but <code>"2" + "2"</code> is <code>"22"</code>: for strings, <code>+</code> means "join". Some languages check types before the program runs (<b>static</b> typing: Rust, Java, TypeScript), catching mistakes early. Others check while it runs (<b>dynamic</b> typing: Python, JavaScript), which is quicker to write but lets type errors surface later.</p>

<h3>2. Variables are names</h3>
<p>A <b>variable</b> is a name attached to a value: <code>reads = 1200</code>. Assigning again moves the name to a new value. In Python and many other languages, a name <em>refers</em> to an object; it is not a box holding a copy. That matters as soon as two names refer to the same object:</p>
''' + C('''
a = [1, 2]
b = a          # b is a second name for the SAME list
b.append(3)
print(a)       # [1, 2, 3]  -- a "changed" too
''') + r'''
<p>Some objects can be changed in place (<b>mutable</b>: lists, dictionaries); others cannot (<b>immutable</b>: numbers, strings, tuples). Changing a shared mutable object is visible through every name for it. This is the source of many confusing bugs, and the fix is to copy explicitly when you need independence: <code>b = a.copy()</code>.</p>
<!--fig-->

<h3>3. Control flow: three patterns are enough</h3>
<p>Programs run top to bottom (<b>sequence</b>), choose between paths (<b>selection</b>: <code>if</code>/<code>else</code>) and repeat (<b>iteration</b>: <code>for</code>, <code>while</code>).</p>
''' + C('''
total = 0
for sample in samples:            # iteration: once per sample
    if sample.quality < 30:       # selection
        continue                  # skip low-quality samples
    total += sample.reads         # sequence
while error > tolerance:          # repeat until a condition fails
    x = update(x)
''') + r'''
<p>A theorem from the 1960s (the structured programming theorem) shows these three are enough to express any computation. Everything else in a language (functions, classes, exceptions) exists to organise programs, not to compute more.</p>

<h3>4. Functions: name a computation once</h3>
<p>A <b>function</b> packages steps behind a name, with inputs (<b>parameters</b>) and an output (the <b>return value</b>). Why bother? Three reasons. You write and fix the logic once and reuse it everywhere. You can test it on its own with known inputs. And whoever calls it only needs to know <em>what</em> it does, not <em>how</em>: that is <b>abstraction</b>, the main tool for managing complexity. A good function does one thing, has a name that says what, and avoids hidden side effects such as changing global variables.</p>
<p>Variables created inside a function are <b>local</b>: they exist only during that call and don't clash with names elsewhere. That isolation is what lets you reason about a function by itself.</p>

<h3>5. Recursion</h3>
<p>A function can call itself on a smaller version of its problem. $n!=n\times(n-1)!$, and $1!=1$:</p>
''' + C('''
def fact(n):
    if n <= 1:          # base case: stops the recursion
        return 1
    return n * fact(n - 1)
''') + r'''
<p>How does this work when <code>fact(3)</code> needs <code>fact(2)</code>, which needs <code>fact(1)</code>? Each call gets its own <b>frame</b> on the <b>call stack</b>, holding its own <code>n</code>. <code>fact(1)</code> returns 1; then <code>fact(2)</code> resumes and returns $2\times1=2$; then <code>fact(3)</code> returns $3\times2=6$. Without a base case the calls never stop, the stack fills up, and the program crashes ("maximum recursion depth exceeded"). Recursion suits problems that contain smaller copies of themselves: trees, nested folders, divide-and-conquer algorithms.</p>
<!--fig-->

<h3>6. Decomposition</h3>
<p>The real skill is not syntax. It is breaking a problem into parts small enough to solve, each with a clear job. A reliable method: write the top level in plain words first ("read the sequences; compute each GC content; report the highest"), then turn each line into a function, and repeat until every piece is obvious. Small pieces are easy to test, and a bug is confined to one place.</p>

<h3>7. Three kinds of error</h3>
<ul>
<li><b>Syntax errors:</b> the program isn't valid code, and it won't start. The easiest kind.</li>
<li><b>Runtime errors</b> (exceptions): the code is valid, but something fails while running: a file is missing, you divide by zero, a list index is out of range. The program stops with a message.</li>
<li><b>Logic errors:</b> it runs and produces an answer, but the answer is wrong. Nothing tells you. In science these are the dangerous ones, because a wrong number can end up in a paper.</li>
</ul>
<p>Handle <em>expected</em> failures explicitly (a missing input file deserves a clear message). Let <em>unexpected</em> ones crash loudly. And defend against logic errors with tests on cases where you know the answer, and with <b>assertions</b> that check things that must be true (<code>assert 0 &lt;= gc &lt;= 1</code>).</p>

<h3>8. How to get good</h3>
<ul>
<li>Read error messages in full; the last line says what went wrong, the lines above say where.</li>
<li>Run small pieces often, and print or inspect intermediate values. Learn your debugger.</li>
<li>When stuck, explain the code line by line to someone (or to a rubber duck). The bug usually appears while you explain.</li>
<li>Read good code by others, and build real projects. Programming is learned by doing.</li>
</ul>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: decomposing a task</b><p>Find the GC content of every sequence in a file and report the highest.</p>
<p>Plain-language plan: (1) read the sequences; (2) compute the GC fraction of one sequence; (3) loop over all of them, tracking the maximum; (4) print it. Step 2 is its own function, testable alone:</p>
''' + C('''
def gc_content(seq: str) -> float:
    """Fraction of bases that are G or C."""
    if not seq:                     # guard: avoid dividing by zero
        return 0.0
    seq = seq.upper()
    return (seq.count("G") + seq.count("C")) / len(seq)

assert gc_content("GGCC") == 1.0    # tests with known answers
assert gc_content("ATGC") == 0.5
''') + r'''</div>

<div class="ex"><b>Example 2: second largest in one pass</b><p>Return the second-largest number in a list without sorting.</p>
<p>Keep two running values, <code>first</code> and <code>second</code>, both starting at $-\infty$. For each <code>x</code>: if <code>x &gt; first</code>, the old largest becomes second (<code>second = first; first = x</code>); otherwise if <code>x &gt; second</code> and <code>x != first</code>, set <code>second = x</code>. One pass, $O(n)$. Test it on edge cases: <code>[5, 5, 3]</code> (should give 3), and a one-item list (what should happen?). Thinking about edge cases is half of programming.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Aliasing surprises:</b> <code>b = a</code> doesn't copy a list.</p>
<p><b>Off-by-one errors:</b> <code>range(10)</code> gives 0 to 9; the last index of a list of length $n$ is $n-1$.</p>
<p><b>Missing base case</b> in recursion, or one that is never reached.</p>
<p><b>Silent failure:</b> catching every exception with a bare <code>except:</code> and carrying on hides real bugs.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does <code>"2" + "2"</code> give <code>"22"</code>?</li>
<li>Explain what happens on the call stack when <code>fact(3)</code> runs.</li>
<li>Why are logic errors more dangerous than crashes in scientific code?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Write pseudocode to return the second-largest number in a list.</p><details><summary>Show solution</summary><p>Track <code>first</code> and <code>second</code> starting at −∞. For each x: if x &gt; first, set second = first, first = x; elif first &gt; x &gt; second, set second = x. Return second. One pass, $O(n)$.</p></details></div>
<div class="prob"><p>Write a recursive function for $n!$. What is the base case, and what happens without it?</p><details><summary>Show solution</summary><p><code>def fact(n): return 1 if n &lt;= 1 else n * fact(n - 1)</code>. Base case $n\le1$. Without it the calls never end and the program crashes when the call stack overflows.</p></details></div>
<div class="prob"><p>After <code>a = [1, 2]; b = a; b.append(3)</code>, what is <code>a</code>? Why?</p><details><summary>Show solution</summary><p><code>[1, 2, 3]</code>. Both names refer to the same list object. Use <code>b = a.copy()</code> for an independent copy.</p></details></div>
<div class="prob"><p>Why are silent logic errors more dangerous than crashes in scientific code, and name two defences.</p><details><summary>Show solution</summary><p>A crash gets noticed and fixed; a wrong number can be published. Defences: tests against cases with known answers, assertions on invariants, and sanity checks such as plotting the data.</p></details></div>
<div class="prob"><p>Write a function that counts how many numbers in a list are above the list's average. Decompose it first.</p><details><summary>Show solution</summary><p>Plan: compute the average, then count. <code>def above_avg(xs): m = sum(xs) / len(xs); return sum(1 for x in xs if x &gt; m)</code>. Guard the empty list (division by zero) with an explicit check.</p></details></div>
<div class="prob"><p>What does this print, and why? <code>x = 5</code> / <code>def f(): x = 10</code> / <code>f(); print(x)</code></p><details><summary>Show solution</summary><p>5. The <code>x</code> inside <code>f</code> is a new local variable that disappears when the call ends; the global <code>x</code> is untouched.</p></details></div>
</div>
''', [])
