import html as _h
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = _h.escape('''import torch, math
def attention(Q, K, V, causal=False):
    scores = Q @ K.transpose(-2, -1) / math.sqrt(Q.shape[-1])
    if causal:
        n = scores.shape[-1]
        mask = torch.triu(torch.ones(n, n, dtype=torch.bool), 1)
        scores = scores.masked_fill(mask, float("-inf"))
    return torch.softmax(scores, dim=-1) @ V''')

add('d7-15', 'Advanced', r'''
<p>"The animal didn't cross the street because <i>it</i> was too tired." What does "it" refer to? The animal. Change "tired" to "wide" and "it" becomes the street. To understand one word, you reach back to exactly the words that matter, however far away they are, and ignore the rest. An RNN cannot do this directly: it must squeeze everything earlier into one memory vector and hope the right information survived. <b>Attention</b> gives each position a way to look at every other position and pull in information from the relevant ones, with the choice of "relevant" learned from data. It is the core operation of the transformer, and so of language models, of AlphaFold's protein structure prediction, and of much of modern AI.</p>

<h2>Core ideas</h2>

<h3>1. Attention as a soft dictionary lookup</h3>
<p>A Python dictionary takes a query, finds the key that matches it exactly, and returns that key's value. Attention makes this smooth, so it can be learned. Each position produces three vectors from its current representation: a <b>query</b> $\mathbf q$ ("what am I looking for?"), a <b>key</b> $\mathbf k$ ("what do I offer to be found by?"), and a <b>value</b> $\mathbf v$ ("what information do I pass on if chosen?"). To update one position, compare its query with every key, turn the match scores into weights that add to 1, and take the weighted average of the values. A strong match means taking mostly that value; partial matches blend.</p>

<h3>2. The formula, built step by step</h3>
<p>Stack the $n$ tokens' representations as rows of a matrix $X$ ($n\times d$). Learned weight matrices make the queries, keys and values: $Q=XW_Q$, $K=XW_K$, $V=XW_V$. Then:</p>
<ol>
<li><b>Score</b> every query against every key with a dot product: $S=QK^\top$, an $n\times n$ matrix. Entry $S_{ij}$ is large when query $i$ and key $j$ point in similar directions.</li>
<li><b>Scale</b> by $\frac1{\sqrt{d_k}}$, where $d_k$ is the key dimension. Why: if the entries of $\mathbf q$ and $\mathbf k$ are independent with variance 1, their dot product is a sum of $d_k$ terms each with variance 1, so it has variance $d_k$ and standard deviation $\sqrt{d_k}$. With $d_k=64$ scores would spread over tens of units, the softmax would put nearly all weight on one key, and its gradients would vanish. Dividing by $\sqrt{d_k}$ restores variance 1.</li>
<li><b>Normalise</b> each row with softmax, giving attention weights that are positive and sum to 1.</li>
<li><b>Mix</b> the values: each output row is its weights times $V$.</li>
</ol>
$$\text{Attention}(Q,K,V)=\text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V.$$
<p>Every step is differentiable, so backpropagation learns $W_Q$, $W_K$, $W_V$: the network learns what to look for and what to offer.</p>

<h3>3. Self-attention and cross-attention</h3>
<p>In <b>self-attention</b>, queries, keys and values all come from the same sequence. Every token can draw directly on every other, in one step, regardless of distance: the path from word 1 to word 500 is one operation long, not 499 as in an RNN. In the opening example, a trained model's representation of "it" puts heavy weight on "animal". In <b>cross-attention</b>, queries come from one sequence and keys and values from another: a translation decoder attending to the source sentence, or text tokens attending to image features. Attention was first introduced in exactly this form (2014), to let RNN translators look back at the whole input instead of one squeezed vector.</p>

<h3>4. Multi-head attention</h3>
<p>One set of weights captures one kind of relation. But a word has several relations at once: its grammatical subject, the noun a pronoun refers to, its neighbour. <b>Multi-head attention</b> runs $h$ attention operations in parallel, each with its own $W_Q,W_K,W_V$ projecting into a smaller dimension $\frac dh$, then concatenates the $h$ outputs and mixes them with one more matrix $W_O$. The total cost is about the same as one full-size head. Studies of trained models find heads specialising: some track syntax, some coreference, some simply the previous token.</p>

<h3>5. Order and masking</h3>
<p>Attention by itself ignores order: shuffle the tokens and each one's output is unchanged apart from being shuffled too (the weighted average does not care where values sit). But "dog bites man" differs from "man bites dog". So position information is injected: <b>sinusoidal</b> or <b>learned position embeddings</b> added to each token's vector, or <b>rotary embeddings</b> (RoPE), which rotate queries and keys by an angle proportional to their position, so their dot product depends on relative distance.</p>
<p>A language model is trained to predict each next token. If position 5 could attend to position 6, it could simply read the answer. A <b>causal mask</b> sets every score for a future position to $-\infty$ before the softmax, making its weight $e^{-\infty}=0$. Then one forward pass trains all positions at once, each predicting its successor from only its past, which is the same situation it will face when generating text one token at a time.</p>
<pre><code>''' + CODE + r'''</code></pre>

<h3>6. The cost: quadratic in length</h3>
<p>The score matrix has $n^2$ entries. Doubling the context length quadruples the work and memory. With 32,000 tokens, one head's matrix in 16-bit numbers is $32{,}000^2\times2$ bytes $\approx2$ GB, in every layer. Remedies: <b>FlashAttention</b> computes exact attention in tiles inside the GPU's fast on-chip memory without ever storing the full matrix; <b>sparse</b> and <b>sliding-window</b> attention let each token see only some positions; <b>linear attention</b> and state-space models replace the softmax with forms whose cost grows linearly. During generation, a <b>key–value cache</b> stores the keys and values of earlier tokens, so each new token computes only its own query against them.</p>

<h3>7. What attention weights do and do not tell you</h3>
<p>It is tempting to read the attention matrix as an explanation: "the model looked at this word". The weights do show where information was gathered from in that layer. But a model has many layers and heads, the values are themselves mixtures from earlier layers, and the residual stream carries information around attention. High attention weight is not proof that a token mattered for the final answer. Treat attention maps as clues, not explanations.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: attention for one query</b>
<p>Query $\mathbf q=(1,0)$; keys $\mathbf k_1=(1,0)$, $\mathbf k_2=(0,1)$; values $v_1=10$, $v_2=0$; $d_k=2$.</p>
<p>Scores $\frac1{\sqrt2}=0.707$ and 0. Softmax: $\frac{e^{0.707}}{e^{0.707}+1}=\frac{2.03}{3.03}=0.67$ and 0.33. Output $0.67(10)+0.33(0)=6.7$. If the query were $(4,0)$, scores would be 2.83 and 0, weights 0.94 and 0.06, output 9.4: a sharper query focuses attention.</p></div>
<div class="ex"><b>Example 2: the effect of the causal mask</b>
<p>Three tokens, raw scores for token 2's query against keys 1, 2, 3 are $(1,1,5)$. Weights with and without a causal mask?</p>
<p>Without: $e^1,e^1,e^5=2.72,2.72,148.4$, weights $(0.018,0.018,0.96)$: token 2 would mostly read token 3, the future. With mask: scores $(1,1,-\infty)$, weights $(0.5,0.5,0)$.</p></div>
<div class="ex"><b>Example 3: counting the cost</b>
<p>A model with 32 layers and 32 heads processes 8,000 tokens. How many attention weights are computed per forward pass?</p>
<p>$32\times32\times8{,}000^2=6.6\times10^{10}$. At 2 bytes each, storing them all would take 131 GB, which is why FlashAttention never stores them.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Forgetting the $\sqrt{d_k}$ scaling.</b> Softmax saturates and training stalls as dimensions grow.</li>
<li><b>Forgetting the causal mask</b> in a language model: training loss looks wonderful because the model reads the answers, and generation is useless.</li>
<li><b>Forgetting positional information.</b> Without it, the model treats text as a bag of words.</li>
<li><b>Treating attention maps as explanations.</b> They show information flow in one layer, not what caused the output.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What roles do queries, keys and values play?</li>
<li>Why divide scores by $\sqrt{d_k}$?</li>
<li>Why is the path between distant tokens shorter in self-attention than in an RNN?</li>
<li>Why does attention need positional encodings?</li>
<li>Why does attention's cost grow with the square of the sequence length?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>One query $q=(1,0)$, keys $k_1=(1,0)$, $k_2=(0,1)$, values $v_1=10$, $v_2=0$, $d_k=2$. Output?</p><details><summary>Show solution</summary><p>Scores 0.707 and 0; softmax weights 0.67 and 0.33; output about 6.7.</p></details></div>
<div class="prob"><p>Memory for one attention matrix with 32,000 tokens, 16-bit numbers, one head?</p><details><summary>Show solution</summary><p>$32{,}000^2\times2$ bytes $\approx2$ GB per head per layer, which is why naive attention fails at long context.</p></details></div>
<div class="prob"><p>Why is a causal mask needed when training a language model?</p><details><summary>Show solution</summary><p>Otherwise each position could read the very token it is asked to predict, and the model would learn nothing useful for generation.</p></details></div>
<div class="prob"><p>If $d_k=256$ and query and key entries have variance 1, what is the standard deviation of a raw dot product? After scaling?</p><details><summary>Show solution</summary><p>$\sqrt{256}=16$; after dividing by 16, 1.</p></details></div>
<div class="prob"><p>A model has $d=512$ and 8 heads. What is each head's dimension?</p><details><summary>Show solution</summary><p>$512/8=64$.</p></details></div>
<div class="prob"><p>Shuffle the input tokens of a self-attention layer with no positional encoding. What happens to the outputs?</p><details><summary>Show solution</summary><p>They are shuffled in the same way and otherwise unchanged: attention is permutation-equivariant, so order is invisible without positions.</p></details></div>
<div class="prob"><p>Scores for one query are $(2,0,0,0)$. Attention weights?</p><details><summary>Show solution</summary><p>$e^2=7.39$ and three 1s, total 10.39: $(0.71,0.096,0.096,0.096)$.</p></details></div>
<div class="prob"><p>Doubling context from 4,000 to 8,000 tokens multiplies attention's cost by how much? A feed-forward layer's cost?</p><details><summary>Show solution</summary><p>Attention: 4 times (quadratic). Feed-forward: 2 times (linear in tokens).</p></details></div>
</div>
''', ['d7-14', 'd1-18'])
