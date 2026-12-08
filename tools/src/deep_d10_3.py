L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d10-3', 'Advanced', r'''
<p>Look at a face. You recognise it in about 150 ms, across changes of lighting, angle, distance and expression, even though the light hitting your retina is completely different each time. Yet a single neuron in your eye reports only how much light fell on one small patch, and does so noisily, firing a few spikes that differ from trial to trial even for an identical image. <b>Systems neuroscience</b> asks how circuits of such unreliable, narrow-minded cells produce perception, memory, decisions and movement. Its answers almost always involve two moves: build invariance through a hierarchy, and build reliability through populations.</p>

<h2>Core ideas</h2>
<p>The field sits between cellular neuroscience and psychology. Its unit of explanation is the circuit, and its tools are tuning curves, population recordings and causal manipulations.</p>

<h3>1. Hierarchies build invariance</h3>
<p>The visual pathway runs retina to thalamus to primary visual cortex (V1) and onward. V1 neurons respond to small oriented edges in a tiny patch of the visual field; as you ascend the <b>ventral stream</b> toward inferotemporal cortex, receptive fields grow and preferred features become more complex, until neurons respond to objects or faces nearly regardless of position or size. Why a hierarchy rather than one clever layer? Because invariance is built by alternating two operations. A <b>selectivity</b> step combines inputs with an AND-like rule, so a cell fires only for a particular arrangement of simpler features; a <b>pooling</b> step combines the same feature detected at several positions with an OR-like rule, so the result tolerates shifts. Repeat the pair and tolerance accumulates while specificity increases. The same alternation is what convolution and pooling do in a deep network, and networks trained to recognise objects predict ventral-stream responses better than hand-designed models. A parallel <b>dorsal stream</b> carries motion and spatial information used for action.</p>

<h3>2. Tuning curves and population codes</h3>
<p>A neuron's <b>tuning curve</b> is its average firing rate as a function of some stimulus variable, say the direction of a moving dot. Individual neurons are poor instruments: tuning is broad and spike counts are noisy, with variance roughly equal to the mean. Averaging helps. If $N$ neurons carry independent noise, the standard error of the estimate falls as $1/\sqrt N$, so 100 neurons give ten times the precision of one. This, rather than redundancy for its own sake, is one reason the brain spends thousands of cells on one variable.</p>
<p>How is the variable read out? One simple and surprisingly good scheme is the <b>population vector</b>: give each neuron a vote in the direction it prefers, weighted by its firing rate, and sum. Motor cortex population vectors predict reach direction well. A better readout weights each neuron by its reliability and by the slope of its tuning curve, because a neuron is most informative where its tuning is steepest, not where it fires hardest. One caveat: if noise is <b>correlated</b> across neurons in the same pattern as the signal, averaging cannot remove it and information saturates as $N$ grows, so measuring these correlations is a central concern.</p>

<h3>3. Low-dimensional dynamics</h3>
<p>Record a thousand neurons and you might expect a thousand independent signals. In practice the activity lies close to a <b>manifold</b> of far lower dimension, because the neurons are strongly interconnected and their dynamics are constrained by the circuit's recurrent connectivity. This is why dimensionality reduction is the default first analysis of population data, and why a motor circuit is often best described as a trajectory through a few-dimensional state space rather than by any one cell's activity.</p>

<h3>4. Memory and maps</h3>
<p> The hippocampus contains <b>place cells</b>, which fire when an animal is at a particular location, and the neighbouring entorhinal cortex contains <b>grid cells</b>, whose firing fields tile space in a hexagonal lattice (2014 Nobel Prize). Together these cells code position for both navigation and episodic memory, and the same circuits replay sequences during rest and sleep, which is thought to consolidate memories into cortex. Grid codes are efficient: several overlapping lattices of different spacing specify a location uniquely over a range far larger than any single lattice period, the same trick as a set of clock hands.</p>

<h3>5. Decisions as evidence accumulation</h3>
<p> When a monkey judges the direction of noisy moving dots, neurons in parietal and prefrontal cortex ramp up over hundreds of milliseconds, more steeply for easier stimuli, and the animal responds when activity reaches a threshold. The <b>drift-diffusion model</b> formalises this: a decision variable integrates evidence plus noise until it crosses one of two bounds. Integration is not arbitrary but the optimal way to combine independent noisy samples, since averaging $T$ of them improves the signal-to-noise ratio by $\sqrt T$. The model explains the <b>speed-accuracy trade-off</b> mechanistically: raising the bound buys accuracy with time.</p>

<h3>6. Learning signals</h3>
<p> Midbrain dopamine neurons burst to an unexpected reward, fall silent when an expected reward is omitted, and shift their burst from reward to cue once a cue reliably predicts reward. All three findings follow from one quantity, the <b>reward prediction error</b> $\delta=r+\gamma V(s')-V(s)$ used in temporal-difference learning. The match between a theory invented for machines and the firing of specific neurons is one of the clearest successes in the field.</p>

<h3>7. Methods, and why causal tests matter</h3>
<p>Modern electrode arrays record thousands of neurons at once; two-photon calcium imaging has cellular resolution but slower time resolution; fMRI and EEG cover the whole human brain with poor spatial or temporal resolution respectively. All of these are correlational. <b>Optogenetics</b> and chemogenetics, which make defined cell types controllable by light or a drug, supply the causal arm: if silencing a population abolishes the behaviour and stimulating it biases the choice, the circuit is doing something, not merely reporting. Clinical links run through the same circuits: Parkinson's disease as basal ganglia dysfunction, epilepsy as runaway network excitability, addiction and depression involving reward circuitry.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: how many neurons do you need?</b>
<p>A single neuron's spike count lets you estimate motion direction to within 30°. Assuming independent noise, how many neurons give 3° precision?</p>
<p>Precision improves as $1/\sqrt N$, so you need $N=(30/3)^2=100$ neurons. If noise is correlated along the direction the signal varies, this scaling breaks and adding neurons eventually stops helping, which is why correlation structure, not just cell count, limits performance.</p></div>
<div class="ex"><b>Example 2: reading a dopamine recording</b>
<p>A tone predicts juice. Early in training, dopamine neurons burst at juice delivery. Late in training, they burst at the tone and not at the juice. On one late trial juice is omitted and they pause below baseline. Explain all three with one equation.</p>
<p>With $\delta=r+\gamma V(s')-V(s)$: early, the juice is unpredicted ($V$ low) so $\delta&gt;0$ at delivery. Late, the tone raises $V$, so the juice contributes $\delta\approx0$, while the tone itself is an unpredicted increase in expected value and so produces the burst. On omission, $r=0$ but $V$ was high, so $\delta&lt;0$ and firing dips.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Interpreting one neuron's tuning as the code.</b> Behaviour depends on populations, and single-cell tuning can mislead about what is decodable.</li>
<li><b>Assuming more neurons always means more information.</b> Correlated noise can cap it.</li>
<li><b>Reading correlation as cause.</b> A region that is active during a task may be a bystander; causal manipulation is needed.</li>
<li><b>Treating "a network predicts these responses" as "the brain is this network".</b> Predictive success constrains hypotheses; it does not identify mechanism.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does building invariance require alternating selectivity and pooling rather than one big step?</li>
<li>Why does estimate precision improve as $\sqrt N$, and when does that fail?</li>
<li>Where on its tuning curve does a neuron carry the most information about a stimulus, and why?</li>
<li>Why does raising the decision bound trade speed for accuracy?</li>
<li>What makes optogenetics evidence different in kind from a recording?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What does a reward prediction error signal encode?</p><details><summary>Show solution</summary><p>The difference between the reward received (plus the discounted value of the new state) and the value that was predicted: positive for better than expected, zero for exactly as expected, negative for worse.</p></details></div>
<div class="prob"><p>Why record from many neurons simultaneously rather than one at a time?</p><details><summary>Show solution</summary><p>Trial-to-trial correlations, population geometry and single-trial dynamics exist only jointly; sequentially recorded neurons cannot reveal whether their noise is shared, which determines how much information the population carries.</p></details></div>
<div class="prob"><p>A place cell fires when an animal is in one location. Which brain region, and what nearby cells tile space periodically?</p><details><summary>Show solution</summary><p>Hippocampus (CA1/CA3); grid cells in medial entorhinal cortex fire on a hexagonal lattice.</p></details></div>
<div class="prob"><p>A neuron's tuning curve for orientation peaks at 90° and is flat near the peak. Is it most informative about small changes near 90°? Explain.</p><details><summary>Show solution</summary><p>No. Information about small changes depends on the slope: where the curve is flat, a small change in orientation barely changes the firing rate, so it is swamped by noise. The flanks of the tuning curve are most informative.</p></details></div>
<div class="prob"><p>Averaging 400 independent neurons gives a certain precision. How many neurons for twice that precision?</p><details><summary>Show solution</summary><p>Precision scales as $\sqrt N$, so doubling it needs $4\times400=1600$ neurons.</p></details></div>
<div class="prob"><p>In a drift-diffusion model, a drug makes reaction times longer and errors rarer. Which parameter most likely changed?</p><details><summary>Show solution</summary><p>The decision bound was raised: more evidence is accumulated before committing, which costs time and buys accuracy. A change in drift rate instead would make responses both faster and more accurate (or both slower and less accurate).</p></details></div>
<div class="prob"><p>An experiment finds that a region's activity correlates with choices. Design a test that distinguishes a causal role from a bystander.</p><details><summary>Show solution</summary><p>Manipulate it: silence the population optogenetically on random trials and see whether performance drops, and stimulate the subpopulation tuned to one option and see whether choices shift toward it in a dose-dependent way, with controls for non-specific effects such as light or movement artefacts.</p></details></div>
</div>
''', ['d4-31'])
