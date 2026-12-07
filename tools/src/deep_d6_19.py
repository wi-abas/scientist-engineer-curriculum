import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-19', 'Core', r'''
<p>In 2006 a structural biology lab retracted five papers, including three in <em>Science</em>, because a small in-house program had swapped two columns of data, flipping the hand of every protein structure it produced. The code ran without errors for years. Its output looked plausible. Nobody had checked it against a case where the right answer was already known. This is the uncomfortable fact about scientific software: wrong code usually doesn't crash, it just gives wrong numbers, and those numbers end up in figures. <b>Testing</b> is how you gain evidence that code does what you think; <b>debugging</b> is a method for finding out why it doesn't; <b>profiling</b> measures where time and memory actually go. All three replace hope with evidence.</p>

<h2>Core ideas</h2>

<h3>1. What a test is, and what it can prove</h3>
<p>A <b>test</b> is a small program that runs your code on a chosen input and checks the output against something you know independently. A test can never prove code correct for all inputs; it can only show it is correct for the inputs tested. So the art is choosing inputs where mistakes would show. Three sources of known answers work especially well in science. <b>Known cases</b>: inputs where you can compute the answer by hand or from theory (GC content of "GGCC" is 1; a pendulum with small swings has period $2\pi\sqrt{L/g}$). <b>Edge cases</b>: the boundaries where code most often breaks: empty input, one element, zero, negative numbers, NaN, very large values. <b>Invariants</b>: properties that must always hold, whatever the input: probabilities sum to 1; energy is conserved in a frictionless simulation; reverse-complementing a DNA sequence twice gives back the original.</p>
''' + C('''
# test_seq.py  (run with: pytest)
import pytest
from seq import gc_content, revcomp

def test_gc_simple():
    assert gc_content("GGCC") == 1.0
    assert gc_content("ATAT") == 0.0

def test_gc_empty():
    assert gc_content("") == 0.0          # edge case: no division by zero

def test_revcomp_involution():
    s = "ATGCGTA"
    assert revcomp(revcomp(s)) == s       # invariant

def test_float_close():
    assert 0.1 + 0.2 == pytest.approx(0.3)
''') + r'''
<p><code>pytest</code> finds every function whose name starts with <code>test_</code> and reports which assertions fail. Note the last test: floating-point results must be compared with a tolerance, never with <code>==</code>.</p>

<h3>2. Kinds of tests and the pyramid</h3>
<p><b>Unit tests</b> check one small piece (a function) in isolation: fast, run in milliseconds, and when one fails it points at the culprit. <b>Integration tests</b> check that pieces work together (parser plus aligner plus counter). <b>End-to-end tests</b> run the whole pipeline on a small dataset with a known result. The recommended mix is a pyramid: many unit tests, fewer integration tests, a handful of end-to-end tests, because the higher you go, the slower each test runs and the harder a failure is to localise.</p>
<p>Two more habits pay off enormously. A <b>regression test</b>: whenever you fix a bug, first write a test that reproduces it, watch it fail, then fix the code and watch it pass. The bug can never quietly return. <b>Continuous integration</b> (CI), such as GitHub Actions, runs the whole test suite automatically on every push, so breakage is caught within minutes, by the person who caused it.</p>

<h3>3. Property-based testing</h3>
<p>Hand-picked examples test what you thought of. <b>Property-based testing</b> tests what you didn't: you state a property, and a library such as <b>Hypothesis</b> generates hundreds of random inputs, including nasty ones (empty strings, huge numbers, odd characters), trying to break it. When it finds a failure, it <b>shrinks</b> the input to the smallest example that still fails.</p>
''' + C('''
from hypothesis import given, strategies as st

@given(st.text(alphabet="ACGT"))
def test_revcomp_twice(s):
    assert revcomp(revcomp(s)) == s

@given(st.lists(st.integers()))
def test_sort(xs):
    out = my_sort(xs)
    assert all(a <= b for a, b in zip(out, out[1:]))   # ordered
    assert sorted(xs) == sorted(out)                   # same elements
''') + r'''

<h3>4. Debugging as a scientific method</h3>
<p>Debugging is hypothesis testing applied to your own code. The steps:</p>
<ol><li><b>Reproduce</b> the bug reliably, with the smallest input you can find. A bug you can trigger in one second can be fixed; one that appears once a day can't.</li>
<li><b>Read the error.</b> A Python traceback lists the chain of calls; the last line names the error and the line just above it shows where it happened. Start reading from the bottom.</li>
<li><b>Form a hypothesis</b> ("<code>total</code> is zero because the filter removes every row") and <b>test it</b>: print or log values, add an <code>assert</code>, or pause in a debugger (<code>breakpoint()</code> in Python, or your editor's) and inspect the actual state.</li>
<li><b>Bisect</b> when you have no hypothesis. If the code worked last month and fails now, there is a first bad commit somewhere between. Checking the midpoint halves the range each time, so among 1000 commits you need only about $\log_2 1000\approx10$ checks. <code>git bisect</code> automates exactly this. The same halving works on data (does the bug appear on the first half of the input?) and code (comment out half).</li></ol>
<p>Explaining the problem out loud, even to a rubber duck, often reveals it, because it forces you to state assumptions you had skipped.</p>

<h3>5. Profiling: measure, don't guess</h3>
<p>Programmers are notoriously bad at guessing where time goes. Typically most of the run time is spent in a small fraction of the code, so speeding up anything else is wasted effort. Why measure first? Suppose a pipeline spends 90% of its time in one function. Making everything else infinitely fast saves only 10%; making that one function 10 times faster cuts total time from 100% to $10\%+9\%=19\%$, a 5-fold speedup. Tools:</p>
<ul><li><code>%timeit</code> in Jupyter for small snippets.</li>
<li><code>cProfile</code> (view with <code>snakeviz</code>) to see which functions take the time; <code>py-spy</code> to sample a running program without changing it.</li>
<li><code>line_profiler</code> for time per line; <code>memray</code> or <code>tracemalloc</code> for memory.</li>
<li>The PyTorch profiler and <code>nvidia-smi</code> for GPU work.</li></ul>
<p>Once you know the hot spot, fix in this order: a better algorithm (an $O(n^2)$ loop to $O(n)$ with a set), then vectorise (NumPy), then compile (Numba). Re-run the tests after each change: a fast wrong answer is worthless.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a regression test first</b><p>Users report <code>gc_content("acgt")</code> returns 0 instead of 0.5.</p>
<p>Write <code>def test_gc_lowercase(): assert gc_content("acgt") == 0.5</code>. Run it: it fails, confirming the bug (the function counted only uppercase G and C). Fix with <code>seq = seq.upper()</code>. The test passes and stays in the suite forever.</p></div>

<div class="ex"><b>Example 2: reading a profile</b><p><code>cProfile</code> on a 2-hour pipeline shows: <code>find_overlaps</code> 6,100 s; <code>load_bam</code> 700 s; <code>plot</code> 200 s.</p>
<p><code>find_overlaps</code> is 85% of the time. Inspecting it shows, for each of $10^5$ reads, a loop over all $10^4$ genes: $10^9$ comparisons. Sorting the genes once and using binary search (or an interval tree) cuts each read to about $\log_2 10^4\approx14$ steps. The function drops to seconds, and total time to about 15 minutes, now dominated by loading. Tuning <code>plot</code> first would have saved at most 3%.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Testing only the happy path.</b> Most bugs live at the edges: empty, zero, NaN, one element.</p>
<p><b>Comparing floats with <code>==</code>.</b> Use <code>pytest.approx</code> or <code>numpy.isclose</code>.</p>
<p><b>Changing several things at once while debugging,</b> so you can't tell which change mattered.</p>
<p><b>Optimising before profiling.</b> You will usually speed up the wrong part.</p>
<p><b>Unseeded randomness in tests,</b> giving failures you can't reproduce. Fix the seed.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why can a passing test suite never prove code correct, and how do you choose inputs to make it convincing?</li>
<li>Name three kinds of known answer useful for testing scientific code.</li>
<li>Why does bisection need only about 10 steps to search 1000 commits?</li>
<li>If a function takes 30% of run time, what is the largest overall speedup from optimising only it?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Write a property-based test idea for a sorting function.</p><details><summary>Show solution</summary><p>For random lists: the output is ordered, has the same length, and is a permutation of the input (same multiset of elements).</p></details></div>
<div class="prob"><p>Your simulation gives slightly different results each run. List likely causes.</p><details><summary>Show solution</summary><p>Unseeded randomness; non-deterministic GPU operations; floating-point sums done in parallel in different orders; uninitialised state; iteration over unordered sets.</p></details></div>
<div class="prob"><p>Your pipeline takes 2 hours. What's the first step to speed it up?</p><details><summary>Show solution</summary><p>Profile it to find where the time actually goes.</p></details></div>
<div class="prob"><p>Suggest three tests for a function <code>mean(xs)</code>.</p><details><summary>Show solution</summary><p>Known case: <code>mean([1, 2, 3]) == 2</code>. Edge case: an empty list raises a clear error (not a ZeroDivisionError deep inside); one element returns itself. Invariant: <code>mean([x + c for x in xs])</code> equals <code>mean(xs) + c</code> (approximately).</p></details></div>
<div class="prob"><p>A bug appeared somewhere in the last 500 commits. How many test runs does <code>git bisect</code> need at most?</p><details><summary>Show solution</summary><p>$\lceil\log_2 500\rceil=9$.</p></details></div>
<div class="prob"><p>A function takes 60% of run time and you make it 4 times faster. What is the overall speedup?</p><details><summary>Show solution</summary><p>New time $0.4+0.6/4=0.55$, so the speedup is $1/0.55\approx1.8$ times.</p></details></div>
<div class="prob"><p>Name an invariant you could test for a function that normalises a histogram into probabilities.</p><details><summary>Show solution</summary><p>All outputs are non-negative and they sum to 1 (within floating-point tolerance), for any input with a positive total.</p></details></div>
<div class="prob"><p>Why should a regression test be written <em>before</em> the fix?</p><details><summary>Show solution</summary><p>Seeing it fail proves the test actually detects the bug; a test written after the fix might pass even if it never exercises the faulty code.</p></details></div>
</div>
''', ['d6-7'])
