import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-14', 'Advanced', r'''
<p>Two threads each add 1 to a shared counter a million times. Each line of code is obviously correct, the logic is trivial, and the answer should be 2,000,000. Run it and you might get 1,374,219; run it again and get 1,512,003. A different number every time, from a program with no randomness in it. Meanwhile a colleague's long-running analysis slowly eats all 64 GB of a server's memory and dies after nine hours, although it only ever holds a few hundred megabytes of data at once. Both bugs come from the same blind spot: not knowing where a program keeps its data, who is allowed to touch it, and when it is given back. This lesson explains how memory is handed out and reclaimed, and what really happens when several things run at once.</p>

<h2>Core ideas</h2>

<h3>1. The stack: memory that cleans itself up</h3>
<p>A running program has two main regions of memory for its data, and they work in completely different ways. The first is the <b>stack</b>. Each time a function is called, the program reserves a block at the top of the stack called a <b>frame</b>, holding that call's local variables and the address to return to. When the function returns, the frame is discarded. Because frames are created and destroyed in strict last-in, first-out order (the function called last always finishes first), allocation is just moving one pointer up, and freeing is moving it back down: a single instruction each, and nothing can be forgotten.</p>
<p>The cost of this simplicity is rigidity. Stack data lives only as long as its function call, and the stack is small (typically 1 to 8 MB). A recursive function on a 100,000-node structure creates 100,000 frames at once; at about 100 bytes each in C that is 10 MB, more than the stack holds, and the program crashes with a <b>stack overflow</b>. Python guards against this with a recursion limit of about 1000 calls.</p>

<h3>2. The heap: memory you must give back</h3>
<p>Data whose size isn't known in advance, or that must outlive the function that created it (a list returned to the caller, a loaded dataset), goes on the <b>heap</b>, a large pool from which blocks are handed out on request and returned in any order. An allocator must find a free block of the right size, which takes longer than bumping a pointer. The hard question is: who returns the block, and when? There are three answers.</p>
<p><b>Manual management</b> (C). You call <code>malloc(n)</code> to get $n$ bytes and <code>free(p)</code> to return them. It is fast and flexible, and it is the source of the worst bugs in computing: a <b>leak</b> (forgetting to free, so memory use only grows), <b>use-after-free</b> (reading a block after returning it, when it may already hold someone else's data), <b>double free</b> (corrupting the allocator's bookkeeping) and <b>buffer overflow</b> (writing past the end of a block into its neighbour). Microsoft and Google have each reported that about 70% of their serious security vulnerabilities are memory-safety bugs of these kinds.</p>
<p><b>Garbage collection</b> (Python, Java, Go, JavaScript). The runtime frees objects automatically once nothing can reach them. Python mainly uses <b>reference counting</b>: every object stores how many references point to it; assigning it to a variable adds 1, losing a reference subtracts 1, and at 0 it is freed immediately. Reference counting alone fails on cycles: if object A refers to B and B refers to A, both counts stay at 1 even when the rest of the program has forgotten them. So Python also runs a <b>cycle collector</b> now and then, which traces what is reachable from the program's variables and frees the rest. Garbage collection is safe, but costs extra memory and occasional pauses.</p>
<!--fig-->
<p><b>Ownership</b> (Rust, and RAII in C++). Every value has exactly one owner, a variable; when the owner goes out of scope, the compiler inserts the free automatically. The compiler checks the rules before the program runs, so you get the safety of garbage collection with the speed of manual management. The Rust lesson builds on this.</p>
<p>Note that garbage collection does not prevent all leaks. If your program keeps a reference to data it no longer needs (a cache dictionary that only grows, a list of every intermediate result), the data stays reachable and is never freed. That was the nine-hour crash in the opening.</p>

<h3>3. Concurrency versus parallelism</h3>
<p>Two words are often confused. <b>Concurrency</b> means structuring a program as several tasks whose lifetimes overlap: a server juggling 1000 connections, each waiting on the network most of the time. <b>Parallelism</b> means actually executing at the same instant on several processor cores. You can have concurrency on one core, by switching between tasks whenever one is waiting, and parallelism without much concurrency, as when one big matrix multiply is split across 16 cores. Concurrency is about <em>waiting</em> efficiently; parallelism is about <em>computing</em> faster.</p>
<p>A <b>process</b> is a running program with its own private memory. A <b>thread</b> is a stream of execution inside a process; all threads of a process share its heap. Sharing is convenient (no copying) and dangerous, as the next section shows.</p>
<!--fig-->

<h3>4. Race conditions: why the counter loses updates</h3>
<p>The line <code>count += 1</code> looks like one step, but the processor does three: <em>read</em> count from memory into a register, <em>add</em> 1, <em>write</em> the result back. The operating system can pause a thread between any two of them. Suppose count is 5:</p>
<table><tr><th>Time</th><th>Thread A</th><th>Thread B</th><th>count in memory</th></tr>
<tr><td>1</td><td>read 5</td><td></td><td>5</td></tr>
<tr><td>2</td><td></td><td>read 5</td><td>5</td></tr>
<tr><td>3</td><td>add, write 6</td><td></td><td>6</td></tr>
<tr><td>4</td><td></td><td>add, write 6</td><td>6</td></tr></table>
<p>Two increments happened; the counter went up by one. This is a <b>race condition</b>: the result depends on the timing of threads, which changes from run to run. That's why the opening program gave a different wrong answer each time, and why such bugs often vanish when you add a print statement (which changes the timing).</p>
<p>The fix is to make the read-add-write a <b>critical section</b> that only one thread can be inside at once. A <b>mutex</b> (mutual exclusion lock) does this: a thread must acquire the lock before entering and release it after; a second thread trying to acquire it waits. Alternatives are <b>atomic operations</b>, special processor instructions that perform read-add-write as one indivisible step, and, best of all, not sharing mutable state at all.</p>

<h3>5. Deadlock</h3>
<p>Locks create a new failure. Thread A holds lock 1 and waits for lock 2; thread B holds lock 2 and waits for lock 1. Each waits for the other forever: a <b>deadlock</b>. Deadlock needs four conditions at once: <b>mutual exclusion</b> (a resource can be held by only one thread), <b>hold and wait</b> (a thread keeps one lock while waiting for another), <b>no preemption</b> (locks can't be taken away), and <b>circular wait</b> (a cycle of threads each waiting for the next). Break any one and deadlock is impossible. The usual practical rule breaks circular wait: give every lock a fixed order and always acquire them in that order. If everyone takes lock 1 before lock 2, no cycle can form.</p>
<!--fig-->

<h3>6. Models of concurrency</h3>
<ul><li><b>Threads and locks:</b> powerful and error-prone, as above.</li>
<li><b>Message passing:</b> tasks share nothing and communicate by sending messages through queues or channels (Go, Erlang, Rust channels, MPI on clusters). A race can't occur on data only one task owns.</li>
<li><b>async/await:</b> cooperative multitasking on a single thread. A task runs until it reaches <code>await</code> (typically waiting for the network), then voluntarily hands control to another. Since switches happen only at known points, races are much rarer. Ideal for thousands of network requests.</li>
<li><b>Data parallelism:</b> the same operation applied independently to chunks of data (GPU kernels, <code>multiprocessing.Pool.map</code>). With no shared writes, there is nothing to race on.</li></ul>

<h3>7. Python's GIL</h3>
<p>CPython, the standard Python, has a <b>Global Interpreter Lock (GIL)</b>: only one thread executes Python bytecode at a time. It exists because reference counts are updated constantly and would otherwise need a lock on every object. Consequences: threads speed up <b>I/O-bound</b> work (downloads, database queries), because a thread waiting on the network releases the GIL; but they do not speed up <b>CPU-bound</b> pure-Python code. For that, use separate processes (<code>multiprocessing</code> or <code>ProcessPoolExecutor</code>), each with its own interpreter and GIL, at the cost of copying data between them. NumPy, PyTorch and other compiled libraries release the GIL inside their C code, so they run in parallel anyway. Python 3.13 and later offer an experimental free-threaded build without the GIL.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: fixing the counter</b><p>Make the two-thread counter reliable.</p>
''' + C('''
import threading
count = 0
lock = threading.Lock()

def work():
    global count
    for _ in range(1_000_000):
        with lock:          # acquire; released at end of block
            count += 1

ts = [threading.Thread(target=work) for _ in range(2)]
for t in ts: t.start()
for t in ts: t.join()
print(count)                # always 2000000
''') + r'''
<p>The lock makes the read-add-write indivisible with respect to the other thread. It is also slow: two million lock operations. Better: each thread counts in its own local variable and adds its total once at the end, so there is almost nothing shared.</p></div>

<div class="ex"><b>Example 2: download, then analyse</b><p>Download 500 files, then compute a CPU-heavy statistic on each.</p>
''' + C('''
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor
with ThreadPoolExecutor(max_workers=20) as ex:
    paths = list(ex.map(download, urls))
with ProcessPoolExecutor() as ex:          # one worker per core
    results = list(ex.map(analyse, paths))
''') + r'''
<p>Downloads are I/O-bound: threads wait on the network and release the GIL, so 20 threads give nearly 20 times the throughput. If each download takes 2 s, 500 take 1000 s one at a time, about 50 s with 20 threads. The statistics are CPU-bound: threads would queue on the GIL, so processes are used instead, one per core.</p></div>

<div class="ex"><b>Example 3: a leak in a garbage-collected language</b><p>A function caches every result in a module-level dict keyed by input. Over a long run with unique inputs, memory grows without limit. Why doesn't the garbage collector help?</p>
<p>Every cached value is still reachable from the dict, so it is not garbage. Fix: bound the cache, e.g. <code>functools.lru_cache(maxsize=1024)</code>, which evicts the least recently used entries, or clear it between batches.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Assuming <code>x += 1</code> is atomic.</b> It is a read, an add and a write; another thread can interleave.</p>
<p><b>Using threads to speed up CPU-bound Python.</b> The GIL serialises them; use processes or vectorise.</p>
<p><b>Acquiring locks in different orders</b> in different places: the classic recipe for deadlock.</p>
<p><b>Believing garbage collection prevents leaks.</b> Anything still referenced stays in memory.</p>
<p><b>Deep recursion on large inputs.</b> Convert to a loop with an explicit stack.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is stack allocation so fast, and why can't all data live on the stack?</li>
<li>Why does reference counting alone fail to free two objects that refer to each other?</li>
<li>Walk through the interleaving that makes two increments raise a counter by only one.</li>
<li>Which of the four deadlock conditions does "always lock in the same order" break?</li>
<li>Why do threads help download speed in Python but not number crunching?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why might a recursive function on a 100,000-node linked structure crash in Python?</p><details><summary>Show solution</summary><p>Each call adds a stack frame; Python's recursion limit (about 1000 by default) and the stack size are exceeded. Use iteration with an explicit stack or queue.</p></details></div>
<div class="prob"><p>Two threads each add 1 to a shared counter 1,000,000 times without a lock. Is the result always 2,000,000?</p><details><summary>Show solution</summary><p>No: lost updates from interleaved read-add-write can make it smaller. Protect it with a lock, use an atomic counter, or sum per-thread totals.</p></details></div>
<div class="prob"><p>Give the four conditions needed for deadlock.</p><details><summary>Show solution</summary><p>Mutual exclusion, hold and wait, no preemption, circular wait. Breaking any one prevents it.</p></details></div>
<div class="prob"><p>In the interleaving table, could the final count ever exceed the number of increments?</p><details><summary>Show solution</summary><p>No. Each write stores a value one more than something that was read; a lost update can only lose increments, never add extra ones. The result is between the correct value and much less.</p></details></div>
<div class="prob"><p>A = [] ; B = [A] ; A.append(B) ; del A, B. When is the memory freed in CPython?</p><details><summary>Show solution</summary><p>Not by reference counting: each list still has a count of 1 from the other. The cycle collector frees them at its next run.</p></details></div>
<div class="prob"><p>You must make 10,000 HTTP requests, each waiting 200 ms on the server. Estimate the time sequentially and with 50 threads.</p><details><summary>Show solution</summary><p>Sequential: $10^4\times0.2=2000$ s. With 50 concurrent requests: about $2000/50=40$ s, if the server and rate limits allow. The GIL is no obstacle because threads mostly wait.</p></details></div>
<div class="prob"><p>A pure-Python simulation runs 8 independent parameter settings, 10 minutes each, on an 8-core machine. Threads or processes? Expected time?</p><details><summary>Show solution</summary><p>Processes: the work is CPU-bound and threads would share one GIL (about 80 min). Eight processes run truly in parallel: about 10 min.</p></details></div>
<div class="prob"><p>Thread 1 locks <code>accounts[a]</code> then <code>accounts[b]</code> to transfer money; thread 2 transfers in the opposite direction at the same time. What can go wrong and how do you fix it?</p><details><summary>Show solution</summary><p>Deadlock: thread 1 holds a and waits for b, thread 2 holds b and waits for a. Fix: always lock the account with the smaller ID first, whatever the transfer direction.</p></details></div>
</div>
''', ['d6-3', 'd6-7'])
