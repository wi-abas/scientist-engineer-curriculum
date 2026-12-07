L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-22', 'Core', r'''
<p>To make nylon, you react molecules with an amine group at each end with molecules having an acid group at each end, and they link up into long chains, releasing water. Suppose the reaction is 98% complete: 98 out of every 100 reactive groups have found a partner. That sounds nearly finished, yet the average chain is only 50 units long and the product is a weak, crumbly wax. Push to 99.5% and the chains average 200 units and you can spin strong fibres. Why does the last 1% matter so much? And why does a stretched rubber band pull back <em>harder</em> when you warm it, the opposite of a metal spring? <b>Polymers</b> are huge molecules built from repeating units. They include plastics, rubbers, fibres, coatings and adhesives, as well as biology's own polymers: proteins, DNA and cellulose. This lesson derives the key numbers that control them: chain length, molecular weight and the origin of rubber elasticity.</p>

<h2>Core ideas</h2>

<h3>1. Two ways to build a chain</h3>
<ul><li><b>Chain-growth (addition)</b> polymerisation: monomers with a C=C double bond add one at a time to a reactive chain end (a radical, cation or anion), which passes the reactive site along. Each chain grows to full length in a fraction of a second while most monomer is still unreacted. Polyethylene, polypropylene, PVC, polystyrene and PMMA (acrylic) are made this way.</li>
<li><b>Step-growth (condensation)</b> polymerisation: monomers with two reactive groups link with each other, often releasing a small molecule such as water. Any two molecules can join: monomer to monomer, dimer to trimer, and so on. Polyesters (PET), nylons (polyamides), polyurethanes and epoxies form this way.</li></ul>
<p>Controlled or "living" polymerisations (ATRP, RAFT, ring-opening) keep every chain growing at the same rate without termination, giving precise lengths and allowing <b>block copolymers</b>, where one chain contains a long stretch of one monomer followed by a stretch of another.</p>

<h3>2. Why step growth needs near-perfect conversion</h3>
<p>Start with $N_0$ monomer molecules in a step-growth reaction (with equal numbers of the two reactive groups). Every time a bond forms, two molecules become one, so the number of molecules drops by exactly one. Let $p$ be the <b>conversion</b>, the fraction of reactive groups that have reacted. Each bond uses up two groups, one of each kind, so after conversion $p$ the number of bonds formed is $pN_0$ and the number of molecules left is $N=N_0-pN_0=N_0(1-p)$. The average number of monomer units per molecule is therefore</p>
$$\bar X_n=\frac{N_0}{N}=\frac{1}{1-p}.$$
<p>This is the <b>Carothers equation</b>. At 50% conversion, chains average 2 units; at 90%, 10; at 98%, 50; at 99%, 100; at 99.5%, 200; at 99.9%, 1000. Each step closer to 100% doubles or tenfolds the length, because the last reactions are the ones joining large pieces together. That answers the opening puzzle. It also explains why step-growth monomers must be extremely pure and exactly balanced: a 1% excess of one kind of group caps the chains at about 200 units no matter how long you wait, because the excess ends cannot find partners.</p>

<h3>3. Molecular weight is a distribution</h3>
<p>No sample has a single chain length; it has a spread. Two averages describe it. The <b>number-average</b> $M_n=\frac{\sum n_iM_i}{\sum n_i}$ is the ordinary mean over chains. The <b>weight-average</b> $M_w=\frac{\sum n_iM_i^2}{\sum n_iM_i}$ weights each chain by its mass, so long chains count more. Their ratio, the <b>dispersity</b> $Đ=\frac{M_w}{M_n}$, is 1 only if all chains are identical. Take a sample with equal numbers of 10 kDa and 30 kDa chains: $M_n=20$ kDa, and $M_w=\frac{10^2+30^2}{10+30}=25$ kDa, so $Đ=1.25$. Ideal step growth gives $Đ\approx2$ at high conversion; living polymerisations reach about 1.05. Size-exclusion chromatography measures the distribution. Longer chains tangle with each other more (entanglement), which makes melts more viscous and solids tougher.</p>

<h3>4. Architecture and stereochemistry</h3>
<p>Chains may be linear, branched or crosslinked into networks (thermosets such as epoxy, rubbers and hydrogels). Copolymers can be random, alternating, block or grafted. Stereochemistry along the chain, the <b>tacticity</b>, decides whether chains can pack into crystals. In isotactic polypropylene every methyl group sits on the same side, the chains pack regularly, and the result is a strong, semicrystalline plastic. In atactic polypropylene the methyls point randomly, the chains cannot pack, and the result is a soft, sticky goo. Same atoms, same connectivity, opposite properties.</p>

<h3>5. Glassy, rubbery and crystalline</h3>
<p>In amorphous regions, chains are tangled at random. Below the <b>glass transition temperature</b> $T_g$ they lack the thermal energy to slide past each other and the polymer is hard and glassy; above $T_g$ segments wriggle freely and it becomes rubbery or, without crosslinks, flows. Polystyrene's $T_g$ is about 100 °C (a rigid cup); natural rubber's is about −70 °C (soft at room temperature). Semicrystalline polymers also have a melting point $T_m$ for their ordered regions. <b>Thermoplastics</b> soften on heating and can be remoulded and recycled; <b>thermosets</b> are permanently crosslinked and char rather than melt.</p>

<h3>6. Rubber elasticity is entropy</h3>
<p>A flexible chain behaves like a random walk: $N$ segments of length $b$, each pointing in a random direction. The average end-to-end distance of a random walk grows as $b\sqrt N$, not $bN$. A chain of 10,000 segments of 0.5 nm has a fully stretched length of 5 µm but typically spans only $0.5\sqrt{10{,}000}=50$ nm: a loose coil. There are enormously many coiled shapes and only one fully straight one. Stretching the rubber pulls coils toward straighter shapes, reducing the number of available arrangements and so the entropy. The restoring force comes mostly from the chains' tendency to return to the far more numerous coiled states, not from stretching bonds. Since the entropic force is proportional to $T$, a stretched rubber band pulls harder when warmed (the opposite of most solids) and warms up when stretched quickly. Crosslinks (vulcanisation with sulfur) stop the chains from sliding apart permanently, so the band snaps back.</p>

<h3>7. Polymers in medicine and sustainability</h3>
<p>Proteins and nucleic acids are sequence-defined polymers whose order of units encodes function. Synthetic biomedical polymers include PLGA (biodegradable sutures and drug-release particles, broken down by hydrolysis of their ester bonds), PEG (attached to drugs to extend their time in the blood, "PEGylation", and part of the lipid nanoparticles in mRNA vaccines), hydrogels (contact lenses, tissue scaffolds) and silicones. Most plastics come from petroleum and persist for centuries; approaches include mechanical and chemical recycling, bio-based and biodegradable polymers (PLA, PHA), polymers designed to depolymerise on demand, and engineered enzymes that break down PET.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: what conversion for a useful nylon?</b><p>Nylon-6,6 needs $\bar X_n\approx200$ (each repeat unit here counts one diamine or one diacid) for good fibres. What conversion is required?</p>
<p>$\frac{1}{1-p}=200$, so $1-p=0.005$ and $p=99.5\%$. Industrially this is achieved by first making a 1:1 salt of the diamine and diacid, which guarantees exact balance, then driving off water to push conversion up.</p></div>

<div class="ex"><b>Example 2: averages for a three-component blend</b><p>A sample contains 100 chains of 10 kDa, 50 of 50 kDa and 10 of 200 kDa. Find $M_n$, $M_w$ and $Đ$.</p>
<p>$\sum n_iM_i=1000+2500+2000=5500$; $\sum n_i=160$; $M_n=34.4$ kDa. $\sum n_iM_i^2=10{,}000+125{,}000+400{,}000=535{,}000$; $M_w=\frac{535{,}000}{5500}=97.3$ kDa. $Đ=2.8$: a few long chains dominate the weight average.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking 98% conversion means nearly finished.</b> In step growth it gives only 50-unit chains.</p>
<p><b>Confusing $M_n$ and $M_w$.</b> $M_w\ge M_n$ always; they are equal only for identical chains.</p>
<p><b>Thinking rubber elasticity comes from stretching bonds.</b> It is mainly entropic, from uncoiling chains.</p>
<p><b>Confusing $T_g$ with melting.</b> Amorphous polymers have no sharp melting point; $T_g$ is where segment motion starts.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Derive the Carothers equation by counting molecules as bonds form.</li>
<li>Why does a stoichiometric imbalance limit chain length in step growth?</li>
<li>Why is $M_w$ always at least $M_n$?</li>
<li>Explain why a stretched rubber band pulls harder when heated.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Is nylon-6,6 made by chain or step growth? What is released?</p><details><summary>Show solution</summary><p>Step growth (condensation) from a diamine and a diacid; water is released.</p></details></div>
<div class="prob"><p>A step-growth reaction reaches 98% conversion. What is the average degree of polymerisation?</p><details><summary>Show solution</summary><p>$1/(1-0.98)=50$.</p></details></div>
<div class="prob"><p>Why does a rubber band feel brittle after dipping in liquid nitrogen?</p><details><summary>Show solution</summary><p>It is cooled below its $T_g$, so chain segments cannot move and it becomes glassy.</p></details></div>
<div class="prob"><p>Samples: 50% of chains at 10 kDa and 50% at 30 kDa (by number). Compute $M_n$, $M_w$ and Đ.</p><details><summary>Show solution</summary><p>$M_n=20$ kDa. $M_w=\frac{0.5(10^2)+0.5(30^2)}{20}=25$ kDa. Đ = 1.25.</p></details></div>
<div class="prob"><p>What conversion gives an average chain of 1000 units in step growth?</p><details><summary>Show solution</summary><p>$1-p=0.001$: 99.9%.</p></details></div>
<div class="prob"><p>A chain has 2500 segments of 0.6 nm. Estimate its typical end-to-end distance and its contour length.</p><details><summary>Show solution</summary><p>$0.6\sqrt{2500}=30$ nm; contour $2500\times0.6=1500$ nm. The coil is 50 times shorter than the stretched chain.</p></details></div>
<div class="prob"><p>Why is atactic polystyrene transparent while isotactic polypropylene is cloudy?</p><details><summary>Show solution</summary><p>Atactic chains cannot crystallise, so the material is uniformly amorphous and does not scatter light. Isotactic polypropylene forms crystalline regions with a different refractive index from the amorphous ones, so the boundaries scatter light.</p></details></div>
<div class="prob"><p>In chain-growth polymerisation, is high molecular weight reached early or only near full conversion? Contrast with step growth.</p><details><summary>Show solution</summary><p>Early: each chain grows to full length quickly while unreacted monomer remains. In step growth, long chains appear only near complete conversion.</p></details></div>
</div>
''', ['d3-15', 'd3-4'])
