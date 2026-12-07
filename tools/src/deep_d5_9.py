L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-9', 'Core', r'''
<p>A typical tablet contains about 10 milligrams of its active drug. If the drug's molecules weigh 300 grams per mole, that is about $2\times10^{19}$ molecules, which sounds like a lot until you compare it with the roughly $10^{27}$ molecules of water in your body: about one drug molecule for every 70 million water molecules. Yet that tablet can slow your heart, lower your blood pressure or stop a headache within an hour. How can so few molecules do so much, and why do they act on one organ and not everywhere? Because each drug is shaped to fit a particular protein, binding it tightly and specifically, and those proteins are switches that control far larger processes. <b>Pharmacology</b> is the study of how drugs act on the body and how the body handles drugs. It underpins safe use of medicines, the development of new ones, and understanding of side effects and interactions. This lesson covers the first half, how drugs act; the next lesson covers what the body does to drugs.</p>

<h2>Core ideas</h2>

<h3>1. Most drugs bind proteins</h3>
<p>Nearly every drug works by binding a <b>target</b>, almost always a protein, and changing what it does. The concentration of a drug in the body must stay high enough to occupy enough of its target, but not so high that it binds other proteins and causes harm, so dosing schedules are built around keeping levels within that window.</p>
<p>Targets fall into a few families. <b>Receptors</b> are proteins that receive the body's own signals: <b>G protein-coupled receptors</b> (GPCRs, the largest single family of drug targets, including receptors for adrenaline, opioids, dopamine and histamine), <b>ion channels</b> (which open a pore when a signal arrives), <b>kinases</b> (enzymes that switch other proteins on by adding phosphate) and <b>nuclear receptors</b> (which bind steroid and thyroid hormones and control genes). Other targets are <b>enzymes</b> (statins block the liver enzyme HMG-CoA reductase that makes cholesterol; aspirin blocks cyclooxygenase), <b>transporters</b> (SSRIs block the serotonin reuptake pump; diuretics block salt transporters in the kidney), and structural proteins. Antibody drugs (biologics) bind proteins outside cells, and a few drugs act on DNA or RNA.</p>

<h3>2. Binding: the law of mass action</h3>
<p>A drug D binds its receptor R reversibly: $D+R\rightleftharpoons DR$. At equilibrium the rate of binding, proportional to $[D][R]$, equals the rate of unbinding, proportional to $[DR]$. Their ratio defines the <b>dissociation constant</b> $K_d=[D][R]/[DR]$, a concentration. Writing the total receptor as $R_{tot}=[R]+[DR]$ and rearranging gives the fraction of receptors occupied:</p>
$$\text{occupancy}=\frac{[DR]}{R_{tot}}=\frac{[D]}{[D]+K_d}.$$
<p>This one formula explains a lot. When $[D]=K_d$, half the receptors are occupied, so $K_d$ measures <b>affinity</b>: a smaller $K_d$ means tighter binding. A drug with $K_d=1$ nanomolar (nM) half-fills its receptors at a billionth of a mole per litre, which is why tiny doses work. Occupancy is 50% at $K_d$, 90% at $9K_d$ and 99% at $99K_d$, so each extra step toward full occupancy needs about ten times more drug. On a logarithmic concentration axis, the curve is a symmetric S-shape. And <b>selectivity</b> comes from different affinities: a drug with $K_d=1$ nM at its target and 1,000 nM at another protein fills 50% of the target at 1 nM while barely touching the other (0.1%). Raise the concentration a thousandfold and the selectivity is lost, which is why many side effects appear at high doses.</p>

<h3>3. Agonists, antagonists and what binding does</h3>
<p>Binding is not the same as acting. An <b>agonist</b> binds and activates the receptor, mimicking the body's own signal: morphine at the μ-opioid receptor, salbutamol at the β₂-adrenergic receptor in the airways. A <b>partial agonist</b> activates the receptor less fully even when every receptor is occupied, so its effect has a ceiling; buprenorphine, a partial opioid agonist, depresses breathing less at high doses than full agonists. An <b>antagonist</b> binds without activating, blocking the receptor. An <b>inverse agonist</b> reduces activity that some receptors show even with nothing bound. <b>Allosteric modulators</b> bind elsewhere on the receptor and turn its response up or down; benzodiazepines bind GABA-A receptors at a separate site and make them respond more strongly to GABA.</p>
<p>A <b>competitive antagonist</b> competes for the same site. Because binding is reversible, enough agonist can always outcompete it; the antagonist simply means more agonist is needed for the same effect. Working through the mass-action algebra with both drugs present shows that the agonist's whole curve shifts to the right by a factor called the <b>dose ratio</b>, $1+[B]/K_B$, where $[B]$ and $K_B$ are the antagonist's concentration and dissociation constant. The maximum effect is unchanged. Naloxone is a competitive opioid antagonist with high affinity: it pushes opioids off their receptors and can restore breathing within minutes after an overdose. A <b>non-competitive antagonist</b> (binding elsewhere, or irreversibly) instead lowers the maximum effect, which no amount of agonist can restore.</p>

<h3>4. Dose–response: potency versus efficacy</h3>
<p>Plotting effect against the logarithm of concentration gives an S-shaped curve described by two numbers. <b>Potency</b> is how much drug is needed, measured by the <b>EC₅₀</b>, the concentration giving half the maximum effect. <b>Efficacy</b> is the biggest effect the drug can produce at any concentration ($E_{max}$). These are independent. A very potent drug is not necessarily a better drug: if a second drug achieves a larger maximum effect at a higher but still safe dose, it is more useful. A drug's EC₅₀ is often lower than its $K_d$, because many tissues have <b>spare receptors</b>: occupying a small fraction already produces a full response through signal amplification inside the cell.</p>
<p>For safety, pharmacologists compare the dose that produces the desired effect in half of subjects (ED₅₀) with the dose that produces toxicity in half (TD₅₀). Their ratio is the <b>therapeutic index</b>, $\text{TD}_{50}/\text{ED}_{50}$. A drug with an index of 100 has a wide safety margin. Some important drugs have narrow ones, close to 2 or 3: digoxin (for heart failure and rhythm), lithium (for bipolar disorder), warfarin and aminoglycoside antibiotics. For these, small changes in the body's handling of the drug can tip a patient from benefit into toxicity, so blood levels are monitored.</p>

<h3>5. Thinking in classes</h3>
<p>Drugs that share a mechanism share most of their effects and side effects, so learning one mechanism teaches many drugs. <b>β-blockers</b> block β-adrenergic receptors that adrenaline uses to speed the heart: they slow heart rate and reduce the force of contraction, which lowers oxygen demand in angina. The same mechanism predicts their side effects: tiredness on exertion; and in people with asthma, non-selective ones also block β₂ receptors that keep airways open, which can trigger bronchospasm. <b>ACE inhibitors</b> block the enzyme that makes angiotensin II, a powerful constrictor of blood vessels, lowering blood pressure; the same enzyme also breaks down bradykinin, and its accumulation causes the dry cough some users get. Other major classes include statins, diuretics and anticoagulants for the circulation; antidepressants, antipsychotics, antiepileptics, opioids and anaesthetics for the nervous system; anti-infectives; anti-inflammatories (NSAIDs, corticosteroids); and endocrine drugs (insulin, metformin, GLP-1 agonists, thyroid hormone).</p>

<h3>6. Adverse effects and interactions</h3>
<p><b>Type A</b> (augmented) adverse effects follow from the drug's known pharmacology and depend on dose: bleeding on an anticoagulant, low blood sugar on insulin. They are the most common. <b>Type B</b> (bizarre) effects are not predictable from the mechanism and are rare: allergic reactions and some cases of severe liver injury. Some type B reactions are linked to genes; people carrying the immune-system variant HLA-B*57:01 are at high risk of a severe reaction to the HIV drug abacavir, so patients are tested before it is used.</p>
<p>Drug <b>interactions</b> come in two kinds. <b>Pharmacodynamic</b> interactions happen when two drugs act on the same system: two drugs that each prolong the heart's electrical recovery (the QT interval) can add up to a dangerous rhythm; two sedatives can together suppress breathing. <b>Pharmacokinetic</b> interactions happen when one drug changes how the body handles another, for example by blocking the liver enzyme that breaks it down, so its levels rise. Older people taking many medicines (<b>polypharmacy</b>) are most at risk.</p>

<h3>7. From molecule to medicine</h3>
<p>New drugs go through <b>preclinical</b> studies in cells and animals, then <b>phase I</b> trials (small numbers of people, testing safety and how the body handles the drug), <b>phase II</b> (hundreds of patients, looking for signs of benefit and the right dose range), <b>phase III</b> (large randomised trials comparing it with standard treatment or placebo), regulatory review by agencies such as the US FDA or European EMA, and <b>phase IV</b> surveillance after approval, which catches rare harms no trial was large enough to see. Only around one in ten drugs that enter phase I is eventually approved, mostly failing on efficacy in phase II or III.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: occupancy</b>
<p>A drug has $K_d=2$ nM. What fraction of receptors does it occupy at 2, 6 and 18 nM?</p>
<p>$2/(2+2)=50\%$; $6/(6+2)=75\%$; $18/(18+2)=90\%$. Each tripling buys less extra occupancy: binding saturates.</p></div>
<div class="ex"><b>Example 2: a competitive antagonist</b>
<p>An agonist gives half its maximum effect at 10 nM. A competitive antagonist with $K_B=1$ nM is present at 9 nM. What agonist concentration now gives half-maximal effect?</p>
<p>Dose ratio $=1+9/1=10$. The curve shifts tenfold to the right: about 100 nM is needed. The maximum effect is still reachable with enough agonist.</p></div>
<div class="ex"><b>Example 3: selectivity from affinity</b>
<p>A β-blocker has $K_d=1$ nM at β₁ receptors (heart) and 50 nM at β₂ receptors (airways). Compare occupancy of each at 5 nM and at 100 nM.</p>
<p>At 5 nM: β₁ $5/6\approx83\%$; β₂ $5/55\approx9\%$. At 100 nM: β₁ $100/101\approx99\%$; β₂ $100/150\approx67\%$. At the lower concentration the drug is fairly selective; at the higher one it substantially blocks airway receptors too. "Cardioselective" is a matter of degree.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Confusing potency with efficacy.</b> Potency is how little drug you need; efficacy is how big an effect you can get.</li>
<li><b>Treating selectivity as absolute.</b> It depends on concentration; at high levels drugs bind their weaker targets too.</li>
<li><b>Assuming an antagonist does something by itself.</b> A pure antagonist has an effect only when the body's own agonist (or a drug) is acting at that receptor.</li>
<li><b>Thinking side effects are random.</b> Most are predictable from the mechanism, acting on the same target in other tissues or on related targets.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Derive the occupancy formula from the law of mass action.</li>
<li>Why does a competitive antagonist shift the dose–response curve without lowering its maximum?</li>
<li>Why can a drug's EC₅₀ be lower than its $K_d$?</li>
<li>What makes a therapeutic index "narrow", and what does it mean in practice?</li>
<li>Explain one side effect of a drug class from its mechanism.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Drug A has EC₅₀ 1 nM and maximum effect 50%; drug B has EC₅₀ 100 nM and maximum effect 100%. Which is more potent? Which is more efficacious?</p><details><summary>Show solution</summary><p>A is more potent (lower EC₅₀); B is more efficacious (higher maximum).</p></details></div>
<div class="prob"><p>Why does naloxone reverse an opioid overdose, and why may the patient relapse into slowed breathing?</p><details><summary>Show solution</summary><p>It is a high-affinity competitive μ-opioid antagonist that displaces the opioid from receptors. Its effect wears off (short half-life) before long-acting opioids are cleared, so the opioid re-occupies the receptors; continued monitoring is needed.</p></details></div>
<div class="prob"><p>Why is a non-selective β-blocker risky in asthma?</p><details><summary>Show solution</summary><p>Blocking β₂ receptors in the airways removes the signal that keeps airway muscle relaxed, which can cause bronchoconstriction.</p></details></div>
<div class="prob"><p>What concentration (in multiples of $K_d$) is needed for 95% occupancy?</p><details><summary>Show solution</summary><p>$x/(x+1)=0.95$ gives $x=19$: $19K_d$.</p></details></div>
<div class="prob"><p>A drug's ED₅₀ is 5 mg/kg and its TD₅₀ is 500 mg/kg. Another's are 5 and 15. Compare their therapeutic indices.</p><details><summary>Show solution</summary><p>100 versus 3. The second has a narrow margin and would need careful dose control and probably level monitoring.</p></details></div>
<div class="prob"><p>An irreversible antagonist inactivates 80% of receptors in a tissue with no spare receptors. What happens to the maximum response of a full agonist?</p><details><summary>Show solution</summary><p>It falls to about 20% of the original, since only 20% of receptors remain available. Adding more agonist cannot restore it (non-competitive behaviour).</p></details></div>
<div class="prob"><p>ACE inhibitors sometimes cause a dry cough. Explain from the mechanism.</p><details><summary>Show solution</summary><p>ACE also breaks down bradykinin. Blocking it lets bradykinin accumulate in the airways, where it irritates cough receptors.</p></details></div>
<div class="prob"><p>Why might a drug that works well in phase II fail in phase III?</p><details><summary>Show solution</summary><p>Phase II studies are small and may overestimate benefit by chance or use selected patients and surrogate measures. Phase III tests real clinical outcomes in large, randomised, more varied populations, revealing smaller true effects or rarer harms.</p></details></div>
</div>
''', ['d4-19', 'd3-24'])
