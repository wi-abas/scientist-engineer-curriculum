L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-21', 'Advanced', r'''
<p>Fire electrons one at a time at a screen with two narrow slits, and record where each lands on a detector behind it. Each electron arrives as a single dot at a single place, exactly as a particle should. But after thousands of dots, a pattern emerges: bright and dark stripes, the interference fringes of a wave passing through both slits. There are places on the screen that electrons never reach when both slits are open, yet do reach when one slit is covered. Opening a second route made some landing spots <em>less</em> likely. No picture of tiny balls can explain that, and no picture of a spread-out wave explains the single dots. <b>Quantum mechanics</b> is the theory that handles both at once. It explains why atoms are stable and have sharp colours, why chemistry works, and how lasers, transistors, MRI and quantum computers function. It is strange, but it is the most precisely tested theory in science. This lesson builds it step by step from the experiments that forced it.</p>

<h2>Core ideas</h2>

<h3>1. Why classical physics failed</h3>
<p>Around 1900, several experiments refused to fit. Hot objects should, by classical theory, radiate infinite energy at short wavelengths; Planck fixed this by assuming light energy comes in packets, $E=hf$, with $h=6.626\times10^{-34}$ J·s. In the <b>photoelectric effect</b>, light knocks electrons out of a metal, but only above a threshold frequency, however bright the light. Einstein explained it: light consists of <b>photons</b>, each carrying $E=hf$, and one photon ejects one electron. A 400 nm violet photon carries $\frac{1240}{400}=3.10$ eV (using $E[\text{eV}]=\frac{1240}{\lambda[\text{nm}]}$), enough to free an electron from sodium (which needs 2.28 eV); a 700 nm red photon carries 1.77 eV and frees none, no matter how many arrive. Atoms emit only sharp, specific colours, and a classical electron orbiting a nucleus should radiate its energy away and spiral in within about $10^{-11}$ s.</p>
<p>De Broglie proposed the reverse of Einstein's idea: if waves can act like particles, particles can act like waves, with wavelength $\lambda=\frac hp$. For a 0.145 kg baseball at 40 m/s, $\lambda=1.1\times10^{-34}$ m, absurdly small. For an electron with 100 eV of kinetic energy, $p=\sqrt{2mE}$ gives $\lambda=0.12$ nm, about the size of an atom. That is why quantum effects dominate at atomic scales and are invisible for baseballs.</p>

<h3>2. The state is a wavefunction; probabilities come from amplitudes</h3>
<p>A particle's state is described by a complex-valued <b>wavefunction</b> $\psi(x,t)$. It is not a physical wave of anything; it is a <b>probability amplitude</b>. The <b>Born rule</b> says the probability of finding the particle between $x$ and $x+dx$ is $|\psi(x)|^2dx$, so the total $\int|\psi|^2dx=1$.</p>
<p>The key rule: when there are two indistinguishable ways for something to happen, the <em>amplitudes</em> add, not the probabilities. At a point on the screen, $\psi=\psi_1+\psi_2$ (through slit 1 or slit 2), and</p>
$$|\psi_1+\psi_2|^2=|\psi_1|^2+|\psi_2|^2+2\,\text{Re}(\psi_1^*\psi_2).$$
<p>The last term, the interference term, can be negative. Where $\psi_2=-\psi_1$, the probability is zero even though each slit alone would send electrons there. That is the dark fringe in the opening puzzle. If you place a detector to record which slit each electron used, the two routes become distinguishable, you must add probabilities instead, the cross term disappears, and so do the fringes.</p>

<h3>3. The Schrödinger equation, from a free wave</h3>
<p>How does $\psi$ change in time? Start with the two quantum relations $E=hf=\hbar\omega$ and $p=\frac h\lambda=\hbar k$, with $\hbar=\frac{h}{2\pi}$, angular frequency $\omega$ and wavenumber $k=\frac{2\pi}\lambda$. A free particle of definite momentum is the wave $\psi=e^{i(kx-\omega t)}$. Differentiate: $\frac{\partial\psi}{\partial t}=-i\omega\psi$, so $i\hbar\frac{\partial\psi}{\partial t}=\hbar\omega\psi=E\psi$; and $\frac{\partial^2\psi}{\partial x^2}=-k^2\psi$, so $-\frac{\hbar^2}{2m}\frac{\partial^2\psi}{\partial x^2}=\frac{\hbar^2k^2}{2m}\psi=\frac{p^2}{2m}\psi$. The free particle has $E=\frac{p^2}{2m}$, so the two sides are equal. Adding a potential energy $V(x)$ gives Schrödinger's equation:</p>
$$i\hbar\frac{\partial\psi}{\partial t}=\hat H\psi,\qquad\hat H=-\frac{\hbar^2}{2m}\frac{\partial^2}{\partial x^2}+V(x).$$
<p>$\hat H$, the <b>Hamiltonian</b>, is the energy operator. Its kinetic part measures how sharply $\psi$ curves: a more wiggly wavefunction has more kinetic energy. The equation is linear (sums of solutions are solutions, which is why superpositions and interference exist) and deterministic: $\psi$ evolves smoothly and predictably. For states of definite energy, $\psi(x,t)=\phi(x)e^{-iEt/\hbar}$, and substituting gives the <b>time-independent</b> equation $\hat H\phi=E\phi$. Finding allowed energies is an eigenvalue problem.</p>

<h3>4. Observables and measurement</h3>
<p>Each measurable quantity corresponds to an operator. Position $\hat x$ multiplies by $x$. Momentum is $\hat p=-i\hbar\frac{\partial}{\partial x}$: acting on $e^{ikx}$ it returns $\hbar k\,e^{ikx}$, the momentum times the same function. Energy is $\hat H$. These operators are <b>Hermitian</b> (the infinite-dimensional version of symmetric matrices), which guarantees real eigenvalues and orthogonal eigenfunctions.</p>
<p>The measurement rule: write the state in the operator's eigenfunctions, $\psi=\sum_nc_n\phi_n$. A measurement returns one eigenvalue $a_n$, with probability $|c_n|^2$, and afterwards the state is $\phi_n$ (a repeated measurement gives the same answer). The average over many identical experiments is $\langle A\rangle=\sum|c_n|^2a_n=\int\psi^*\hat A\psi\,dx$. What a measurement "really" is remains debated (Copenhagen, many-worlds, decoherence-based views), but every interpretation makes the same predictions.</p>

<h3>5. Particle in a box: confinement makes energy discrete</h3>
<p>Trap a particle between impenetrable walls at $x=0$ and $x=L$. Inside, $V=0$, so $-\frac{\hbar^2}{2m}\phi''=E\phi$, whose solutions are sines and cosines. The particle cannot be in the walls, so $\phi(0)=\phi(L)=0$. The cosine fails at 0, and $\sin kx$ vanishes at $L$ only if $kL=n\pi$. So only whole numbers of half-wavelengths fit, like a guitar string:</p>
$$\phi_n=\sqrt{\tfrac2L}\sin\frac{n\pi x}{L},\qquad E_n=\frac{\hbar^2k^2}{2m}=\frac{n^2h^2}{8mL^2},\quad n=1,2,3,\dots$$
<p>Three lessons follow. Energy is <b>quantised</b>, not because of any special rule, but because a wave confined to a region can only take shapes that fit. The lowest energy is not zero: a particle confined to a box can never be at rest. And smaller boxes give larger spacings ($E\propto\frac1{L^2}$). For an electron in a 1 nm box, $E_1=\frac{(6.63\times10^{-34})^2}{8\times9.11\times10^{-31}\times10^{-18}}=6.0\times10^{-20}$ J $=0.376$ eV. Explore the states and how they depend on box size:</p>
<div class="viz" data-viz="pbox"></div>
<p>This is the principle behind quantum dots, tiny semiconductor crystals whose colour is set by their size.</p>

<h3>6. The harmonic oscillator and tunnelling</h3>
<p>For a particle on a spring, $V=\frac12m\omega^2x^2$, the allowed energies are $E_n=\hbar\omega(n+\frac12)$: an evenly spaced ladder starting at a <b>zero-point energy</b> $\frac12\hbar\omega$. Molecular vibrations follow this ladder (which is why infrared spectra show sharp lines), as do the vibrations of crystals (phonons) and each mode of the electromagnetic field (whose quanta are photons).</p>
<p>Now let a particle of energy $E$ meet a barrier of height $V&gt;E$. Classically it must bounce. Inside the barrier, Schrödinger's equation reads $\phi''=\frac{2m(V-E)}{\hbar^2}\phi=\kappa^2\phi$, whose solutions are exponentials, not oscillations: $\phi\propto e^{-\kappa x}$ with $\kappa=\frac{\sqrt{2m(V-E)}}{\hbar}$. The wavefunction decays inside the barrier but does not vanish, so if the barrier is thin some amplitude emerges on the far side. The transmission probability is roughly $e^{-2\kappa d}$ for width $d$. For an electron 1 eV below the barrier top, $\kappa=5.1\times10^9$ m⁻¹; through 0.5 nm the probability is $e^{-5.1}\approx0.006$, through 1 nm only $4\times10^{-5}$. <b>Tunnelling</b> explains alpha decay, fusion in the Sun (protons tunnel through their electric repulsion), flash memory, and the scanning tunnelling microscope: with a 4 eV barrier, the current drops about eightfold for every extra 0.1 nm of gap, so the tip can sense single atoms.</p>

<h3>7. Uncertainty, and the size of atoms</h3>
<p>$\Delta x\,\Delta p\ge\frac\hbar2$. This is not about clumsy instruments. A wavefunction concentrated in a small region must be built by adding many waves of different wavelengths, hence many momenta, just as a short sound pulse must contain many frequencies. A single pure wavelength (definite momentum) extends forever.</p>
<p>Uncertainty sets the size of atoms. Squeeze an electron to within a radius $r$ of a proton and its momentum is at least about $\frac\hbar r$, so its kinetic energy is about $\frac{\hbar^2}{2mr^2}$. Its electric potential energy is $-\frac{ke^2}{r}$. Smaller $r$ lowers the potential energy but raises the kinetic energy. Minimise the total: $\frac{dE}{dr}=-\frac{\hbar^2}{mr^3}+\frac{ke^2}{r^2}=0$ gives $r=\frac{\hbar^2}{mke^2}=0.053$ nm, and $E=-\frac{ke^2}{2r}=-13.6$ eV. This rough argument lands exactly on the true radius and energy of hydrogen's ground state. Atoms are stable because the electron cannot fall in without its kinetic energy blowing up.</p>
<p>The full solution for hydrogen gives $E_n=-\frac{13.6\text{ eV}}{n^2}$, with orbitals labelled by quantum numbers $n,\ell,m$; that is the subject of the next lesson and the foundation of chemistry.</p>

<h3>8. Spin, qubits and Dirac notation</h3>
<p>Particles also carry an intrinsic angular momentum, <b>spin</b>. An electron's spin measured along any axis gives only $+\frac\hbar2$ or $-\frac\hbar2$. Its state is a two-component vector: $|\psi\rangle=\alpha|{\uparrow}\rangle+\beta|{\downarrow}\rangle$ with $|\alpha|^2+|\beta|^2=1$. In Dirac's notation, a <b>ket</b> $|\psi\rangle$ is a state vector, a <b>bra</b> $\langle\phi|$ is its conjugate transpose, and $\langle\phi|\psi\rangle$ is their inner product, the amplitude to find $\psi$ in state $\phi$. Quantum mechanics is linear algebra on complex vector spaces, and a two-state system like this is exactly a <b>qubit</b>. Proton spins in a magnetic field split into two energy levels; radio waves at the matching frequency flip them. That is NMR, and MRI.</p>

<h3>9. Many particles: entanglement and exclusion</h3>
<p>Two particles share a single wavefunction. Some joint states cannot be written as "particle A's state times particle B's state". Such states are <b>entangled</b>, for example $\frac1{\sqrt2}(|{\uparrow\downarrow}\rangle-|{\downarrow\uparrow}\rangle)$: neither spin has a definite direction, but measured along the same axis they always come out opposite, however far apart. This cannot send signals faster than light (each side alone sees random results), yet Bell-test experiments (Nobel Prize 2022) show that no theory with pre-set local answers can reproduce the correlations.</p>
<p>Identical fermions, such as electrons, must have wavefunctions that change sign when two particles are swapped. If two were in the same state, swapping them would change nothing, yet must flip the sign, so the wavefunction would be zero. Hence the <b>Pauli exclusion principle</b>: no two electrons share a quantum state. This forces electrons into successive shells and builds the periodic table.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a quantum-dot photon</b><p>An electron in a 1 nm box drops from $n=2$ to $n=1$. What photon is emitted?</p>
<p>$E_1=0.376$ eV, so $E_2-E_1=(4-1)E_1=1.13$ eV and $\lambda=\frac{1240}{1.13}\approx1100$ nm, near infrared. Halve the box and every energy quadruples: 4.5 eV, ultraviolet. Size tunes colour.</p></div>

<div class="ex"><b>Example 2: measurement probabilities</b><p>A particle in a box is in $\psi=\frac{1}{\sqrt3}\phi_1+\sqrt{\frac23}\phi_2$. What are the possible energies, their probabilities and the average?</p>
<p>Outcomes $E_1$ with probability $\frac13$ and $E_2=4E_1$ with probability $\frac23$. Average: $\frac13E_1+\frac23\times4E_1=3E_1$. Note that no single measurement ever gives $3E_1$.</p></div>

<div class="ex"><b>Example 3: de Broglie wavelength of an electron</b><p>Find the wavelength of an electron with kinetic energy 50 eV.</p>
<p>$p=\sqrt{2mE}=\sqrt{2\times9.11\times10^{-31}\times50\times1.6\times10^{-19}}=3.82\times10^{-24}$ kg·m/s. $\lambda=\frac{h}{p}=\frac{6.63\times10^{-34}}{3.82\times10^{-24}}=0.17$ nm, comparable to atomic spacings in crystals, which is why electrons diffract from them (and why electron microscopes resolve atoms).</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>"The electron is a tiny ball orbiting the nucleus."</b> It is described by a wavefunction; the orbital is a probability distribution, not a path.</p>
<p><b>"Uncertainty is measurement disturbance."</b> It is a property of the state itself, a consequence of wave mathematics.</p>
<p><b>"Observation requires a conscious observer."</b> Any interaction that records which-path information (decoherence) destroys interference.</p>
<p><b>"Entanglement allows faster-than-light messages."</b> It produces correlations, not controllable signals.</p>
<p><b>Adding probabilities instead of amplitudes.</b> For indistinguishable alternatives, add amplitudes first, then square.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does opening a second slit make some landing points less likely?</li>
<li>Derive the free-particle Schrödinger equation from $E=\hbar\omega$, $p=\hbar k$ and $E=\frac{p^2}{2m}$.</li>
<li>Why does confining a particle quantise its energy, and why is the lowest energy not zero?</li>
<li>Why does a wavefunction decay exponentially inside a barrier rather than vanish?</li>
<li>Use the uncertainty principle to estimate the size of a hydrogen atom.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find the de Broglie wavelength of an electron with kinetic energy 50 eV.</p><details><summary>Show solution</summary><p>$p=\sqrt{2mE}=3.82\times10^{-24}$ kg·m/s; $\lambda=h/p=0.17$ nm.</p></details></div>
<div class="prob"><p>A state is $\psi=\frac{1}{\sqrt3}\phi_1+\sqrt{\frac23}\phi_2$ in a box. What is the probability of measuring $E_2$, and the expected energy?</p><details><summary>Show solution</summary><p>$\frac23$. $\langle E\rangle=\frac13E_1+\frac23(4E_1)=3E_1$.</p></details></div>
<div class="prob"><p>Show that $\phi_n=\sin(n\pi x/L)$ satisfies $-\frac{\hbar^2}{2m}\phi''=E\phi$ and find $E$.</p><details><summary>Show solution</summary><p>$\phi''=-(n\pi/L)^2\phi$, so $E=\frac{\hbar^2n^2\pi^2}{2mL^2}=\frac{n^2h^2}{8mL^2}$.</p></details></div>
<div class="prob"><p>An electron is confined to 0.1 nm (an atom). Estimate the minimum momentum spread and kinetic energy.</p><details><summary>Show solution</summary><p>$\Delta p\gtrsim\frac{\hbar}{2\Delta x}=5.3\times10^{-25}$ kg·m/s; $E\sim\frac{(\Delta p)^2}{2m}\approx1$ eV. An order-of-magnitude estimate consistent with atomic energies of a few eV.</p></details></div>
<div class="prob"><p>A qubit is in $\frac{1}{\sqrt2}(|0\rangle+i|1\rangle)$. What are the probabilities of measuring 0 and 1?</p><details><summary>Show solution</summary><p>$|1/\sqrt2|^2=\frac12$ and $|i/\sqrt2|^2=\frac12$. The phase $i$ does not change these probabilities but does affect interference in later operations.</p></details></div>
<div class="prob"><p>Light of 500 nm hits a metal with work function 2.0 eV. What is the maximum kinetic energy of the ejected electrons? What happens if the light is twice as bright?</p><details><summary>Show solution</summary><p>Photon energy $\frac{1240}{500}=2.48$ eV, so $2.48-2.0=0.48$ eV. Twice the brightness doubles the number of electrons, not their energy.</p></details></div>
<div class="prob"><p>By what factor does tunnelling probability change if a barrier's width doubles from 0.5 nm to 1 nm (electron 1 eV below the top)?</p><details><summary>Show solution</summary><p>$e^{-2\kappa d}$ with $2\kappa\times0.5\text{ nm}=5.1$: from $e^{-5.1}=6\times10^{-3}$ to $e^{-10.2}=4\times10^{-5}$, about 170 times smaller.</p></details></div>
<div class="prob"><p>A CO molecule vibrates with level spacing $\hbar\omega=0.266$ eV. What is its zero-point energy, and what wavelength of infrared light excites it from $n=0$ to $n=1$?</p><details><summary>Show solution</summary><p>Zero-point $\frac12\hbar\omega=0.133$ eV. Photon $0.266$ eV: $\lambda=\frac{1240}{0.266}=4660$ nm $=4.7$ µm (2140 cm⁻¹).</p></details></div>
</div>
''', ['d1-8', 'd1-20', 'd2-9', 'd1-33'])
