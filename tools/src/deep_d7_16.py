L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-16', 'Advanced', r'''
<p>Give a computer one task: read text and guess the next word. "The capital of France is ..." To guess well it must know some geography. "She dropped the glass and it ..." needs some physics and common sense. "def factorial(n): return 1 if n == 0 else ..." needs programming. Guessing the next word across trillions of words from books, websites and code turns out to require, and so to teach, a remarkable amount about the world. A <b>transformer</b>, the 2017 architecture built from attention, made this training practical at enormous scale. The result is the <b>large language model</b> (LLM), such as Claude, that can write, explain, translate, reason through problems and use tools. This lesson explains what is inside one, how it produces text, and why scale matters.</p>

<h2>Core ideas</h2>

<h3>1. From text to vectors and back</h3>
<p>An LLM's pipeline has three stages. The text is split into <b>tokens</b> (word pieces; next lesson) and each token is replaced by a learned vector of $d$ numbers, its <b>embedding</b>, plus position information. The resulting $n\times d$ matrix passes through a stack of identical <b>transformer blocks</b>, each refining every token's vector using the others. Finally, the last token's vector is multiplied by a matrix with one row per vocabulary entry, giving a score (<b>logit</b>) for every possible next token, and softmax turns the scores into probabilities.</p>

<h3>2. The transformer block</h3>
<p>Each block has two sub-layers, each wrapped in a residual connection with normalisation applied first ("pre-norm", used in modern models):</p>
$$\mathbf x\leftarrow\mathbf x+\text{Attention}(\text{Norm}(\mathbf x)),\qquad\mathbf x\leftarrow\mathbf x+\text{MLP}(\text{Norm}(\mathbf x)).$$
<ul>
<li><b>Multi-head attention</b> moves information <em>between</em> tokens: "it" gathers information from "animal".</li>
<li>The <b>MLP</b> (feed-forward network) processes each token <em>separately</em>: expand to about $4d$ units, apply GELU or SwiGLU, project back to $d$. It holds two-thirds of the parameters, and much of the model's stored knowledge appears to live here.</li>
<li><b>Normalisation</b> (LayerNorm or RMSNorm) rescales each token's vector to a standard size, keeping signals stable through a hundred layers.</li>
</ul>
<p>Why residuals everywhere? Each block <em>adds</em> to $\mathbf x$ rather than replacing it. So the vector for each token is a shared <b>residual stream</b>, a workspace that every block reads from and writes small updates to, and gradients have a direct path back through all the additions. Stacking dozens to over a hundred such blocks remains trainable.</p>

<h3>3. Where the parameters are</h3>
<p>Count one block with model width $d$. Attention: four $d\times d$ matrices ($W_Q,W_K,W_V,W_O$), so $4d^2$. MLP: $d\times4d$ in and $4d\times d$ out, so $8d^2$. Total about $12d^2$ per block (ignoring small biases and norms). A model with $d=4096$ and 32 blocks has $12\times4096^2\times32\approx6.4$ billion parameters, plus the embedding table. That is a typical "7B" model.</p>

<h3>4. Three families</h3>
<ul>
<li><b>Encoder-only</b> (BERT): every token sees every other in both directions. Trained by filling in masked words. Good for understanding tasks: classification, search embeddings.</li>
<li><b>Decoder-only</b> (GPT-style, nearly all modern LLMs): causal attention, each token sees only earlier ones. Trained on next-token prediction. Generates text.</li>
<li><b>Encoder–decoder</b> (the original transformer, T5): an encoder reads the input, a decoder generates the output with cross-attention to it. Translation, summarisation.</li>
</ul>

<h3>5. How text is generated</h3>
<p>Generation is a loop. Run the prompt through the model, get a probability for every possible next token, choose one, append it, and repeat. How you choose matters:</p>
<ul>
<li><b>Greedy:</b> always take the most probable token. Deterministic, but tends to be dull and can loop.</li>
<li><b>Temperature sampling:</b> divide logits by $T$ before softmax and sample. $T&lt;1$ sharpens the distribution (safer, more repetitive); $T&gt;1$ flattens it (more varied, more errors).</li>
<li><b>Top-p (nucleus):</b> sample only from the smallest set of tokens whose probabilities add up to $p$ (say 0.9), cutting off the long tail of unlikely tokens.</li>
</ul>
<div class="viz" data-viz="softmax"></div>
<p>The model never re-processes earlier tokens: their keys and values are kept in a <b>KV cache</b>, so each new token needs only one pass for itself. Because each token depends on all chosen before it, generation is inherently one token after another, which is why long answers take time.</p>

<h3>6. Why scale works</h3>
<p>Measured over many orders of magnitude, a model's test loss falls as a smooth <b>power law</b> in the number of parameters, the amount of training data and the compute used: roughly, each tenfold increase in compute cuts the loss by a constant fraction. These <b>scaling laws</b> let labs predict a large model's loss from small experiments and choose how to divide a compute budget between model size and data (the "Chinchilla" finding: about 20 training tokens per parameter is compute-optimal, though models are now often trained far longer to make them cheaper to run). Some abilities, like multi-step arithmetic, seem to appear fairly suddenly as loss falls past a threshold. Frontier models have hundreds of billions to trillions of parameters, trained on trillions of tokens across tens of thousands of GPUs. <b>Mixture-of-experts</b> layers keep many MLPs but route each token to only a few, so total knowledge grows without the compute per token growing with it.</p>

<h3>7. From text predictor to assistant</h3>
<p>A pretrained model continues text; it does not answer questions helpfully. Ask it a question and it might continue with three more questions, as if completing a quiz. Turning it into an assistant takes further training (lesson on pretraining and fine-tuning): <b>supervised fine-tuning</b> on example conversations showing good responses, then <b>reinforcement learning from human (or AI) feedback</b>, in which the model is rewarded for responses people judge helpful, honest and harmless. <b>Reasoning models</b> are further trained with reinforcement learning on problems with checkable answers (maths, code) to work step by step before answering, spending more computation on harder questions.</p>

<h3>8. Strengths and limits</h3>
<p>LLMs learn <b>in context</b>: show a few examples in the prompt and they follow the pattern, with no weight changes. They have broad knowledge, write code, translate and summarise. Their limits follow from how they work. They generate plausible continuations, so they can state falsehoods fluently (<b>hallucination</b>), especially about rare facts. They know nothing after their training data's cutoff. They see tokens, not letters, so spelling tasks can trip them. Their answers can shift with phrasing. Giving them tools (search, a calculator, code execution) and retrieved documents addresses many of these, and checking important claims remains essential.</p>

<h3>9. Beyond language</h3>
<p>Anything that can be cut into a sequence of tokens fits. <b>Vision transformers</b> cut images into 16 × 16 patches. Protein language models (ESM) read amino-acid sequences and learn structure and function; AlphaFold's core is attention over residues and residue pairs. Transformers also model DNA, molecules, audio, weather and robot actions.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: sizing a model</b>
<p>$d=8192$, 80 blocks, vocabulary 128,000. Parameters?</p>
<p>Blocks: $12\times8192^2\times80=12\times6.7\times10^7\times80\approx6.4\times10^{10}$. Embedding: $128{,}000\times8192\approx1.0\times10^9$. Total about 65 billion. In 16-bit numbers that is 130 GB of weights, which needs several GPUs just to hold.</p></div>
<div class="ex"><b>Example 2: temperature</b>
<p>Logits for three candidate tokens: $(2,1,0)$. Probabilities at $T=1$ and $T=0.5$?</p>
<p>$T=1$: $(0.665,0.245,0.090)$. $T=0.5$: logits $(4,2,0)$, exponentials $(54.6,7.39,1)$, total 63.0, so $(0.867,0.117,0.016)$. Lower temperature concentrates probability on the favourite.</p></div>
<div class="ex"><b>Example 3: top-p</b>
<p>Token probabilities $(0.5,0.3,0.1,0.05,0.05)$, top-p with $p=0.85$. Which tokens can be sampled, with what probabilities?</p>
<p>Cumulative: 0.5, 0.8, 0.9. The smallest set reaching 0.85 is the first three (0.9). Renormalise: $(0.556,0.333,0.111)$. The two rare tokens are excluded.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Treating fluent output as verified fact.</b> Fluency is what the model is trained for; truth is not guaranteed.</li>
<li><b>Thinking the model "looks up" answers.</b> Knowledge is spread through the weights, not stored as retrievable documents.</li>
<li><b>Confusing parameters with training data size.</b> A 7B-parameter model may be trained on 10 trillion tokens.</li>
<li><b>Assuming temperature 0 means correct.</b> It means most probable under the model, which can still be wrong.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What do the attention and MLP sub-layers each do?</li>
<li>Why is the residual stream useful as a picture of what a transformer does?</li>
<li>Where does the $12d^2$ per block come from?</li>
<li>How do temperature and top-p change sampling?</li>
<li>Why does a pretrained model need further training to become a helpful assistant?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>With about $12d^2$ parameters per block, $d=4096$ and 32 blocks, how many parameters (ignoring embeddings)?</p><details><summary>Show solution</summary><p>$12\times4096^2\times32\approx6.4\times10^9$: a 6–7B model.</p></details></div>
<div class="prob"><p>Why does lowering the sampling temperature make outputs more repetitive?</p><details><summary>Show solution</summary><p>Probability concentrates on the top tokens, so the model keeps choosing the most likely continuation.</p></details></div>
<div class="prob"><p>What role do residual connections play in a 100-layer transformer?</p><details><summary>Show solution</summary><p>They give gradients a direct path through depth and let each block make small updates to a shared representation, making very deep stacks trainable.</p></details></div>
<div class="prob"><p>A 7-billion-parameter model is stored in 16-bit numbers. How much memory for the weights? In 4-bit?</p><details><summary>Show solution</summary><p>14 GB; 3.5 GB.</p></details></div>
<div class="prob"><p>By the 20-tokens-per-parameter rule, how much data is compute-optimal for a 70B model?</p><details><summary>Show solution</summary><p>1.4 trillion tokens.</p></details></div>
<div class="prob"><p>Which family (encoder-only, decoder-only, encoder–decoder) for: (a) embedding documents for search; (b) a chat assistant; (c) translating English to German?</p><details><summary>Show solution</summary><p>(a) Encoder-only (or an embedding model); (b) decoder-only; (c) encoder–decoder, though decoder-only LLMs also translate well.</p></details></div>
<div class="prob"><p>Why does a KV cache speed up generation?</p><details><summary>Show solution</summary><p>Earlier tokens' keys and values do not change, so storing them means each new token computes attention for itself only, rather than re-running the whole sequence.</p></details></div>
<div class="prob"><p>A model confidently gives a wrong publication year for an obscure paper. Explain why and how to reduce such errors.</p><details><summary>Show solution</summary><p>It produces a plausible continuation from patterns, and rare facts are weakly stored. Retrieval of the source document, tool use (search), and asking for citations that can be checked reduce hallucination.</p></details></div>
</div>
''', ['d7-15'])
