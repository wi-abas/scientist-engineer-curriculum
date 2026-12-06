import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

add('d7-11', 'Core', r'''
<p>Activation functions give networks their nonlinearity; loss functions define what "good" means. Choosing them well matters for whether a network trains at all and whether it optimises what you actually care about.</p>
<h2>Core ideas</h2>
<h3>Activation functions</h3>
<ul><li><b>Sigmoid</b> $\frac{1}{1+e^{-x}}$: outputs (0, 1); saturates at both ends (vanishing gradients); now used mainly for output probabilities and gates.</li>
<li><b>Tanh:</b> zero-centred; still saturates; used in RNN cells.</li>
<li><b>ReLU</b> $\max(0,x)$: cheap, non-saturating for positive inputs; the default for years. Units can "die" if they get stuck negative.</li>
<li><b>Leaky ReLU, ELU:</b> small slope for negatives.</li>
<li><b>GELU</b> $x\Phi(x)$ and <b>SiLU/Swish</b> $x\sigma(x)$: smooth ReLU-like; standard in transformers. SwiGLU (gated) in many LLMs.</li>
<li><b>Softmax:</b> multi-class output probabilities.</li></ul>
<div class="viz" data-viz="activation"></div>
<h3>Loss functions</h3>
<table><tr><th>Task</th><th>Output layer</th><th>Loss</th></tr>
<tr><td>Regression</td><td>linear</td><td>MSE, MAE, Huber; Gaussian NLL for uncertainty</td></tr>
<tr><td>Binary classification</td><td>1 logit</td><td>binary cross-entropy (with logits)</td></tr>
<tr><td>Multi-class</td><td>K logits</td><td>categorical cross-entropy (softmax inside)</td></tr>
<tr><td>Multi-label</td><td>K logits</td><td>K independent BCEs</td></tr>
<tr><td>Imbalanced detection</td><td>logits</td><td>weighted CE, focal loss</td></tr>
<tr><td>Segmentation</td><td>per-pixel logits</td><td>CE + Dice loss</td></tr>
<tr><td>Embeddings / similarity</td><td>vectors</td><td>contrastive (InfoNCE), triplet</td></tr>
<tr><td>Counts</td><td>log-rate</td><td>Poisson, negative binomial NLL</td></tr>
<tr><td>Language modelling</td><td>vocab logits</td><td>next-token cross-entropy</td></tr></table>
<p>Most losses are negative log-likelihoods of a probabilistic model: MSE ↔ Gaussian noise, cross-entropy ↔ categorical outcomes. That viewpoint tells you which loss fits your data. Always compute softmax/sigmoid and the log together in a numerically stable function (<code>F.cross_entropy</code>, <code>BCEWithLogitsLoss</code>) rather than separately.</p>
<h3>Training loss vs the metric you care about</h3>
<p>Losses must be differentiable; metrics (accuracy, F1, AUC) often aren't. Optimise a surrogate loss and monitor the real metric on validation data. If they disagree, revisit the loss (class weights, ranking losses, label smoothing).</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why do sigmoid hidden layers make deep networks hard to train?</p><details><summary>Show solution</summary><p>Its derivative is at most 0.25 and near zero when saturated; multiplying many such factors through layers makes gradients vanish.</p></details></div>
<div class="prob"><p>A model predicts probabilities (0.7, 0.2, 0.1); true class is the second. Cross-entropy loss?</p><details><summary>Show solution</summary><p>$-\ln0.2=1.61$.</p></details></div>
<div class="prob"><p>Which output and loss for predicting all diseases present in a chest X-ray (several possible at once)?</p><details><summary>Show solution</summary><p>One logit per disease with sigmoid and binary cross-entropy each (multi-label).</p></details></div>
</div>
''', ['d7-10'])

add('d7-12', 'Core', r'''
<p>Generalisation is the gap between performance on training data and on new data. Regularisation is any technique that narrows that gap. Deep networks have more parameters than data points yet often generalise well, which has reshaped how we think about overfitting.</p>
<h2>Core ideas</h2>
<h3>Underfitting, overfitting, bias and variance</h3>
<p>Too simple a model underfits (high bias: misses real patterns). Too flexible a model fit to too little data overfits (high variance: learns noise). Expected test error = bias² + variance + irreducible noise.</p>
<div class="viz" data-viz="overfit"></div>
<h3>Classical regularisation</h3>
<ul><li><b>L2 (ridge, weight decay):</b> penalise $\lambda\|\mathbf w\|^2$; shrinks weights, smooths functions.</li>
<li><b>L1 (lasso):</b> penalise $\lambda\|\mathbf w\|_1$; drives weights to exactly zero (feature selection).</li>
<li><b>Fewer parameters</b> or simpler model classes; <b>more data</b> (the best regulariser).</li></ul>
<h3>Deep learning regularisation</h3>
<ul><li><b>Data augmentation:</b> random crops, flips, colour shifts, noise, mixup; encodes invariances you know are true.</li>
<li><b>Dropout:</b> randomly zero activations during training, preventing co-adaptation; approximates an ensemble.</li>
<li><b>Early stopping:</b> stop when validation loss stops improving.</li>
<li><b>Weight decay</b> (with AdamW), <b>label smoothing</b>, <b>normalisation layers</b>, <b>stochastic depth</b>.</li>
<li><b>Transfer learning</b> from pretrained models: start from good features.</li>
<li>Implicit regularisation from SGD noise and architecture choices (convolutions, attention).</li></ul>
<h3>Modern surprises</h3>
<p><b>Double descent:</b> test error can fall again as model size grows past the point where it perfectly fits training data. Huge networks can memorise random labels yet generalise on real ones, so classical capacity measures don't explain deep learning well. In practice: bigger models plus more data plus regularisation often win, and <b>scaling laws</b> predict loss as a power law in parameters, data and compute.</p>
<h3>Distribution shift</h3>
<p>Generalisation to the same distribution isn't enough. Covariate shift (new scanner, new population), label shift (prevalence changes), concept shift (the relationship changes). Defences: diverse training data, domain-grouped validation, monitoring, recalibration.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Training accuracy 99%, validation 70%. Diagnosis and three fixes?</p><details><summary>Show solution</summary><p>Overfitting. More data or augmentation, stronger regularisation (weight decay, dropout), smaller model or early stopping.</p></details></div>
<div class="prob"><p>Training and validation both 60%, far below what's achievable. Diagnosis?</p><details><summary>Show solution</summary><p>Underfitting: increase capacity, train longer, better features, lower regularisation, check for bugs.</p></details></div>
<div class="prob"><p>Why does horizontal flipping help a cat classifier but would be wrong for reading text?</p><details><summary>Show solution</summary><p>Cats are left–right symmetric in meaning; mirrored text changes or destroys its meaning. Augmentations must preserve labels.</p></details></div>
</div>
''', ['d7-11', 'd7-7'])

add('d7-13', 'Core', r'''
<p>Convolutional neural networks (CNNs) exploit the structure of images: nearby pixels are related, and a pattern means the same thing wherever it appears. They transformed computer vision and are widely used in medical imaging, microscopy and genomics.</p>
<h2>Core ideas</h2>
<h3>Convolution</h3>
<p>Slide a small filter (kernel, e.g. 3×3) over the image, computing a weighted sum at each position: $(I*K)(i,j)=\sum_{m,n}I(i+m,j+n)K(m,n)$. Each filter detects a pattern (an edge, a blob) everywhere. Two inductive biases: <b>locality</b> (small receptive fields) and <b>weight sharing</b> (the same filter at every position), giving translation equivariance and far fewer parameters than a fully connected layer.</p>
<p>A convolutional layer has many filters producing many output channels. Stride and padding control output size: $\text{out}=\lfloor\frac{n+2p-k}{s}\rfloor+1$. <b>Pooling</b> (max, average) downsamples, adding some invariance.</p>
<h3>Hierarchy</h3>
<p>Stacked layers grow the receptive field: early layers detect edges and textures, later ones parts and objects. Classification networks end with global pooling and a linear layer.</p>
<h3>Landmark architectures</h3>
<ul><li>LeNet (1998, digits); AlexNet (2012, ImageNet breakthrough on GPUs); VGG (deep stacks of 3×3); </li>
<li><b>ResNet</b> (2015): residual connections $\mathbf y=\mathbf x+F(\mathbf x)$ make very deep networks trainable;</li>
<li><b>U-Net</b> (2015): encoder–decoder with skip connections for pixel-wise segmentation; standard in biomedical imaging (cell, organ and tumour segmentation);</li>
<li>EfficientNet, ConvNeXt; vision transformers (ViT) now rival or beat CNNs at scale, and hybrids are common.</li></ul>
<h3>Other uses</h3>
<p>1D convolutions on sequences (DNA motif detection: early models like DeepBind, Basenji), audio, ECG and sensor signals; 3D convolutions for CT/MRI volumes and video; graph convolutions generalise the idea to molecules and networks.</p>
''' + C('''
import torch.nn as nn
model = nn.Sequential(
    nn.Conv2d(1, 32, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),   # 28x28 -> 14x14
    nn.Conv2d(32, 64, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2),  # -> 7x7
    nn.Flatten(), nn.Linear(64 * 7 * 7, 128), nn.ReLU(), nn.Linear(128, 10))
''') + r'''
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Parameters in a conv layer with 64 input channels, 128 filters of 3×3 (with bias)?</p><details><summary>Show solution</summary><p>$128\times(64\times9+1)=73{,}856$.</p></details></div>
<div class="prob"><p>Output size: 224×224 input, 7×7 kernel, stride 2, padding 3?</p><details><summary>Show solution</summary><p>$\lfloor(224+6-7)/2\rfloor+1=112$.</p></details></div>
<div class="prob"><p>Why is U-Net's skip connection important for segmentation?</p><details><summary>Show solution</summary><p>Downsampling loses fine spatial detail; skips pass high-resolution features to the decoder so boundaries can be placed precisely.</p></details></div>
</div>
''', ['d7-10', 'd1-37'])

add('d7-14', 'Core', r'''
<p>Recurrent neural networks (RNNs) process sequences one step at a time, carrying a hidden state as memory. They dominated speech, language and time-series modelling before transformers, and their ideas live on in modern state-space models.</p>
<h2>Core ideas</h2>
<h3>The recurrence</h3>
$$\mathbf h_t=\tanh(W_h\mathbf h_{t-1}+W_x\mathbf x_t+\mathbf b),\qquad\hat{\mathbf y}_t=W_y\mathbf h_t$$
<p>The same weights apply at every step, so the network handles any sequence length. Configurations: many-to-one (sentiment of a sentence, classify an ECG), many-to-many (tagging each token), sequence-to-sequence with an encoder and decoder (translation).</p>
<h3>Training: backpropagation through time</h3>
<p>Unroll the network across time steps and backpropagate. Gradients are products of many Jacobians, so they vanish or explode over long sequences: plain RNNs struggle to remember beyond ~10–20 steps. Gradient clipping handles explosion.</p>
<h3>LSTMs and GRUs</h3>
<p>The <b>LSTM</b> adds a cell state $\mathbf c_t$ with gates (sigmoid-controlled valves): forget gate (what to erase), input gate (what to write), output gate (what to reveal). Because the cell state is updated additively, gradients flow across long spans. The <b>GRU</b> is a simpler two-gate variant. These made speech recognition, handwriting and translation practical in the 2010s.</p>
<h3>Limits and successors</h3>
<p>Sequential computation can't parallelise across time steps, which limits training speed on GPUs, and memory is compressed into a fixed-size vector. Attention (next lesson) let decoders look back at all encoder states, and transformers dropped recurrence entirely. <b>State-space models</b> (S4, Mamba) and linear-attention RNNs revive recurrence with parallel training and linear-time inference, competitive on long sequences including DNA.</p>
<h3>Time series in practice</h3>
<p>For forecasting and sensor data, also consider simpler baselines (seasonal naive, ARIMA, gradient boosting on lag features), 1D CNNs, and transformer forecasters; always validate with time-ordered splits.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>An RNN has hidden size 128 and input size 32. Parameters in the recurrence ($W_h$, $W_x$, $\mathbf b$)?</p><details><summary>Show solution</summary><p>$128\times128+128\times32+128=20{,}608$.</p></details></div>
<div class="prob"><p>If each step multiplies the gradient by 0.9, how much survives after 50 steps?</p><details><summary>Show solution</summary><p>$0.9^{50}\approx0.005$: vanishing.</p></details></div>
<div class="prob"><p>What does an LSTM's forget gate output near 1 mean?</p><details><summary>Show solution</summary><p>Keep the cell state almost unchanged: remember.</p></details></div>
</div>
''', ['d7-10'])

add('d7-15', 'Advanced', r'''
<p>Attention lets a model decide, for each element, which other elements to focus on, and to pull information from them directly. It solved the memory bottleneck of RNNs and is the core operation of transformers, which power language models, protein structure prediction and much more.</p>
<h2>Core ideas</h2>
<h3>Attention as soft lookup</h3>
<p>Think of a dictionary lookup made differentiable. Each position produces a <b>query</b> $\mathbf q$ ("what am I looking for?"), and every position offers a <b>key</b> $\mathbf k$ ("what do I contain?") and a <b>value</b> $\mathbf v$ ("what will I give?"). Compare the query with all keys, turn similarities into weights with softmax, and take the weighted average of values.</p>
$$\text{Attention}(Q,K,V)=\text{softmax}\!\left(\frac{QK^\top}{\sqrt{d_k}}\right)V$$
<p>$Q=XW_Q$, $K=XW_K$, $V=XW_V$ are learned projections of the inputs $X$ ($n$ tokens × $d$ features). The scaling by $\sqrt{d_k}$ keeps dot products from growing with dimension and saturating the softmax.</p>
<h3>Self-attention and cross-attention</h3>
<p><b>Self-attention:</b> queries, keys and values all come from the same sequence; every token can draw on every other in one step, regardless of distance. "The animal didn't cross the street because <i>it</i> was tired": the representation of "it" can attend strongly to "animal". <b>Cross-attention:</b> queries from one sequence, keys and values from another (decoder attending to encoder; text attending to image features).</p>
<h3>Multi-head attention</h3>
<p>Run $h$ attention operations in parallel with separate projections, each in a smaller dimension, then concatenate and project. Different heads learn different relations (syntax, coreference, position).</p>
<h3>Masks and position</h3>
<p>A <b>causal mask</b> (setting future scores to −∞ before softmax) stops tokens from seeing the future, required for generating text left to right. Attention ignores order by itself, so positions are injected: sinusoidal or learned position embeddings, or rotary embeddings (RoPE) that rotate queries and keys by position.</p>
<h3>Cost</h3>
<p>The score matrix is $n\times n$: time and memory grow quadratically with sequence length. Solutions: FlashAttention (exact but memory-efficient, tiles the computation in fast GPU memory), sparse and sliding-window attention, linear attention, and key–value caching during generation.</p>
''' + C('''
import torch, math
def attention(Q, K, V, causal=False):
    scores = Q @ K.transpose(-2, -1) / math.sqrt(Q.shape[-1])
    if causal:
        n = scores.shape[-1]
        scores = scores.masked_fill(torch.triu(torch.ones(n, n, dtype=torch.bool), 1), float("-inf"))
    return torch.softmax(scores, dim=-1) @ V
''') + r'''
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>One query $q=(1,0)$, keys $k_1=(1,0)$, $k_2=(0,1)$, values $v_1=10$, $v_2=0$, $d_k=2$. Output?</p><details><summary>Show solution</summary><p>Scores $1/\sqrt2=0.707$ and 0; softmax weights 0.67 and 0.33; output ≈ 6.7.</p></details></div>
<div class="prob"><p>Memory for the attention matrix with 32,000 tokens, 16-bit floats, one head?</p><details><summary>Show solution</summary><p>$32{,}000^2\times2$ bytes ≈ 2 GB per head per layer, why naive attention fails at long context.</p></details></div>
<div class="prob"><p>Why is a causal mask needed when training a language model?</p><details><summary>Show solution</summary><p>Otherwise each position could read the very token it's asked to predict, and the model would learn nothing useful for generation.</p></details></div>
</div>
''', ['d7-14', 'd1-18'])

add('d7-16', 'Advanced', r'''
<p>The transformer (Vaswani et al., 2017) is an architecture built from attention and simple feed-forward layers. Scaled up and trained to predict the next token on vast text, transformers became large language models (LLMs) like Claude, which can write, reason, code and use tools.</p>
<h2>Core ideas</h2>
<h3>The transformer block</h3>
<p>Each block has two sublayers, each wrapped with a residual connection and normalisation (pre-norm in modern models):</p>
$$\mathbf x\leftarrow\mathbf x+\text{MultiHeadAttention}(\text{Norm}(\mathbf x)),\qquad\mathbf x\leftarrow\mathbf x+\text{MLP}(\text{Norm}(\mathbf x))$$
<p>Attention mixes information across tokens; the MLP (typically 4× wider, with GELU or SwiGLU) processes each token independently and stores much of the model's knowledge. Stack dozens to over a hundred blocks. The residual stream acts as a shared workspace that layers read from and write to.</p>
<h3>Architectural families</h3>
<ul><li><b>Encoder-only</b> (BERT): bidirectional attention; good for classification and embeddings.</li>
<li><b>Decoder-only</b> (GPT-style, most LLMs): causal attention, generates text token by token.</li>
<li><b>Encoder–decoder</b> (T5, original transformer): translation, summarisation.</li></ul>
<h3>How an LLM generates</h3>
<p>Text is tokenised into subword units, embedded, passed through the stack, and the final layer outputs logits over the vocabulary. Softmax gives next-token probabilities; a decoding strategy picks one (greedy, temperature sampling, top-p); it's appended and the process repeats, reusing cached keys and values.</p>
<div class="viz" data-viz="softmax"></div>
<h3>Scale</h3>
<p>Capabilities improve predictably with parameters, data and compute (scaling laws), and some abilities appear only at scale. Frontier models have hundreds of billions to trillions of parameters, trained on trillions of tokens across thousands of GPUs. Mixture-of-experts layers activate only part of the network per token to save compute.</p>
<h3>From pretrained model to assistant</h3>
<p>Pretraining (next-token prediction) gives broad knowledge but not helpful behaviour. Then: supervised fine-tuning on demonstrations, and reinforcement learning from human or AI feedback (RLHF, constitutional methods) to make models helpful, honest and harmless. Reasoning models are further trained with RL to think step by step before answering.</p>
<h3>Strengths and limits</h3>
<p>In-context learning (following examples in the prompt), broad knowledge, code, multilingual skill. Limits: hallucination (fluent but false statements), knowledge cutoffs, sensitivity to phrasing, limited context, arithmetic slips without tools, and the difficulty of verifying reasoning. Retrieval and tool use mitigate many.</p>
<h3>Beyond language</h3>
<p>The same architecture handles images (ViT), audio, proteins (ESM), DNA, molecules, weather (GraphCast-style and transformer forecasters), and robotics policies.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Roughly, parameters per transformer block ≈ $12d^2$. With $d=4096$ and 32 blocks, how many parameters (ignoring embeddings)?</p><details><summary>Show solution</summary><p>$12\times4096^2\times32\approx6.4\times10^9$: a ~6–7B model.</p></details></div>
<div class="prob"><p>Why does lowering the sampling temperature make outputs more repetitive?</p><details><summary>Show solution</summary><p>Probability concentrates on the top tokens, so the model keeps choosing the most likely continuation.</p></details></div>
<div class="prob"><p>What role do residual connections play in a 100-layer transformer?</p><details><summary>Show solution</summary><p>They give gradients a direct path through depth and let each block make incremental updates to a shared representation, making very deep stacks trainable.</p></details></div>
</div>
''', ['d7-15'])

add('d7-17', 'Core', r'''
<p>Neural networks work with numbers, not words. Tokenisation splits text (or DNA, code, molecules) into units; embeddings map each unit to a learned vector whose geometry captures meaning. Embeddings are also the backbone of search, clustering and retrieval systems.</p>
<h2>Core ideas</h2>
<h3>Tokenisation</h3>
<p>Words are too many (and new ones appear); characters make sequences very long. <b>Subword</b> tokenisers balance the two: <b>byte-pair encoding (BPE)</b> starts from bytes or characters and repeatedly merges the most frequent adjacent pair into a new token until a vocabulary size (~30k–200k) is reached. Common words become one token; rare words split into pieces ("unbelievably" → "un", "believ", "ably"). WordPiece and SentencePiece/Unigram are alternatives.</p>
<p>Consequences: costs and context limits are counted in tokens (roughly ¾ of an English word per token; more tokens per word in many other languages); models can struggle with tasks tied to characters (counting letters, spelling) because they don't "see" letters directly; numbers tokenise unevenly, which affects arithmetic.</p>
<p>In biology: DNA as k-mers or single nucleotides, proteins as amino acids, molecules as SMILES tokens or graph nodes.</p>
<h3>Embeddings</h3>
<p>An embedding layer is a lookup table: token ID → vector of $d$ numbers, learned during training. Similar items end up close. Classic word2vec showed vector arithmetic like king − man + woman ≈ queen. In transformers, initial token embeddings are refined by context, so "bank" gets different vectors in "river bank" and "bank loan" (contextual embeddings).</p>
<h3>Sentence and document embeddings</h3>
<p>Models trained with contrastive objectives (pull matching pairs together, push others apart) map whole texts to single vectors. Similarity is usually <b>cosine similarity</b> $\frac{\mathbf a\cdot\mathbf b}{\|\mathbf a\|\|\mathbf b\|}$. Uses: semantic search, deduplication, clustering, classification with simple models, recommendation, and retrieval for RAG.</p>
<h3>Vector search</h3>
<p>Finding nearest neighbours among millions of vectors uses approximate algorithms (HNSW graphs, IVF, product quantisation) in libraries and databases (FAISS, pgvector, dedicated vector databases).</p>
<h3>Other embeddings</h3>
<p>Images (CLIP aligns images and text in one space), proteins (ESM embeddings predict function), cells (single-cell foundation models), molecules, users and items in recommenders.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Cosine similarity of (1, 2, 2) and (2, 1, 2)?</p><details><summary>Show solution</summary><p>Dot 8; norms 3 and 3; 8/9 ≈ 0.89.</p></details></div>
<div class="prob"><p>Why might a model fail to count the letter "r" in "strawberry"?</p><details><summary>Show solution</summary><p>It sees subword tokens, not individual letters, so character-level facts aren't directly visible.</p></details></div>
<div class="prob"><p>An embedding table has a 50,000-token vocabulary and dimension 1024. Parameters?</p><details><summary>Show solution</summary><p>51.2 million.</p></details></div>
</div>
''', ['d7-16'])

add('d7-18', 'Core', r'''
<p>Pretraining teaches a model general knowledge from huge unlabelled data; fine-tuning adapts it to a specific task or behaviour with much less data. This two-stage recipe is how nearly all modern AI systems, in language, vision and biology, are built.</p>
<h2>Core ideas</h2>
<h3>Pretraining objectives</h3>
<ul><li><b>Causal language modelling:</b> predict the next token (GPT-style).</li>
<li><b>Masked modelling:</b> predict hidden tokens from context (BERT, protein language models like ESM, masked image modelling).</li>
<li><b>Contrastive:</b> match paired views (CLIP image–text; augmented views of the same image).</li>
<li><b>Denoising:</b> reconstruct corrupted inputs (diffusion models).</li></ul>
<p>Pretraining is expensive (thousands of GPU-days for large models) and done once; the resulting <b>foundation model</b> is reused for many tasks.</p>
<h3>Fine-tuning approaches</h3>
<ul><li><b>Full fine-tuning:</b> update all weights on task data. Most flexible; costly; risks forgetting general skills.</li>
<li><b>Linear probing:</b> freeze the model and train a small head on its embeddings. Cheap, surprisingly strong.</li>
<li><b>Parameter-efficient fine-tuning (PEFT):</b> <b>LoRA</b> adds low-rank updates $W+BA$ (with $B$, $A$ thin matrices) to frozen weights, training ~0.1–1% of parameters; QLoRA does it on a quantised base model on a single GPU. Adapters and prompt tuning are alternatives.</li>
<li><b>Instruction tuning</b> on (instruction, response) pairs, then <b>preference optimisation</b> (RLHF, DPO) to align behaviour with what people find helpful and safe.</li></ul>
<h3>When to fine-tune vs prompt vs retrieve</h3>
<p>Try prompting first (instructions, examples). If the model lacks facts, add retrieval (RAG). Fine-tune when you need a consistent format or style, a specialised skill, lower latency or cost with a smaller model, or domain data the base model never saw. Fine-tuning teaches behaviour better than it injects facts.</p>
<h3>Practicalities</h3>
<p>Data quality beats quantity: a few thousand excellent examples often suffice. Hold out evaluation sets that match real use. Use lower learning rates than pretraining, few epochs, and watch for overfitting and <b>catastrophic forgetting</b>. Check licenses of base models and data.</p>
''' + C('''
# LoRA fine-tuning sketch with Hugging Face PEFT
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM
base = AutoModelForCausalLM.from_pretrained("some-open-model")
model = get_peft_model(base, LoraConfig(r=16, lora_alpha=32,
                       target_modules=["q_proj", "v_proj"], lora_dropout=0.05))
model.print_trainable_parameters()   # typically well under 1% of the total
''') + r'''
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>LoRA with rank 8 on a 4096×4096 weight matrix: trainable parameters vs full?</p><details><summary>Show solution</summary><p>$2\times4096\times8=65{,}536$ vs 16.8 million: about 0.4%.</p></details></div>
<div class="prob"><p>You want a chatbot to answer from your lab's 2000-page protocol manual that changes monthly. Fine-tune or RAG?</p><details><summary>Show solution</summary><p>RAG: knowledge changes often and needs citations; fine-tuning bakes in stale facts and is unreliable for factual recall.</p></details></div>
<div class="prob"><p>What is catastrophic forgetting?</p><details><summary>Show solution</summary><p>Fine-tuning on narrow data degrades the model's previous general abilities.</p></details></div>
</div>
''', ['d7-16'])

add('d7-19', 'Core', r'''
<p>Transfer learning reuses knowledge learned on one task or dataset to help another. It's why you can build a good classifier from a few hundred medical images, and it's the foundation of the pretrain-then-adapt paradigm.</p>
<h2>Core ideas</h2>
<h3>Why it works</h3>
<p>Early layers of networks learn general features (edges, textures for images; syntax for text; local motifs for sequences) useful far beyond the original task. Later layers become task-specific. Reusing the general parts saves data and compute and improves generalisation.</p>
<h3>Strategies</h3>
<ol><li><b>Feature extraction:</b> freeze the pretrained network, use its embeddings as input to a new head (logistic regression, small MLP). Best with very little data.</li>
<li><b>Fine-tuning:</b> start from pretrained weights, replace the head, train with a small learning rate. Often unfreeze progressively (head first, then later layers), or use lower learning rates for earlier layers.</li>
<li><b>Domain-adaptive pretraining:</b> continue self-supervised pretraining on in-domain unlabelled data (pathology slides, clinical notes), then fine-tune.</li></ol>
<h3>When transfer helps and when it doesn't</h3>
<p>Helps most when target data are scarce and source and target share structure. ImageNet features transfer surprisingly well to medical images, but in-domain pretrained models (on histopathology, radiology or microscopy) often do better. Negative transfer happens when domains differ fundamentally.</p>
<h3>Related ideas</h3>
<ul><li><b>Domain adaptation:</b> labelled source domain, unlabelled target domain (new hospital scanner); align feature distributions.</li>
<li><b>Multi-task learning:</b> one model trained on several related tasks shares representations.</li>
<li><b>Few-shot and zero-shot learning:</b> large pretrained models solve new tasks from a few examples or a description (CLIP zero-shot classification; LLM in-context learning).</li>
<li><b>Knowledge distillation:</b> a small student model learns from a large teacher's outputs.</li></ul>
''' + C('''
import torch.nn as nn, torchvision
m = torchvision.models.resnet50(weights="IMAGENET1K_V2")
for p in m.parameters():
    p.requires_grad = False            # freeze backbone
m.fc = nn.Linear(m.fc.in_features, 3)  # new head for 3 tissue classes
# train only m.fc first; later unfreeze layer4 with a smaller learning rate
''') + r'''
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>You have 200 labelled microscopy images. Fine-tune all layers or extract features?</p><details><summary>Show solution</summary><p>Start with frozen features plus a simple classifier (less overfitting); try light fine-tuning of top layers with strong augmentation and cross-validation.</p></details></div>
<div class="prob"><p>Why use a smaller learning rate when fine-tuning than when training from scratch?</p><details><summary>Show solution</summary><p>Pretrained weights are already good; large updates would destroy useful features.</p></details></div>
<div class="prob"><p>What's knowledge distillation good for in deployment?</p><details><summary>Show solution</summary><p>Producing a smaller, faster model that retains much of a large model's accuracy for edge devices or low-latency serving.</p></details></div>
</div>
''', ['d7-18', 'd7-13'])

add('d7-20', 'Core', r'''
<p>Retrieval-augmented generation (RAG) gives a language model access to an external knowledge source at question time: retrieve relevant documents, put them in the prompt, and have the model answer from them. It reduces hallucination, keeps knowledge current, and enables citations.</p>
<h2>Core ideas</h2>
<h3>The pipeline</h3>
<ol><li><b>Ingest:</b> collect documents; clean; split into chunks (a few hundred tokens, often overlapping, respecting sections).</li>
<li><b>Index:</b> embed each chunk into a vector; store with metadata (source, date, section) in a vector index. Often also a keyword index (BM25).</li>
<li><b>Retrieve:</b> embed the query; find nearest chunks (and keyword matches: <b>hybrid search</b>); filter by metadata.</li>
<li><b>Rerank:</b> a cross-encoder scores query–chunk pairs more accurately; keep the top few.</li>
<li><b>Generate:</b> prompt the LLM with the question and retrieved chunks, instructing it to answer only from them and cite sources.</li></ol>
<h3>Where RAG fails, and fixes</h3>
<ul><li><b>Retrieval misses:</b> the answer isn't in the top-k. Fix chunking, add hybrid search, query rewriting, multiple query variants, better embeddings.</li>
<li><b>Lost context:</b> chunks lack surrounding information (a table without its caption). Add parent documents or contextual chunk summaries.</li>
<li><b>Multi-hop questions</b> needing several documents: iterative or agentic retrieval.</li>
<li><b>Model ignores or contradicts sources:</b> stronger instructions, citation requirements, answer verification.</li>
<li><b>Stale or conflicting documents:</b> metadata, dates, deduplication.</li>
<li><b>Prompt injection</b> hidden in retrieved documents: treat retrieved text as data, not instructions.</li></ul>
<h3>Evaluation</h3>
<p>Measure retrieval (recall@k, MRR on a labelled question set) separately from generation (faithfulness to sources, answer correctness, citation accuracy). Build a test set of real questions with known answers before tuning anything.</p>
''' + C('''
def answer(question, index, llm, k=5):
    hits = index.search(embed(question), k=20)          # vector (+ keyword) search
    top = rerank(question, hits)[:k]
    context = "\n\n".join(f"[{i+1}] {h.text} (source: {h.source})" for i, h in enumerate(top))
    prompt = (f"Answer using only the sources below and cite them like [1]. "
              f"If the answer isn't there, say so.\n\n{context}\n\nQuestion: {question}")
    return llm(prompt)
''') + r'''
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Users ask about "EGFR T790M" and vector search returns generic EGFR text. What retrieval change helps?</p><details><summary>Show solution</summary><p>Hybrid search with keyword matching (exact mutation names), plus reranking.</p></details></div>
<div class="prob"><p>How would you check whether bad answers come from retrieval or generation?</p><details><summary>Show solution</summary><p>Inspect whether the correct passage was retrieved (retrieval recall). If it was and the answer is still wrong, the problem is generation.</p></details></div>
<div class="prob"><p>Why are long chunks not always better?</p><details><summary>Show solution</summary><p>Embeddings of long chunks blur several topics, reducing retrieval precision, and they use up context with irrelevant text.</p></details></div>
</div>
''', ['d7-17'])
