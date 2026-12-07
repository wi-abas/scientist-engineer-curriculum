import html
L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))
def C(s): return '<pre><code>' + html.escape(s.strip('\n')) + '</code></pre>'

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
