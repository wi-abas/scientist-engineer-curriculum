L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-5', 'Foundation', r'''
<p>A recipe for water says: two hydrogen atoms for every oxygen atom. But you cannot count atoms in a lab; you can only weigh things. If you burn 10 g of hydrogen in 64 g of oxygen, how much water do you get, and is anything left over? A gram of hydrogen contains about sixteen times as many atoms as a gram of oxygen, because each hydrogen atom is so much lighter, so "equal grams" are nothing like "equal numbers". <b>Stoichiometry</b> is the bridge: a way to turn grams into counts of particles and back. The key is a counting unit called the mole, chosen so that the bridge is a single division.</p>

<h2>Core ideas</h2>

<h3>1. The mole: a chemist's dozen</h3>
<p>A dozen is 12 of anything. A <b>mole</b> is $6.022\times10^{23}$ of anything, a number called <b>Avogadro's number</b>, $N_A$. Why such an odd number? It was chosen to make the atomic mass scale and the gram scale line up. A carbon-12 atom is defined to have mass exactly 12 Da, and the mole is the number of carbon-12 atoms in exactly 12 g. So an atom of mass $x$ Da has a <b>molar mass</b> of $x$ g/mol. Water molecules have mass 18.02 Da (2 × 1.008 + 16.00), so a mole of water weighs 18.02 g: about a tablespoon.</p>
<p>Two conversions follow, where $n$ is moles, $m$ mass, $M$ molar mass and $N$ number of particles:</p>
$$n=\frac{m}{M},\qquad N=nN_A.$$
<p>The size of $N_A$ tells you how small atoms are: that tablespoon of water contains $6\times10^{23}$ molecules, more than the number of grains of sand on all Earth's beaches.</p>

<h3>2. Balanced equations count particles</h3>
<p>Atoms are neither created nor destroyed in a chemical reaction; they are only rearranged. So a chemical equation must have the same number of each kind of atom on both sides. We balance it by changing the <b>coefficients</b> (how many molecules of each), never the <b>subscripts</b> (which would change what the molecules are).</p>
<p>A good order is: balance elements that appear in only one compound on each side first, and leave free elements (like O₂) for last, because changing their coefficient affects nothing else. For burning glucose:</p>
<ul>
<li>C₆H₁₂O₆ + O₂ → CO₂ + H₂O.</li>
<li>Six carbons on the left, so 6 CO₂. Twelve hydrogens, so 6 H₂O.</li>
<li>Oxygen on the right: 6 × 2 + 6 × 1 = 18. On the left glucose provides 6, so O₂ must provide 12: 6 O₂.</li>
</ul>
$$\text{C}_6\text{H}_{12}\text{O}_6+6\,\text{O}_2\to6\,\text{CO}_2+6\,\text{H}_2\text{O}$$
<p>Because coefficients count molecules, they also count moles (multiply every count by $N_A$). The equation reads: 1 mol of glucose reacts with 6 mol of oxygen to give 6 mol each of CO₂ and water. Those <b>mole ratios</b> are the heart of every calculation.</p>

<h3>3. The road map: always go through moles</h3>
<p>The figure shows the route for any "how much B from this much A" question: divide grams of A by its molar mass to get moles; multiply by the ratio of coefficients to get moles of B; multiply by B's molar mass to get grams. Mass is not conserved species by species (6 g of something does not give 6 g of something else), but atoms are, and moles count atoms.</p>

<h3>4. Limiting reagent: which one runs out</h3>
<p>Real reactions rarely use reactants in exactly the right ratio. Think of sandwiches needing 2 slices of bread and 1 slice of cheese each: with 10 slices of bread and 8 of cheese you make 5 sandwiches, and 3 cheese slices are left over. The bread is the <b>limiting reagent</b>. To find it in chemistry, compute how much product each reactant could make if it were used up completely. The smaller answer is what you actually get, and that reactant is limiting.</p>

<h3>5. Yield</h3>
<p>The amount predicted from the limiting reagent is the <b>theoretical yield</b>. What you actually collect is usually less: side reactions, incomplete conversion, losses during purification. <b>Percent yield</b> = actual ÷ theoretical × 100%. In a multi-step synthesis the yields multiply: five steps at 80% each give $0.8^5=33\%$ overall, and twenty steps at 90% give only 12%. That is why chemists making drugs work hard to shorten routes.</p>

<h3>6. Working backwards: formulas from composition</h3>
<p>Analysis of an unknown compound gives the percentage by mass of each element. To turn that into a formula, imagine 100 g of the compound, so percentages become grams. Convert each to moles, then divide by the smallest number of moles to get the ratio. That ratio is the <b>empirical formula</b> (simplest whole-number ratio). The true <b>molecular formula</b> is a whole-number multiple of it, found by comparing with the molar mass, which is measured separately (for example by mass spectrometry).</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the opening puzzle</b><p>10.0 g of H₂ reacts with 64.0 g of O₂. How much water forms?</p>
<p>Equation: $2\text{H}_2+\text{O}_2\to2\text{H}_2\text{O}$. Moles of H₂: $\frac{10.0}{2.016}=4.96$ mol, enough for 4.96 mol of water. Moles of O₂: $\frac{64.0}{32.00}=2.00$ mol; each O₂ makes 2 H₂O, so enough for 4.00 mol. Oxygen is limiting. Water: $4.00\times18.02=72.1$ g. Hydrogen used: 4.00 mol = 8.06 g, so 1.9 g is left over. Check: mass in 74.0 g = 72.1 g water + 1.9 g leftover H₂.</p></div>

<div class="ex"><b>Example 2: finding a formula</b><p>A compound is 40.0% C, 6.7% H and 53.3% O by mass, with molar mass 180 g/mol. Find its formula.</p>
<p>Per 100 g: C $\frac{40.0}{12.01}=3.33$ mol; H $\frac{6.7}{1.008}=6.65$ mol; O $\frac{53.3}{16.00}=3.33$ mol. Divide by 3.33: 1 : 2 : 1, so the empirical formula is CH₂O (30 g/mol). $\frac{180}{30}=6$, so the molecular formula is C₆H₁₂O₆, glucose.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Using mass ratios as if they were mole ratios.</b> Coefficients relate moles; always convert grams to moles first.</p>
<p><b>Changing subscripts to balance an equation.</b> H₂O₂ is hydrogen peroxide, not water.</p>
<p><b>Finding the limiting reagent by comparing grams.</b> Compare how much product each could make.</p>
<p><b>Rounding ratios too early in formula problems.</b> 1.5 : 1 means multiply by 2 (3 : 2), not round to 2 : 1.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the molar mass in g/mol numerically equal to the molecular mass in Da?</li>
<li>Why must you change coefficients and not subscripts to balance an equation?</li>
<li>Why is mass conserved overall in a reaction, but grams of reactant A do not equal grams of product B?</li>
<li>How do you decide which reactant is limiting?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>How many molecules are in 1.00 g of caffeine (C₈H₁₀N₄O₂, 194.2 g/mol)?</p><details><summary>Show solution</summary><p>$\frac{1}{194.2}\times6.022\times10^{23}=3.10\times10^{21}$.</p></details></div>
<div class="prob"><p>Balance: Fe + O₂ → Fe₂O₃.</p><details><summary>Show solution</summary><p>4Fe + 3O₂ → 2Fe₂O₃.</p></details></div>
<div class="prob"><p>A compound is 40.0% C, 6.7% H, 53.3% O, molar mass 180 g/mol. Formula?</p><details><summary>Show solution</summary><p>Moles per 100 g: C 3.33, H 6.65, O 3.33 → CH₂O (30 g/mol). × 6: C₆H₁₂O₆.</p></details></div>
<div class="prob"><p>Burning 1.00 kg of octane (C₈H₁₈) produces how much CO₂?</p><details><summary>Show solution</summary><p>2C₈H₁₈ + 25O₂ → 16CO₂ + 18H₂O. 8.75 mol octane → 70.0 mol CO₂ × 44.01 = 3.08 kg. The CO₂ outweighs the fuel because each carbon picks up two oxygens from the air.</p></details></div>
<div class="prob"><p>Balance: C₃H₈ + O₂ → CO₂ + H₂O.</p><details><summary>Show solution</summary><p>3 carbons: 3CO₂. 8 hydrogens: 4H₂O. Oxygen on the right: 6 + 4 = 10, so 5O₂. C₃H₈ + 5O₂ → 3CO₂ + 4H₂O.</p></details></div>
<div class="prob"><p>5.00 g of aluminium reacts with 10.0 g of Cl₂: 2Al + 3Cl₂ → 2AlCl₃. Which is limiting, and what mass of AlCl₃ (133.3 g/mol) forms?</p><details><summary>Show solution</summary><p>Al: 0.185 mol → 0.185 mol AlCl₃. Cl₂: 0.141 mol → $0.141\times\frac23=0.0940$ mol AlCl₃. Chlorine limits: $0.0940\times133.3=12.5$ g.</p></details></div>
<div class="prob"><p>A reaction should give 12.5 g but you isolate 10.1 g. Percent yield? If this is step 1 of 4, each with the same yield, what is the overall yield?</p><details><summary>Show solution</summary><p>$\frac{10.1}{12.5}=80.8\%$. Overall $0.808^4=42.6\%$.</p></details></div>
<div class="prob"><p>A hydrocarbon is 85.6% C and 14.4% H, molar mass 56 g/mol. Find its formula.</p><details><summary>Show solution</summary><p>C 7.13 mol, H 14.3 mol: ratio 1 : 2, CH₂ (14 g/mol). $56/14=4$: C₄H₈ (a butene or cyclobutane).</p></details></div>
</div>
''', ['d3-1', 'd1-1'])
