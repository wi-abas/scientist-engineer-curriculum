import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-4', 'Foundation', r'''
<p>Almost all scientific computing, servers, clusters and cloud machines run Linux, and you'll drive them from a command line. Fluency in the shell lets you inspect huge files instantly, automate repetitive work and run jobs remotely.</p>
<h2>Core ideas</h2>
<h3>The file system and navigation</h3>
<p>One tree rooted at <code>/</code>. Your home is <code>~</code>. Paths are absolute (<code>/home/ana/data</code>) or relative (<code>../data</code>; <code>.</code> is here, <code>..</code> is up one).</p>
''' + C('''
pwd                  # where am I?
ls -lh               # list, long format, human-readable sizes
cd ~/projects/rnaseq
mkdir -p results/plots
cp raw.csv backup.csv; mv old.txt archive/; rm -i junk.tmp
''') + r'''
<h3>Looking at data</h3>
''' + C('''
head -n 5 reads.fastq        # first lines
tail -f train.log            # follow a growing log
less big.txt                 # scroll (q to quit)
wc -l samples.csv            # count lines
grep -c "ERROR" app.log      # count matching lines
cut -d, -f2,5 data.csv | sort | uniq -c | sort -rn | head
''') + r'''
<h3>Pipes and redirection: the Unix philosophy</h3>
<p>Small tools that do one thing, connected by pipes <code>|</code> that feed one program's output into the next. <code>&gt;</code> writes output to a file, <code>&gt;&gt;</code> appends, <code>2&gt;</code> redirects errors, <code>&lt;</code> reads input from a file. The last line above counts the most common values in column 2 of a CSV in one line, on files too big to open in a spreadsheet.</p>
<h3>Permissions</h3>
<p><code>ls -l</code> shows <code>-rwxr-x---</code>: read/write/execute for owner, group, others. <code>chmod +x script.sh</code> makes a script executable; <code>sudo</code> runs a command as administrator (use sparingly).</p>
<h3>Processes and remote work</h3>
''' + C('''
top / htop                   # what's running, CPU and memory
ps aux | grep python
kill 12345
ssh ana@cluster.example.org  # log in remotely
scp results.tar.gz ana@server:~/   # copy files over SSH
rsync -avz data/ server:data/      # sync, resumable
tmux                         # sessions that survive disconnects
''') + r'''
<h3>Environment and packages</h3>
<p><code>PATH</code> lists the directories searched for commands. <code>export VAR=value</code> sets environment variables. Packages come from <code>apt</code> (Debian/Ubuntu) or <code>dnf</code>; for scientific work, use conda/mamba or Python virtual environments so projects don't conflict.</p>
<h3>Searching and finding</h3>
<p><code>find . -name "*.csv" -mtime -7</code> (CSV files changed in the last week); <code>grep -rn "def train" src/</code> (search code recursively); <code>du -sh *</code> (what's using disk space).</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>How many reads are in a gzipped FASTQ file?</p>
<p>Each read takes 4 lines: <code>zcat sample.fastq.gz | wc -l</code> then divide by 4, or in one go: <code>echo $(( $(zcat sample.fastq.gz | wc -l) / 4 ))</code>.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Show the 10 largest files in the current directory tree.</p><details><summary>Show solution</summary><p><code>find . -type f -exec du -h {} + | sort -rh | head -10</code></p></details></div>
<div class="prob"><p>Save both the output and the errors of <code>python run.py</code> into <code>log.txt</code>.</p><details><summary>Show solution</summary><p><code>python run.py &gt; log.txt 2&gt;&amp;1</code></p></details></div>
<div class="prob"><p>Count unique values in the third tab-separated column of <code>genes.tsv</code>, skipping the header.</p><details><summary>Show solution</summary><p><code>tail -n +2 genes.tsv | cut -f3 | sort -u | wc -l</code></p></details></div>
<div class="prob"><p>What does <code>chmod 750 run.sh</code> mean?</p><details><summary>Show solution</summary><p>Owner rwx (7), group r-x (5), others nothing (0).</p></details></div>
</div>
''', ['d6-3'])

add('d6-5', 'Core', r'''
<p>Every API call, dataset download, remote GPU job and web app depends on networks. Understanding the layers lets you debug "it can't connect", reason about latency, and build distributed systems.</p>
<h2>Core ideas</h2>
<h3>The layered model</h3>
<table><tr><th>Layer</th><th>Job</th><th>Examples</th></tr>
<tr><td>Application</td><td>what programs say to each other</td><td>HTTP, DNS, SSH, SMTP</td></tr>
<tr><td>Transport</td><td>process-to-process delivery</td><td>TCP, UDP, QUIC</td></tr>
<tr><td>Network</td><td>routing between networks</td><td>IP (v4, v6)</td></tr>
<tr><td>Link</td><td>one hop on a physical medium</td><td>Ethernet, Wi-Fi</td></tr></table>
<p>Each layer wraps the one above in its own header, like envelopes inside envelopes.</p>
<h3>IP addresses and routing</h3>
<p>IPv4 addresses are 32 bits (192.168.1.10); IPv6 are 128 bits. Private ranges (10.x, 192.168.x) sit behind a router doing NAT. Routers forward packets hop by hop toward the destination using routing tables; packets of the same message may take different paths.</p>
<h3>TCP vs UDP</h3>
<p><b>TCP</b> gives a reliable, ordered byte stream: a three-way handshake to connect, acknowledgements and retransmission of lost packets, and congestion control that slows down when the network is busy. <b>UDP</b> just sends datagrams with no guarantees: lower latency, used for video calls, games and DNS. A <b>port</b> number (0–65535) identifies the program: 443 HTTPS, 22 SSH, 5432 PostgreSQL.</p>
<h3>DNS</h3>
<p>Turns names into addresses: your machine asks a resolver, which asks root servers, then <code>.org</code> servers, then the domain's own servers, caching along the way. "It's always DNS" is a well-earned joke among engineers.</p>
<h3>HTTP</h3>
<p>Request/response: a method (<code>GET</code>, <code>POST</code>, <code>PUT</code>, <code>DELETE</code>), a URL, headers, and an optional body. Responses carry a status code: 200 OK, 201 Created, 301 redirect, 400 bad request, 401/403 auth problems, 404 not found, 429 rate limited, 500 server error. <b>HTTPS</b> is HTTP inside TLS encryption, which also authenticates the server with certificates.</p>
<h3>Latency vs bandwidth</h3>
<p>Latency is delay (limited by the speed of light: Brussels to California is at least ~30 ms one way in fibre); bandwidth is throughput. Many small sequential requests are latency-bound, so batch them. Moving terabytes is bandwidth-bound; sometimes shipping disks is faster.</p>
<h3>Debugging tools</h3>
<p><code>ping</code> (reachability, latency), <code>traceroute</code> (the path), <code>dig</code>/<code>nslookup</code> (DNS), <code>curl -v</code> (see a full HTTP exchange), <code>ss -tlnp</code> (which ports are listening).</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Your script makes 1000 API calls one after another; each takes 100 ms round trip. How long, and how can you speed it up?</p>
<p>100 s, almost all waiting. Use connection reuse (HTTP keep-alive), send requests concurrently (async or a thread pool, within rate limits), or use a batch endpoint if one exists.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why does a video call use UDP rather than TCP?</p><details><summary>Show solution</summary><p>A late packet is useless; TCP would stall the stream retransmitting it. Better to skip it and keep going.</p></details></div>
<div class="prob"><p>What does a 404 vs a 503 tell you?</p><details><summary>Show solution</summary><p>404: the resource doesn't exist (your URL is wrong). 503: the server is temporarily unavailable (retry later).</p></details></div>
<div class="prob"><p>Transfer 1 TB over a 1 Gbit/s link. Minimum time?</p><details><summary>Show solution</summary><p>$8\times10^{12}/10^9=8000$ s ≈ 2.2 hours.</p></details></div>
<div class="prob"><p>You can <code>ping</code> a server by IP but not by name. What's broken?</p><details><summary>Show solution</summary><p>DNS resolution.</p></details></div>
</div>
''', ['d6-3'])

add('d6-8', 'Core', r'''
<p>JavaScript is the language of the web browser, and TypeScript is JavaScript with static types. You'll need them to build interactive tools, dashboards, lab-instrument UIs, and front ends for your models.</p>
<h2>Core ideas</h2>
<h3>Basics</h3>
''' + C('''
const genes = ["TP53", "MYC"];        // const: binding can't be reassigned
let count = 0;                        // let: block-scoped variable
const sample = { id: "S1", reads: 1.2e6 };   // object literal
const doubled = [1, 2, 3].map(x => x * 2);   // arrow function
const big = runs.filter(r => r.reads > 1e6).map(r => r.id);
console.log(`Sample ${sample.id} has ${sample.reads} reads`);
''') + r'''
<p>Use <code>===</code> (strict equality), never <code>==</code>, which coerces types (<code>"0" == 0</code> is true). Avoid <code>var</code>.</p>
<h3>The event loop and async</h3>
<p>JavaScript runs on a single thread with an <b>event loop</b>. Long tasks would freeze the page, so I/O is asynchronous: you start a request and handle the result later. Modern code uses <b>promises</b> and <code>async</code>/<code>await</code>:</p>
''' + C('''
async function loadSamples() {
  const res = await fetch("/api/samples");
  if (!res.ok) throw new Error(`HTTP ${res.status}`);
  return await res.json();
}
''') + r'''
<h3>The DOM</h3>
<p>The browser exposes the page as a tree of objects (the Document Object Model). JavaScript reads and changes it and reacts to events: <code>button.addEventListener("click", handler)</code>. Frameworks (React, Vue, Svelte) manage the DOM for you from a description of the UI as a function of state.</p>
<h3>TypeScript</h3>
''' + C('''
interface Sample { id: string; reads: number; tissue?: string }
function totalReads(samples: Sample[]): number {
  return samples.reduce((sum, s) => sum + s.reads, 0);
}
''') + r'''
<p>Types catch whole categories of bugs before running (typos in property names, passing a string where a number is expected) and make editors much smarter. TypeScript compiles to plain JavaScript.</p>
<h3>Outside the browser</h3>
<p>Node.js (and Deno, Bun) run JavaScript on servers and in command-line tools. npm hosts the package ecosystem. For data visualisation, D3, Plotly and Observable Plot are excellent.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What does <code>[1, 2, 3, 4].filter(x =&gt; x % 2).map(x =&gt; x * 10)</code> return?</p><details><summary>Show solution</summary><p><code>[10, 30]</code>.</p></details></div>
<div class="prob"><p>Why doesn't a slow <code>await fetch(...)</code> freeze the page?</p><details><summary>Show solution</summary><p><code>await</code> pauses only that async function; the event loop keeps handling other events until the response arrives.</p></details></div>
<div class="prob"><p>Write a TypeScript type for a gene with a symbol, a chromosome and an optional list of aliases.</p><details><summary>Show solution</summary><p><code>type Gene = { symbol: string; chrom: string; aliases?: string[] }</code></p></details></div>
<div class="prob"><p>What is <code>0.1 + 0.2</code> in JavaScript, and why?</p><details><summary>Show solution</summary><p><code>0.30000000000000004</code>. All JS numbers are IEEE 754 doubles.</p></details></div>
</div>
''', ['d6-6'])

add('d6-9', 'Core', r'''
<p>Rust is a systems language that gives C-level speed with memory safety guaranteed at compile time, no garbage collector required. It's increasingly used for high-performance scientific tools, embedded and robotics code, and fast Python extensions.</p>
<h2>Core ideas</h2>
<h3>Ownership</h3>
<p>Every value has exactly one owner. When the owner goes out of scope, the value is freed. Assigning or passing a value <b>moves</b> ownership:</p>
''' + C('''
let s = String::from("ACGT");
let t = s;              // ownership moves to t
// println!("{}", s);   // compile error: s no longer valid
''') + r'''
<h3>Borrowing</h3>
<p>Instead of moving, you can lend a reference. The rules, enforced by the compiler's <b>borrow checker</b>: any number of immutable references <code>&amp;T</code>, <em>or</em> exactly one mutable reference <code>&amp;mut T</code>, never both at once. This makes data races and use-after-free bugs impossible in safe Rust.</p>
''' + C('''
fn gc_count(seq: &str) -> usize {
    seq.chars().filter(|c| *c == 'G' || *c == 'C').count()
}
let n = gc_count(&t);   // t is borrowed, still usable afterwards
''') + r'''
<h3>Types and errors</h3>
<p>No null: optional values are <code>Option&lt;T&gt;</code> (<code>Some(x)</code> or <code>None</code>). Errors are values, <code>Result&lt;T, E&gt;</code>, and the <code>?</code> operator propagates them. <code>match</code> forces you to handle every case. Structs and enums model data; traits define shared behaviour (like interfaces).</p>
''' + C('''
fn parse_reads(s: &str) -> Result<u64, std::num::ParseIntError> {
    let n: u64 = s.trim().parse()?;
    Ok(n)
}
match parse_reads("1200") {
    Ok(n) => println!("{n} reads"),
    Err(e) => eprintln!("bad input: {e}"),
}
''') + r'''
<h3>Tooling</h3>
<p><code>cargo new</code>, <code>cargo build --release</code>, <code>cargo test</code>, <code>cargo clippy</code> (linting). Crates.io hosts libraries. PyO3 and maturin let you write Python modules in Rust; Polars is a Rust-built DataFrame library.</p>
<h3>When to use it</h3>
<p>When Python is too slow and you'd otherwise reach for C/C++; for embedded and real-time systems; for concurrent services. The learning curve is steeper because the compiler makes you think about lifetimes up front, but the payoff is code that, once it compiles, rarely crashes.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why does this fail? <code>let mut v = vec![1]; let first = &amp;v[0]; v.push(2); println!("{first}");</code></p><details><summary>Show solution</summary><p><code>first</code> is an immutable borrow still in use while <code>push</code> needs a mutable borrow. Pushing may reallocate the vector, leaving <code>first</code> dangling; Rust prevents it at compile time.</p></details></div>
<div class="prob"><p>Write a function returning the index of the first 'N' in a sequence, if any.</p><details><summary>Show solution</summary><p><code>fn first_n(s: &amp;str) -&gt; Option&lt;usize&gt; { s.find('N') }</code></p></details></div>
<div class="prob"><p>What's the difference between <code>String</code> and <code>&amp;str</code>?</p><details><summary>Show solution</summary><p><code>String</code> is an owned, growable heap string; <code>&amp;str</code> is a borrowed view into string data.</p></details></div>
</div>
''', ['d6-6', 'd6-14'])

add('d6-12', 'Core', r'''
<p>Object-oriented programming (OOP) organises code around objects that bundle data with the operations on it. Used well, it models a domain clearly (a <code>Robot</code> with <code>Joints</code>, an <code>Experiment</code> with <code>Samples</code>); used badly, it builds tangled hierarchies.</p>
<h2>Core ideas</h2>
<h3>Classes and objects</h3>
''' + C('''
class Sample:
    def __init__(self, sid: str, reads: int):
        self.sid = sid
        self.reads = reads

    def is_deep(self, threshold: int = 10_000_000) -> bool:
        return self.reads >= threshold

s = Sample("S1", 12_500_000)
s.is_deep()      # True
''') + r'''
<p>A class is a blueprint; an object is an instance with its own state. Methods take the instance as their first argument (<code>self</code>).</p>
<h3>The four pillars</h3>
<ul><li><b>Encapsulation:</b> keep internal state private behind methods, so invariants can't be broken from outside (a <code>BankAccount</code> can't go negative).</li>
<li><b>Abstraction:</b> expose what an object does, hide how.</li>
<li><b>Inheritance:</b> a subclass reuses and extends a parent (<code>class ServoJoint(Joint)</code>).</li>
<li><b>Polymorphism:</b> code that works with a <code>Sensor</code> works with any subclass: <code>for s in sensors: s.read()</code>.</li></ul>
<h3>Composition over inheritance</h3>
<p>Deep inheritance trees become fragile: change the parent and break children you forgot about. Prefer building objects from parts ("a Robot <em>has</em> Motors") over "is-a" chains. Inherit only for true substitutability (Liskov principle: a subclass must work anywhere the parent does).</p>
<h3>Python specifics</h3>
<p><code>@dataclass</code> generates <code>__init__</code>, <code>__repr__</code>, equality. <code>@property</code> for computed attributes. Dunder methods make objects work with built-ins: <code>__len__</code>, <code>__iter__</code>, <code>__add__</code>. Protocols and abstract base classes define interfaces.</p>
''' + C('''
from dataclasses import dataclass

@dataclass(frozen=True)
class Vec2:
    x: float
    y: float
    def __add__(self, o: "Vec2") -> "Vec2":
        return Vec2(self.x + o.x, self.y + o.y)
    @property
    def norm(self) -> float:
        return (self.x**2 + self.y**2) ** 0.5
''') + r'''
<h3>SOLID, briefly</h3>
<p>Single responsibility; open for extension, closed for modification; Liskov substitution; interface segregation (small interfaces); dependency inversion (depend on abstractions, which makes testing with fakes easy).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Design classes for a lab inventory: reagents with expiry dates, stored in freezers with capacities.</p><details><summary>Show solution</summary><p><code>Reagent(name, lot, expiry)</code> with <code>is_expired(today)</code>; <code>Freezer(id, capacity, items: list[Reagent])</code> with <code>add()</code> enforcing capacity and <code>expired()</code>. Composition: freezers contain reagents.</p></details></div>
<div class="prob"><p>Is <code>Square(Rectangle)</code> with independent <code>set_width</code>/<code>set_height</code> a good subclass?</p><details><summary>Show solution</summary><p>No: code expecting a rectangle where setting width leaves height unchanged breaks. Classic Liskov violation.</p></details></div>
<div class="prob"><p>Make the <code>Vec2</code> class support <code>len(v)</code> returning 2 and iteration <code>x, y = v</code>.</p><details><summary>Show solution</summary><p>Add <code>def __len__(self): return 2</code> and <code>def __iter__(self): yield self.x; yield self.y</code>.</p></details></div>
</div>
''', ['d6-7'])

add('d6-13', 'Core', r'''
<p>Functional programming builds programs from pure functions (same input, same output, no side effects) and immutable data. It makes code easier to test, reason about and parallelise, and its ideas run through NumPy, pandas, JAX, Spark and modern JavaScript.</p>
<h2>Core ideas</h2>
<h3>Pure functions and immutability</h3>
<p>A pure function depends only on its arguments and changes nothing outside itself. You can test it in isolation, cache it, and run it in parallel safely. Immutable data can't be changed after creation, so no other part of the program can surprise you by modifying it.</p>
<h3>Functions as values</h3>
<p>Functions can be passed, returned and stored. <b>Higher-order functions</b> take functions as arguments:</p>
''' + C('''
from functools import reduce
values = [3, 8, 1, 12]
squares = list(map(lambda x: x * x, values))
evens = list(filter(lambda x: x % 2 == 0, values))
total = reduce(lambda acc, x: acc + x, values, 0)
ranked = sorted(samples, key=lambda s: s.reads, reverse=True)
''') + r'''
<p><b>Map, filter, reduce</b> is the pattern behind MapReduce and Spark: map work across data in parallel, then reduce the results.</p>
<h3>Closures and composition</h3>
''' + C('''
def make_threshold(t):
    return lambda x: x >= t        # closure captures t

def compose(*fs):
    return lambda x: reduce(lambda acc, f: f(acc), fs, x)

pipeline = compose(str.strip, str.upper, lambda s: s.replace("U", "T"))
pipeline("  acgu ")   # 'ACGT'
''') + r'''
<h3>Declarative style</h3>
<p>Say <em>what</em> you want, not how to loop: <code>df.groupby("tissue")["tpm"].mean()</code> instead of nested loops with accumulators. SQL is declarative too.</p>
<h3>Recursion and laziness</h3>
<p>Functional languages favour recursion over loops. Lazy evaluation computes values only when needed: Python generators stream a 100 GB file line by line in constant memory.</p>
<h3>In machine learning</h3>
<p>JAX is explicitly functional: model parameters are passed in, not stored in objects, so transformations like <code>grad</code>, <code>jit</code> and <code>vmap</code> can be applied to any pure function. Its gradient of a function is just another function.</p>
<h3>Languages</h3>
<p>Haskell (pure), OCaml, F#, Clojure, Elixir. Rust, Scala, Kotlin, Swift and JavaScript borrow heavily. You don't need a pure language to benefit: write pure functions where you can and push side effects (I/O, randomness, plotting) to the edges.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Is <code>def f(x): print(x); return x * 2</code> pure?</p><details><summary>Show solution</summary><p>No: printing is a side effect. The return value is deterministic, but calling it changes the outside world.</p></details></div>
<div class="prob"><p>Use a comprehension or map/filter to get the lengths of sequences longer than 100.</p><details><summary>Show solution</summary><p><code>[len(s) for s in seqs if len(s) &gt; 100]</code>.</p></details></div>
<div class="prob"><p>Why are pure functions easy to parallelise?</p><details><summary>Show solution</summary><p>No shared mutable state, so calls can't interfere; order doesn't matter.</p></details></div>
<div class="prob"><p>Write a generator that yields lines of a file that start with "&gt;".</p><details><summary>Show solution</summary><p><code>def headers(path): with open(path) as f: yield from (l for l in f if l.startswith("&gt;"))</code></p></details></div>
</div>
''', ['d6-7'])

add('d6-14', 'Advanced', r'''
<p>Memory management decides when data is allocated and freed. Concurrency is about doing several things at once. Both are where the nastiest bugs live (leaks, crashes, race conditions, deadlocks) and where big performance wins come from.</p>
<h2>Core ideas</h2>
<h3>Stack and heap</h3>
<p>The <b>stack</b> holds function-call frames: local variables, return addresses. Allocation is just moving a pointer, very fast, freed automatically on return, but limited in size (deep recursion causes a stack overflow). The <b>heap</b> holds data with dynamic size or lifetime; allocating and freeing it is slower and must be managed.</p>
<h3>Three strategies</h3>
<ul><li><b>Manual</b> (C): <code>malloc</code>/<code>free</code>. Fast and flexible; bugs include leaks (forgot to free), use-after-free, double free, buffer overflows. These cause most security vulnerabilities in C/C++ software.</li>
<li><b>Garbage collection</b> (Java, Go, JavaScript, Python): the runtime finds unreachable objects and frees them. Python uses reference counting plus a cycle collector. Safe, but costs memory and occasional pauses.</li>
<li><b>Ownership</b> (Rust, and RAII in C++): the compiler inserts frees at the end of each owner's scope. Safe and no runtime cost.</li></ul>
<h3>Concurrency vs parallelism</h3>
<p><b>Concurrency:</b> structuring a program to handle many tasks that overlap in time (a server juggling 1000 connections). <b>Parallelism:</b> actually executing at the same instant on multiple cores. You can have concurrency on one core (interleaving) and parallelism without much concurrency (a vectorised matrix multiply).</p>
<h3>Race conditions</h3>
<p>Two threads run <code>count += 1</code> (read, add, write). If both read 5 before either writes, both write 6, and one increment is lost. The fix is <b>synchronisation</b>: a mutex (lock) around the critical section, atomic operations, or avoiding shared mutable state entirely by passing messages through queues.</p>
<p><b>Deadlock:</b> thread A holds lock 1 and waits for lock 2; thread B holds 2 and waits for 1. Prevent it by always acquiring locks in the same order.</p>
<h3>Models of concurrency</h3>
<ul><li><b>Threads + locks:</b> powerful, error-prone.</li>
<li><b>Message passing:</b> threads/processes communicate through channels (Go, Rust, Erlang, MPI in HPC).</li>
<li><b>async/await:</b> cooperative multitasking on one thread, ideal for I/O-heavy work like many network requests.</li>
<li><b>Data parallelism:</b> the same operation on chunks of data (GPU kernels, <code>multiprocessing.Pool.map</code>).</li></ul>
<h3>Python's GIL</h3>
<p>CPython's Global Interpreter Lock lets only one thread execute Python bytecode at a time (Python 3.13+ offers an experimental free-threaded build). So: threads for I/O-bound work; <code>multiprocessing</code> or <code>concurrent.futures.ProcessPoolExecutor</code> for CPU-bound Python; NumPy and PyTorch release the GIL inside their compiled code, so they parallelise anyway.</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Download 500 files and then compute a CPU-heavy statistic on each.</p>
<p>Downloads are I/O-bound: use <code>asyncio</code> or a <code>ThreadPoolExecutor</code> with ~20 workers. The statistics are CPU-bound: use a <code>ProcessPoolExecutor</code> with one worker per core, or vectorise with NumPy.</p></div>
''' + C('''
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
with ThreadPoolExecutor(max_workers=20) as ex:
    paths = list(ex.map(download, urls))
with ProcessPoolExecutor() as ex:
    results = list(ex.map(analyse, paths))
''') + r'''
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why might a recursive function on a 100,000-node linked structure crash in Python?</p><details><summary>Show solution</summary><p>Each call adds a stack frame; Python's recursion limit (~1000 by default) and the stack size are exceeded. Use iteration.</p></details></div>
<div class="prob"><p>Two threads each add 1 to a shared counter 1,000,000 times without a lock. Is the result always 2,000,000?</p><details><summary>Show solution</summary><p>Not guaranteed: lost updates can make it smaller. Protect it with a lock or use an atomic counter.</p></details></div>
<div class="prob"><p>Give the four conditions needed for deadlock.</p><details><summary>Show solution</summary><p>Mutual exclusion, hold and wait, no preemption, circular wait. Breaking any one prevents it.</p></details></div>
</div>
''', ['d6-3', 'd6-7'])
