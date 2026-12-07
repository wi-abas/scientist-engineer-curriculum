L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-9', 'Core', r'''
<p>A diamond turning into graphite releases energy: thermodynamics says it should happen. Yet diamonds last for billions of years. Paper in air "wants" to burn, but sits on a shelf for centuries until a match touches it. Milk sours in a day on the counter and lasts a week in the fridge, a mere 15 degrees cooler. Whether a reaction <em>can</em> happen is one question; <em>how fast</em> it happens is another, and the answer can range from femtoseconds to geological ages. This lesson builds the tools for the second question: rate laws, which describe how rates depend on concentration; the activation barrier, which explains the huge effect of temperature; and catalysts, which lower the barrier without being used up.</p>

<h2>Core ideas</h2>

<h3>1. Rates and rate laws</h3>
<p>The <b>rate</b> of a reaction is how fast a concentration changes, in mol/L per second. Molecules react when they meet, so the more of them per litre, the more often they meet and the faster the reaction. This is captured in a <b>rate law</b>:</p>
$$\text{rate}=k[\text{A}]^m[\text{B}]^n.$$
<p>The <b>rate constant</b> $k$ depends on temperature and the reaction but not on concentration. The exponents $m$ and $n$ are the <b>orders</b> in A and B. If doubling [A] doubles the rate, $m=1$; if it quadruples the rate, $m=2$; if it has no effect, $m=0$.</p>
<p>The orders must be found by experiment. They are not, in general, the coefficients of the balanced equation, because most reactions happen in several steps and only some of them control the speed (section 3).</p>

<h3>2. Concentration over time: why first order means exponential decay</h3>
<p>Take a <b>first-order</b> reaction, rate $=k[\text{A}]$. In calculus form, $\frac{d[\text{A}]}{dt}=-k[\text{A}]$: the amount disappearing per second is a fixed fraction of what is there. A quantity that falls in proportion to itself decays exponentially:</p>
$$[\text{A}]=[\text{A}]_0e^{-kt},\qquad\ln[\text{A}]=\ln[\text{A}]_0-kt.$$
<p>The time to fall to half, the <b>half-life</b>, comes from $\frac12=e^{-kt_{1/2}}$, so $t_{1/2}=\frac{\ln2}{k}$. It does not depend on how much you start with: every half-life, half of what remains is gone. Radioactive decay, most drug elimination from the body and many unimolecular rearrangements are first order.</p>
<p>The other common cases follow the same way:</p>
<table><tr><th>Order</th><th>Rate</th><th>Integrated form</th><th>Linear plot</th><th>Half-life</th></tr>
<tr><td>0</td><td>$k$</td><td>$[\text{A}]=[\text{A}]_0-kt$</td><td>$[\text{A}]$ vs $t$</td><td>$\frac{[\text{A}]_0}{2k}$</td></tr>
<tr><td>1</td><td>$k[\text{A}]$</td><td>$\ln[\text{A}]=\ln[\text{A}]_0-kt$</td><td>$\ln[\text{A}]$ vs $t$</td><td>$\frac{\ln2}{k}$</td></tr>
<tr><td>2</td><td>$k[\text{A}]^2$</td><td>$\frac1{[\text{A}]}=\frac1{[\text{A}]_0}+kt$</td><td>$\frac1{[\text{A}]}$ vs $t$</td><td>$\frac1{k[\text{A}]_0}$</td></tr></table>
<p>To find the order from data, plot all three and see which gives a straight line. Zero-order kinetics shows up when something is saturated: alcohol is eliminated from the blood at a nearly constant rate (about one drink per hour) because the liver enzyme is working flat out.</p>

<h3>3. Mechanisms: the slowest step sets the pace</h3>
<p>A balanced equation shows the start and end, not how you get there. Most reactions proceed through a series of <b>elementary steps</b>, each a single molecular event (one molecule falling apart, or two colliding). Species made in one step and used in a later one are <b>intermediates</b>. For an elementary step, and only for one, the rate law can be read from the step itself: a collision of A with B has rate $k[\text{A}][\text{B}]$.</p>
<p>If one step is much slower than the others, it limits the overall rate, like the narrowest point of a funnel. This <b>rate-determining step</b> fixes the rate law. That is why orders differ from coefficients, and why measuring the rate law is a clue to the mechanism. In the simulation below, A turns into an intermediate I, which turns into product P; change the two rate constants and see how I rises and falls:</p>
<div class="viz" data-viz="kinetics"></div>

<h3>4. The activation barrier</h3>
<p>Why are some reactions slow even though they release energy? To turn into products, molecules must pass through an arrangement in which old bonds are partly broken and new ones only partly formed. That arrangement, the <b>transition state</b>, is high in energy. The energy needed to reach it from the reactants is the <b>activation energy</b> $E_a$. Plotted along the course of the reaction, energy rises over a hump and then falls to the products. A reaction can end far downhill (very favourable) and still have a high hump (very slow): that is the diamond and the paper.</p>
<p>Molecules get the energy to climb the hump from collisions. At any temperature, their energies are spread out: most have about the average, a few have much more. Only the fraction with at least $E_a$ can react. That fraction is given by the Boltzmann factor $e^{-E_a/RT}$, which is tiny when $E_a$ is much bigger than $RT$ (about 2.5 kJ/mol at room temperature).</p>

<h3>5. Temperature: the Arrhenius equation</h3>
<p>Multiplying the fraction of energetic enough collisions by how often collisions happen (with the right orientation) gives the <b>Arrhenius equation</b>:</p>
$$k=Ae^{-E_a/RT}.$$
<p>$A$, the pre-exponential factor, measures collision frequency and orientation. The exponential is where the action is. For $E_a=50$ kJ/mol, compare 25 °C (298 K) and 35 °C (308 K): the ratio is $e^{\frac{E_a}{R}\left(\frac1{298}-\frac1{308}\right)}=e^{0.66}=1.9$. A 10-degree rise roughly doubles the rate, even though the average molecular energy rose by only 3%. The tail of the energy distribution, where the reacting molecules are, is far more sensitive than the average. That is why refrigeration preserves food, and why fevers speed up metabolism.</p>
<p>Taking logs: $\ln k=\ln A-\frac{E_a}{R}\cdot\frac1T$. A plot of $\ln k$ against $\frac1T$ is a straight line with slope $-\frac{E_a}R$, which is how activation energies are measured. Try it:</p>
<div class="viz" data-viz="arrhenius"></div>
<p><b>Transition state theory</b> refines this picture. It treats the transition state as being in a rapid equilibrium with the reactants, and gives the <b>Eyring equation</b>, in which the rate depends on the free energy of activation $\Delta G^\ddagger$ instead of $E_a$. The idea is the same: the height of the barrier controls the rate exponentially.</p>

<h3>6. Catalysis: a lower road over the mountain</h3>
<p>A <b>catalyst</b> speeds up a reaction by offering a different pathway with a lower activation energy, and it is regenerated at the end, so a little goes a long way. Because the barrier appears in an exponential, lowering it by 20 kJ/mol speeds the reaction by $e^{20{,}000/(8.314\times298)}\approx3000$ times at room temperature.</p>
<p>A catalyst does not change the energies of the reactants or products, so it does not change $\Delta G$ or the equilibrium constant. It lowers the barrier for the reverse reaction by exactly as much, so both directions speed up equally and equilibrium is reached sooner, not shifted.</p>
<ul>
<li><b>Homogeneous catalysts</b> are in the same phase as the reactants: acids in solution, dissolved metal complexes.</li>
<li><b>Heterogeneous catalysts</b> are surfaces: reactants stick to the surface, which weakens their bonds and holds them close together. Platinum and rhodium in car catalytic converters, iron in the Haber process.</li>
<li><b>Enzymes</b> are protein catalysts. They bind the transition state more tightly than the reactants, which lowers its energy, and they position reactive groups precisely. Some speed reactions by a factor of $10^{17}$: a reaction that would take millions of years happens in milliseconds.</li>
</ul>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: half-life and time to 10%</b><p>A first-order reaction has $k=0.023$ min⁻¹. Find the half-life and the time for 90% to react.</p>
<p>$t_{1/2}=\frac{0.693}{0.023}=30$ min. For 10% to remain: $0.10=e^{-0.023t}$, so $t=\frac{\ln10}{0.023}=100$ min. That is about 3.3 half-lives ($2^{-3.3}\approx0.1$).</p></div>

<div class="ex"><b>Example 2: finding orders from data</b><p>For A + B → products: doubling [A] at fixed [B] doubles the rate; doubling [B] at fixed [A] quadruples it. Write the rate law.</p>
<p>First order in A, second order in B: rate $=k[\text{A}][\text{B}]^2$, third order overall. Tripling both would multiply the rate by $3\times9=27$.</p></div>

<div class="ex"><b>Example 3: activation energy from two temperatures</b><p>A rate constant doubles from 25 °C to 35 °C. Estimate $E_a$.</p>
<p>$\ln\frac{k_2}{k_1}=\frac{E_a}R\left(\frac1{T_1}-\frac1{T_2}\right)$. $\ln2=0.693$; $\frac1{298}-\frac1{308}=1.09\times10^{-4}$ K⁻¹. So $E_a=\frac{0.693\times8.314}{1.09\times10^{-4}}=52.9$ kJ/mol.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Reading orders from the balanced equation.</b> Only for elementary steps; overall rate laws must be measured.</p>
<p><b>Confusing fast with favourable.</b> $\Delta G$ says whether; $E_a$ says how fast.</p>
<p><b>Thinking a catalyst shifts equilibrium.</b> It speeds both directions equally.</p>
<p><b>Using °C in the Arrhenius equation.</b> Temperatures must be in kelvin.</p>
<p><b>Assuming every half-life is the same length.</b> Only for first-order reactions.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a first-order reaction have a half-life independent of starting concentration?</li>
<li>Why can the order of a reaction differ from the coefficient in the balanced equation?</li>
<li>Explain why a 10 °C rise can double a rate when the average energy rises by only 3%.</li>
<li>How would you measure $E_a$ from experimental rate constants?</li>
<li>Why does a catalyst leave $K$ unchanged?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A first-order reaction has $k=0.023$ min⁻¹. What is its half-life, and how long until 10% remains?</p><details><summary>Show solution</summary><p>30 min. $t=\ln10/k=100$ min.</p></details></div>
<div class="prob"><p>Doubling [A] quadruples the rate. What is the order in A?</p><details><summary>Show solution</summary><p>Second order.</p></details></div>
<div class="prob"><p>A rate doubles from 25 °C to 35 °C. Estimate $E_a$.</p><details><summary>Show solution</summary><p>$\ln2=\frac{E_a}{R}\left(\frac1{298}-\frac1{308}\right)\Rightarrow E_a=52.9$ kJ/mol.</p></details></div>
<div class="prob"><p>Does a catalyst change the equilibrium yield? Why or why not?</p><details><summary>Show solution</summary><p>No: it lowers the barrier for forward and reverse equally, so $K$ is unchanged; equilibrium is just reached faster.</p></details></div>
<div class="prob"><p>A drug has a half-life of 6 hours. What fraction remains after 24 hours?</p><details><summary>Show solution</summary><p>Four half-lives: $(\frac12)^4=\frac1{16}\approx6\%$.</p></details></div>
<div class="prob"><p>Data for a decomposition: plots of [A] and of ln[A] against time are curved, but 1/[A] against time is straight with slope 0.40 L/(mol·s). What is the order and $k$?</p><details><summary>Show solution</summary><p>Second order, $k=0.40$ L mol⁻¹ s⁻¹ (the slope of the 1/[A] plot).</p></details></div>
<div class="prob"><p>A catalyst lowers $E_a$ from 75 to 50 kJ/mol. By roughly what factor does it speed the reaction at 37 °C (same $A$)?</p><details><summary>Show solution</summary><p>$e^{25{,}000/(8.314\times310)}=e^{9.7}\approx1.6\times10^4$.</p></details></div>
<div class="prob"><p>Carbon-14 has a half-life of 5730 years. A bone has 25% of the C-14 of living tissue. How old is it?</p><details><summary>Show solution</summary><p>25% is two half-lives: about 11,500 years.</p></details></div>
</div>
''', ['d3-8', 'd1-32'])
