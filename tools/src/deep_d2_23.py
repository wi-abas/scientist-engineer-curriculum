L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-23', 'Core', r'''
<p>The Sun pours out $3.8\times10^{26}$ watts and has done so for about 4.6 billion years. In the 19th century this was a genuine crisis. If the Sun's $2\times10^{30}$ kg were the best chemical fuel, releasing about $3\times10^7$ joules per kilogram like coal, it would burn out in roughly $\frac{2\times10^{30}\times3\times10^7}{3.8\times10^{26}}\approx1.6\times10^{11}$ s, about 5,000 years. Geologists and biologists needed billions. The missing energy source turned out to be the atomic nucleus, where reactions release millions of times more energy per kilogram than any chemical reaction. The same physics runs nuclear power stations, makes PET scans and radiotherapy possible, and lets us date ancient bones and the age of the Earth. This lesson works out why the nucleus holds so much energy, where it comes from, and how nuclei decay.</p>

<h2>Core ideas</h2>

<h3>1. The nucleus: tiny, dense and held by a short-range force</h3>
<p>A nucleus is made of $Z$ protons and $N$ neutrons, together called nucleons; the <b>mass number</b> is $A=Z+N$. Atoms of one element all have the same $Z$, but can differ in $N$: these are <b>isotopes</b>, written like ¹⁴C (carbon with $A=14$: 6 protons, 8 neutrons). Scattering experiments show the radius is $R\approx1.2A^{1/3}$ femtometres (1 fm $=10^{-15}$ m): 4.6 fm for iron-56, about 100,000 times smaller than the atom.</p>
<p>Because $R^3\propto A$, the volume is proportional to the number of nucleons: they pack like marbles in a bag, at a fixed density. One nucleon's mass over the volume of a sphere of radius 1.2 fm gives $\frac{1.67\times10^{-27}}{\frac43\pi(1.2\times10^{-15})^3}=2.3\times10^{17}$ kg/m³. A teaspoon of nuclear matter would weigh about a billion tonnes; neutron stars are made of it.</p>
<p>What holds protons together against their electric repulsion? At 2 fm apart, two protons repel with energy $\frac{ke^2}{r}=\frac{1.44\text{ MeV·fm}}{2\text{ fm}}=0.72$ MeV. The <b>strong nuclear force</b> between nucleons is much stronger, but only at short range: it is attractive out to about 2 fm and negligible beyond. So each nucleon feels only its immediate neighbours, while every proton repels every other proton in the nucleus. That contrast shapes everything below.</p>

<h3>2. Mass defect and binding energy</h3>
<p>Weigh a helium-4 atom: 4.002603 u (atomic mass units; 1 u $=1.6605\times10^{-27}$ kg, equivalent to 931.5 MeV of energy). Now add up its ingredients: two hydrogen atoms ($2\times1.007825$) and two neutrons ($2\times1.008665$) make 4.032980 u. The assembled atom is lighter by 0.030377 u. That <b>mass defect</b> is the mass equivalent of the energy released when the nucleons bound together, $E=mc^2$: $0.030377\times931.5=28.3$ MeV. To pull helium-4 apart again you must supply this <b>binding energy</b>: 7.07 MeV per nucleon.</p>
<p>Compare with chemistry: a carbon–hydrogen bond is about 4 eV. Nuclear binding is about a million times stronger per particle. That is the root of everything: nuclear reactions release MeV per event where chemical reactions release eV.</p>

<h3>3. Why the binding curve peaks at iron</h3>
<p>Plot binding energy per nucleon against $A$ and you get a curve that rises steeply, peaks near iron-56 (8.8 MeV per nucleon), then falls gently to about 7.6 MeV for uranium. Each feature has a simple cause.</p>
<ul><li><b>Volume:</b> each nucleon bonds to its few neighbours, so binding grows in proportion to $A$, a constant amount per nucleon.</li>
<li><b>Surface:</b> nucleons at the surface have fewer neighbours. Small nuclei are mostly surface (as small crystals are), so they are less tightly bound per nucleon. This is why the curve rises from the left.</li>
<li><b>Electric repulsion:</b> every proton repels all the others, so the total repulsion grows roughly as $Z^2$, faster than the nucleon count. In big nuclei it erodes the binding. This is why the curve falls to the right.</li></ul>
<p>The peak is where these balance, around iron and nickel. The consequence: <b>moving toward iron releases energy</b>. Light nuclei release it by fusing; heavy nuclei release it by splitting. Stars fuse elements up to iron and then can go no further, which is why iron cores collapse in supernovae.</p>
<p>The repulsion also explains why heavy nuclei need extra neutrons. Neutrons add strong-force glue without adding repulsion. Light stable nuclei have $N\approx Z$ (carbon-12: 6 and 6); lead-208 has 126 neutrons to 82 protons. A nucleus with the wrong ratio can lower its energy by converting a neutron into a proton or the reverse: beta decay.</p>

<h3>4. The ways nuclei decay</h3>
<table><tr><th>Type</th><th>What is emitted</th><th>Change</th><th>Stopped by</th></tr>
<tr><td>Alpha (α)</td><td>He-4 nucleus</td><td>$Z-2$, $A-4$</td><td>paper, skin</td></tr>
<tr><td>Beta⁻ (β⁻)</td><td>electron + antineutrino</td><td>neutron → proton, $Z+1$</td><td>a few mm of aluminium</td></tr>
<tr><td>Beta⁺ (β⁺)</td><td>positron + neutrino</td><td>proton → neutron, $Z-1$</td><td>annihilates → two 511 keV γ (PET)</td></tr>
<tr><td>Gamma (γ)</td><td>high-energy photon</td><td>energy only</td><td>cm of lead, m of concrete</td></tr></table>
<p>Alpha decay is typical of heavy nuclei: emitting a tightly bound helium-4 lowers both $Z$ and the repulsion. The alpha particle escapes by quantum tunnelling through the electric barrier, and since the tunnelling probability depends exponentially on the barrier, alpha half-lives range from microseconds to billions of years. Beta decay fixes a neutron–proton imbalance (carbon-14, with too many neutrons, decays to nitrogen-14). Gamma emission lets a nucleus left in an excited state drop to its ground state, as an atom emits light, but with MeV photons. Charged alphas lose their energy fast by ionising everything they pass, so they are stopped by paper; uncharged gamma photons penetrate far.</p>

<h3>5. The decay law, derived</h3>
<p>Each unstable nucleus has a fixed chance $\lambda\,dt$ of decaying in the next small time $dt$, independent of its age and its neighbours. With $N$ nuclei, the expected number decaying is $\lambda N\,dt$, so $\frac{dN}{dt}=-\lambda N$, whose solution is</p>
$$N(t)=N_0e^{-\lambda t},\qquad t_{1/2}=\frac{\ln2}{\lambda},\qquad A=\lambda N.$$
<p>The half-life follows from setting $e^{-\lambda t}=\frac12$. Every half-life, half of what remains decays: after 1, 2, 3 half-lives, $\frac12,\frac14,\frac18$ remain. The <b>activity</b> $A$ (decays per second, in becquerels) is proportional to the number of nuclei, so it halves too. Half-lives span from fractions of a second to billions of years: fluorine-18 (used in PET) 110 minutes; technetium-99m (the most used medical tracer) 6 hours; carbon-14 5730 years; uranium-238 4.5 billion years.</p>
<p><b>Radiocarbon dating</b> applies this. Cosmic rays keep the atmosphere's ¹⁴C/¹²C ratio roughly constant, and living things share it. After death no new carbon enters, so the ¹⁴C decays away. A bone with a quarter of the living ratio is two half-lives old: about 11,500 years.</p>

<h3>6. Fission and chain reactions</h3>
<p>A uranium-235 nucleus that absorbs a slow neutron becomes uranium-236, which wobbles and splits into two medium-sized fragments plus 2–3 free neutrons. Estimate the energy from the binding curve: about 236 nucleons move from about 7.6 MeV per nucleon to about 8.5 MeV, releasing roughly $236\times0.9\approx210$ MeV. Measured: about 200 MeV, mostly as kinetic energy of the fragments, which becomes heat. Per kilogram of U-235 that is $\frac{200\times1.6\times10^{-13}\text{ J}}{235\times1.66\times10^{-27}\text{ kg}}=8.2\times10^{13}$ J/kg, about 2.8 million times coal.</p>
<p>The freed neutrons can split further nuclei: a <b>chain reaction</b>. If on average exactly one neutron from each fission causes another, the reaction is steady (critical). Reactors use a <b>moderator</b> (water or graphite) to slow neutrons, since slow ones are far more likely to be captured by U-235, and <b>control rods</b> that absorb neutrons to hold the multiplication factor at exactly 1. Control is possible because a small fraction of neutrons are emitted seconds after fission, slowing the response.</p>

<h3>7. Fusion</h3>
<p>The most accessible fusion reaction joins deuterium and tritium: D + T → ⁴He + n. Masses: $2.014102+3.016049=5.030151$ u in, $4.002603+1.008665=5.011268$ u out. The 0.018883 u lost gives 17.6 MeV, about 3.5 MeV per nucleon of fuel, four times fission's 0.85. The obstacle is the electric repulsion: the nuclei must get within a few femtometres, against a barrier of a few hundred keV. At 15 million K in the Sun's core, the typical thermal energy is only about 1.3 keV. Fusion happens anyway because of the fast tail of the Boltzmann distribution and quantum tunnelling through the barrier, slowly enough that the Sun burns for 10 billion years. Fusing hydrogen into helium converts 0.7% of the fuel's mass into energy; burning the hydrogen in the core, about 10% of the Sun's mass, at the current output takes about $10^{10}$ years, which resolves the opening puzzle. On Earth, fusion needs plasmas at about 100 million K, confined by magnetic fields (tokamaks) or compressed by lasers.</p>

<h3>8. Radiation and health</h3>
<p>Ionising radiation knocks electrons off molecules and can break DNA. The <b>absorbed dose</b> is measured in grays (1 Gy = 1 J/kg). Different radiations do different harm per joule (alphas are about 20 times worse than gammas when inside the body), so the <b>effective dose</b>, in sieverts, weights by radiation type and tissue. Natural background is about 2–3 mSv per year; a chest X-ray about 0.1 mSv; a CT scan 2–10 mSv. Radiotherapy delivers tens of grays to a tumour, shaped from many angles to spare healthy tissue. Protection rests on three ideas: less <b>time</b>, more <b>distance</b> (a point source spreads over a sphere, so dose rate falls as $\frac1{r^2}$), and <b>shielding</b> suited to the radiation.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: binding energy of iron-56</b><p>The atomic mass of ⁵⁶Fe is 55.934936 u. Find its binding energy per nucleon.</p>
<p>Ingredients: $26\times1.007825+30\times1.008665=56.463400$ u. Defect: $56.463400-55.934936=0.528464$ u. Energy: $0.528464\times931.5=492.3$ MeV, or $\frac{492.3}{56}=8.79$ MeV per nucleon, the top of the curve.</p></div>

<div class="ex"><b>Example 2: a PET tracer</b><p>A dose of fluorine-18 ($t_{1/2}=110$ min) has 10 GBq at 8:00. What is its activity at 11:40, and what fraction is left at midnight?</p>
<p>220 min is 2 half-lives: $\frac{10}{4}=2.5$ GBq. Midnight is 960 min, 8.7 half-lives: $2^{-8.7}=0.0024$, so 0.24% remains (24 MBq). Short half-lives are why PET tracers are made in hospital cyclotrons and used within hours.</p></div>

<div class="ex"><b>Example 3: running a power station</b><p>How many fissions per second produce 1 GW of heat, and how much U-235 is used per day?</p>
<p>200 MeV $=3.2\times10^{-11}$ J, so $\frac{10^9}{3.2\times10^{-11}}=3.1\times10^{19}$ fissions per second. Per day: $3.1\times10^{19}\times86{,}400=2.7\times10^{24}$ nuclei, which is $\frac{2.7\times10^{24}}{6.02\times10^{23}}=4.5$ mol, about 1.05 kg of U-235. A coal plant of the same output burns roughly 3,000 tonnes a day.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking binding energy is stored inside the nucleus.</b> It is energy that was released when the nucleus formed; a more tightly bound nucleus has less mass.</p>
<p><b>Forgetting electron masses.</b> When using atomic masses, use hydrogen-atom masses for the protons so the electrons cancel.</p>
<p><b>Thinking a half-life means everything is gone after two half-lives.</b> Half remains after one, a quarter after two.</p>
<p><b>Confusing grays and sieverts.</b> Grays measure energy absorbed; sieverts estimate biological harm.</p>
<p><b>Assuming radioactive decay can be predicted for one nucleus.</b> Only probabilities are fixed; the exponential law describes large numbers.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the density of all nuclei about the same?</li>
<li>Explain the shape of the binding-energy curve from volume, surface and electric effects.</li>
<li>Why do heavy nuclei have more neutrons than protons?</li>
<li>Derive the exponential decay law and the half-life formula.</li>
<li>Why does fusion in the Sun happen at all, when thermal energies are far below the Coulomb barrier?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A PET tracer (F-18, $t_{1/2}=110$ min) is made at 8:00 with 10 GBq. What is the activity at 11:40?</p><details><summary>Show solution</summary><p>220 min = 2 half-lives: 2.5 GBq.</p></details></div>
<div class="prob"><p>Write the β⁻ decay of carbon-14 and the α decay of uranium-238.</p><details><summary>Show solution</summary><p>¹⁴C → ¹⁴N + e⁻ + ν̄. ²³⁸U → ²³⁴Th + ⁴He.</p></details></div>
<div class="prob"><p>How many fissions per second produce 1 GW of thermal power (200 MeV each)?</p><details><summary>Show solution</summary><p>$200$ MeV $=3.2\times10^{-11}$ J; $10^9/3.2\times10^{-11}=3.1\times10^{19}$ per second.</p></details></div>
<div class="prob"><p>Moving from 1 m to 3 m from a point gamma source reduces the dose rate by what factor?</p><details><summary>Show solution</summary><p>9 (inverse square).</p></details></div>
<div class="prob"><p>Find the binding energy per nucleon of helium-4 (4.002603 u), using $m_H=1.007825$ u and $m_n=1.008665$ u.</p><details><summary>Show solution</summary><p>Defect 0.030377 u × 931.5 = 28.3 MeV; per nucleon 7.07 MeV.</p></details></div>
<div class="prob"><p>A wooden artefact has 30% of the ¹⁴C activity of living wood. How old is it?</p><details><summary>Show solution</summary><p>$t=\frac{t_{1/2}}{\ln2}\ln\frac{1}{0.3}=\frac{5730}{0.693}\times1.204=9{,}950$ years.</p></details></div>
<div class="prob"><p>What is the radius of a uranium-238 nucleus, and how does its density compare with carbon-12's?</p><details><summary>Show solution</summary><p>$1.2\times238^{1/3}=7.4$ fm. Densities are equal, since volume is proportional to $A$.</p></details></div>
<div class="prob"><p>Technetium-99m ($t_{1/2}=6$ h) is injected at 9:00. What fraction remains at 9:00 next day? Why is a 6-hour half-life convenient for imaging?</p><details><summary>Show solution</summary><p>24 h = 4 half-lives: $\frac1{16}\approx6\%$. Long enough to prepare, inject and image; short enough that the patient's dose falls quickly.</p></details></div>
</div>
''', ['d2-19', 'd1-7'])
