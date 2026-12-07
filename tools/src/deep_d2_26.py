L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-26', 'Advanced', r'''
<p>Take a crystal of ultra-pure silicon and replace one atom in every million with phosphorus. Chemically you have changed almost nothing: 99.9999% of the material is the same. Yet its electrical conductivity jumps by a factor of about a million. Put a slab of phosphorus-doped silicon against a slab doped with boron, and the junction lets current through in one direction and blocks it in the other; push the forward voltage up by just 60 millivolts and the current rises tenfold. These two tricks, controlled doping and the p–n junction, are the basis of the transistor, the most manufactured object in history (trillions are made every day), and of LEDs, solar cells, laser diodes and camera sensors. <b>Semiconductor physics</b> explains them from band theory and the Boltzmann factor. This lesson derives the key numbers one step at a time.</p>

<h2>Core ideas</h2>

<h3>1. Electrons and holes</h3>
<p>Silicon's valence band is full and its conduction band empty, separated by a gap $E_g=1.12$ eV. At room temperature a few electrons gain enough thermal energy to cross the gap. Each one leaves behind a vacancy in the valence band, a <b>hole</b>. A neighbouring valence electron can hop into the hole, which moves the hole the other way; so the hole behaves like a mobile positive charge. Current is carried by both: electrons in the conduction band and holes in the valence band.</p>
<p>How many? The Boltzmann factor says the probability of a state at energy $E$ being occupied falls as $e^{-(E-E_F)/k_BT}$, where $E_F$ is the Fermi level (the energy at which occupation would be one half). So the electron density is $n\propto e^{-(E_c-E_F)/k_BT}$ and, by the same reasoning for missing electrons, the hole density is $p\propto e^{-(E_F-E_v)/k_BT}$, with $E_c$ and $E_v$ the band edges. Multiply them: the Fermi level cancels,</p>
$$np=n_i^2\propto e^{-E_g/k_BT}.$$
<p>This <b>mass-action law</b> holds whatever the doping. In pure silicon $n=p=n_i\approx10^{10}$ cm⁻³ at 300 K, compared with $5\times10^{22}$ silicon atoms per cm³: about one electron excited per $5\times10^{12}$ atoms. Because $n_i\propto e^{-E_g/2k_BT}$, it roughly doubles for every 9 °C of warming, which is why semiconductor devices are so temperature-sensitive.</p>

<h3>2. Doping: choosing the carriers</h3>
<p>Phosphorus has five outer electrons; silicon has four. Substituted into the lattice, phosphorus uses four for bonds and the fifth is only loosely held, like the electron of a hydrogen atom but in a medium (silicon) that weakens the attraction by its dielectric constant 11.7, and with a smaller effective mass. The hydrogen formula scaled this way gives a binding energy of a few tens of meV (measured: 45 meV), comparable to $k_BT=26$ meV, so at room temperature almost every phosphorus atom gives its electron to the conduction band. Phosphorus is a <b>donor</b> and makes <b>n-type</b> silicon. Boron has three outer electrons; it grabs one from the valence band to complete its bonds, creating a hole: an <b>acceptor</b>, making <b>p-type</b> silicon.</p>
<p>Now do the numbers. One part per million is $5\times10^{16}$ donors per cm³, so $n\approx5\times10^{16}$ cm⁻³ and, by the mass-action law, $p=\frac{n_i^2}{n}=\frac{10^{20}}{5\times10^{16}}=2000$ cm⁻³. Electrons are the <b>majority carriers</b>; holes, outnumbered $10^{13}$ to one, are <b>minority carriers</b>. Conductivity is $\sigma=e(n\mu_n+p\mu_p)$, where the <b>mobility</b> $\mu$ is drift speed per unit field. Pure silicon: $10^{10}\times1.6\times10^{-19}\times(1400+450)=3\times10^{-6}$ S/cm. Doped (mobility falls to about 1000 cm²/V·s at this doping): $5\times10^{16}\times1.6\times10^{-19}\times1000=8$ S/cm. The ratio is about $3\times10^6$, the factor of a million in the opening.</p>

<h3>3. Two ways carriers move: drift and diffusion</h3>
<p>Carriers move for two reasons. In an electric field they <b>drift</b>, at speed $\mu E$. Where their concentration varies, random thermal motion makes them <b>diffuse</b> from high to low concentration, with diffusion coefficient $D$. The two are linked by the <b>Einstein relation</b> $D=\mu\frac{k_BT}{e}$, because both come from the same random collisions. At equilibrium, drift and diffusion must cancel exactly for every kind of carrier. That balance is what sets up the p–n junction.</p>

<h3>4. The p–n junction and its built-in voltage</h3>
<p>Join p-type and n-type silicon. The n side is crowded with electrons, the p side with holes, so electrons diffuse into the p side and holes into the n side, where they recombine. Each electron that leaves the n side leaves behind a fixed, positively charged donor ion; each hole that leaves the p side leaves a negative acceptor ion. A thin <b>depletion region</b> forms, empty of mobile carriers but full of fixed charge, and its electric field pushes carriers back. Diffusion continues until the field's drift exactly cancels it.</p>
<p>The resulting <b>built-in voltage</b> follows from the Boltzmann factor: an electron climbing an energy barrier $eV_{bi}$ is suppressed by $e^{-eV_{bi}/k_BT}$, and in equilibrium this must equal the ratio of electron densities on the two sides, $\frac{n_p}{n_n}=\frac{n_i^2/N_A}{N_D}$. So</p>
$$V_{bi}=\frac{k_BT}{e}\ln\frac{N_AN_D}{n_i^2}.$$
<p>With $N_A=N_D=10^{16}$ cm⁻³: $0.0259\ln\frac{10^{32}}{10^{20}}=0.0259\times27.6=0.71$ V. Heavier doping raises it only logarithmically: at $10^{17}$ on each side, 0.83 V.</p>

<h3>5. Why diode current is exponential</h3>
<p>Apply a forward voltage $V$ (positive to the p side). It opposes the built-in field and lowers the barrier from $eV_{bi}$ to $e(V_{bi}-V)$. The number of majority carriers with enough energy to climb it rises by $e^{eV/k_BT}$. The small reverse current of minority carriers swept across by the field does not depend on the barrier height. So the net current is</p>
$$I=I_s\left(e^{eV/k_BT}-1\right).$$
<p>At room temperature $\frac{k_BT}{e}=25.9$ mV, so the current grows by a factor $e$ for every 25.9 mV, and by a factor of 10 for every $25.9\times\ln10=59.6$ mV: the "60 millivolts per decade" of the opening. With a typical $I_s$ of $10^{-14}$ A, the current is negligible until about 0.6 V and then rises steeply, which is why a silicon diode seems to "turn on" at 0.6–0.7 V. In reverse, the $-1$ dominates and only the tiny $I_s$ flows. A diode is a one-way valve for current, the basis of rectifiers that turn AC into DC.</p>

<h3>6. Light in, light out</h3>
<p><b>LEDs.</b> In a forward-biased junction, electrons and holes meet and recombine. If the energy is released as a photon, its energy is about $E_g$. Silicon is a poor emitter: its conduction-band minimum and valence-band maximum sit at different crystal momenta (an <b>indirect gap</b>), so recombination needs a phonon to balance momentum and usually produces heat instead. <b>Direct-gap</b> materials such as GaAs (1.42 eV, 870 nm infrared) and GaN (3.4 eV, 365 nm ultraviolet; alloyed with indium for blue) emit efficiently. Making good blue GaN LEDs won the 2014 Nobel Prize and enabled white LED lighting.</p>
<p><b>Solar cells and photodiodes.</b> Run the junction in reverse. A photon with energy above $E_g$ creates an electron–hole pair; the junction field sweeps the electron to the n side and the hole to the p side, producing current. Photons below the gap pass through unused; energy above the gap is lost as heat. This trade-off caps a single-junction cell at about 33% efficiency (the <b>Shockley–Queisser limit</b>). The open-circuit voltage is where photocurrent $I_L$ balances diode current: $V_{oc}=\frac{k_BT}{e}\ln\left(\frac{I_L}{I_s}+1\right)$. Camera sensors are arrays of millions of photodiodes, one per pixel.</p>

<h3>7. The transistor as a switch</h3>
<p>A <b>MOSFET</b> (metal–oxide–semiconductor field-effect transistor) has a source and a drain, two n-type regions in a p-type body, separated by a short gap. Between them, above the silicon, sits a gate electrode separated by an insulating oxide only nanometres thick. With no gate voltage, the path from source to drain crosses two back-to-back junctions: no current. Apply a positive gate voltage and the gate–oxide–silicon stack acts like a capacitor: it pulls electrons to the silicon surface. Above a <b>threshold voltage</b>, so many gather that the surface flips to n-type, forming a conducting <b>channel</b> between source and drain. The gate draws almost no current, since it is insulated; it controls a large current with an electric field alone.</p>
<p>The charge induced per area is $C_{ox}(V_G-V_T)$, where $C_{ox}=\frac{\varepsilon_{ox}}{t_{ox}}$. For a 2 nm oxide, $C_{ox}=\frac{3.9\times8.85\times10^{-12}}{2\times10^{-9}}=0.017$ F/m², so 1 V above threshold gathers about $10^{13}$ electrons per cm² into the channel. <b>CMOS</b> logic pairs an n-channel and a p-channel MOSFET so that one is always off: current flows only while switching, which is why billions of transistors can share one chip without melting it. As features shrank to a few nanometres, electrons began tunnelling through thin oxides and under short gates, so modern transistors wrap the gate around fin-shaped or stacked channels (FinFET, gate-all-around). The older <b>bipolar transistor</b> (npn) uses a small base current to control a collector current about 100 times larger and remains common in analogue amplifiers.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: minority carriers</b><p>Silicon is doped with $10^{15}$ boron atoms per cm³. Find the hole and electron densities at 300 K.</p>
<p>Each boron makes a hole: $p=10^{15}$ cm⁻³. Electrons: $n=\frac{n_i^2}{p}=\frac{10^{20}}{10^{15}}=10^5$ cm⁻³. Even a modest doping makes the material firmly p-type, with ten billion holes per electron.</p></div>

<div class="ex"><b>Example 2: a solar cell's voltage</b><p>A cell produces photocurrent 35 mA/cm² and has $I_s=10^{-12}$ A/cm². What is its open-circuit voltage?</p>
<p>$V_{oc}=0.0259\ln\left(\frac{0.035}{10^{-12}}+1\right)=0.0259\ln(3.5\times10^{10})=0.0259\times24.3=0.63$ V. Real silicon cells reach 0.6–0.75 V; cells are wired in series to reach useful voltages.</p></div>

<div class="ex"><b>Example 3: diode current versus voltage</b><p>A diode carries 1 mA at 0.60 V. What current flows at 0.70 V? At 0.50 V?</p>
<p>Each 0.1 V multiplies the current by $e^{0.1/0.0259}=e^{3.86}=48$. At 0.70 V: 48 mA. At 0.50 V: about 21 µA. That steepness is why a diode in a circuit is often treated as a fixed 0.6–0.7 V drop.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking holes are positrons or missing atoms.</b> A hole is a missing electron in an otherwise full band; it moves as electrons hop into it.</p>
<p><b>Thinking doping adds charge to the crystal.</b> Each donor gives an electron but stays as a positive ion; the material stays neutral overall.</p>
<p><b>Forgetting minority carriers.</b> They are few, but they carry the diode's reverse current and the current in solar cells and bipolar transistors.</p>
<p><b>Expecting silicon LEDs.</b> Silicon's indirect gap makes it a poor light emitter; LEDs use direct-gap compounds.</p>
<p><b>Using 0.7 V as a law.</b> It is the voltage where the exponential becomes large for typical currents, not a fixed threshold.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why is $np$ independent of the Fermi level?</li>
<li>Why does one phosphorus atom per million raise silicon's conductivity about a millionfold?</li>
<li>Explain how a depletion region and built-in voltage form when p and n regions meet.</li>
<li>Derive the "60 mV per decade" rule from the diode equation.</li>
<li>How does a gate voltage turn a MOSFET on without drawing current?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A diode at room temperature ($k_BT/e=25.9$ mV): by how much does current increase when the forward voltage rises by 60 mV?</p><details><summary>Show solution</summary><p>$e^{60/25.9}=e^{2.32}\approx10$ times.</p></details></div>
<div class="prob"><p>What colour LED would a material with $E_g=2.0$ eV give?</p><details><summary>Show solution</summary><p>$1240/2.0=620$ nm: red-orange.</p></details></div>
<div class="prob"><p>Is arsenic-doped silicon n- or p-type? Gallium-doped?</p><details><summary>Show solution</summary><p>Arsenic has 5 valence electrons: n-type. Gallium has 3: p-type.</p></details></div>
<div class="prob"><p>Why can't silicon solar cells use infrared photons below 1.1 eV? What wavelength is that?</p><details><summary>Show solution</summary><p>They cannot lift an electron across the gap, so they pass through or warm the cell. $1240/1.12=1107$ nm.</p></details></div>
<div class="prob"><p>Silicon is doped n-type with $10^{17}$ cm⁻³. Find the hole density.</p><details><summary>Show solution</summary><p>$p=\frac{10^{20}}{10^{17}}=1000$ cm⁻³.</p></details></div>
<div class="prob"><p>Find the built-in voltage of a silicon junction with $N_A=10^{18}$ and $N_D=10^{15}$ cm⁻³.</p><details><summary>Show solution</summary><p>$0.0259\ln\frac{10^{33}}{10^{20}}=0.0259\times29.9=0.78$ V.</p></details></div>
<div class="prob"><p>A diode's reverse saturation current is $10^{-14}$ A. What forward voltage gives 10 mA?</p><details><summary>Show solution</summary><p>$V=0.0259\ln\frac{10^{-2}}{10^{-14}}=0.0259\times27.6=0.72$ V.</p></details></div>
<div class="prob"><p>Why does CMOS logic use almost no power when idle?</p><details><summary>Show solution</summary><p>In each gate, the n-channel and p-channel transistors are never both on in a steady state, so there is no direct path from supply to ground; current flows only briefly while the output switches (plus small leakage).</p></details></div>
</div>
''', ['d2-25', 'd2-14'])
