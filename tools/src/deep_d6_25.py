import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-25', 'Advanced', r'''
<p>You write a double loop in Python that finds the closest pair among 10,000 points: about 50 million distance calculations. It takes a minute. You add one line above the function, <code>@njit</code> from the Numba library, change nothing else, and run it again. The first call takes a second longer than you expect; every call after that finishes in about half a second, over 100 times faster. Same code, same machine, same algorithm. What changed? Not the logic but the route from your text to the processor. Every program you write is text, and something has to turn that text into the instructions a chip actually runs. That something is a <b>compiler</b> or an <b>interpreter</b>, and understanding how they work explains error messages, why Python is slow and how to make it fast, and how the machine-learning compilers behind <code>torch.compile</code> and JAX make neural networks run quickly.</p>

<h2>Core ideas</h2>

<h3>1. From text to tokens</h3>
<p>A processor understands only simple numbered instructions: load this memory address into a register, add two registers, jump if zero. Your source code is a string of characters. Turning one into the other happens in stages, each making the program a little more structured.</p>
<p>The first stage, <b>lexing</b> (or tokenising), groups characters into <b>tokens</b>, the words of the language. The line <code>total = 3 + price*2</code> becomes</p>
<p><code>NAME(total) EQUALS NUMBER(3) PLUS NAME(price) STAR NUMBER(2)</code>.</p>
<p>The lexer discards spaces and comments and knows that <code>price</code> is one name, not five letters. An unterminated string or an illegal character is caught here.</p>

<h3>2. From tokens to a tree: parsing</h3>
<p>Tokens in a row don't yet say what the program means. Does <code>3 + price*2</code> mean $(3+\text{price})\times2$ or $3+(\text{price}\times2)$? The <b>parser</b> applies the language's <b>grammar</b>, a set of rules about how tokens can combine, and builds an <b>abstract syntax tree</b> (AST): a tree whose inner nodes are operations and whose leaves are names and numbers. Here the root is an assignment to <code>total</code>; its value is an Add node with children <code>3</code> and a Mul node (<code>price</code>, <code>2</code>). Multiplication sits <em>lower</em> in the tree, so it is computed first.</p>
<p>How does a parser get precedence right? A common technique, <b>recursive descent</b>, writes one function per level of the grammar: <code>expr</code> handles <code>+</code> and <code>-</code> and calls <code>term</code> for its operands; <code>term</code> handles <code>*</code> and <code>/</code> and calls <code>factor</code>; <code>factor</code> handles numbers, names and parenthesised sub-expressions, which call <code>expr</code> again. Because <code>term</code> runs inside <code>expr</code>, any multiplication is wrapped up into a single operand before the addition sees it. Parentheses work by restarting at the top level. Notice that the parentheses themselves vanish from the tree: the tree's shape <em>is</em> the grouping. Syntax errors (a missing bracket, a colon in the wrong place) are reported by the parser when no grammar rule fits.</p>
<p>Python lets you look:</p>
''' + C('''
import ast
print(ast.dump(ast.parse("total = 3 + price*2").body[0].value))
# BinOp(left=Constant(value=3), op=Add(),
#       right=BinOp(left=Name(id='price'), op=Mult(), right=Constant(value=2)))
''') + r'''

<h3>3. Meaning, IR and optimisation</h3>
<p><b>Semantic analysis</b> walks the tree to check meaning that grammar can't: is every name defined? Are types compatible (a statically typed language rejects adding a string to an integer here, before the program runs)? Then the compiler translates the tree into an <b>intermediate representation</b> (IR), a simple, machine-independent language of small steps, such as</p>
''' + C('''
t1 = price * 2
t2 = 3 + t1
total = t2
''') + r'''
<p>Many compilers share an IR; <b>LLVM IR</b> is used by Clang (C/C++), Rust, Swift, Julia and Numba. Most IRs use <b>SSA form</b> (static single assignment), where every variable is assigned exactly once, which makes it easy to see where each value comes from.</p>
<p><b>Optimisation</b> rewrites the IR into faster IR that computes the same results. <b>Constant folding</b> computes at compile time what is known at compile time: <code>y = 60*60*24</code> becomes <code>y = 86400</code>. <b>Dead-code elimination</b> removes computations whose results are never used. <b>Inlining</b> pastes a small function's body into its caller, removing call overhead and exposing more optimisations. <b>Loop-invariant code motion</b> moves a calculation that gives the same value every iteration out of the loop. <b>Vectorisation</b> turns a loop over single numbers into instructions that process 4, 8 or 16 numbers at once. Each is legal only if it can't change the program's observable behaviour, and proving that is most of the compiler's work.</p>
<p>Finally, <b>code generation</b> maps IR to the target's real instructions, choosing which values live in the processor's few fast registers.</p>

<h3>4. Compiled, interpreted, just-in-time</h3>
<p>An <b>ahead-of-time compiler</b> (C, Rust, Go, Fortran) runs all these stages once and saves a machine-code executable. Running it involves no translation at all, so it is fast, at the cost of a compile step after every edit.</p>
<p>An <b>interpreter</b> shares the front end (lexing, parsing) but then executes the program directly instead of producing machine code. CPython compiles your source to <b>bytecode</b>, instructions for an imaginary machine, and then a loop written in C, the <b>virtual machine</b>, reads each bytecode instruction and does what it says. <code>import dis; dis.dis(f)</code> shows the bytecode.</p>
<p>A <b>just-in-time (JIT) compiler</b> (JavaScript's V8, Julia, PyPy, Numba, JAX) compiles while the program runs, typically when a function is first called or becomes "hot". Its advantage is that it can see the actual types of the arguments and generate machine code specialised to them.</p>

<h3>5. Why a Python loop is slow</h3>
<p>Consider <code>a + b</code> inside a loop. In C, with both declared as doubles, the compiler emits one add instruction: under a nanosecond. In CPython, the bytecode <code>BINARY_OP (+)</code> must: fetch both objects; look up the type of <code>a</code>; find that type's add method; check that <code>b</code>'s type is compatible; unbox the two numbers; add them; allocate a new float object on the heap for the result; and update reference counts. That is dozens to hundreds of machine instructions, around 30 to 50 nanoseconds. The reason is not that the interpreter is badly written but that Python must decide <em>at every single step</em> what <code>+</code> means, because <code>a</code> could be an int, a string, a list or your own class, and could change type between iterations.</p>
<p>Numba removes exactly this cost. On the first call it looks at the argument types (say, a 2-D array of float64), infers the type of every variable in the function, translates it to LLVM IR with all types fixed, and lets LLVM optimise and compile it to machine code. That is the extra second on the first call. Later calls with the same types skip straight to the machine code.</p>
''' + C('''
from numba import njit

@njit
def pairwise_min_dist(x):          # x: (n, 3) float64 array
    n = x.shape[0]; best = 1e300
    for i in range(n):
        for j in range(i + 1, n):
            d = ((x[i] - x[j]) ** 2).sum()
            if d < best: best = d
    return best ** 0.5
''') + r'''
<p>NumPy gets its speed the other way: one Python call such as <code>a + b</code> on two arrays hands the whole loop to precompiled C, paying the interpreter's overhead once instead of once per element.</p>

<h3>6. ML compilers</h3>
<p>A neural network is a <b>computation graph</b>: a tree-like IR whose nodes are tensor operations (matrix multiply, add, activation function). <b>XLA</b> (used by JAX and TensorFlow), <b>TorchInductor</b> (behind <code>torch.compile</code>) and <b>TVM</b> apply the same ideas as a classical compiler to this graph. Their most important trick is <b>operator fusion</b>. Computing <code>relu(x @ w + b)</code> naively writes the product to GPU memory, reads it back to add <code>b</code>, writes again, reads again for the ReLU. Fused into one kernel, each element is computed and finished while it sits in fast on-chip memory, cutting memory traffic several-fold. Since most deep-learning operations are limited by memory bandwidth, not arithmetic, fusion often gives the biggest speedup. <b>Triton</b> lets you write custom GPU kernels in a Python-like language and compiles them.</p>

<h3>7. Build your own</h3>
<p>Writing a small calculator or Lisp interpreter (a tokenizer, a recursive-descent parser, and an evaluator that walks the tree) is one of the most instructive programming exercises there is; a working version fits in about 100 lines. For real grammars, parser generators such as Lark (Python) build the parser from a grammar file.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a tree-walking evaluator</b><p>Evaluate arithmetic expressions by walking Python's own AST.</p>
''' + C('''
import ast, operator as op
OPS = {ast.Add: op.add, ast.Sub: op.sub, ast.Mult: op.mul, ast.Div: op.truediv}

def ev(node, env):
    if isinstance(node, ast.Constant): return node.value
    if isinstance(node, ast.Name):     return env[node.id]
    if isinstance(node, ast.BinOp):
        return OPS[type(node.op)](ev(node.left, env), ev(node.right, env))
    raise SyntaxError("unsupported")

tree = ast.parse("3 + price*2", mode="eval").body
print(ev(tree, {"price": 5}))      # 13
''') + r'''
<p>The recursion mirrors the tree: to evaluate Add, evaluate both children first. The Mul subtree returns 10, then Add returns 13. This is exactly how a simple interpreter works.</p></div>

<div class="ex"><b>Example 2: optimising by hand like a compiler</b><p>Optimise: <code>for i in range(n): y[i] = x[i] * (2 * math.pi / 360); unused = i * i</code>.</p>
<p>Constant folding: <code>2*math.pi/360</code> becomes <code>0.017453...</code>. Loop-invariant code motion: it is computed once before the loop rather than $n$ times. Dead-code elimination: <code>unused</code> is never read, so it is removed. Vectorisation: the remaining loop is one multiply per element, which can process 8 doubles per instruction on a modern CPU.</p></div>

<div class="ex"><b>Example 3: estimating the speedup</b><p>The closest-pair loop for 10,000 points does $\frac{10^4\times(10^4-1)}{2}\approx5\times10^7$ distance computations of about 10 arithmetic operations each. Estimate pure Python versus compiled time.</p>
<p>Python: $5\times10^8$ operations at roughly 50 ns, about 25 s, plus array indexing overhead, so close to a minute. Compiled: about 1 ns per operation or less, around 0.5 s. A factor of about 100, matching the opening.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Timing the first call of a JIT-compiled function.</b> It includes compilation; time later calls.</p>
<p><b>Using objects Numba can't type</b> (dicts of mixed types, arbitrary classes). It either fails or falls back to slow mode; keep jitted code to arrays and numbers.</p>
<p><b>Writing element-wise Python loops over NumPy arrays.</b> You pay interpreter cost per element and lose NumPy's advantage.</p>
<p><b>Thinking "interpreted" means "no compilation".</b> CPython compiles to bytecode; the slowness is in executing bytecode with dynamic types.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>What does a lexer produce, and what does a parser produce from that?</li>
<li>Why do parentheses disappear from an abstract syntax tree?</li>
<li>Name three optimisations and say why each is safe.</li>
<li>What does CPython have to do for <code>a + b</code> that C doesn't, and why?</li>
<li>Why does operator fusion speed up neural networks even though it performs the same arithmetic?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Draw the AST for <code>2 * (x + 3)</code>.</p><details><summary>Show solution</summary><p>A Mul node with children Num(2) and Add(Name(x), Num(3)). Parentheses disappear: the tree structure encodes the grouping.</p></details></div>
<div class="prob"><p>What optimisation turns <code>y = 60 * 60 * 24</code> into <code>y = 86400</code>?</p><details><summary>Show solution</summary><p>Constant folding.</p></details></div>
<div class="prob"><p>Why does the first call to a Numba or <code>torch.compile</code>'d function take much longer than later calls?</p><details><summary>Show solution</summary><p>The first call triggers compilation for those input types; later calls reuse the compiled code.</p></details></div>
<div class="prob"><p>Tokenise <code>if n&gt;=10: print(n)</code>.</p><details><summary>Show solution</summary><p>KEYWORD(if) NAME(n) GE NUMBER(10) COLON NAME(print) LPAREN NAME(n) RPAREN (plus NEWLINE).</p></details></div>
<div class="prob"><p>Draw the AST for <code>a - b - c</code>, given that subtraction groups from the left. What would the other grouping compute for a=10, b=4, c=3?</p><details><summary>Show solution</summary><p>Sub(Sub(a, b), c), giving $(10-4)-3=3$. The other grouping, $10-(4-3)=9$, is wrong; the tree shape decides.</p></details></div>
<div class="prob"><p>A Numba function is called first with an integer array and then with a float array. How many compilations happen?</p><details><summary>Show solution</summary><p>Two: Numba compiles a separate specialised version for each combination of argument types.</p></details></div>
<div class="prob"><p>Which optimisation applies: <code>for i in range(n): z[i] = x[i] + len(names)</code>, where <code>names</code> doesn't change in the loop?</p><details><summary>Show solution</summary><p>Loop-invariant code motion: compute <code>len(names)</code> once before the loop.</p></details></div>
<div class="prob"><p>An unfused computation <code>y = relu(a + b)</code> on arrays of $10^8$ float32 values reads and writes each intermediate from GPU memory. Count bytes moved unfused and fused.</p><details><summary>Show solution</summary><p>Unfused: read a, b (800 MB), write a+b (400 MB), read it (400 MB), write y (400 MB): 2 GB. Fused: read a, b, write y: 1.2 GB, so 40% less traffic, and for a memory-bound operation about that much faster.</p></details></div>
</div>
''', ['d6-1', 'd6-11'])
