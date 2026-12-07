L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-18', 'Core', r'''
<p>Without a catalyst, the phosphate groups on some biological molecules would fall off by themselves on a timescale of about a trillion years. With the right enzyme, it takes a few milliseconds. That is a speed-up of more than $10^{20}$. Carbonic anhydrase, which converts CO₂ in your blood, handles about a million molecules per second per enzyme, and is limited only by how fast CO₂ can bump into it. How can a protein do this? And how do we measure what an enzyme does, so that we can predict how a drug that blocks it will act inside the body? This lesson builds the answers from the shape of the transition state to the equations used every day in drug discovery.</p>

<h2>Core ideas</h2>

<h3>1. Binding the transition state</h3>
<p>To react, a molecule must pass through a <b>transition state</b>: a strained, high-energy arrangement at the top of the energy hill, partway between reactant and product. The rate depends on the height of that hill, the activation energy, as $e^{-E_a/RT}$. An enzyme speeds the reaction by lowering the hill. The key insight, due to Linus Pauling, is that an enzyme's active site is shaped to bind the transition state more tightly than the starting substrate. Whatever binding energy it gains specifically at the transition state comes straight off the height of the hill.</p>
<p>That explains several facts. If the active site bound the substrate most tightly, the substrate would sink into a deep energy well and react <em>more slowly</em>. Molecules that mimic the transition state, called <b>transition-state analogues</b>, bind enzymes extraordinarily tightly, which makes them a good starting point for drugs; several HIV protease inhibitors were designed this way. And because the enzyme lowers the hill for both directions, it never changes the equilibrium, only how fast it is reached.</p>

<h3>2. The catalytic toolkit</h3>
<p>Enzymes combine a few tricks, all made possible by placing chemical groups precisely in 3D.</p>
<ul>
<li><b>Proximity and orientation</b>: holding reacting groups next to each other at the right angle, which in solution would happen only rarely.</li>
<li><b>Acid–base catalysis</b>: side chains such as histidine, aspartate and glutamate donate or accept protons at just the right moment.</li>
<li><b>Covalent catalysis</b>: a side chain briefly bonds to the substrate, splitting a hard reaction into two easier steps. In <b>serine proteases</b> (such as the digestive enzyme chymotrypsin), a "catalytic triad" of aspartate, histidine and serine makes the serine unusually reactive, so it attacks the peptide bond.</li>
<li><b>Metal ions</b>: zinc, magnesium or iron hold substrates and stabilise developing charges.</li>
<li><b>Electrostatic stabilisation</b>: charged groups placed to stabilise the charges that develop in the transition state.</li>
</ul>

<h3>3. Measuring an enzyme: initial rates</h3>
<p>To characterise an enzyme, you mix it with substrate at several concentrations and measure the <b>initial rate</b> $v_0$: how fast product appears in the first moments, before substrate is used up and before product starts to interfere. Plotting $v_0$ against substrate concentration [S] gives a curve that rises steeply at first and then levels off.</p>
<p>The simplest mechanism, $\text{E}+\text{S}\rightleftharpoons\text{ES}\to\text{E}+\text{P}$, explains this shape. Assuming the complex ES quickly reaches a steady level (made as fast as it is used), one derives the <b>Michaelis–Menten equation</b> (derived step by step in the biochemistry lesson):</p>
$$v_0=\frac{V_{max}[\text{S}]}{K_m+[\text{S}]},\qquad V_{max}=k_{cat}[\text{E}]_T.$$
<ul>
<li>$V_{max}$ is the rate when every enzyme is busy.</li>
<li>$k_{cat}$, the <b>turnover number</b>, is how many substrate molecules one enzyme converts per second when saturated: about $10^6$ s⁻¹ for carbonic anhydrase, under 1 s⁻¹ for some.</li>
<li>$K_m$ is the substrate concentration at which the rate is half of $V_{max}$. It is often roughly a measure of how tightly substrate binds (lower $K_m$, tighter), though strictly it also includes the rate of the chemical step.</li>
</ul>

<h3>4. Catalytic efficiency and the speed limit</h3>
<p>Inside cells, substrate concentrations are often below $K_m$. Then $[\text{S}]\ll K_m$ and the equation becomes</p>
$$v_0\approx\frac{k_{cat}}{K_m}[\text{E}][\text{S}].$$
<p>This is a simple second-order reaction between enzyme and substrate, with rate constant $\frac{k_{cat}}{K_m}$. That ratio, the <b>catalytic efficiency</b>, says how effectively an enzyme captures and converts substrate when substrate is scarce. Can it be infinitely large? No: an enzyme cannot convert substrate faster than substrate molecules arrive at it by diffusion. Diffusion of small molecules in water limits encounters to about $10^8$–$10^9$ per molar per second. Some enzymes, such as carbonic anhydrase and triose phosphate isomerase, operate at this ceiling. They are sometimes called "perfect" enzymes: any further improvement in chemistry would make no difference.</p>

<h3>5. Fitting the data</h3>
<p>Historically, people turned the curve into a straight line by taking reciprocals: $\frac1{v_0}=\frac{K_m}{V_{max}}\cdot\frac1{[\text{S}]}+\frac1{V_{max}}$, the <b>Lineweaver–Burk plot</b>. It is handy for seeing at a glance how an inhibitor acts, but poor for estimating values, because taking reciprocals hugely magnifies the errors in the slowest, least precise measurements. Today $V_{max}$ and $K_m$ are fitted directly to the curve by nonlinear regression.</p>

<h3>6. Inhibitors: three ways to block</h3>
<div class="viz" data-viz="michaelis"></div>
<p>An inhibitor's effect on the curve tells you where it binds.</p>
<ul>
<li><b>Competitive</b> inhibitors bind the free enzyme's active site, competing with substrate. Enough substrate wins the competition, so $V_{max}$ is unchanged, but more substrate is needed to reach any given rate: the apparent $K_m$ becomes $K_m(1+\frac{[\text{I}]}{K_i})$, where $K_i$ is the inhibitor's dissociation constant. Statins compete with the natural substrate of a key enzyme in cholesterol synthesis.</li>
<li><b>Non-competitive</b> inhibitors bind a different site, whether or not substrate is bound, and disable the enzyme. The effect is like having less enzyme: $V_{max}$ falls by the factor $(1+\frac{[\text{I}]}{K_i})$ while $K_m$ is unchanged.</li>
<li><b>Uncompetitive</b> inhibitors bind only the enzyme–substrate complex, trapping it. Both $V_{max}$ and apparent $K_m$ fall by the same factor. These inhibitors become <em>more</em> effective as substrate builds up.</li>
<li><b>Irreversible</b> inhibitors form a permanent covalent bond. Aspirin permanently attaches an acetyl group to the enzyme that makes inflammatory signalling molecules; penicillin permanently blocks the enzymes that build bacterial cell walls. Their effect lasts until the cell makes new enzyme.</li>
</ul>

<h3>7. IC₅₀ versus K<sub>i</sub>: why the assay matters</h3>
<p>In drug discovery, potency is often reported as the <b>IC₅₀</b>, the inhibitor concentration that halves the rate. But for a competitive inhibitor, the IC₅₀ depends on how much substrate is in the assay. Find it by setting the inhibited rate to half the uninhibited one:</p>
$$\frac{V_{max}[\text{S}]}{K_m(1+[\text{I}]/K_i)+[\text{S}]}=\frac12\cdot\frac{V_{max}[\text{S}]}{K_m+[\text{S}]}.$$
<p>Cross-multiplying gives $K_m(1+\frac{[\text{I}]}{K_i})+[\text{S}]=2(K_m+[\text{S}])$, so $\frac{K_m[\text{I}]}{K_i}=K_m+[\text{S}]$, and</p>
$$\text{IC}_{50}=K_i\left(1+\frac{[\text{S}]}{K_m}\right).$$
<p>This is the <b>Cheng–Prusoff equation</b>. $K_i$ is a property of the molecule; IC₅₀ is a property of the molecule <em>and</em> the experiment. Two labs testing the same drug at different substrate levels will report different IC₅₀ values. It also warns that a drug may look potent in a test tube with little substrate, but much weaker in a cell where the substrate (ATP for kinase inhibitors, at millimolar levels) is abundant.</p>

<h3>8. Regulation</h3>
<p>Cells regulate enzymes by <b>allostery</b> (effectors binding at other sites; such enzymes often have several subunits and give S-shaped rather than hyperbolic curves, making them switch-like), <b>feedback inhibition</b> (the final product of a pathway inhibits its first enzyme), <b>phosphorylation</b>, and <b>zymogens</b>: inactive precursors switched on by cutting. Digestive proteases are made as zymogens so they do not digest the pancreas that makes them, and the blood-clotting cascade is a chain of zymogens activating each other, amplifying a small trigger into a rapid clot.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: reading the curve</b><p>An enzyme has $V_{max}=100$ µM/min and $K_m=5$ µM. Find the rate at 5, 15 and 45 µM substrate.</p>
<p>At 5 µM: $\frac{100\times5}{10}=50$. At 15: $\frac{1500}{20}=75$. At 45: $\frac{4500}{50}=90$. Each step triples the substrate but adds less: from half speed to three-quarters to nine-tenths. Generally, at $[\text{S}]=nK_m$, the rate is $\frac{n}{n+1}$ of $V_{max}$.</p></div>

<div class="ex"><b>Example 2: from k<sub>cat</sub> to efficiency</b><p>An enzyme at 10 nM has $k_{cat}=200$ s⁻¹ and $K_m=20$ µM. Find $V_{max}$ and $\frac{k_{cat}}{K_m}$. Is it near the diffusion limit?</p>
<p>$V_{max}=200\times10\text{ nM}=2000$ nM/s $=2$ µM/s. Efficiency $\frac{200}{20\times10^{-6}}=10^7$ M⁻¹s⁻¹. That is 10 to 100 times below the diffusion limit: good, but not "perfect".</p></div>

<div class="ex"><b>Example 3: a kinase inhibitor in the cell</b><p>A competitive inhibitor of a kinase has $K_i=10$ nM. The kinase's $K_m$ for ATP is 10 µM. What IC₅₀ would you measure in an assay at 10 µM ATP, and what would it be effectively inside a cell with 2 mM ATP?</p>
<p>Assay: $10(1+\frac{10}{10})=20$ nM. Cell: $10(1+\frac{2000}{10})=2010$ nM, about 2 µM, a hundred times weaker. This is a routine headache in drug discovery, and why kinase inhibitors are tested at cellular ATP levels before being trusted.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking enzymes bind the substrate as tightly as possible.</b> They bind the transition state most tightly; binding the substrate too tightly would slow the reaction.</p>
<p><b>Treating IC₅₀ as a fixed property of a drug.</b> For competitive inhibitors it depends on substrate concentration; $K_i$ is the intrinsic value.</p>
<p><b>Fitting $K_m$ and $V_{max}$ from a Lineweaver–Burk line.</b> It distorts errors; fit the curve directly.</p>
<p><b>Measuring rates after substrate is depleted.</b> Michaelis–Menten applies to initial rates.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does an enzyme that binds its transition state tightly speed up the reaction?</li>
<li>What does $\frac{k_{cat}}{K_m}$ measure, and why can it not exceed about $10^9$ M⁻¹s⁻¹?</li>
<li>Why does a competitive inhibitor leave $V_{max}$ unchanged?</li>
<li>Why might a drug that looks potent in an assay be weak inside cells?</li>
<li>Why are digestive proteases made as inactive precursors?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>$V_{max}=100$ µM/min, $K_m=5$ µM. What is the rate at 5, 15 and 45 µM?</p><details><summary>Show solution</summary><p>50, 75 and 90 µM/min.</p></details></div>
<div class="prob"><p>A competitive inhibitor is present at $[\text{I}]=K_i$. What substrate concentration gives half of $V_{max}$?</p><details><summary>Show solution</summary><p>The apparent $K_m$ doubles, so $[\text{S}]=2K_m$.</p></details></div>
<div class="prob"><p>$k_{cat}=200$ s⁻¹ and $[\text{E}]=10$ nM. What is $V_{max}$?</p><details><summary>Show solution</summary><p>$200\times10$ nM/s $=2$ µM/s.</p></details></div>
<div class="prob"><p>A competitive inhibitor has $K_i=10$ nM. In an assay with $[\text{S}]=K_m$, what IC₅₀ will you measure?</p><details><summary>Show solution</summary><p>$10(1+1)=20$ nM.</p></details></div>
<div class="prob"><p>At what substrate concentration (as a multiple of $K_m$) does an enzyme reach 90% of $V_{max}$?</p><details><summary>Show solution</summary><p>$\frac{n}{n+1}=0.9\Rightarrow n=9$: $[\text{S}]=9K_m$.</p></details></div>
<div class="prob"><p>A non-competitive inhibitor at $[\text{I}]=3K_i$. What happens to $V_{max}$ and $K_m$?</p><details><summary>Show solution</summary><p>$V_{max}$ falls to a quarter; $K_m$ is unchanged.</p></details></div>
<div class="prob"><p>An enzyme has $k_{cat}=10^4$ s⁻¹ and $K_m=10$ µM. Is it close to the diffusion limit?</p><details><summary>Show solution</summary><p>$\frac{10^4}{10^{-5}}=10^9$ M⁻¹s⁻¹: yes, at the diffusion limit.</p></details></div>
<div class="prob"><p>Why does the effect of aspirin on platelets last for days, even though the drug leaves the blood within hours?</p><details><summary>Show solution</summary><p>It inhibits its target enzyme irreversibly. Platelets have no nucleus and cannot make new enzyme, so they stay inhibited for their remaining lifespan (about a week to ten days).</p></details></div>
</div>
''', ['d4-17', 'd3-9'])
