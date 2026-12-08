L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d10-1', 'Advanced', r'''
<p>In 1999 the Mars Climate Orbiter flew into the Martian atmosphere and broke up. Nothing was broken: the software worked, the engine worked, the navigation worked. One team produced thrust data in pound-force seconds and another consumed it as newton-seconds, and the spacecraft quietly drifted about 170 km lower than intended. No component failed; the <em>interface</em> between two correct components failed. That is the recurring story of large engineering projects, and it is why <b>systems engineering</b> exists: a discipline whose object of study is not any part but the whole, and whose central claim is that the hard problems live between the boxes, not inside them.</p>

<h2>Core ideas</h2>
<p>Systems engineering is best understood as a set of responses to four facts about complex projects: errors get more expensive with time, parts interact, uncertainty must be budgeted, and nobody can hold the whole system in their head.</p>

<h3>1. Why effort moves to the front: the cost-of-change curve</h3>
<p>Empirical studies across aerospace, defence and software all find the same shape: a defect introduced in requirements and caught in requirements costs almost nothing to fix; caught in design it costs several times more; in integration and test, tens of times more; after delivery, hundreds of times more. The mechanism is simple: a requirement is a sentence, but by integration that sentence has become hardware, software, test rigs, supplier contracts and documentation, all of which must change together. The lesson is not that early work is virtuous but that it has leverage, and that is the economic justification for spending real money on requirements and architecture before anyone builds anything.</p>

<h3>2. The V model</h3>
<p>The standard picture is the <b>V model</b>. Going down the left arm, the system is decomposed: stakeholder needs, system requirements, architecture, subsystem requirements, component design. At the bottom sits implementation. Going up the right arm, it is reassembled and checked: component tests, subsystem integration, system verification, validation with users. The crucial structure is horizontal, not vertical: each level on the right tests against the matching level on the left. Component tests check component designs; system validation checks the original stakeholder needs. That pairing is what makes the V more than a project schedule. It forces a question at each step down, "how will we ever test this?", and a requirement nobody can test is a requirement nobody can deliver. <b>Verification</b> asks whether we built the thing right (does it meet the specification); <b>validation</b> asks whether we built the right thing (does it meet the need). Agile and iterative projects do not abandon the V: they run many small Vs, which lets needs be discovered rather than assumed.</p>

<h3>3. Requirements that can be checked</h3>
<p>A good requirement is necessary, unambiguous, verifiable, feasible and traceable. "The system should be fast" fails on three counts at once. "The system shall return a result within 2 s for 95% of requests at a load of 100 requests per second" names a quantity, a statistic and a condition, so a test can pass or fail it. Requirements split into <b>functional</b> ones (what it does) and <b>non-functional</b> ones (accuracy, reliability, safety, mass, power, cost), and projects fail far more often on the second group. <b>Traceability</b> means every requirement links to the need it serves, the design elements that implement it and the tests that verify it. The links are what let you answer a question nobody can answer by memory in a large project: if this requirement changes, what else must change?</p>

<h3>4. Interfaces and architecture</h3>
<p>Decomposition means choosing where to cut, and every cut creates an interface. A system of $n$ subsystems has up to $n(n-1)/2$ possible pairwise interfaces, so interface count grows quadratically while part count grows linearly. Good architecture chooses cuts that minimise those interactions: the modularity idea from software design applied to mechanical, electrical, thermal and data boundaries. Each remaining interface is then written down precisely in an interface control document: units, ranges, coordinate frames, timing, tolerances, protocols, error behaviour. Model-based systems engineering (with languages such as SysML) replaces scattered documents with one machine-readable model, so that an inconsistency can be detected rather than discovered in flight.</p>

<h3>5. Budgets, margins and reliability</h3>
<p>Resources that are shared across subsystems are tracked as <b>budgets</b>: mass, power, data rate, cost, and even error. Each subsystem gets an allocation, allocations are summed, and the remainder against the limit is the <b>margin</b>, which is held deliberately large early (when estimates are poor) and shrinks as the design matures. Error budgets add in a particular way: independent random errors combine in quadrature, so a system with three independent 0.3-unit error sources has a total of $\sqrt{3\times0.3^2}=0.52$ units, not 0.9. Reliability composes the opposite way. If $n$ components must all work and each works with probability $p$, the system works with probability $p^n$. With 200 components at 0.999 each, system reliability is $0.999^{200}=0.82$: nearly one failure in five, from parts that are individually excellent. This single calculation explains why high-reliability systems need redundancy (two independent units each failing 2% of the time fail together only 0.04% of the time, <em>if</em> their failures really are independent, which common power supplies, shared software and common environments quietly destroy).</p>

<h3>6. Risk, maturity and the life cycle</h3>
<p>Risks are tracked by likelihood and consequence on a matrix, with mitigation plans and named owners for the worst. Technology maturity is tracked with <b>technology readiness levels</b> from 1 (basic principles observed) to 9 (proven in operational use), and the rule is to avoid immature technology on the critical path, because schedule risk compounds. Progress is gated by design reviews, and baselined designs change only through <b>configuration management</b>, so everyone builds against the same version. Finally, the system is considered over its whole life: manufacture, operation, maintenance, upgrade and disposal, where most of the total cost usually lies.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a mass budget with margins</b>
<p>A 100 kg satellite has subsystem estimates totalling 85 kg, each carried with 20% margin at preliminary design. Is the design feasible?</p>
<p>With margin, $85\times1.2=102$ kg, over the limit. The options are to cut mass, to reduce margin where estimates are already based on flight-proven hardware (margin should reflect uncertainty, not be a uniform ritual), or to renegotiate the launch allocation. Discovering this at preliminary design costs a redesign; discovering it at integration costs a mission.</p></div>
<div class="ex"><b>Example 2: redundancy arithmetic</b>
<p>A control computer fails with probability 2% over the mission. Two in parallel, either sufficient. What is the failure probability, and what undermines the answer?</p>
<p>If failures are independent, $0.02^2=0.04\%$, a 50-fold improvement. But if both run the same software, a software defect takes out both, and the true failure probability is dominated by that common cause. Genuine redundancy requires independence in design, power, data and environment, which is why safety-critical systems sometimes use dissimilar implementations.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Unverifiable requirements</b> ("user friendly", "robust") that nobody can pass or fail.</li>
<li><b>Treating interfaces as a detail</b> to be sorted out during integration, which is where they then consume the schedule.</li>
<li><b>Uniform margins</b> applied as policy rather than reflecting where uncertainty actually is.</li>
<li><b>Claiming redundancy</b> without checking for common-cause failures.</li>
<li><b>Verifying but never validating</b>: delivering a system that meets every requirement and does not meet the need.</li>
<li><b>Optimising subsystems separately.</b> The best components rarely make the best system; the system optimum usually requires some subsystem to be deliberately suboptimal.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does the cost of fixing a defect grow so steeply with the phase in which it is found?</li>
<li>What is the difference between verification and validation, and which arm of the V does each sit on?</li>
<li>Why does interface complexity grow faster than part count?</li>
<li>Why do independent errors add in quadrature while series reliabilities multiply?</li>
<li>What would make a nominally redundant pair behave as a single point of failure?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Rewrite "the system should be fast" as a verifiable requirement.</p><details><summary>Show solution</summary><p>For example: "The system shall return a result within 2 s for 95% of requests under a sustained load of 100 requests per second at 25 °C." It states a measurable quantity, a statistical criterion and the conditions of test.</p></details></div>
<div class="prob"><p>Why do integration problems cluster at interfaces?</p><details><summary>Show solution</summary><p>Each team develops against its own assumptions about the other side (units, timing, coordinate frames, tolerances, error handling). Those assumptions are never exercised until the parts are connected, so mismatches surface only at integration.</p></details></div>
<div class="prob"><p>A system has 500 series components each with reliability 0.9995. What is the system reliability?</p><details><summary>Show solution</summary><p>$0.9995^{500}=e^{500\ln0.9995}\approx e^{-0.25}=0.78$. Series systems are much less reliable than their parts.</p></details></div>
<div class="prob"><p>Four independent error sources contribute 0.2, 0.3, 0.1 and 0.4 units. What is the total error budget?</p><details><summary>Show solution</summary><p>$\sqrt{0.04+0.09+0.01+0.16}=\sqrt{0.30}=0.55$ units. The 0.4 source dominates, which tells you where to spend effort.</p></details></div>
<div class="prob"><p>What do TRL 4 and TRL 9 mean, and why does TRL matter to schedule?</p><details><summary>Show solution</summary><p>TRL 4: component validated in a laboratory environment. TRL 9: the system has been proven in successful operational use. Low-TRL items have unknown development time, so putting them on the critical path makes the schedule unpredictable.</p></details></div>
<div class="prob"><p>A subsystem team proposes a lighter design that needs 30% more power. How should the decision be made?</p><details><summary>Show solution</summary><p>As a trade study at system level: the extra power consumes the power budget (bigger batteries or solar array, itself extra mass and cost) and adds heat, so the net system mass may rise. Compare alternatives against weighted criteria using the system budgets, not the subsystem's own objective.</p></details></div>
<div class="prob"><p>Two teams exchange a trajectory correction value. Name three things the interface document must fix to prevent a Mars Climate Orbiter failure.</p><details><summary>Show solution</summary><p>Units, coordinate frame and sign convention, plus timing or sampling rate, numeric range and precision, and the behaviour when a value is missing or invalid.</p></details></div>
</div>
''', ['d9-2'])
