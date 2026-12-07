L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-24', 'Advanced', r'''
<p>A proton is made of three quarks: two "up" quarks and one "down". Their masses, measured in energy units, are about 2.2, 2.2 and 4.7 MeV, adding up to roughly 9 MeV. The proton itself weighs 938 MeV. So 99% of the proton's mass, and therefore 99% of the mass of you, your chair and the Earth, is not the mass of any particle in it. Where does it come from? And why does a free neutron, almost identical to a proton, fall apart in about 15 minutes, while no proton has ever been seen to decay at all? Answering such questions is the job of <b>particle physics</b>. Its current answer, the <b>Standard Model</b>, describes all known matter with 12 matter particles, explains three of the four forces as the exchange of other particles, and has passed every experimental test for 50 years. This lesson builds it up from a few principles: forces are carried by particles, symmetries dictate those forces, and conservation laws keep the books.</p>

<h2>Core ideas</h2>

<h3>1. The matter particles</h3>
<p>All matter is built from <b>fermions</b>, particles with spin $\frac12$ that obey the Pauli exclusion principle. They come in two families, <b>quarks</b> (which feel the strong force) and <b>leptons</b> (which do not), and each family comes in three <b>generations</b>.</p>
<table><tr><th></th><th>Generation 1</th><th>Generation 2</th><th>Generation 3</th></tr>
<tr><td>Up-type quarks (charge $+\frac23$)</td><td>up</td><td>charm</td><td>top</td></tr>
<tr><td>Down-type quarks ($-\frac13$)</td><td>down</td><td>strange</td><td>bottom</td></tr>
<tr><td>Charged leptons ($-1$)</td><td>electron</td><td>muon</td><td>tau</td></tr>
<tr><td>Neutrinos (0)</td><td>$\nu_e$</td><td>$\nu_\mu$</td><td>$\nu_\tau$</td></tr></table>
<p>Check that the charges work. A proton is uud: $\frac23+\frac23-\frac13=+1$. A neutron is udd: $\frac23-\frac13-\frac13=0$. Everything around you is made of first-generation particles: up and down quarks in nuclei, plus electrons. The second and third generations are heavier copies (the muon is 207 times the electron's mass, the top quark nearly as heavy as a gold atom) that decay quickly into the first. Every particle also has an <b>antiparticle</b> with the same mass and opposite charge; when they meet they can annihilate into energy, as in a PET scanner.</p>

<h3>2. Forces are exchanges of particles</h3>
<p>In quantum field theory, every particle is a ripple in a field filling all space, and two particles interact by exchanging a ripple of a force field: a <b>force-carrying boson</b>. Two electrons repel by exchanging photons. These exchanged particles are "virtual": they borrow energy for a short time, as the energy–time uncertainty relation allows.</p>
<p>That gives a beautiful estimate of a force's range. To create a carrier of mass $m$ you must borrow energy $mc^2$, which can be kept for a time of about $\frac{\hbar}{mc^2}$. Even moving near light speed, the carrier gets only about $c\times\frac{\hbar}{mc^2}=\frac{\hbar}{mc}$ before it must be repaid. So <b>range $\approx\frac{\hbar}{mc}$</b>. Using $\hbar c=197$ MeV·fm:</p>
<ul><li>The photon is massless, so electromagnetism has infinite range (falling as $\frac1{r^2}$).</li>
<li>The W boson has mass 80.4 GeV: range $\frac{197\text{ MeV·fm}}{80{,}400\text{ MeV}}=0.0025$ fm $=2.5\times10^{-18}$ m. The weak force is short-ranged because its carriers are heavy.</li>
<li>Yukawa used this in 1935 in reverse: the force between nucleons reaches about 1.4 fm, so he predicted a carrier of about $\frac{197}{1.4}\approx140$ MeV. The pion, found in 1947, has 140 MeV.</li></ul>
<p><b>Feynman diagrams</b> are a shorthand for these exchanges: lines for particles, vertices where a carrier is emitted or absorbed. Each vertex contributes a factor of the force's coupling strength, so diagrams with more vertices matter less when the coupling is small.</p>

<h3>3. Electromagnetism and the weak force</h3>
<p>The quantum theory of electromagnetism, <b>quantum electrodynamics</b> (QED), has coupling $\alpha=\frac{e^2}{4\pi\varepsilon_0\hbar c}\approx\frac1{137}$. Because $\alpha$ is small, adding diagrams with more vertices gives ever smaller corrections, and QED predicts the electron's magnetic moment correctly to about 12 significant figures, the most precise prediction in science.</p>
<p>The <b>weak force</b> is the only one that changes one kind of particle into another (it changes "flavour"). In beta decay, a down quark inside a neutron turns into an up quark by emitting a W⁻, which immediately becomes an electron and an antineutrino: $d\to u+W^-\to u+e^-+\bar\nu_e$. The neutron (udd) has become a proton (uud). The energy available is the mass difference: $939.57-938.27-0.51=0.78$ MeV. Because the W is so heavy, borrowing it is very unlikely, which is why weak decays are slow: the free neutron lives about 15 minutes, against $10^{-23}$ s for typical strong decays. At energies near 100 GeV the weak and electromagnetic forces merge into one <b>electroweak</b> force; the W⁺, W⁻ and Z (91.2 GeV) are its heavy carriers and the photon its massless one.</p>

<h3>4. The strong force: colour and confinement</h3>
<p>Quarks carry a second kind of charge, called <b>colour</b>, which comes in three types (whimsically named red, green, blue). The carriers are 8 <b>gluons</b>, and the theory is <b>quantum chromodynamics</b> (QCD). The crucial difference from electromagnetism: gluons carry colour themselves, so they attract other gluons. The field between two quarks does not spread out like electric field lines; it is squeezed into a narrow tube whose energy grows in proportion to length, about 1 GeV per fm. Pulling quarks apart costs ever more energy, until it becomes cheaper to create a new quark–antiquark pair from that energy, and you end with two particles, never a free quark. This is <b>confinement</b>: quarks are only seen in colourless combinations, <b>baryons</b> (three quarks, one of each colour, like the proton) and <b>mesons</b> (a quark and an antiquark, like the pion $u\bar d$).</p>
<p>This answers the opening puzzle. Inside the proton, quarks and gluons move at nearly light speed in an intensely energetic, confined field. By $E=mc^2$, that energy has mass. About 99% of the proton's 938 MeV is the energy of the quark motion and the gluon field, and only about 1% is the quarks' own masses.</p>

<h3>5. The Higgs field</h3>
<p>Symmetry arguments (below) require the W and Z to be massless, like the photon, yet they weigh 80 and 91 GeV. The resolution, proposed in 1964, is a field filling all of space, the <b>Higgs field</b>, which has a non-zero value even in empty space. Particles that interact with it are slowed, behaving as if they have mass; the stronger the interaction, the heavier the particle. The W, Z, quarks and charged leptons all get their masses this way; the photon and gluons do not interact and stay massless. A ripple in the Higgs field is the <b>Higgs boson</b>, discovered at CERN in 2012 with mass 125 GeV. Note the division of labour: the Higgs explains the masses of elementary particles, but most of the mass of ordinary matter comes from QCD binding energy.</p>

<h3>6. Symmetry is the organising principle</h3>
<p>Why these forces and not others? In the Standard Model each force follows from requiring the equations to keep the same form under a certain transformation applied independently at every point in space and time (a <b>local gauge symmetry</b>). Demanding this forces you to introduce a field that compensates the changes, and that field is the force carrier. Electromagnetism comes from the symmetry group U(1) (rotating a particle's quantum phase), the weak force from SU(2), and the strong force from SU(3) (rotating among three colours). The number of carriers is fixed by the group: SU(3) has $3^2-1=8$ generators, hence 8 gluons. By <b>Noether's theorem</b>, every continuous symmetry also gives a conservation law: time symmetry gives energy conservation, space symmetry momentum, phase symmetry electric charge.</p>

<h3>7. Conservation laws as bookkeeping</h3>
<p>To decide whether a reaction can happen, check:</p>
<ul><li><b>Energy:</b> the products' total mass cannot exceed what is available.</li>
<li><b>Electric charge.</b></li>
<li><b>Baryon number:</b> quarks count $+\frac13$, antiquarks $-\frac13$; so protons and neutrons count +1.</li>
<li><b>Lepton number</b> for each generation: electron and $\nu_e$ count +1, positron and $\bar\nu_e$ count −1.</li></ul>
<p>Check neutron decay $n\to p+e^-+\bar\nu_e$: charge $0=1-1+0$ ✓; baryon number $1=1$ ✓; electron lepton number $0=0+1-1$ ✓. The antineutrino is required to balance the books, which is how Pauli predicted the neutrino in 1930. Now proton decay: the proton is the lightest baryon, so conserving baryon number leaves it nothing to decay into. That is why it is stable; experiments show its lifetime exceeds $10^{34}$ years.</p>

<h3>8. How we know, and what is missing</h3>
<p>Particles are made by colliding others at high energy: by $E=mc^2$, a collision with enough energy can create new massive particles. The LHC collides protons at 13.6 TeV, and detectors the size of buildings track the debris. Discoveries require "5σ" significance: a chance below about 1 in 3.5 million that a background fluctuation alone produced the signal. Particle physicists use units where $\hbar=c=1$, so masses, energies and momenta are all quoted in GeV (the proton is 0.938 GeV).</p>
<p>Open problems remain. Neutrinos have small masses (they oscillate between types), not in the original model. Dark matter, about 85% of the universe's matter, is no known particle. The universe has far more matter than antimatter, which the Standard Model cannot explain. Nobody knows why there are three generations or why the masses are what they are. And gravity is not included at all. Candidates such as supersymmetry, axions and sterile neutrinos are being searched for; none is confirmed.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: range of the strong nuclear force</b><p>Estimate the range of a force carried by the pion (140 MeV) and by the Z (91.2 GeV).</p>
<p>Pion: $\frac{\hbar c}{mc^2}=\frac{197}{140}=1.4$ fm, about the size of a nucleon, which is why nuclear forces act only between neighbours. Z: $\frac{197}{91{,}200}=0.0022$ fm. The 650-fold mass ratio becomes a 650-fold range ratio.</p></div>

<div class="ex"><b>Example 2: allowed or forbidden?</b><p>Which of these can happen? (a) $p\to n+e^++\nu_e$ for a free proton; (b) $\mu^-\to e^-+\bar\nu_e+\nu_\mu$; (c) $p\to e^++\gamma$.</p>
<p>(a) Conserves charge, baryon and lepton number, but $m_n&gt;m_p$: forbidden for a free proton by energy. Inside some nuclei the binding energy pays the difference, and this is β⁺ decay. (b) Charge $-1=-1$ ✓; electron lepton number $0=1-1$ ✓; muon lepton number $1=1$ ✓; energy 105.7 MeV available ✓. Allowed: this is how muons decay. (c) Charge ✓ but baryon number $1\to0$: forbidden (never observed).</p></div>

<div class="ex"><b>Example 3: making a Z boson</b><p>An electron and a positron collide head-on with equal energies. What beam energy is needed to make a Z (91.2 GeV)?</p>
<p>With equal and opposite momenta, the total momentum is zero, so all the energy can become mass: $2E=91.2$ GeV, $E=45.6$ GeV per beam. CERN's LEP collider ran at exactly this energy in the 1990s and produced millions of Z bosons.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>"The Higgs gives everything its mass."</b> It gives elementary particles their masses; most of the mass of protons and neutrons (and so of you) is QCD field energy.</p>
<p><b>Thinking quarks can be isolated with enough energy.</b> Pulling harder creates new quark pairs; quarks are confined.</p>
<p><b>Confusing the weak force with "weak" in strength alone.</b> At very short distances it is comparable to electromagnetism; it seems weak at low energy because its carriers are heavy.</p>
<p><b>Forgetting lepton number.</b> A decay producing an electron must also produce an antineutrino (or absorb a neutrino).</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Check the charges of the proton and neutron from their quark content.</li>
<li>Derive the estimate range $\approx\frac{\hbar}{mc}$ and apply it to the W boson.</li>
<li>Why are quarks never seen alone?</li>
<li>Where does most of the proton's mass come from?</li>
<li>Use conservation laws to explain why the proton is stable but the neutron is not.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Check the charges of the proton (uud), neutron (udd) and the Δ⁺⁺ (uuu).</p><details><summary>Show solution</summary><p>$\frac23+\frac23-\frac13=1$; $\frac23-\frac13-\frac13=0$; $3\times\frac23=+2$.</p></details></div>
<div class="prob"><p>In β⁻ decay, which quark changes, and which boson mediates it?</p><details><summary>Show solution</summary><p>A down quark becomes an up quark, emitting a virtual W⁻ that decays into an electron and an electron antineutrino.</p></details></div>
<div class="prob"><p>Why is the weak force short-ranged while electromagnetism is long-ranged?</p><details><summary>Show solution</summary><p>Its carriers are massive; a virtual particle of mass $m$ can travel only about $\frac{\hbar}{mc}\approx2\times10^{-18}$ m for the W. The photon is massless.</p></details></div>
<div class="prob"><p>What is the quark content and charge of the π⁺ meson ($u\bar d$) and the π⁻?</p><details><summary>Show solution</summary><p>π⁺: $\frac23+\frac13=+1$ (the anti-down has charge $+\frac13$). π⁻ is $d\bar u$: $-\frac13-\frac23=-1$.</p></details></div>
<div class="prob"><p>Is $n\to p+e^-$ (with nothing else) allowed? Why not?</p><details><summary>Show solution</summary><p>Charge and baryon number balance, but electron lepton number goes from 0 to 1. An antineutrino is needed; historically, the missing energy and spin in this decay led Pauli to predict it.</p></details></div>
<div class="prob"><p>What minimum photon energy can create an electron–positron pair (near a nucleus, which absorbs momentum)?</p><details><summary>Show solution</summary><p>Twice the electron rest energy: $2\times0.511=1.022$ MeV.</p></details></div>
<div class="prob"><p>How many gluons would a theory with symmetry group SU(4) have?</p><details><summary>Show solution</summary><p>$4^2-1=15$.</p></details></div>
<div class="prob"><p>A collision produces a peak at 125 GeV with 5σ significance. Roughly how likely is it that a background fluctuation alone made it?</p><details><summary>Show solution</summary><p>About $3\times10^{-7}$, one in 3.5 million (one-sided Gaussian tail at 5σ).</p></details></div>
</div>
''', ['d2-21', 'd2-23'])
