L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-29', 'Core', r'''
<p>Build a device from 100 components, each with a 99% chance of surviving a year. What is the chance the device survives the year? Not 99%: it is $0.99^{100}$, about 37%. Complexity multiplies risk. Yet a modern airliner, with millions of parts, suffers a catastrophic failure far less than once in a billion flight hours, better than any one of its components. How can a system be more reliable than its parts? Through redundancy, careful analysis of how things fail, and design that keeps people safe even when they do. <b>Reliability engineering</b> asks how likely a system is to keep working, how it might fail and what to do about it. <b>Safety engineering</b> makes sure that when things do fail, people are not harmed. Both are mandatory in medical devices, aerospace, automotive and robotics.</p>

<h2>Core ideas</h2>
<p>A product's rate of failure is not constant over its life: it starts high, settles low for a long period, and rises again as parts wear out. The figure shows this bathtub curve, and the mathematics below describes each phase.</p>

<h3>1. Reliability and failure rate</h3>
<p><b>Reliability</b> $R(t)$ is the probability that an item works without failure up to time $t$. The <b>failure rate</b> (hazard) $\lambda$ is the probability per unit time that a surviving item fails now. If $\lambda$ is constant, the fraction of survivors lost per hour is fixed: $\frac{dR}{dt}=-\lambda R$, whose solution is $R(t)=e^{-\lambda t}$, the same exponential decay as radioactive atoms. The <b>mean time to failure</b> is the average lifetime, $\text{MTTF}=\int_0^\infty R\,dt=1/\lambda$. Beware a common misreading: at $t=\text{MTTF}$, $R=e^{-1}=37\%$, so most items have already failed by then. An MTTF of 50 years does not mean a unit lasts 50 years; it means that in a large fleet, about 2% fail each year. Electronics failure rates are often quoted in FIT, failures per $10^9$ hours.</p>

<h3>2. The bathtub curve and the Weibull distribution</h3>
<p>Real failure rates change over life. <b>Infant mortality</b>: manufacturing defects (bad solder joints, contaminated parts) show up early, and the rate falls as defective units are weeded out; <b>burn-in</b> (running units for a time before shipping) and screening catch them in the factory. <b>Useful life</b>: a long period of low, roughly constant, random failures. <b>Wear-out</b>: fatigue, wear, corrosion and ageing make the rate climb. The <b>Weibull distribution</b> captures all three with one shape parameter $\beta$: $R(t)=e^{-(t/\eta)^\beta}$, whose hazard is proportional to $t^{\beta-1}$. If $\beta&lt;1$ the hazard falls (infant mortality), $\beta=1$ gives the constant exponential case, and $\beta&gt;1$ rising wear-out. This matters for maintenance: replacing parts on a schedule helps only if $\beta&gt;1$. For random failures, a new part is no better than an old one that is still working.</p>

<h3>3. Systems: series, parallel and voting</h3>
<p>If a system needs every part to work (a <b>series</b> system) and failures are independent, its reliability is the product $R=\prod R_i$, which falls quickly with part count; in failure-rate terms, the rates simply add. If any one of several parts suffices (<b>parallel redundancy</b>), the system fails only if all fail: $R=1-\prod(1-R_i)$. Two units each 90% reliable give 99%; three give 99.9%. A <b>2-out-of-3 voting</b> arrangement, common in safety systems, works if at least two agree: $R=3R^2-2R^3$, and it can also outvote a single faulty sensor that gives a wrong reading rather than none.</p>
<p>The catch is independence. A <b>common-cause failure</b>, such as two pumps sharing one power supply, the same software bug in two "redundant" computers, or one fire destroying both, defeats redundancy. Designers use <b>diversity</b> (different designs or suppliers), physical separation and independent supplies, and they model common causes explicitly. For repairable systems, <b>availability</b>, the fraction of time the system is working, is $\frac{\text{MTBF}}{\text{MTBF}+\text{MTTR}}$, where MTBF is mean time between failures and MTTR mean time to repair. Faster repair is as valuable as fewer failures.</p>

<h3>4. Finding failures before they happen</h3>
<ul><li><b>FMEA</b> (failure mode and effects analysis) works bottom-up: for each component or function, list how it can fail, the effect on the system, the causes, and the existing controls. Rate <b>severity</b>, <b>occurrence</b> and <b>detection</b> from 1 to 10; their product is a risk priority number used to rank actions, though anything with high severity deserves attention regardless of its product.</li>
<li><b>Fault tree analysis</b> works top-down: start from an undesired event ("patient receives overdose") and ask what combinations of lower events cause it, through AND gates (all inputs needed: multiply probabilities, if independent) and OR gates (any input suffices: for small probabilities, approximately add). The tree shows which single failures can cause the top event on their own, the first things to fix.</li>
<li><b>Hazard analyses</b>: preliminary hazard analysis early in design, HAZOP for process plants (systematically asking "what if more, less, none, reverse" for every flow), and STPA for complex software-intensive systems, where accidents often arise from unsafe interactions rather than broken parts.</li></ul>
<p>Since waiting years for field failures is impractical, <b>accelerated life testing</b> stresses units harder (heat, vibration, voltage, humidity) to provoke the same failure mechanisms faster. For thermally driven mechanisms, the Arrhenius law gives the acceleration factor: chemical reaction rates rise exponentially with temperature, $AF=\exp\left[\frac{E_a}{k}\left(\frac1{T_{use}}-\frac1{T_{test}}\right)\right]$, with activation energy $E_a$ and Boltzmann's constant $k=8.617\times10^{-5}$ eV/K. HALT (highly accelerated life testing) pushes beyond specification to find weak points.</p>

<h3>5. Designing for safety</h3>
<p><b>Risk</b> combines how bad a harm is with how likely: severity times probability. It is reduced in a fixed order of preference, the <b>hierarchy of controls</b>: eliminate the hazard; reduce it by inherently safe design (lower voltage, smaller forces, less stored energy); add engineering safeguards (guards, interlocks, current limits, light curtains); add warnings; rely on training and procedures; and finally personal protective equipment. The order reflects reliability: a guard works whether or not anyone remembers the procedure.</p>
<p><b>Fail-safe design</b> chooses a failure state that is safe: an elevator's brakes are held off by power, so losing power stops the car; a railway signal defaults to red. <b>Defence in depth</b> stacks independent layers so that an accident needs all of them to fail. If three independent layers each fail one time in 100, all three fail together one time in a million. Software safety relies on watchdogs, independent hardware safety channels that do not trust the main software, and rigorous verification.</p>

<h3>6. Standards and learning</h3>
<p>Regulated fields codify these methods: ISO 14971 (risk management for medical devices), IEC 60601 (medical electrical equipment), IEC 62304 (medical device software), IEC 61508 (functional safety, with safety integrity levels that set required failure probabilities), ISO 26262 (automotive), and ISO 10218 with ISO/TS 15066 (industrial and collaborative robots). After incidents, root cause analysis asks why the system allowed the error, not just who made it; blame-free reporting surfaces near-misses before they become accidents.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: MTTF and fleet failures</b>
<p>A device has a constant failure rate of $2\times10^{-6}$ per hour. MTTF? Chance of surviving 5 years of continuous use? Expected failures in a fleet of 10,000 over 5 years?</p>
<p>MTTF $=500{,}000$ h, about 57 years. Five years is 43,800 h: $R=e^{-0.0876}=0.916$. About $10{,}000\times0.084=840$ units fail. A 57-year MTTF still means hundreds of field failures, so plan service and spares accordingly.</p></div>
<div class="ex"><b>Example 2: redundancy and its weak spot</b>
<p>A cooling system has two pumps, each 90% reliable over a year, either sufficient. Both run from one power supply, 98% reliable. System reliability?</p>
<p>Pumps in parallel: $1-0.1^2=0.99$. In series with the supply: $0.99\times0.98=0.970$. The shared supply now causes two-thirds of the unreliability; a second independent supply would raise the system to $0.99\times(1-0.02^2)=0.9896$.</p></div>
<div class="ex"><b>Example 3: a fault tree and an accelerated test</b>
<p>Overdose occurs if (sensor fails AND alarm fails) OR software fault. Probabilities 0.01, 0.02 and 0.001 per year. Also: how many field hours does 1000 h at 85 °C represent at 25 °C if $E_a=0.7$ eV?</p>
<p>AND: $0.01\times0.02=0.0002$. OR with 0.001: about $0.0012$ per year. The software fault alone dominates, so it is the priority. Arrhenius: $\frac{0.7}{8.617\times10^{-5}}\left(\frac1{298}-\frac1{358}\right)=8124\times0.000562=4.56$; $AF=e^{4.56}\approx96$, so 1000 test hours represent about 96,000 hours, 11 years, for that mechanism.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Reading MTTF as typical lifetime.</b> With constant failure rate, 63% of units have failed by the MTTF.</li>
<li><b>Assuming redundant parts fail independently</b> when they share power, software, environment or maintenance.</li>
<li><b>Scheduled replacement for random failures,</b> which wastes parts and can introduce new infant-mortality failures.</li>
<li><b>Ranking risks by RPN alone</b> and neglecting rare but catastrophic failure modes.</li>
<li><b>Relying on warnings and training</b> where a design change or guard is possible.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Derive $R=e^{-\lambda t}$ from a constant failure rate.</li>
<li>Why is reliability at $t=$ MTTF only 37%?</li>
<li>What does the Weibull shape parameter tell you about whether preventive replacement helps?</li>
<li>Why do series systems need extremely reliable parts?</li>
<li>How do common-cause failures undermine redundancy?</li>
<li>Why is a guard preferred to a warning sign?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Two parts in series, $R=0.95$ and $0.98$. System reliability?</p><details><summary>Show solution</summary><p>$0.95\times0.98=0.931$.</p></details></div>
<div class="prob"><p>Two parallel units, each $R=0.9$. And three?</p><details><summary>Show solution</summary><p>$1-0.01=0.99$; $1-0.001=0.999$.</p></details></div>
<div class="prob"><p>A 2-out-of-3 voting system of sensors with $R=0.9$ each. Reliability?</p><details><summary>Show solution</summary><p>$3(0.81)-2(0.729)=2.43-1.458=0.972$.</p></details></div>
<div class="prob"><p>MTBF 1000 h and MTTR 10 h. Availability? What if repair takes 50 h?</p><details><summary>Show solution</summary><p>$1000/1010=99.0\%$; $1000/1050=95.2\%$.</p></details></div>
<div class="prob"><p>MTTF is 10 years (constant rate). Probability of surviving 1 year?</p><details><summary>Show solution</summary><p>$e^{-0.1}=0.905$.</p></details></div>
<div class="prob"><p>FMEA: mode A has S=9, O=3, D=4; mode B has S=4, O=6, D=5. Which has the higher RPN, and which would you address first?</p><details><summary>Show solution</summary><p>A: 108; B: 120. B has the higher RPN, but A's severity of 9 (serious harm) means it should be addressed regardless; many standards require action on high severity.</p></details></div>
<div class="prob"><p>A bearing's life fits a Weibull with $\beta=3$; an electronic board's with $\beta=1$. Where does scheduled replacement make sense?</p><details><summary>Show solution</summary><p>Only for the bearing: its hazard rises with age (wear-out). The board's hazard is constant, so a new board is no more reliable than a working old one.</p></details></div>
<div class="prob"><p>Apply the hierarchy of controls to a robot cell where the arm could strike an operator.</p><details><summary>Show solution</summary><p>Eliminate: automate the task so nobody enters. Design: limit speed and force (collaborative robot). Engineering: fences with interlocked doors, light curtains, safety-rated stop. Then warning signs, training and procedures, and finally PPE.</p></details></div>
</div>
''', ['d1-25', 'd9-2'])
