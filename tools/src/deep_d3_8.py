L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-8', 'Core', r'''
<p>Seal hydrogen and iodine vapour in a flask at 450 °C and they react to form hydrogen iodide. Wait an hour and measure: some HI, but plenty of H₂ and I₂ left. Wait a week: exactly the same mixture. Now start instead with pure HI in an identical flask. It partly falls apart, and settles at the very same mixture. Nothing seems to be happening, yet if you add a few molecules of radioactive iodine, the label soon spreads into the HI. The reaction has not stopped: it runs forward and backward at equal speed. This balance is <b>chemical equilibrium</b>, and a single number, the equilibrium constant, tells you where it lies and how it will move when you change conditions.</p>

<h2>Core ideas</h2>

<h3>1. Why equilibrium happens: two rates that meet</h3>
<p>Consider $\text{A}\rightleftharpoons\text{B}$. Molecules of A turn into B at a rate proportional to how much A there is: forward rate $=k_f[\text{A}]$. Molecules of B turn back into A at rate $k_r[\text{B}]$. At the start, with only A, the forward rate is large and the reverse rate zero. As A is used up and B builds, the forward rate falls and the reverse rate rises. Eventually they are equal, and from then on every B formed is balanced by a B lost. Concentrations stop changing, as the figure shows, though molecules keep reacting. That is a <b>dynamic equilibrium</b>.</p>
<p>Set the rates equal: $k_f[\text{A}]=k_r[\text{B}]$, so</p>
$$\frac{[\text{B}]}{[\text{A}]}=\frac{k_f}{k_r}=K.$$
<p>The ratio at equilibrium is a constant, whatever amounts you started with. Start with more A and you end with proportionally more B, but the same ratio.</p>

<h3>2. The general equilibrium constant</h3>
<p>For a general reaction $a\text{A}+b\text{B}\rightleftharpoons c\text{C}+d\text{D}$, the same argument (applied to the elementary steps that make up the reaction) gives</p>
$$K=\frac{[\text{C}]^c[\text{D}]^d}{[\text{A}]^a[\text{B}]^b},$$
<p>with products on top, reactants below, each raised to its coefficient. Pure solids and pure liquids (like the water in a dilute solution) are left out, because their "concentration" does not change. For gases one can use partial pressures instead ($K_p$).</p>
<p>What the size of $K$ means:</p>
<ul>
<li>$K\gg1$ (say $10^{10}$): at equilibrium, products dominate; the reaction "goes to completion".</li>
<li>$K\ll1$: hardly any product forms.</li>
<li>$K$ near 1: comparable amounts of both.</li>
</ul>
<p>$K$ depends only on the reaction and the temperature. It does not depend on starting amounts, on pressure (for $K$ written with concentrations or partial pressures) or on catalysts.</p>

<h3>3. The reaction quotient: which way will it go?</h3>
<p>Write the same expression using the concentrations at any moment, not just at equilibrium. This is the <b>reaction quotient</b> $Q$. Comparing $Q$ to $K$ tells you the direction:</p>
<ul>
<li>$Q&lt;K$: too few products compared with equilibrium, so the reaction runs forward.</li>
<li>$Q&gt;K$: too many products, so it runs backward.</li>
<li>$Q=K$: at equilibrium, no net change.</li>
</ul>

<h3>4. Le Chatelier's principle, and why it is true</h3>
<p>Le Chatelier's principle says that a system at equilibrium, when disturbed, shifts in the direction that partly undoes the disturbance. It is not a separate law; it follows from comparing $Q$ with $K$.</p>
<ul>
<li><b>Add a reactant</b> (or remove a product). The denominator of $Q$ grows (or the numerator shrinks), so $Q&lt;K$: the reaction runs forward, using up some of what you added. Removing a product continually (by letting a gas escape, or by a following reaction that consumes it) can pull a reaction to completion even if $K$ is modest. Cells do this all the time in metabolic pathways.</li>
<li><b>Compress a gas mixture.</b> All partial pressures rise by the same factor. If there are more gas molecules on the left than on the right, the denominator of $Q$ rises more, so $Q&lt;K$ and the reaction shifts toward the side with fewer gas molecules, reducing the pressure.</li>
<li><b>Raise the temperature.</b> This is different: it changes $K$ itself. $K$ increases for endothermic reactions (which absorb heat) and decreases for exothermic ones. Think of heat as a reactant in an endothermic reaction: adding heat pushes it forward.</li>
<li><b>Add a catalyst.</b> A catalyst speeds up both directions by the same factor, so $K$ does not change. You reach the same equilibrium, only sooner.</li>
</ul>
<p><b>The Haber process.</b> $\text{N}_2+3\text{H}_2\rightleftharpoons2\text{NH}_3$ is exothermic and turns four gas molecules into two. High pressure (around 200 atm) pushes toward ammonia. Low temperature would give a larger $K$, but the reaction would be uselessly slow, so a compromise of about 450 °C with an iron catalyst is used, and ammonia is removed and unreacted gas recycled. Fertiliser made this way feeds roughly half the world's population.</p>

<h3>5. Solving equilibrium problems: the ICE table</h3>
<p>To find equilibrium concentrations from starting ones, organise in three rows: <b>I</b>nitial, <b>C</b>hange, <b>E</b>quilibrium. Let $x$ be the amount that reacts. The changes follow the coefficients: if 1 mol of H₂ reacts, so does 1 mol of I₂, and 2 mol of HI forms. Write equilibrium concentrations in terms of $x$, substitute into the $K$ expression, and solve. Often it becomes a quadratic; if $K$ is very small, $x$ is small and you can neglect it where it is subtracted from a larger number (check afterwards that it really is under about 5%).</p>

<h3>6. The link to free energy</h3>
<p>Why does a reaction have the $K$ it does? Thermodynamics answers: a reaction's standard free-energy change $\Delta G^\circ$ (the next lessons build it up) sets $K$ through</p>
$$\Delta G^\circ=-RT\ln K,\qquad K=e^{-\Delta G^\circ/RT}.$$
<p>Negative $\Delta G^\circ$ means $K&gt;1$. Because of the exponential, small energy differences make big differences in $K$: at 25 °C, every 5.7 kJ/mol of $\Delta G^\circ$ multiplies $K$ by 10. The more general relation $\Delta G=\Delta G^\circ+RT\ln Q$ is the energy version of the $Q$ versus $K$ test: $\Delta G$ is negative (reaction runs forward) exactly when $Q&lt;K$. The temperature dependence also follows: the <b>van 't Hoff equation</b> says $\ln K$ varies linearly with $\frac1T$, with slope $-\frac{\Delta H^\circ}{R}$.</p>

<h3>7. Binding equilibria in biology</h3>
<p>A drug L binding to a receptor protein P is an equilibrium, $\text{P}+\text{L}\rightleftharpoons\text{PL}$. Biologists write it backwards, as a <b>dissociation constant</b>:</p>
$$K_d=\frac{[\text{P}][\text{L}]}{[\text{PL}]}.$$
<p>What fraction of receptors is occupied? Total receptor is $[\text{P}]+[\text{PL}]$. Using $[\text{P}]=\frac{K_d[\text{PL}]}{[\text{L}]}$:</p>
$$\theta=\frac{[\text{PL}]}{[\text{P}]+[\text{PL}]}=\frac{[\text{L}]}{K_d+[\text{L}]}.$$
<p>When $[\text{L}]=K_d$, exactly half the receptors are bound. So $K_d$ is a concentration, and a smaller $K_d$ means tighter binding: a good drug might have $K_d$ of a few nanomolar, an antibody picomolar. The curve rises steeply and then saturates: 10 times $K_d$ gives 91% occupancy, 100 times gives 99%.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: an ICE table</b><p>For $\text{H}_2+\text{I}_2\rightleftharpoons2\text{HI}$, $K=50$ at 450 °C. Start with 1.0 M each of H₂ and I₂. Find the equilibrium [HI].</p>
<p>I: H₂ 1.0, I₂ 1.0, HI 0. C: $-x$, $-x$, $+2x$. E: $1-x$, $1-x$, $2x$. Then $\frac{(2x)^2}{(1-x)^2}=50$. Take square roots: $\frac{2x}{1-x}=7.07$, so $2x=7.07-7.07x$, $x=0.78$. [HI] = 1.56 M, with 0.22 M each of H₂ and I₂. Check: $\frac{1.56^2}{0.22^2}=50$ ✓.</p></div>

<div class="ex"><b>Example 2: predicting direction</b><p>For the same reaction, a flask contains 0.5 M H₂, 0.5 M I₂ and 4.0 M HI. Which way will it go?</p>
<p>$Q=\frac{4.0^2}{0.5\times0.5}=64&gt;50$. Too much product, so HI will decompose until $Q$ falls to 50.</p></div>

<div class="ex"><b>Example 3: from $\Delta G^\circ$ to $K$</b><p>A reaction has $\Delta G^\circ=-20$ kJ/mol at 298 K. Find $K$.</p>
<p>$K=e^{20{,}000/(8.314\times298)}=e^{8.07}\approx3200$. Products are favoured about 3200 to 1 (in the ratio of the $K$ expression). A modest −20 kJ/mol is already decisive.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking reactions stop at equilibrium.</b> Forward and reverse continue at equal rates.</p>
<p><b>Thinking equilibrium means equal amounts.</b> It means unchanging amounts, in the ratio set by $K$.</p>
<p><b>Expecting concentration or pressure changes to change $K$.</b> They change $Q$; only temperature changes $K$.</p>
<p><b>Thinking a catalyst increases yield.</b> It gets you to the same equilibrium faster.</p>
<p><b>Including solids and pure liquids in $K$.</b> Leave them out.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Starting from two rate expressions, explain why the equilibrium ratio is a constant.</li>
<li>Use $Q$ and $K$ to explain why adding a reactant shifts equilibrium toward products.</li>
<li>Why does raising pressure favour the side with fewer gas molecules?</li>
<li>Why does a catalyst not change $K$?</li>
<li>Show that half the receptors are occupied when the ligand concentration equals $K_d$.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>For H₂ + I₂ ⇌ 2HI, $K=50$. Start with 1 M each of H₂ and I₂. What is the equilibrium [HI]?</p><details><summary>Show solution</summary><p>$\frac{(2x)^2}{(1-x)^2}=50\Rightarrow\frac{2x}{1-x}=7.07\Rightarrow x=0.78$; [HI] = 1.56 M.</p></details></div>
<div class="prob"><p>N₂O₄ ⇌ 2NO₂ is endothermic. What do higher temperature and higher pressure each do?</p><details><summary>Show solution</summary><p>Higher T: $K$ rises, more NO₂ (the gas turns browner). Higher P: shift to fewer molecules, more N₂O₄.</p></details></div>
<div class="prob"><p>$\Delta G^\circ=-20$ kJ/mol at 298 K. Find $K$.</p><details><summary>Show solution</summary><p>$K=e^{20000/(8.314\times298)}=e^{8.07}\approx3200$.</p></details></div>
<div class="prob"><p>A drug has $K_d=5$ nM. What concentration gives 90% receptor occupancy?</p><details><summary>Show solution</summary><p>$\frac{L}{5+L}=0.9\Rightarrow L=45$ nM.</p></details></div>
<div class="prob"><p>Write the equilibrium expression for CaCO₃(s) ⇌ CaO(s) + CO₂(g).</p><details><summary>Show solution</summary><p>$K_p=P_{\text{CO}_2}$. The solids are left out, so at a given temperature the CO₂ pressure over limestone is fixed.</p></details></div>
<div class="prob"><p>For A ⇌ B, $K=4$. You start with 1.0 M A. Find the equilibrium concentrations.</p><details><summary>Show solution</summary><p>$\frac{x}{1-x}=4\Rightarrow x=0.8$. [B] = 0.8 M, [A] = 0.2 M.</p></details></div>
<div class="prob"><p>By what factor does $K$ change if $\Delta G^\circ$ becomes 11.4 kJ/mol more negative at 25 °C?</p><details><summary>Show solution</summary><p>Each 5.7 kJ/mol is a factor of 10, so two factors: 100. Directly: $e^{11400/(8.314\times298)}=e^{4.6}\approx100$.</p></details></div>
<div class="prob"><p>In the Haber process, why is ammonia continuously removed from the reactor?</p><details><summary>Show solution</summary><p>Removing product keeps $Q&lt;K$, so the reaction keeps running forward and more of the N₂ and H₂ is converted on each pass.</p></details></div>
</div>
''', ['d3-6', 'd1-7'])
