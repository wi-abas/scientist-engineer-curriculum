L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-16', 'Advanced', r'''
<p>In the early 1860s, James Clerk Maxwell was trying to write the known laws of electricity and magnetism as one consistent set of equations. They didn't fit together: one of them broke charge conservation. To fix it he added a single new term. When he then combined the equations, they predicted waves of electric and magnetic field, travelling through empty space at a speed he could compute from two numbers measured with batteries, coils and capacitors on a lab bench. The number came out at about 310,000 km/s, close to the measured speed of light. "We can scarcely avoid the inference," he wrote, "that light consists in the transverse undulations of the same medium which is the cause of electric and magnetic phenomena." Light is an electromagnetic wave. Four equations describe all of classical electricity, magnetism and optics, and they underlie electrical engineering, antennas, radio, optics and photonics. You need divergence, curl and the divergence and Stokes theorems, plus electrostatics, magnetism and induction.</p>

<h2>Core ideas</h2>

<h3>1. The four equations</h3>
<p>Each one is a law you have already met, written so that it holds at every point of space. The integral forms speak about surfaces and loops; the differential forms, obtained from the divergence and Stokes theorems, say the same thing locally. Together with the <b>Lorentz force</b> $\mathbf F=q(\mathbf E+\mathbf v\times\mathbf B)$, which tells charges how fields push them, they are the whole of classical electromagnetism.</p>
<table><tr><th>Name</th><th>Integral form</th><th>Differential form</th><th>Meaning</th></tr>
<tr><td>Gauss (E)</td><td>$\oint\mathbf E\cdot d\mathbf A=\frac{Q_{\text{enc}}}{\varepsilon_0}$</td><td>$\nabla\cdot\mathbf E=\frac\rho{\varepsilon_0}$</td><td>charges are sources of $\mathbf E$</td></tr>
<tr><td>Gauss (B)</td><td>$\oint\mathbf B\cdot d\mathbf A=0$</td><td>$\nabla\cdot\mathbf B=0$</td><td>no magnetic monopoles</td></tr>
<tr><td>Faraday</td><td>$\oint\mathbf E\cdot d\mathbf l=-\frac{d\Phi_B}{dt}$</td><td>$\nabla\times\mathbf E=-\frac{\partial\mathbf B}{\partial t}$</td><td>changing $\mathbf B$ makes circulating $\mathbf E$</td></tr>
<tr><td>Ampère–Maxwell</td><td>$\oint\mathbf B\cdot d\mathbf l=\mu_0I+\mu_0\varepsilon_0\frac{d\Phi_E}{dt}$</td><td>$\nabla\times\mathbf B=\mu_0\mathbf J+\mu_0\varepsilon_0\frac{\partial\mathbf E}{\partial t}$</td><td>currents and changing $\mathbf E$ make circulating $\mathbf B$</td></tr></table>

<h3>2. Reading them as pictures</h3>
<p>Using the meanings of divergence (sources) and curl (swirl):</p>
<ul>
<li><b>Gauss's law:</b> electric field lines start and end on charges; the divergence of $\mathbf E$ at a point is the charge density there.</li>
<li><b>No monopoles:</b> magnetic field lines never start or end; there is no "magnetic charge".</li>
<li><b>Faraday:</b> wherever the magnetic field is changing, the electric field swirls around the direction of change. This is induction, now as a statement about fields in empty space, with or without a wire.</li>
<li><b>Ampère–Maxwell:</b> magnetic fields swirl around currents, and also around changing electric fields.</li>
</ul>
<p>The first two say what fields are made by; the last two link $\mathbf E$ and $\mathbf B$ to each other. That linkage is where light comes from.</p>

<h3>3. Maxwell's fix: the displacement current</h3>
<p>Ampère's original law said only currents make circulating magnetic fields: $\oint\mathbf B\cdot d\mathbf l=\mu_0I_{\text{enc}}$. Consider a capacitor being charged. Draw a loop around the wire leading to it, and choose a flat surface spanning the loop: the current $I$ passes through it. Now stretch the surface into a bag that passes between the capacitor plates instead. The loop hasn't changed, so $\oint\mathbf B\cdot d\mathbf l$ hasn't either, but no current crosses the bag: the law gives two different answers.</p>
<p>The fix: between the plates the electric field is growing as charge piles up. Maxwell added a term so that a changing electric flux counts like a current, the <b>displacement current</b> $\varepsilon_0\frac{d\Phi_E}{dt}$. For the capacitor, $E=\frac Q{\varepsilon_0A}$, so $\varepsilon_0\frac{d\Phi_E}{dt}=\frac{dQ}{dt}=I$: exactly the current in the wire. Both surfaces now agree. The fix is also forced by charge conservation. The divergence of a curl is always zero, so taking the divergence of the old law would give $\nabla\cdot\mathbf J=0$, meaning charge could never pile up anywhere (false for a capacitor). With the new term, the divergence gives $\nabla\cdot\mathbf J+\frac{\partial\rho}{\partial t}=0$: the continuity equation, charge conservation.</p>

<h3>4. Deriving light</h3>
<p>In empty space there are no charges or currents ($\rho=0$, $\mathbf J=0$), and the equations become symmetric: a changing $\mathbf B$ makes a swirling $\mathbf E$, and a changing $\mathbf E$ makes a swirling $\mathbf B$. Each can sustain the other. To see what that gives, take the curl of Faraday's law and substitute Ampère–Maxwell:</p>
$$\nabla\times(\nabla\times\mathbf E)=-\frac\partial{\partial t}(\nabla\times\mathbf B)=-\mu_0\varepsilon_0\frac{\partial^2\mathbf E}{\partial t^2}.$$
<p>A vector identity gives $\nabla\times(\nabla\times\mathbf E)=\nabla(\nabla\cdot\mathbf E)-\nabla^2\mathbf E$, and Gauss's law in empty space says $\nabla\cdot\mathbf E=0$. So</p>
$$\nabla^2\mathbf E=\mu_0\varepsilon_0\frac{\partial^2\mathbf E}{\partial t^2}.$$
<p>That is the wave equation (from the waves lesson), with speed</p>
$$c=\frac1{\sqrt{\mu_0\varepsilon_0}}=2.998\times10^8\text{ m/s}.$$
<p>$\varepsilon_0$ comes from measuring forces between charges, $\mu_0$ from forces between currents. Neither involves light at all, yet together they give its speed. The same holds for $\mathbf B$. The waves are transverse ($\mathbf E$ and $\mathbf B$ perpendicular to the direction of travel and to each other) and $E=cB$. Without Maxwell's extra term there would be no wave: the displacement current is what lets a changing electric field in empty space make a magnetic field. Heinrich Hertz confirmed it in 1887 by generating and detecting radio waves.</p>

<h3>5. Potentials and gauge freedom</h3>
<p>Two of the equations can be satisfied automatically. Because $\nabla\cdot\mathbf B=0$, we can write $\mathbf B=\nabla\times\mathbf A$ for a <b>vector potential</b> $\mathbf A$ (the divergence of a curl is zero). Faraday's law then allows $\mathbf E=-\nabla\phi-\frac{\partial\mathbf A}{\partial t}$. The potentials are not unique: adding the gradient of any function to $\mathbf A$ (and adjusting $\phi$) changes no field at all. This <b>gauge freedom</b> looks like a technicality, but in quantum physics it becomes the organising principle of the Standard Model: every fundamental force is described by a field with a gauge symmetry.</p>

<h3>6. In materials, in engineering, and in relativity</h3>
<p>In matter, molecules polarise and magnetise. It's convenient to absorb those responses into $\mathbf D=\varepsilon\mathbf E$ and $\mathbf H=\frac{\mathbf B}\mu$, keeping only free charges and currents in the equations. Light in a material then travels at $\frac1{\sqrt{\mu\varepsilon}}$, slower than $c$, which gives the refractive index; the conditions that fields must satisfy at a boundary give the laws of reflection and refraction. Engineers solve Maxwell's equations numerically (finite-difference time-domain and finite-element methods) to design antennas, waveguides, microwave circuits, MRI coils and photonic chips.</p>
<p>One more surprise: the equations give the speed of light as a fixed number, with no mention of who is measuring it. That clashed with Newtonian mechanics, where speeds depend on the observer. Einstein took Maxwell's side, and special relativity followed. Maxwell's equations needed no change at all: they were already relativistic.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the speed of light from lab constants</b><p>Compute $c$ from $\mu_0=4\pi\times10^{-7}$ H/m and $\varepsilon_0=8.854\times10^{-12}$ F/m.</p>
<p>$\mu_0\varepsilon_0=1.257\times10^{-6}\times8.854\times10^{-12}=1.113\times10^{-17}$ s²/m², so $c=\frac1{\sqrt{1.113\times10^{-17}}}=2.998\times10^8$ m/s.</p></div>

<div class="ex"><b>Example 2: displacement current in a capacitor</b><p>A parallel-plate capacitor with plate area $A$ is charged by a current $I$. Find the displacement current between the plates.</p>
<p>$E=\frac\sigma{\varepsilon_0}=\frac Q{\varepsilon_0A}$, so $\Phi_E=EA=\frac Q{\varepsilon_0}$ and $\varepsilon_0\frac{d\Phi_E}{dt}=\frac{dQ}{dt}=I$. It equals the conduction current in the wires, so the magnetic field around the gap is the same as around the wire.</p></div>

<div class="ex"><b>Example 3: charge conservation from the equations</b><p>Show that the Ampère–Maxwell law implies charge conservation.</p>
<p>Take the divergence of both sides. The left is $\nabla\cdot(\nabla\times\mathbf B)=0$. The right is $\mu_0\nabla\cdot\mathbf J+\mu_0\varepsilon_0\frac\partial{\partial t}(\nabla\cdot\mathbf E)=\mu_0\left(\nabla\cdot\mathbf J+\frac{\partial\rho}{\partial t}\right)$ using Gauss's law. So $\nabla\cdot\mathbf J+\frac{\partial\rho}{\partial t}=0$.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking the displacement current is a flow of charge.</b> It's a changing electric field that acts like a current in producing $\mathbf B$.</p>
<p><b>Using vacuum constants inside materials.</b> Replace $\varepsilon_0$, $\mu_0$ by $\varepsilon$, $\mu$ and use only free charges and currents.</p>
<p><b>Forgetting orientation conventions</b> in the integral forms: the loop direction and surface normal are linked by the right-hand rule.</p>
<p><b>Thinking EM waves need a medium.</b> They propagate in vacuum; the fields themselves are the wave.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>State in words what each of the four equations says.</li>
<li>Explain the capacitor paradox that led Maxwell to add the displacement current.</li>
<li>Walk through the derivation of the wave equation, and say which term makes waves possible.</li>
<li>Why did Maxwell's equations conflict with Newtonian mechanics?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Compute $c$ from $\mu_0=4\pi\times10^{-7}$ and $\varepsilon_0=8.854\times10^{-12}$.</p><details><summary>Show solution</summary><p>$\frac1{\sqrt{1.113\times10^{-17}}}=2.998\times10^8$ m/s.</p></details></div>
<div class="prob"><p>Show that taking the divergence of Ampère–Maxwell gives charge conservation.</p><details><summary>Show solution</summary><p>$0=\nabla\cdot(\nabla\times\mathbf B)=\mu_0\nabla\cdot\mathbf J+\mu_0\varepsilon_0\partial_t(\nabla\cdot\mathbf E)=\mu_0(\nabla\cdot\mathbf J+\partial_t\rho)$.</p></details></div>
<div class="prob"><p>A parallel-plate capacitor charges with current $I$. What is the displacement current between the plates?</p><details><summary>Show solution</summary><p>$\varepsilon_0\frac{d\Phi_E}{dt}=\frac{dQ}{dt}=I$, equal to the conduction current.</p></details></div>
<div class="prob"><p>Which equations would change if magnetic monopoles were discovered?</p><details><summary>Show solution</summary><p>$\nabla\cdot\mathbf B=0$ would gain a magnetic charge density, and Faraday's law a magnetic current term, making the equations symmetric between $\mathbf E$ and $\mathbf B$.</p></details></div>
<div class="prob"><p>A light wave has electric field amplitude 600 V/m. What is the magnetic field amplitude?</p><details><summary>Show solution</summary><p>$B=\frac Ec=\frac{600}{3\times10^8}=2$ µT.</p></details></div>
<div class="prob"><p>In glass, $\varepsilon\approx2.25\varepsilon_0$ and $\mu\approx\mu_0$. What is the speed of light, and the refractive index?</p><details><summary>Show solution</summary><p>$v=\frac c{\sqrt{2.25}}=\frac c{1.5}=2\times10^8$ m/s; $n=1.5$.</p></details></div>
<div class="prob"><p>Show that $\mathbf B=\nabla\times\mathbf A$ automatically satisfies one of Maxwell's equations.</p><details><summary>Show solution</summary><p>$\nabla\cdot(\nabla\times\mathbf A)=0$ for any smooth $\mathbf A$, so $\nabla\cdot\mathbf B=0$.</p></details></div>
<div class="prob"><p>Explain why a static charge produces no magnetic field and no radiation, but an oscillating one does.</p><details><summary>Show solution</summary><p>Static: no current and no changing $\mathbf E$, so the Ampère–Maxwell law gives no swirl of $\mathbf B$. Oscillating: the changing $\mathbf E$ and current create a changing $\mathbf B$, which by Faraday creates changing $\mathbf E$, and the disturbance spreads outward as a wave. Accelerating charges radiate.</p></details></div>
</div>
''', ['d2-15', 'd1-17'])
