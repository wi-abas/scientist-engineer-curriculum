import html as _h
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = _h.escape('''# PyTorch DDP sketch: launch with  torchrun --nproc_per_node=8 train.py
import torch, torch.distributed as dist
from torch.nn.parallel import DistributedDataParallel as DDP
dist.init_process_group("nccl")
rank = dist.get_rank(); torch.cuda.set_device(rank % torch.cuda.device_count())
model = DDP(build_model().cuda())
sampler = torch.utils.data.distributed.DistributedSampler(dataset)
# each process trains on its own shard of the data;
# DDP all-reduces (averages) gradients during backward()''')

add('d7-30', 'Advanced', r'''
<p>Suppose you want to train a language model with 7 billion parameters on a trillion words. Two questions decide whether that is a weekend job or impossible. How much arithmetic is it? And where does all the data sit while you do it? The answers, worked out below, are roughly $4\times10^{22}$ floating-point operations and over 100 GB of memory before counting anything but the model itself. One graphics processor would need several years and could not even hold the model. Splitting the work over a thousand processors brings it down to about a day, but only if they spend their time computing rather than waiting for each other. This lesson builds the arithmetic of training from scratch: how to count compute and memory, why GPUs are fast at some operations and slow at others, and how each kind of parallelism trades memory for communication.</p>

<h2>Core ideas</h2>
<p>Every question about training at scale comes down to three budgets: arithmetic (how many operations), memory (how many bytes must be stored), and communication (how many bytes must move between chips). A good plan keeps all three within what the hardware provides.</p>

<h3>1. Counting the arithmetic: the $6ND$ rule</h3>
<p>A dense neural network spends almost all its time multiplying activations by weights. For each token passing through, each parameter takes part in one multiply and one add: about $2N$ floating-point operations (FLOPs) for a model with $N$ parameters. That is the <b>forward pass</b>. The <b>backward pass</b> needs about twice as much, because for each weight matrix it computes two products: the gradient with respect to the weights and the gradient with respect to the inputs (to pass further back). So training costs about $6N$ FLOPs per token, and for $D$ training tokens</p>
$$C\approx6ND.$$
<p>For $N=7\times10^9$ and $D=10^{12}$, $C\approx4.2\times10^{22}$ FLOPs. A recent data-centre GPU delivers on the order of $10^{15}$ FLOP/s at its peak in 16-bit arithmetic, and well-tuned training achieves perhaps 40% of peak; that fraction is the <b>model FLOPs utilisation (MFU)</b>. At $4\times10^{14}$ FLOP/s, one GPU would take $1.05\times10^8$ seconds, over 3 years. With 1,024 GPUs at the same efficiency, about 28 hours.</p>

<h3>2. Why GPUs are fast, and when they are not</h3>
<p>A GPU has thousands of simple arithmetic units plus <b>tensor cores</b>, circuits that multiply small matrix blocks in a single operation at low precision (16-bit BF16 or FP16, or 8-bit formats). Its main memory, <b>high-bandwidth memory (HBM)</b>, holds tens to a couple of hundred gigabytes and delivers a few terabytes per second. That sounds fast, but compare it with the arithmetic: $10^{15}$ FLOP/s divided by, say, $3\times10^{12}$ bytes/s means the chip can do about 300 operations in the time it takes to fetch one byte.</p>
<p>So the question for every operation is its <b>arithmetic intensity</b>: FLOPs performed per byte moved. Multiplying two $n\times n$ matrices costs $2n^3$ FLOPs and moves three matrices of $n^2$ 2-byte numbers, $6n^2$ bytes: intensity $n/3$. For $n=4096$ that is over 1,300, so the tensor cores stay busy (the operation is <b>compute-bound</b>). An element-wise operation such as adding a bias or applying an activation function does one FLOP per number read and written: intensity well below 1, so it is <b>memory-bound</b> and the arithmetic units mostly wait. This is why performance work focuses on large matrix multiplications, on <b>fusing</b> chains of element-wise operations into one kernel that reads the data once, and on algorithms such as FlashAttention that keep data in the small, fast on-chip memory instead of repeatedly going out to HBM.</p>

<h3>3. Counting the memory: 16 bytes per parameter</h3>
<p>Training with the Adam optimiser in mixed precision stores, for every parameter:</p>
<ul>
<li>the weight in 16-bit format, used for computation: 2 bytes;</li>
<li>its gradient in 16-bit format: 2 bytes;</li>
<li>a 32-bit "master" copy of the weight, because tiny updates vanish when added to a 16-bit number: 4 bytes;</li>
<li>Adam's two running averages (of the gradient and of its square), in 32-bit: 4 + 4 bytes.</li>
</ul>
<p>Total: 16 bytes per parameter. A 7B model therefore needs about 112 GB of <b>model state</b>, already more than one GPU holds. On top come <b>activations</b>: the intermediate outputs of every layer saved during the forward pass for use in the backward pass. They grow with batch size and sequence length and can exceed the model state. Two standard tricks control them. <b>Activation checkpointing</b> saves only some layers' outputs and recomputes the rest during the backward pass, costing roughly one extra forward pass (about a third more compute) in exchange for much less memory. <b>Gradient accumulation</b> processes a large batch as several small micro-batches, adding up their gradients before one optimiser step.</p>

<h3>4. Data parallelism and the all-reduce</h3>
<p>The simplest way to use $p$ GPUs: give each a full copy of the model and a different slice of each batch. Each computes gradients on its slice; then the gradients are averaged across GPUs so every copy takes the identical update. Averaging gradients over slices gives exactly the gradient of the whole batch, so the result is mathematically the same as training on one huge GPU with batch size $p$ times larger.</p>
<p>The averaging step is an <b>all-reduce</b>. In the common <b>ring all-reduce</b>, GPUs pass chunks around a ring so that each GPU sends and receives about $2\frac{p-1}{p}S$ bytes for gradients of total size $S$, nearly independent of $p$. For a 7B model, $S=14$ GB in 16-bit, so each GPU sends about 25 GB per step on 8 GPUs; at 100 GB/s that is roughly a quarter of a second. Frameworks hide this by starting to communicate the last layers' gradients while the backward pass is still working on earlier layers (<b>overlap</b>). Because the global batch grows with $p$, the learning rate is often increased with it, with a warm-up period at the start.</p>
<pre><code>''' + CODE + r'''</code></pre>

<h3>5. Sharding the state: ZeRO and FSDP</h3>
<p>Plain data parallelism stores the full 16 bytes per parameter on every GPU, which is wasteful: all $p$ copies are identical. <b>Sharded data parallelism</b> (ZeRO, and PyTorch's FSDP) splits the optimiser state, gradients and even the weights into $p$ pieces, one per GPU. Before computing a layer, the GPUs gather that layer's full weights, use them, and discard them again. Memory for model state falls from $16N$ to about $16N/p$ bytes per GPU; the cost is extra communication to gather weights in the forward and backward passes. A 7B model across 8 GPUs needs about 14 GB of state per GPU instead of 112 GB.</p>

<h3>6. Splitting the model: tensor and pipeline parallelism</h3>
<p><b>Tensor parallelism</b> splits individual matrix multiplications. If $Y=XW$ and $W$ is split by columns into $[W_1\ W_2]$, GPU 1 computes $XW_1$ and GPU 2 computes $XW_2$, each half the work and half the memory, and the results are combined. Because this needs communication inside every layer, it is used only among GPUs joined by very fast links within one server.</p>
<p><b>Pipeline parallelism</b> puts different layers on different GPUs, like an assembly line: GPU 1 runs layers 1-10 and passes the activations to GPU 2 for layers 11-20, and so on. The catch is idle time. While the first micro-batch travels down the pipeline, later stages wait, and at the end earlier stages wait for the backward pass to come back. With $p$ stages and $m$ micro-batches per step, the idle fraction (the <b>bubble</b>) is about</p>
$$\text{bubble}=\frac{p-1}{m+p-1}.$$
<p>With 4 stages and 4 micro-batches it is $3/7\approx43\%$; with 32 micro-batches, $3/35\approx9\%$. More micro-batches fill the pipeline better. Large models also use <b>expert parallelism</b> (different experts of a mixture-of-experts model on different GPUs) and <b>sequence or context parallelism</b> (splitting very long inputs). Big runs combine several of these, typically tensor parallelism within a server, pipeline across a few servers, and data parallelism across everything.</p>

<h3>7. Communication shapes the design</h3>
<p>Links inside a server are much faster than links between servers, and the network between servers is often the bottleneck. That is why the choice of parallelism follows the hardware: put the chattiest kind (tensor parallel) on the fastest links, and the least chatty (data parallel, which communicates once per step) across the slowest. The overall test is simple: if the GPUs spend a large fraction of each step waiting for data from elsewhere, MFU falls and money burns.</p>

<h3>8. Reliability at scale</h3>
<p>With thousands of components, failures stop being rare events. If one GPU fails on average once every 50,000 hours, a cluster of 10,000 GPUs sees a failure about every 5 hours. Long runs therefore save <b>checkpoints</b> (model and optimiser state) regularly, detect slow or faulty nodes, and restart automatically from the last checkpoint. Checkpointing too often wastes time writing; too rarely wastes time recomputing lost work. Numerical problems, such as a sudden spike in the loss, also need monitoring and the ability to roll back.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: can it fit, and how long will it take?</b>
<p>A 1B-parameter model, 20 billion training tokens, GPUs with 80 GB of memory running at an effective $10^{14}$ FLOP/s.</p>
<p>Memory: $16\times10^9$ bytes = 16 GB of model state, which fits on one GPU with room for activations. Compute: $6\times10^9\times2\times10^{10}=1.2\times10^{20}$ FLOPs. Time on one GPU: $1.2\times10^{20}/10^{14}=1.2\times10^6$ s, about 14 days. With 8 GPUs in data parallel and good overlap, under 2 days.</p></div>

<div class="ex"><b>Example 2: choosing a sharding degree</b>
<p>A 13B model must train on 80 GB GPUs, leaving at least 40 GB per GPU for activations. How many GPUs must share the model state?</p>
<p>Model state $16\times13\times10^9=208$ GB. With sharding across $p$ GPUs, each holds $208/p$ GB, which must be at most 40 GB, so $p\ge5.2$. Use 8 GPUs (a natural server size): 26 GB of state each, leaving 54 GB.</p></div>

<div class="ex"><b>Example 3: is this operation compute- or memory-bound?</b>
<p>A GPU does $10^{15}$ FLOP/s and moves $3\times10^{12}$ bytes/s, so it needs about 330 FLOPs per byte to stay busy. Check a $64\times64$ matrix multiplication and a $8192\times8192$ one.</p>
<p>Intensity $n/3$: about 21 for $n=64$, memory-bound, running at under 10% of peak. About 2,700 for $n=8192$, comfortably compute-bound. Small matrices waste the hardware, which is one reason large batches and wide layers train efficiently.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Counting only the weights.</b> Training needs about 16 bytes per parameter plus activations, not the 2 bytes of the 16-bit weights.</li>
<li><b>Assuming $p$ GPUs give $p$ times the speed.</b> Communication, pipeline bubbles and stragglers eat into the gain; measure MFU.</li>
<li><b>Using tensor parallelism across slow links.</b> It communicates inside every layer and stalls on anything slower than in-server connections.</li>
<li><b>Scaling the GPU count without adjusting the learning rate or warm-up,</b> since data parallelism also scales the global batch.</li>
<li><b>Running long jobs without frequent checkpoints.</b> At scale, a hardware failure during the run is close to certain.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Where does the 6 in $6ND$ come from?</li>
<li>List the 16 bytes per parameter of Adam in mixed precision.</li>
<li>What is arithmetic intensity, and why are element-wise operations memory-bound?</li>
<li>Why does data parallelism give the same result as one large batch on one device?</li>
<li>What causes the pipeline bubble, and how do micro-batches shrink it?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Training a 13B model with Adam at about 16 bytes per parameter: how much memory for model state?</p><details><summary>Show solution</summary><p>$16\times13\times10^9=208$ GB: it must be sharded across at least three 80 GB GPUs, more in practice for activations.</p></details></div>
<div class="prob"><p>How many FLOPs does it take to train a 70B model on $2\times10^{12}$ tokens?</p><details><summary>Show solution</summary><p>$6\times7\times10^{10}\times2\times10^{12}=8.4\times10^{23}$ FLOPs.</p></details></div>
<div class="prob"><p>With data parallelism on 8 GPUs and a per-GPU batch of 32, what is the global batch? What is often done to the learning rate?</p><details><summary>Show solution</summary><p>256. The learning rate is often scaled up with the batch (linearly or by its square root) with a warm-up period.</p></details></div>
<div class="prob"><p>A pipeline has 8 stages and 24 micro-batches. What fraction of time is idle?</p><details><summary>Show solution</summary><p>$7/(24+7)=7/31\approx23\%$.</p></details></div>
<div class="prob"><p>With ZeRO-style sharding, how much model state does each of 16 GPUs hold for a 13B model?</p><details><summary>Show solution</summary><p>$208/16=13$ GB.</p></details></div>
<div class="prob"><p>In a ring all-reduce over 4 GPUs, each GPU's gradients take 2 GB. Roughly how much does each GPU send?</p><details><summary>Show solution</summary><p>$2\times\frac34\times2=3$ GB.</p></details></div>
<div class="prob"><p>Activation checkpointing is turned on everywhere. Roughly how much does the compute per step grow, and why?</p><details><summary>Show solution</summary><p>About one extra forward pass: forward is $2N$ of the $6N$ FLOPs per token, so roughly 33% more. The forward computations are redone during the backward pass instead of being stored.</p></details></div>
<div class="prob"><p>Why does pipeline parallelism create "bubbles"?</p><details><summary>Show solution</summary><p>Stages depend on each other's outputs, so early stages sit idle while the pipeline drains at the end and late stages sit idle while it fills at the start. More micro-batches per step make that fill and drain a smaller fraction of the total.</p></details></div>
</div>
''', ['d7-10', 'd6-26'])
