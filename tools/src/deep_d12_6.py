import html as _h
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

C1 = _h.escape('''import torch
x = torch.tensor([2.0], requires_grad=True)
y = (x ** 3 + 2 * x).sum()
y.backward()
print(x.grad)        # 3x^2 + 2 = 14''')

C2 = _h.escape('''import torch, torch.nn as nn
from torch.utils.data import DataLoader, TensorDataset

model = nn.Sequential(nn.Linear(20, 128), nn.ReLU(), nn.Dropout(0.2), nn.Linear(128, 2))
device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)
opt = torch.optim.AdamW(model.parameters(), lr=3e-4, weight_decay=1e-2)
loss_fn = nn.CrossEntropyLoss()          # takes raw logits
loader = DataLoader(TensorDataset(X, y), batch_size=64, shuffle=True, num_workers=4)

for epoch in range(20):
    model.train()                        # dropout on
    for xb, yb in loader:
        xb, yb = xb.to(device), yb.to(device)
        opt.zero_grad()                  # 1. clear old gradients
        loss = loss_fn(model(xb), yb)    # 2. forward pass and loss
        loss.backward()                  # 3. backpropagation
        opt.step()                       # 4. update weights
    model.eval()                         # dropout off
    with torch.no_grad():                # no graph needed for evaluation
        val_loss = loss_fn(model(Xval.to(device)), yval.to(device)).item()''')

C3 = _h.escape('''class SmallNet(nn.Module):
    def __init__(self, n_in, n_hidden, n_out):
        super().__init__()
        self.fc1 = nn.Linear(n_in, n_hidden)
        self.fc2 = nn.Linear(n_hidden, n_out)
    def forward(self, x):
        return self.fc2(torch.relu(self.fc1(x)))''')

add('d12-6', 'Core', r'''
<p>In the lesson on neural networks you wrote the backward pass by hand: the chain rule through tanh, the gradient of every weight, all spelled out in NumPy. It worked for two layers. For a transformer with 100 layers, attention, normalisation and residual connections, deriving and coding every gradient by hand would take weeks and be full of bugs. <b>PyTorch</b> removes that burden. You write only the forward computation, in ordinary Python; PyTorch records what you did and computes every gradient automatically, and it runs the arithmetic on a GPU, often 10 to 100 times faster than a CPU. It is the most widely used framework in deep learning research.</p>

<h2>Core ideas</h2>

<h3>1. Tensors: NumPy arrays that know where they live</h3>
<p>A <b>tensor</b> is a multi-dimensional array, like a NumPy array, with the same slicing, broadcasting and maths. Two additions matter. A tensor has a <b>device</b> (CPU or GPU), and operations run where the data are; you move tensors with <code>.to("cuda")</code>, and all tensors in one operation must be on the same device. And a tensor can <b>track gradients</b>.</p>

<h3>2. Autograd: recording the forward pass</h3>
<p>Mark a tensor with <code>requires_grad=True</code> and PyTorch records every operation applied to it, building a graph of the computation as it runs. Calling <code>.backward()</code> on a scalar result walks that graph in reverse, applying each operation's local derivative rule (exactly the backpropagation of the earlier lesson), and stores the gradient in each input's <code>.grad</code>.</p>
<pre><code>''' + C1 + r'''</code></pre>
<p>Check: $y=x^3+2x$, $\frac{dy}{dx}=3x^2+2=14$ at $x=2$. Because the graph is built fresh on each run ("define by run"), ordinary Python <code>if</code> statements and loops inside the model just work. Two consequences to remember: gradients <b>accumulate</b> (add up) across <code>.backward()</code> calls until you clear them, and the graph holds intermediate values in memory until backward runs.</p>

<h3>3. Modules: models as objects</h3>
<p>A model is a subclass of <code>nn.Module</code>. You create its layers in <code>__init__</code> and describe the computation in <code>forward</code>. PyTorch then finds all the learnable parameters automatically (<code>model.parameters()</code>), which is what the optimiser needs.</p>
<pre><code>''' + C3 + r'''</code></pre>
<p>Built-in layers cover most needs: <code>nn.Linear</code>, <code>nn.Conv2d</code>, <code>nn.LSTM</code>, <code>nn.MultiheadAttention</code>, normalisation layers and losses. For simple stacks, <code>nn.Sequential</code> chains layers without a class.</p>

<h3>4. The training loop, line by line</h3>
<p>Every PyTorch training loop has the same four steps per batch: clear old gradients, run forward and compute the loss, backpropagate, update the weights. Around them sit data loading, moving data to the device, and switching between training and evaluation modes.</p>
<pre><code>''' + C2 + r'''</code></pre>
<p>Why each line matters. <code>zero_grad()</code>: without it, this batch's gradients add to the last batch's. <code>model.train()</code> and <code>model.eval()</code>: dropout and batch normalisation behave differently in training and use; forgetting <code>eval()</code> makes predictions noisy. <code>torch.no_grad()</code>: during evaluation there is no need to record a graph, which saves memory and time. The <code>DataLoader</code> shuffles the data, groups it into batches and loads it in parallel worker processes. For your own data, subclass <code>Dataset</code> with <code>__len__</code> (how many examples) and <code>__getitem__</code> (return example $i$). Save trained weights with <code>torch.save(model.state_dict(), path)</code>.</p>

<h3>5. Debugging and speed</h3>
<p>The single most useful test: train on <b>one small batch</b> repeatedly. A working model and loss will drive the loss close to zero within a few hundred steps. If it does not, there is a bug (a missing <code>zero_grad</code>, a loss applied to the wrong outputs, a tensor accidentally detached from the graph, labels misaligned with inputs), and no amount of hyperparameter tuning will help. Other checks: print shapes at each layer; confirm the initial loss is sensible (for $K$ balanced classes, about $\ln K$); watch for NaNs.</p>
<p>For speed: <b>mixed precision</b> (<code>torch.autocast</code>) does most arithmetic in 16-bit numbers, roughly doubling throughput on modern GPUs; <code>torch.compile</code> fuses operations; larger batches use the GPU better; more data-loader workers stop the GPU waiting for data.</p>

<h3>6. The ecosystem</h3>
<p>torchvision (image models and transforms), Hugging Face Transformers (pretrained language and vision models), PyTorch Lightning (removes training-loop boilerplate), PyTorch Geometric (graph networks), and TensorBoard or Weights &amp; Biases for tracking experiments. <b>JAX</b> is the main alternative: functional in style, with powerful transformations of whole functions (automatic vectorisation, compilation), popular in scientific computing.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: accumulating gradients</b>
<p>$x=3$ with <code>requires_grad=True</code>. Compute $y=x^2$ and call backward twice (recomputing $y$ each time) without clearing. What is <code>x.grad</code>?</p>
<p>Each backward adds $2x=6$, so 12. That is why the loop calls <code>zero_grad()</code> each step. (Deliberate accumulation is useful, though: summing gradients over several small batches simulates one large batch when memory is short.)</p></div>
<div class="ex"><b>Example 2: is the initial loss right?</b>
<p>A freshly initialised 10-class classifier starts at loss 15. What does that suggest?</p>
<p>A random model should predict roughly uniform probabilities, giving loss $-\ln\frac1{10}=2.3$. A loss of 15 means confident wrong predictions from the start: perhaps inputs are not standardised (huge activations), the initialisation is off, or softmax was applied before a loss that expects raw logits.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Forgetting <code>zero_grad()</code>.</b> Gradients pile up across steps.</li>
<li><b>Forgetting <code>model.eval()</code></b> before validation or deployment.</li>
<li><b>Applying softmax before <code>CrossEntropyLoss</code>,</b> which already includes it.</li>
<li><b>Tensors on different devices</b> (model on GPU, data on CPU): a runtime error, fixed with <code>.to(device)</code>.</li>
<li><b>Accumulating <code>loss</code> instead of <code>loss.item()</code></b> in a running total, which keeps every batch's graph alive and runs out of memory.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What does <code>requires_grad=True</code> cause PyTorch to do?</li>
<li>What are the four steps of each training iteration, and why must gradients be cleared?</li>
<li>Why wrap evaluation in <code>torch.no_grad()</code>?</li>
<li>Why is overfitting one batch a good first debugging test?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Your training loss stays flat from the start. What quick test isolates the problem?</p><details><summary>Show solution</summary><p>Try to overfit one small batch. If the loss does not fall, there is a bug in the model, loss or optimiser setup (e.g. missing <code>zero_grad</code> or a detached graph).</p></details></div>
<div class="prob"><p>Why wrap evaluation in <code>torch.no_grad()</code>?</p><details><summary>Show solution</summary><p>It skips building the autograd graph, saving memory and time.</p></details></div>
<div class="prob"><p>What does <code>model.eval()</code> change?</p><details><summary>Show solution</summary><p>Dropout is switched off and batch normalisation uses its stored running statistics instead of the current batch's.</p></details></div>
<div class="prob"><p>With <code>x = 1.0</code> (tracking gradients), <code>y = 3*x**2 + x</code>. What is <code>x.grad</code> after <code>y.backward()</code>?</p><details><summary>Show solution</summary><p>$6x+1=7$.</p></details></div>
<div class="prob"><p>What initial cross-entropy loss do you expect for a fresh 1,000-class classifier?</p><details><summary>Show solution</summary><p>About $\ln1000=6.9$.</p></details></div>
<div class="prob"><p>GPU memory runs out after a few hundred steps even though batch size is fixed. A likely cause?</p><details><summary>Show solution</summary><p>Storing loss tensors (not <code>.item()</code>) or other outputs that keep their graphs alive across steps, so memory grows every iteration.</p></details></div>
</div>
''', ['d7-10', 'd12-2'])
