L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-7', 'Core', r'''
<p>Where does the mass of a tree come from? In the 1640s Jan Baptist van Helmont grew a willow in a weighed pot of soil for five years, adding only rainwater. The tree gained about 74 kg; the soil lost about 60 grams. He concluded the tree was made of water. He was half right. Most of a tree's dry mass is carbon, and that carbon came out of the air, as carbon dioxide, a gas making up just 0.04% of the atmosphere. The tree used sunlight to pull CO₂ apart and rebuild it into sugar, giving off oxygen as waste. Nearly all the food energy in every ecosystem, the oxygen you breathe and the carbon in your body passed through this process. This lesson shows how a leaf turns light into chemical energy, why it needs two separate light-driven pumps, and why it is so inefficient.</p>

<h2>Core ideas</h2>

<h3>1. The overall reaction, and where it happens</h3>
<p>Photosynthesis runs respiration in reverse, using light to supply the energy that respiration releases.</p>
$$6\,\text{CO}_2+6\,\text{H}_2\text{O}\xrightarrow{\text{light}}\text{C}_6\text{H}_{12}\text{O}_6+6\,\text{O}_2,\qquad\Delta G^{\circ\prime}\approx+2870\text{ kJ/mol}.$$
<p>It happens in <b>chloroplasts</b>, organelles descended from photosynthetic bacteria. Inside each is a stack of flattened membrane sacs, the <b>thylakoids</b>, surrounded by fluid called the <b>stroma</b>. The work divides in two. The <b>light reactions</b>, in the thylakoid membranes, capture light and use it to make two energy carriers, ATP and NADPH, splitting water and releasing oxygen as a by-product. The <b>Calvin cycle</b>, in the stroma, spends that ATP and NADPH to turn CO₂ into sugar. Think of the first as charging batteries and the second as spending them.</p>

<h3>2. Catching light</h3>
<p>Light comes in packets called <b>photons</b>, each with energy $E=\frac{hc}{\lambda}$, where $\lambda$ is the wavelength, $h$ is Planck's constant and $c$ is the speed of light. For red light at 680 nm, one photon carries $\frac{6.63\times10^{-34}\times3.0\times10^8}{680\times10^{-9}}=2.9\times10^{-19}$ J, or 176 kJ per mole of photons. That is more than enough to break a chemical bond, if it can be harnessed.</p>
<p>The pigment <b>chlorophyll</b> absorbs blue and red light strongly but green poorly; the green is reflected and transmitted, which is why leaves look green. Helper pigments called carotenoids absorb some blue-green light and protect against damage from excess light. Pigments are packed into <b>antenna complexes</b>, hundreds of molecules per reaction centre. A photon absorbed anywhere in the antenna is passed as excitation energy from pigment to pigment, within a trillionth of a second, to a special pair of chlorophylls in a <b>reaction centre</b>. There, the energy kicks an electron out to a neighbouring acceptor. Light energy has become a separated charge: chemistry can begin.</p>

<h3>3. Two photosystems in series: the Z-scheme</h3>
<p>The goal of the light reactions is to take electrons from water and give them to NADP⁺, making NADPH. That is steeply uphill. On the redox scale, water/oxygen sits at $+0.82$ V (electrons are held tightly) and NADP⁺/NADPH at $-0.32$ V (electrons are given away easily). Lifting electrons through 1.14 V, and pumping protons along the way, needs more energy than one red photon can deliver per electron with the losses involved. So plants use two light-driven steps in a row, like two pumps in series.</p>
<ol>
<li><b>Photosystem II</b> absorbs a photon and sends an excited electron off. It replaces that electron by pulling one from water. Its manganese-containing cluster collects four positive charges, one photon at a time, and then splits two water molecules at once: $2\text{H}_2\text{O}\to\text{O}_2+4\text{H}^++4e^-$. This is where all the oxygen in the air comes from.</li>
<li>The electron flows downhill through a chain of carriers (plastoquinone, the cytochrome b₆f complex and plastocyanin). As in mitochondria, the energy released pumps protons into the thylakoid space.</li>
<li><b>Photosystem I</b> absorbs a second photon and lifts the electron high enough to reduce NADP⁺ to NADPH.</li>
</ol>
<p>Drawn on a redox scale, the path goes up, down, then up again, like a letter Z lying on its side: the <b>Z-scheme</b>. The count: each electron needs two photons (one at each photosystem). Making one O₂ moves four electrons, so it takes 8 photons.</p>
<!--fig-->

<h3>4. Making ATP: the same turbine as mitochondria</h3>
<p>Water splitting releases protons inside the thylakoid, and the electron chain pumps more in. The thylakoid interior becomes acidic, about pH 5 against 8 in the stroma: a 1000-fold difference in proton concentration. Protons flow back out through <b>ATP synthase</b>, the same rotary motor found in mitochondria, making ATP in the stroma where the Calvin cycle needs it. This is chemiosmosis again, an example of evolution reusing a good design.</p>

<h3>5. The Calvin cycle: building sugar from CO₂</h3>
<p>In the stroma, the enzyme <b>RuBisCO</b> attaches a CO₂ to a 5-carbon sugar called RuBP. The resulting 6-carbon compound immediately splits into two 3-carbon molecules. Using ATP and NADPH, these are reduced to a 3-carbon sugar, glyceraldehyde-3-phosphate (G3P). Here the energy from light is finally stored in carbon bonds.</p>
<p>Why a cycle? Because RuBP must be regenerated to accept the next CO₂. For every 3 CO₂ fixed, 6 G3P are made; 5 of them are rearranged back into 3 RuBP, and 1 G3P is the profit, exported to make glucose, sucrose (for transport around the plant) or starch (for storage). The cost per CO₂ fixed is 3 ATP and 2 NADPH, so one glucose (6 CO₂) costs 18 ATP and 12 NADPH.</p>
<!--fig-->

<h3>6. RuBisCO's flaw: photorespiration</h3>
<p>RuBisCO is probably the most abundant protein on Earth. One reason is that it is slow, fixing only about 3 CO₂ per second, so plants need a lot of it. Another is that it cannot fully tell CO₂ from O₂. Perhaps a quarter of the time in a typical C₃ plant (most plants, including wheat and rice), it grabs O₂ instead, producing a useless compound that the plant must spend energy to recycle, losing some already-fixed carbon as CO₂. This is <b>photorespiration</b>. It gets worse in heat, because RuBisCO's preference for CO₂ falls and less CO₂ dissolves in warm water. Why such a flaw? RuBisCO evolved over 3 billion years ago, when the air had lots of CO₂ and almost no O₂; telling them apart did not matter then. Since then, the trade-off between speed and selectivity seems to have left little room to improve it.</p>

<h3>7. C₄ and CAM: CO₂ pumps</h3>
<p>Some plants evolved ways to concentrate CO₂ around RuBisCO, so O₂ loses the competition. <b>C₄ plants</b> (maize, sugarcane) first capture CO₂ in outer leaf cells with a different enzyme that ignores O₂, forming a 4-carbon acid. This is shuttled to inner bundle-sheath cells, where it releases CO₂ at high concentration around RuBisCO. The pump costs extra ATP, but in hot, bright conditions it pays off. <b>CAM plants</b> (cacti, pineapple) separate the steps in time instead of space: they open their pores (stomata) only at night, when it is cool and less water is lost, store CO₂ as acid, and release it to RuBisCO during the day with the pores closed. Engineering C₄ features into rice is a major research effort, because it could raise yields substantially.</p>

<h3>8. Why photosynthesis is inefficient</h3>
<p>Each CO₂ needs 8 photons. At 176 kJ per mole of red photons, that is 1408 kJ of light per mole of CO₂, or 8450 kJ per glucose, which stores 2870 kJ: about 34% at best, even for ideal red light. Real losses pile up: only about 45% of sunlight is at wavelengths chlorophyll can use; blue photons carry extra energy that is lost as heat; leaves reflect some light; photorespiration and the plant's own respiration consume more; and in bright sunlight the system saturates. The theoretical maximum for converting full sunlight into plant mass is about 4.6% for C₃ plants and 6% for C₄. Typical crops achieve 1–2% over a season. Solar panels reach about 20%, but cannot make food.</p>
<!--fig-->

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: photons per glucose</b><p>How many photons does it take to make one molecule of glucose, and how much ATP and NADPH?</p>
<p>Glucose needs 6 CO₂ fixed. Each CO₂ needs 4 electrons moved from water to NADP⁺ (making 2 NADPH), and each electron needs 2 photons: 8 photons per CO₂, so 48 photons per glucose. ATP and NADPH: 6 × 3 = 18 ATP and 6 × 2 = 12 NADPH. (Linear electron flow makes slightly too little ATP for this ratio, so plants also run a side loop around photosystem I that pumps protons without making NADPH, topping up the ATP.)</p></div>

<div class="ex"><b>Example 2: how much CO₂ does a tree remove?</b><p>A tree adds 10 kg of dry wood in a year. Wood is mostly cellulose, about 44% carbon by mass. How much CO₂ did it take from the air?</p>
<p>Carbon: 0.44 × 10 = 4.4 kg. Each 12 g of carbon comes from 44 g of CO₂, so CO₂ $=4.4\times\frac{44}{12}\approx16$ kg. For comparison, burning one litre of petrol releases about 2.3 kg of CO₂, so the tree's year of growth offsets about 7 litres. This is why forests matter for the carbon budget, and also why planting trees alone cannot offset fossil fuel use.</p></div>

<div class="ex"><b>Example 3: tracing the oxygen</b><p>In 1941 researchers gave algae water containing the heavy isotope ¹⁸O. Where did the label appear, and what did that prove?</p>
<p>The ¹⁸O appeared in the released O₂, not in the sugar. So the oxygen comes from splitting water, not from CO₂. The oxygen atoms of CO₂ end up in the sugar and in new water molecules. This is why the balanced equation is sometimes written with 12 H₂O on the left and 6 H₂O on the right: all 12 oxygen atoms of the released 6 O₂ come from water.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking the oxygen comes from CO₂.</b> It comes from water, split by photosystem II.</p>
<p><b>Calling the Calvin cycle "the dark reactions".</b> It does not need light directly, but it runs in daylight, because it depends on ATP and NADPH from the light reactions, and several of its enzymes are switched on by light.</p>
<p><b>Thinking plants do not respire.</b> Plants respire all the time, day and night, in their mitochondria. In daylight, photosynthesis is usually faster, so there is a net uptake of CO₂.</p>
<p><b>Thinking leaves absorb green light best because they are green.</b> They look green because they absorb green light <em>least</em>.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does photosynthesis need two photosystems rather than one?</li>
<li>Why does a plant in sealed, bright conditions eventually stop fixing CO₂?</li>
<li>Why is photorespiration worse on hot days?</li>
<li>What job does the pH difference across the thylakoid membrane do?</li>
<li>How does a CAM plant save water, and what does it give up?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>In an experiment with ¹⁸O-labelled water, where does the label end up?</p><details><summary>Show solution</summary><p>In the released O₂, because water is split by photosystem II.</p></details></div>
<div class="prob"><p>How many ATP and NADPH are needed to make one glucose?</p><details><summary>Show solution</summary><p>6 CO₂ fixed at 3 ATP and 2 NADPH each: 18 ATP and 12 NADPH.</p></details></div>
<div class="prob"><p>Why are leaves green?</p><details><summary>Show solution</summary><p>Chlorophyll absorbs strongly in the blue and red but poorly in the green, which is reflected and transmitted.</p></details></div>
<div class="prob"><p>What is the energy of one mole of photons at 450 nm (blue)?</p><details><summary>Show solution</summary><p>$E=\frac{hc}{\lambda}N_A=\frac{6.63\times10^{-34}\times3.0\times10^8}{450\times10^{-9}}\times6.02\times10^{23}\approx266$ kJ/mol. Blue photons carry more energy than red, but the excess is lost as heat before reaching the reaction centre.</p></details></div>
<div class="prob"><p>How many photons are needed to release 1 mole of O₂?</p><details><summary>Show solution</summary><p>4 electrons per O₂ × 2 photons per electron = 8 moles of photons.</p></details></div>
<div class="prob"><p>A herbicide blocks electron flow from photosystem II to plastoquinone. What stops first: O₂ release, NADPH production or ATP production?</p><details><summary>Show solution</summary><p>All three stop together: water splitting cannot continue once photosystem II cannot pass its electrons on, and without electron flow there is neither NADPH nor proton pumping for ATP. (Such herbicides really exist and work this way.)</p></details></div>
<div class="prob"><p>Sunlight delivers about 1000 W/m² at noon. If a crop converts 1% into chemical energy, how much energy does 1 m² store per hour of such light?</p><details><summary>Show solution</summary><p>$10$ W × 3600 s = 36 kJ, about the energy in 2 g of sugar.</p></details></div>
<div class="prob"><p>Why does a C₄ plant such as maize outgrow a C₃ plant such as wheat in hot, sunny climates but not in cool ones?</p><details><summary>Show solution</summary><p>In heat, photorespiration in C₃ plants rises sharply, and the C₄ CO₂ pump avoids it. In cool conditions photorespiration is low, so the extra ATP cost of the C₄ pump is not worth paying.</p></details></div>
</div>
''', ['d4-6'])
