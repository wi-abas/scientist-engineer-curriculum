L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-10', 'Core', r'''
<p>Drop an iron nail into blue copper sulfate solution and within minutes the nail is coated in pink copper while the blue colour fades. Iron atoms have handed electrons to copper ions: iron dissolves as Fe²⁺, and copper ions become copper metal. Now do the same exchange, but put the two metals in separate beakers and join them with a wire. The electrons have to travel through the wire to get from one metal to the other, and a current flows that can light a bulb. That is a battery. Electron transfer, or <b>redox</b>, is behind batteries, rust, fuel cells, the extraction of metals, and the way every cell in your body turns food into usable energy. This lesson builds the bookkeeping and then the physics: why some transfers happen by themselves, and how voltage measures how strongly they want to.</p>

<h2>Core ideas</h2>

<h3>1. Oxidation and reduction always come together</h3>
<p><b>Oxidation</b> is loss of electrons; <b>reduction</b> is gain of electrons. A mnemonic: "OIL RIG" (Oxidation Is Loss, Reduction Is Gain). Electrons do not vanish or appear from nowhere, so whenever one species is oxidised another must be reduced.</p>
<p>In the nail experiment, iron is oxidised and copper ions are reduced:</p>
$$\text{Fe}\to\text{Fe}^{2+}+2e^-\ (\text{oxidation}),\qquad\text{Cu}^{2+}+2e^-\to\text{Cu}\ (\text{reduction}).$$
<p>The species that gives away electrons (iron) is the <b>reducing agent</b>, since it causes something else to be reduced. The species that takes them (Cu²⁺) is the <b>oxidising agent</b>. The names sound backwards at first: the reducing agent is itself oxidised.</p>

<h3>2. Oxidation states: tracking electrons in covalent molecules</h3>
<p>With ions it is obvious who gained electrons. In molecules, electrons are shared, so we use a bookkeeping device: the <b>oxidation state</b>, the charge an atom would have if every bond were fully ionic, with the shared electrons given to the more electronegative atom. Rules, in order of priority:</p>
<ol><li>An element on its own (Fe, O₂, Cl₂) has oxidation state 0.</li>
<li>A simple ion has its charge (Na⁺ is +1).</li>
<li>Fluorine is always −1; oxygen is usually −2 (in peroxides −1); hydrogen is usually +1 (with metals −1).</li>
<li>The oxidation states add up to the overall charge of the molecule or ion.</li></ol>
<p>An increase in oxidation state is oxidation; a decrease is reduction. Carbon shows the idea well: in methane, CH₄, it is −4; in CO₂, +4. Burning fuel and respiring glucose both take carbon from low oxidation states to +4: they are oxidations, and the electrons released end up on oxygen, which goes from 0 in O₂ to −2 in water.</p>

<h3>3. Balancing redox equations with half-reactions</h3>
<p>Redox equations must balance both atoms and charge, which is hard to do by inspection. The <b>half-reaction method</b> separates the electron loss from the electron gain, balances each, and then matches the electrons:</p>
<ol><li>Split into an oxidation half and a reduction half.</li>
<li>Balance atoms other than O and H.</li>
<li>Balance O by adding H₂O; then balance H by adding H⁺ (in basic solution, afterwards add OH⁻ to both sides to turn H⁺ into water).</li>
<li>Balance charge by adding electrons.</li>
<li>Multiply each half so the electrons lost equal the electrons gained, add them, and cancel anything on both sides.</li></ol>
<p>Step 5 is where the chemistry is enforced: every electron given up by the reducing agent must be taken by the oxidising agent.</p>

<h3>4. Galvanic cells: making electrons go through a wire</h3>
<p>In the nail experiment the electrons jump directly from iron to copper ions, and the energy released just warms the solution. Separate the two halves and electrons can only move through an external wire, where they can do work. The figure shows a zinc–copper cell. Zinc metal is oxidised at one electrode, the <b>anode</b>; Cu²⁺ is reduced at the other, the <b>cathode</b>. Electrons flow from anode to cathode through the wire. A <b>salt bridge</b> (a tube of salt solution, or a porous barrier) lets ions drift between the beakers; without it, positive charge would build up around the anode and negative around the cathode, and the current would stop almost immediately.</p>
<p>Why do electrons go from zinc to copper and not the reverse? Because Cu²⁺ holds on to electrons more strongly than Zn²⁺ does. Each half-reaction has a <b>standard reduction potential</b> $E^\circ$, measured in volts against a reference, the hydrogen electrode (2H⁺ + 2e⁻ → H₂, set to 0 V). A higher $E^\circ$ means a stronger pull on electrons. Cu²⁺/Cu is +0.34 V; Zn²⁺/Zn is −0.76 V. The half with the higher potential is reduced (cathode), the other oxidised (anode), and the cell voltage is the difference:</p>
$$E^\circ_{\text{cell}}=E^\circ_{\text{cathode}}-E^\circ_{\text{anode}}=0.34-(-0.76)=1.10\ \text{V}.$$
<p>A list of reduction potentials ranks substances as oxidising agents. At the top: F₂ (+2.87 V), then O₂, Cl₂, and so on. At the bottom: lithium (−3.04 V), the best electron donor, which is why it makes high-voltage batteries.</p>

<h3>5. Voltage is free energy per charge</h3>
<p>Voltage is energy per unit charge: a volt is a joule per coulomb. If a reaction transfers $n$ moles of electrons per mole of reaction, the charge moved is $nF$, where the <b>Faraday constant</b> $F=96{,}485$ C/mol is the charge on a mole of electrons. The maximum electrical work is charge × voltage, and that maximum useful work is the free energy released:</p>
$$\Delta G^\circ=-nFE^\circ.$$
<p>So a positive cell voltage means negative $\Delta G^\circ$: a spontaneous reaction. For the zinc–copper cell, $\Delta G^\circ=-2\times96{,}485\times1.10=-212$ kJ/mol. Voltage is the free-energy drop per electron, made measurable with a voltmeter.</p>

<h3>6. The Nernst equation: concentration changes voltage</h3>
<p>Standard potentials assume 1 M solutions. In general, combining $\Delta G=\Delta G^\circ+RT\ln Q$ with $\Delta G=-nFE$ and dividing by $-nF$ gives the <b>Nernst equation</b>:</p>
$$E=E^\circ-\frac{RT}{nF}\ln Q=E^\circ-\frac{0.0592}{n}\log_{10}Q\quad(25\ ^\circ\text{C}).$$
<p>As a battery runs, products build up, $Q$ rises and the voltage falls; at equilibrium $E=0$ and the battery is flat. The equation also explains <b>concentration cells</b>, where the same substance at two different concentrations gives a voltage. That is how a glass pH electrode works (it responds to the H⁺ ratio across a thin glass membrane), and how a nerve cell keeps its resting voltage: with K⁺ about 30 times more concentrated inside than out, the potential across the membrane at body temperature is about $\frac{RT}{F}\ln\frac1{30}\approx-90$ mV.</p>

<h3>7. Electrolysis, batteries and corrosion</h3>
<p><b>Electrolysis</b> runs a non-spontaneous redox reaction backwards by applying a voltage larger than the cell voltage: splitting water into H₂ and O₂, making aluminium from molten aluminium oxide, chlorine from brine, and plating metals. Since every electron delivered converts a fixed number of atoms, the amount of product is set by the charge passed (Faraday's law): moles of product $=\frac{Q}{nF}$, where $Q=It$ is current × time.</p>
<p>A <b>lithium-ion battery</b> stores lithium in the graphite anode when charged. On discharge, lithium atoms give up electrons (which go through your phone) and the Li⁺ ions travel through the electrolyte into a metal-oxide cathode; charging reverses this. The large potential difference gives about 3.7 V per cell. A <b>fuel cell</b> is a galvanic cell continuously supplied with fuel, usually H₂, which is oxidised at the anode while O₂ is reduced at the cathode.</p>
<p><b>Corrosion</b> is unwanted galvanic chemistry. Iron is oxidised where it is exposed, while oxygen dissolved in water is reduced nearby, and rust forms. Ways to stop it follow directly from the potentials: paint or plastic to keep out water and oxygen; <b>galvanising</b>, coating iron with zinc, which has a lower reduction potential and is oxidised instead (a "sacrificial anode"); or connecting a ship's hull to blocks of magnesium or zinc that corrode in its place.</p>

<h3>8. Redox in living cells</h3>
<p>Respiration is a controlled combustion. Glucose's electrons are not passed straight to oxygen, which would release the energy all at once as heat. They are carried by NADH and FADH₂ to the <b>electron transport chain</b> in mitochondria, a series of proteins with steadily rising reduction potentials (from about −0.32 V for NADH to +0.82 V for O₂). At each downhill step, some of the free energy is used to pump protons across a membrane, and those protons flowing back drive the synthesis of ATP. Photosynthesis runs the chain in reverse, using light energy to push electrons uphill from water to make sugars.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: oxidation states</b><p>Find the oxidation state of Mn in MnO₄⁻ and of Cr in Cr₂O₇²⁻.</p>
<p>MnO₄⁻: $x+4(-2)=-1$, so $x=+7$. Cr₂O₇²⁻: $2x+7(-2)=-2$, so $x=+6$. Both metals are in high oxidation states, which makes permanganate and dichromate strong oxidising agents: they readily accept electrons to fall to Mn²⁺ and Cr³⁺.</p></div>

<div class="ex"><b>Example 2: balancing in acid</b><p>Balance MnO₄⁻ + Fe²⁺ → Mn²⁺ + Fe³⁺ in acidic solution.</p>
<p>Reduction: MnO₄⁻ → Mn²⁺. Add 4 H₂O on the right for oxygen, 8 H⁺ on the left for hydrogen. Charge: left $-1+8=+7$, right $+2$; add 5e⁻ on the left: MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O. Oxidation: Fe²⁺ → Fe³⁺ + e⁻, multiplied by 5. Sum: MnO₄⁻ + 8H⁺ + 5Fe²⁺ → Mn²⁺ + 5Fe³⁺ + 4H₂O. Check charge: left $-1+8+10=+17$; right $+2+15=+17$ ✓.</p></div>

<div class="ex"><b>Example 3: electroplating time</b><p>How long does it take to deposit 1.00 g of copper from Cu²⁺ at 2.0 A?</p>
<p>Moles of Cu: $\frac{1.00}{63.55}=0.01574$. Each needs 2 electrons: charge $=0.01574\times2\times96{,}485=3037$ C. Time $=\frac{3037}{2.0}=1519$ s, about 25 minutes.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Mixing up the agents.</b> The oxidising agent is reduced; the reducing agent is oxidised.</p>
<p><b>Multiplying $E^\circ$ by the coefficients.</b> Potentials are per electron (intensive); do not scale them when you multiply a half-reaction. $\Delta G$ does scale, through $n$.</p>
<p><b>Getting anode and cathode backwards.</b> Oxidation at the anode, reduction at the cathode, in both galvanic and electrolytic cells ("an ox", "red cat").</p>
<p><b>Forgetting the salt bridge's role.</b> It completes the circuit with moving ions; electrons do not travel through the solution.</p>
<p><b>Treating oxidation states as real charges.</b> They are bookkeeping; carbon in CO₂ does not carry a +4 charge.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why must oxidation and reduction always occur together?</li>
<li>In a galvanic cell, why do electrons flow from the half with the lower reduction potential to the higher?</li>
<li>Derive the Nernst equation from $\Delta G=\Delta G^\circ+RT\ln Q$.</li>
<li>Why does zinc coating protect iron even where the coating is scratched?</li>
<li>Why does respiration pass electrons through many steps instead of straight to oxygen?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What is the oxidation state of Mn in MnO₄⁻ and of Cr in Cr₂O₇²⁻?</p><details><summary>Show solution</summary><p>Mn: $x-8=-1\Rightarrow+7$. Cr: $2x-14=-2\Rightarrow+6$.</p></details></div>
<div class="prob"><p>Zn²⁺/Zn is −0.76 V, Cu²⁺/Cu is +0.34 V. What is the cell voltage, and which is the anode?</p><details><summary>Show solution</summary><p>1.10 V; zinc is oxidised (anode).</p></details></div>
<div class="prob"><p>Balance in acid: MnO₄⁻ + Fe²⁺ → Mn²⁺ + Fe³⁺.</p><details><summary>Show solution</summary><p>MnO₄⁻ + 8H⁺ + 5e⁻ → Mn²⁺ + 4H₂O; 5Fe²⁺ → 5Fe³⁺ + 5e⁻. Sum: MnO₄⁻ + 8H⁺ + 5Fe²⁺ → Mn²⁺ + 5Fe³⁺ + 4H₂O.</p></details></div>
<div class="prob"><p>How long does it take to deposit 1.00 g of copper from Cu²⁺ at 2.0 A?</p><details><summary>Show solution</summary><p>0.01574 mol × 2 × 96,485 = 3037 C; 1519 s ≈ 25 min.</p></details></div>
<div class="prob"><p>Find the oxidation state of carbon in CH₃OH, HCHO (formaldehyde) and HCOOH (formic acid).</p><details><summary>Show solution</summary><p>CH₃OH: $x+4(+1)-2=0$, $x=-2$. HCHO: $x+2-2=0$, $x=0$. HCOOH: $x+2-4=0$, $x=+2$. Each step is an oxidation, ending at CO₂ (+4).</p></details></div>
<div class="prob"><p>Calculate $\Delta G^\circ$ for the zinc–copper cell. Is it spontaneous?</p><details><summary>Show solution</summary><p>$\Delta G^\circ=-nFE^\circ=-2\times96{,}485\times1.10=-212$ kJ/mol. Negative, so spontaneous.</p></details></div>
<div class="prob"><p>Ag⁺/Ag is +0.80 V. Will silver metal dissolve in 1 M Cu²⁺ solution?</p><details><summary>Show solution</summary><p>For Ag to be oxidised by Cu²⁺: $E^\circ_{\text{cell}}=0.34-0.80=-0.46$ V. Negative: no. The reverse happens: copper metal reduces Ag⁺ and becomes coated in silver.</p></details></div>
<div class="prob"><p>A zinc–copper cell has [Zn²⁺] = 1.0 M and [Cu²⁺] = 0.010 M. What is its voltage at 25 °C?</p><details><summary>Show solution</summary><p>Zn + Cu²⁺ → Zn²⁺ + Cu, $Q=\frac{[\text{Zn}^{2+}]}{[\text{Cu}^{2+}]}=100$, $n=2$. $E=1.10-\frac{0.0592}{2}\log100=1.10-0.059=1.04$ V.</p></details></div>
</div>
''', ['d3-8', 'd2-13'])
