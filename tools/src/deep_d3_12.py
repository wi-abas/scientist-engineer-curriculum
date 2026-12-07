L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-12', 'Foundation', r'''
<p>A litre of air at room temperature and a litre of helium, or of carbon dioxide, or of steam at the same temperature and pressure, all contain almost exactly the same number of molecules: about $2.5\times10^{22}$. That is strange. Carbon dioxide molecules are eleven times heavier than helium atoms and very different in shape, yet they take up the same room per molecule. The reason is that a gas is mostly empty space: the molecules are tiny compared with the distances between them, so their size hardly matters. All that counts is how many there are and how fast they move. This one fact explains why a single law, $PV=nRT$, describes every gas, and from it follow breathing, diving, weather balloons and pressure cookers.</p>

<h2>Core ideas</h2>

<h3>1. The ideal gas law and where its parts come from</h3>
<p>Four quantities describe a sample of gas: pressure $P$, volume $V$, temperature $T$ and amount $n$ (in moles). Experiments in the 17th to 19th centuries found how each pair is related when the others are held fixed.</p>
<p>The four classic results are:</p>
<ul>
<li><b>Boyle:</b> at fixed $T$ and $n$, $PV$ is constant. Halve the volume and the pressure doubles.</li>
<li><b>Charles:</b> at fixed $P$ and $n$, $V\propto T$ (in kelvin). A balloon shrinks in the freezer.</li>
<li><b>Gay-Lussac:</b> at fixed $V$ and $n$, $P\propto T$. Tyre pressure rises on a hot day.</li>
<li><b>Avogadro:</b> at fixed $P$ and $T$, $V\propto n$. Equal volumes hold equal numbers of molecules, the observation in the opening paragraph.</li>
</ul>
<p>All four are captured by one equation, the <b>ideal gas law</b>:</p>
$$PV=nRT,\qquad R=8.314\ \text{J/(mol·K)}=0.08206\ \text{L·atm/(mol·K)}.$$
<p>Temperature must be in kelvin (kelvin = degrees Celsius + 273.15), because the laws are proportions that only work from absolute zero. At 0 °C and 1 atm, one mole occupies 22.4 L; at 25 °C, 24.5 L. The figure shows Boyle's curves at three temperatures.</p>

<h3>2. Why the law holds: molecules in motion</h3>
<p>The <b>kinetic molecular theory</b> explains the law from a simple picture: a gas is a huge number of tiny particles in rapid random motion, with negligible volume, no attractions between them, and perfectly elastic collisions.</p>
<p><b>Where pressure comes from.</b> Each time a molecule hits a wall, it bounces back and its momentum reverses, so it pushes on the wall. Pressure is the total push per unit area from billions of such impacts per second. Halve the volume, and each molecule hits the walls twice as often (it has half as far to travel between hits), so the pressure doubles: that is Boyle's law.</p>
<p><b>What temperature is.</b> Working through the momentum changes gives $PV=\frac13Nm\overline{v^2}$, where $N$ is the number of molecules and $\overline{v^2}$ their mean squared speed. Comparing with $PV=nRT$ shows that the average kinetic energy of a molecule is</p>
$$\overline{E_k}=\tfrac12m\overline{v^2}=\tfrac32k_BT,$$
<p>where $k_B=\frac{R}{N_A}$ is Boltzmann's constant. Temperature <em>is</em> the average kinetic energy of the molecules. At absolute zero, classical motion would stop. Heat a gas at fixed volume and molecules move faster and hit harder and more often: pressure rises (Gay-Lussac).</p>
<p><b>Speeds.</b> Rearranging, the root-mean-square speed is $v_{\text{rms}}=\sqrt{\frac{3RT}{M}}$ ($M$ in kg/mol). At the same temperature all gases have the same average kinetic energy, so lighter molecules move faster. Nitrogen at room temperature: about 515 m/s, faster than sound. Hydrogen: about 1900 m/s. This also gives <b>Graham's law</b>: the rate at which a gas leaks through a tiny hole (effusion) is proportional to $\frac1{\sqrt M}$. It was used in the 1940s to separate uranium-235 from the slightly heavier uranium-238 as gaseous UF₆, over thousands of stages.</p>

<h3>3. Mixtures: partial pressures</h3>
<p>Since gas molecules hardly interact, each gas in a mixture behaves as if the others were not there. Its <b>partial pressure</b> is the pressure it would exert alone, and <b>Dalton's law</b> says the partial pressures add up to the total. Each gas's share equals its mole fraction $x_i$: $P_i=x_iP_{\text{total}}$.</p>
<p>Air is 21% oxygen, so at sea level (1 atm) $P_{\text{O}_2}\approx0.21$ atm. On the summit of Everest the total pressure is about 0.33 atm, and $P_{\text{O}_2}$ only 0.07 atm: still 21% oxygen, but a third as many oxygen molecules per breath. Gas exchange in the lungs works by partial pressure differences: oxygen moves from alveoli (about 0.13 atm) into blood arriving at about 0.05 atm.</p>

<h3>4. Real gases: when the ideal picture fails</h3>
<p>The two assumptions, no molecular volume and no attraction, fail when molecules are crowded together: at high pressure or low temperature. Attraction makes molecules hit the walls a little less hard, lowering the pressure below the ideal value; their own volume reduces the free space. The <b>van der Waals equation</b> corrects both:</p>
$$\left(P+\frac{an^2}{V^2}\right)(V-nb)=nRT,$$
<p>where $a$ measures attraction and $b$ the volume per mole of molecules. Gases with strong attractions (water, ammonia) have large $a$. If attractions were truly zero, gases could never liquefy; real gases do, which is the most dramatic failure of the ideal law.</p>

<h3>5. States of matter: a contest between attraction and motion</h3>
<p>Whether a substance is a solid, liquid or gas depends on a contest between intermolecular attraction, which pulls molecules together, and thermal energy ($\sim k_BT$ per molecule), which scatters them. In a <b>solid</b>, attraction wins: molecules vibrate about fixed positions. In a <b>liquid</b>, they are still touching but have enough energy to slide past each other. In a <b>gas</b>, thermal energy wins and molecules fly apart.</p>
<p>During a phase change, added heat goes into overcoming attractions instead of raising the temperature, which is why ice water stays at 0 °C until all the ice is melted. That heat is the <b>latent heat</b>: 6.0 kJ/mol to melt ice and 40.7 kJ/mol to boil water; boiling requires pulling molecules fully apart, so it takes much more.</p>

<h3>6. Vapour pressure, boiling and phase diagrams</h3>
<p>Even below its boiling point, some molecules at a liquid's surface have enough energy to escape. In a closed container, escape and recapture reach a balance; the pressure of the vapour then is the <b>vapour pressure</b>. Since escaping requires energy above a threshold, vapour pressure rises steeply (exponentially) with temperature, as the <b>Clausius–Clapeyron equation</b> describes, for the same reason reaction rates rise with temperature.</p>
<p>A liquid <b>boils</b> when its vapour pressure equals the pressure above it, so bubbles of vapour can form inside it. At sea level water's vapour pressure reaches 1 atm at 100 °C. On Everest, at 0.33 atm, it boils at about 70 °C, too cool to cook pasta properly. A pressure cooker raises the pressure to about 2 atm, so water boils near 120 °C and food cooks faster.</p>
<p>A <b>phase diagram</b> maps which phase is stable at each pressure and temperature. Lines mark where two phases coexist. At the <b>triple point</b> all three coexist. Above the <b>critical point</b>, liquid and gas merge into a <b>supercritical fluid</b> that flows like a gas but dissolves things like a liquid; supercritical CO₂ is used to decaffeinate coffee. Water's solid–liquid line tilts slightly backwards, because ice is less dense than water: squeezing ice favours the denser liquid, so pressure lowers the melting point.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: volume of a gas</b><p>What volume do 2.0 mol of gas occupy at 25 °C and 1.0 atm?</p>
<p>$V=\frac{nRT}{P}=\frac{2.0\times0.08206\times298}{1.0}=48.9$ L.</p></div>

<div class="ex"><b>Example 2: a diver's oxygen</b><p>At 30 m depth the total pressure is 4.0 atm. What is the partial pressure of oxygen in the air a diver breathes?</p>
<p>$P_{\text{O}_2}=0.21\times4.0=0.84$ atm, four times the surface value. Above about 1.4 atm, oxygen becomes toxic to the nervous system, which limits how deep divers can go on oxygen-enriched mixtures.</p></div>

<div class="ex"><b>Example 3: molecular speed</b><p>Find the rms speed of O₂ molecules at 37 °C.</p>
<p>$v_{\text{rms}}=\sqrt{\frac{3RT}{M}}=\sqrt{\frac{3\times8.314\times310}{0.032}}=492$ m/s. Note $M$ in kg/mol so the units come out in m/s.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Using Celsius.</b> Doubling from 10 °C to 20 °C does not double the volume; 283 K to 293 K is a 3.5% increase.</p>
<p><b>Mixing units of $R$.</b> Use 0.08206 with L and atm, 8.314 with m³ and Pa (or with energy in J).</p>
<p><b>Thinking heavier gases have more kinetic energy.</b> At the same temperature all gases have the same average kinetic energy; heavier ones move more slowly.</p>
<p><b>Assuming temperature rises during boiling.</b> Added heat goes into the phase change; temperature stays constant.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does the ideal gas law apply to every gas, whatever its molecules?</li>
<li>Explain Boyle's law in terms of molecular collisions with the walls.</li>
<li>What is temperature, at the molecular level?</li>
<li>Why does water boil at a lower temperature on a mountain?</li>
<li>When and why does the ideal gas law fail?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What is the volume of 2.0 mol of gas at 25 °C and 1 atm?</p><details><summary>Show solution</summary><p>$2\times0.08206\times298/1=48.9$ L.</p></details></div>
<div class="prob"><p>A scuba tank holds 12 L at 200 atm. What volume of air at 1 atm is that (same T)?</p><details><summary>Show solution</summary><p>$P_1V_1=P_2V_2$: 2400 L.</p></details></div>
<div class="prob"><p>A diver at 30 m (4 atm total) breathes air. What is $P_{O_2}$?</p><details><summary>Show solution</summary><p>0.84 atm. (Above about 1.4 atm oxygen becomes toxic, which limits depth on enriched mixtures.)</p></details></div>
<div class="prob"><p>Which effuses faster, He or CO₂, and by how much?</p><details><summary>Show solution</summary><p>He, by $\sqrt{44/4}=3.3$ times.</p></details></div>
<div class="prob"><p>A tyre is at 2.2 atm at 15 °C. After driving it warms to 45 °C. New pressure (volume fixed)?</p><details><summary>Show solution</summary><p>$P_2=P_1\frac{T_2}{T_1}=2.2\times\frac{318}{288}=2.43$ atm.</p></details></div>
<div class="prob"><p>How many moles of air are in a 4.0 L breath at 37 °C and 1.0 atm? How many O₂ molecules?</p><details><summary>Show solution</summary><p>$n=\frac{PV}{RT}=\frac{4.0}{0.08206\times310}=0.157$ mol. O₂: $0.21\times0.157\times6.022\times10^{23}=2.0\times10^{22}$ molecules.</p></details></div>
<div class="prob"><p>By what factor must the kelvin temperature increase to double the rms speed of a gas?</p><details><summary>Show solution</summary><p>$v\propto\sqrt T$, so by a factor of 4 (e.g. 300 K to 1200 K).</p></details></div>
<div class="prob"><p>A gas sample has mass 1.25 g, volume 1.00 L, at 0 °C and 1.00 atm. Find its molar mass and suggest an identity.</p><details><summary>Show solution</summary><p>$n=\frac{1.00}{0.08206\times273}=0.0446$ mol; $M=\frac{1.25}{0.0446}=28.0$ g/mol: N₂ (or CO).</p></details></div>
</div>
''', ['d3-5', 'd2-12'])
