L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-13', 'Foundation', r'''
<p>Rub a balloon on your hair and it sticks to the wall. Walk across a carpet in dry weather and a spark jumps from your finger to the door handle. These small effects show a force that is, in truth, almost unimaginably strong. The electric repulsion between two protons is about $10^{36}$ times stronger than their gravitational attraction. Everyday objects don't fly apart or slam together only because they contain almost perfectly equal amounts of positive and negative charge, which cancel. That cancellation is never quite exact, and the leftover electric forces are what hold atoms and molecules together, make solids solid, drive nerve signals and power all of electronics. <b>Electrostatics</b> is the study of charges at rest. It introduces the two ideas, the <b>field</b> and the <b>potential</b>, that run through the rest of physics.</p>

<h2>Core ideas</h2>

<h3>1. Charge, and the field it creates</h3>
<p>Electric charge comes in two kinds, positive and negative. Like charges repel and unlike charges attract. Charge is <b>conserved</b> (never created or destroyed, only moved around) and <b>quantised</b>: every charge is a whole multiple of the elementary charge $e=1.602\times10^{-19}$ C, carried by the proton ($+e$) and the electron ($-e$). Rubbing a balloon transfers some electrons from your hair to it. In <b>conductors</b>, like metals, some electrons move freely; in <b>insulators</b> they're stuck. Every charge fills the space around it with an electric field, which can be drawn as lines leaving positive charges and ending on negative ones, crowded together where the field is strong.</p>

<h3>2. Coulomb's law</h3>
<p>The force between two point charges $q_1$ and $q_2$ a distance $r$ apart is</p>
$$F=k\frac{q_1q_2}{r^2},\qquad k=\frac1{4\pi\varepsilon_0}=8.99\times10^9\ \text{N·m}^2/\text{C}^2.$$
<p>Same inverse-square form as gravity, and for the same geometric reason: the influence spreads over spheres of area $4\pi r^2$. But a coulomb is an enormous amount of charge: two 1 C charges 1 m apart would push on each other with $9\times10^9$ N, the weight of a million tonnes. With several charges, the forces simply add as vectors (<b>superposition</b>).</p>

<h3>3. The electric field: force per unit charge</h3>
<p>How does a charge "know" another charge is there? The modern answer: each charge creates an <b>electric field</b> $\mathbf E$ throughout space, and any other charge feels a force from the field where it is: $\mathbf F=q\mathbf E$. So $\mathbf E$ is force per unit charge (N/C, or equivalently V/m). For a point charge, $E=\frac{kq}{r^2}$, pointing away from a positive charge and toward a negative one. This is more than bookkeeping. When a charge moves, the change in its field spreads outward at the speed of light, not instantly; fields carry energy and momentum, and light itself is a travelling electric and magnetic field.</p>

<h3>4. Gauss's law: counting field lines</h3>
<p>Field lines start on positive charges and end on negative ones. So the number of lines passing out through any closed surface counts the charge inside. Made precise, the outward flux of $\mathbf E$ through a closed surface equals the enclosed charge over $\varepsilon_0$:</p>
$$\oint\mathbf E\cdot d\mathbf A=\frac{Q_{\text{enc}}}{\varepsilon_0}.$$
<p>(For a point charge: $E\cdot4\pi r^2=\frac q{\varepsilon_0}$ gives back Coulomb's law.) For symmetric arrangements it gives fields in one line. Near a large flat sheet with charge $\sigma$ per square metre, the field is uniform, $E=\frac\sigma{2\varepsilon_0}$, not weakening with distance. Between two oppositely charged plates, $E=\frac\sigma{\varepsilon_0}$.</p>
<p><b>Inside a conductor, $E=0$</b> (in equilibrium). Why: if there were a field, the free electrons would move, and they keep moving until their rearrangement cancels the field. So any excess charge sits on the surface, and a closed metal box shields its interior from outside fields: a <b>Faraday cage</b>. That's why you're safe in a car struck by lightning and why your phone loses signal in a lift.</p>
<!--fig-->

<h3>5. Potential and voltage</h3>
<p>The electric force is conservative (like gravity), so there is a potential energy. The <b>electric potential</b> $V$ is potential energy per unit charge, measured in volts (1 V = 1 J/C). Moving a charge $q$ through a potential difference $\Delta V$ changes its energy by $q\Delta V$. The field points "downhill" in potential, $\mathbf E=-\nabla V$, just as force points downhill on a potential energy curve; between parallel plates, $E=\frac Vd$. For a point charge, $V=\frac{kq}r$.</p>
<p>"Voltage" always means a potential <em>difference</em>, between two points. A 9 V battery gives every coulomb that passes through it 9 J. A useful unit of energy at atomic scale is the <b>electron-volt</b>: the energy one electron gains crossing 1 V, $1\text{ eV}=1.602\times10^{-19}$ J. Chemical bonds are a few eV, visible photons about 2–3 eV.</p>

<h3>6. Capacitors: storing charge and energy</h3>
<p>Two conductors separated by an insulator form a <b>capacitor</b>. Connect it to a battery and charge $+Q$ collects on one plate and $-Q$ on the other, in proportion to the voltage: $Q=CV$, where the <b>capacitance</b> $C$ is in farads. For parallel plates of area $A$ and separation $d$, $C=\frac{\varepsilon_r\varepsilon_0A}d$: bigger plates hold more charge, and closer plates mean a stronger field for the same voltage. Charging it takes work, since each extra bit of charge must be pushed against the charge already there; the stored energy is $\frac12CV^2$. Capacitors smooth power supplies, store energy for camera flashes and defibrillators, and are the memory cells in your computer's RAM.</p>
<p>An insulating material between the plates, a <b>dielectric</b>, raises $C$ by its relative permittivity $\varepsilon_r$. Its molecules polarise, lining up slightly so their charges partly cancel the field. Water's $\varepsilon_r$ is about 80, which explains why water dissolves salts so well: it weakens the attraction between Na⁺ and Cl⁻ ions 80-fold, so they can drift apart.</p>

<h3>7. Electrostatics in living cells</h3>
<p>A cell membrane is a capacitor: two conducting salt solutions separated by a 5 nm insulating layer of lipid, with a capacitance of about 1 µF per cm². Ion pumps maintain a resting potential of about −70 mV across it (inside negative). That small voltage across a tiny thickness gives a field of about $10^7$ V/m, stronger than the field that makes lightning in air. Nerve signals are rapid changes in this potential, and the opening and closing of membrane channels is controlled by this field.</p>
<!--fig-->

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: Coulomb's law</b><p>Find the force between two 1 µC charges 10 cm apart.</p>
<p>$F=\frac{8.99\times10^9\times(10^{-6})^2}{0.1^2}=0.90$ N, about the weight of a 90 g object, from charges of a millionth of a coulomb.</p></div>

<div class="ex"><b>Example 2: an electron gun</b><p>An electron accelerates from rest through 1000 V. Find its kinetic energy and speed.</p>
<p>$KE=e\Delta V=1000$ eV $=1.6\times10^{-16}$ J. $v=\sqrt{\frac{2KE}m}=\sqrt{\frac{3.2\times10^{-16}}{9.11\times10^{-31}}}=1.9\times10^7$ m/s, about 6% of the speed of light. This is how electron microscopes and old TV tubes made their beams.</p></div>

<div class="ex"><b>Example 3: a capacitor</b><p>A 10 µF capacitor is charged to 12 V. Find the charge and stored energy.</p>
<p>$Q=CV=120$ µC. $E=\frac12CV^2=\frac12\times10^{-5}\times144=0.72$ mJ.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Forgetting that fields and forces are vectors.</b> Add components, not magnitudes.</p>
<p><b>Confusing potential and potential energy.</b> $V$ is per unit charge; energy is $qV$.</p>
<p><b>Confusing field and potential.</b> The field can be zero where the potential isn't (inside a charged conductor), and vice versa.</p>
<p><b>Sign errors with electrons.</b> A negative charge is pushed opposite to the field, toward higher potential.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why are everyday objects not torn apart by electric forces?</li>
<li>Why must the field inside a conductor be zero in equilibrium?</li>
<li>Explain the relation between field and potential using a "downhill" picture.</li>
<li>Why does a dielectric raise a capacitor's capacitance?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Force between two 1 µC charges 10 cm apart?</p><details><summary>Show solution</summary><p>0.90 N.</p></details></div>
<div class="prob"><p>An electron is accelerated through 1000 V. Its kinetic energy in eV and J? Its speed?</p><details><summary>Show solution</summary><p>1000 eV $=1.6\times10^{-16}$ J; $1.9\times10^7$ m/s.</p></details></div>
<div class="prob"><p>A 10 µF capacitor at 12 V: charge and stored energy?</p><details><summary>Show solution</summary><p>120 µC; 0.72 mJ.</p></details></div>
<div class="prob"><p>What is the field across a membrane 5 nm thick with 70 mV across it?</p><details><summary>Show solution</summary><p>$\frac{0.07}{5\times10^{-9}}=1.4\times10^7$ V/m.</p></details></div>
<div class="prob"><p>Compare the electric and gravitational forces between two protons.</p><details><summary>Show solution</summary><p>$\frac{ke^2}{Gm_p^2}=\frac{8.99\times10^9\times(1.6\times10^{-19})^2}{6.67\times10^{-11}\times(1.67\times10^{-27})^2}\approx1.2\times10^{36}$. Distance cancels.</p></details></div>
<div class="prob"><p>Two charges, $+2$ µC at $x=0$ and $-2$ µC at $x=0.2$ m. What is the field at the midpoint?</p><details><summary>Show solution</summary><p>Each contributes $\frac{8.99\times10^9\times2\times10^{-6}}{0.1^2}=1.8\times10^6$ N/C, both pointing toward the negative charge (+$x$): total $3.6\times10^6$ N/C in the $+x$ direction.</p></details></div>
<div class="prob"><p>A parallel-plate capacitor has plates 10 cm × 10 cm, 1 mm apart, in air. Find its capacitance.</p><details><summary>Show solution</summary><p>$C=\frac{8.85\times10^{-12}\times0.01}{0.001}=88.5$ pF. Tiny: that's why practical capacitors roll up thin foils with a dielectric.</p></details></div>
<div class="prob"><p>Two parallel plates 2 cm apart have 500 V across them. What is the field, and what force acts on an electron between them?</p><details><summary>Show solution</summary><p>$E=\frac Vd=25{,}000$ V/m. $F=eE=4.0\times10^{-15}$ N, toward the positive plate.</p></details></div>
</div>
''', ['d2-3', 'd1-17'])
