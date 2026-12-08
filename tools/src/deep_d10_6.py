L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d10-6', 'Advanced', r'''
<p>Ask what a brain-computer interface really is and the honest answer is: a communication channel with a very low bit rate. A person speaking conveys something like 39 bits per second. A fast typist on a keyboard manages a few bits per second. The best non-invasive BCIs deliver around one bit per second, and even implanted systems decoding attempted speech are still far below natural conversation. Everything interesting about <b>BCIs</b> follows from trying to widen that channel: where to tap the signal, how to decode intent from noisy neural activity, and how to keep working when the signal itself changes from day to day.</p>

<h2>Core ideas</h2>
<p>A BCI is a loop, not a readout. Neural activity is measured, features are extracted, a decoder maps them to intent, a device acts, and the user sees the result and adapts. Every link in that loop limits the whole.</p>

<h3>1. Measuring the channel: information transfer rate</h3>
<p>To compare BCIs you need a number. Treat the BCI as a noisy channel in which the user tries to select one of $N$ options and succeeds with probability $P$. Shannon's formula for the information conveyed per selection, assuming errors are spread evenly over the wrong options, is</p>
$$B=\log_2N+P\log_2P+(1-P)\log_2\frac{1-P}{N-1}\ \text{bits}.$$
<p>The first term is what a perfect selection would be worth; the rest is what noise takes back. A P300 speller with a 36-symbol grid and 90% accuracy gives $B=5.17-0.14-0.85=4.19$ bits per selection; at four seconds per selection that is about 63 bits per minute, roughly one bit per second. Note how brutal errors are: with two options at 70% accuracy, $B=0.12$ bits, so a binary switch that is wrong three times in ten carries almost nothing.</p>

<h3>2. Signal sources and their ceilings</h3>
<p><b>EEG</b> is non-invasive, cheap and safe, but the skull smears the signal spatially and attenuates frequencies above about 40 Hz, so spatial detail is limited to centimetres. EEG BCIs therefore rely on a few robust, large-scale signatures: the P300 response to an attended rare flash, steady-state responses to an attended flickering target, and motor imagery, which changes the power of sensorimotor rhythms. <b>ECoG</b> electrodes on the cortical surface see millimetre-scale activity including high-gamma power, which tracks local firing well. <b>Intracortical arrays</b> resolve individual neurons and perform best, at the cost of surgery and long-term stability. Endovascular electrodes threaded through blood vessels sit in between. This ordering reflects the physics of how far neural signals travel, not a lack of engineering effort.</p>

<h3>3. Decoding intent</h3>
<p>Start with the simplest useful model. Many motor-cortex neurons have a <b>preferred direction</b>: firing rate rises roughly as a cosine of the angle between the intended movement and that direction, $f_i=b_i+\mathbf k_i\cdot\mathbf v$. Stack the neurons and this is a linear system $\mathbf f=\mathbf b+K\mathbf v$, so the intended velocity can be recovered by least squares, $\hat{\mathbf v}=(K^\top K)^{-1}K^\top(\mathbf f-\mathbf b)$. That is already a working cursor decoder, and it explains why a two-dimensional velocity needs only tens of well-tuned neurons.</p>
<p>A <b>Kalman filter</b> improves on it by adding a model of how intent evolves. At each step it predicts the next state from the previous one (velocity is smooth, so the prior is informative), then corrects that prediction with the new neural observation, weighting the two by their uncertainties: a confident prior and noisy neurons give a smooth, sluggish cursor; the opposite gives a responsive, jittery one. This is the same inverse-variance weighting that optimal cue combination uses. For discrete outputs a classifier is used instead, and for sequences such as attempted handwriting or speech, recurrent or transformer networks decode characters or phonemes while a language model supplies the prior that the neural evidence alone cannot.</p>

<h3>4. The hardest problem: nonstationarity</h3>
<p>A decoder trained today may perform poorly tomorrow. Electrodes shift by micrometres, the tissue response changes impedance, different neurons are recorded, attention and medication alter baseline rates. The signal is <b>nonstationary</b>, so a fixed mapping decays. Remedies all keep the decoder aligned with the current signal: frequent short recalibration, unsupervised adaptation from the decoder's own confident outputs, and alignment of today's population activity onto the low-dimensional manifold the decoder was trained on. Underlying them is <b>co-adaptation</b>: the user is learning too, so a decoder that changes too fast leaves no stable target to learn, while one that never changes drifts away.</p>

<h3>5. Closing the loop and writing in</h3>
<p> Feedback changes behaviour: offline accuracy overstates online performance, because in closed loop the user compensates for the decoder's quirks while its errors perturb the very activity it reads. Systems must be evaluated online. Writing information back in, by stimulating somatosensory cortex to evoke touch, improves control, though evoked percepts are unnatural and must be learned.</p>

<h3>6. What has been shown, and the ethics</h3>
<p>Research systems have let people with tetraplegia control cursors and robotic arms, type by attempting handwriting at speeds around 90 characters per minute, and convert attempted speech into text and synthesised voice at tens of words per minute. These are small studies in selected participants with expert support; making them reliable for self-sufficient home use is the current frontier, and several implanted systems are in clinical trials. The ethical questions are specific: neural data may reveal intentions or health information and needs protection; consent must cover an evolving device that a company could discontinue; agency is unclear when an action is produced jointly by a person and an adaptive algorithm; and access matters, since a technology this costly could reach very few.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: is a faster but sloppier speller better?</b>
<p>Design A: 36 symbols, 95% accurate, 5 s per selection. Design B: same grid, 85% accurate, 2.5 s per selection. Which communicates more?</p>
<p>A: $B=5.17+0.95\log_20.95+0.05\log_2(0.05/35)=4.63$ bits per selection, 12 per minute, about 56 bits/min. B: $5.17+0.85\log_20.85+0.15\log_2(0.15/35)=3.80$ bits, 24 per minute, about 91 bits/min. B wins, because at these accuracies the time saved outweighs the information lost. The comparison flips if accuracy drops much further, since $B$ falls steeply as errors grow.</p></div>
<div class="ex"><b>Example 2: why a Kalman filter smooths</b>
<p>A cursor's velocity is predicted from the previous step with uncertainty $\sigma_p^2=4$, and neural activity gives an independent estimate with $\sigma_n^2=16$. How are they combined?</p>
<p>Weights are proportional to inverse variances: prediction gets $\frac{1/4}{1/4+1/16}=0.8$, the neural estimate 0.2, and the combined variance is $1/(0.25+0.0625)=3.2$. The cursor mostly continues on its course, nudged by neural evidence, which is exactly the smoothing users perceive. Noisier recordings shift weight further toward the prediction, making the cursor feel sluggish.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Reporting offline accuracy as BCI performance.</b> Closed-loop behaviour differs, usually substantially.</li>
<li><b>Quoting accuracy without speed or number of options.</b> Only an information rate makes systems comparable.</li>
<li><b>Ignoring artefacts.</b> Eye movements, muscle activity and the stimulation itself can be decoded instead of brain activity; controls are essential before claiming neural control.</li>
<li><b>Assuming a decoder trained once will keep working.</b> Neural signals are nonstationary.</li>
<li><b>Overstating generality</b> from a handful of participants with intensive expert support.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does information rate, not accuracy, measure a BCI's usefulness?</li>
<li>Why do intracortical systems outperform EEG, in terms of the physics of the signal?</li>
<li>How does a cosine tuning model turn neural firing into a velocity estimate?</li>
<li>What does the Kalman filter's prior buy, and what does it cost?</li>
<li>Why does the decoder have to keep adapting, and why must it not adapt too fast?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why do intracortical BCIs outperform EEG for fine control?</p><details><summary>Show solution</summary><p>They record spiking of individual neurons millimetres or less from the source, with full bandwidth. EEG is attenuated and spatially smeared by the skull, so it only resolves centimetre-scale, low-frequency activity, which supports far fewer distinguishable states.</p></details></div>
<div class="prob"><p>A BCI selects among 8 options with 80% accuracy, one selection every 3 s. What is the information rate?</p><details><summary>Show solution</summary><p>$B=3+0.8\log_20.8+0.2\log_2(0.2/7)=3-0.258-1.027=1.72$ bits per selection, 20 selections per minute, about 34 bits/min (0.57 bits/s).</p></details></div>
<div class="prob"><p>What is the role of a Kalman filter in a cursor BCI?</p><details><summary>Show solution</summary><p>It combines a dynamic model of how intended velocity evolves (the prior) with the noisy neural observation at each step, weighting each by its uncertainty, producing a smoother and more accurate velocity estimate than the neural data alone.</p></details></div>
<div class="prob"><p>Twenty neurons have cosine tuning to movement direction. Why is this enough to decode a 2D velocity, and what limits accuracy?</p><details><summary>Show solution</summary><p>Each neuron's rate is a linear function of the two velocity components, so twenty equations overdetermine two unknowns and least squares averages out noise. Accuracy is limited by spike-count noise, by how evenly the preferred directions cover the plane, and by correlated noise shared across neurons, which averaging cannot remove.</p></details></div>
<div class="prob"><p>A decoder works well on Monday and poorly on Friday with no hardware change. Give two causes and one remedy each.</p><details><summary>Show solution</summary><p>Causes: micro-movement of the array so different neurons are recorded; tissue response changing impedance and amplitudes; changes in the user's state (attention, fatigue, medication). Remedies: brief daily recalibration; unsupervised adaptation from confident outputs; aligning today's population activity to the previously learned low-dimensional manifold.</p></details></div>
<div class="prob"><p>A speech BCI's raw neural decoder has 25% character error, yet the system outputs mostly correct sentences. How?</p><details><summary>Show solution</summary><p>A language model supplies a strong prior over word sequences, so the decoder's uncertain character evidence is combined with knowledge of what strings are plausible. The combination is Bayesian: weak likelihood plus informative prior can still give a confident posterior, though it can also impose words the user did not intend.</p></details></div>
<div class="prob"><p>Name one neuroethical concern specific to BCIs and one safeguard.</p><details><summary>Show solution</summary><p>For example, privacy of neural data, which may reveal intentions or health states: safeguard by processing on the device, storing only task-relevant features, and legal limits on secondary use. Another is device discontinuation leaving an implanted user unsupported: safeguard by requiring long-term support plans and escrowed designs as a condition of trials.</p></details></div>
</div>
''', ['d10-5', 'd7-3'])
