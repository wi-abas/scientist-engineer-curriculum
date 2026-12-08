L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d10-4', 'Advanced', r'''
<p>In 1952, working with a squid's giant nerve fibre and a hand-cranked calculating machine, Alan Hodgkin and Andrew Huxley wrote down four differential equations. Solving them by hand took weeks, and out came a nerve impulse: the right shape, the right threshold, and a conduction speed close to the measured one. Nobody had told the equations what an action potential looks like; it emerged from the physics of a membrane and two kinds of ion channel. That is the promise of <b>computational neuroscience</b>: write down mechanisms as mathematics, and see whether the behaviour of neurons, circuits and even minds follows. This lesson builds that ladder from a single membrane up to networks, learning and inference.</p>

<h2>Core ideas</h2>
<p>The strategy throughout is to model at the simplest level that can explain the data in front of you. A neuron can be a detailed electrical circuit, a leaky bucket that fires when full, or just a firing rate, and each level answers different questions.</p>

<h3>1. The membrane is an RC circuit</h3>
<p>A neuron's membrane is a thin insulating lipid layer separating two salt solutions: that is a <b>capacitor</b>. Ion channels let a little current leak through: that is a <b>resistor</b>. Pumps keep potassium concentrated inside and sodium outside, and each ion species, left to flow, would drive the voltage to its own <b>equilibrium (Nernst) potential</b>, where the electrical push exactly balances diffusion:</p>
$$E=\frac{RT}{zF}\ln\frac{[\text{out}]}{[\text{in}]}.$$
<p>At body temperature $RT/F=26.7$ mV. For potassium (5 mM outside, 140 mM inside) $E_K=26.7\ln(5/140)\approx-89$ mV; for sodium (145 out, 12 in) $E_{Na}\approx+67$ mV. At rest the membrane is mostly permeable to K⁺, so it sits near $-70$ mV. Conservation of charge then gives the basic membrane equation: the current charging the capacitor equals the injected current minus the leak,</p>
$$C\frac{dV}{dt}=-g_L(V-E_L)+I.$$
<p>Dividing by $g_L$ gives $\tau\frac{dV}{dt}=-(V-E_L)+RI$ with time constant $\tau=C/g_L=RC$. Typical membranes have about 1 µF/cm² and 20 kΩ·cm², so $\tau\approx20$ ms. That number sets how long a neuron "remembers" an input.</p>

<h3>2. The leaky integrate-and-fire neuron</h3>
<p>Add one rule: when $V$ reaches a threshold $\theta$ above rest, record a spike and reset $V$ to rest. This is the <b>leaky integrate-and-fire (LIF)</b> model. With constant input, solving the linear equation from rest gives</p>
$$V(t)-E_L=RI\,(1-e^{-t/\tau}).$$
<p>The voltage climbs toward $RI$ but never beyond. So if $RI\le\theta$ the neuron never fires, however long you wait: a minimum current, the <b>rheobase</b>, is needed. If $RI&gt;\theta$, setting $V-E_L=\theta$ gives the time to threshold</p>
$$T=\tau\ln\frac{RI}{RI-\theta},$$
<p>and with a refractory pause $t_{ref}$ after each spike the firing rate is $f=1/(t_{ref}+T)$. Just above rheobase, $T$ is long and the rate rises steeply from zero; for large input $\ln\frac{RI}{RI-\theta}\approx\theta/RI$, so $T\approx\tau\theta/RI$ and the rate grows almost linearly with current. That is the shape in the figure, derived rather than memorised. LIF neurons are cheap enough to simulate millions at once.</p>

<h3>3. Hodgkin–Huxley: where the spike comes from</h3>
<p>The LIF model fakes the spike. Hodgkin and Huxley explained it by making the sodium and potassium conductances depend on voltage:</p>
$$C\frac{dV}{dt}=-\bar g_{Na}m^3h(V-E_{Na})-\bar g_Kn^4(V-E_K)-g_L(V-E_L)+I.$$
<p>Each channel has gates that open or close with first-order kinetics, $\frac{dm}{dt}=\frac{m_\infty(V)-m}{\tau_m(V)}$, and similarly for $h$ and $n$. A channel conducts only when all its gates are open; if gates act independently with open probability $m$, three activation gates give $m^3$. Now follow the mechanism:</p>
<ol>
<li>A small depolarisation opens a few sodium activation gates ($m$ is fast, about 0.1 ms).</li>
<li>Na⁺ flows in, which depolarises further, which opens more gates: <b>positive feedback</b>. Past a threshold this runs away, and $V$ races toward $E_{Na}$. This is why a spike is all-or-none.</li>
<li>Over about 1 ms the slower inactivation gate $h$ closes, shutting sodium off, and potassium gates $n$ open, letting K⁺ out and pulling $V$ back down toward $E_K$, slightly below rest.</li>
<li>Until $h$ recovers, a second spike is hard to trigger: the <b>refractory period</b>.</li>
</ol>
<p>Fast positive feedback followed by slow negative feedback is a general recipe for excitability, and reduced two-variable models such as FitzHugh–Nagumo keep just those two ingredients so that the dynamics can be drawn on a plane.</p>

<h3>4. Firing-rate models and network dynamics</h3>
<p>For circuits of thousands of neurons we often track only each population's average firing rate $r$:</p>
$$\tau\frac{d\mathbf r}{dt}=-\mathbf r+f(W\mathbf r+\mathbf I),$$
<p>where $W$ holds connection strengths and $f$ converts input to rate. Even one population with self-excitation $w$ (and linear $f$) teaches something. In steady state $r=I/(1-w)$, and the deviation from steady state decays as $e^{-(1-w)t/\tau}$, i.e. with effective time constant $\tau/(1-w)$. With $\tau=10$ ms and $w=0.9$, activity lingers for 100 ms; as $w\to1$ the circuit holds its activity almost indefinitely, an <b>integrator</b>. Recurrent excitation is how circuits made of 10 ms neurons can hold information for seconds, as in working memory or the neural integrator that keeps your eyes still. If $w&gt;1$ activity explodes, which is why real cortex pairs excitation with strong, fast <b>inhibition</b>: in a balanced network large excitatory and inhibitory inputs nearly cancel, and spikes are driven by fluctuations.</p>
<p>Recurrent networks can also store memories as <b>attractors</b>. In a <b>Hopfield network</b> binary units $s_i=\pm1$ have symmetric weights $W_{ij}=\frac1N\sum_\mu\xi_i^\mu\xi_j^\mu$ built from stored patterns $\xi^\mu$. Each unit flips to agree with the sign of its input, and with symmetric weights every flip lowers an energy $E=-\frac12\sum_{ij}W_{ij}s_is_j$. The network therefore rolls downhill into the nearest valley, and the valleys are the stored patterns: a corrupted pattern is completed. Capacity is about $0.14N$ patterns before memories blur together.</p>

<h3>5. Learning rules</h3>
<p>Hebb's idea, "cells that fire together wire together", is $\Delta w=\eta\,x\,y$ for presynaptic rate $x$ and postsynaptic rate $y$. Taken alone it is unstable: a stronger synapse makes $y$ larger, which strengthens the synapse further. Real brains add normalisation or homeostatic plasticity that keeps total input bounded. <b>Spike-timing-dependent plasticity</b> refines Hebb: a synapse strengthens if the presynaptic spike comes a few milliseconds before the postsynaptic one (it may have caused it) and weakens if it comes after. For learning from reward, dopamine neurons appear to signal a <b>reward prediction error</b>, $\delta=r+\gamma V(s')-V(s)$, the same quantity that drives temporal-difference learning in AI. How the brain assigns credit across many layers, as backpropagation does, remains open.</p>

<h3>6. The brain as an inference machine</h3>
<p>Normative models ask what a neuron or brain <em>should</em> compute. Suppose you judge an object's size by sight (estimate $x_v$ with noise variance $\sigma_v^2$) and touch ($x_h$, $\sigma_h^2$). If the noises are independent and Gaussian, the most probable size is the weighted average</p>
$$\hat x=\frac{x_v/\sigma_v^2+x_h/\sigma_h^2}{1/\sigma_v^2+1/\sigma_h^2},\qquad \frac1{\sigma^2}=\frac1{\sigma_v^2}+\frac1{\sigma_h^2}.$$
<p>Each cue is weighted by its reliability, and the combined estimate is better than either alone. Experiments find that people weight cues close to this optimum and shift weight when one cue is degraded. Similar <b>Bayesian</b> reasoning underlies models of perception (priors explain many illusions), <b>efficient coding</b> (neurons use their limited firing range to transmit the most information about natural stimuli) and <b>drift–diffusion</b> models in which a decision variable accumulates noisy evidence until it hits a bound, explaining the trade-off between speed and accuracy.</p>

<h3>7. Fitting models to data, and deep networks as brain models</h3>
<p>Statistical models describe recorded spikes: a <b>generalised linear model</b> predicts each neuron's firing probability from the stimulus, its own spiking history and other neurons. Latent dynamical models find low-dimensional trajectories that drive a whole population. And neural networks trained on tasks such as object recognition develop internal representations that predict responses in the visual cortex surprisingly well, making them testable hypotheses about what the brain computes. Simulators such as NEURON, NEST and Brian2 implement the mechanistic models.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: an LIF neuron's input–output curve</b>
<p>$\tau=20$ ms, threshold 15 mV above rest, refractory period 2 ms. Find the firing rate for $RI=$ 10, 20, 30 and 60 mV.</p>
<p>$RI=10$: below threshold, no spikes. $RI=20$: $T=20\ln(20/5)=27.7$ ms, rate $1/29.7$ ms $\approx34$ Hz. $RI=30$: $T=20\ln2=13.9$ ms, about 63 Hz. $RI=60$: $T=20\ln(60/45)=5.75$ ms, about 129 Hz. The approximation $\tau\theta/RI=5$ ms is already close at large input.</p></div>
<div class="ex"><b>Example 2: why the resting potential is negative</b>
<p>A neuron at 37 °C has 140 mM K⁺ inside, 5 mM outside. If the membrane were permeable only to K⁺, what voltage would it sit at? What happens if outside K⁺ rises to 10 mM?</p>
<p>$E_K=26.7\ln(5/140)=-89$ mV. With 10 mM outside, $E_K=26.7\ln(10/140)=-70$ mV. Raising external potassium depolarises the cell, which is why high blood potassium disturbs heart and nerve excitability.</p></div>
<div class="ex"><b>Example 3: combining two senses</b>
<p>Vision says an object is 10 cm wide ($\sigma_v=1$ cm); touch says 12 cm ($\sigma_h=2$ cm). Optimal estimate and its uncertainty?</p>
<p>Reliabilities are 1 and 0.25, so vision gets weight $1/1.25=0.8$. $\hat x=0.8\times10+0.2\times12=10.4$ cm. Combined variance $1/1.25=0.8$, so $\sigma\approx0.89$ cm, smaller than either cue's.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Choosing the most detailed model by default.</b> More parameters mean more unknowns to fit; use the simplest level that answers the question.</li>
<li><b>Forgetting the threshold in LIF.</b> Below rheobase the rate is zero, not small.</li>
<li><b>Pure Hebbian learning in simulations</b> without normalisation: weights run away.</li>
<li><b>Treating a good fit as a mechanism.</b> Different circuits can produce the same data; models must make new predictions that are tested.</li>
<li><b>Equating "the network predicts brain data" with "the brain works like this network".</b> Similar representations can arise from different mechanisms.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a membrane behave as an RC circuit, and what sets its time constant?</li>
<li>Why does an LIF neuron need a minimum current to fire at all?</li>
<li>Which feedback makes the action potential all-or-none, and what ends it?</li>
<li>How can recurrent excitation make a circuit remember for far longer than one neuron's time constant?</li>
<li>Why does a Hopfield network settle into stored patterns?</li>
<li>Why is the optimal combination of two cues weighted by inverse variance?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A membrane has capacitance 1 µF/cm² and specific resistance 10 kΩ·cm². What is its time constant?</p><details><summary>Show solution</summary><p>$\tau=RC=10^4\times10^{-6}=10^{-2}$ s $=10$ ms.</p></details></div>
<div class="prob"><p>A LIF neuron has $\tau=20$ ms and threshold 15 mV above rest. What is the smallest $RI$ that ever produces a spike?</p><details><summary>Show solution</summary><p>Just above 15 mV: the voltage approaches $RI$ asymptotically, so it must exceed the threshold.</p></details></div>
<div class="prob"><p>Same neuron, $RI=20$ mV. Time to the first spike from rest?</p><details><summary>Show solution</summary><p>$T=20\ln(20/5)=20\ln4\approx27.7$ ms.</p></details></div>
<div class="prob"><p>Calculate the sodium equilibrium potential with 145 mM outside and 12 mM inside at 37 °C.</p><details><summary>Show solution</summary><p>$26.7\ln(145/12)=26.7\times2.49\approx+67$ mV.</p></details></div>
<div class="prob"><p>A population with $\tau=10$ ms has recurrent self-excitation $w=0.95$. How long does its activity persist after the input stops, and what happens at $w=1.05$?</p><details><summary>Show solution</summary><p>Effective time constant $10/(1-0.95)=200$ ms. At $w=1.05$ the decay rate is negative: activity grows exponentially until limited by saturation, so the circuit is unstable without inhibition.</p></details></div>
<div class="prob"><p>Roughly how many random patterns can a Hopfield network of 500 units store reliably?</p><details><summary>Show solution</summary><p>About $0.14\times500=70$.</p></details></div>
<div class="prob"><p>In STDP, the presynaptic spike arrives 5 ms after the postsynaptic spike. What typically happens to the synapse, and why does that make sense?</p><details><summary>Show solution</summary><p>It weakens (depression). The input arrived too late to have caused the output, so strengthening it would reinforce a non-causal link.</p></details></div>
<div class="prob"><p>A monkey expects juice after a light. On a trial the juice is omitted. What does a reward-prediction-error neuron do at the time juice was expected, and why?</p><details><summary>Show solution</summary><p>Its firing dips below baseline: $\delta=r-V$ is negative because the received reward (0) is less than predicted. This negative error weakens the light–reward association.</p></details></div>
</div>
''', ['d10-3', 'd1-32', 'd2-14'])
