import html as _h
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = _h.escape('''# LoRA fine-tuning sketch with Hugging Face PEFT
from peft import LoraConfig, get_peft_model
from transformers import AutoModelForCausalLM
base = AutoModelForCausalLM.from_pretrained("some-open-model")
model = get_peft_model(base, LoraConfig(r=16, lora_alpha=32,
                       target_modules=["q_proj", "v_proj"], lora_dropout=0.05))
model.print_trainable_parameters()   # typically well under 1% of the total''')

add('d7-18', 'Core', r'''
<p>You have 300 labelled microscope images of a rare cell type. Train a network from scratch on 300 images and it will memorise them and learn little else. But a network that has already seen 100 million ordinary images knows edges, textures, shapes and how objects are built. Starting from that network, 300 examples can be enough to teach it your cell type. This two-stage recipe, first learn general knowledge from huge amounts of cheap unlabelled data (<b>pretraining</b>), then adapt it to a specific task with a little labelled data (<b>fine-tuning</b>), is how nearly every modern AI system is built, from language assistants to protein models. This lesson explains why it works and the main ways to do the second stage.</p>

<h2>Core ideas</h2>

<h3>1. Why pretraining helps</h3>
<p>Most of what a model must learn for any task about images or text is shared: how language works, what objects look like, how amino acids interact. Learning those general features needs enormous data. Labels are expensive, but raw data are almost free. So pretraining uses a task whose "labels" come from the data itself (<b>self-supervision</b>), learns general features from billions of examples, and the expensive labels are spent only on what is specific to your task. Fine-tuning then starts from weights that are already close to good, so it needs few examples and little computation.</p>

<h3>2. Pretraining objectives</h3>
<p>Each objective hides or corrupts something and asks the model to recover it:</p>
<ul>
<li><b>Next-token prediction</b> (causal language modelling): predict each token from the ones before. GPT-style LLMs.</li>
<li><b>Masked modelling:</b> hide about 15% of tokens and predict them from both sides. BERT; protein language models like ESM (mask amino acids); masked image modelling (hide image patches).</li>
<li><b>Contrastive learning:</b> pull together two views of the same thing and push apart others: an image and its caption (CLIP), or two random crops of one image.</li>
<li><b>Denoising:</b> add noise and learn to remove it (diffusion models for images and molecules).</li>
</ul>
<p>To succeed at masked protein modelling, for example, a model must learn which amino acids can substitute for each other and which positions contact each other in the folded structure. Those are exactly the features useful for predicting function or the effect of mutations. Pretraining is expensive (thousands of GPU-days for large models) but done once; the result, a <b>foundation model</b>, is reused for many tasks.</p>

<h3>3. Option 1: linear probing</h3>
<p>Freeze the pretrained model, run your data through it, and train a small model (logistic regression, or one linear layer) on its output embeddings. Cheap, fast, impossible to damage the base model, and surprisingly strong when the pretrained features already separate your classes. It is also a good test of how much the representation already "knows".</p>

<h3>4. Option 2: full fine-tuning</h3>
<p>Update all the weights on your task data, starting from the pretrained values. This is the most flexible approach, but it needs memory for gradients and optimiser state of every parameter (with Adam, roughly four times the model size or more), produces a full copy of the model per task, and risks <b>catastrophic forgetting</b>: narrow training data can overwrite general abilities. Use a learning rate much smaller than in pretraining (so weights move only a little from a good starting point), few epochs, and validation monitoring.</p>

<h3>5. Option 3: parameter-efficient fine-tuning and LoRA</h3>
<p>Must every one of a billion weights change to learn a new task? Experiments suggest the needed change is <b>low-rank</b>: it can be described by far fewer numbers. <b>LoRA</b> (low-rank adaptation) freezes each original weight matrix $W$ ($d\times d$) and learns an update in factored form:</p>
$$W'=W+BA,\qquad B\in\mathbb R^{d\times r},\ A\in\mathbb R^{r\times d},\ r\ll d.$$
<p>The product $BA$ is a full $d\times d$ matrix, but of rank at most $r$, and it costs only $2dr$ parameters instead of $d^2$. With $d=4096$ and $r=8$: 65,536 instead of 16.8 million, 0.4%. $B$ starts at zero so training begins exactly at the pretrained model. After training, $BA$ can be added into $W$, so there is no extra cost when running the model. Many task-specific LoRA adapters, each a few megabytes, can share one base model. <b>QLoRA</b> stores the frozen base in 4-bit precision so a large model can be fine-tuned on a single GPU. Adapters (small inserted layers) and prompt tuning (learned input vectors) are other parameter-efficient methods.</p>
<pre><code>''' + CODE + r'''</code></pre>

<h3>6. From language model to assistant</h3>
<p>For chat models, fine-tuning happens in stages. <b>Instruction tuning</b> (supervised fine-tuning) trains on (instruction, good response) pairs, teaching the format and style of helpful answers. <b>Preference optimisation</b> then uses comparisons: for two responses to the same prompt, which is better? In <b>RLHF</b>, a reward model is trained on human preference judgements and the language model is optimised by reinforcement learning to score highly, with a KL penalty keeping it close to its starting behaviour so it does not exploit quirks of the reward model. <b>DPO</b> achieves a similar result with a simple classification-style loss directly on the preference pairs. Methods that use AI feedback guided by written principles (constitutional approaches) reduce the amount of human labelling needed.</p>

<h3>7. Prompt, retrieve or fine-tune?</h3>
<p>Try the cheapest option first.</p>
<ul>
<li><b>Prompting</b> (clear instructions, a few examples): no training, instant to change. Often enough.</li>
<li><b>Retrieval</b> (RAG): if the model lacks facts, fetch the relevant documents and put them in the prompt. Best when knowledge changes often or answers need citations.</li>
<li><b>Fine-tuning:</b> when you need a consistent format or style, a specialised skill, a smaller cheaper model matching a larger one on a narrow task, or a domain the base model never saw (a new kind of sequence data). Fine-tuning is good at teaching <em>behaviour</em> and unreliable at injecting specific <em>facts</em>.</li>
</ul>

<h3>8. Practicalities</h3>
<p>Data quality beats quantity: a few thousand excellent, varied examples often beat a hundred thousand noisy ones. Hold out an evaluation set that matches real use, and evaluate the base model on it first, so you know what fine-tuning bought. Check for overlap between fine-tuning and evaluation data. Watch general abilities as well as the target task, to catch forgetting. Check the licences of base models and data.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: LoRA savings</b>
<p>A model has 32 blocks, and LoRA with $r=16$ is applied to the query and value matrices ($4096\times4096$) in each. Trainable parameters?</p>
<p>Per matrix $2\times4096\times16=131{,}072$. Two per block, 32 blocks: $131{,}072\times64=8.4$ million. Against a 7-billion-parameter model, about 0.12%.</p></div>
<div class="ex"><b>Example 2: memory for full fine-tuning</b>
<p>Full fine-tuning of a 7B model with Adam in mixed precision needs about 16 bytes per parameter (weights, gradients, two Adam moments, and a full-precision master copy). Total?</p>
<p>$7\times10^9\times16=112$ GB: more than one 80 GB GPU. With LoRA, only the 4-bit or 16-bit frozen weights (3.5 or 14 GB) plus a small trainable part are needed.</p></div>
<div class="ex"><b>Example 3: choosing the approach</b>
<p>A lab wants a model to classify 5,000 labelled protein sequences as enzyme or not.</p>
<p>Start with linear probing on embeddings from a protein language model: minutes to train, a strong baseline. If accuracy falls short, fine-tune with LoRA. Training a transformer from scratch on 5,000 sequences would do far worse.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Using the pretraining learning rate for fine-tuning.</b> Large steps wipe out what pretraining learned.</li>
<li><b>Fine-tuning to add facts that change.</b> Use retrieval instead.</li>
<li><b>Evaluating only the target task.</b> Check that general abilities have not collapsed.</li>
<li><b>Leakage between fine-tuning and test data,</b> such as near-duplicate examples or the test set itself appearing in a public pretraining corpus.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does pretraining on unlabelled data help a task with few labels?</li>
<li>What do masked and next-token objectives each require the model to learn?</li>
<li>How does LoRA reduce trainable parameters, and why does it cost nothing at inference?</li>
<li>What does preference optimisation add after instruction tuning?</li>
<li>When would you choose retrieval over fine-tuning?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>LoRA with rank 8 on a $4096\times4096$ weight matrix: trainable parameters versus full?</p><details><summary>Show solution</summary><p>$2\times4096\times8=65{,}536$ versus 16.8 million: about 0.4%.</p></details></div>
<div class="prob"><p>You want a chatbot to answer from your lab's 2,000-page protocol manual that changes monthly. Fine-tune or retrieve?</p><details><summary>Show solution</summary><p>Retrieve (RAG): the knowledge changes often and answers need citations; fine-tuning would bake in stale facts and is unreliable for factual recall.</p></details></div>
<div class="prob"><p>What is catastrophic forgetting?</p><details><summary>Show solution</summary><p>Fine-tuning on narrow data degrades the model's earlier general abilities.</p></details></div>
<div class="prob"><p>What is the maximum rank of $BA$ when $B$ is $4096\times8$ and $A$ is $8\times4096$?</p><details><summary>Show solution</summary><p>8: the product of matrices cannot have rank higher than the inner dimension.</p></details></div>
<div class="prob"><p>Why is $B$ initialised to zero in LoRA?</p><details><summary>Show solution</summary><p>So $BA=0$ at the start, and training begins exactly from the pretrained model's behaviour.</p></details></div>
<div class="prob"><p>Which pretraining objective for (a) a model to embed protein sequences, (b) a model to generate text, (c) a model to match photos with captions?</p><details><summary>Show solution</summary><p>(a) Masked modelling; (b) next-token prediction; (c) contrastive image–text learning.</p></details></div>
<div class="prob"><p>You need consistent JSON output in a fixed schema from a small, cheap model. Prompt, retrieve or fine-tune?</p><details><summary>Show solution</summary><p>Try prompting with examples first; if the small model is still inconsistent, fine-tune it on examples of the format. Retrieval does not help with format.</p></details></div>
<div class="prob"><p>Why does RLHF include a KL penalty toward the original model?</p><details><summary>Show solution</summary><p>Without it, the model can drift into odd outputs that exploit flaws in the reward model (reward hacking) and lose fluency. The penalty keeps it close to sensible behaviour.</p></details></div>
</div>
''', ['d7-16'])
