L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-36', 'Advanced', r'''
<p>Play twenty questions: I think of one of a million things and you may ask only yes/no questions. How many do you need? Each well-chosen question halves the possibilities, and $2^{20}\approx10^6$, so twenty is enough. Now suppose I am far more likely to think of "cat" than anything else. You could start with "Is it a cat?" and usually win in one. So the number of questions you need depends not only on how many possibilities there are, but on how likely each is. In 1948 Claude Shannon turned this idea into a precise measure of information. It sets the limits on how far a file can be compressed and how fast a phone can send data, and its quantities (entropy, cross-entropy, KL divergence, mutual information) are the loss functions and diagnostics of modern machine learning.</p>

<h2>Core ideas</h2>

<h3>1. Surprise: information in one outcome</h3>
<p>What should the information in an event of probability $p$ be? Shannon asked for three properties. Certain events ($p=1$) carry no information. Rarer events carry more. And the information in two independent events should add: learning a coin landed heads <em>and</em> a die showed 6 should give the information of each together. Probabilities of independent events multiply, $p_1p_2$, while information must add. The only function that turns products into sums is the logarithm, which leads to the definition of the <b>surprise</b> (self-information), given below.</p>
$$I(p)=-\log_2p\ \text{bits}.$$
<p>A fair coin flip: $-\log_2\frac12=1$ bit, one yes/no question. A 1-in-1024 event: 10 bits. Using natural logarithms instead gives units called <b>nats</b> ($1$ nat $\approx1.44$ bits); machine-learning code uses nats.</p>

<h3>2. Entropy: average surprise</h3>
<p>Before the outcome is known, the expected surprise is the <b>entropy</b>:</p>
$$H(X)=-\sum_xp(x)\log_2p(x).$$
<p>It measures uncertainty: how many yes/no questions you need on average, with the best questioning strategy. Some checks:</p>
<ul>
<li>Certain outcome: $H=-1\log1=0$.</li>
<li>Uniform over $n$ outcomes: every surprise is $\log_2n$, so $H=\log_2n$. A fair 8-sided die has 3 bits. This is the largest possible entropy for $n$ outcomes: any unevenness gives you something to exploit.</li>
<li>A coin with heads probability $p$: $H=-p\log_2p-(1-p)\log_2(1-p)$. At $p=0.9$: $-0.9\log_20.9-0.1\log_20.1=0.137+0.332=0.47$ bits. Watching a heavily biased coin tells you less than half as much per flip as a fair one.</li>
</ul>

<h3>3. Compression: entropy is the limit</h3>
<p>Here is why entropy counts bits. Suppose a DNA position is A, C, G or T with probabilities $\frac12,\frac14,\frac18,\frac18$. Two bits per letter always works. But use the codes A = 0, C = 10, G = 110, T = 111. No code is the beginning of another, so a string like 0101100 decodes uniquely as A C G A. The average length is $\frac12(1)+\frac14(2)+\frac18(3)+\frac18(3)=1.75$ bits, and the entropy is also exactly 1.75 bits. Each symbol got a code length equal to its surprise, $-\log_2p$.</p>
<p>Shannon's <b>source coding theorem</b> says this is the best possible: no lossless code can average fewer than $H$ bits per symbol, and by coding long blocks of symbols together you can get as close to $H$ as you like. Huffman coding and arithmetic coding do this in practice, giving common symbols short codes. English text has 4.7 bits per letter if all 26 letters were equally likely ($\log_226$), but given the context of the preceding text it is closer to 1 bit per letter. That redundancy is why zip files shrink text so much. It also means a better predictor is a better compressor: a language model that assigns high probability to the actual next word can encode text in fewer bits.</p>

<h3>4. Cross-entropy and KL divergence: the cost of a wrong model</h3>
<p>Suppose the true distribution is $p$, but you build your code (or your predictions) from a model $q$. Symbol $x$ gets code length $-\log q(x)$, but it occurs with frequency $p(x)$. The average length is the <b>cross-entropy</b></p>
$$H(p,q)=-\sum_xp(x)\log q(x).$$
<p>The excess over the best possible is the <b>Kullback–Leibler (KL) divergence</b>:</p>
$$D_{KL}(p\,\|\,q)=H(p,q)-H(p)=\sum_xp(x)\log\frac{p(x)}{q(x)}.$$
<p>It is never negative (Gibbs' inequality) and is zero only when $q=p$: you cannot beat the code built for the truth. It is <b>not symmetric</b>: $D_{KL}(p\|q)$ heavily penalises a $q$ that gives near-zero probability where $p$ has real mass, because $\log\frac pq$ blows up there.</p>
<p><b>Why this is the classification loss.</b> For one training example with true class $c$, the "true distribution" puts all its weight on $c$, so $H(p)=0$ and the cross-entropy is just $-\log q(c)$: minus the log of the probability the model gave the right answer. Averaging over the data gives the standard cross-entropy loss. Minimising it is minimising KL divergence from the data to the model, which is the same as maximising the likelihood. Variational autoencoders add a KL term to keep their hidden codes close to a simple distribution, and language-model fine-tuning with human feedback adds a KL penalty to stop the model drifting far from its original behaviour.</p>

<h3>5. Mutual information: how much one thing tells you about another</h3>
<p>The <b>conditional entropy</b> $H(X\mid Y)$ is the uncertainty left in $X$ once you know $Y$, averaged over $Y$. The reduction is the <b>mutual information</b>:</p>
$$I(X;Y)=H(X)-H(X\mid Y)=H(X)+H(Y)-H(X,Y).$$
<p>It is symmetric, never negative, and zero exactly when $X$ and $Y$ are independent. Unlike correlation, which only detects straight-line relationships, mutual information catches any dependence: if $Y=X^2$ with $X$ symmetric around zero, the correlation is 0 but the mutual information is large. Neuroscientists use it to ask how many bits a neuron's spikes carry about a stimulus; it is also used for feature selection and for finding co-evolving positions in protein families.</p>

<h3>6. Noisy channels and capacity</h3>
<p>Send bits down a noisy wire and some get flipped. You might think reliable communication needs ever more repetition, driving the rate to zero. Shannon's <b>noisy-channel coding theorem</b> says otherwise: every channel has a <b>capacity</b> $C$ (bits per use). Below $C$, clever error-correcting codes make the error rate as small as you like; above $C$, it is impossible. The capacity is the largest mutual information between what goes in and what comes out. For a channel of bandwidth $B$ hertz with Gaussian noise and signal-to-noise power ratio SNR, it is the <b>Shannon–Hartley law</b></p>
$$C=B\log_2(1+\text{SNR}).$$
<p>Doubling bandwidth doubles capacity, but doubling power adds only about 1 bit per use: power is the expensive route. Wi-Fi, 5G and deep-space links use codes (turbo, LDPC, polar) that come within a fraction of a decibel of this limit.</p>

<h3>7. Information is physical</h3>
<p>Shannon's formula has the same form as Gibbs' entropy in statistical mechanics, $S=-k_B\sum_ip_i\ln p_i$, which counts how many microscopic states are consistent with what you know. The link is real. <b>Landauer's principle</b> says erasing one bit must release at least $k_BT\ln2$ of heat, about $3\times10^{-21}$ J at room temperature, because erasure shrinks the number of possible states and that entropy must go somewhere. This resolves the old puzzle of Maxwell's demon, who sorts fast and slow molecules: the demon's memory must eventually be wiped, and that costs at least as much entropy as the sorting saved.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: entropy of a weather forecast</b>
<p>A town is sunny 70%, cloudy 20%, rainy 10% of days. Entropy?</p>
<p>$H=-(0.7\log_20.7+0.2\log_20.2+0.1\log_20.1)=0.360+0.464+0.332=1.16$ bits, less than the $\log_23=1.58$ of three equally likely options. A daily report could be coded in about 1.16 bits per day on average over long stretches.</p></div>
<div class="ex"><b>Example 2: a classifier's loss</b>
<p>True class is "cat". The model predicts cat 0.7, dog 0.2, fox 0.1. Cross-entropy loss in nats? What if it had predicted cat 0.01?</p>
<p>$-\ln0.7=0.357$ nats. With 0.01, $-\ln0.01=4.6$ nats, thirteen times larger. Cross-entropy punishes confident mistakes severely, which is what pushes models to stop being sure of wrong answers.</p></div>
<div class="ex"><b>Example 3: KL is not symmetric</b>
<p>$p=(0.5,0.5)$, $q=(0.9,0.1)$. Compute both KL divergences in bits.</p>
<p>$D(p\|q)=0.5\log_2\frac{0.5}{0.9}+0.5\log_2\frac{0.5}{0.1}=-0.424+1.161=0.737$. $D(q\|p)=0.9\log_21.8+0.1\log_20.2=0.763-0.232=0.531$. Different, because they weigh the mismatch by different distributions.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Mixing log bases.</b> Bits use $\log_2$, nats use $\ln$. Both are fine, but don't mix them in one calculation.</li>
<li><b>Treating KL divergence as a distance.</b> It is not symmetric and does not obey the triangle inequality.</li>
<li><b>Thinking entropy measures "meaning".</b> It measures unpredictability. Random noise has maximum entropy and no meaning.</li>
<li><b>Writing $0\log0$ as undefined.</b> By continuity ($p\log p\to0$ as $p\to0$) it counts as 0: impossible outcomes add no uncertainty.</li>
<li><b>Assuming zero correlation means independence.</b> Only zero mutual information guarantees it.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why must information be a logarithm of probability?</li>
<li>Why is the uniform distribution the one with maximum entropy?</li>
<li>Explain why cross-entropy is always at least the entropy.</li>
<li>Why is minimising cross-entropy loss the same as maximum likelihood?</li>
<li>Why does doubling signal power add so little channel capacity?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Entropy of a fair 8-sided die? Of a die that always shows 3?</p><details><summary>Show solution</summary><p>$\log_28=3$ bits; 0 bits.</p></details></div>
<div class="prob"><p>How much information is in learning that an event of probability $\frac1{32}$ happened?</p><details><summary>Show solution</summary><p>$\log_232=5$ bits.</p></details></div>
<div class="prob"><p>Entropy of a coin with $P(\text{heads})=0.25$?</p><details><summary>Show solution</summary><p>$-0.25\log_20.25-0.75\log_20.75=0.5+0.311=0.81$ bits.</p></details></div>
<div class="prob"><p>True label $p=(1,0,0)$; the model predicts $q=(0.5,0.3,0.2)$. Cross-entropy in nats? KL divergence?</p><details><summary>Show solution</summary><p>$-\ln0.5=0.693$ nats. Since $H(p)=0$, the KL divergence is also 0.693 nats.</p></details></div>
<div class="prob"><p>Symbols with probabilities $\frac12,\frac14,\frac14$. Design an optimal prefix code and give its average length.</p><details><summary>Show solution</summary><p>0, 10, 11. Average $\frac12+\frac14\cdot2+\frac14\cdot2=1.5$ bits $=H$.</p></details></div>
<div class="prob"><p>$X$ is a fair bit and $Y=X$. Find $H(X)$, $H(X\mid Y)$ and $I(X;Y)$. What if $Y$ is an independent fair bit?</p><details><summary>Show solution</summary><p>$Y=X$: 1, 0, 1 bit. Independent: 1, 1, 0.</p></details></div>
<div class="prob"><p>A channel has 1 MHz bandwidth and SNR 15. Capacity? What SNR would give 5 Mbit/s?</p><details><summary>Show solution</summary><p>$10^6\log_216=4$ Mbit/s. For 5: $\log_2(1+\text{SNR})=5$, SNR = 31, about twice the power for 25% more rate.</p></details></div>
<div class="prob"><p>English has about 1 bit of entropy per letter in context. Roughly how small could a lossless compressor make a 1,000,000-letter book stored at 8 bits per letter?</p><details><summary>Show solution</summary><p>About $10^6$ bits $=125$ kB versus 1 MB, an 8-fold reduction. Real general-purpose compressors manage 3 to 4-fold; the best model-based compressors get close to the limit.</p></details></div>
</div>
''', ['d1-25', 'd1-7'])
