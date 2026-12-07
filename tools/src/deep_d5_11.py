L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-11', 'Core', r'''
<p>Botulinum toxin is the most poisonous substance known: a few hundred nanograms can kill an adult. It is also injected, in minute amounts, into millions of faces a year. Drinking water is harmless, yet people have died from drinking several litres in a short time, because it dilutes the sodium in their blood. Neither fact is a paradox once you accept the founding idea of toxicology, stated by the Renaissance physician Paracelsus: <i>dosis sola facit venenum</i>, the dose alone makes the poison. Nothing is safe or toxic in itself; what matters is how much reaches a sensitive target, by what route, for how long, and in whom. <b>Toxicology</b> studies the harmful effects of chemicals, drugs and physical agents on living things: the mechanisms by which they cause damage, the doses at which they do so, and how to assess and manage the resulting risk.</p>

<h2>Core ideas</h2>

<h3>1. Dose–response, thresholds and the therapeutic window</h3>
<p>Plot the fraction of a population showing an effect against the logarithm of dose and you get an S-shaped curve. Two such curves matter, as the figure below shows: one for the effect you want and one for the effect you do not. The gap between them is the <b>therapeutic window</b>, and the whole art of safe dosing lies in staying inside it.</p>
<p>For most toxic effects there is a <b>threshold</b>: below some dose, the body's defences (metabolism, excretion, repair, spare capacity) cope and nothing measurable happens. Toxicologists find this threshold in animal studies as the <b>NOAEL</b>, the highest dose with no observed adverse effect, and the <b>LOAEL</b>, the lowest with one.</p>
<p>Regulators convert a NOAEL into a human safe limit, an <b>acceptable daily intake</b>, by dividing by <b>uncertainty factors</b>. The standard is 10 for extrapolating from animals to humans and another 10 for variability between humans, giving 100 in total; more are added if the data are poor or the effect is severe.</p>
<p>One class is treated differently: chemicals that damage DNA directly (<b>genotoxic carcinogens</b>). A single damaged base can in principle start a cancer, so no threshold is assumed. Instead, regulators estimate risk per unit of exposure and ask whether it is acceptably small, for example a lifetime extra cancer risk of one in a million.</p>

<h3>2. The dose that matters is the dose at the target</h3>
<p>Toxicokinetics is the ADME framework of pharmacology: absorption, distribution, metabolism and excretion decide how much reaches a sensitive tissue and for how long. Route matters: a swallowed substance passes through the liver first, an inhaled or injected one does not.</p>
<p>Metabolism is usually protective, but not always. In <b>bioactivation</b>, the body converts a harmless molecule into a reactive one. The best-known example is paracetamol (acetaminophen). At normal doses, most of it is conjugated by two high-capacity pathways into harmless products that are excreted, and only a small fraction is oxidised by a cytochrome P450 enzyme into a reactive compound called NAPQI, which is immediately neutralised by the liver's stock of <b>glutathione</b>, a small protective molecule. In overdose the conjugation pathways saturate, so a much larger fraction goes down the oxidation route; glutathione is consumed faster than it is made, and once stores fall far enough, NAPQI attacks liver cell proteins and kills them. The antidote, acetylcysteine, supplies raw material for making more glutathione, so it works early and poorly once cells are dying.</p>
<p>Timescale matters too. Molecules that are fat-soluble and resist metabolism are stored in body fat and leave slowly: this is <b>bioaccumulation</b>, and because each predator eats many prey, concentrations rise at each step of a food chain (<b>biomagnification</b>), which is why some pollutants reach high levels in large predatory fish.</p>

<h3>3. Mechanisms of toxicity</h3>
<p>Most toxic effects fall into a few mechanistic families, and knowing the family predicts the symptoms and often the treatment.</p>
<ul>
<li><b>Covalent binding</b> to proteins or DNA by reactive molecules, as with NAPQI; DNA adducts can cause mutations.</li>
<li><b>Oxidative stress</b>: production of reactive oxygen species beyond what antioxidant defences can handle, damaging membranes, proteins and DNA.</li>
<li><b>Enzyme inhibition</b>: organophosphates inhibit acetylcholinesterase, so acetylcholine accumulates at nerve endings and overstimulates them. Carbon monoxide binds haemoglobin roughly 200 to 250 times more tightly than oxygen, so it blocks oxygen transport, and it also shifts the binding curve so that the oxygen still carried is released less readily. Cyanide blocks the final enzyme of the mitochondrial respiratory chain, so cells cannot use oxygen even when it is plentiful, which is why the blood stays oxygen-rich while tissues starve.</li>
<li><b>Receptor and channel effects</b>: blocking cardiac potassium channels prolongs the heart's electrical recovery (QT prolongation) and can cause dangerous rhythms.</li>
</ul>

<h3>4. Why particular organs suffer</h3>
<p>Target organs follow from what each organ does. The <b>liver</b> sees the highest concentrations of anything swallowed and performs most bioactivation. The <b>kidneys</b> concentrate substances as they reclaim water, so a chemical harmless in blood can reach damaging levels in the tubules. The <b>lungs</b> take the full dose of anything inhaled, and particles such as asbestos fibres and silica dust lodge there permanently and drive scarring. The <b>nervous system</b> cannot replace lost cells, and the developing brain is especially vulnerable, which is why lead affects children at levels adults tolerate. The <b>bone marrow</b> divides rapidly, so agents that damage dividing cells hit it hard.</p>

<h3>5. Clinical toxicology and safety testing</h3>
<p>Managing a poisoning follows a fixed order of priorities: support vital functions first (airway, breathing, circulation), then identify the agent and the timing, limit further absorption where that is appropriate and still useful, give a specific antidote if one exists, consider measures to speed elimination in selected severe cases (for example haemodialysis for substances that are small, water-soluble and not bound to proteins), and otherwise give supportive care while the body clears the substance. Antidotes exist for only a minority of poisons, and each mirrors the toxicity: acetylcysteine restores glutathione; naloxone competes with opioids at their receptor; chelating agents bind heavy metals so they can be excreted. Poison information centres advise clinicians, since the specifics depend on agent, amount and timing.</p>
<p>In drug development, safety is assessed before humans are exposed: genotoxicity tests including the <b>Ames test</b> (which measures whether a chemical, with and without liver enzymes added, causes mutations in specially engineered bacteria that can only grow if a mutation restores a gene), repeated-dose toxicity studies in two species, safety pharmacology (heart, nervous system, breathing, including cardiac potassium channel screening), reproductive toxicity and carcinogenicity studies.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: from animal data to a human limit</b>
<p>An animal NOAEL is 50 mg/kg/day. Using the standard 100-fold uncertainty factor, what is the acceptable daily intake for a 70 kg adult?</p>
<p>$50/100=0.5$ mg/kg/day; $0.5\times70=35$ mg/day. If the data justified an extra factor of 10 (say, a severe irreversible effect), the limit would fall to 3.5 mg/day.</p></div>
<div class="ex"><b>Example 2: why a saturable pathway makes overdose non-linear</b>
<p>Suppose a safe pathway can handle 100 units of a drug per hour and any excess goes down a route that produces a reactive metabolite. Compare the reactive metabolite produced at intake rates of 80 and 200 units per hour.</p>
<p>At 80, the safe pathway handles everything and essentially none goes down the other route. At 200, the safe pathway still handles 100 and 100 units per hour go to the reactive route. Doubling the intake from 100 does not double the hazard; it creates one that barely existed. Saturation is why many substances are safe over a wide range and then abruptly dangerous.</p></div>
<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Calling a substance "toxic" or "safe" without a dose.</b> Both statements are meaningless on their own.</li>
<li><b>Assuming metabolism always detoxifies.</b> Some substances are made harmful by the body.</li>
<li><b>Treating uncertainty factors as measurements.</b> They are deliberate safety margins, not estimates of how much more sensitive humans are.</li>
<li><b>Expecting harm to scale smoothly with dose.</b> Saturation of protective pathways makes some substances change character abruptly.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is there a threshold for most toxic effects but not, by assumption, for genotoxic carcinogens?</li>
<li>Explain why paracetamol is safe at normal doses and damages the liver in overdose.</li>
<li>Why do the kidneys and liver appear so often as target organs?</li>
<li>Why does cyanide poisoning starve cells of energy while blood remains oxygen-rich?</li>
<li>What does the Ames test measure, and why are liver enzymes added?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>An animal NOAEL is 50 mg/kg/day. Using standard 100-fold uncertainty factors, what is the acceptable daily intake for a 70 kg person?</p><details><summary>Show solution</summary><p>$0.5$ mg/kg/day $\times70=35$ mg/day.</p></details></div>
<div class="prob"><p>Why do heavy alcohol use or fasting increase the risk of liver injury from paracetamol?</p><details><summary>Show solution</summary><p>Chronic alcohol induces the enzyme (CYP2E1) that produces the reactive metabolite NAPQI, and both alcohol use and fasting lower glutathione stores, which normally neutralise it.</p></details></div>
<div class="prob"><p>What does the Ames test detect?</p><details><summary>Show solution</summary><p>Mutagenicity: whether a chemical, with or without added liver enzymes, causes mutations in bacterial strains that can only grow if a particular mutation occurs.</p></details></div>
<div class="prob"><p>A NOAEL of 2 mg/kg/day is found and the data are considered weak, so a 1,000-fold factor is applied. What is the limit for a 60 kg adult?</p><details><summary>Show solution</summary><p>$2/1000=0.002$ mg/kg/day; $\times60=0.12$ mg/day.</p></details></div>
<div class="prob"><p>Why does a fat-soluble, metabolically stable pollutant reach higher concentrations in large predatory fish than in plankton?</p><details><summary>Show solution</summary><p>It is stored in fat and cleared very slowly, so each organism accumulates what it eats over a lifetime; because each predator consumes many prey, concentrations multiply up the food chain (biomagnification).</p></details></div>
<div class="prob"><p>Why is acetylcysteine far more effective when given early after a paracetamol overdose?</p><details><summary>Show solution</summary><p>It works by restoring glutathione so that the reactive metabolite is neutralised before it binds liver cell proteins. Once cells have already been damaged, there is nothing left to prevent.</p></details></div>
</div>
''', ['d5-10'])
