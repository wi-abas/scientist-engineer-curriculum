L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d10-5', 'Advanced', r'''
<p>A cochlear implant has around two dozen electrodes. A healthy cochlea has about 3500 inner hair cells feeding roughly 30 000 auditory nerve fibres. By any information-theoretic reckoning the implant should be hopeless, and yet most users understand speech on the telephone. Meanwhile a microelectrode array with a hundred channels in motor cortex, recording individual neurons, often degrades over months. <b>Neural engineering</b> lives in the gap between these two facts: it is the physics and engineering of getting signals out of nervous tissue and currents into it, under constraints of safety, power and biology that are far tighter than in ordinary electronics.</p>

<h2>Core ideas</h2>
<p>Everything in this field follows from a few physical facts about electricity in salty tissue, plus one biological fact: the body treats an implant as an injury.</p>

<h3>1. Why recordings are so local</h3>
<p>A spiking neuron acts roughly as a small current source in a conducting medium. The extracellular potential it produces at distance $r$ falls off as</p>
$$V(r)\approx\frac{I}{4\pi\sigma r},$$
<p>with $\sigma$ the conductivity of tissue. So a spike that is around 100 µV at 50 µm is about 20 µV at 250 µm and 5 µV at 1 mm, where it disappears into the background noise of a few microvolts. That single relation explains the whole recording hierarchy. An electrode must sit within roughly 100 µm of a cell body to resolve its spikes; move further away and individual spikes blur into the <b>local field potential</b>, the summed slow activity of many thousands of neurons; put the electrode on the cortical surface (ECoG) and you see populations of millimetre scale; put it on the scalp and the signal must additionally cross the skull, a poor conductor that spatially smears it, leaving centimetre-scale EEG. Resolution trades directly against invasiveness, and the trade is set by physics, not by engineering effort.</p>

<h3>2. The electrode is an electrochemical interface</h3>
<p>Current in a wire is carried by electrons; current in tissue is carried by ions. At the electrode surface something must convert between them, either <b>capacitively</b> (charging the double layer of ions at the surface, with no chemistry) or <b>faradaically</b> (a chemical reaction). Capacitive charge transfer is safe and reversible; irreversible faradaic reactions mean electrolysis of water, pH shifts and electrode corrosion, which damage both tissue and device. Two consequences follow. First, stimulation uses <b>charge-balanced biphasic</b> pulses: a cathodic phase followed by an equal and opposite anodic phase, so no net charge accumulates and whatever was moved onto the interface is pulled back. Second, there are limits on how much charge may be injected per unit area per phase, which is why high-surface-area materials (iridium oxide, titanium nitride, PEDOT) are used: they increase effective area and capacitance without increasing geometric size.</p>
<p>Smaller electrodes also mean higher <b>impedance</b>, which attenuates the signal into the amplifier and adds thermal noise, so electrode size trades selectivity against noise in recording just as it trades selectivity against charge capacity in stimulation.</p>

<h3>3. What stimulation actually does</h3>
<p>Stimulation does not inject current into a neuron; it imposes a potential gradient outside it. What drives the membrane is the second spatial derivative of the extracellular potential along the fibre, so axons are depolarised where the external potential is most sharply curved. Three practical consequences: large myelinated axons are recruited at lower currents than small ones (the reverse of natural recruitment order), axons of passage are often activated rather than nearby cell bodies, and recruitment grows with distance roughly as current proportional to $r^2$, so doubling the current roughly doubles the activated radius.</p>
<p>How long a pulse must be is captured by the <b>strength-duration</b> relation, $I=I_{rh}\left(1+\frac{t_{ch}}{t}\right)$, where $I_{rh}$ is the rheobase (the current needed for a very long pulse) and the <b>chronaxie</b> $t_{ch}$ is the pulse width at which twice the rheobase is required. Since the injected charge is $Q=It=I_{rh}(t+t_{ch})$, charge grows with pulse width: short pulses are charge-efficient (good for safety and battery life) but need higher currents, which is the design tension in every stimulator.</p>

<h3>4. Clinical neuromodulation</h3>
<p>The <b>cochlear implant</b> is the most widely used neural prosthesis, with over a million recipients. It works by exploiting the cochlea's tonotopic map: a filter bank splits sound into bands and each band drives the electrode positioned where that frequency would normally be encoded, so even a coarse place code plus the temporal envelope is enough for speech, which is highly redundant. <b>Deep brain stimulation</b> delivers high-frequency pulses to basal ganglia targets and relieves the motor symptoms of Parkinson's disease, tremor and dystonia; adaptive systems sense pathological oscillations and adjust stimulation in closed loop. <b>Spinal cord stimulation</b> is used for chronic pain, and targeted epidural stimulation has helped people with paralysis regain assisted walking in research settings. Retinal prostheses, vagus nerve stimulation and non-invasive methods (transcranial magnetic stimulation, focused ultrasound) fill out the field. These are regulated as high-risk devices; the descriptions here are conceptual, not clinical guidance.</p>

<h3>5. Chronic constraints: biology, heat, power and data</h3>
<p>A rigid probe in soft, pulsating brain tissue provokes a <b>foreign-body response</b>: microglia and astrocytes form a sheath that pushes neurons away and raises impedance, so spike amplitudes decline over weeks to months (and the $1/r$ law means a few tens of micrometres of displacement matters). Mitigations aim at the cause: flexible polymer probes, smaller cross-sections and coatings.</p>
<p>Implants must also respect a tissue heating limit of roughly 1 to 2 °C, which caps the power an implanted chip may dissipate, and they are usually powered by inductive coupling or batteries. Data is the other bottleneck: 100 channels sampled at 30 kHz with 16 bits is $100\times30\,000\times16=48$ Mbit/s, far beyond what a low-power wireless link through tissue can carry. The standard answer is to compute on the implant, detecting spikes or extracting band power so that only features, not waveforms, are transmitted. Add hermetic packaging, decades of corrosion resistance, MRI compatibility and surgical constraints, and the device problem is as hard as the neuroscience.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a safe stimulation charge</b>
<p>A deep brain stimulation contact has an area of about 6 mm² and delivers 3 mA for 60 µs. What charge density per phase does that give, and how does it compare with a 1000 µm² microelectrode delivering the same current?</p>
<p>Charge $=3\times10^{-3}\times60\times10^{-6}=180$ nC; area $=0.06$ cm², so $3\ \mu$C/cm², comfortably within typical safe limits for such electrodes. The microelectrode has $10^{-5}$ cm², giving $18\,000\ \mu$C/cm², thousands of times over any safe limit: it would corrode and damage tissue immediately. Microstimulation therefore uses microampere currents.</p></div>
<div class="ex"><b>Example 2: pulse width and charge</b>
<p>A nerve has rheobase 0.5 mA and chronaxie 200 µs. Compare current and charge at 100 µs and at 1 ms.</p>
<p>At 100 µs: $I=0.5(1+200/100)=1.5$ mA, $Q=150$ nC. At 1 ms: $I=0.5(1+0.2)=0.6$ mA, $Q=600$ nC. The long pulse needs less than half the current but four times the charge, so it is gentler on the amplifier's voltage compliance and harsher on the electrode and the battery.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Thinking stimulation current flows into a neuron.</b> It creates an extracellular field; activation depends on how that field varies along axons.</li>
<li><b>Assuming the nearest cell bodies are activated first.</b> Large axons, including fibres merely passing by, have the lowest thresholds.</li>
<li><b>Omitting charge balance</b> or assuming a capacitor alone makes a design safe without respecting charge-density limits.</li>
<li><b>Shrinking electrodes without accounting for impedance</b>, which raises noise and limits deliverable charge.</li>
<li><b>Validating only acutely.</b> Signal quality after one day says little about performance after one year.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why can an electrode only resolve spikes from neurons within about 100 µm?</li>
<li>Why are stimulation pulses charge-balanced, and what mechanism makes imbalance harmful?</li>
<li>Why do high-surface-area coatings help without making the electrode physically larger?</li>
<li>Why does a shorter pulse need more current but less charge?</li>
<li>Why is on-implant signal processing usually unavoidable?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Why are stimulation pulses charge-balanced?</p><details><summary>Show solution</summary><p>Net charge forces irreversible faradaic reactions at the electrode (water electrolysis, pH change, metal dissolution), damaging tissue and corroding the electrode. A balanced biphasic pulse returns the charge moved in the first phase.</p></details></div>
<div class="prob"><p>A spike is 120 µV at 40 µm from an electrode. Roughly how large is it at 200 µm, and would it be detectable against 6 µV of noise?</p><details><summary>Show solution</summary><p>Amplitude falls as $1/r$: $120\times40/200=24$ µV, about four times the noise, so detectable but marginal; at 1 mm it would be about 5 µV and lost.</p></details></div>
<div class="prob"><p>Why does recording quality from intracortical arrays often decline over months?</p><details><summary>Show solution</summary><p>The foreign-body response builds a glial sheath that displaces neurons from the electrode and raises impedance. Because potential falls as $1/r$, even tens of micrometres of extra distance substantially reduces spike amplitude.</p></details></div>
<div class="prob"><p>Which neuroprosthesis is most widely used, and what property of the cochlea makes so few electrodes sufficient?</p><details><summary>Show solution</summary><p>The cochlear implant. The cochlea is tonotopically organised, so electrode position maps onto frequency, and speech is redundant enough to be understood from coarse spectral bands plus temporal envelope cues.</p></details></div>
<div class="prob"><p>A nerve has rheobase 0.8 mA and chronaxie 300 µs. What current is needed with a 150 µs pulse?</p><details><summary>Show solution</summary><p>$I=0.8(1+300/150)=2.4$ mA.</p></details></div>
<div class="prob"><p>An implant records 256 channels at 25 kHz with 12 bits. What raw data rate does that give, and what would you do about it?</p><details><summary>Show solution</summary><p>$256\times25\,000\times12=76.8$ Mbit/s. Too high for a low-power transcutaneous link, so detect spikes or compute band power on the implant and transmit timestamps or features, cutting the rate by orders of magnitude.</p></details></div>
<div class="prob"><p>Why might a stimulation protocol that is safe for a 6 mm² electrode be unsafe when the same current is applied to a 0.1 mm² electrode?</p><details><summary>Show solution</summary><p>Safety limits are on charge density, not charge. The same charge on a 60-fold smaller area gives a 60-fold higher charge density, pushing the interface into irreversible reactions.</p></details></div>
</div>
''', ['d10-3', 'd9-19'])
