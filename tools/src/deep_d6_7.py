import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-7', 'Foundation', r'''
<p>Python is one of the slowest mainstream programming languages: a simple loop runs 50 to 100 times slower than the same loop in C. Yet Python is the main language of scientific computing and AI, used to train the largest neural networks in the world. How can the slow language win? Because in good Python code the slow part is not doing the heavy work. Python is the readable "glue" that tells fast compiled libraries (NumPy, pandas, PyTorch) what to do, and those libraries run the inner loops at full machine speed. This lesson covers the language itself, the way it really handles names and objects (the source of its classic surprises), and how to write Python that is fast enough.</p>

<h2>Core ideas</h2>

<h3>1. The core syntax</h3>
<p>Python uses indentation, not braces, to mark blocks, so the layout you see is the structure the computer sees.</p>
''' + C('''
x = 42                       # int (arbitrary size, never overflows)
ratio = 0.37                 # float (64-bit)
name = "BRCA1"               # str (immutable text)
ok = True                    # bool
genes = ["TP53", "MYC"]      # list: ordered, mutable
point = (3.0, 4.0)           # tuple: ordered, immutable
counts = {"A": 10, "T": 7}   # dict: key -> value lookup
seen = {"A", "T"}            # set: unique items, fast membership

for i, g in enumerate(genes):
    print(f"{i}: {g}")       # f-strings put values into text
''') + r'''

<h3>2. Names and objects: the model behind the surprises</h3>
<p>In Python, <b>everything is an object</b> (numbers, functions, modules), and a variable is just a <b>name tag</b> attached to an object. Assignment never copies; it attaches another tag. Two consequences follow, and they explain most beginner surprises:</p>
<ul>
<li>If two names point at the same <em>mutable</em> object (a list, dict or set), a change through one is seen through the other. <code>b = a; b.append(3)</code> changes <code>a</code>.</li>
<li>Immutable objects (numbers, strings, tuples) can't change, so "changing" them really makes a new object and moves the tag: <code>s = s + "!"</code> creates a new string.</li>
</ul>
<p><code>==</code> asks "equal values?"; <code>is</code> asks "the very same object?". Use <code>is</code> only for <code>None</code>.</p>
<p>The famous trap is a <b>mutable default argument</b>:</p>
''' + C('''
def add(x, items=[]):    # the default list is created ONCE, when def runs
    items.append(x)
    return items
add(1)   # [1]
add(2)   # [1, 2]  -- the same list again!
''') + r'''
<p>The default value is evaluated once, when the function is defined, so every call shares the same list. The fix is <code>items=None</code> and <code>if items is None: items = []</code> inside.</p>

<h3>3. Idiomatic Python</h3>
<p>Python has compact forms for common patterns. They are not just shorter; they say what you mean, so they are easier to read and often faster.</p>
''' + C('''
squares = [x**2 for x in range(10) if x % 2 == 0]   # list comprehension
lengths = {g: len(g) for g in genes}                # dict comprehension
total = sum(r.reads for r in runs)                  # generator: no list built
for a, b in zip(xs, ys): ...                        # walk two lists together
with open("data.txt") as f:                         # file closed automatically
    lines = [line.rstrip() for line in f]
''') + r'''
<p>The <code>for</code> loop works on anything <b>iterable</b> (lists, files, dicts, generators), because each provides a "give me the next item" method. A generator produces items one at a time instead of building the whole list in memory, which matters when reading a 50 GB file.</p>

<h3>4. Functions, modules and type hints</h3>
''' + C('''
def normalize(values: list[float], *, eps: float = 1e-9) -> list[float]:
    """Scale values so they sum to 1."""
    s = sum(values) + eps
    return [v / s for v in values]
''') + r'''
<p>Type hints (<code>list[float]</code>, <code>-&gt; list[float]</code>) are not enforced when the code runs, but they document intent and let tools like mypy and your editor catch mistakes. The <code>*</code> forces <code>eps</code> to be passed by name, which makes calls self-explanatory. Put reusable code in modules (<code>.py</code> files) and <code>import</code> them. Code under <code>if __name__ == "__main__":</code> runs only when the file is executed directly, not when it is imported.</p>

<h3>5. Classes, exceptions and the standard library</h3>
<p>A <b>class</b> bundles data with the functions that act on it. For plain records, <code>@dataclass</code> writes the boilerplate for you. Errors are <b>exceptions</b>, handled with <code>try</code>/<code>except</code>: catch the specific ones you expect (<code>FileNotFoundError</code>) and let others propagate. The standard library is large and worth knowing: <code>pathlib</code> (file paths), <code>collections</code> (<code>Counter</code>, <code>defaultdict</code>, <code>deque</code>), <code>itertools</code>, <code>json</code>, <code>csv</code>, <code>re</code> (regular expressions), <code>argparse</code> (command-line options) and <code>logging</code>.</p>

<h3>6. Why loops are slow, and what to do</h3>
<p>Why is <code>total += a[i] * b[i]</code> slow in Python? Because every operation is checked at run time. For each step the interpreter must fetch <code>a[i]</code> as a full Python object (with a type, a reference count and the number inside), look up what <code>*</code> means for those types, create a new object for the result, and so on: dozens of machine instructions for one multiplication. A Python loop step costs roughly 50–100 ns, against under 1 ns in C.</p>
<p>The fix is <b>vectorisation</b>: express the work as one operation on whole arrays, and let compiled code do the loop. A NumPy array stores raw numbers side by side, all of the same type, so its compiled routines can loop without checks and use SIMD instructions:</p>
''' + C('''
import numpy as np
a = np.random.rand(1_000_000); b = np.random.rand(1_000_000)
total = a @ b            # dot product in compiled code: about 1 ms
# vs. a Python loop over a million elements: about 100 ms
''') + r'''
<p>When a loop genuinely can't be vectorised, tools like Numba, Cython or a small Rust or C extension compile it.</p>
<!--fig-->

<h3>7. Environments</h3>
<p>Different projects need different library versions. Give each project its own environment (<code>python -m venv .venv</code>, conda/mamba, or <code>uv</code>) and record exact versions in <code>requirements.txt</code> or <code>pyproject.toml</code>. Then someone else, or you in two years, can recreate exactly the setup that produced your results.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: counting k-mers</b><p>Count all substrings of length $k$ in a DNA sequence.</p>
''' + C('''
from collections import Counter

def kmer_counts(seq: str, k: int) -> Counter:
    return Counter(seq[i:i+k] for i in range(len(seq) - k + 1))

kmer_counts("ATGATGA", 3).most_common(2)   # [('ATG', 2), ('TGA', 2)]
''') + r'''
<p>A sequence of length $n$ has $n-k+1$ windows (here $7-3+1=5$: ATG, TGA, GAT, ATG, TGA). <code>Counter</code> is a dict that counts, so each window costs one hash lookup.</p></div>

<div class="ex"><b>Example 2: grouping records</b><p>Turn a list of (gene, sample, value) tuples into a dict from gene to its list of values.</p>
''' + C('''
from collections import defaultdict
by_gene = defaultdict(list)          # missing keys start as []
for gene, sample, value in rows:     # tuple unpacking
    by_gene[gene].append(value)
''') + r'''
<p>Without <code>defaultdict</code> you would need "if the gene isn't there yet, create an empty list" on every row.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Mutable default arguments</b>, and <b>aliasing</b> lists you meant to copy.</p>
<p><b>Element-by-element loops over NumPy arrays</b>, which throw away NumPy's speed.</p>
<p><b>Installing everything into one global Python</b>, until two projects need incompatible versions.</p>
<p><b>Comparing floats with ==</b>; use <code>math.isclose</code> or <code>np.allclose</code>.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a mutable default argument keep its contents between calls?</li>
<li>What makes a Python loop slow, and why does NumPy avoid it?</li>
<li>When would you use a generator instead of a list?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Write a one-liner returning the reverse complement of a DNA string.</p><details><summary>Show solution</summary><p><code>s[::-1].translate(str.maketrans("ACGT", "TGCA"))</code>: reverse with a slice, then swap each base.</p></details></div>
<div class="prob"><p>What is wrong with <code>def add(x, items=[]): items.append(x); return items</code>?</p><details><summary>Show solution</summary><p>The default list is created once, when the function is defined, and shared by every call, so it keeps growing. Use <code>items=None</code> and create a new list inside.</p></details></div>
<div class="prob"><p>Group a list of (gene, sample, value) tuples into a dict mapping each gene to its list of values.</p><details><summary>Show solution</summary><p><code>d = defaultdict(list)</code>; <code>for g, s, v in rows: d[g].append(v)</code>.</p></details></div>
<div class="prob"><p>Rewrite <code>total = 0; for i in range(len(a)): total += a[i] * b[i]</code> with NumPy.</p><details><summary>Show solution</summary><p><code>total = np.dot(a, b)</code> (or <code>a @ b</code>).</p></details></div>
<div class="prob"><p>Count how many times each word appears in a text file, case-insensitively, and print the 5 most common.</p><details><summary>Show solution</summary><p><code>from collections import Counter</code>; <code>words = Path("f.txt").read_text().lower().split()</code>; <code>print(Counter(words).most_common(5))</code>.</p></details></div>
<div class="prob"><p>A loop of $10^7$ Python steps takes about how long? The vectorised version?</p><details><summary>Show solution</summary><p>At 50–100 ns per step: 0.5–1 s. Vectorised at around 1 ns per element: about 10 ms, roughly 50–100× faster.</p></details></div>
</div>
''', ['d6-6'])
