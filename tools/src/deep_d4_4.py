L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-4', 'Foundation', r'''
<p>Here is a puzzle. A sodium ion is tiny, smaller than a water molecule. An ethanol molecule is several times bigger. Yet ethanol slips through the membrane around your cells in moments, while sodium ions, left to themselves, leak across the same film roughly a billion times more slowly than water. That film is only about 5 nanometres thick, a ten-thousandth of the width of a hair, and it is the reason a cell can keep 30 times more potassium inside than outside, while sitting in salty water. The membrane does not block things by size. It blocks them by whether they can dissolve in oil. Understanding that, and the protein doors cells build into it, explains nerve impulses, how your gut absorbs sugar, why red cells burst in pure water, and how drugs get into cells.</p>

<h2>Core ideas</h2>

<h3>1. A self-assembling oily film</h3>
<p>The membrane is built from <b>phospholipids</b>: molecules with a water-loving (hydrophilic) head, carrying a charged phosphate group, and two oily (hydrophobic) fatty-acid tails. In water they arrange themselves into a double layer, the <b>lipid bilayer</b>, with heads facing the water on both sides and tails hidden in the middle.</p>
<p>Why does this happen on its own? It is the <b>hydrophobic effect</b>. Water molecules next to an oily tail cannot hydrogen-bond in all directions, so they are forced into ordered cages, which lowers their entropy. Packing the tails together, away from water, frees those water molecules, and the gain in entropy drives assembly. No energy input or assembly machine is needed. The same effect makes a bilayer seal itself: an open edge would expose tails to water, so the sheet closes into a sealed bag, and a small puncture closes up again.</p>
<p>Proteins sit in this film. <b>Integral</b> proteins pass through it, with an oily band of amino acids where they cross the tails; <b>peripheral</b> proteins are attached to one surface. Cholesterol adjusts stiffness, and sugar chains face outward as identity tags. The lipids and many proteins drift sideways freely, so the membrane behaves as a two-dimensional fluid. This picture is called the <b>fluid mosaic model</b>.</p>

<h3>2. What gets through, and why</h3>
<p>To cross a bare bilayer, a molecule must leave the water, dissolve in the oily core, diffuse across it and re-enter the water on the other side. So permeability depends mainly on how happily a molecule dissolves in oil.</p>
<ul>
<li>Small non-polar molecules (O₂, CO₂, N₂) and fat-soluble ones (steroid hormones, ethanol, many drugs) cross easily.</li>
<li>Water, though polar, is small and abundant, so it crosses slowly but noticeably; many cells add channels called <b>aquaporins</b> to speed it up.</li>
<li>Larger polar molecules (glucose, amino acids) cross very slowly.</li>
<li>Ions (Na⁺, K⁺, Cl⁻, Ca²⁺) essentially do not cross at all.</li>
</ul>
<p>Why are ions so excluded, even small ones? A charge in water is surrounded by water molecules whose partial charges point toward it, which stabilises it strongly. Water's relative permittivity (dielectric constant) is about 80; oil's is about 2. Moving an ion into oil strips that stabilisation. A simple electrostatic estimate (the Born energy) puts the cost at roughly 170 kJ/mol for a small ion. At body temperature $RT=2.58$ kJ/mol, so the fraction of attempts that succeed goes like $e^{-170/2.58}\approx e^{-66}\approx10^{-29}$. In measurements, ions cross pure bilayers roughly a billion times more slowly than water. This is the answer to the opening puzzle: sodium's charge, not its size, keeps it out. And it is exactly what a cell needs: because the membrane blocks ions, the cell can control them using proteins.</p>

<h3>3. Diffusion and Fick's law</h3>
<p>Molecules move randomly. If there are more on one side than the other, more of them happen to cross from the crowded side than come back, so there is a net flow from high to low concentration with no force pushing. This is <b>diffusion</b>, and its rate follows from that picture. Across a membrane of thickness $d$, the molecule's concentration just inside the oil is $K$ times its concentration in the water, where $K$ is the oil–water <b>partition coefficient</b>. The flow through the oil is proportional to the concentration difference across it, divided by the distance, times the diffusion coefficient $D$ (Fick's law). So the flux per unit area is</p>
$$J=\frac{KD}{d}\,(c_{\text{out}}-c_{\text{in}})=P\,\Delta c,$$
<p>where $P=\frac{KD}d$ is the <b>permeability</b>. This shows why oil solubility ($K$) dominates: it can vary by many factors of ten between molecules, while $D$ varies little. It also shows that diffusion only ever runs downhill, and stops when the concentrations are equal.</p>

<h3>4. Osmosis: water follows solute</h3>
<p>Put a cell in a solution. If the solutes (dissolved particles) cannot cross the membrane but water can, water moves toward the side with more solute. Why? Water is more concentrated where there is less solute, so water diffuses from its high concentration to its low, like any other molecule. This net flow of water is <b>osmosis</b>.</p>
<p>The push can be measured as <b>osmotic pressure</b>: the pressure you would have to apply to the salty side to stop the flow. For dilute solutions it follows the van 't Hoff equation, which has the same form as the ideal gas law: $\Pi=cRT$, where $c$ is the total concentration of dissolved particles. Body fluids have about 300 mmol/L of particles, so</p>
$$\Pi=300\text{ mol/m}^3\times8.314\times310\text{ K}\approx7.7\times10^5\text{ Pa}\approx7.6\text{ atmospheres}.$$
<p>That is enormous for a soft cell. A red blood cell in pure water takes in water, swells, and bursts (<b>lysis</b>), because animal cells have no wall to resist. In very salty water it loses water and shrivels. Plant and bacterial cells have a rigid wall, so the same push just makes them firm (turgor). A solution with the same particle concentration as the cell is called <b>isotonic</b>; that is why drips given in hospital are 0.9% salt, not pure water.</p>

<h3>5. Protein doors: channels and carriers</h3>
<p>Cells move ions and polar molecules across with two kinds of membrane protein. When they let things flow downhill, down the concentration gradient, no energy is needed: this is <b>facilitated diffusion</b>.</p>
<p><b>Channels</b> are pores. When open, ions stream through at up to $10^7$–$10^8$ per second per channel. They are usually <b>gated</b>: they open in response to a voltage change, a binding molecule, or stretch. They are also highly selective. The potassium channel passes K⁺ about 10 000 times more readily than Na⁺, even though Na⁺ is smaller. The trick is in its narrow <b>selectivity filter</b>, lined with oxygen atoms spaced to fit a K⁺ ion exactly. A K⁺ ion entering sheds its water shell, but the filter's oxygens replace the water just as well, so it pays no energy cost. A Na⁺ ion is too small to touch all the oxygens at once, so it would lose its water shell without a good replacement: for Na⁺ the filter is an energy hill.</p>
<p><b>Carriers</b> (transporters) work differently: they bind the molecule on one side, change shape, and release it on the other, like a revolving door. The glucose transporters (GLUT) in most of your cells work this way. Each carrier handles only hundreds to thousands of molecules per second, and because there are a fixed number of carriers, the uptake rate levels off at high concentration (it <b>saturates</b>), following the same curve as an enzyme.</p>
<!--fig-->

<h3>6. Ions feel voltage too: the Nernst equation</h3>
<p>For an uncharged molecule, "downhill" just means toward lower concentration. For an ion, there is a second push: the voltage across the membrane. Most cells are negative inside by about 70 mV. A positive ion is pulled inward by this voltage even if its concentration is higher inside.</p>
<p>Combine the two. The free energy change for moving one mole of an ion of charge $z$ from outside to inside is a concentration part plus an electrical part:</p>
$$\Delta G=RT\ln\frac{c_{\text{in}}}{c_{\text{out}}}+zFV,$$
<p>where $V$ is the voltage inside relative to outside and $F=96\,485$ C/mol (Faraday's constant, the charge on a mole of single charges). The ion is at equilibrium, with no net flow, when $\Delta G=0$. Solving for that voltage gives the <b>Nernst equation</b>:</p>
$$E=\frac{RT}{zF}\ln\frac{c_{\text{out}}}{c_{\text{in}}}.$$
<p>At 37 °C, $\frac{RT}F=26.7$ mV, and converting to base-10 logs multiplies by 2.303, so for $z=+1$, $E=61.5\log_{10}\frac{c_{\text{out}}}{c_{\text{in}}}$ mV. Each tenfold concentration ratio is worth about 61.5 mV.</p>
<p>Typical values: K⁺ is 140 mM inside and 5 mM outside, giving $E_K=61.5\log\frac{5}{140}\approx-89$ mV. Na⁺ is 12 mM inside and 145 mM outside, giving $E_{Na}\approx+67$ mV. At rest, the membrane has many open K⁺ "leak" channels and few open Na⁺ channels, so the voltage sits near $E_K$, at about −70 mV, pulled a little toward $E_{Na}$. The <b>Goldman equation</b> makes this precise by weighting each ion by its permeability. Change the permeabilities, by opening Na⁺ channels for instance, and the voltage swings toward $E_{Na}$: that is how a nerve impulse starts.</p>
<p>Surprisingly few ions are needed to set this voltage. The membrane acts as a capacitor of about 1 µF per cm². Charging it to 70 mV takes $Q=CV=7\times10^{-8}$ C/cm², or $Q/F\approx7\times10^{-13}$ mol of ions per cm². For a typical cell, that is about one in every 60 000 of its potassium ions. The voltage changes quickly, but the concentrations barely move.</p>
<!--fig-->

<h3>7. Active transport: pumping uphill</h3>
<p>Leaks and diffusion run gradients down. To build and keep them, cells must push ions uphill, which requires energy.</p>
<p><b>Primary active transport</b> uses ATP directly. The most important example is the <b>sodium–potassium pump</b> (Na⁺/K⁺-ATPase). In each cycle it binds 3 Na⁺ inside, uses one ATP to change shape and release them outside, then binds 2 K⁺ outside and carries them in. It moves more positive charge out than in, so it also contributes a little to the negative voltage directly. This pump uses about a fifth to a third of a resting body's energy, and more in the brain. Other ATP-driven pumps keep calcium very low inside cells, and some (ABC transporters) pump drugs out, one reason cancer cells resist chemotherapy.</p>
<p><b>Secondary active transport</b> spends a gradient the pump has already built. The cell is like a dam: the Na⁺/K⁺ pump stores energy in the sodium gradient, and other proteins let Na⁺ flow back in only if it brings another molecule along. In your gut, the carrier <b>SGLT1</b> brings in 2 Na⁺ with each glucose, so glucose can be pulled into the cell even when it is already more concentrated inside. This is why oral rehydration solutions for diarrhoea contain both salt and sugar: glucose and sodium enter together, and water follows by osmosis.</p>

<h3>8. Bulk transport: wrapping things in membrane</h3>
<p>Proteins, droplets and whole bacteria are far too big for any channel or carrier. Instead, the membrane itself folds around them. In <b>endocytosis</b>, a patch of membrane pinches inward to form a vesicle (a small membrane bubble) carrying outside material in. When receptors gather the target first (receptor-mediated endocytosis), this is how cells take up cholesterol-carrying LDL particles, and how many viruses and nanoparticle drugs get in. <b>Exocytosis</b> is the reverse: a vesicle fuses with the membrane and empties out, which is how cells secrete hormones and digestive enzymes and how neurons release neurotransmitters.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: equilibrium potentials</b><p>Inside a neuron, Ca²⁺ is about 0.0001 mM; outside it is 2 mM. Find its equilibrium potential at 37 °C, and say which way Ca²⁺ flows when calcium channels open in a cell at −70 mV.</p>
<p>For $z=+2$, the prefactor halves: $E=\frac{61.5}{2}\log\frac{2}{0.0001}=30.75\times\log(20\,000)=30.75\times4.30\approx+132$ mV.</p>
<p>The membrane at −70 mV is far below +132 mV. Both the concentration gradient and the voltage push Ca²⁺ inward, so calcium rushes in when channels open. Its inside level jumps tenfold or more within milliseconds, which is why cells use calcium as a fast signal: for example, to trigger neurotransmitter release or muscle contraction.</p></div>

<div class="ex"><b>Example 2: how hard can SGLT1 pull glucose in?</b><p>With Na⁺ at 145 mM outside and 12 mM inside, and the membrane at −70 mV, how much free energy does one mole of Na⁺ release by entering? What is the largest glucose concentration ratio (inside to outside) SGLT1 could sustain, using 2 Na⁺ per glucose?</p>
<p>For Na⁺ entering: $\Delta G=RT\ln\frac{12}{145}+F(-0.070)=2.58\times(-2.49)-6.75=-6.4-6.8=-13.2$ kJ/mol. Both terms are negative: Na⁺ is pushed in by concentration and by voltage.</p>
<p>Two Na⁺ release 26.4 kJ/mol. Glucose is uncharged, so moving it uphill costs $RT\ln\frac{c_{\text{in}}}{c_{\text{out}}}$. The process can continue while that is less than 26.4 kJ/mol, so the limit is $\frac{c_{\text{in}}}{c_{\text{out}}}=e^{26.4/2.58}=e^{10.2}\approx3\times10^4$. In principle the gut can absorb glucose until almost none is left in the intestine.</p></div>

<div class="ex"><b>Example 3: can one ATP pay for the pump?</b><p>Using the same conditions (K⁺ 140 mM inside, 5 mM outside), does one ATP, worth about 50 kJ/mol in the cell, provide enough energy for one cycle of the Na⁺/K⁺ pump?</p>
<p>Moving Na⁺ out is the reverse of Example 2: +13.2 kJ/mol each, so $3\times13.2=39.6$ kJ/mol. Moving K⁺ in: $\Delta G=RT\ln\frac{140}{5}+F(-0.070)=2.58\times3.33-6.75=8.6-6.8=+1.8$ kJ/mol each, so 3.7 for two. (K⁺ is close to equilibrium: the voltage nearly balances its concentration gradient.) Total about 43 kJ/mol, less than 50. One ATP is enough, with a little to spare, which is why the pump moves exactly 3 Na⁺ and 2 K⁺ rather than more.</p></div>
<!--fig-->

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking the membrane filters by size.</b> It filters mainly by oil solubility. Large fat-soluble molecules can cross; small ions cannot.</p>
<p><b>Getting osmosis backwards.</b> Water moves toward the side with <em>more</em> solute (less water). Cells in pure water swell; cells in very salty water shrink.</p>
<p><b>Using concentration alone for ions.</b> Ions respond to concentration and voltage together. K⁺ is much more concentrated inside, yet at rest it is nearly at equilibrium because the negative voltage holds it in.</p>
<p><b>Calling facilitated diffusion active.</b> Channels and carriers like GLUT only speed up downhill movement. Only pumps (using ATP) or co-transporters (spending another gradient) move things uphill.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a broken lipid bilayer seal itself rather than staying open?</li>
<li>Why does a potassium channel reject sodium, which is the smaller ion?</li>
<li>A carrier and a channel both let glucose cross downhill. Which one would show saturation, and why?</li>
<li>Why does the voltage across a membrane change quickly when only a tiny fraction of ions move?</li>
<li>If the Na⁺/K⁺ pump stopped, what would happen first: the voltage collapsing, or glucose uptake by SGLT1 slowing? Explain.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>K⁺ is 140 mM inside and 5 mM outside. What is its Nernst potential at 37 °C?</p><details><summary>Show solution</summary><p>$61.5\log\frac{5}{140}=61.5\times(-1.447)\approx-89$ mV.</p></details></div>
<div class="prob"><p>Cl⁻ is 10 mM inside and 110 mM outside. What is its equilibrium potential?</p><details><summary>Show solution</summary><p>$z=-1$, so $E=-61.5\log\frac{110}{10}=-61.5\times1.04\approx-64$ mV. Negative ions are held out by a negative inside, so a high outside level matches a negative voltage.</p></details></div>
<div class="prob"><p>Why do red blood cells burst in pure water?</p><details><summary>Show solution</summary><p>Water enters by osmosis toward the higher solute concentration inside the cell; with no cell wall to resist the pressure, they swell until the membrane ruptures (lyse).</p></details></div>
<div class="prob"><p>What is the osmotic pressure of a 0.15 mol/L NaCl solution at 37 °C?</p><details><summary>Show solution</summary><p>NaCl splits into two particles, so $c=0.30$ mol/L $=300$ mol/m³. $\Pi=300\times8.314\times310\approx7.7\times10^5$ Pa, about 7.6 atm. This is isotonic with body fluids, which is why it is used as "normal saline".</p></details></div>
<div class="prob"><p>Molecule A has a partition coefficient 1000 times larger than molecule B; their diffusion coefficients are similar. Compare their permeabilities.</p><details><summary>Show solution</summary><p>$P=\frac{KD}d$, so A is about 1000 times more permeable. Oil solubility dominates.</p></details></div>
<div class="prob"><p>Ouabain blocks the Na⁺/K⁺ pump. What happens to secondary active glucose uptake by SGLT1?</p><details><summary>Show solution</summary><p>Without the pump, Na⁺ leaks in and the Na⁺ gradient runs down, so SGLT1 loses its driving force and glucose uptake falls.</p></details></div>
<div class="prob"><p>A cell's transporter uptake of a nutrient doubles when the outside concentration goes from 0.1 to 0.2 mM, but barely changes from 20 to 40 mM. Channel or carrier? Explain.</p><details><summary>Show solution</summary><p>Carrier. A fixed number of carriers each handle a limited number of molecules per second, so at high concentration they are all busy and uptake saturates. Flow through an open channel keeps rising with the gradient.</p></details></div>
<div class="prob"><p>A neuron's membrane at rest is at −70 mV. If it suddenly became permeable only to Na⁺ (12 mM in, 145 mM out), what voltage would it head toward, and which way would Na⁺ move?</p><details><summary>Show solution</summary><p>Toward $E_{Na}=61.5\log\frac{145}{12}\approx+67$ mV. Na⁺ flows in (driven by both concentration and voltage) until the inside is positive enough to stop it. This is close to what happens at the peak of a nerve impulse.</p></details></div>
</div>
''', ['d4-3', 'd3-4'])
