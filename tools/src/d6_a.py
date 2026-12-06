import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-1', 'Foundation', r'''
<p>Knowing what actually happens inside a computer explains why some code is a thousand times faster than other code that looks similar, and it's the foundation for embedded systems, GPUs and high-performance computing.</p>
<h2>Core ideas</h2>
<h3>The von Neumann model</h3>
<p>A computer has a <b>CPU</b> that executes instructions, <b>memory</b> that holds both instructions and data, and <b>I/O</b> devices, linked by buses. A program is just a list of instructions stored in memory.</p>
<h3>The fetch–decode–execute cycle</h3>
<ol><li><b>Fetch:</b> read the instruction at the address in the program counter (PC).</li>
<li><b>Decode:</b> work out what it means (add? load? jump?).</li>
<li><b>Execute:</b> the ALU does arithmetic or logic, or memory is read or written.</li>
<li>Update the PC (next instruction, or a jump target) and repeat, billions of times a second.</li></ol>
<p>Instructions are simple: <code>LOAD r1, [addr]</code>, <code>ADD r1, r2, r3</code>, <code>CMP</code>, <code>JUMP if zero</code>. Every Python loop ultimately becomes millions of these. The set of instructions a CPU understands is its <b>instruction set architecture</b> (ISA): x86-64 in most PCs, ARM in phones, Apple Silicon and many servers, and RISC-V, an open standard.</p>
<h3>Registers, cache and memory: the hierarchy</h3>
<table><tr><th>Level</th><th>Size</th><th>Latency (approx.)</th></tr>
<tr><td>Registers</td><td>~100s of bytes</td><td>&lt; 1 ns</td></tr>
<tr><td>L1 cache</td><td>32–64 KB per core</td><td>~1 ns</td></tr>
<tr><td>L2 / L3 cache</td><td>MBs</td><td>3–15 ns</td></tr>
<tr><td>RAM</td><td>GBs</td><td>~80 ns</td></tr>
<tr><td>SSD</td><td>TBs</td><td>~50–100 µs</td></tr>
<tr><td>Network round trip (same region)</td><td></td><td>~0.5 ms</td></tr></table>
<p>A RAM access costs about 100 instructions' worth of time. Caches work because programs show <b>locality</b>: they reuse recent data (temporal) and nearby data (spatial). Memory is fetched in 64-byte cache lines, so walking an array in order is fast and jumping randomly through memory is slow. This single fact explains why NumPy arrays beat Python lists and why matrix code loops in a particular order.</p>
<h3>Making it fast: pipelining, prediction, parallelism</h3>
<ul><li><b>Pipelining:</b> overlap stages of successive instructions like an assembly line.</li>
<li><b>Branch prediction:</b> guess which way an <code>if</code> goes to keep the pipeline full; a wrong guess costs ~15 cycles.</li>
<li><b>Out-of-order execution:</b> run independent instructions while waiting for memory.</li>
<li><b>SIMD:</b> one instruction on a vector of numbers (AVX, NEON). NumPy uses this.</li>
<li><b>Multiple cores</b>, each with its own pipeline; and <b>GPUs</b> with thousands of simple cores for data-parallel work.</li></ul>
<p>Clock speeds stalled around 2005 (power and heat), so performance now comes from parallelism and specialised hardware (GPUs, TPUs, neural engines).</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Why does summing a 2D C array row by row run several times faster than column by column?</p>
<p>C stores arrays row-major: elements of a row are adjacent. Row-wise access uses every value in each 64-byte cache line; column-wise access jumps a whole row's length each step and uses one value per line, so almost every access misses the cache.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A CPU runs at 3 GHz. How many clock cycles pass during one 80 ns RAM access?</p><details><summary>Show solution</summary><p>$3\times10^9\times80\times10^{-9}=240$ cycles.</p></details></div>
<div class="prob"><p>Why does a linked list traverse slower than an array of the same length, even though both are $O(n)$?</p><details><summary>Show solution</summary><p>List nodes are scattered in memory, so each step is likely a cache miss; array elements are contiguous and prefetched.</p></details></div>
<div class="prob"><p>What does the program counter hold, and what changes it besides normal sequential execution?</p><details><summary>Show solution</summary><p>The address of the next instruction. Jumps, branches, function calls/returns and interrupts change it.</p></details></div>
<div class="prob"><p>Why are GPUs good at training neural networks but poor at running a web server's request logic?</p><details><summary>Show solution</summary><p>Training is the same arithmetic on huge arrays (data-parallel). Request handling is branchy, sequential and latency-sensitive, which suits a few fast CPU cores.</p></details></div>
</div>
''')

add('d6-2', 'Foundation', r'''
<p>Computers store everything as bits. Knowing how numbers, text and images are encoded explains overflow bugs, floating-point surprises, file formats, colour codes and network protocols.</p>
<h2>Core ideas</h2>
<h3>Positional number systems</h3>
<p>Decimal 347 means $3\cdot10^2+4\cdot10+7$. Binary uses base 2: $1011_2=8+0+2+1=11$. Hexadecimal uses base 16 (digits 0–9, A–F): $\text{2F}_{16}=2\cdot16+15=47$. One hex digit is exactly 4 bits, so hex is a compact way to write binary: $1010\,1101_2=\text{AD}_{16}$.</p>
<div class="viz" data-viz="binary"></div>
<p>Convert decimal to binary by repeated division by 2, reading remainders bottom-up. Units: 8 bits = 1 byte; $2^{10}=1024$ bytes = 1 KiB.</p>
<h3>Integers</h3>
<p>$n$ bits store $2^n$ values. Unsigned 8-bit: 0–255. Signed integers use <b>two's complement</b>: to negate, invert all bits and add 1. An 8-bit signed integer covers −128 to 127. The beauty: addition hardware works unchanged for negative numbers.</p>
<p><b>Overflow:</b> 127 + 1 in int8 wraps to −128. Real disasters: the Ariane 5 rocket (1996) self-destructed after a 64-bit float was converted into a 16-bit integer that overflowed. Python's integers are arbitrary precision, but NumPy's are fixed-width and wrap silently.</p>
<h3>Floating point</h3>
<p>IEEE 754 stores $\pm m\times2^e$: a sign bit, an exponent and a mantissa. Float64 gives about 16 significant digits; float32 about 7; float16/bfloat16 about 3, popular in ML. There are special values: $\pm\infty$, NaN (not a number, and NaN ≠ NaN), and −0. See the numerical analysis lesson for consequences.</p>
<h3>Text</h3>
<p>ASCII maps 128 characters to 7-bit codes ('A' = 65). <b>Unicode</b> assigns a code point to every character in every script (over 150,000), and <b>UTF-8</b> encodes them in 1–4 bytes, ASCII-compatible. Always know your encoding: "mojibake" (é showing as Ã©) is UTF-8 bytes read as Latin-1.</p>
<h3>Bitwise operations</h3>
<p><code>&amp;</code> (AND), <code>|</code> (OR), <code>^</code> (XOR), <code>~</code> (NOT), <code>&lt;&lt;</code> and <code>&gt;&gt;</code> (shift). <code>x &lt;&lt; 3</code> multiplies by 8. Masks extract fields: <code>(rgb &gt;&gt; 8) &amp; 0xFF</code> pulls the green channel from a 24-bit colour. Used constantly in embedded code, networking and graphics. XOR is its own inverse, which is why it appears in checksums and ciphers.</p>
<h3>Everything else is encoding too</h3>
<p>A colour <code>#1A7F5C</code> is three bytes. A pixel image is an array of such bytes; a sound file is a sequence of amplitude samples; DNA can be packed at 2 bits per base. <b>Endianness</b> is the byte order of multi-byte numbers: little-endian (x86, ARM) stores the least significant byte first; network protocols use big-endian.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Convert 200 to binary and hex.</p><details><summary>Show solution</summary><p>$200=128+64+8=11001000_2=\text{C8}_{16}$.</p></details></div>
<div class="prob"><p>What is −5 in 8-bit two's complement?</p><details><summary>Show solution</summary><p>5 = 00000101 → invert 11111010 → +1 = 11111011 (0xFB).</p></details></div>
<div class="prob"><p>How many distinct values fit in 32 bits? What's the largest signed int32?</p><details><summary>Show solution</summary><p>$2^{32}\approx4.29\times10^9$. Max signed $2^{31}-1=2{,}147{,}483{,}647$.</p></details></div>
<div class="prob"><p>An RGB image is 4000×3000 pixels at 8 bits per channel. Uncompressed size?</p><details><summary>Show solution</summary><p>$4000\cdot3000\cdot3=36$ MB.</p></details></div>
<div class="prob"><p>Compute <code>0b1100 ^ 0b1010</code> and <code>0x0F &amp; 0x3C</code>.</p><details><summary>Show solution</summary><p>0b0110 = 6. 0x0C = 12.</p></details></div>
</div>
''', ['d6-1'])

add('d6-3', 'Core', r'''
<p>The operating system (OS) is the software that manages hardware and lets many programs share one machine safely. Understanding processes, memory and files makes you better at debugging, running long experiments, and using servers and clusters.</p>
<h2>Core ideas</h2>
<h3>What the OS does</h3>
<ul><li><b>Abstraction:</b> files instead of disk sectors, processes instead of raw CPU, sockets instead of network cards.</li>
<li><b>Resource sharing:</b> schedules CPU time and divides memory among programs.</li>
<li><b>Protection:</b> one program can't read another's memory or crash the system.</li></ul>
<p>The <b>kernel</b> runs in a privileged mode with full hardware access. Your programs run in user mode and ask the kernel for services through <b>system calls</b>: <code>open</code>, <code>read</code>, <code>write</code>, <code>fork</code>, <code>exec</code>, <code>mmap</code>.</p>
<h3>Processes and threads</h3>
<p>A <b>process</b> is a running program with its own address space, open files and at least one thread. A <b>thread</b> is a sequence of execution within a process; threads in one process share memory. Each process has a PID; on Linux, new processes are created with <code>fork</code> (copy myself) then <code>exec</code> (become a different program).</p>
<p>States: running, ready (waiting for CPU), blocked (waiting for I/O), terminated. The <b>scheduler</b> switches between ready processes many times a second (a context switch), giving the illusion that everything runs at once.</p>
<h3>Virtual memory</h3>
<p>Each process sees its own private address space. The OS and the CPU's memory management unit translate virtual addresses to physical RAM in 4 KB <b>pages</b>. Benefits: isolation, programs larger than RAM (pages swapped to disk), shared libraries loaded once, and memory-mapped files. Touching a page that isn't in RAM triggers a <b>page fault</b>; heavy swapping ("thrashing") makes a machine crawl. When your analysis suddenly slows to a halt on a big dataset, check whether you've run out of RAM.</p>
<h3>Files and I/O</h3>
<p>The file system organises bytes into files and directories with permissions. On Unix, "everything is a file": devices, pipes and sockets are read and written with the same calls. Each process has <b>file descriptors</b> 0, 1, 2 = stdin, stdout, stderr, which the shell can redirect.</p>
<h3>Signals and process control</h3>
<p>Signals are asynchronous notifications: <code>SIGINT</code> (Ctrl-C), <code>SIGTERM</code> (polite stop), <code>SIGKILL</code> (forced, can't be caught). Tools: <code>ps</code>, <code>top</code>/<code>htop</code>, <code>kill</code>, <code>nohup</code>, <code>tmux</code> (keep jobs alive after you disconnect).</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>You start a 10-hour training run over SSH and your laptop sleeps. What happens, and how do you avoid it?</p>
<p>Closing the SSH session sends SIGHUP to its child processes, which kills the run. Start it inside <code>tmux</code> (reattach later), or with <code>nohup python train.py &gt; log.txt 2&gt;&amp;1 &amp;</code>, or submit it to a job scheduler such as Slurm on a cluster.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Two threads and two processes both want to share a large array. Which is easier, and what's the risk?</p><details><summary>Show solution</summary><p>Threads share memory directly; processes need shared memory or message passing. The risk with threads is race conditions without synchronisation.</p></details></div>
<div class="prob"><p>Why can't a buggy user program overwrite the kernel's memory?</p><details><summary>Show solution</summary><p>Virtual memory maps only its own pages; kernel pages are marked privileged, so access traps to the OS, which kills the process (segmentation fault).</p></details></div>
<div class="prob"><p>What's the difference between SIGTERM and SIGKILL?</p><details><summary>Show solution</summary><p>SIGTERM can be caught so the program can save state and clean up; SIGKILL can't be caught or ignored.</p></details></div>
<div class="prob"><p>A machine has 16 GB of RAM and your Python process uses 20 GB. What happens?</p><details><summary>Show solution</summary><p>Pages swap to disk and everything slows drastically; if swap runs out, the OOM killer terminates a process.</p></details></div>
</div>
''', ['d6-1'])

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

add('d6-6', 'Foundation', r'''
<p>Programming is writing precise instructions that turn inputs into outputs. A handful of concepts are shared by every language; learn them once and switching languages is mostly syntax.</p>
<h2>Core ideas</h2>
<h3>Values, types and variables</h3>
<p>Programs manipulate values of different types: integers, floats, booleans, strings, and collections (lists, dictionaries). A variable is a name bound to a value. Languages differ in whether types are checked before running (<b>static</b>: Rust, Java, TypeScript) or while running (<b>dynamic</b>: Python, JavaScript).</p>
<h3>Control flow</h3>
''' + C('''
for sample in samples:            # iteration
    if sample.quality < 30:       # selection
        continue
    total += sample.reads
while error > tolerance:          # repeat until a condition
    x = update(x)
''') + r'''
<p>Sequence, selection and iteration are enough to express any computation (the structured programming theorem).</p>
<h3>Functions</h3>
<p>Functions package a computation with a name, inputs (parameters) and an output (return value). Good functions do one thing, have a clear name, and avoid hidden side effects. They let you test pieces independently and reuse them. A function that calls itself is <b>recursive</b>; each call needs a base case.</p>
<h3>Decomposition and abstraction</h3>
<p>The real skill: break a problem into parts small enough to solve, and hide details behind interfaces. Write the top level first in plain words, then turn each line into a function.</p>
<h3>State and mutability</h3>
<p>Some values can be changed in place (lists), others can't (strings, tuples). Mutable shared state is the source of many bugs: two names pointing at the same list will both "see" a change.</p>
<h3>Errors</h3>
<p>Syntax errors stop the program from running; runtime errors (exceptions) happen during execution; logic errors give wrong answers silently, and they're the dangerous ones in science. Handle expected failures explicitly (missing file, bad input), and let unexpected ones crash loudly with a clear message.</p>
<h3>How to get good</h3>
<ul><li>Read error messages fully, bottom line first.</li>
<li>Run small pieces often. Print intermediate values. Use a debugger.</li>
<li>Write tests for things that matter.</li>
<li>Read other people's good code.</li>
<li>Build real projects: the curriculum's "implement it" rule is how programming sticks.</li></ul>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Design a program to find the GC content of every sequence in a file and report the highest.</p>
<p>Decompose: (1) read sequences; (2) compute GC fraction of one sequence; (3) loop and track the max; (4) print. Step 2 alone: count G and C, divide by length, guard against empty sequences. Each step becomes a small, testable function.</p></div>
''' + C('''
def gc_content(seq: str) -> float:
    if not seq:
        return 0.0
    seq = seq.upper()
    return (seq.count("G") + seq.count("C")) / len(seq)
''') + r'''
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Write pseudocode to return the second-largest number in a list.</p><details><summary>Show solution</summary><p>Track <code>first</code> and <code>second</code> starting at −∞. For each x: if x &gt; first, set second = first, first = x; elif first &gt; x &gt; second, set second = x. Return second. One pass, $O(n)$.</p></details></div>
<div class="prob"><p>Write a recursive function for $n!$. What's the base case?</p><details><summary>Show solution</summary><p><code>def fact(n): return 1 if n &lt;= 1 else n * fact(n - 1)</code>. Base case $n\le1$.</p></details></div>
<div class="prob"><p>After <code>a = [1, 2]; b = a; b.append(3)</code>, what is <code>a</code>? Why?</p><details><summary>Show solution</summary><p><code>[1, 2, 3]</code>. Both names refer to the same list object. Use <code>b = a.copy()</code> for an independent copy.</p></details></div>
<div class="prob"><p>Why are silent logic errors more dangerous than crashes in scientific code?</p><details><summary>Show solution</summary><p>A crash gets noticed and fixed; a wrong number can end up in a paper. Tests, assertions and sanity checks against known cases guard against it.</p></details></div>
</div>
''')

add('d6-7', 'Foundation', r'''
<p>Python is the main language of scientific computing and AI: readable, huge library ecosystem (NumPy, pandas, PyTorch, Biopython), and good at gluing fast compiled code together. It's the language this curriculum asks you to implement things in.</p>
<h2>Core ideas</h2>
<h3>Core syntax</h3>
''' + C('''
x = 42                      # int
name = "BRCA1"              # str
ok = True                   # bool
genes = ["TP53", "MYC"]     # list (mutable, ordered)
point = (3.0, 4.0)          # tuple (immutable)
counts = {"A": 10, "T": 7}  # dict (key -> value)
seen = {"A", "T"}           # set (unique items)

for i, g in enumerate(genes):
    print(f"{i}: {g}")       # f-strings for formatting
''') + r'''
<p>Indentation defines blocks. Everything is an object, and variables are names pointing to objects.</p>
<h3>Idiomatic Python</h3>
''' + C('''
squares = [x**2 for x in range(10) if x % 2 == 0]     # list comprehension
lengths = {g: len(g) for g in genes}                   # dict comprehension
total = sum(r.reads for r in runs)                     # generator expression
for a, b in zip(xs, ys): ...                           # iterate in parallel
with open("data.txt") as f:                            # file closed automatically
    lines = [line.rstrip() for line in f]
''') + r'''
<h3>Functions and modules</h3>
''' + C('''
def normalize(values: list[float], *, eps: float = 1e-9) -> list[float]:
    """Scale values to sum to 1."""
    s = sum(values) + eps
    return [v / s for v in values]
''') + r'''
<p>Type hints document intent and let tools check your code. Put reusable code in modules (<code>.py</code> files) and import them. Use <code>if __name__ == "__main__":</code> for script entry points.</p>
<h3>Classes, exceptions, and the standard library</h3>
<p>Classes bundle data and behaviour (<code>@dataclass</code> removes boilerplate). Handle errors with <code>try</code>/<code>except</code>. Learn the standard library: <code>pathlib</code>, <code>collections</code> (<code>Counter</code>, <code>defaultdict</code>), <code>itertools</code>, <code>json</code>, <code>csv</code>, <code>re</code>, <code>argparse</code>, <code>logging</code>.</p>
<h3>Performance: why NumPy</h3>
<p>Python itself is slow (an interpreted loop costs ~50–100 ns per iteration). The trick is <b>vectorisation</b>: express work as operations on whole arrays, which run in compiled C. <code>np.sum(a * b)</code> on a million elements is roughly 100× faster than a Python loop. For the remaining hot loops: Numba, Cython, or Rust extensions.</p>
<h3>Environments</h3>
<p>Each project gets its own environment (<code>python -m venv .venv</code>, or conda/mamba, or <code>uv</code>) with pinned dependencies in <code>requirements.txt</code> or <code>pyproject.toml</code>, so results are reproducible.</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Count k-mers (substrings of length k) in a DNA sequence.</p></div>
''' + C('''
from collections import Counter

def kmer_counts(seq: str, k: int) -> Counter:
    return Counter(seq[i:i+k] for i in range(len(seq) - k + 1))

kmer_counts("ATGATGA", 3).most_common(2)   # [('ATG', 2), ('TGA', 2)]
''') + r'''
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Write a one-liner returning the reverse complement of a DNA string.</p><details><summary>Show solution</summary><p><code>s[::-1].translate(str.maketrans("ACGT", "TGCA"))</code></p></details></div>
<div class="prob"><p>What's wrong with <code>def add(x, items=[]): items.append(x); return items</code>?</p><details><summary>Show solution</summary><p>The default list is created once and shared between calls, so it keeps growing. Use <code>items=None</code> and create a new list inside.</p></details></div>
<div class="prob"><p>Group a list of (gene, sample, value) tuples into a dict mapping gene → list of values.</p><details><summary>Show solution</summary><p><code>d = defaultdict(list)</code>; <code>for g, s, v in rows: d[g].append(v)</code>.</p></details></div>
<div class="prob"><p>Rewrite <code>total = 0; for i in range(len(a)): total += a[i] * b[i]</code> with NumPy.</p><details><summary>Show solution</summary><p><code>total = np.dot(a, b)</code> (or <code>a @ b</code>).</p></details></div>
</div>
''', ['d6-6'])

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

add('d6-10', 'Core', r'''
<p>A data structure is a way of organising data so that the operations you need are fast. Choosing the right one often matters more than any other optimisation: the difference between a lookup taking a microsecond or a minute.</p>
<h2>Core ideas</h2>
<table><tr><th>Structure</th><th>Good at</th><th>Costs</th></tr>
<tr><td>Array / Python list</td><td>index access $O(1)$, append amortised $O(1)$, cache-friendly</td><td>insert/delete in middle $O(n)$; search $O(n)$</td></tr>
<tr><td>Linked list</td><td>insert/delete at a known node $O(1)$</td><td>no random access; poor cache use</td></tr>
<tr><td>Stack (LIFO)</td><td>push/pop $O(1)$: undo, recursion, parsing brackets</td><td></td></tr>
<tr><td>Queue / deque (FIFO)</td><td>enqueue/dequeue $O(1)$: BFS, task queues</td><td>use <code>collections.deque</code>, not <code>list.pop(0)</code></td></tr>
<tr><td>Hash table (dict, set)</td><td>insert, lookup, delete $O(1)$ average</td><td>no order; worst case $O(n)$; memory overhead</td></tr>
<tr><td>Binary search tree (balanced)</td><td>ordered data, range queries, all ops $O(\log n)$</td><td>more complex</td></tr>
<tr><td>Heap / priority queue</td><td>get min/max $O(1)$, insert/pop $O(\log n)$: scheduling, Dijkstra, top-k</td><td>no fast search</td></tr>
<tr><td>Graph (adjacency list)</td><td>networks, dependencies</td><td></td></tr>
<tr><td>Trie</td><td>prefix search (autocomplete, k-mer indexes)</td><td>memory</td></tr></table>
<h3>Hash tables in depth</h3>
<p>A hash function maps a key to an array slot. Collisions (two keys, one slot) are handled by chaining or probing. Keep the table less than ~2/3 full and resize (doubling) when needed, so operations stay $O(1)$ on average. Keys must be hashable and immutable: a tuple can be a dict key, a list can't. Replacing <code>if x in some_list</code> with a set is the most common real-world speedup.</p>
<h3>Amortised analysis</h3>
<p>A dynamic array doubles its capacity when full. One append occasionally costs $O(n)$ to copy, but averaged over many appends it's $O(1)$, since the total copying is $n+n/2+n/4+\dots&lt;2n$.</p>
<h3>Trees and heaps</h3>
<p>A balanced BST (red–black, AVL, B-tree) keeps height $O(\log n)$. B-trees, with many keys per node, are what databases and file systems use on disk. A binary heap stored in an array (children of $i$ at $2i+1$, $2i+2$) gives a cheap priority queue: Python's <code>heapq</code>.</p>
<h3>Specialised structures in science</h3>
<p>Interval trees (overlapping genomic regions), k-d trees and ball trees (nearest neighbours in space), suffix arrays and the FM-index (read alignment against a genome), Bloom filters (probabilistic set membership with tiny memory), sparse matrices (single-cell data, mostly zeros).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>You need to check whether each of 1 million reads' IDs appears in a list of 100,000 IDs. Which structure, and why?</p><details><summary>Show solution</summary><p>Put the 100,000 IDs in a set: each check $O(1)$, about $10^6$ operations total, versus $10^{11}$ with a list.</p></details></div>
<div class="prob"><p>Check whether brackets in <code>"{[()()]}"</code> are balanced. Which structure?</p><details><summary>Show solution</summary><p>A stack: push openers; on a closer, pop and check it matches. Balanced if the stack ends empty.</p></details></div>
<div class="prob"><p>Find the 10 largest values in a stream of $10^9$ numbers with little memory.</p><details><summary>Show solution</summary><p>Keep a min-heap of size 10; push each value and pop the smallest when size exceeds 10. $O(n\log10)$ time, $O(10)$ memory.</p></details></div>
<div class="prob"><p>Why can't a Python list be a dict key?</p><details><summary>Show solution</summary><p>It's mutable; changing it would change its hash and lose it in the table.</p></details></div>
</div>
''', ['d6-7'])

add('d6-11', 'Core', r'''
<p>An algorithm is a precise procedure for solving a problem. Complexity analysis predicts how its running time and memory grow with input size, which tells you whether your approach will finish in seconds or centuries on real data.</p>
<h2>Core ideas</h2>
<h3>Big-O notation</h3>
<p>$f(n)=O(g(n))$ means $f$ grows no faster than $g$, up to a constant factor, for large $n$. Drop constants and lower-order terms: $3n^2+10n+7=O(n^2)$. Also: $\Omega$ (lower bound), $\Theta$ (tight bound).</p>
<div class="viz" data-viz="bigo"></div>
<table><tr><th>Class</th><th>Example</th><th>$n=10^6$ ops</th></tr>
<tr><td>$O(1)$</td><td>hash lookup</td><td>1</td></tr><tr><td>$O(\log n)$</td><td>binary search</td><td>20</td></tr>
<tr><td>$O(n)$</td><td>scan a list</td><td>$10^6$</td></tr><tr><td>$O(n\log n)$</td><td>good sorting, FFT</td><td>$2\times10^7$</td></tr>
<tr><td>$O(n^2)$</td><td>all pairs</td><td>$10^{12}$ (hours)</td></tr><tr><td>$O(2^n)$</td><td>all subsets</td><td>never</td></tr></table>
<h3>Core techniques</h3>
<ul><li><b>Binary search:</b> on sorted data, halve the search range each step. Also works on any monotone condition ("smallest learning rate that diverges").</li>
<li><b>Divide and conquer:</b> split, solve recursively, combine. Merge sort: $T(n)=2T(n/2)+O(n)=O(n\log n)$.</li>
<li><b>Greedy:</b> take the locally best choice; correct for some problems (Dijkstra, Huffman coding, minimum spanning tree), wrong for others.</li>
<li><b>Dynamic programming:</b> when subproblems overlap, solve each once and store it. Sequence alignment (Needleman–Wunsch), shortest paths, knapsack, edit distance, the Viterbi algorithm for HMMs.</li>
<li><b>Graph search:</b> BFS (shortest path in unweighted graphs), DFS (connectivity, cycles, topological sort).</li></ul>
<h3>Sorting</h3>
<p>Comparison sorts can't beat $O(n\log n)$. Merge sort is stable and predictable; quicksort is fast in practice; Python uses Timsort (a merge/insertion hybrid that loves partially-sorted data). Watch how differently they scale:</p>
<div class="viz" data-viz="sort"></div>
<h3>P vs NP</h3>
<p>P: problems solvable in polynomial time. NP: problems whose solutions can be <em>checked</em> in polynomial time. NP-complete problems (travelling salesman, protein design variants, SAT, graph colouring) are the hardest in NP; no polynomial algorithm is known, and whether one exists is the most famous open problem in computer science. In practice you use heuristics, approximations or exact solvers that work well on typical instances.</p>
<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>Edit distance between two strings by dynamic programming.</p>
<p>$D[i][j]$ = cost to turn the first $i$ chars of $a$ into the first $j$ of $b$: $D[i][j]=\min(D[i-1][j]+1,\;D[i][j-1]+1,\;D[i-1][j-1]+[a_i\ne b_j])$. Fill an $(m+1)\times(n+1)$ table: $O(mn)$. "kitten" → "sitting" = 3. Sequence alignment in bioinformatics is this with biological scoring.</p></div>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What's the complexity of checking whether a list has duplicates by comparing all pairs? With a set?</p><details><summary>Show solution</summary><p>$O(n^2)$; with a set $O(n)$.</p></details></div>
<div class="prob"><p>How many steps does binary search need for $10^9$ sorted items?</p><details><summary>Show solution</summary><p>$\lceil\log_210^9\rceil=30$.</p></details></div>
<div class="prob"><p>Solve the recurrence $T(n)=T(n/2)+O(1)$.</p><details><summary>Show solution</summary><p>$O(\log n)$ (binary search).</p></details></div>
<div class="prob"><p>The naive recursive Fibonacci is $O(\phi^n)$. Make it $O(n)$.</p><details><summary>Show solution</summary><p>Memoise (<code>functools.lru_cache</code>) or iterate keeping the last two values.</p></details></div>
<div class="prob"><p>An $O(n^2)$ algorithm takes 1 s for $n=10^4$. Estimate for $n=10^5$.</p><details><summary>Show solution</summary><p>100× more: about 100 s.</p></details></div>
</div>
''', ['d6-10', 'd1-30'])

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
