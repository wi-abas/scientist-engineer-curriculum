L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-15', 'Core', r'''
<p>A patient cannot lift his right arm. That single fact is consistent with a problem in at least six places: the left side of the brain's motor cortex, the nerve fibres descending through the brainstem, the right side of the spinal cord in the neck, the nerve roots leaving it, the nerve running down the arm, the junction between nerve and muscle, or the muscle itself. A neurologist can usually tell which, before any scan, from a few minutes of examination: whether the limb is stiff or floppy, whether reflexes are brisk or absent, whether the muscle is wasted, whether sensation is lost and in what pattern. This is possible because the nervous system is wired in a known and consistent way, so a fault at each point produces a different signature. <b>Neurology</b> deals with disorders of the brain, spinal cord, nerves and muscles, and its central skill is <b>localisation</b>: deducing where the problem is, then asking what kind of process could produce it there.</p>

<h2>Core ideas</h2>

<h3>1. Localisation: upper versus lower motor neuron</h3>
<p>Voluntary movement travels along two neurons in series, shown in the figure below. The <b>upper motor neuron</b> runs from the motor cortex down through the brainstem and spinal cord; the <b>lower motor neuron</b> runs from the spinal cord's anterior horn out along a peripheral nerve to the muscle. Damage to each gives opposite signs, and the reason is that the upper motor neuron's main job, besides initiating movement, is to <i>restrain</i> the spinal reflex circuits below it.</p>
<ul>
<li><b>Upper motor neuron lesion</b> (brain or spinal cord): weakness with increased tone (<b>spasticity</b>), brisk reflexes, and an upgoing big toe when the sole is stroked. The reflex arc through the spinal cord is intact but no longer damped from above, so it over-responds. The muscle itself is still stimulated at rest, so it does not waste away quickly.</li>
<li><b>Lower motor neuron lesion</b> (anterior horn cell, nerve root, or peripheral nerve): weakness with reduced tone, reduced or absent reflexes, visible muscle <b>wasting</b>, and <b>fasciculations</b>, small twitches from spontaneously firing damaged motor units. The reflex arc itself is broken, so reflexes vanish, and the muscle loses the nerve signals that maintain it.</li>
</ul>
<p>Sensory patterns localise just as reliably. Damage to the longest nerves first, as in diabetes, numbs the feet then the hands, a symmetrical "glove and stocking" pattern. A spinal cord lesion gives a <b>level</b>: normal sensation above, impaired below, because all the fibres from lower down must pass through that point. A single nerve gives a patch matching its own territory. Weakness on one side of the body with the face involved points above the neck, and because the motor pathway crosses in the brainstem, a lesion in the brain causes weakness on the <i>opposite</i> side.</p>
<p>The second question is the time course, which suggests the kind of process. Sudden onset suggests a vascular cause; hours to days, inflammation or infection; weeks to months, a tumour; months to years, a degenerative disease. Localisation plus time course usually gives the diagnosis before any test.</p>

<h3>2. Stroke: the arithmetic of urgency</h3>
<p>A <b>stroke</b> is sudden loss of brain function from a vascular cause: about 85% <b>ischaemic</b> (an artery blocked, usually by a clot that formed there or travelled from the heart or neck arteries) and about 15% <b>haemorrhagic</b> (bleeding). The common presentation is a sudden focal deficit: face droop, arm weakness, speech difficulty ("FAST", with T for time).</p>
<p>The brain has almost no energy reserve, so neurons begin to die within minutes of losing their blood supply: estimates suggest roughly 1.9 million neurons are lost per minute in a large untreated stroke. The tissue directly served by the blocked artery dies quickly, but a surrounding zone, the <b>penumbra</b>, is partly supplied by neighbouring vessels and survives for a few hours. Restoring flow saves the penumbra, not the core, so the benefit shrinks with every minute.</p>
<p>A CT scan is done first for one decisive reason: to distinguish ischaemic from haemorrhagic stroke. The treatments are opposite, and giving a clot-dissolving drug to someone bleeding into the brain would be catastrophic. For ischaemic stroke, <b>thrombolysis</b> (alteplase or tenecteplase) is given within about 4.5 hours of onset, and <b>mechanical thrombectomy</b>, pulling the clot out through a catheter, treats blockages of large arteries, in selected patients guided by imaging up to 24 hours. Afterwards, prevention addresses the cause: antiplatelet drugs and statins for artery disease, blood pressure control, and anticoagulation if atrial fibrillation produced the clot.</p>

<h3>3. Epilepsy</h3>
<p><b>Epilepsy</b> means a tendency to recurrent seizures that are not provoked by an acute cause. A <b>seizure</b> happens when a population of neurons fires in abnormal synchrony, because the normal balance between excitation (mostly glutamate) and inhibition (mostly GABA) has tipped. <b>Focal</b> seizures start in one region and produce symptoms matching it; they may spread. <b>Generalised</b> seizures involve both hemispheres from the start and impair awareness. Diagnosis rests mainly on an account of the event from patient and witness, with EEG and MRI. About two-thirds become seizure-free on anti-seizure medication, which reduces excitability or enhances inhibition; surgery or neuromodulation can help drug-resistant focal epilepsy.</p>

<h3>4. Neurodegeneration</h3>
<p>Degenerative diseases share a pattern: a particular protein misfolds and aggregates, a particular population of neurons is lost, and symptoms appear only when loss exceeds the system's reserve, which is why these diseases are silent for years before diagnosis.</p>
<ul>
<li><b>Alzheimer's disease</b>, the commonest cause of dementia, features amyloid-beta plaques outside cells and tangles of tau protein inside them, with early loss of neurons in regions handling memory, so memory for recent events fails first. Antibody treatments that clear amyloid modestly slow early disease, and blood tests for phosphorylated tau are making diagnosis much easier.</li>
<li><b>Parkinson's disease</b>: dopamine-producing neurons in the substantia nigra are lost, with aggregates of the protein alpha-synuclein. Without their input, the circuits that select and scale movements misbehave, causing tremor at rest, stiffness and slowness. Symptoms appear once around half of these neurons are gone. Treatment replaces dopamine with levodopa, which unlike dopamine itself can cross into the brain, or mimics it; deep brain stimulation helps selected patients. Amyotrophic lateral sclerosis (ALS), by contrast, destroys both upper and lower motor neurons, so it uniquely combines spasticity with wasting.</li>
</ul>

<h3>5. Inflammatory and other disorders, and investigations</h3>
<p><b>Multiple sclerosis</b> is an autoimmune attack on myelin in the brain and spinal cord. Because myelin speeds conduction, losing it slows or blocks signals, and since attacks hit different places at different times, the hallmark is lesions separated in space and time; many disease-modifying therapies now reduce relapses. <b>Migraine</b> involves waves of altered brain excitability and the signalling peptide CGRP, now the target of preventive drugs. <b>Peripheral neuropathy</b>, most often from diabetes, damages the longest nerves first. <b>Myasthenia gravis</b> is an antibody attack on the junction between nerve and muscle, causing weakness that worsens with use.</p>
<p>Investigations follow the localisation: MRI and CT for brain and cord, EEG for abnormal electrical activity, nerve conduction studies and EMG to separate nerve from muscle disease, and lumbar puncture for infection or inflammation.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: localising from signs</b>
<p>A patient has weakness of the left face, arm and leg, with brisk reflexes on the left and slurred speech, all starting suddenly. Where is the lesion, and what is the likely cause?</p>
<p>Brisk reflexes mean an upper motor neuron pattern. Face, arm and leg all affected on one side points to a lesion above the brainstem crossing, on the opposite side: the right cerebral hemisphere. Sudden onset points to a vascular cause, so a right-hemisphere stroke.</p></div>
<div class="ex"><b>Example 2: why reserve delays symptoms</b>
<p>Parkinson's symptoms appear once about half the substantia nigra dopamine neurons are lost. What does that imply for treatment trials?</p>
<p>By diagnosis much of the damage has happened, so a drug that only slows further loss can at best preserve what remains. Hence the push to detect disease before symptoms, which applies equally to anti-amyloid drugs in Alzheimer's disease.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Expecting weakness to be on the same side as a brain lesion.</b> The motor pathway crosses, so hemisphere lesions cause weakness on the opposite side.</li>
<li><b>Thinking absent reflexes always mean a worse lesion.</b> They mean the reflex arc itself is interrupted, which localises the problem to the lower motor neuron.</li>
<li><b>Treating a stroke before imaging.</b> Thrombolysis in a haemorrhagic stroke is dangerous.</li>
<li><b>Assuming a normal scan means no neurological disease.</b> Epilepsy, neuropathy and myasthenia often have normal imaging.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does an upper motor neuron lesion increase tone and reflexes while a lower motor neuron lesion abolishes them?</li>
<li>What is the penumbra, and why does it make stroke treatment time-critical?</li>
<li>Why is CT done before thrombolysis?</li>
<li>Why are neurodegenerative diseases usually diagnosed late in their course?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Left arm and leg weakness with brisk reflexes and slurred speech, sudden onset. Where is the lesion, and what is it?</p><details><summary>Show solution</summary><p>The right cerebral hemisphere (the pathway crosses), an upper motor neuron pattern, with sudden onset: most likely a stroke.</p></details></div>
<div class="prob"><p>Wasting and fasciculations in a hand with absent reflexes in that arm. Upper or lower motor neuron?</p><details><summary>Show solution</summary><p>Lower motor neuron: the reflex arc is interrupted and the muscle has lost its nerve supply.</p></details></div>
<div class="prob"><p>Why must haemorrhage be excluded before thrombolysis?</p><details><summary>Show solution</summary><p>Clot-dissolving drugs would worsen bleeding into the brain, turning a treatable stroke into a catastrophic one.</p></details></div>
<div class="prob"><p>A patient has normal sensation above the nipple line and reduced sensation below it, with weak, stiff legs. Where is the problem?</p><details><summary>Show solution</summary><p>In the spinal cord at around the mid-thoracic level: all signals from below must pass that point, giving a sensory level, and the upper motor neuron pattern in the legs confirms a cord (not nerve) lesion.</p></details></div>
<div class="prob"><p>Why does losing myelin in multiple sclerosis cause symptoms, even though the axons may initially survive?</p><details><summary>Show solution</summary><p>Myelin allows fast saltatory conduction. Without it, conduction slows or fails, so signals arrive late, distorted or not at all, which is enough to impair vision, sensation, strength and coordination.</p></details></div>
<div class="prob"><p>A weakness worsens through the day and after repeated effort, with drooping eyelids. Where is the fault likely to be?</p><details><summary>Show solution</summary><p>At the neuromuscular junction (myasthenia gravis): antibodies reduce the number of working acetylcholine receptors, so as transmitter release declines with repeated firing, more junctions fail to reach threshold.</p></details></div>
</div>
''', ['d4-31', 'd5-4'])
