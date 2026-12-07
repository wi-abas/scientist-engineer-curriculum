L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-39', 'Core', r'''
<p>No pump, however powerful, can suck water up a pipe more than about 10 metres. Suction works by lowering the pressure at the top, and once it reaches zero the 1 atmosphere of air pressure at the bottom can push a column of water only 10.3 m high. Yet a coast redwood lifts water over 100 m to its top leaves, every day, with no moving parts and no heart. How? The answer involves the stickiness of water molecules and the sun's energy evaporating water from leaves, and it is a good example of what this lesson is about: the physical and chemical logic behind how plants live and how living things interact in ecosystems. Plants capture almost all the energy that flows through life on land, and <b>ecology</b>, the study of how organisms interact with each other and their environment, explains how that energy and the nutrients that go with it are shared out. Both underpin agriculture, conservation, fisheries, climate science and the control of pests and disease.</p>

<h2>Core ideas</h2>

<h3>1. Energy enters through plants and leaks away at every step</h3>
<p>Plants, algae and some bacteria are <b>producers</b>: they use photosynthesis to turn light energy, carbon dioxide and water into sugars. Everything else, the <b>consumers</b>, gets its energy by eating producers or eating something that did. Each feeding level is called a <b>trophic level</b>. Only about 10% of the energy at one level ends up as body tissue at the next, so energy stacks up as a pyramid that narrows quickly.</p>
<p>Why so little? Follow a kilojoule of grass eaten by a cow. Much of the plant is never eaten (roots, tough stems). Of what is eaten, a lot passes through undigested. Of what is absorbed, most is burned in respiration to power the cow's muscles, heart and body temperature and is lost as heat. Only what is left becomes new cow. Warm-blooded animals spend so much on body heat that their efficiency is often only a few percent; cold-blooded ones do better. Starting with 10,000 kJ in plants, about 1,000 kJ reaches herbivores, 100 kJ reaches the animals that eat them and 10 kJ the next level. That is why food chains rarely have more than four or five links, why large predators are rare, and why it takes several times more cropland to feed people on meat than on plants directly.</p>
<p>Photosynthesis itself is not very efficient either: most crops store only about 1% of the sunlight falling on a field over a year as chemical energy. Much of the light is the wrong colour, falls on bare ground, or arrives faster than the leaves can use it, and the plant spends a good part of what it fixes on its own respiration.</p>

<h3>2. How a plant is built</h3>
<p><b>Roots</b> anchor the plant and absorb water and minerals; most land plants partner with fungi called <b>mycorrhizae</b>, whose thin threads reach far more soil than roots can and trade phosphorus and nitrogen for sugar. <b>Stems</b> support and transport. <b>Leaves</b> carry out photosynthesis; their surfaces are covered in a waxy layer that keeps water in, with tiny adjustable pores called <b>stomata</b> that let CO₂ in and, unavoidably, let water vapour out. Plant cells have a rigid wall of <b>cellulose</b>, a large water-filled <b>vacuole</b> whose pressure against the wall keeps soft tissues firm (a wilting plant has lost that pressure), and <b>chloroplasts</b>. Unlike animals, plants keep growing all their lives from zones of dividing cells called <b>meristems</b> at the tips of shoots and roots.</p>
<p>Two transport tissues run through the plant. <b>Xylem</b> is a set of dead, hollow, reinforced tubes that carry water and minerals up from the roots. <b>Phloem</b> is living tissue that carries sugar solution from where it is made or stored (<b>sources</b>, such as mature leaves) to where it is used (<b>sinks</b>, such as roots, fruits and growing tips).</p>

<h3>3. Lifting water: the cohesion–tension mechanism</h3>
<p>Here is how the redwood does it. Water evaporates from the wet cell walls inside leaves and escapes through the stomata, which is called <b>transpiration</b>. As it evaporates, the water surface left behind curves into tiny menisci in the nanometre-sized pores of the cell walls, and surface tension at those curved surfaces pulls on the water behind them. Water molecules stick strongly to each other by hydrogen bonds (<b>cohesion</b>) and to the walls of the xylem (<b>adhesion</b>), so the whole column from leaf to root is pulled upward as a continuous chain, like a rope. The water is under <b>tension</b>, a negative pressure, not pushed from below.</p>
<p>A suction pump fails at 10 m because it relies on air pressure pushing from below; its maximum is 1 atmosphere (about 0.1 megapascal, MPa). A plant pulls instead, and a continuous water column can withstand tensions of many megapascals. Holding up 100 m of water needs $\rho g h=1000\times9.8\times100\approx1$ MPa, plus about as much again to overcome friction in the narrow tubes, so the top leaves of tall trees run at roughly −2 MPa. The limit to tree height is set partly by this: at greater tensions, air bubbles can snap into the xylem (<b>cavitation</b>), breaking the column, and the leaves at the top struggle to stay hydrated enough to grow.</p>
<p>The price of photosynthesis is water. CO₂ has to diffuse in through the same pores that water vapour diffuses out of, and the air inside a leaf is nearly saturated while outside air is usually much drier, so the outward gradient for water is far steeper than the inward gradient for CO₂. A typical crop loses several hundred molecules of water for each molecule of CO₂ it fixes. In drought, the hormone <b>abscisic acid</b> makes the stomata close: water is saved, but CO₂ uptake and photosynthesis slow.</p>
<p>Phloem works differently, by <b>pressure flow</b>. Sugar is actively loaded into phloem at a source, which draws water in by osmosis and raises the pressure; at the sink, sugar is unloaded and water leaves. The pressure difference pushes the sap from source to sink, which can be up or down.</p>

<h3>4. Plant signals and defences</h3>
<p>Plants cannot move, so they respond by growing differently, coordinated by hormones. <b>Auxin</b> collects on the shaded side of a shoot and makes those cells elongate, bending the shoot toward light; it also flows down from the top bud and suppresses side branches (<b>apical dominance</b>, which is why pinching out the tip makes a plant bushier). <b>Gibberellins</b> lengthen stems and trigger seed germination; the semi-dwarf wheat and rice of the 1960s "Green Revolution" carry mutations affecting gibberellin signalling, so they put energy into grain rather than tall stalks that fall over. <b>Cytokinins</b> promote cell division, <b>abscisic acid</b> signals drought stress, and the gas <b>ethylene</b> triggers fruit ripening (one ripe banana speeds up its neighbours). Light-sensing proteins such as <b>phytochromes</b> measure night length so that plants flower at the right season.</p>
<p>Plants defend themselves chemically, and many of our medicines come from those defences: aspirin was derived from salicylic acid in willow bark, morphine from the opium poppy, the cancer drug paclitaxel from yew trees and the antimalarial artemisinin from sweet wormwood. Plants also have an innate immune system, with receptors that detect microbial molecules much as ours do.</p>

<h3>5. Populations: exponential and logistic growth</h3>
<p>Ecology works at nested levels: individuals, <b>populations</b> (all members of one species in one place), <b>communities</b> (all the interacting species), and <b>ecosystems</b> (communities plus their physical environment). The simplest population model assumes each individual adds offspring at a constant rate $r$ per year, so the growth rate is proportional to the population size:</p>
$$\frac{dN}{dt}=rN,\qquad N(t)=N_0e^{rt}.$$
<p>The population doubles every $\ln2/r\approx0.69/r$ years. As with bacteria, this cannot continue: food, space or disease eventually limit it. The <b>logistic model</b> says growth slows in proportion to how close the population is to the most the environment can support, the <b>carrying capacity</b> $K$:</p>
$$\frac{dN}{dt}=rN\left(1-\frac NK\right).$$
<p>When $N$ is small the bracket is near 1 and growth is nearly exponential; as $N$ approaches $K$ the bracket goes to 0 and growth stops. The growth rate is a downward parabola in $N$: setting its derivative $r(1-2N/K)$ to zero shows it is greatest at $N=K/2$, where it equals $rK/4$. Fisheries use this idea: a fish stock held near half its unfished size can, in principle, give the largest sustainable catch. Real populations are noisier and the true carrying capacity is hard to know, which is why simple versions of this policy have often led to overfishing.</p>

<h3>6. Interactions, communities and cycles</h3>
<p>Species interact through <b>competition</b> (both lose), <b>predation</b> and <b>parasitism</b> (one gains at the other's expense) and <b>mutualism</b> (both gain, as with pollinators and flowers, or mycorrhizae and roots). Predators and prey can oscillate: more prey feeds more predators, which then eat the prey down, then starve, letting the prey recover. The Lotka–Volterra equations capture this with predator peaks lagging prey peaks, as seen in records of lynx and hare pelts. Some species have effects far larger than their numbers suggest, the <b>keystone species</b>: sea otters eat sea urchins, which graze kelp; where otters were hunted out, urchins multiplied and stripped whole kelp forests. After a disturbance such as a fire, communities rebuild in a fairly predictable sequence, called <b>succession</b>.</p>
<p>Energy flows through ecosystems one way and is lost as heat, but matter is recycled. Carbon cycles between the air (CO₂), living things and the oceans. Nitrogen is abundant as N₂ gas but very few organisms can break its triple bond; some bacteria can (<b>nitrogen fixation</b>), including those in root nodules of legumes such as peas and beans, which is why farmers rotate legumes with other crops. The industrial Haber–Bosch process now fixes about as much nitrogen as all natural processes on land combined, for fertiliser. Phosphorus cycles slowly through rocks and soil.</p>
<p>These ideas apply directly to global change: climate change, habitat loss, invasive species, pollution and overexploitation are driving biodiversity decline. Conservation uses population models to estimate how small a population can get before it is likely to die out, and disease ecology studies how infections move between wildlife, livestock and people (the "One Health" approach), since most emerging human infections come from animals.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: how much water does a leaf lose?</b>
<p>A maize field fixes 20 tonnes of CO₂ per hectare in a season and loses about 300 molecules of water per molecule of CO₂ fixed. Estimate the water use.</p>
<p>Convert to moles: 20 t of CO₂ is $2\times10^7$ g $/44$ g/mol $\approx4.5\times10^5$ mol. Water lost: $300\times4.5\times10^5=1.4\times10^8$ mol, times 18 g/mol $\approx2.5\times10^9$ g, or about 2,500 tonnes (2,500 m³) per hectare, equal to 250 mm of rain. Water, not CO₂, is usually what limits crops.</p></div>
<div class="ex"><b>Example 2: logistic harvest</b>
<p>A fish population has $r=0.4$ per year and $K=10{,}000$ tonnes. What is the largest sustainable yearly catch, and at what stock size?</p>
<p>Growth is fastest at $N=K/2=5{,}000$ t, where $dN/dt=rK/4=0.4\times10{,}000/4=1{,}000$ t per year. Catching 1,000 t a year from a stock of 5,000 t is, in this model, the maximum sustainable yield; catching more makes the stock shrink.</p></div>
<div class="ex"><b>Example 3: suction versus tension</b>
<p>What negative pressure must the top leaves of a 60 m tree reach just to hold the water column, ignoring friction? Could a suction pump do this?</p>
<p>$\rho gh=1000\times9.8\times60\approx5.9\times10^5$ Pa, about 0.6 MPa, or 6 atmospheres. A suction pump can lower the pressure only to zero, a difference of 1 atmosphere, so no. The tree can because its water column is pulled under tension, held together by cohesion, rather than pushed by air pressure.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Thinking roots pump water to the top of trees.</b> Root pressure is small; water is pulled from above by transpiration.</li>
<li><b>Assuming energy is recycled like matter.</b> Energy flows one way and is lost as heat; nutrients cycle.</li>
<li><b>Treating 10% as a law.</b> It is a typical figure; real efficiencies range from under 1% to about 20%.</li>
<li><b>Thinking logistic growth is fastest at carrying capacity.</b> At $K$ growth is zero; it is fastest at $K/2$.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why can a tree lift water over 100 m when a suction pump cannot exceed about 10 m?</li>
<li>Why does a plant lose so much water for each CO₂ molecule it takes in?</li>
<li>Where does the energy go that does not pass from one trophic level to the next?</li>
<li>Derive the population size at which logistic growth is fastest.</li>
<li>Why can a single keystone species reshape a whole community?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A population grows logistically with $K=1000$. At what size is growth fastest?</p><details><summary>Show solution</summary><p>At $N=K/2=500$.</p></details></div>
<div class="prob"><p>Producers fix 10,000 kJ of energy. Roughly how much reaches tertiary consumers?</p><details><summary>Show solution</summary><p>10,000 → 1,000 → 100 → 10 kJ.</p></details></div>
<div class="prob"><p>Why do plants close their stomata in drought, and what is the cost?</p><details><summary>Show solution</summary><p>To save water, signalled by abscisic acid. The cost is less CO₂ uptake, so photosynthesis slows.</p></details></div>
<div class="prob"><p>A population grows exponentially with $r=0.07$ per year. What is its doubling time?</p><details><summary>Show solution</summary><p>$\ln2/0.07\approx10$ years.</p></details></div>
<div class="prob"><p>A gardener pinches off the top bud of a plant, and it grows many side shoots. Explain.</p><details><summary>Show solution</summary><p>Auxin flowing down from the top bud suppresses side buds (apical dominance). Removing the tip removes that auxin source, releasing the side buds.</p></details></div>
<div class="prob"><p>Why are there far fewer wolves than deer in a forest?</p><details><summary>Show solution</summary><p>Only about 10% of the energy in deer becomes wolf tissue; the rest is lost as heat, undigested material or uneaten parts. The energy available at the top supports far fewer individuals, especially large warm-blooded ones.</p></details></div>
<div class="prob"><p>Farmers alternate wheat with clover or beans. What does this achieve?</p><details><summary>Show solution</summary><p>Legumes host nitrogen-fixing bacteria in root nodules, turning N₂ from air into compounds that enrich the soil for the following crop, reducing fertiliser needs.</p></details></div>
<div class="prob"><p>An air bubble forms in a xylem vessel. Why does this stop water flow in that vessel?</p><details><summary>Show solution</summary><p>Water is pulled up as a continuous column under tension. A bubble breaks the column (cavitation), so the pull from the leaves can no longer be transmitted through it.</p></details></div>
</div>
''', ['d4-7', 'd4-24'])
