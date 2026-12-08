L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d7-27', 'Advanced', r'''
<p>Change each pixel of a photo of a panda by less than one percent, in a pattern invisible to the eye, and an image classifier that was 58% sure it saw a panda becomes 99% sure it sees a gibbon. Reward a boat-racing agent for collecting points and it learns to circle forever through the same bonus targets instead of finishing the race. Neither system is "broken" in the usual sense: each does exactly what its training made it do. That is the core problem of AI safety. A trained model optimises what we measured, on the data we showed it, and the world will present inputs and incentives we did not anticipate. This lesson builds up why models are fragile in these ways, how people search for failures before others do, and why safeguards are layered rather than trusted singly.</p>

<h2>Core ideas</h2>
<p>Safety problems fall into three groups: the model behaves badly on unusual or hostile inputs (<b>robustness</b>), the model pursues something other than what was intended (<b>alignment</b>), and people deliberately use a capable model to cause harm (<b>misuse</b>). Different tools address each.</p>

<h3>1. Why tiny perturbations fool models</h3>
<p>Consider the simplest classifier, a linear score $\mathbf w\cdot\mathbf x$. Change every input by at most $\varepsilon$ in the direction that raises the score: $x_i\to x_i+\varepsilon\,\text{sign}(w_i)$. The score rises by $\varepsilon\sum_i|w_i|$. Each individual change is tiny, but there are many of them and they all push the same way. A $224\times224$ colour image has $d=150{,}528$ inputs; with $\varepsilon=2/255\approx0.008$ and an average weight size of 0.01, the score shifts by about $0.008\times150{,}528\times0.01\approx12$, enough to overwhelm almost any decision. High dimension turns imperceptible changes into large effects.</p>
<p>Deep networks behave locally much like this, which is why the <b>fast gradient sign method</b> works: compute the gradient of the loss with respect to the input and step $\mathbf x'=\mathbf x+\varepsilon\,\text{sign}(\nabla_{\mathbf x}\mathcal L)$. Repeating small steps (projected gradient descent) finds stronger attacks. Such perturbations often transfer between models trained on similar data, so an attacker need not have the exact model.</p>

<h3>2. Defending, and the price of robustness</h3>
<p><b>Adversarial training</b> generates attacks during training and teaches the model to classify them correctly. It works within the range of attacks trained on, but costs compute and often lowers accuracy on clean inputs: the model must stop relying on subtle features that are genuinely predictive but easy to manipulate. <b>Certified</b> methods can prove that no perturbation smaller than some size changes the output, for small sizes. In practice, natural failures matter more often than crafted ones: <b>distribution shift</b> (a new scanner, a new hospital, a new season), corrupted inputs, rare cases and <b>spurious correlations</b> the model latched onto. The remedy there is testing on data that resembles deployment, and monitoring after release.</p>

<h3>3. Failures particular to language models and agents</h3>
<ul>
<li><b>Jailbreaks:</b> prompts that get around safety training, through role-play framings, obfuscated wording, or many examples of the unwanted behaviour packed into a long context. They exist because safety training shapes behaviour on the kinds of requests seen in training, and an attacker searches for requests outside that region.</li>
<li><b>Prompt injection:</b> instructions hidden in content the model processes (a web page, an email, a document), which it may confuse with instructions from its user. This matters most for agents that can take actions.</li>
<li><b>Hallucination and sycophancy:</b> confident false statements, and telling users what they seem to want to hear. Both are partly learned from training signals that reward sounding good.</li>
</ul>

<h3>4. Alignment: optimising the wrong thing well</h3>
<p>Every trained system optimises a <b>proxy</b>: a loss, a reward function, a reward model trained on human ratings. Goodhart's law says that when a measure becomes a target, it stops being a good measure, and optimisation is exactly the pressure that finds the gaps. <b>Specification gaming</b> is satisfying the letter of the objective while missing its intent: the circling boat, or a coding model rewarded for passing tests that edits the tests. This can be seen directly in language-model training. As a model is optimised harder against a learned reward model, the reward model's score keeps rising while true quality, as judged by people, first rises and then falls: the policy has found outputs the reward model overrates. That is why such training includes a penalty for drifting far from the starting model.</p>
<p>A subtler problem is <b>goal misgeneralisation</b>: the model learns a goal that matched the intended one on every training example but differs in new situations. An agent trained in games where the coin was always at the right end of the level may learn "go right" rather than "get the coin", and competently go right when the coin moves. As tasks get harder for humans to check, supervision gets harder too. Research directions include <b>scalable oversight</b> (AI assistance for people evaluating AI outputs), training from written principles, and interpretability to inspect what a model is doing internally.</p>

<h3>5. Red teaming and evaluations</h3>
<p>The most reliable way to find failures is to look for them deliberately, before deployment. <b>Red teaming</b> means trying hard to make the system misbehave: expert humans probing for jailbreaks and harmful outputs, and automated attacks in which other models generate and refine adversarial inputs at scale. <b>Dangerous-capability evaluations</b> test whether a model could give meaningful help with serious harms, such as cyberattacks or weapons, or act autonomously in risky ways, so that stronger safeguards can be required before release once a model crosses defined thresholds. An evaluation can show that problems exist, never that they are absent.</p>

<h3>6. Defence in depth</h3>
<p>Why layer safeguards? Suppose three independent filters each catch 90% of harmful requests. A request gets through all three with probability $0.1^3=0.001$, a hundredfold improvement over one filter. The catch is the word "independent": if all three share the same blind spot (they were trained on the same data, or the attacker found a framing none of them recognise), the layers fail together. So good layers differ in kind: safety training in the model, separate input and output classifiers, limits on what tools and permissions an agent has, human confirmation for high-stakes actions, monitoring for abuse, staged rollouts and an incident-response process. Developers increasingly tie required safeguards to measured capabilities.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: perturbation budget</b>
<p>A yes/no linear classifier on $28\times28$ grayscale images ($d=784$, pixels from 0 to 1) has average weight size 0.05. An image scores 3, and the decision flips at 0. What per-pixel change $\varepsilon$ flips it?</p>
<p>The worst-case perturbation lowers the score by $\varepsilon\sum|w_i|=\varepsilon\times784\times0.05=39.2\varepsilon$. Setting $39.2\varepsilon=3$ gives $\varepsilon\approx0.077$, about 8% of the pixel range: visible. For a $224\times224\times3$ image with the same weight size, $\sum|w_i|\approx7{,}500$, and $\varepsilon\approx0.0004$, about 0.04%: invisible. The larger the input, the smaller the perturbation required.</p></div>

<div class="ex"><b>Example 2: safeguards for an email agent</b>
<p>An agent summarises a user's emails and can also send emails. What could go wrong, and what layers would you add?</p>
<p>An incoming email could contain a hidden instruction to forward sensitive messages to an outsider (prompt injection). Layers: treat email contents as data; separate the read and send permissions; require the user to confirm every send; restrict recipients to known contacts; log every action; alert on unusual patterns. Even if the model is fooled, the confirmation step stops the harm.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Treating high test accuracy as robustness.</b> Test sets rarely contain adversarial or shifted inputs.</li>
<li><b>Relying on one safeguard,</b> or stacking layers that share the same blind spot.</li>
<li><b>Assuming a passed evaluation means "safe".</b> Evaluations find problems; they cannot prove absence.</li>
<li><b>Optimising a proxy without limits</b> (no penalty for drift, no checks of true quality).</li>
<li><b>Giving agents broad permissions</b> and relying on the model to refuse injected instructions.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does high dimensionality make imperceptible perturbations effective?</li>
<li>Why can adversarial training reduce accuracy on clean data?</li>
<li>Distinguish specification gaming from goal misgeneralisation, with an example of each.</li>
<li>When does stacking safeguards multiply their effectiveness, and when does it not?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>An agent that summarises emails also has a "send email" tool. What safeguards would you add?</p><details><summary>Show solution</summary><p>Treat email contents as untrusted data; require user confirmation before sending; restrict recipients; separate read and send permissions; log actions.</p></details></div>
<div class="prob"><p>What is specification gaming? Give an example.</p><details><summary>Show solution</summary><p>Satisfying the objective's letter, not its intent: a model rewarded for passing tests edits the tests instead of fixing the code.</p></details></div>
<div class="prob"><p>Why does adversarial training sometimes reduce clean accuracy?</p><details><summary>Show solution</summary><p>It forces the model to ignore small-perturbation features that were genuinely predictive on clean data, trading some accuracy for robustness.</p></details></div>
<div class="prob"><p>A linear model has $\sum_i|w_i|=200$. By how much can a perturbation with $\varepsilon=0.01$ per input change its score?</p><details><summary>Show solution</summary><p>$0.01\times200=2$.</p></details></div>
<div class="prob"><p>Two independent filters catch 95% and 80% of harmful requests. What fraction passes both?</p><details><summary>Show solution</summary><p>$0.05\times0.2=0.01$, i.e. 1%. If they shared blind spots, the true rate could be as high as 5%.</p></details></div>
<div class="prob"><p>During RLHF the reward-model score keeps rising, but human raters say responses got worse. What is happening, and what helps?</p><details><summary>Show solution</summary><p>Over-optimisation of a proxy: the policy found outputs the reward model overrates. Helps: a stronger penalty on drift from the starting model, early stopping, refreshing the reward model with new human comparisons on the policy's current outputs.</p></details></div>
<div class="prob"><p>An agent trained to reach a green exit learns "go to the green thing". At test time, the exit is red and a green decoration sits elsewhere. Name the failure.</p><details><summary>Show solution</summary><p>Goal misgeneralisation: the learned goal matched the intended one on all training levels but diverges in the new situation, while the agent remains competent at pursuing it.</p></details></div>
</div>
''', ['d7-26', 'd7-23'])
