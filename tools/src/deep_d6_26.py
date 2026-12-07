import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d6-26', 'Advanced', r'''
<p>A molecular dynamics simulation takes 10 hours on one processor core. Your university cluster offers 1000 cores, so you expect it to finish in 36 seconds. You run it on 1000 cores and it takes 20 minutes. You try 100 cores instead, and it takes almost as long: 25 minutes. Adding nine times more hardware barely helped. Nothing is misconfigured. Two simple facts are at work: part of every program can't be split up, and processors spend much of their time waiting for data rather than computing. <b>High-performance computing</b> (HPC), the use of many processors together for problems too big or slow for one (climate models, molecular dynamics, population-scale genomics, training large AI models), is mostly the art of working around those two facts. This lesson derives them and shows how real systems keep thousands of processors busy.</p>

<h2>Core ideas</h2>

<h3>1. Levels of parallelism</h3>
<p>Parallel hardware is nested, like Russian dolls, and each level is programmed differently. Inside one core, <b>SIMD</b> (single instruction, multiple data) instructions apply one operation to a short vector of 4 to 16 numbers at once. A chip has several to a hundred <b>cores</b> sharing the same memory, programmed with threads or OpenMP. A cluster joins many such machines, called <b>nodes</b>, with a fast network; each node has its own memory, so they cooperate by sending messages, usually with <b>MPI</b> (Message Passing Interface). Finally <b>accelerators</b> such as GPUs pack thousands of simple cores and are programmed with CUDA, HIP or SYCL. A large job may use all four levels at once.</p>

<h3>2. Amdahl's law: the serial part sets a ceiling</h3>
<p>Take the opening simulation. Suppose 99% of its 10 hours is work that can be split among processors (computing forces on atoms) and 1% is inherently serial (reading input, setting up, writing results). On $p$ processors the parallel part takes $\frac{9.9}{p}$ hours, but the serial 0.1 hours is untouched. Total time on 1000 cores: $0.1+0.0099\approx0.11$ hours, about 6.6 minutes, not 36 seconds. The serial 1% now dominates.</p>
<p>Generalise. Let the run time on one processor be 1 and let a fraction $s$ be serial. On $p$ processors the time is $s+\frac{1-s}{p}$, so the <b>speedup</b>, old time divided by new time, is</p>
$$S(p)=\frac{1}{s+(1-s)/p}.$$
<p>As $p\to\infty$ the second term vanishes and $S\to\frac1s$. This is <b>Amdahl's law</b>: with 1% serial work you can never go more than 100 times faster; with 5%, never more than 20 times; with 10%, never more than 10 times, whatever the hardware. The real opening simulation did worse still, because it also paid for communication between processors, which grows with $p$ and acts like extra serial time.</p>
<p>A useful measure is <b>parallel efficiency</b>, $E=\frac{S(p)}{p}$: the fraction of the hardware doing useful work. With $s=0.01$, $p=1000$: $S=\frac{1}{0.01+0.00099}\approx91$, so $E\approx9\%$. Ninety-one percent of the cores you paid for sat idle.</p>

<h3>3. Gustafson's law: bigger problems scale better</h3>
<p>Amdahl assumes the problem stays the same size as you add processors (<b>strong scaling</b>). In practice, scientists given 1000 cores simulate a bigger system or a longer time. If the serial part (setup, I/O) stays roughly fixed while the parallel work grows with $p$, the serial fraction of the total shrinks. Gustafson's law expresses this: if a fraction $s$ of the time <em>on the parallel machine</em> is serial, the scaled speedup is $S=s+(1-s)p$, nearly linear in $p$. With $s=0.01$ and $p=1000$: $S\approx990$. This is <b>weak scaling</b>: keep the work per processor constant and grow the problem. Both laws are correct; they answer different questions ("how much faster can I solve this problem?" versus "how much bigger a problem can I solve in the same time?").</p>

<h3>4. The roofline: compute-bound or memory-bound?</h3>
<p>The second limit is data movement. A modern GPU can do about $5\times10^{13}$ floating-point operations per second (FLOP/s) but read only about $2\times10^{12}$ bytes per second from its main memory. To keep the arithmetic units busy, a kernel must do at least $\frac{5\times10^{13}}{2\times10^{12}}=25$ FLOPs for every byte it loads. The ratio a kernel actually achieves is its <b>arithmetic intensity</b>, $I$ = FLOPs per byte moved.</p>
<p>The <b>roofline model</b> says attainable performance is the smaller of two ceilings:</p>
$$P=\min(P_{\text{peak}},\; I\times\text{bandwidth}).$$
<p>Vector addition <code>c = a + b</code> in 32-bit floats reads 8 bytes and writes 4 for one FLOP: $I=\frac1{12}\approx0.08$. On the GPU above that caps it at $0.08\times2\times10^{12}\approx1.7\times10^{11}$ FLOP/s, under 1% of peak. It is <b>memory-bound</b>: the processor waits for data. Multiplying two $n\times n$ matrices, in contrast, does $2n^3$ FLOPs on $3n^2$ numbers, so $I$ grows with $n$ and large matrix multiplies are <b>compute-bound</b>. Most scientific kernels (stencils, sparse operations) and LLM text generation are memory-bound. The cure is to raise $I$: <b>tiling</b> (loading a block of data into fast cache or on-chip memory and doing all the work on it before moving on) and <b>fusion</b> (combining several operations so intermediate results never go back to main memory).</p>

<h3>5. How a GPU runs code</h3>
<p>A GPU function, a <b>kernel</b>, is launched on a <b>grid</b> of <b>thread blocks</b>, each of up to about 1024 threads; usually each thread handles one or a few data elements. Threads in a block share a small, fast on-chip memory and can synchronise with each other. The hardware runs threads in groups of 32, called <b>warps</b>, which execute the same instruction in lockstep. Two consequences follow. If threads in a warp take different branches of an <code>if</code>, the warp runs both branches one after the other with half the threads idle each time (<b>divergence</b>). And when the 32 threads read 32 neighbouring addresses, the hardware combines them into one wide memory transaction (<b>coalescing</b>); scattered addresses need up to 32 separate transactions. Since most kernels are memory-bound, coalescing often matters more than anything else. Most people use libraries (cuBLAS, cuDNN, CuPy, PyTorch) rather than writing raw CUDA.</p>

<h3>6. Distributed memory with MPI</h3>
<p>Across nodes there is no shared memory, so the data must be divided. In a grid simulation (weather, fluid flow) each process owns a slab of the grid. Updating a cell needs its neighbours, and cells at the edge of a slab have neighbours owned by another process. So each step, processes swap a thin layer of boundary cells with their neighbours: a <b>halo exchange</b>. Why does this scale? A cubic block with side $n$ cells has $n^3$ cells to compute but only $6n^2$ on its surface to communicate; the ratio $\frac{6}{n}$ shrinks as blocks get bigger. That's also why strong scaling eventually fails: as you split a fixed grid over more processes, blocks get smaller and communication takes a larger share.</p>
<p><b>Collective</b> operations combine data across all processes. <b>All-reduce</b> sums (or averages) a value from every process and gives everyone the result. Data-parallel deep learning uses exactly this: each GPU computes gradients on its own slice of the batch, then an all-reduce averages them so every copy of the model takes the same step.</p>

<h3>7. Working on a cluster</h3>
<p>Clusters are shared, so you don't run jobs directly; you submit them to a <b>scheduler</b> such as <b>Slurm</b>, which queues them until the requested resources are free.</p>
''' + C('''
#!/bin/bash
#SBATCH --job-name=md-sim
#SBATCH --nodes=2 --ntasks-per-node=64
#SBATCH --gres=gpu:4 --time=12:00:00
module load gromacs
srun gmx_mpi mdrun -deffnm production
''') + r'''
<p>The most common and easiest case is <b>embarrassingly parallel</b> work: many fully independent tasks, such as the same analysis on 2000 genomes. No communication is needed, $s\approx0$, and scaling is nearly perfect; use a Slurm <b>array job</b> (<code>#SBATCH --array=1-2000</code>) or a workflow manager. Request realistic times and memory (oversized requests wait longer in the queue), <b>checkpoint</b> long jobs so a failure loses only the last hour, and avoid writing millions of tiny files, which overwhelm the shared parallel file system.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: how many cores are worth it?</b><p>A program is 5% serial. Compute speedup and efficiency on 8, 64 and 512 cores.</p>
<p>$p=8$: $S=\frac1{0.05+0.95/8}=\frac1{0.169}\approx5.9$, $E\approx74\%$. $p=64$: $S=\frac1{0.05+0.0148}\approx15.4$, $E\approx24\%$. $p=512$: $S=\frac1{0.05+0.00186}\approx19.3$, $E\approx4\%$. Going from 64 to 512 cores buys only 25% more speed. Around 32 to 64 cores is a sensible request; beyond that, reduce the serial part instead.</p></div>

<div class="ex"><b>Example 2: is this kernel memory-bound?</b><p>A stencil updates each cell of a float64 grid as the average of itself and 4 neighbours: 5 reads, 1 write, 5 FLOPs (4 adds, 1 multiply). On a CPU with 1 TFLOP/s peak and 100 GB/s bandwidth, what limits it?</p>
<p>Without caching: 6 values of 8 bytes = 48 bytes for 5 FLOPs, $I\approx0.1$. Bandwidth ceiling: $0.1\times10^{11}=10^{10}$ FLOP/s, 1% of peak: memory-bound. With good tiling, neighbours are reused from cache, so each cell is read once and written once (16 bytes): $I\approx0.31$, three times faster. Still memory-bound, which is typical for stencils.</p></div>

<div class="ex"><b>Example 3: halo cost</b><p>A $1000^3$ grid is split among 1000 processes as $100^3$ cubes, versus 8000 processes as $50^3$ cubes. Compare communication per unit of computation.</p>
<p>$100^3$: $10^6$ cells computed, $6\times10^4$ exchanged: ratio 0.06. $50^3$: $1.25\times10^5$ computed, $1.5\times10^4$ exchanged: ratio 0.12. Eight times more processes doubles the relative communication, one reason strong scaling flattens.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Requesting as many cores as possible.</b> Past the Amdahl knee they sit idle, waste your allocation and lengthen queue time. Measure speedup at a few core counts first.</p>
<p><b>Optimising arithmetic in a memory-bound code.</b> Work on data movement: layout, tiling, fusion.</p>
<p><b>Using MPI or threads for independent tasks.</b> An array job is simpler and scales perfectly.</p>
<p><b>No checkpoints</b> in a 48-hour job that dies at hour 47.</p>
<p><b>Millions of small output files</b> on a parallel file system; bundle them or use HDF5/Zarr.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Derive Amdahl's formula from "serial part plus parallel part divided by $p$".</li>
<li>Why do Amdahl's and Gustafson's laws give such different answers, and when does each apply?</li>
<li>What is arithmetic intensity, and why does vector addition run at under 1% of a GPU's peak?</li>
<li>Why does a halo exchange get relatively more expensive as you split a fixed grid finer?</li>
<li>What is warp divergence, and why does it waste time?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A program is 10% serial. What is the maximum speedup on 16 cores? On infinitely many?</p><details><summary>Show solution</summary><p>$1/(0.1+0.9/16)=1/0.15625=6.4\times$. The limit is $1/0.1=10\times$.</p></details></div>
<div class="prob"><p>Vector addition <code>c = a + b</code> in float32: what's its arithmetic intensity, and is it compute- or memory-bound?</p><details><summary>Show solution</summary><p>1 FLOP per 12 bytes moved (two reads, one write): about 0.08 FLOP/byte. Strongly memory-bound.</p></details></div>
<div class="prob"><p>You must run the same analysis on 2000 genomes. What is the best parallel strategy?</p><details><summary>Show solution</summary><p>A Slurm array job (or a workflow manager) with one task per genome: embarrassingly parallel, no communication.</p></details></div>
<div class="prob"><p>A job's speedup on 32 cores is measured as 16. Using Amdahl's law, estimate its serial fraction.</p><details><summary>Show solution</summary><p>$\frac1{16}=s+\frac{1-s}{32}$, so $0.0625=s+0.03125-0.03125s$, giving $0.96875s=0.03125$ and $s\approx0.032$, about 3%.</p></details></div>
<div class="prob"><p>Under Gustafson's law, with 2% serial time on 500 processors, what is the scaled speedup?</p><details><summary>Show solution</summary><p>$S=0.02+0.98\times500=490$.</p></details></div>
<div class="prob"><p>Multiplying two $4096\times4096$ float32 matrices: estimate FLOPs, bytes (reading both inputs and writing the output once) and arithmetic intensity.</p><details><summary>Show solution</summary><p>FLOPs $2n^3\approx1.37\times10^{11}$. Bytes $3n^2\times4\approx2.0\times10^8$. $I\approx680$ FLOP/byte: far above the GPU's 25, so compute-bound.</p></details></div>
<div class="prob"><p>In a warp of 32 threads, threads with even index take branch A (10 instructions) and odd take branch B (10 instructions). How long does the warp take compared with no divergence?</p><details><summary>Show solution</summary><p>About 20 instruction steps instead of 10: the warp runs A with half its threads masked off, then B. Twice as long.</p></details></div>
<div class="prob"><p>Four GPUs train a model with data parallelism. Each computes a gradient on 64 examples. What collective operation is needed and what does it produce?</p><details><summary>Show solution</summary><p>An all-reduce that averages the four gradients, giving every GPU the gradient for the full batch of 256, so all model copies take an identical update.</p></details></div>
</div>
''', ['d6-14', 'd6-1'])
