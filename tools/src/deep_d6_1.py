import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-1', 'Foundation', r'''
<p>Here are two pieces of code that do exactly the same arithmetic: they add up every number in a 10,000 × 10,000 grid. One goes along the rows, the other goes down the columns. Same additions, same answer, same number of steps. Yet on a typical laptop the row version finishes in about 0.1 s and the column version takes over a second. Nothing in the code explains the difference. The explanation lives in the hardware: in how a processor fetches data, how far away memory really is, and what it does while it waits. This lesson builds a computer up from switches to a modern multicore chip, so that "why is this slow?" becomes a question you can reason about instead of guess at.</p>

<h2>Core ideas</h2>

<h3>1. A program is numbers in memory</h3>
<p>Almost every computer follows the design described by John von Neumann in 1945. There is a <b>processor</b> (CPU) that carries out instructions, a <b>memory</b> that holds both the instructions and the data they work on, and <b>input/output</b> devices (keyboard, disk, network), all connected by wires called buses. The key idea is that instructions are themselves just numbers stored in memory. A program is a long list of numbers; to run it, the CPU reads them one at a time and does what each one says. That is why a computer can load a new program from disk and run it: it is just copying numbers into memory.</p>

<h3>2. From switches to arithmetic</h3>
<p>A transistor is a switch controlled by a voltage: on or off, 1 or 0. Wire a few together and you get <b>logic gates</b>. An AND gate outputs 1 only if both inputs are 1; an OR gate if either is; a XOR gate if exactly one is.</p>
<p>Gates can add. Add two single bits $a$ and $b$: $0+0=0$, $0+1=1$, $1+0=1$, $1+1=10_2$ (that is 2: write 0, carry 1). Look at the two output columns. The sum bit is 1 when exactly one input is 1: that is $a$ XOR $b$. The carry bit is 1 only when both are 1: that is $a$ AND $b$. Two gates make a one-bit adder. Chain 64 of them, passing each carry to the next, and you can add two 64-bit numbers. Similar circuits subtract, compare and shift. Together they form the <b>arithmetic logic unit</b> (ALU). Everything a computer does reduces to circuits like these, switching billions of times a second.</p>

<h3>3. The fetch, decode, execute cycle</h3>
<p>The CPU holds a few dozen tiny, very fast storage slots called <b>registers</b>. One special register, the <b>program counter</b> (PC), holds the memory address of the next instruction. The CPU repeats a single loop forever:</p>
<ol>
<li><b>Fetch:</b> read the instruction stored at the address in the PC.</li>
<li><b>Decode:</b> work out what it means: an addition, a memory load, a jump?</li>
<li><b>Execute:</b> the ALU does the arithmetic, or memory is read or written.</li>
<li><b>Advance:</b> move the PC to the next instruction, or, for a jump, to the target address.</li>
</ol>
<p>Here is a tiny program that adds up the numbers 1 to 3 in a loop, written in a simplified assembly language (each line is one instruction):</p>
''' + C('''
    MOV  r1, 3        ; r1 = counter
    MOV  r2, 0        ; r2 = running total
loop:
    ADD  r2, r2, r1   ; total += counter
    SUB  r1, r1, 1    ; counter -= 1
    JNZ  r1, loop     ; if counter != 0, jump back to loop
''') + r'''
<p>Trace it: $r2$ becomes 3, then 5, then 6; $r1$ becomes 2, 1, 0; at 0 the jump is not taken and the loop ends. Every <code>for</code> loop you write in Python, C or anything else is eventually turned into instructions like these. The set of instructions a CPU understands is its <b>instruction set architecture</b> (ISA): x86-64 in most PCs, ARM in phones and Apple laptops, and RISC-V, an open standard.</p>

<h3>4. Why memory is far away</h3>
<p>A 3 GHz processor has a clock that ticks every $\frac1{3\times10^9}\approx0.33$ ns. In that time, light travels about 10 cm, and electrical signals in chips go slower still. Main memory (RAM) is on separate chips several centimetres away, and reading it involves charging long wires and sensing tiny capacitors. A RAM access takes about 80 ns: roughly <b>240 clock cycles</b> during which the CPU could have done hundreds of additions. If the CPU had to wait for RAM on every instruction, it would spend more than 99% of its time idle.</p>
<p>The fix is a <b>memory hierarchy</b>: small, fast memories close to the processor, backed by bigger, slower ones further away.</p>
<table><tr><th>Level</th><th>Typical size</th><th>Latency (approx.)</th></tr>
<tr><td>Registers</td><td>a few hundred bytes</td><td>&lt; 1 ns</td></tr>
<tr><td>L1 cache</td><td>32–64 KB per core</td><td>~1 ns</td></tr>
<tr><td>L2 / L3 cache</td><td>MBs</td><td>3–15 ns</td></tr>
<tr><td>RAM</td><td>GBs</td><td>~80 ns</td></tr>
<tr><td>SSD</td><td>TBs</td><td>~50–100 µs</td></tr>
<tr><td>Network round trip (same region)</td><td></td><td>~0.5 ms</td></tr></table>
<p>Small memories are fast because they are physically close and simple to search; big memories are cheap per byte but far away. You cannot have both in one device, so you build a hierarchy.</p>
<!--fig-->

<h3>5. Why caches work: locality</h3>
<p>A <b>cache</b> keeps copies of recently used memory. It only helps if programs reuse data, and they do, in two ways:</p>
<ul>
<li><b>Temporal locality:</b> data used now is likely to be used again soon (a loop counter, a running total).</li>
<li><b>Spatial locality:</b> data <em>near</em> what was just used is likely to be used next (the next element of an array).</li>
</ul>
<p>To exploit spatial locality, memory is never fetched one number at a time. It is fetched in <b>cache lines</b> of 64 bytes, which is eight 8-byte numbers. The first access to a line is slow (a miss); the next seven are almost free (hits). Hardware <b>prefetchers</b> also notice when you walk through memory in order and fetch the next lines before you ask.</p>
<p>Now the opening puzzle is solved. In C, NumPy and most languages, a 2D grid is stored <b>row by row</b>: one row's numbers sit next to each other in memory. Summing along rows uses all eight numbers in each cache line and lets the prefetcher run ahead. Summing down columns jumps a whole row (80,000 bytes) between consecutive accesses, so each access lands in a different cache line and uses one number from it. Nearly every access is a miss. The same reasoning explains why NumPy arrays (contiguous numbers) beat Python lists (pointers to objects scattered across memory), and why a linked list is slow to traverse even though it does the same $O(n)$ work as an array.</p>
<!--fig-->

<h3>6. Doing several things at once: pipelining</h3>
<p>Think of laundry: washing takes 30 minutes, drying 30, folding 30. Doing four loads one after another takes 6 hours. But while load 1 is drying, load 2 can be washing. Once the pipeline is full, a load finishes every 30 minutes, and four loads take 3 hours.</p>
<p>CPUs do the same. Fetch, decode, execute and write-back are separate pieces of hardware, so while one instruction executes, the next is being decoded and the one after is being fetched. A 5-stage pipeline can finish one instruction per cycle even though each takes 5 cycles from start to finish. Modern chips have 15–20 stages and several pipelines side by side, completing 3–6 instructions per cycle.</p>
<!--fig-->
<p>Pipelines have a weakness: <b>branches</b>. At an <code>if</code> or a loop end, the CPU does not know which instruction comes next until the condition is computed, many stages later. Rather than stall, it <b>predicts</b> the outcome based on history (a loop that went round 999 times will probably go round again) and starts working on the guess. If the guess is right, nothing is lost. If wrong, it throws away the partly done work: a penalty of about 15–20 cycles. Predictors are right over 95% of the time on typical code, but data-dependent branches on random data can defeat them.</p>
<p>Two more tricks: <b>out-of-order execution</b> lets the CPU run later instructions that do not depend on a slow memory load while it waits; and <b>SIMD</b> (single instruction, multiple data) instructions apply one operation to a vector of 4, 8 or 16 numbers at once. NumPy's speed comes largely from SIMD and from avoiding cache misses.</p>

<h3>7. Why clock speeds stopped rising</h3>
<p>From the 1970s to about 2005, clock speeds rose from 1 MHz to 3 GHz. Then they stopped. The power a chip uses grows roughly as $P\propto CV^2f$: capacitance, voltage squared, frequency. Higher frequency needs higher voltage, so power, and heat, grow much faster than speed. Around 4 GHz, chips become too hot to cool cheaply. Since transistors kept getting smaller, manufacturers used the extra ones differently: more <b>cores</b> (several complete processors on one chip), bigger caches, and specialised hardware. A <b>GPU</b> has thousands of simple cores that all run the same instruction on different data. That is perfect for graphics and for neural networks (the same multiply-add on millions of numbers), and poor for branchy, sequential code. Performance now comes from parallelism and locality, which is why software has to be written with them in mind.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: counting the cost of cache misses</b><p>Sum $10^8$ eight-byte numbers stored contiguously, then the same numbers visited in random order. Assume a cache hit costs 1 ns and a miss 80 ns. Estimate both.</p>
<p><b>In order:</b> each 64-byte line holds 8 numbers, so there is one miss per 8 accesses: $\frac{10^8}8$ misses $\times80$ ns $=1$ s, plus $10^8$ hits $\times$ 1 ns $=0.1$ s. In practice the prefetcher hides most misses, bringing this close to 0.1 s.</p>
<p><b>Random order:</b> almost every access misses: $10^8\times80$ ns $=8$ s. Same arithmetic, roughly 10 to 80 times slower, purely because of where the data sits.</p></div>

<div class="ex"><b>Example 2: pipeline speed-up</b><p>A 5-stage pipeline, 1 ns per stage, runs 1000 instructions. Compare with no pipeline. Then suppose 20% of instructions are branches, 5% of those are mispredicted, and each miss costs 15 cycles.</p>
<p><b>No pipeline:</b> each instruction takes 5 ns: 5000 ns. <b>Pipeline:</b> 5 ns to fill, then one per ns: $5+999\approx1004$ ns, nearly 5× faster.</p>
<p><b>Mispredictions:</b> $1000\times0.2\times0.05=10$ misses, $\times15=150$ extra cycles. Total $\approx1154$ ns. Even a 5% miss rate costs 15%. On random data, where a branch is guessed right only half the time, the cost would be $100\times15=1500$ extra cycles: slower than having no pipeline. This is why "sort the data first" can speed up a loop full of <code>if</code>s.</p></div>

<div class="ex"><b>Example 3: tracing a program</b><p>Trace the loop in section 3 with $r1=4$ initially. How many instructions run in total?</p>
<p>Two setup instructions, then 3 per loop pass, 4 passes: $2+12=14$ instructions. The total ends as $4+3+2+1=10$. On a CPU that completes 4 instructions per cycle at 3 GHz, that is about 1 ns. Fetching one value from RAM takes 80 times longer.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Counting operations but not memory.</b> Two algorithms with the same number of steps can differ 10× or more in speed because of cache behaviour. Contiguous data and in-order access matter.</p>
<p><b>Assuming a faster clock means a faster computer.</b> Instructions per cycle, cache size, core count and memory bandwidth often matter more than GHz.</p>
<p><b>Expecting more cores to speed up any program.</b> A single-threaded program uses one core. Parallel speed-up has to be designed in.</p>
<p><b>Confusing latency and bandwidth.</b> Latency is how long the first byte takes; bandwidth is how many bytes per second flow after that. Many small random reads are latency-bound; one big sequential read is bandwidth-bound.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Explain, using cache lines, why summing a grid by rows is faster than by columns in a row-major language.</li>
<li>Why does a branch misprediction cost many cycles, and why do pipelines make this worse?</li>
<li>Build the truth table for one-bit addition and identify which gates produce the sum and carry.</li>
<li>Why did clock speeds stop rising around 2005, and what replaced them as the source of speed?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A CPU runs at 3 GHz. How many clock cycles pass during one 80 ns RAM access?</p><details><summary>Show solution</summary><p>$3\times10^9\times80\times10^{-9}=240$ cycles.</p></details></div>
<div class="prob"><p>Why does a linked list traverse more slowly than an array of the same length, even though both are $O(n)$?</p><details><summary>Show solution</summary><p>List nodes are scattered in memory, so each step is likely a cache miss and the prefetcher can't predict the next address. Array elements are contiguous: one miss brings in 8 of them and prefetching hides the rest.</p></details></div>
<div class="prob"><p>What does the program counter hold, and what changes it besides moving to the next instruction?</p><details><summary>Show solution</summary><p>The address of the next instruction to fetch. Jumps and branches, function calls and returns, and interrupts (e.g. from a device or the OS timer) change it.</p></details></div>
<div class="prob"><p>Why are GPUs good at training neural networks but poor at running a web server's request logic?</p><details><summary>Show solution</summary><p>Training is the same arithmetic applied to huge arrays, which suits thousands of simple cores running in lockstep. Request handling is branchy, sequential and latency-sensitive, which suits a few fast CPU cores with good branch prediction.</p></details></div>
<div class="prob"><p>A 64-byte cache line holds how many 4-byte floats? If you read every 16th float of a large array, what fraction of each fetched line do you use?</p><details><summary>Show solution</summary><p>16 floats per line. Every 16th float means one float per line: you use $\frac1{16}$ of the bytes you paid to fetch.</p></details></div>
<div class="prob"><p>A chip's power is $P\propto V^2f$. If raising $f$ by 20% requires raising $V$ by 10%, by how much does power rise?</p><details><summary>Show solution</summary><p>$1.1^2\times1.2=1.452$: about 45% more power (and heat) for 20% more speed.</p></details></div>
<div class="prob"><p>Show that the gates "$s=a$ XOR $b$, $c=a$ AND $b$" give the right answer for $1+1$ and $1+0$.</p><details><summary>Show solution</summary><p>$1+1$: XOR gives 0, AND gives 1, so carry 1 and sum 0: $10_2=2$ ✓. $1+0$: XOR gives 1, AND gives 0: $01_2=1$ ✓.</p></details></div>
<div class="prob"><p>A loop runs $10^9$ times with an <code>if</code> on random data, mispredicted 50% of the time at 15 cycles each, on a 3 GHz CPU. How much time do mispredictions cost? What simple change could remove most of it?</p><details><summary>Show solution</summary><p>$5\times10^8\times15=7.5\times10^9$ cycles $=2.5$ s. Sorting the data first makes the branch predictable (all "false" then all "true"), or the code can be rewritten without a branch (e.g. using arithmetic or a vectorised NumPy mask).</p></details></div>
</div>
''', [])
