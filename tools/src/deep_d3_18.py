L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-18', 'Core', r'''
<p>Table salt (NaCl) melts at 801 °C. Magnesium oxide (MgO), which has exactly the same crystal structure, melts at 2852 °C and lines the inside of furnaces. Nitrogen gas makes up 78% of every breath, yet plants starve for nitrogen, and about half the nitrogen atoms in human bodies today were fixed by the energy-hungry Haber process. Mercury and lead are poisons at tiny doses, while magnesium and zinc are essential. Each of these facts has a simple explanation in <b>inorganic chemistry</b>, the chemistry of all the elements beyond the carbon-centred compounds of organic chemistry: metals, minerals, salts, catalysts and materials. It explains batteries, pigments, semiconductors and fertilisers, and the metals at the heart of enzymes and drugs. This lesson focuses on three explanatory tools, Coulomb's law for ionic solids, energy cycles, and the hard–soft acid–base idea, and then surveys where they matter.</p>

<h2>Core ideas</h2>

<h3>1. A quick tour of the main groups</h3>
<p>Position in the periodic table predicts most behaviour, because it fixes the number of outer electrons and how tightly they are held.</p>
<ul><li><b>Groups 1–2</b> (Na, K, Mg, Ca): one or two loosely held electrons, easily lost, so these metals are reactive and form ionic compounds. Na⁺, K⁺, Mg²⁺ and Ca²⁺ carry nerve signals, trigger muscle contraction and build bone.</li>
<li><b>Boron and aluminium</b>: only three outer electrons, so compounds like BF₃ and AlCl₃ have an empty orbital and eagerly accept electron pairs (Lewis acids).</li>
<li><b>Carbon group</b>: silicon (chips; silicates make up most of Earth's crust), tin, lead.</li>
<li><b>Nitrogen group</b>: N₂ has a triple bond of 945 kJ/mol, among the strongest known; phosphorus forms the phosphates of DNA, ATP, bone and fertiliser.</li>
<li><b>Oxygen group</b>: oxides everywhere; sulfuric acid is the most-produced industrial chemical.</li>
<li><b>Halogens</b>: one electron short of a full shell, so strong oxidisers; chlorine disinfects water, fluoride hardens tooth enamel.</li>
<li><b>Noble gases</b>: full shells, mostly inert, though xenon forms some compounds with fluorine and oxygen.</li></ul>
<p>Nitrogen's inertness has a clear cause. Breaking N₂ requires 945 kJ/mol, and its filled bonding orbitals are low in energy while its empty ones are high, so it neither donates nor accepts electrons readily. Nitrogenase enzymes and the Haber process (iron catalyst, about 450 °C and 200 atmospheres) are the only large-scale ways to break it.</p>

<h3>2. Ionic solids and lattice energy</h3>
<p>An ionic solid is a regular lattice of positive and negative ions; common arrangements are rock salt (NaCl, MgO), caesium chloride, fluorite (CaF₂) and perovskite. Which one forms depends mostly on the size ratio of the ions, since larger cations can fit more anions around them. The <b>lattice energy</b> is the energy released when gaseous ions come together to form the solid. Its size comes from Coulomb's law: the attraction between two ions is proportional to $\frac{q_+q_-}{r}$, where $r$ is the distance between their centres.</p>
<p>Compare NaCl and MgO, which have the same structure. The charges multiply to $1\times1=1$ for NaCl and $2\times2=4$ for MgO. The ion separations are 2.83 Å and 2.11 Å. So the predicted ratio is $4\times\frac{2.83}{2.11}=5.4$. Measured lattice energies: about 787 kJ/mol for NaCl and about 3800 for MgO, a ratio of 4.8. The simple Coulomb estimate captures most of the difference, and it explains the melting points from the opening: a lattice five times more strongly bound needs much more thermal energy to break up. Higher charges and smaller ions mean stronger lattices, higher melting points and, often, lower solubility.</p>

<h3>3. Energy cycles: measuring what you cannot measure directly</h3>
<p>You cannot directly measure the energy of assembling gaseous ions into a crystal. But enthalpy is a state function (Hess's law), so you can go round a cycle of steps you <em>can</em> measure. For NaCl, forming the solid from sodium metal and chlorine gas releases 411 kJ/mol. The alternative route: vaporise sodium (+107 kJ), ionise it (+496), split half a mole of Cl₂ (+122), add an electron to Cl (−349), then combine the gaseous ions (lattice step, $U$). Both routes must give the same total:</p>
$$-411=107+496+122-349+U\quad\Rightarrow\quad U=-787\text{ kJ/mol}.$$
<p>This <b>Born–Haber cycle</b> shows something surprising: making Na⁺ and Cl⁻ from atoms costs a net $496-349=+147$ kJ/mol. Ionic compounds are not stable because atoms "want" to lose or gain electrons; they are stable because the lattice energy repays that cost several times over.</p>

<h3>4. Transition metals in brief</h3>
<p>Elements in the d block have partly filled d orbitals close in energy to their outer s orbitals. That gives them several stable oxidation states (iron as Fe²⁺ and Fe³⁺; manganese from +2 to +7), coloured compounds, magnetism and catalytic activity: they can lend and borrow electrons easily. How surrounding molecules split the d-orbital energies (crystal field theory) is the subject of the coordination chemistry lesson.</p>

<h3>5. Beyond Brønsted: Lewis acids and the hard–soft principle</h3>
<p>A <b>Lewis acid</b> accepts an electron pair (BF₃, AlCl₃, any metal ion); a <b>Lewis base</b> donates one. That broadens "acid" far beyond proton donors. Which acids prefer which bases? The <b>hard–soft acid–base (HSAB)</b> principle sorts them by how easily their electron clouds deform (polarisability):</p>
<ul><li><b>Hard</b> acids are small and highly charged, with tightly held electrons: H⁺, Mg²⁺, Ca²⁺, Al³⁺. Hard bases are small, electronegative donors: F⁻, oxygen (water, hydroxide, carboxylate, phosphate).</li>
<li><b>Soft</b> acids are large, low-charged and polarisable: Hg²⁺, Pb²⁺, Cd²⁺, Pt²⁺, Ag⁺. Soft bases are large, polarisable donors: sulfur (thiols, sulfide), iodide.</li></ul>
<p>Hard prefers hard, soft prefers soft. Why? Hard–hard pairs bond mainly through charge attraction, which is strongest for small, compact ions. Soft–soft pairs bond with substantial covalent character, which needs electron clouds that can overlap and share. This explains a lot of biology. Enzymes use Mg²⁺ and Ca²⁺ with oxygen donors (phosphates, carboxylates). Mercury and lead are toxic because, as soft acids, they bind tightly to soft sulfur in the thiol groups of cysteine residues, disabling enzymes. Chelation therapy uses sulfur-containing drugs to grab them back out.</p>

<h3>6. Inorganic chemistry in living things and materials</h3>
<p>About a third of proteins need a metal: iron carries oxygen in haemoglobin and electrons in cytochromes; zinc holds the shape of zinc-finger proteins and drives carbonic anhydrase, one of the fastest enzymes; copper serves in oxidases; magnesium partners every ATP and sits at the centre of chlorophyll; molybdenum and iron fix nitrogen in nitrogenase. Metal-based drugs include cisplatin (cancer), lithium (bipolar disorder), gadolinium complexes (MRI contrast) and technetium-99m (imaging).</p>
<p>In materials, inorganic solids do much of the work: zeolites (aluminosilicates with molecule-sized pores) catalyse oil refining; metal oxides such as LiCoO₂ and LiFePO₄ store lithium in battery cathodes; perovskites absorb sunlight in new solar cells; ceramics withstand heat; and metal–organic frameworks (MOFs), porous crystals of metal ions linked by organic struts, capture gases such as CO₂ (Nobel Prize in Chemistry 2025).</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: ranking lattice energies</b><p>Rank NaF, NaCl and MgO by lattice energy. (Separations: NaF 2.31 Å, NaCl 2.83 Å, MgO 2.11 Å.)</p>
<p>Use $\frac{q_+q_-}{r}$: NaF $\frac{1}{2.31}=0.43$; NaCl $\frac{1}{2.83}=0.35$; MgO $\frac{4}{2.11}=1.90$. So MgO ≫ NaF &gt; NaCl. Measured: about 3800, 930 and 787 kJ/mol. Charge matters far more than size.</p></div>

<div class="ex"><b>Example 2: a Born–Haber cycle</b><p>For KCl: formation −437 kJ/mol, K sublimation +89, K ionisation +419, ½Cl₂ dissociation +122, Cl electron affinity −349. Find the lattice energy.</p>
<p>$U=-437-(89+419+122-349)=-437-281=-718$ kJ/mol. Smaller than NaCl's because K⁺ is larger, so the ions sit farther apart.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking atoms "want" a full shell.</b> Forming isolated ions costs energy; the lattice energy (or hydration energy in solution) pays for it.</p>
<p><b>Forgetting sign conventions in Born–Haber cycles.</b> Energy released is negative; write every step with its sign and check that both routes sum to the same total.</p>
<p><b>Using HSAB as a strict law.</b> It is a useful tendency, not a quantitative rule; charge and size still matter.</p>
<p><b>Assuming unreactive means unstable.</b> N₂ is unreactive because its bond is strong and its orbitals are poorly placed, not because of thermodynamics alone.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does MgO have a much higher lattice energy than NaCl?</li>
<li>Explain how a Born–Haber cycle uses Hess's law to find a quantity that cannot be measured directly.</li>
<li>Why is forming Na⁺ and Cl⁻ from atoms uphill in energy, yet NaCl is stable?</li>
<li>Explain the HSAB principle and use it to explain mercury toxicity.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Which has the higher lattice energy, NaCl or MgO? Why?</p><details><summary>Show solution</summary><p>MgO: charges 2+/2− versus 1+/1− quadruple the Coulomb attraction, and the ions are closer.</p></details></div>
<div class="prob"><p>Why is mercury toxic, in terms of HSAB?</p><details><summary>Show solution</summary><p>Hg²⁺ is a soft acid that binds tightly to soft sulfur (thiol) groups in enzymes, disrupting their function.</p></details></div>
<div class="prob"><p>Why is N₂ so unreactive?</p><details><summary>Show solution</summary><p>Its triple bond (945 kJ/mol) is among the strongest known, and its filled orbitals are low in energy while its empty ones are high, making it a poor electron donor and acceptor.</p></details></div>
<div class="prob"><p>Predict which melts higher: CaO or KCl. Explain.</p><details><summary>Show solution</summary><p>CaO: charges 2+/2− give about four times the Coulomb attraction of 1+/1−. (CaO melts at about 2600 °C, KCl at 770 °C.)</p></details></div>
<div class="prob"><p>Use the Born–Haber data for NaCl (formation −411, Na sublimation +107, ionisation +496, ½Cl₂ +122, electron affinity −349 kJ/mol) to find the lattice energy.</p><details><summary>Show solution</summary><p>$U=-411-(107+496+122-349)=-787$ kJ/mol.</p></details></div>
<div class="prob"><p>Classify as hard or soft: Al³⁺, Ag⁺, F⁻, I⁻, Ca²⁺, SH⁻.</p><details><summary>Show solution</summary><p>Hard: Al³⁺, F⁻, Ca²⁺. Soft: Ag⁺, I⁻, SH⁻.</p></details></div>
<div class="prob"><p>Why is AlCl₃ a Lewis acid?</p><details><summary>Show solution</summary><p>Aluminium has only three valence electrons, so in AlCl₃ it has six electrons around it and an empty orbital that can accept a lone pair (for example from Cl⁻, forming AlCl₄⁻).</p></details></div>
<div class="prob"><p>Lattice energy depends on $\frac{q_+q_-}{r}$. By roughly what factor should the lattice energy of LiF (r = 2.01 Å) exceed that of KI (r = 3.53 Å)?</p><details><summary>Show solution</summary><p>$\frac{3.53}{2.01}=1.76$. Measured: about 1037 versus 649 kJ/mol, a ratio of 1.6.</p></details></div>
</div>
''', ['d3-2', 'd3-3'])
