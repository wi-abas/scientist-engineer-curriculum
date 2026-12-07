L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-7', 'Foundation', r'''
<p>Your blood has a pH between 7.35 and 7.45. Drop below 7.0 or rise above 7.8 and you will probably die, because enzymes and other proteins lose their shape when the charges on their amino acids change. Yet every minute your cells pour acid into the blood: carbon dioxide from respiration forms carbonic acid, and exercising muscles release lactic acid. How does the pH stay inside a window a tenth of a unit wide? The answer is a <b>buffer</b>: a mixture that soaks up added acid or base. To see why buffers work, and to predict the charge on any drug or protein at a given pH, we need to build up acids, bases, the pH scale and one equation, Henderson–Hasselbalch, from scratch.</p>

<h2>Core ideas</h2>

<h3>1. Acids donate protons, bases accept them</h3>
<p>A hydrogen atom that has lost its electron is just a proton, H⁺. In the <b>Brønsted–Lowry</b> picture, an <b>acid</b> is a molecule that gives away a proton and a <b>base</b> is one that takes a proton. In water, a free proton never floats alone; it attaches to a water molecule to make H₃O⁺ (hydronium), but writing H⁺ is a convenient shorthand.</p>
<p>When an acid HA gives up its proton, what is left, A⁻, can take a proton back, so it is a base: the <b>conjugate base</b> of HA. Acid and conjugate base differ by one proton:</p>
$$\text{HA}\rightleftharpoons\text{H}^++\text{A}^-.$$
<p>Acetic acid (vinegar), CH₃COOH, has conjugate base acetate, CH₃COO⁻. Ammonia, NH₃, is a base; its conjugate acid is ammonium, NH₄⁺. A broader definition, the <b>Lewis</b> picture, calls any electron-pair acceptor an acid and any electron-pair donor a base; it covers metal ions such as Fe³⁺ binding to lone pairs, but for this lesson protons are enough.</p>

<h3>2. Water itself is slightly acidic and slightly basic</h3>
<p>Even pure water contains a few ions, because water molecules occasionally pass a proton to each other: $\text{H}_2\text{O}+\text{H}_2\text{O}\rightleftharpoons\text{H}_3\text{O}^++\text{OH}^-$. At 25 °C the product of the two concentrations is fixed:</p>
$$[\text{H}^+][\text{OH}^-]=K_w=1.0\times10^{-14}.$$
<p>(Square brackets mean concentration in mol/L.) In pure water the two are equal, so each is $10^{-7}$ M. Adding acid raises $[\text{H}^+]$, and $[\text{OH}^-]$ must fall to keep the product constant.</p>

<h3>3. The pH scale: logarithms tame a huge range</h3>
<p>Hydrogen-ion concentrations range from about 1 M in strong acid to $10^{-14}$ M in strong base. To make such numbers manageable, we use the negative base-10 logarithm:</p>
$$\text{pH}=-\log_{10}[\text{H}^+].$$
<p>$[\text{H}^+]=10^{-7}$ gives pH 7 (neutral); $10^{-2}$ gives pH 2 (acidic); $10^{-12}$ gives pH 12 (basic). The minus sign makes the numbers positive, at the cost of making more acid mean a <em>lower</em> pH. Because it is a log scale, each unit is a factor of 10: stomach acid at pH 1.5 has about a million times the H⁺ concentration of blood at 7.4. Taking logs of $K_w$ gives a handy identity: $\text{pH}+\text{pOH}=14$, where $\text{pOH}=-\log[\text{OH}^-]$.</p>

<h3>4. Strong and weak acids</h3>
<p>A <b>strong acid</b> such as HCl gives up essentially all its protons in water. So 0.01 M HCl gives $[\text{H}^+]=0.01$ M, pH 2. A <b>weak acid</b> gives up only a small fraction; most molecules stay as HA, in an equilibrium. How far the equilibrium lies is measured by the <b>acid dissociation constant</b>:</p>
$$K_a=\frac{[\text{H}^+][\text{A}^-]}{[\text{HA}]},\qquad\text{p}K_a=-\log_{10}K_a.$$
<p>A larger $K_a$ (smaller pKa) means a stronger acid. Acetic acid has pKa 4.76; an amino acid's carboxyl group about 2; phenol 10. Weak versus strong is about the fraction that releases its proton, not about concentration: dilute HCl is still a strong acid.</p>
<p><b>The pH of a weak acid.</b> Start with concentration $C$ of HA. Let $x$ dissociate, giving $x$ of H⁺ and $x$ of A⁻ and leaving $C-x$ of HA. Then $K_a=\frac{x^2}{C-x}$. If the acid is weak, $x$ is much smaller than $C$, so $C-x\approx C$, and</p>
$$x=[\text{H}^+]\approx\sqrt{K_aC}.$$
<p>For 0.10 M acetic acid: $\sqrt{1.74\times10^{-5}\times0.10}=1.32\times10^{-3}$ M, pH 2.88. Only 1.3% of the molecules have dissociated, which justifies the approximation.</p>

<h3>5. Henderson–Hasselbalch: pH and the ratio of the two forms</h3>
<p>Take the $K_a$ expression and solve it for $[\text{H}^+]$:</p>
$$[\text{H}^+]=K_a\frac{[\text{HA}]}{[\text{A}^-]}.$$
<p>Take $-\log$ of both sides. The log of a product is a sum of logs, and $-\log$ of a fraction flips it over:</p>
$$\text{pH}=\text{p}K_a+\log_{10}\frac{[\text{A}^-]}{[\text{HA}]}.$$
<p>This is the <b>Henderson–Hasselbalch equation</b>, and it reads very simply:</p>
<ul>
<li>When pH = pKa, the log term is zero, so $[\text{A}^-]=[\text{HA}]$: the group is half protonated.</li>
<li>Each unit of pH above the pKa means 10 times more A⁻ than HA; each unit below means 10 times more HA.</li>
</ul>
<p>So the pKa is the pH at which a group switches. A carboxylic acid group (pKa about 4) at pH 7.4 is three units above its pKa: it is over 99.9% in the deprotonated, negatively charged form COO⁻. An amine group (pKa about 10) at pH 7.4 is 2.6 units below: almost entirely protonated, NH₃⁺, positive. This is why amino acids in the body carry both charges, and why the charge on a drug changes along the gut. Uncharged molecules cross fatty cell membranes far more easily, so a drug's pKa strongly affects where it is absorbed.</p>

<h3>6. Buffers: why a weak acid plus its conjugate base resists change</h3>
<p>Make a solution with substantial amounts of both HA and A⁻, say 0.10 M of each. Now add a little strong acid. The extra H⁺ does not stay free: it is grabbed by A⁻ to make HA. Add a little strong base, and its OH⁻ is neutralised by HA, which gives up a proton and becomes A⁻. Either way, what changes is the <em>ratio</em> $[\text{A}^-]/[\text{HA}]$, and because pH depends on the log of that ratio, it changes only slowly.</p>
<p>Some numbers make this concrete. Add 0.01 mol of HCl to 1 L of pure water: pH falls from 7 to 2, five units. Add it instead to 1 L of buffer with 0.10 M acetic acid and 0.10 M acetate (pH 4.76): A⁻ falls to 0.09, HA rises to 0.11, and $\text{pH}=4.76+\log\frac{0.09}{0.11}=4.67$. A change of less than a tenth of a unit.</p>
<p>A buffer works best when the ratio is near 1, that is, within about one unit of the pKa; outside that range one form has nearly run out. So you pick a buffer whose pKa matches the pH you want: phosphate (pKa 7.2) and HEPES (7.5) near neutral, Tris (8.1) for slightly basic, acetate (4.76) for acidic.</p>
<p><b>Blood's buffer.</b> The main one is carbonic acid and bicarbonate: $\text{CO}_2+\text{H}_2\text{O}\rightleftharpoons\text{H}_2\text{CO}_3\rightleftharpoons\text{H}^++\text{HCO}_3^-$. Its effective pKa is 6.1, more than a unit from 7.4, which would make it a mediocre buffer in a sealed flask. But the body is not sealed: the lungs remove CO₂ (breathe faster and pH rises) and the kidneys adjust bicarbonate, so the ratio, and therefore the pH, is actively held at about 20 : 1.</p>

<h3>7. Titration: reading an acid's pKa from a curve</h3>
<p>In a <b>titration</b>, you add a base of known concentration to an acid, measuring pH as you go. At the <b>equivalence point</b>, moles of base added equal moles of acid originally present, which tells you how much acid there was. For a weak acid the curve has a flat stretch in the middle: that is the buffer region. Exactly halfway to equivalence, half the HA has become A⁻, so by Henderson–Hasselbalch the pH equals the pKa. Explore the shape:</p>
<div class="viz" data-viz="titration"></div>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: pH of a strong base</b><p>What is the pH of 0.0010 M NaOH?</p>
<p>NaOH dissociates fully: $[\text{OH}^-]=10^{-3}$ M, so pOH = 3 and pH = 14 − 3 = 11.</p></div>

<div class="ex"><b>Example 2: designing a phosphate buffer</b><p>What ratio of Na₂HPO₄ (the base, HPO₄²⁻) to NaH₂PO₄ (the acid, H₂PO₄⁻) gives pH 7.4? pKa = 7.2.</p>
<p>$7.4=7.2+\log\frac{[\text{base}]}{[\text{acid}]}$, so $\log(\text{ratio})=0.2$ and the ratio is $10^{0.2}=1.58$. Mix 1.58 mol of the hydrogenphosphate for every mole of dihydrogenphosphate.</p></div>

<div class="ex"><b>Example 3: how much of a drug is uncharged?</b><p>A drug is a weak base B with conjugate acid BH⁺ of pKa 9.0. What fraction is uncharged in blood at pH 7.4?</p>
<p>Here the acid form is BH⁺ and the base form is B. $\log\frac{[\text{B}]}{[\text{BH}^+]}=7.4-9.0=-1.6$, so the ratio is $10^{-1.6}=0.025$. Only about 2.5% is uncharged and able to cross membranes easily. In the more basic small intestine (pH about 8) it rises to about 9%.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking a higher pH means more acid.</b> pH is a negative logarithm: lower pH, more H⁺.</p>
<p><b>Treating a pH difference of 2 as "twice as acidic".</b> It is $10^2=100$ times.</p>
<p><b>Using $\sqrt{K_aC}$ for strong acids.</b> Strong acids dissociate completely: $[\text{H}^+]=C$.</p>
<p><b>Flipping the Henderson–Hasselbalch ratio.</b> It is base over acid; check that pH above pKa gives more base.</p>
<p><b>Expecting a buffer to work at any pH.</b> It works within about ±1 of its pKa, and only until one form is used up.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why must $[\text{OH}^-]$ fall when $[\text{H}^+]$ rises in water?</li>
<li>Derive the Henderson–Hasselbalch equation from the definition of $K_a$.</li>
<li>Explain, in terms of what happens to added H⁺ and OH⁻, why a buffer resists pH change.</li>
<li>Why is the pH at the half-equivalence point of a titration equal to the pKa?</li>
<li>How can blood's bicarbonate system work well although its pKa is 6.1?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What is the pH of 0.001 M NaOH?</p><details><summary>Show solution</summary><p>pOH 3, pH 11.</p></details></div>
<div class="prob"><p>What is the pH of 0.1 M acetic acid (pKa 4.76)?</p><details><summary>Show solution</summary><p>$[\text{H}^+]=\sqrt{1.74\times10^{-5}\times0.1}=1.32\times10^{-3}$; pH 2.88.</p></details></div>
<div class="prob"><p>What ratio of Na₂HPO₄ to NaH₂PO₄ gives pH 7.4 (pKa 7.2)?</p><details><summary>Show solution</summary><p>$10^{0.2}=1.58$: 1.58 to 1.</p></details></div>
<div class="prob"><p>A drug is a weak base with pKa 9. What fraction is uncharged at pH 7.4?</p><details><summary>Show solution</summary><p>$\frac{[\text{B}]}{[\text{BH}^+]}=10^{\text{pH}-\text{pKa}}=10^{-1.6}=0.025$; about 2.5% neutral.</p></details></div>
<div class="prob"><p>Lemon juice has pH 2.3 and coffee pH 5.0. How many times more H⁺ does lemon juice contain?</p><details><summary>Show solution</summary><p>$10^{5.0-2.3}=10^{2.7}\approx500$ times.</p></details></div>
<div class="prob"><p>The side chain of histidine has pKa 6.0. At pH 7.0, what fraction is protonated (positive)?</p><details><summary>Show solution</summary><p>$\frac{[\text{A}^-]}{[\text{HA}]}=10^{1}=10$, so protonated fraction = $\frac{1}{11}\approx9\%$. Because its pKa is close to body pH, histidine is often the residue enzymes use to pass protons.</p></details></div>
<div class="prob"><p>A buffer is 0.10 M acetic acid and 0.10 M acetate. What is the pH after adding 0.02 mol of NaOH to 1.0 L?</p><details><summary>Show solution</summary><p>OH⁻ converts HA to A⁻: HA 0.08, A⁻ 0.12. $\text{pH}=4.76+\log\frac{0.12}{0.08}=4.94$. The same base in pure water would raise the pH to 12.3.</p></details></div>
<div class="prob"><p>Halfway to the equivalence point in a titration of an unknown weak acid, the pH is 3.8. What is the acid's $K_a$?</p><details><summary>Show solution</summary><p>At half-equivalence pH = pKa = 3.8, so $K_a=10^{-3.8}=1.6\times10^{-4}$ (close to formic acid).</p></details></div>
</div>
''', ['d3-6', 'd1-7'])
