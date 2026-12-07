L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-36', 'Advanced', r'''
<p>Information theory, founded by Claude Shannon in 1948, measures information precisely. It sets the limits of data compression and communication, and its quantities (entropy, cross-entropy, KL divergence, mutual information) are everywhere in machine learning, statistical physics and neuroscience.</p>

<h2>Core ideas</h2>
<h3>Surprise and entropy</h3>
<p>The information in an outcome of probability $p$ is $-\log_2p$ bits: rare events are more surprising. A fair coin flip carries 1 bit; a 1-in-1024 event carries 10. <b>Entropy</b> is the average surprise:</p>
$$H(X)=-\sum_xp(x)\log_2p(x)$$
<p>It's maximised by the uniform distribution ($\log_2n$ bits for $n$ outcomes) and zero when the outcome is certain. A biased coin with $p=0.9$ has $H\approx0.47$ bits.</p>

<h3>Source coding: the compression limit</h3>
<p>Shannon proved you can't losslessly compress data below $H$ bits per symbol on average, and you can get arbitrarily close. Huffman and arithmetic coding approach the limit by giving frequent symbols short codes. English text has about 1–1.5 bits of entropy per character given context, which is why it compresses well. A language model's predictive power is literally its compression ability.</p>

<h3>Cross-entropy and KL divergence</h3>
<p>If the true distribution is $p$ but you code (or predict) with $q$:</p>
$$H(p,q)=-\sum p\log q\qquad D_{KL}(p\|q)=\sum p\log\frac pq=H(p,q)-H(p)\ge0$$
<p>KL divergence is the extra cost of using the wrong model; it's zero only if $q=p$, and it's not symmetric. <b>Training a classifier with cross-entropy loss is minimising KL divergence</b> from the true labels to the model's predictions, equivalent to maximum likelihood. Variational autoencoders and RLHF in language models both use KL terms explicitly.</p>

<h3>Mutual information</h3>
$$I(X;Y)=H(X)-H(X\mid Y)$$
<p>How much knowing $Y$ reduces uncertainty about $X$. Unlike correlation, it catches any kind of dependence, nonlinear included, and it's zero iff independent. Used for feature selection, in neuroscience (how much a neuron's spikes tell you about a stimulus), and in genetics.</p>

<h3>Channel capacity</h3>
<p>A noisy channel has a capacity $C$ (bits per use). Shannon's noisy-channel theorem: below $C$ you can communicate with arbitrarily small error using clever error-correcting codes; above $C$ you can't. For a bandwidth-limited channel with Gaussian noise, $C=B\log_2(1+\text{SNR})$, the Shannon–Hartley law that sets the limits of Wi-Fi and 5G.</p>

<h3>Links to physics</h3>
<p>Shannon's entropy has the same form as Gibbs' entropy in statistical mechanics, $S=-k_B\sum p_i\ln p_i$. Landauer's principle: erasing one bit costs at least $k_BT\ln2$ of energy. Information is physical.</p>

<h2>Worked example</h2>
<div class="ex"><b>Example</b><p>A DNA position is A, C, G, T with probabilities 0.5, 0.25, 0.125, 0.125. Entropy? Design an optimal code.</p>
<p>$H=0.5(1)+0.25(2)+0.125(3)+0.125(3)=1.75$ bits. Code: A=0, C=10, G=110, T=111. Average length $=1.75$, exactly hitting the limit. (Sequence logos in bioinformatics show $2-H$ as the information content of each position.)</p></div>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Entropy of a fair 8-sided die?</p><details><summary>Show solution</summary><p>$\log_28=3$ bits.</p></details></div>
<div class="prob"><p>True label distribution $p=(1,0,0)$; model predicts $q=(0.7,0.2,0.1)$. Cross-entropy (natural log)?</p><details><summary>Show solution</summary><p>$-\ln0.7\approx0.357$ nats. That's the per-example loss a classifier minimises.</p></details></div>
<div class="prob"><p>Compute $D_{KL}(p\|q)$ and $D_{KL}(q\|p)$ for $p=(0.5,0.5)$, $q=(0.9,0.1)$ in bits.</p><details><summary>Show solution</summary><p>$p\|q$: $0.5\log_2\frac{0.5}{0.9}+0.5\log_2\frac{0.5}{0.1}=-0.424+1.161=0.737$. $q\|p$: $0.9\log_21.8+0.1\log_20.2=0.763-0.232=0.531$. Not symmetric.</p></details></div>
<div class="prob"><p>A channel has 1 MHz bandwidth and SNR of 15. Capacity?</p><details><summary>Show solution</summary><p>$10^6\log_216=4$ Mbit/s.</p></details></div>
</div>
''', ['d1-25', 'd1-7'])
