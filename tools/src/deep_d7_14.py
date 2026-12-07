L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-14', 'Core', r'''
<p>Read this sentence one word at a time, and notice that you understand each word in the light of the ones before it. "The bank was steep" and "the bank was closed" share three words, but by "steep" you know it was a river. To process a sequence (words, heartbeats, stock prices, DNA bases) a model needs memory: a running summary of what it has seen so far, updated with each new element. A <b>recurrent neural network</b> (RNN) is exactly that: one small network applied over and over, passing a memory vector from each step to the next. RNNs ran speech recognition, translation and handwriting recognition through the 2010s. Their central weakness, forgetting over long spans, explains why the transformer replaced them, and their core idea is returning in modern state-space models.</p>

<h2>Core ideas</h2>

<h3>1. The recurrence</h3>
<p>At each time step $t$, an RNN takes the new input $\mathbf x_t$ and its previous <b>hidden state</b> $\mathbf h_{t-1}$, and produces a new hidden state. The update is a single layer, the same one at every step.</p>
$$\mathbf h_t=\tanh(W_h\mathbf h_{t-1}+W_x\mathbf x_t+\mathbf b),\qquad\hat{\mathbf y}_t=W_y\mathbf h_t.$$
<p>The hidden state is the network's memory: a fixed-size vector that must summarise everything relevant from the past. Because the same weights $W_h,W_x$ are used at every step, the network handles sequences of any length with a fixed number of parameters, just as a convolution reuses one filter across positions. It is weight sharing across <em>time</em>.</p>
<p>Different tasks read the outputs differently. <b>Many-to-one</b>: read only the final state (classify a sentence's sentiment, or an ECG as normal or abnormal). <b>Many-to-many</b>: an output at every step (label each word's part of speech). <b>Sequence-to-sequence</b>: an encoder RNN reads the input into a final state, and a decoder RNN, starting from that state, generates the output one element at a time (translation).</p>

<h3>2. Training: backpropagation through time</h3>
<p>To train, <b>unroll</b> the loop: draw the network once per time step, a long chain of copies sharing weights. That is an ordinary deep network, and backpropagation works on it. Because the weights are shared, each weight's gradient is the sum of its gradients from every time step. This is <b>backpropagation through time</b>. For very long sequences, gradients are often only carried back a fixed number of steps (truncated BPTT) to save memory.</p>

<h3>3. Why plain RNNs forget</h3>
<p>How does the loss at step 50 depend on the input at step 1? Through 49 applications of the recurrence. By the chain rule the gradient includes the product</p>
$$\frac{\partial\mathbf h_{50}}{\partial\mathbf h_1}=\prod_{t=2}^{50}\frac{\partial\mathbf h_t}{\partial\mathbf h_{t-1}},$$
<p>and each factor is roughly $W_h$ times the tanh derivative (at most 1). Multiply 49 such factors. If their typical size is below 1, say 0.9, the product is $0.9^{49}\approx0.006$: the gradient <b>vanishes</b>, and the network cannot learn that step 1 mattered. If it is above 1, the product <b>explodes</b>. Explosion is easily handled by <b>gradient clipping</b> (cap the gradient's length). Vanishing is not, so plain RNNs in practice remember only about 10 to 20 steps.</p>

<h3>4. LSTMs: a memory lane with gates</h3>
<p>The <b>long short-term memory</b> (LSTM, 1997) adds a second state, the <b>cell state</b> $\mathbf c_t$, and changes how it is updated. Three <b>gates</b>, each a sigmoid layer outputting numbers between 0 and 1 from $\mathbf h_{t-1}$ and $\mathbf x_t$, act as valves:</p>
<ul>
<li><b>Forget gate</b> $\mathbf f_t$: how much of each entry of the old cell state to keep.</li>
<li><b>Input gate</b> $\mathbf i_t$: how much of a new candidate $\tilde{\mathbf c}_t$ (a tanh layer) to write.</li>
<li><b>Output gate</b> $\mathbf o_t$: how much of the cell to reveal as the hidden state.</li>
</ul>
$$\mathbf c_t=\mathbf f_t\odot\mathbf c_{t-1}+\mathbf i_t\odot\tilde{\mathbf c}_t,\qquad\mathbf h_t=\mathbf o_t\odot\tanh(\mathbf c_t),$$
<p>where $\odot$ is entry-by-entry multiplication. The key is that the cell state is updated by <em>adding</em>, not by passing through a squashing layer. So $\frac{\partial\mathbf c_t}{\partial\mathbf c_{t-1}}\approx\mathbf f_t$: if the forget gate is near 1, the gradient passes back almost unchanged, step after step. The network can learn to hold information for hundreds of steps by keeping the gate open, and to wipe it when it is no longer needed. This is the same idea as a residual connection, applied over time. The <b>GRU</b> is a simpler variant with two gates and no separate cell state, often just as good.</p>

<h3>5. Why transformers took over</h3>
<p>Two limits remained. First, the computation is <b>sequential</b>: step 100 cannot start until step 99 is done, so training cannot use a GPU's parallelism across time. Second, everything the encoder read must squeeze through one fixed-size vector, a <b>bottleneck</b> that hurts long inputs. <b>Attention</b> (next lesson) first relieved the bottleneck by letting the decoder look back at all encoder states directly. Then the transformer dropped recurrence entirely: every position attends to every other in parallel. On GPUs, that won.</p>

<h3>6. Recurrence returns: state-space models</h3>
<p>Transformers' cost grows with the square of the sequence length, which hurts for very long inputs like whole genomes or hours of audio. <b>State-space models</b> (S4, Mamba) are carefully designed recurrences, often with linear updates, that can be trained in parallel (by unrolling the linear recurrence mathematically) yet run step by step with constant memory at inference. They are competitive on long sequences, including DNA, and hybrid models mix them with attention.</p>

<h3>7. Time series in practice</h3>
<p>For forecasting and sensor data, an RNN is rarely the first thing to try. Start with simple baselines: "same as last week" (seasonal naive), ARIMA, or gradient boosting on lagged features (the value 1, 7 and 30 days ago, rolling means). Then consider 1D CNNs, RNNs or transformer forecasters if they beat the baselines. Always validate with time-ordered splits: train on the past, test on the future.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: running a tiny RNN</b>
<p>Scalar RNN: $h_t=\tanh(0.5h_{t-1}+x_t)$, $h_0=0$, inputs $1,0,0$.</p>
<p>$h_1=\tanh(1)=0.76$. $h_2=\tanh(0.38)=0.36$. $h_3=\tanh(0.18)=0.18$. The memory of the first input fades by about half each step: with recurrent weight 0.5, an event is mostly forgotten in a few steps.</p></div>
<div class="ex"><b>Example 2: counting parameters</b>
<p>Hidden size 128, input size 32. Parameters in a plain RNN cell and in an LSTM?</p>
<p>RNN: $128\times128+128\times32+128=20{,}608$. An LSTM has four such blocks (three gates and the candidate): $4\times20{,}608=82{,}432$.</p></div>
<div class="ex"><b>Example 3: gates as memory</b>
<p>An LSTM cell entry has $c_{t-1}=2$. Forget gate 0.95, input gate 0.1, candidate $-1$. New value? What if the forget gate were 0.1 and input gate 0.9?</p>
<p>$0.95(2)+0.1(-1)=1.8$: mostly remembered. $0.1(2)+0.9(-1)=-0.7$: the old memory is wiped and replaced. Over 50 steps with forget gate 0.99, $0.99^{50}=0.6$ of a gradient survives; with a plain RNN factor of 0.9, only 0.005.</p></div>

<div class="ex"><b>Example 4: backpropagation through time on two steps</b>
<p>Linear scalar RNN $h_t=wh_{t-1}+x_t$, $h_0=0$, inputs $x_1=1$, $x_2=0$, loss $L=\frac12(h_2-1)^2$, with $w=0.5$. Find $\frac{dL}{dw}$.</p>
<p>Forward: $h_1=1$, $h_2=0.5$, $L=0.125$. Backward: $\frac{\partial L}{\partial h_2}=h_2-1=-0.5$. The weight is used at two steps. At step 2, $h_2=wh_1+x_2$ gives a direct contribution $\frac{\partial h_2}{\partial w}=h_1=1$. At step 1, $h_1=wh_0+x_1$ gives $\frac{\partial h_1}{\partial w}=h_0=0$, carried to $h_2$ through the factor $w$. Total $\frac{dL}{dw}=-0.5\times(1+0.5\times0)=-0.5$. Increasing $w$ helps, because it lets more of the first input survive to step 2. With longer sequences the sum has one term per step, each multiplied by a power of $w$, which is exactly where vanishing comes from.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Random train/test splits on time series.</b> Future information leaks into training.</li>
<li><b>Forgetting gradient clipping</b> when training RNNs: a single exploding step can wreck the weights.</li>
<li><b>Expecting a plain RNN to remember long-range dependencies.</b> Use an LSTM, GRU, attention or a state-space model.</li>
<li><b>Skipping simple baselines</b> in forecasting; they are often hard to beat.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>What is the hidden state, and why can an RNN process sequences of any length?</li>
<li>Why do gradients vanish over long sequences in a plain RNN?</li>
<li>How does the additive cell-state update in an LSTM keep gradients alive?</li>
<li>What two limitations of RNNs did transformers remove?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>An RNN has hidden size 128 and input size 32. Parameters in the recurrence ($W_h$, $W_x$, $\mathbf b$)?</p><details><summary>Show solution</summary><p>$128\times128+128\times32+128=20{,}608$.</p></details></div>
<div class="prob"><p>If each step multiplies the gradient by 0.9, how much survives after 50 steps?</p><details><summary>Show solution</summary><p>$0.9^{50}\approx0.005$: vanishing.</p></details></div>
<div class="prob"><p>What does an LSTM forget gate near 1 mean? Near 0?</p><details><summary>Show solution</summary><p>Near 1: keep the cell state almost unchanged (remember). Near 0: erase it.</p></details></div>
<div class="prob"><p>Scalar RNN $h_t=\tanh(2h_{t-1}+x_t)$, $h_0=0$, inputs $0.1,0,0$. Compute $h_1,h_2,h_3$. What do you notice?</p><details><summary>Show solution</summary><p>$h_1=\tanh(0.1)=0.10$, $h_2=\tanh(0.2)=0.20$, $h_3=\tanh(0.39)=0.37$. The state grows rather than fading (a recurrent weight above 1); tanh eventually caps it near 1.</p></details></div>
<div class="prob"><p>Which configuration (many-to-one, many-to-many, sequence-to-sequence) for: (a) detecting arrhythmia in a 30-second ECG; (b) translating a sentence; (c) labelling each base of a DNA sequence as coding or not?</p><details><summary>Show solution</summary><p>(a) Many-to-one; (b) sequence-to-sequence; (c) many-to-many.</p></details></div>
<div class="prob"><p>Why can't an RNN's training be parallelised across time steps?</p><details><summary>Show solution</summary><p>Each hidden state depends on the previous one, so step $t$ must wait for step $t-1$.</p></details></div>
<div class="prob"><p>An LSTM cell has $c_{t-1}=1$, forget gate 0.5, input gate 0.5, candidate 1, output gate 1. Find $c_t$ and $h_t$.</p><details><summary>Show solution</summary><p>$c_t=0.5+0.5=1$; $h_t=\tanh(1)=0.76$.</p></details></div>
<div class="prob"><p>You need to forecast daily electricity demand. Name two baselines to beat before trying an LSTM.</p><details><summary>Show solution</summary><p>Same day last week (seasonal naive); gradient boosting on lagged values, day of week and temperature (or ARIMA).</p></details></div>
</div>
''', ['d7-10'])
