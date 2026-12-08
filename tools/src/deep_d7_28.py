L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-28', 'Advanced', r'''
<p>A GPU can perform around a quadrillion arithmetic operations per second, and a 7-billion-parameter language model needs about 14 billion operations per generated token. So it should produce tens of thousands of tokens per second. In practice, a single conversation gets a few hundred at best. Where does the factor of a hundred go? Not into arithmetic. To generate each token the chip must read every one of the model's weights from memory, and memory is far slower than arithmetic. Once you see that, the main inference optimisations make sense: store weights in fewer bits (<b>quantisation</b>), serve many users per weight read (<b>batching</b>), avoid recomputation (<b>KV caching</b>), and let a cheap model guess ahead (<b>speculative decoding</b>). This lesson derives each from that bottleneck.</p>

<h2>Core ideas</h2>
<p>Inference speed is limited by whichever runs out first: arithmetic or memory bandwidth. For generating text one token at a time, memory bandwidth almost always runs out first, so the central question is how many bytes must move per useful token.</p>

<h3>1. Why decoding is memory-bound</h3>
<p>A language model generates one token at a time, and each new token depends on the previous one, so the steps cannot be done in parallel. Each step runs the whole network, which means reading all $N$ weights from the GPU's main memory. In 16-bit format a 7B model is 14 GB. If memory delivers about 3 TB/s, one read of the weights takes about 4.7 ms, so a single stream cannot exceed roughly 210 tokens per second, however fast the arithmetic is. A 70B model (140 GB) is limited to around 20 tokens per second per unit of 3 TB/s. Meanwhile the arithmetic per step is $2N$ FLOPs on $2N$ bytes: one FLOP per byte read, when the chip could do hundreds. Most of the arithmetic units sit idle.</p>
<p>Processing the <i>prompt</i> (<b>prefill</b>) is different: all prompt tokens are known, so they go through the network together, and one read of the weights serves thousands of tokens. Prefill is compute-bound and fast per token; <b>decoding</b> is memory-bound and slow per token. Users feel these as time to first token and time per output token.</p>

<h3>2. Quantisation: fewer bits per weight</h3>
<p>If speed is set by bytes read, storing each weight in fewer bits speeds decoding almost proportionally and shrinks memory. <b>Quantisation</b> maps each real weight $w$ to a small integer $q$ with a shared <b>scale</b> $s$: $w\approx s\,q$. For symmetric 8-bit quantisation of a group of weights, choose $s=\max|w|/127$ and $q=\text{round}(w/s)$, an integer from $-127$ to $127$.</p>
<p>Take the weights $0.5,\ -1.27,\ 0.03,\ 0.9$. The largest magnitude is 1.27, so $s=0.01$ and $q=50,\ -127,\ 3,\ 90$. Multiplying back by $s$ recovers the weights; in general the rounding error is at most $s/2=0.005$, small relative to typical weights. Halving the bits from 16 to 8 halves memory and roughly doubles decoding speed.</p>

<h3>3. The outlier problem and group-wise scales</h3>
<p>Now add one large weight, 12.7, to the group. The scale becomes $s=0.1$, and the integers become $5,\ -13,\ 0,\ 9,\ 127$. The weight 0.03 rounds to 0 and vanishes, and $-1.27$ becomes $-1.3$. One <b>outlier</b> has destroyed the precision of everything sharing its scale. Real networks contain such outliers, especially in some activation channels. Remedies: give each small <b>group</b> of weights (say 128) its own scale, keep outlier channels in higher precision, or rescale channels before quantising. Post-training methods such as GPTQ and AWQ go further, using a small calibration dataset to choose roundings that minimise the error in each layer's <i>output</i> rather than in each weight separately.</p>
<p>Fewer bits mean coarser steps. An 8-bit integer has 255 levels and is usually close to lossless for large models. Four bits give only 16 levels, yet with group-wise scales and careful rounding they usually cost only a small loss of quality. Below about 3-4 bits quality tends to fall off quickly. Scales add a little overhead: a 16-bit scale per group of 128 weights adds $16/128=0.125$ bits, so "4-bit" is about 4.125 bits per weight. <b>Quantisation-aware training</b>, which simulates rounding during training, recovers more quality at low bit widths.</p>

<h3>4. Batching: share each weight read</h3>
<p>If many users are generating at once, one read of the weights can serve all of them: the step processes a batch of $B$ tokens, doing $2NB$ FLOPs for the same $2N$ bytes. Arithmetic intensity rises to about $B$ FLOPs per byte, so throughput grows almost linearly with $B$ until the arithmetic units are saturated (with a chip that does about 300 FLOPs per byte read, that happens at batch sizes of a few hundred). Each user's speed barely changes, but cost per token falls dramatically. <b>Continuous batching</b> keeps the batch full by inserting new requests as others finish.</p>

<h3>5. The KV cache: memory for the past</h3>
<p>In attention, each new token compares its query with the <b>keys</b> of all previous tokens and mixes their <b>values</b>. Those keys and values do not change, so they are stored in a <b>KV cache</b> instead of being recomputed every step, which turns quadratic recomputation into a lookup. The cost is memory, which grows with context length and batch size:</p>
$$\text{KV bytes per token}=2\times\text{layers}\times\text{KV heads}\times\text{head dimension}\times\text{bytes per number}.$$
<p>For 32 layers, 8 KV heads of dimension 128, in 16-bit: $2\times32\times8\times128\times2=131{,}072$ bytes, 128 KiB per token. A 32,768-token context needs 4 GiB, and 16 such conversations need 64 GiB, more than the model's own weights. Hence <b>grouped-query attention</b> (several query heads share keys and values; 8 KV heads instead of 32 cuts the cache fourfold), cache quantisation, <b>paged attention</b> (allocating the cache in blocks to avoid waste), and <b>prompt caching</b> of shared prefixes.</p>

<h3>6. Speculative decoding: guess cheaply, verify in parallel</h3>
<p>Decoding is slow because the big model must run once per token. But checking several tokens is nearly as cheap as generating one, because checking is parallel like prefill. So let a small, fast <b>draft model</b> propose the next $k$ tokens, and run the big model once over all of them. Accept the proposed tokens one by one using a probabilistic rule that compares the two models' probabilities; at the first rejection, sample a replacement from a corrected distribution and discard the rest. The rule is constructed so that the output has exactly the same distribution as the big model alone: speed changes, quality does not. If each draft token is accepted with probability $\alpha$, the expected number of tokens produced per big-model pass is $(1-\alpha^{k+1})/(1-\alpha)$; with $\alpha=0.8$ and $k=4$ that is about 3.4.</p>

<h3>7. Other levers and the trade-offs</h3>
<p>Fused kernels (FlashAttention) cut memory traffic, <b>distillation</b> trains a smaller imitator, <b>pruning</b> removes weights or heads, and <b>mixture-of-experts</b> models read only a fraction of their weights per token. Every choice trades latency, throughput, cost and quality, and compression losses are uneven across tasks, so always measure on your own evaluation set.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: memory and speed of a quantised model</b>
<p>A 13B model runs on a GPU with 1 TB/s bandwidth. Compare 16-bit and 4-bit (with group scales) for weight memory and maximum single-stream speed.</p>
<p>16-bit: 26 GB; $1000/26\approx38$ tokens/s at most. 4.125-bit: $13\times10^9\times4.125/8\approx6.7$ GB; $1000/6.7\approx150$ tokens/s at most. About four times faster, and the 4-bit model fits on far smaller hardware.</p></div>

<div class="ex"><b>Example 2: is the KV cache or the model the bottleneck?</b>
<p>A model with 8 GB of quantised weights has a KV cache of 64 KiB per token. On a 24 GB GPU, how many total tokens of context can be held across all users?</p>
<p>About 16 GB remains: $16\times2^{30}/(64\times2^{10})=2^{18}=262{,}144$ tokens. That is 8 users with 32k-token contexts, or 64 users with 4k. Context length, not model size, limits how many users fit.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Estimating speed from FLOPs</b> for single-stream decoding; use bytes read per token and memory bandwidth.</li>
<li><b>Forgetting the KV cache</b> when planning memory; at long contexts and large batches it can exceed the weights.</li>
<li><b>Quantising with one scale for a whole matrix,</b> letting outliers wipe out small weights.</li>
<li><b>Assuming quantised quality equals the original</b> without testing on your own tasks.</li>
<li><b>Expecting batching to speed up one user.</b> It raises throughput and lowers cost, not per-user latency.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is decoding memory-bound while prefill is compute-bound?</li>
<li>Quantise the weights $0.6,-0.3,0.12$ to 8 bits with a shared scale.</li>
<li>Why does a single outlier hurt quantisation, and how do group-wise scales help?</li>
<li>Why does speculative decoding not change the model's output distribution?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Memory for the weights of a 13B model in FP16 and in 4-bit?</p><details><summary>Show solution</summary><p>26 GB and about 6.5 GB, plus a little for scales (about 6.7 GB at 4.125 bits).</p></details></div>
<div class="prob"><p>Quantise $0.6,\ -0.3,\ 0.12$ to symmetric 8-bit with one scale. What is the largest rounding error?</p><details><summary>Show solution</summary><p>$s=0.6/127\approx0.004724$. $q=127,\ -63.5\to-64$ (or $-63$), $25.4\to25$. Dequantised: $0.6,\ -0.302,\ 0.118$. Errors at most $s/2\approx0.0024$.</p></details></div>
<div class="prob"><p>Why does batching many users improve throughput but not single-user speed?</p><details><summary>Show solution</summary><p>One read of the weights serves the whole batch, so far more useful arithmetic is done per byte, but each user still waits for the same sequence of steps, one per token.</p></details></div>
<div class="prob"><p>Compute the KV cache per token for 40 layers, 8 KV heads, head dimension 128, 16-bit. How much for an 8,192-token context?</p><details><summary>Show solution</summary><p>$2\times40\times8\times128\times2=163{,}840$ bytes = 160 KiB. Times 8,192 tokens: 1,280 MiB = 1.25 GiB.</p></details></div>
<div class="prob"><p>A draft token is accepted with probability 0.6 and the draft proposes 3 tokens. Expected tokens per big-model pass?</p><details><summary>Show solution</summary><p>$(1-0.6^4)/(1-0.6)=(1-0.1296)/0.4\approx2.18$.</p></details></div>
<div class="prob"><p>A 70B model in 8-bit is served on hardware with 8 TB/s of combined memory bandwidth. Upper bound on single-stream speed?</p><details><summary>Show solution</summary><p>70 GB per token; $8000/70\approx114$ tokens/s, before overheads.</p></details></div>
</div>
''', ['d7-16', 'd6-26'])
