L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d2-19', 'Core', r'''
<p>Cosmic rays hitting the upper atmosphere, about 15 km up, create particles called muons. A muon at rest lives on average only 2.2 microseconds before decaying. Even at the speed of light, $3\times10^8$ m/s, it could travel only $3\times10^8\times2.2\times10^{-6}=660$ m in that time. So almost none should reach the ground; the fraction surviving a 15 km trip should be around one in ten billion. Yet detectors at sea level count roughly a hundred muons per square metre every second. Something is wrong with the simple calculation, and the error is not in the arithmetic. It is in the assumption, so natural we never state it, that time ticks at the same rate for everyone. In 1905 Einstein showed that two simple principles force us to give that up. This lesson derives the consequences one at a time, from a single thought experiment with a clock made of light.</p>

<h2>Core ideas</h2>

<h3>1. Two postulates that cannot both hold in Newton's world</h3>
<p>An <b>inertial frame</b> is a viewpoint that is not accelerating: a smoothly moving train, a spacecraft coasting in deep space. Einstein assumed:</p>
<ol><li><b>Relativity:</b> the laws of physics are the same in every inertial frame. No experiment inside a sealed, smoothly moving train can tell you its speed.</li>
<li><b>Constant light speed:</b> light in vacuum travels at $c=2.998\times10^8$ m/s in every inertial frame, whatever the motion of the source or the observer.</li></ol>
<p>The second postulate is supported by Maxwell's equations, which predict a single speed for light, and by experiments (Michelson and Morley found no change in light speed as the Earth moves around the Sun). But it clashes with common sense. If you throw a ball at 20 m/s from a train moving at 30 m/s, someone on the platform sees 50 m/s. Shine a torch from the train and the platform observer sees not $c$ + 30 m/s but exactly $c$. If speeds do not add, then distances and times, which make up speeds, must differ between observers. The rest of the lesson finds out exactly how.</p>

<h3>2. The light clock: deriving time dilation</h3>
<p>Build a clock from two mirrors a distance $L$ apart, with a pulse of light bouncing between them. In the clock's own rest frame, one tick (up and back down) takes $\Delta t_0=\frac{2L}{c}$. This is the <b>proper time</b>: the time measured by a clock present at both events.</p>
<p>Now put the clock on a train moving sideways at speed $v$ and watch from the platform. During half a tick (time $\frac{\Delta t}{2}$ in your frame) the light goes up while the mirrors move sideways by $v\frac{\Delta t}2$. So the light travels the diagonal of a right triangle with height $L$ and base $v\frac{\Delta t}{2}$. By postulate 2 it still moves at $c$, so the diagonal is $c\frac{\Delta t}{2}$. Pythagoras:</p>
$$\left(c\frac{\Delta t}2\right)^2=L^2+\left(v\frac{\Delta t}2\right)^2\quad\Rightarrow\quad\Delta t^2(c^2-v^2)=4L^2=c^2\Delta t_0^2.$$
<p>Solving,</p>
$$\Delta t=\gamma\,\Delta t_0,\qquad\gamma=\frac{1}{\sqrt{1-v^2/c^2}}.$$
<p>The moving clock ticks slower, by the <b>Lorentz factor</b> $\gamma$. Every clock must slow by the same factor, not just light clocks; otherwise a passenger could compare a light clock with a wristwatch and detect the train's speed, breaking postulate 1. So time itself runs slow for moving things. At everyday speeds the effect is tiny: at 300 m/s (a jet), $\gamma-1\approx5\times10^{-13}$. At $v=0.6c$, $\gamma=\frac{1}{\sqrt{1-0.36}}=\frac1{0.8}=1.25$; at $0.995c$, $\gamma=10.0$.</p>
<div class="viz" data-viz="gamma"></div>

<h3>3. The muons, explained twice</h3>
<p>Muons arrive at about $0.995c$, so $\gamma=10$. In our frame, their mean lifetime is $10\times2.2=22$ µs. The 15 km trip takes $\frac{15{,}000}{0.995\times3\times10^8}=50$ µs, so the surviving fraction is $e^{-50/22}=0.10$. About 10% arrive, instead of $e^{-50/2.2}\approx10^{-10}$. That matches the measurements.</p>
<p>But what does the muon "see"? In its own frame its clock is normal, lifetime 2.2 µs. For the physics to agree, the trip must be shorter: the atmosphere, rushing past at $0.995c$, must be only $\frac{15}{10}=1.5$ km thick. In 2.2 µs at $0.995c$ the muon covers 660 m, and $e^{-1500/660}\approx0.10$: the same 10%. This is <b>length contraction</b>: an object moving at speed $v$ is shortened along its motion to $L=\frac{L_0}{\gamma}$, where $L_0$ is its length in its own rest frame. Time dilation and length contraction are two descriptions of one fact, seen from two frames, and they always agree on what actually happens, such as how many muons hit the detector.</p>

<h3>4. Simultaneity is relative</h3>
<p>Put a lamp in the exact middle of a train carriage and flash it. In the train's frame the light reaches the front and back walls at the same moment: equal distances, equal speed. From the platform, the back wall moves toward the light and the front wall moves away, while the light still travels at $c$ in both directions. So the light hits the back wall first. Two events that are simultaneous for one observer are not simultaneous for another. The mismatch is $\Delta t'=\frac{\gamma v\Delta x}{c^2}$ for events a distance $\Delta x$ apart, negligible for everyday speeds and distances but decisive in every relativity "paradox". The twin paradox (the travelling twin returns younger) and the pole-in-the-barn puzzle both dissolve once you track who says which events are simultaneous. The twins are not symmetric: only the traveller changes inertial frame when turning around.</p>

<h3>5. The Lorentz transformation and the invariant interval</h3>
<p>Putting these effects together, the coordinates of one event in a frame moving at $v$ along $x$ are</p>
$$x'=\gamma(x-vt),\qquad t'=\gamma\left(t-\frac{vx}{c^2}\right).$$
<p>For $v\ll c$, $\gamma\approx1$ and the $\frac{vx}{c^2}$ term vanishes, recovering Newton's $x'=x-vt$, $t'=t$. Work in light-seconds and seconds so $c=1$. Take an event at $x=4$, $t=5$ and a frame moving at $v=0.6$ ($\gamma=1.25$): $x'=1.25(4-3)=1.25$ and $t'=1.25(5-2.4)=3.25$. Different numbers, but compute $s^2=t^2-x^2$ in each frame: $25-16=9$ and $3.25^2-1.25^2=10.5625-1.5625=9$. Every observer agrees on this <b>spacetime interval</b>, just as all rotated observers agree on a length in ordinary space. Space and time are not separate; they are two directions in one four-dimensional <b>spacetime</b>, and the Lorentz transformation is a kind of rotation in it.</p>

<h3>6. Velocities do not simply add</h3>
<p>Something moves at speed $u$ in the train frame, and the train moves at $v$. Applying the transformation to its position over time gives its speed in the platform frame:</p>
$$w=\frac{u+v}{1+uv/c^2}.$$
<p>For two ships each approaching Earth at $0.6c$ from opposite sides, one sees the other approach at $\frac{1.2c}{1.36}=0.882c$, not $1.2c$. Put $u=c$ (a light beam): $w=\frac{c+v}{1+v/c}=c$, exactly as postulate 2 demands. No combination of sub-light speeds ever exceeds $c$.</p>

<h3>7. Energy, momentum and $E=mc^2$</h3>
<p>If momentum were still $mv$, it would be conserved in one frame but not in another, breaking postulate 1. The version that works is $p=\gamma mv$, which grows without limit as $v\to c$. The matching energy is</p>
$$E=\gamma mc^2,\qquad E^2=(pc)^2+(mc^2)^2.$$
<p>Why call $\gamma mc^2$ energy? Expand for small speeds using $(1-x)^{-1/2}\approx1+\frac x2$: $\gamma mc^2\approx mc^2+\frac12mv^2$. The second term is the familiar kinetic energy. The first, $mc^2$, is present even at rest: the <b>rest energy</b>. Mass is a form of energy. One gram of mass corresponds to $10^{-3}\times(3\times10^8)^2=9\times10^{13}$ J, about 21 kilotonnes of TNT. Nuclear reactions release about 0.1% of the fuel's mass as energy, and the Sun loses about 4 million tonnes of mass per second as sunlight. An electron's rest energy is 0.511 MeV, which is why positron–electron annihilation in a PET scanner produces two 511 keV photons.</p>
<p>Two more consequences: kinetic energy is $(\gamma-1)mc^2$, which becomes infinite as $v\to c$, so no massive object can reach light speed. And a particle with zero mass has $E=pc$ and must always travel at exactly $c$: that is the photon.</p>

<h3>8. Where it matters</h3>
<p>Particle accelerators: protons in the LHC have $\gamma\approx7000$; their momentum and the magnets bending them are designed with relativistic formulas. GPS: satellites orbit at 3.9 km/s, and their clocks lose about $\frac{v^2}{2c^2}\times86{,}400$ s $\approx7$ µs per day from motion (they gain more from weaker gravity, a general relativity effect). Chemistry: gold's colour and mercury's liquidity come partly from relativistic speeds of inner electrons in heavy atoms. And magnetism itself is what an electric field looks like from a moving frame: the force between two parallel currents is a relativistic effect of the electrons' slow drift.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a fast spaceship</b><p>A ship travels to a star 8 light-years away at $0.8c$. How long does the trip take according to Earth, and according to the crew?</p>
<p>$\gamma=\frac{1}{\sqrt{1-0.64}}=\frac1{0.6}=1.667$. Earth: $\frac{8}{0.8}=10$ years. Crew (proper time): $\frac{10}{1.667}=6$ years. In the crew's frame the distance is contracted to $\frac{8}{1.667}=4.8$ light-years, covered at $0.8c$ in 6 years. Both descriptions agree on what the crew's calendars read on arrival.</p></div>

<div class="ex"><b>Example 2: an accelerator electron</b><p>An electron moves at $0.9c$. Find $\gamma$, its total energy and its kinetic energy.</p>
<p>$\gamma=\frac{1}{\sqrt{1-0.81}}=2.294$. Total energy $=2.294\times0.511=1.17$ MeV. Kinetic $=(2.294-1)\times0.511=0.661$ MeV. The Newtonian formula $\frac12mv^2=\frac12\times0.511\times0.81=0.207$ MeV is off by a factor of 3.</p></div>

<div class="ex"><b>Example 3: checking an invariant</b><p>Two events are 3 light-seconds apart and 5 s apart in one frame. Can any observer see them as simultaneous? Can any cause connect them?</p>
<p>$s^2=5^2-3^2=16$: positive, so the time separation dominates in every frame ("timelike"). No observer sees them simultaneous, and a signal slower than light can travel from one to the other. The minimum time between them, in the frame where they happen at the same place, is $\sqrt{16}=4$ s.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Mixing up which time is longer.</b> The proper time (measured by a clock at both events) is always the shortest; every other frame measures $\gamma$ times more.</p>
<p><b>Adding speeds linearly at high speed.</b> Use $\frac{u+v}{1+uv/c^2}$.</p>
<p><b>Thinking length contraction is an optical illusion.</b> It is a real difference in measured lengths, needed for both frames to agree on outcomes.</p>
<p><b>Using $\frac12mv^2$ for fast particles.</b> Use $(\gamma-1)mc^2$ once $v$ exceeds about 10% of $c$.</p>
<p><b>Treating the twins symmetrically.</b> The travelling twin accelerates and changes frames; that breaks the symmetry.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Derive $\gamma$ from the light clock and Pythagoras.</li>
<li>Why must all clocks, not just light clocks, slow down by the same factor?</li>
<li>Explain the muon observation from the muon's frame.</li>
<li>Why does the velocity-addition formula never give more than $c$?</li>
<li>Show that $\gamma mc^2\approx mc^2+\frac12mv^2$ at low speed.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A muon (lifetime 2.2 µs at rest) moves at $0.995c$. What is its lifetime in the lab, and how far does it travel in one lifetime?</p><details><summary>Show solution</summary><p>$\gamma=10$: 22 µs; $0.995\times3\times10^8\times22\times10^{-6}\approx6.6$ km.</p></details></div>
<div class="prob"><p>Two ships approach each other, each at $0.6c$ relative to Earth. What is the speed of one relative to the other?</p><details><summary>Show solution</summary><p>$\frac{1.2}{1+0.36}c=0.882c$.</p></details></div>
<div class="prob"><p>How much energy is released by converting 1 g of mass?</p><details><summary>Show solution</summary><p>$10^{-3}\times(3\times10^8)^2=9\times10^{13}$ J, about 21 kilotonnes of TNT.</p></details></div>
<div class="prob"><p>What is the rest energy of an electron in MeV?</p><details><summary>Show solution</summary><p>$9.11\times10^{-31}\times9\times10^{16}=8.2\times10^{-14}$ J; divide by $1.602\times10^{-13}$ J/MeV: 0.511 MeV.</p></details></div>
<div class="prob"><p>At what speed is $\gamma=2$?</p><details><summary>Show solution</summary><p>$1-v^2/c^2=\frac14$, so $v=\frac{\sqrt3}2c=0.866c$.</p></details></div>
<div class="prob"><p>A 100 m spaceship flies past at $0.6c$. How long is it according to you?</p><details><summary>Show solution</summary><p>$\frac{100}{1.25}=80$ m.</p></details></div>
<div class="prob"><p>An event is at $x=2$ light-seconds, $t=3$ s. Find its coordinates in a frame moving at $0.8c$ and check the interval.</p><details><summary>Show solution</summary><p>$\gamma=\frac53$. $x'=\frac53(2-2.4)=-0.667$; $t'=\frac53(3-1.6)=2.333$. Interval: $9-4=5$ and $2.333^2-0.667^2=5.444-0.444=5$. ✓</p></details></div>
<div class="prob"><p>A proton has total energy 10 GeV (rest energy 0.938 GeV). Find $\gamma$ and its momentum in GeV/$c$.</p><details><summary>Show solution</summary><p>$\gamma=\frac{10}{0.938}=10.7$. $pc=\sqrt{E^2-(mc^2)^2}=\sqrt{100-0.88}=9.96$ GeV, so $p=9.96$ GeV/$c$. At high energy $E\approx pc$.</p></details></div>
</div>
''', ['d2-5', 'd2-17'])
