L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-20', 'Advanced', r'''
<p>On the summit of Everest, water boils at about 72 °C, too cool to cook pasta properly; in a pressure cooker at two atmospheres it boils at about 121 °C and cooks food two to three times faster. Scatter salt on an icy road and the ice melts at −5 °C. Swap the hydrogen in a C–H bond for deuterium, a change that leaves the chemistry identical, and some reactions slow down sevenfold. General chemistry states such facts as rules. <b>Physical chemistry</b> derives them, using thermodynamics, statistical mechanics, quantum mechanics and kinetics, so that you can predict numbers rather than memorise trends. Almost every result in this lesson flows from one quantity, the chemical potential, and one idea, the Boltzmann factor. We will derive the boiling points above, the link between free energy and equilibrium constants, colligative properties, the Nernst equation, and the isotope effect, each from a few lines of reasoning.</p>

<h2>Core ideas</h2>

<h3>1. The chemical potential: which way matter flows</h3>
<p>At constant temperature and pressure, a system moves toward lower Gibbs free energy $G$. The <b>chemical potential</b> of a substance is how much $G$ rises when you add one more mole of it: $\mu_i=\left(\frac{\partial G}{\partial n_i}\right)_{T,P}$. If a substance has higher $\mu$ in one place (a phase, a region, a side of a membrane) than another, moving some from high to low lowers $G$. So <b>matter flows from high to low chemical potential</b>, just as heat flows from high to low temperature. Equilibrium means equal $\mu$ everywhere the substance can go.</p>
<p>How does $\mu$ depend on concentration? For an ideal gas at fixed $T$, $dG=V\,dP$ per mole, and $V=\frac{RT}{P}$. Integrate from the standard pressure $P^\circ$ (1 bar):</p>
$$\mu=\mu^\circ+RT\ln\frac{P}{P^\circ}.$$
<p>For solutions the same form holds with <b>activity</b> $a$, an "effective concentration": $\mu=\mu^\circ+RT\ln a$, with $a\approx\frac{c}{1\text{ M}}$ in dilute ideal solutions. In concentrated electrolytes ions shield one another and $a=\gamma c$ with an activity coefficient $\gamma&lt;1$ (Debye–Hückel theory predicts it for dilute ones). The logarithm is entropy at work: diluting a substance tenfold lowers its $\mu$ by $RT\ln10=5.7$ kJ/mol at 25 °C, because the molecules gain more room.</p>

<h3>2. Why $\Delta G^\circ=-RT\ln K$</h3>
<p>For a reaction $aA+bB\rightleftharpoons cC+dD$, the free energy change for one "unit" of reaction is $\Delta G=c\mu_C+d\mu_D-a\mu_A-b\mu_B$. Substitute $\mu=\mu^\circ+RT\ln a$ for each and collect the logarithms:</p>
$$\Delta G=\Delta G^\circ+RT\ln Q,\qquad Q=\frac{a_C^ca_D^d}{a_A^aa_B^b}.$$
<p>The reaction runs forward while $\Delta G&lt;0$ and stops when $\Delta G=0$. At that point $Q$ equals the equilibrium constant $K$, so $0=\Delta G^\circ+RT\ln K$:</p>
$$\Delta G^\circ=-RT\ln K,\qquad K=e^{-\Delta G^\circ/RT}.$$
<p>Every 5.7 kJ/mol of $\Delta G^\circ$ changes $K$ by a factor of 10 at 25 °C. A reaction with $\Delta G^\circ=-10$ kJ/mol has $K=e^{10{,}000/(8.314\times298)}=56$; with $+10$, $K=0.018$, so it still proceeds a little. $\Delta G^\circ$ tells you where equilibrium lies, not whether a reaction happens at all, and not how fast.</p>

<h3>3. Phase equilibria: boiling points on mountains</h3>
<p>Liquid and vapour coexist when their chemical potentials are equal. Change $T$ and $P$ together while keeping them equal; since $d\mu=-S\,dT+V\,dP$ for each phase, equal changes require $-S_l\,dT+V_l\,dP=-S_g\,dT+V_g\,dP$, so</p>
$$\frac{dP}{dT}=\frac{S_g-S_l}{V_g-V_l}=\frac{\Delta H_{vap}}{T\Delta V}.$$
<p>This is the Clapeyron equation. For boiling, the vapour's volume dwarfs the liquid's, so $\Delta V\approx\frac{RT}{P}$, and integrating gives the <b>Clausius–Clapeyron equation</b>:</p>
$$\ln\frac{P_2}{P_1}=-\frac{\Delta H_{vap}}{R}\left(\frac1{T_2}-\frac1{T_1}\right).$$
<p>Water: $\Delta H_{vap}=40.7$ kJ/mol, boiling at 373 K under 1 atm. On Everest, $P\approx0.34$ atm: $\frac1{T_2}=\frac1{373.15}-\frac{8.314}{40{,}700}\ln0.34=0.002680+0.000220$, so $T_2=345$ K $\approx72$ °C. In a pressure cooker at 2 atm, $T_2=394$ K $\approx121$ °C. The same equation, with the solid–liquid version of $\Delta V$ (ice is less dense than water, so $\Delta V&lt;0$), explains why pressure slightly lowers the melting point of ice.</p>
<p>How many variables can you change and keep a given set of phases together? Each of $P$ phases has its temperature, pressure and $C-1$ independent composition variables; equilibrium imposes equal $T$, equal $P$ and equal $\mu$ for each component across phases. Counting variables minus constraints gives the <b>Gibbs phase rule</b>, $F=C-P+2$. Pure water at its triple point: $F=1-3+2=0$, a single fixed temperature and pressure (273.16 K, 611 Pa).</p>

<h3>4. Colligative properties: salt on roads, water across membranes</h3>
<p>Dissolve a solute in water and the water's activity drops, lowering its chemical potential in the liquid. Pure ice is unaffected. At 0 °C, liquid water in the solution now has lower $\mu$ than ice, so ice melts; you must cool further to restore equality. Working through the algebra for dilute solutions gives $\Delta T_f=K_fm$, where $m$ is the molality of dissolved particles and $K_f=1.86$ K·kg/mol for water. One mole of NaCl in a kilogram of water gives 2 moles of ions, lowering the freezing point by about 3.7 °C. The effect depends only on the number of particles, not their identity: a <b>colligative</b> property.</p>
<p>The same lowering of water's $\mu$ drives <b>osmosis</b>. Water flows through a membrane toward the solution, until a pressure $\Pi$ on the solution side raises its $\mu$ back to match: $\Pi=cRT$ (van 't Hoff), with $c$ the total particle concentration. Blood has about 0.3 osmol/L, so at 310 K, $\Pi=300\times8.314\times310=7.7\times10^5$ Pa, about 7.6 atm. That is why red cells burst in pure water and why intravenous fluids must be isotonic.</p>

<h3>5. Statistical thermodynamics: from spectra to heat capacities</h3>
<p>The Boltzmann distribution connects molecular energy levels, which spectroscopy measures, to bulk thermodynamics. A molecule's energy separates (approximately) into translation, rotation, vibration and electronic parts, so its partition function factorises: $q=q_{trans}q_{rot}q_{vib}q_{elec}$. From these, statistical mechanics computes heat capacities, entropies and even equilibrium constants from spectroscopic data alone, before any reaction is run. Example: the fraction of molecules in the first excited vibrational state is about $e^{-h\nu/k_BT}$. For a C–H stretch (2900 cm⁻¹) at 298 K that is $e^{-14.0}\approx10^{-6}$: essentially frozen, contributing nothing to heat capacity. For a floppy 200 cm⁻¹ torsion it is $e^{-0.97}=0.38$: fully active. That is why heat capacities rise with temperature as stiffer modes wake up.</p>

<h3>6. Kinetics: transition states and the isotope effect</h3>
<p>Thermodynamics says where a reaction ends up; kinetics says how fast. <b>Transition-state theory</b> pictures reactants climbing to a highest-energy arrangement, the transition state, with a free energy $\Delta G^\ddagger$ above the reactants. The Boltzmann factor gives the fraction at the top, and those at the top cross at a universal rate of about $\frac{k_BT}{h}$, giving the <b>Eyring equation</b>:</p>
$$k=\frac{k_BT}{h}e^{-\Delta G^\ddagger/RT},\qquad\frac{k_BT}{h}=6.2\times10^{12}\text{ s}^{-1}\text{ at 298 K}.$$
<p>A barrier of 80 kJ/mol gives $k=6.2\times10^{12}\times e^{-32.3}=0.06$ s⁻¹, a half-life of about 12 s; every 5.7 kJ/mol more slows it tenfold. Catalysts and enzymes work by lowering $\Delta G^\ddagger$. Very fast reactions, where every encounter succeeds, are capped by how quickly molecules diffuse together: about $10^9$–$10^{10}$ M⁻¹s⁻¹. Multi-step mechanisms are handled with the <b>steady-state approximation</b> (a short-lived intermediate's concentration stays nearly constant) or <b>pre-equilibrium</b> (a fast reversible step before a slow one); the Michaelis–Menten equation of enzyme kinetics comes from the first.</p>
<p>Now the <b>kinetic isotope effect</b> from the opening. A C–H bond vibrates at about 2900 cm⁻¹; C–D, with the heavier deuterium, at about 2100 (frequency scales as $\frac1{\sqrt\mu}$). Even at absolute zero each bond keeps its zero-point energy $\frac12h\nu$, which is higher for C–H by $\frac12(2900-2100)=400$ cm⁻¹ $=4.8$ kJ/mol. If that bond is being broken at the transition state, the vibration is lost there, so C–H starts 4.8 kJ/mol closer to the top of the barrier. The rate ratio is $e^{4800/(8.314\times298)}=6.9$, close to the sevenfold slowdown measured. A large isotope effect is therefore evidence that the C–H bond breaks in the rate-determining step.</p>

<h3>7. Electrochemistry: the Nernst equation</h3>
<p>Moving $n$ moles of electrons through a potential difference $E$ does electrical work $nFE$, where $F=96{,}485$ C/mol is the Faraday constant. So a cell reaction's free energy and voltage are tied: $\Delta G=-nFE$. Substitute into $\Delta G=\Delta G^\circ+RT\ln Q$ and divide by $-nF$:</p>
$$E=E^\circ-\frac{RT}{nF}\ln Q.$$
<p>At 25 °C, $\frac{RT}{F}\ln10=59$ mV, so each tenfold change in $Q$ shifts a one-electron cell by 59 mV. This gives pH electrodes (59 mV per pH unit), nerve resting potentials (from the potassium concentration ratio across the membrane) and the voltage drop of a battery as it discharges. A Daniell cell (zinc–copper, $E^\circ=1.10$ V, $n=2$) has $\Delta G^\circ=-2\times96{,}485\times1.10=-212$ kJ/mol.</p>

<h3>8. Biophysical chemistry</h3>
<p>The same tools describe biomolecules. A small protein often unfolds in one cooperative step, a <b>two-state</b> equilibrium with $K=\frac{[U]}{[F]}=e^{-\Delta G/RT}$ and $\Delta G=\Delta H-T\Delta S$. At the melting temperature $T_m$, $\Delta G=0$ and half is unfolded. Because $\Delta H$ is large (hundreds of kJ/mol), $K$ swings from tiny to huge within a few degrees: the transition is sharp. <b>Isothermal titration calorimetry</b> measures the heat of binding as one molecule is titrated into another, giving $\Delta H$, $K$ and stoichiometry in one experiment, and hence $\Delta S$. Fluorescence methods (FRET, anisotropy) and single-molecule techniques follow these equilibria one molecule at a time.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a sharp melting transition</b><p>A protein unfolds with $\Delta H=400$ kJ/mol and $T_m=330$ K. What fraction is unfolded at 320 K and at 340 K?</p>
<p>At $T_m$, $\Delta S=\frac{\Delta H}{T_m}=1.21$ kJ/mol·K. At 320 K: $\Delta G=400-320\times1.212=12.1$ kJ/mol, so $K=e^{-12{,}100/(8.314\times320)}=0.0105$ and the unfolded fraction is $\frac{K}{1+K}=1.0\%$. At 340 K: $\Delta G=-12.1$ kJ/mol and the unfolded fraction is 98.6%. Twenty degrees take the protein from almost entirely folded to almost entirely unfolded.</p></div>

<div class="ex"><b>Example 2: a reaction's equilibrium</b><p>A reaction has $\Delta G^\circ=+5.7$ kJ/mol at 298 K. Starting with all reactants at 1 M activity, which way does it go, and what is $K$?</p>
<p>$K=e^{-5700/2479}=10^{-1}=0.10$. Initially $Q=1&gt;K$, so $\Delta G=5.7+RT\ln1=+5.7&gt;0$: it runs backward from these conditions. Starting from pure reactants ($Q=0$, $\ln Q\to-\infty$) it runs forward until $Q=0.10$.</p></div>

<div class="ex"><b>Example 3: estimating a barrier from a rate</b><p>An enzyme-free reaction has $k=10^{-4}$ s⁻¹ at 298 K. Estimate $\Delta G^\ddagger$. If an enzyme makes it $10^{10}$ times faster, by how much did it lower the barrier?</p>
<p>$\Delta G^\ddagger=RT\ln\frac{6.2\times10^{12}}{10^{-4}}=2.479\times\ln(6.2\times10^{16})=2.479\times38.7=96$ kJ/mol. A factor $10^{10}$ is $10\times5.7=57$ kJ/mol of barrier lowering.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Confusing $\Delta G$ and $\Delta G^\circ$.</b> $\Delta G^\circ$ fixes $K$; the actual direction depends on $\Delta G=\Delta G^\circ+RT\ln Q$.</p>
<p><b>Using kJ with $R$ in J.</b> $R=8.314$ J/mol·K; convert $\Delta G$ to joules.</p>
<p><b>Counting formula units instead of particles in colligative properties.</b> NaCl gives two particles; CaCl₂ gives three.</p>
<p><b>Thinking a negative $\Delta G^\circ$ means a fast reaction.</b> Diamond turning into graphite is favourable but immeasurably slow; rates depend on $\Delta G^\ddagger$.</p>
<p><b>Using Celsius in thermodynamic formulas.</b> Always use kelvin.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does matter flow from high to low chemical potential?</li>
<li>Derive $\Delta G^\circ=-RT\ln K$ from $\mu=\mu^\circ+RT\ln a$.</li>
<li>Derive the Clapeyron equation from equal chemical potentials along the coexistence line.</li>
<li>Why does dissolving salt lower the freezing point of water?</li>
<li>Explain the kinetic isotope effect using zero-point energy.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Use the phase rule for pure water at its triple point.</p><details><summary>Show solution</summary><p>$F=1-3+2=0$: no freedom; the triple point is a single $(T,P)$.</p></details></div>
<div class="prob"><p>A protein unfolds with $\Delta H=400$ kJ/mol and $T_m=330$ K (two-state). What is $\Delta S$ of unfolding?</p><details><summary>Show solution</summary><p>At $T_m$, $\Delta G=0$: $\Delta S=400/330=1.21$ kJ/mol·K.</p></details></div>
<div class="prob"><p>Replacing C–H with C–D slows a reaction 7-fold. What does that suggest?</p><details><summary>Show solution</summary><p>A primary kinetic isotope effect: the C–H bond is broken in the rate-determining step.</p></details></div>
<div class="prob"><p>Find $K$ at 298 K for $\Delta G^\circ=-20$ kJ/mol.</p><details><summary>Show solution</summary><p>$K=e^{20{,}000/2479}=e^{8.07}\approx3200$.</p></details></div>
<div class="prob"><p>Ethanol boils at 351 K at 1 atm with $\Delta H_{vap}=38.6$ kJ/mol. What is its vapour pressure at 298 K?</p><details><summary>Show solution</summary><p>$\ln P=-\frac{38{,}600}{8.314}\left(\frac1{298}-\frac1{351}\right)=-4643\times5.07\times10^{-4}=-2.35$, so $P=0.095$ atm (measured 0.078).</p></details></div>
<div class="prob"><p>What is the freezing point of water containing 0.5 mol of CaCl₂ per kg?</p><details><summary>Show solution</summary><p>3 particles per formula: 1.5 mol/kg; $\Delta T=1.86\times1.5=2.8$ K, so about −2.8 °C (ideal).</p></details></div>
<div class="prob"><p>A pH electrode reads 177 mV more negative in one solution than another. What is the pH difference, assuming 59 mV per unit and a response that becomes more negative with increasing pH?</p><details><summary>Show solution</summary><p>$\frac{177}{59}=3$ pH units; the second solution has the higher pH.</p></details></div>
<div class="prob"><p>Using Eyring, how much faster does a reaction with $\Delta G^\ddagger=80$ kJ/mol run at 310 K than at 298 K (ignoring the small change in $\frac{k_BT}{h}$ and assuming $\Delta G^\ddagger$ is constant)?</p><details><summary>Show solution</summary><p>$\frac{k_{310}}{k_{298}}=\exp\left[\frac{80{,}000}{8.314}\left(\frac1{298}-\frac1{310}\right)\right]=e^{1.25}\approx3.5$.</p></details></div>
</div>
''', ['d2-12', 'd3-8', 'd3-9', 'd2-21'])
