import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-3', 'Core', r'''
<p>Open the activity monitor on a laptop with 8 processor cores and you will see 400 or more programs "running" at once. How can 8 cores run 400 programs? Why can't a buggy program scribble over your browser's memory or crash the whole machine? And why does a 10-hour computation you started on a remote server die the moment your laptop goes to sleep? All three answers come from the <b>operating system</b> (OS): the layer of software that sits between programs and hardware, shares one machine among many programs, and keeps them from hurting each other. This lesson explains how it pulls that off, with the hardware tricks that make it possible.</p>

<h2>Core ideas</h2>

<h3>1. Two modes: kernel and user</h3>
<p>If any program could talk to the disk, the network card and all of memory directly, then any bug or malicious program could wreck everything. So the CPU itself has (at least) two modes, controlled by a bit in a special register. In <b>kernel mode</b>, every instruction is allowed. In <b>user mode</b>, the dangerous ones (talking to devices, changing memory mappings, switching modes) are forbidden: trying one causes a <em>trap</em>, which hands control to the OS. The core of the OS, the <b>kernel</b>, runs in kernel mode. Your programs run in user mode.</p>
<p>So how does a program read a file? It asks the kernel, through a <b>system call</b>: a special instruction that switches to kernel mode and jumps to a fixed, trusted entry point in the kernel. The kernel checks the request (does this program have permission?), does the work, and returns to user mode. Calls such as <code>open</code>, <code>read</code>, <code>write</code>, <code>fork</code> and <code>exec</code> are the only doors between a program and the hardware. Because the doors are few and guarded, protection is possible.</p>

<h3>2. Processes: a program in motion</h3>
<p>A program is a file on disk. A <b>process</b> is a program while it runs, together with everything the OS tracks about it: its memory (code, data, stack), the contents of its CPU registers including the program counter, its open files, its user and permissions, and a process ID (PID). The OS keeps this record in a structure called the process control block.</p>
<p>A process moves between states. It is <b>running</b> when it has a CPU core, <b>ready</b> when it could run but is waiting for a core, and <b>blocked</b> when it is waiting for something slow, such as data from disk or a network packet. Most of the 400 processes on your laptop are blocked: waiting for a keypress, a timer, or a message. Only a handful are ready at any moment.</p>
<!--fig-->

<h3>3. Sharing the CPU: time slices and context switches</h3>
<p>How do 8 cores serve dozens of ready processes? By taking turns, very fast. The hardware has a <b>timer</b> that interrupts the CPU every few milliseconds. An interrupt, like a trap, forces a jump into the kernel. The kernel's <b>scheduler</b> then decides whether the current process has had its turn. If so, it performs a <b>context switch</b>: save the current process's registers and program counter into its control block, load another process's saved registers, and return to user mode. The second process resumes exactly where it stopped, unaware it was ever paused.</p>
<p>The numbers make the illusion work. A time slice might be 4 ms, and a context switch costs a few microseconds. With 20 ready processes sharing 8 cores, each gets a slice every 10 ms or so, far faster than a human notices. When a process makes a slow request (read from disk), it is marked blocked and another runs immediately, so the CPU is never left waiting. That is why a computer can play music, download a file and compile code at once on few cores.</p>

<h3>4. Threads: several paths through one process</h3>
<p>A <b>thread</b> is one sequence of execution, with its own registers, program counter and stack. A process can have many threads, and all of them <b>share the same memory</b>. That makes cooperation cheap (they can all read the same array) and dangerous (they can all write it). Consider two threads each doing <code>counter += 1</code> a million times. That one line is really three instructions: load <code>counter</code> into a register, add 1, store it back. If both threads load the value 41, both add 1 and both store 42, one increment is lost. This is a <b>race condition</b>. Run it and the final count will be less than two million, and different each time. The fix is <b>synchronisation</b>: a lock (mutex) so that only one thread at a time can run the critical section. Separate processes do not share memory by default, so they avoid this, at the cost of having to send data to each other explicitly.</p>

<h3>5. Virtual memory: every process thinks it owns the machine</h3>
<p>If every program used real (physical) memory addresses, two programs would fight over the same locations, and one could read the other's secrets. Instead each process gets its own private <b>virtual address space</b>. Addresses in a program are translated by a hardware unit, the <b>memory management unit</b> (MMU), into physical addresses, using a table the kernel maintains for each process.</p>
<p>Translation is done in fixed-size chunks called <b>pages</b>, usually 4 KiB ($2^{12}$ bytes). A virtual address splits into a <em>page number</em> (the high bits) and an <em>offset</em> within the page (the low 12 bits). The page table maps each virtual page number to a physical <em>frame</em> number; the offset is copied unchanged. This gives:</p>
<ul>
<li><b>Isolation:</b> a process's page table only contains its own frames. There is simply no address it can write that reaches another process's memory or the kernel's. An attempt to touch an unmapped page causes a fault, and the OS kills the process: the familiar "segmentation fault".</li>
<li><b>More memory than RAM:</b> a page not used recently can be written out to disk (<b>swap</b>) and its entry marked "not present". If the process touches it again, a <b>page fault</b> traps to the kernel, which reads it back in. This is invisible to the program, but a disk read takes about 1000 times longer than RAM.</li>
<li><b>Sharing:</b> one copy of a shared library can be mapped into many processes; a file can be mapped into memory and read as an array.</li>
</ul>
<!--fig-->
<p>If the programs running need more memory than there is RAM, the machine spends its time swapping pages in and out: <b>thrashing</b>. Everything slows to a crawl. When an analysis on a big dataset suddenly becomes 100× slower, running out of RAM is the first thing to check.</p>

<h3>6. Creating processes: fork and exec</h3>
<p>On Unix-like systems (Linux, macOS), new processes are made in two steps. <code>fork</code> creates a copy of the calling process, which returns twice: once in the parent (getting the child's PID) and once in the child (getting 0). The child then calls <code>exec</code> to replace its program with a different one. When you type <code>python train.py</code> in a shell, the shell forks, and the child execs Python. Splitting the steps lets the child adjust things in between, such as redirecting output to a file.</p>

<h3>7. Files, descriptors and "everything is a file"</h3>
<p>The file system turns raw disk blocks into named files and folders with permissions. When a process opens a file, the kernel gives it a small integer, a <b>file descriptor</b>. Every process starts with three: 0 is standard input, 1 standard output, 2 standard error. Unix treats devices, pipes between programs and network sockets as files too, read and written with the same calls. That uniformity is why the shell can connect programs: <code>grep ERROR log.txt | wc -l</code> joins one program's descriptor 1 to the next one's descriptor 0.</p>

<h3>8. Signals</h3>
<p>The kernel can interrupt a process with a <b>signal</b>, a small numbered notification. Ctrl-C sends <code>SIGINT</code>; <code>kill PID</code> sends <code>SIGTERM</code>, a polite request to stop that a program can catch to save its work; <code>SIGKILL</code> cannot be caught and ends the process immediately. When a terminal session closes, its processes receive <code>SIGHUP</code> ("hang up"), which by default kills them.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: translating an address</b><p>With 4 KiB pages, a process accesses virtual address 0x3A7F. Its page table maps virtual page 3 to physical frame 9. What physical address is used?</p>
<p>4 KiB $=2^{12}$, so the offset is the low 12 bits, which is the last 3 hex digits: 0xA7F. The page number is what is left: 0x3. Frame 9 replaces it: physical address <b>0x9A7F</b>. The program never sees this number. A different process using the same virtual address 0x3A7F would get a completely different physical location from its own page table.</p></div>

<div class="ex"><b>Example 2: a lost update</b><p>Two threads both execute <code>counter += 1</code> once, starting from counter = 41. Show an interleaving that gives 42 instead of 43.</p>
''' + C('''
Thread A: load counter  -> reg = 41
Thread B: load counter  -> reg = 41
Thread A: add 1         -> reg = 42
Thread B: add 1         -> reg = 42
Thread A: store         -> counter = 42
Thread B: store         -> counter = 42   # A's update is lost
''') + r'''
<p>The context switch between A's load and A's store is what breaks it. Wrapping the increment in a lock forces one thread to finish all three steps before the other starts.</p></div>

<div class="ex"><b>Example 3: keeping a long job alive</b><p>You start a 10-hour training run over SSH and your laptop sleeps. What happens, and how do you avoid it?</p>
<p>The SSH connection drops, the terminal session ends, and the kernel sends <code>SIGHUP</code> to the processes started from it. The run dies. Options: start it inside <code>tmux</code> or <code>screen</code>, which keep a session alive on the server that you can reattach to later; or run <code>nohup python train.py &gt; log.txt 2&gt;&amp;1 &amp;</code>, which ignores SIGHUP and sends both output descriptors (1 and 2) to a file; or submit it to a cluster scheduler such as Slurm, which manages it independently of your login. Write checkpoints regularly in any case, so a kill does not lose everything.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Assuming threads make Python code faster.</b> In standard CPython, a global lock lets only one thread run Python code at a time. Threads help with waiting (network, disk); for CPU-heavy work use processes (<code>multiprocessing</code>) or libraries that release the lock (NumPy).</p>
<p><b>Sharing data between threads without locks.</b> Race conditions give wrong answers intermittently, the hardest kind of bug to find.</p>
<p><b>Using SIGKILL first.</b> <code>kill -9</code> gives the program no chance to save state or delete temporary files. Try SIGTERM first.</p>
<p><b>Ignoring memory limits.</b> Swapping turns a minutes-long job into a days-long one. Check memory use with <code>top</code> or <code>htop</code>.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does protection need help from the CPU hardware, and not just from careful software?</li>
<li>Describe what the kernel saves and restores in a context switch.</li>
<li>Explain how virtual memory prevents one process from reading another's data.</li>
<li>Why does <code>counter += 1</code> from two threads sometimes lose updates?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Two threads and two processes both want to share a large array. Which is easier, and what is the risk?</p><details><summary>Show solution</summary><p>Threads share memory directly; processes need shared memory or message passing. The risk with threads is race conditions if writes are not synchronised.</p></details></div>
<div class="prob"><p>Why can't a buggy user program overwrite the kernel's memory?</p><details><summary>Show solution</summary><p>Its page table maps only its own pages; kernel pages are either unmapped or marked accessible only in kernel mode. Any attempt traps to the OS, which kills the process with a segmentation fault.</p></details></div>
<div class="prob"><p>What is the difference between SIGTERM and SIGKILL?</p><details><summary>Show solution</summary><p>SIGTERM can be caught, so the program can save state and clean up before exiting. SIGKILL cannot be caught or ignored; the kernel ends the process immediately.</p></details></div>
<div class="prob"><p>A machine has 16 GB of RAM and your Python process needs 20 GB. What happens?</p><details><summary>Show solution</summary><p>Pages are swapped to disk and every access to a swapped page costs a disk read, so the job slows drastically (thrashing). If swap also runs out, the kernel's out-of-memory killer terminates a process.</p></details></div>
<div class="prob"><p>With 4 KiB pages, how many pages does a 1 GiB array occupy? How many bits of a virtual address are the offset?</p><details><summary>Show solution</summary><p>$2^{30}/2^{12}=2^{18}=262{,}144$ pages. The offset is 12 bits.</p></details></div>
<div class="prob"><p>Virtual address 0x12345, 4 KiB pages, page 0x12 maps to frame 0x7. Physical address?</p><details><summary>Show solution</summary><p>Offset = last 3 hex digits = 0x345; page = 0x12. Physical = 0x7345.</p></details></div>
<div class="prob"><p>What does <code>python run.py &gt; out.txt 2&gt;&amp;1</code> do, in terms of file descriptors?</p><details><summary>Show solution</summary><p><code>&gt; out.txt</code> points descriptor 1 (stdout) at the file; <code>2&gt;&amp;1</code> makes descriptor 2 (stderr) point to the same place as descriptor 1. Both normal output and error messages end up in out.txt.</p></details></div>
<div class="prob"><p>A system has 4 cores, 12 ready processes and a 5 ms time slice. Roughly how long does a ready process wait between turns? Why might it get the CPU sooner in practice?</p><details><summary>Show solution</summary><p>12 processes over 4 cores is 3 per core, so each waits about 2 slices: about 10 ms. In practice many processes block for I/O before using their whole slice, so turns come round faster.</p></details></div>
</div>
''', ['d6-1'])
