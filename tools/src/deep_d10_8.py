L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d10-8', 'Advanced', r'''
<p>About half of melanomas carry a mutation in a kinase called BRAF that switches it permanently on, and drugs that block mutant BRAF shrink many of these tumours dramatically. Colorectal cancers can carry the very same mutation, yet the same drugs alone do very little for them. The drug reaches the tumour and binds its target just as well. What differs is the network around the target: in colon cells, blocking BRAF relieves a negative feedback loop, a growth-factor receptor upstream becomes more active, and the signal is rebuilt around the block. <b>Systems pharmacology</b> is the discipline that tries to predict such behaviour. It models how a drug moves through the body, how it engages its target, and how the body's networks respond, so that drug development and trial design can be guided by mechanism and mathematics rather than by trial and error alone.</p>

<h2>Core ideas</h2>
<p>Pharmacology splits into two questions: what the body does to the drug (<b>pharmacokinetics</b>, PK) and what the drug does to the body (<b>pharmacodynamics</b>, PD). Systems pharmacology joins them and embeds the target in its biological network. We build each layer from simple equations and focus on the reasoning each one teaches.</p>

<h3>1. The body as a tank: first-order elimination</h3>
<p>Picture the body as a single well-mixed tank of apparent <b>volume of distribution</b> $V$. Organs such as the liver and kidneys remove drug at a rate proportional to concentration; the proportionality constant is the <b>clearance</b> $CL$, the volume of blood cleared per unit time. The amount in the tank is $VC$, so</p>
$$V\frac{dC}{dt}=-CL\cdot C\quad\Rightarrow\quad C(t)=C_0e^{-kt},\qquad k=\frac{CL}{V}.$$
<p>Setting $e^{-kt_{1/2}}=\tfrac12$ gives the <b>half-life</b> $t_{1/2}=\ln2\cdot V/CL$. The lesson hidden in this formula is that half-life is not a basic property of a drug but a ratio of two others. A long half-life can mean slow removal <em>or</em> a large volume, for example a drug that dissolves into fat and tissues and leaks back slowly. Real bodies need two or more compartments (a fast-equilibrating central one and slower peripheral ones), which produce curves with several exponential phases, but the logic is the same: mass balance plus first-order rates.</p>

<h3>2. Target engagement: binding and the shape of the response</h3>
<p>Most drugs act by binding a protein. If drug $L$ binds receptor $R$ reversibly, $L+R\rightleftharpoons LR$, with dissociation constant $K_d=[L][R]/[LR]$, then the fraction of receptors occupied is</p>
$$\theta=\frac{[LR]}{[R]+[LR]}=\frac{[L]}{[L]+K_d}.$$
<p>At $[L]=K_d$ half the receptors are occupied. Going from 50% to 90% needs nine times the concentration, and from 90% to 99% another elevenfold: saturation means diminishing returns. Biological effects downstream usually follow a similar saturating curve, written as the <b>Emax model</b> $E=E_{max}\frac{C^n}{EC_{50}^n+C^n}$, where the <b>Hill coefficient</b> $n$ captures how switch-like the response is. Wanted and unwanted effects each have their own curves, and the gap between them is called the <b>therapeutic window</b>. Linking a PK model (concentration over time) to a PD model (effect versus concentration) predicts how effects rise and fall over time, including delays when the effect depends on slow downstream processes such as cell turnover.</p>

<h3>3. Clearance comes from organs and blood flow</h3>
<p>The liver can only remove drug that blood delivers. Treating it as a well-mixed compartment with blood flow $Q$, unbound fraction $f_u$ and enzyme capacity $CL_{int}$ gives the <b>well-stirred model</b>:</p>
$$CL_H=\frac{Q\,f_uCL_{int}}{Q+f_uCL_{int}}.$$
<p>Its two limits teach the mechanism. If enzymes are very active ($f_uCL_{int}\gg Q$), $CL_H\approx Q$: the liver extracts almost everything it sees, so clearance is limited by delivery. If enzymes are slow ($f_uCL_{int}\ll Q$), $CL_H\approx f_uCL_{int}$: clearance tracks enzyme activity and protein binding. <b>Physiologically based PK (PBPK)</b> models extend this to every organ, each a compartment with its real volume, blood flow and tissue partitioning. Because the parameters are physiological rather than fitted abstractions, the same model can be re-parameterised to explore how differences in physiology would change exposure, which is why regulators accept PBPK analyses as supporting evidence in some situations.</p>

<h3>4. Networks: why a perfect inhibitor can disappoint</h3>
<p>Back to the hook. Signalling pathways are full of feedback: a pathway's output often suppresses its own input. Model it simply. Let the output be $y=(1-i)s$, where $i$ is the fraction of target activity blocked and $s$ the upstream drive, and let the output suppress the drive, $s=s_0/(1+gy)$, with feedback strength $g$. Choose $s_0=1+g$ so that the untreated output is 1.</p>
<ul>
<li>Without feedback ($g=0$), blocking 90% of the target gives $y=0.1$.</li>
<li>With $g=9$, substituting gives $y=\frac{0.1\times10}{1+9y}$, i.e. $9y^2+y-1=0$, so $y\approx0.28$.</li>
<li>With very strong feedback the equation tends to $gy^2\approx0.1g$, so $y\to\sqrt{0.1}\approx0.32$.</li>
</ul>
<p>Lowering the output releases the brake upstream, so a tenfold inhibition of the target becomes barely a threefold drop in the output. Blocking the upstream node as well cuts off the escape route, which is the logic behind rational drug combinations. Feedback is also why responses can fade over days: cells adapt by changing expression of pathway components.</p>

<h3>5. Combinations: what counts as synergy?</h3>
<p>If two drugs act independently, how much should they do together? Suppose drug A alone kills a fraction $E_A$ of cells and B alone $E_B$. Under independence a cell survives both only if it survives each, with probability $(1-E_A)(1-E_B)$, so the expected combined effect is</p>
$$E_{AB}=E_A+E_B-E_AE_B\quad\text{(Bliss independence)}.$$
<p>With $E_A=E_B=0.5$, independence predicts 0.75, not 1.0: effects do not simply add. A combination is called <b>synergistic</b> only if it beats this baseline. Another baseline, <b>Loewe additivity</b>, treats a drug as if combined with itself and asks whether a mixture behaves like a dilution of one drug. Network models help explain synergy mechanistically, for example two drugs blocking the two parallel routes that otherwise compensate for each other.</p>

<h3>6. Quantitative systems pharmacology and network pharmacology</h3>
<p><b>Quantitative systems pharmacology (QSP)</b> models are systems of ordinary differential equations for disease biology (glucose–insulin regulation, tumour–immune interactions, bone remodelling, clotting cascades) coupled to drug PK and target binding. They are used to ask which target in a pathway would be most effective to hit, which biomarker would best reveal whether a drug engaged its target, and why a drug failed. <b>Network pharmacology</b> works at a coarser level: drugs, targets and proteins as a graph. A drug that binds an unintended protein inherits that protein's network neighbourhood, so shared targets between drugs predict shared side effects, and targets in the same disease module as known disease genes are better candidates.</p>

<h3>7. Variability between people: mixed-effects models</h3>
<p>People differ in size, organ function and genetics. <b>Population PK/PD</b> models (nonlinear mixed-effects models, fitted with tools such as NONMEM, Monolix or nlmixr) describe each person's parameters as a typical value, adjusted by measured <b>covariates</b>, times an unexplained random factor, for example $CL_i=CL_{pop}\cdot f(\text{covariates}_i)\cdot e^{\eta_i}$ with $\eta_i$ normally distributed. "Mixed" means fixed effects (the typical values and covariate relationships) plus random effects (the person-to-person scatter). The big advantage is pooling: a few samples from each of many people, too few to fit anyone individually, together pin down both the typical behaviour and the spread. Simulating many virtual individuals from the fitted model then shows how variable the response to a candidate trial design would be.</p>

<h3>8. Can the model be trusted? Identifiability and validation</h3>
<p>Mechanistic models often have dozens of parameters and few measurements. A parameter is <b>identifiable</b> if the data can pin it down. A simple example: if a model's output depends on two rate constants only through their product $k_1k_2$, then $k_1=2,k_2=3$ and $k_1=1,k_2=6$ fit equally well, and no amount of such data separates them; yet they may predict differently under a new condition that affects $k_1$ alone. Good practice is to check identifiability, quantify parameter uncertainty, run <b>sensitivity analyses</b> to find which parameters drive the predictions, validate on independent data, and document assumptions. Regulators frame this as judging a model's credibility for the specific question it is used to answer. Models inform development and regulatory decisions about drugs; they are not instructions for treating any individual patient.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: same clearance, different half-lives</b>
<p>Two hypothetical compounds both have $CL=5$ L/h. Compound A has $V=20$ L; compound B, which partitions into tissues, has $V=200$ L. Compare their half-lives.</p>
<p>A: $0.693\times20/5\approx2.8$ h. B: $0.693\times200/5\approx28$ h. Removal per hour is identical; B lingers ten times longer only because most of it sits outside the blood, where the clearing organs cannot reach it.</p></div>
<div class="ex"><b>Example 2: flow-limited versus enzyme-limited</b>
<p>Liver blood flow is about 90 L/h. Compound A has $f_uCL_{int}=900$ L/h; compound B has 10 L/h. What happens to each one's hepatic clearance if enzyme activity halves?</p>
<p>A: $90\times900/990=82$ L/h becomes $90\times450/540=75$ L/h, only 8% lower, because delivery limits it. B: $90\times10/100=9$ L/h becomes $90\times5/95=4.7$ L/h, nearly halved. The model tells you in advance which compounds will be sensitive to changes in enzyme activity.</p></div>
<div class="ex"><b>Example 3: is the combination synergistic?</b>
<p>In cell culture, drug A alone inhibits growth by 40% and drug B by 30%. Together they inhibit 80%. Synergy?</p>
<p>Bliss expectation: $0.4+0.3-0.12=0.58$. Observed 0.80 is well above it, so the combination is synergistic by this criterion (replicate experiments and confidence intervals are needed before claiming it).</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Treating half-life as fundamental.</b> It is $\ln2\cdot V/CL$; a change in either piece changes it.</li>
<li><b>Assuming target inhibition equals pathway inhibition.</b> Feedback and parallel pathways can rebuild the signal.</li>
<li><b>Calling any strong combination synergistic</b> without comparing to an independence or additivity baseline.</li>
<li><b>Overfitting mechanistic models</b> with unidentifiable parameters and then trusting their extrapolations.</li>
<li><b>Reading population model outputs as individual treatment instructions.</b> They describe groups and support development decisions; individual care belongs to clinicians.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>How can a drug have a long half-life even though its clearance is high?</li>
<li>Why does occupancy rise so slowly from 90% to 99%?</li>
<li>Why is the clearance of a highly extracted compound insensitive to enzyme activity?</li>
<li>How does negative feedback blunt a highly effective inhibitor, and how do combinations help?</li>
<li>Why does Bliss independence predict less than the sum of two effects?</li>
<li>What does it mean for a parameter to be unidentifiable, and why is that dangerous?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A compound has $V=100$ L and $CL=10$ L/h. What is its half-life, and what fraction remains after three half-lives?</p><details><summary>Show solution</summary><p>$0.693\times100/10\approx6.9$ h; after three half-lives $1/8=12.5\%$ remains.</p></details></div>
<div class="prob"><p>A ligand binds its receptor with $K_d=2$ nM. What concentration gives 80% occupancy?</p><details><summary>Show solution</summary><p>$C/(C+K_d)=0.8\Rightarrow C=4K_d=8$ nM.</p></details></div>
<div class="prob"><p>In the well-stirred model, what is the largest hepatic clearance possible, and why?</p><details><summary>Show solution</summary><p>Liver blood flow $Q$: as $f_uCL_{int}\to\infty$, $CL_H\to Q$. The liver cannot clear more blood than passes through it.</p></details></div>
<div class="prob"><p>In the feedback model with $g=9$, what output remains if the inhibitor blocks 99% of target activity?</p><details><summary>Show solution</summary><p>$y=0.01\times10/(1+9y)$, i.e. $9y^2+y-0.1=0$, so $y=(-1+\sqrt{1+3.6})/18\approx0.064$. Without feedback it would be 0.01: still a sixfold loss of effect.</p></details></div>
<div class="prob"><p>Two drugs each kill 60% of cells alone. What combined kill does Bliss independence predict?</p><details><summary>Show solution</summary><p>$0.6+0.6-0.36=0.84$.</p></details></div>
<div class="prob"><p>A model's output depends on parameters $a$ and $b$ only through $a/b$. Can you estimate $a$ from these data? What could help?</p><details><summary>Show solution</summary><p>No: only the ratio is identifiable. You need a different measurement or experiment in which $a$ and $b$ enter separately (for instance, a condition that changes $b$ alone), or independent prior information on one of them.</p></details></div>
<div class="prob"><p>Why does a population model pool sparse data from many people rather than fit each person separately?</p><details><summary>Show solution</summary><p>Each person has too few samples to fit all parameters alone. Pooling estimates the typical values and the between-person spread jointly; each individual's estimate is then informed by the population (shrinkage toward the typical value).</p></details></div>
<div class="prob"><p>Why might inhibiting one kinase lose efficacy over days even without any new mutations?</p><details><summary>Show solution</summary><p>Network adaptation: relief of negative feedback activates upstream receptors, parallel pathways compensate, and expression of pathway components changes, rebuilding downstream signalling.</p></details></div>
</div>
''', ['d5-10', 'd4-35'])
