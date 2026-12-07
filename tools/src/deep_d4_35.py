L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-35', 'Advanced', r'''
<p>Every cell in your body keeps a roughly 24-hour clock, even in a dish with no daylight. No single molecule in it "knows" the time. The clock arises because a few proteins switch each other's genes on and off in a loop, with delays built in. Take the loop apart and study each protein separately, and the oscillation disappears: it is a property of the connections, not of the parts. <b>Systems biology</b> studies exactly such properties: switches that flip and stay flipped, signals that adapt, responses that are robust to noise. It combines large-scale measurement with mathematical models to ask why a network of interacting genes, proteins and metabolites behaves as it does. This lesson builds the core models from single equations you can solve by hand: production and decay, cooperative switches, feedback, noise, and the linear-programming view of whole-cell metabolism.</p>

<h2>Core ideas</h2>

<h3>1. The simplest model: production minus degradation</h3>
<p>A protein is made at a constant rate $\beta$ (molecules or concentration per minute) and removed (degraded or diluted by cell growth) at a rate proportional to how much is there, $\gamma x$. The rate of change is production minus removal.</p>
$$\frac{dx}{dt}=\beta-\gamma x.$$
<p>Two things follow. The <b>steady state</b>, where production balances removal, is $x^*=\beta/\gamma$. And starting from zero, the solution is $x(t)=x^*(1-e^{-\gamma t})$: the level reaches half of its final value at $t_{1/2}=\ln2/\gamma$, exactly the protein's half-life. Make it concrete: production 10 nM/min, half-life 20 min, so $\gamma=\ln2/20=0.035$ per minute and $x^*=10/0.035\approx290$ nM, reached (to about 97%) after five half-lives, 100 minutes. The surprising lesson is that the response time is set only by the removal rate, not by how fast the protein is made. A stable protein responds slowly no matter how strongly its gene is switched on.</p>

<h3>2. Regulation and cooperativity: the Hill function</h3>
<p>Production is usually controlled by a regulator, such as a transcription factor binding the gene's promoter. If the factor's concentration is $u$ and it activates the gene, production often follows</p>
$$\beta\,\frac{u^n}{K^n+u^n}.$$
<p>This <b>Hill function</b> rises from 0 to 1, is exactly 1/2 at $u=K$, and its steepness is set by $n$, the <b>Hill coefficient</b>. Where does $n$ come from? If $n$ copies of the factor must bind together (cooperatively) to switch the gene on, the chance that the site is fully occupied grows as $u^n$ at low concentrations. For $n=1$, going from 10% to 90% activation takes an 81-fold increase in $u$; for $n=4$, only a 3-fold increase. High $n$ turns a gradual dose into an almost digital switch.</p>

<h3>3. Negative feedback: faster and steadier</h3>
<p>Now let a protein repress its own gene: production $\beta/(1+(x/K)^n)$. This <b>negative autoregulation</b> is the most common motif in bacterial gene networks. Why would evolution favour it? Compare with simple regulation reaching the same steady state. With $\gamma=1$ and simple production $\beta=1$, the steady state is 1 and the half-way time is $\ln2\approx0.69$. With self-repression, $\beta=2$, $K=1$, $n=4$, the steady state is also 1 (since $2/(1+1)=1$), but production starts at twice the rate and shuts off as $x$ approaches 1. Solving numerically, it reaches half its final level at $t\approx0.29$, more than twice as fast. Feedback lets the cell use a strong promoter for speed while capping the final level. It also resists noise: if $x$ drifts high, production falls; if low, production rises.</p>
<p>Add a <b>delay</b> to negative feedback (the time to transcribe, translate and move a repressor into the nucleus) and something new can happen: by the time the repressor acts, the level has overshot, then it undershoots, and the system can settle into sustained <b>oscillation</b>. Circadian clocks, pulses of the tumour-suppressor p53 and the synthetic three-gene "repressilator" built in bacteria all work this way.</p>

<h3>4. Positive feedback: switches with memory</h3>
<p>Let a protein activate its own gene cooperatively: $\frac{dx}{dt}=\frac{x^2}{1+x^2}-0.4x$. Find the steady states by setting production equal to removal. One is $x=0$. Others satisfy $\frac{x}{1+x^2}=0.4$, i.e. $0.4x^2-x+0.4=0$, giving $x=0.5$ and $x=2$. Check stability by asking which way $x$ moves nearby. At $x=0.3$, production $0.083$ is less than removal $0.12$, so $x$ falls toward 0. At $x=1$, production $0.5$ exceeds removal $0.4$, so $x$ rises toward 2. At $x=3$, removal wins and $x$ falls back to 2. So 0 and 2 are stable, and 0.5 is an unstable threshold between them.</p>
<p>That is <b>bistability</b>: two stable states under identical conditions. A brief push above 0.5 sends the system to the high state, where it stays after the push is gone: memory. Cell-fate decisions, the commitment to divide, and the bacterial lac operon's all-or-none induction use this logic. It explains why differentiated cells stay differentiated, and why reprogramming them requires forcing several master regulators at once.</p>

<h3>5. Feed-forward loops and robust adaptation</h3>
<p>In an <b>incoherent feed-forward loop</b>, a signal activates a target directly and also activates a repressor of the same target. The target rises quickly, then is pulled back down as the slower repressor accumulates: a pulse. Such loops make responses depend on the relative change in a signal (fold-change detection) rather than its absolute level. A related property is <b>perfect adaptation</b>: bacterial chemotaxis responds to a change in attractant concentration and then returns precisely to its baseline tumbling rate whatever the background level. The mechanism is <b>integral feedback</b>, the same principle engineers use in thermostats without steady-state error: a slow variable accumulates the difference between the output and its set point, and keeps adjusting until that difference is zero.</p>

<h3>6. Noise: when molecules are few</h3>
<p>The equations above treat concentrations as smooth quantities. But a bacterium may contain 10 copies of a regulator and one copy of its gene, and each production or degradation event is a random chemical encounter. Then identical cells in identical environments differ. For the simplest case, production at rate $k$ and degradation at rate $\gamma$ per molecule, the copy number at steady state follows a Poisson distribution with mean $k/\gamma$ and standard deviation $\sqrt{k/\gamma}$. With mean 100, the coefficient of variation (standard deviation over mean) is 10%; with mean 5, it is 45%. Low-copy molecules are inherently noisy. Real genes are noisier still, because transcription happens in bursts.</p>
<p>Such systems are simulated exactly with the <b>Gillespie algorithm</b>: from the current molecule counts, compute the rate of each possible reaction, draw the waiting time to the next event from an exponential distribution with the total rate, pick which reaction happens in proportion to its rate, update the counts and repeat. Noise is not always harmful. A bacterial population in which a few cells randomly switch into a dormant, slow-growing state survives antibiotic attacks that kill the rest: <b>bet-hedging</b>, one source of antibiotic persistence.</p>

<h3>7. Whole-cell metabolism without rate constants: flux balance analysis</h3>
<p>Kinetic models need rate constants that are unknown for most of the thousands of reactions in a cell. <b>Flux balance analysis</b> (FBA) avoids them. Write the network as a <b>stoichiometric matrix</b> $S$: rows are metabolites, columns are reactions, entries record how many molecules each reaction consumes (negative) or produces (positive). Over the time scale of growth, internal metabolites neither pile up nor run out, so the vector of reaction rates (fluxes) $\mathbf v$ must satisfy $S\mathbf v=0$: every metabolite is produced as fast as it is used. Add bounds (uptake of glucose at most 10 units, irreversible reactions non-negative) and pick an objective, usually the rate of producing biomass. Maximising a linear objective under linear constraints is <b>linear programming</b>, solvable for networks with thousands of reactions.</p>
<p>A toy network: uptake $v_1$ brings in nutrient A (at most 10); $v_2$ converts A to B; $v_3$ converts A to C; $v_4$ makes biomass from one B and one C. Balance for A: $v_1=v_2+v_3$. For B: $v_2=v_4$. For C: $v_3=v_4$. So $v_1=2v_4$, and maximal growth is $v_4=5$. Delete the gene for $v_3$: C can no longer be made, $v_4=0$, the knockout is predicted lethal. Add an alternative route $v_5$ converting B to C, and the same knockout leaves growth at 5 (A goes to B, half of B to C). This is how FBA predicts gene essentiality and suggests metabolic engineering strategies, from nothing but the wiring.</p>

<h3>8. Data-driven systems biology</h3>
<p>The other half of the field is measurement at scale: transcriptomics, proteomics and metabolomics; single-cell and spatial data; perturbation screens that knock out every gene. From these come inferred networks (see the gene regulatory network lesson), multi-omics integration and, increasingly, machine-learning models trained on millions of cells. The two halves meet when models make predictions that new experiments test.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: response time</b>
<p>A protein has a half-life of 2 hours in a cell that divides every 30 minutes. Removal combines degradation ($\ln2/120$ per min) and dilution by growth ($\ln2/30$ per min): $\gamma=0.0058+0.0231=0.029$ per minute, effective half-life 24 minutes. In fast-growing bacteria, dilution, not degradation, sets most response times.</p></div>
<div class="ex"><b>Example 2: steepness of a switch</b>
<p>For a Hill function with $n=2$, what fold change in $u$ moves activation from 10% to 90%? Solve $u^2/(K^2+u^2)=0.1$: $u=K/3$. And $=0.9$: $u=3K$. Ratio 9. In general the ratio is $81^{1/n}$: 81 for $n=1$, 9 for $n=2$, 3 for $n=4$.</p></div>
<div class="ex"><b>Example 3: memory in a switch</b>
<p>In the bistable model, the cell starts at $x=0$. A transient signal adds production for a while, pushing $x$ to 0.8, then stops. Since 0.8 is above the threshold 0.5, $x$ continues rising to 2 and stays there. If the signal had pushed $x$ only to 0.4, it would have decayed back to 0: the response is all or none.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Assuming stronger expression means faster response.</b> Response time is set by removal (degradation plus dilution).</li>
<li><b>Treating every steady state as stable.</b> Check which way the system moves nearby.</li>
<li><b>Ignoring noise for low-copy molecules.</b> Averages can hide very different individual cells.</li>
<li><b>Reading FBA fluxes as measurements.</b> They are optimal predictions under assumptions about the objective and medium.</li>
<li><b>Expecting oscillation from any negative feedback.</b> It needs enough delay and steepness.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the half-way time to steady state equal to the protein's half-life?</li>
<li>Where does the Hill coefficient come from, and what does a large one do?</li>
<li>Why does negative autoregulation speed up responses?</li>
<li>How do you tell a stable steady state from an unstable one?</li>
<li>What does $S\mathbf v=0$ assume, and why does FBA not need rate constants?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A protein is made at 10 nM/min and degraded with half-life 20 min. Steady-state level?</p><details><summary>Show solution</summary><p>$\gamma=\ln2/20=0.0347$/min; steady state $10/0.0347\approx288$ nM, approached over about 4–5 half-lives.</p></details></div>
<div class="prob"><p>What does increasing the Hill coefficient do to a dose–response curve?</p><details><summary>Show solution</summary><p>Makes it steeper, more switch-like, around $K$.</p></details></div>
<div class="prob"><p>FBA predicts a knockout is lethal but the strain grows. Two possible reasons?</p><details><summary>Show solution</summary><p>A missing alternative pathway or isozyme in the model; wrong assumptions about the medium or objective; gene annotation errors.</p></details></div>
<div class="prob"><p>For $dx/dt=x^2/(1+x^2)-0.5x$, find all steady states and their stability.</p><details><summary>Show solution</summary><p>$x=0$, or $x/(1+x^2)=0.5$, i.e. $x^2-2x+1=0$, $x=1$ (a double root). At $x=0.5$: $0.2-0.25&lt;0$; at $x=2$: $0.8-1&lt;0$. So $x$ falls on both sides of 1; only 0 is a robust stable state, and 1 is a borderline (half-stable) point. This is the edge of bistability: a slightly lower degradation rate creates two high states, one stable.</p></details></div>
<div class="prob"><p>A molecule has steady-state mean 25 copies under simple birth–death dynamics. What is its coefficient of variation?</p><details><summary>Show solution</summary><p>Poisson: SD $=5$, CV $=20\%$.</p></details></div>
<div class="prob"><p>In the toy FBA network, the uptake bound rises from 10 to 16. What is the maximal growth?</p><details><summary>Show solution</summary><p>$v_4=v_1/2=8$.</p></details></div>
<div class="prob"><p>Why might a cell use a stable protein for a slow developmental decision and an unstable one for a fast stress response?</p><details><summary>Show solution</summary><p>Response time scales with the half-life: unstable proteins can rise and fall quickly; stable ones integrate signals over long periods and resist brief fluctuations.</p></details></div>
<div class="prob"><p>What two ingredients does negative feedback need to produce sustained oscillations?</p><details><summary>Show solution</summary><p>A sufficient delay in the loop (and/or several steps) and a steep (non-linear) response, so the system overshoots rather than settling.</p></details></div>
</div>
''', ['d4-11', 'd1-32', 'd1-35'])
