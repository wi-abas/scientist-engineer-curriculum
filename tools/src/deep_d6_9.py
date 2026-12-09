import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-9', 'Core', r'''
<p>Here is a bug that has crashed real programs. You keep a pointer to the first element of a growable array, then append one more element. The array is full, so it moves itself to a bigger block of memory and frees the old one. Your pointer still points into the old block, which may now hold someone else's data. Reading through it gives garbage, or a crash, or a security hole, and only sometimes, depending on whether the array happened to be full. In C or C++ this compiles without a word. In Python it can't happen, because a garbage collector manages memory, at a cost in speed. <b>Rust</b> takes a third route: it refuses to compile the program, pointing at the exact line. Rust gives C-level speed with memory safety checked at compile time and no garbage collector, which is why it is increasingly used for fast scientific tools, embedded and robotics code, and Python extensions. This lesson explains the three rules that make that possible.</p>

<h2>Core ideas</h2>

<h3>1. Ownership: every value has one owner</h3>
<p>Recall from the memory-management lesson that heap memory must be freed exactly once, after its last use. Rust's answer is a rule the compiler checks: every value has exactly one <b>owner</b>, a variable, and when the owner goes out of scope (its enclosing block ends) the value is freed automatically. Assigning or passing a heap value to another variable <b>moves</b> ownership; the old variable can no longer be used.</p>
''' + C('''
let s = String::from("ACGT");   // s owns a heap-allocated string
let t = s;                      // ownership moves to t
// println!("{}", s);           // compile error: value moved
''') + r'''
<p>Why forbid using <code>s</code> after the move? If both <code>s</code> and <code>t</code> owned the string, both would free it at the end of the scope: a double free. If neither did, it would leak. With exactly one owner at a time, the compiler knows precisely where to insert the single free: at the end of <code>t</code>'s scope. No runtime bookkeeping is needed. (Small fixed-size values such as integers are simply copied instead of moved, since copying them is cheap and they own no heap memory.)</p>
<!--fig-->

<h3>2. Borrowing: lending without giving away</h3>
<p>Moving everything would be impractical: calling a function to count GC bases would take the sequence away from you. So Rust lets you <b>borrow</b>: create a <b>reference</b>, written <code>&amp;t</code>, that lets someone use the value without owning it. The compiler's <b>borrow checker</b> enforces one rule. At any moment, a value may have <em>either</em> any number of shared references <code>&amp;T</code> (read-only), <em>or</em> exactly one mutable reference <code>&amp;mut T</code> (read-write), never both.</p>
''' + C('''
fn gc_count(seq: &str) -> usize {
    seq.chars().filter(|c| *c == 'G' || *c == 'C').count()
}
let n = gc_count(&t);   // t is borrowed, still usable afterwards
''') + r'''
<p>Why this particular rule? Bugs need two ingredients at once: something reading data while something else changes it. Many readers alone are harmless; one writer alone is harmless. The rule forbids exactly the dangerous combination. It also guarantees that a reference can't outlive the value it points to, because the compiler tracks how long each reference is used (its <b>lifetime</b>) and rejects code where the owner could be freed first.</p>

<h3>3. The opening bug, caught</h3>
<p>Now the crash from the introduction, in Rust:</p>
''' + C('''
let mut v = vec![1, 2, 3];
let first = &v[0];       // shared borrow of v starts
v.push(4);               // needs a mutable borrow of v: ERROR
println!("{first}");     // shared borrow still in use here
''') + r'''
<p><code>push</code> might reallocate the vector, which is exactly what would leave <code>first</code> dangling. In borrow-checker terms, <code>push</code> needs <code>&amp;mut v</code> while the shared borrow <code>first</code> is still alive (it is used on the next line). Shared and mutable at once: rejected. Move the <code>println!</code> above the <code>push</code> and it compiles, because the shared borrow has ended. The same rule makes <b>data races</b> impossible in safe Rust: two threads can't both hold a mutable reference to the same data, so the lost-update counter bug can't compile either.</p>
<!--fig-->

<h3>4. No null: Option and Result</h3>
<p>Many languages let any reference be <code>null</code>, and forgetting to check causes the most common crash in Java and C#. Rust has no null. A value that might be absent has type <code>Option&lt;T&gt;</code>, which is either <code>Some(x)</code> or <code>None</code>, and the compiler won't let you use the <code>x</code> without handling the <code>None</code> case. Likewise, operations that can fail return <code>Result&lt;T, E&gt;</code>, either <code>Ok(value)</code> or <code>Err(error)</code>. Errors are ordinary values, not exceptions that fly past your code.</p>
''' + C('''
fn parse_reads(s: &str) -> Result<u64, std::num::ParseIntError> {
    let n: u64 = s.trim().parse()?;   // ? returns early with the Err
    Ok(n)
}
match parse_reads("1200") {
    Ok(n) => println!("{n} reads"),
    Err(e) => eprintln!("bad input: {e}"),
}
''') + r'''
<p>The <code>?</code> operator means "if this is an <code>Err</code>, return it from my function now; otherwise unwrap the value", which keeps error handling short. <code>match</code> must cover every possibility, so a forgotten case is a compile error rather than a crash in production. Data is modelled with <code>struct</code>s (records with named fields) and <code>enum</code>s (a value that is one of several variants, each possibly carrying data; <code>Option</code> and <code>Result</code> are enums). <b>Traits</b> define shared behaviour, like interfaces in other languages.</p>

<h3>5. Tooling and when to use Rust</h3>
<p><code>cargo</code> does everything: <code>cargo new</code> creates a project, <code>cargo build --release</code> compiles with optimisations, <code>cargo test</code> runs tests, <code>cargo clippy</code> lints. Libraries ("crates") come from crates.io. <b>PyO3</b> and <b>maturin</b> let you write Python modules in Rust; the Polars DataFrame library and the <code>uv</code> package manager are Rust inside.</p>
<p>Reach for Rust when Python is too slow and you'd otherwise use C or C++; for embedded and real-time systems where a garbage collector's pauses are unacceptable; and for concurrent services. The learning curve is steeper, because the compiler makes you think about ownership up front. The payoff is that whole classes of bugs, the ones that cause most security vulnerabilities in C and C++ code, can't occur once the program compiles.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: move or borrow?</b><p>Why does this fail, and what are two fixes?</p>
''' + C('''
fn total_len(v: Vec<String>) -> usize { v.iter().map(|s| s.len()).sum() }
let seqs = vec![String::from("AC"), String::from("GTA")];
let n = total_len(seqs);
println!("{}", seqs.len());    // error: seqs was moved
''') + r'''
<p>Passing <code>seqs</code> by value moved it into the function, which freed it on return. Fix 1 (better): borrow, with <code>fn total_len(v: &amp;[String])</code> and call <code>total_len(&amp;seqs)</code>. Fix 2: pass a copy with <code>seqs.clone()</code>, which costs a full duplicate.</p></div>

<div class="ex"><b>Example 2: Option instead of a sentinel</b><p>Return the position of the first ambiguous base 'N'.</p>
''' + C('''
fn first_n(s: &str) -> Option<usize> { s.find('N') }

match first_n("ACGNT") {
    Some(i) => println!("N at {i}"),     // prints: N at 3
    None => println!("no N"),
}
''') + r'''
<p>In C one would return -1 for "not found", and a caller who forgot to check would use -1 as an index. Here the type itself says the answer may be missing, and <code>match</code> forces both cases to be handled.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Cloning everything to silence the borrow checker.</b> It compiles, but wastes memory and hides design problems; usually you want a borrow.</p>
<p><b>Using <code>.unwrap()</code> everywhere.</b> It crashes on <code>None</code> or <code>Err</code>; handle the case or propagate with <code>?</code>.</p>
<p><b>Fighting the borrow checker</b> with complex webs of references. Restructure: shorter borrows, indices instead of references, or clear ownership.</p>
<p><b>Forgetting <code>--release</code></b> when timing. Debug builds can be 10 to 50 times slower.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does having exactly one owner let the compiler free memory without a garbage collector?</li>
<li>State the borrowing rule and explain which bug it prevents.</li>
<li>Why is <code>v.push(4)</code> rejected while a reference to <code>v[0]</code> is still in use?</li>
<li>How does <code>Option&lt;T&gt;</code> prevent null-pointer crashes?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why does this fail? <code>let mut v = vec![1]; let first = &amp;v[0]; v.push(2); println!("{first}");</code></p><details><summary>Show solution</summary><p><code>first</code> is a shared borrow still in use while <code>push</code> needs a mutable borrow. Pushing may reallocate the vector, leaving <code>first</code> dangling; Rust prevents it at compile time.</p></details></div>
<div class="prob"><p>Write a function returning the index of the first 'N' in a sequence, if any.</p><details><summary>Show solution</summary><p><code>fn first_n(s: &amp;str) -&gt; Option&lt;usize&gt; { s.find('N') }</code></p></details></div>
<div class="prob"><p>What's the difference between <code>String</code> and <code>&amp;str</code>?</p><details><summary>Show solution</summary><p><code>String</code> is an owned, growable heap string; <code>&amp;str</code> is a borrowed view into string data owned by someone else.</p></details></div>
<div class="prob"><p>After <code>let a = 5; let b = a;</code>, can you still use <code>a</code>? What about with <code>String</code> instead of an integer?</p><details><summary>Show solution</summary><p>Yes for the integer: it is copied, since it owns no heap memory. No for a <code>String</code>: it is moved, and <code>a</code> becomes unusable.</p></details></div>
<div class="prob"><p>Can you have two <code>&amp;mut</code> references to the same vector alive at once? Two <code>&amp;</code> references?</p><details><summary>Show solution</summary><p>Two mutable references: no. Two shared references: yes, any number, as long as no mutable one exists at the same time.</p></details></div>
<div class="prob"><p>Rewrite <code>let n: u64 = s.parse().unwrap();</code> inside a function so a bad input returns an error instead of crashing.</p><details><summary>Show solution</summary><p>Make the function return <code>Result&lt;u64, std::num::ParseIntError&gt;</code> and write <code>let n: u64 = s.parse()?;</code>, ending with <code>Ok(n)</code>.</p></details></div>
<div class="prob"><p>Why can't the lost-update counter race from the concurrency lesson be written in safe Rust?</p><details><summary>Show solution</summary><p>Two threads would each need a mutable reference to the same counter, which the borrow rules forbid. You must use a <code>Mutex</code> or an atomic type, which make the update safe.</p></details></div>
<div class="prob"><p>A function takes <code>v: Vec&lt;f64&gt;</code> just to compute its mean. What should the parameter type be, and why?</p><details><summary>Show solution</summary><p><code>v: &amp;[f64]</code>, a borrowed slice. The function only reads the data, so it shouldn't take ownership (which would free the vector) and it then accepts vectors, arrays and sub-slices alike.</p></details></div>
</div>
''', ['d6-6', 'd6-14'])
