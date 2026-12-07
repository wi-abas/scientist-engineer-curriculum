L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d1-17', 'Advanced', r'''
<p>A sealed box sits on a table. Without opening it, can you find out how much electric charge is inside? Yes. Measure the electric field at every point on the box's surface and add up how much of it points outward. The total tells you exactly the charge inside, wherever it is and however it is arranged. Similarly, an engineer can find how much fluid a pipe junction leaks just from the flow across its outer surface. Both are instances of one idea: <b>what happens inside a region is recorded on its boundary</b>. Vector calculus makes this precise. It gives two local measurements of a flowing field, the <b>divergence</b> (is stuff being created or destroyed here?) and the <b>curl</b> (is it swirling here?), and three theorems that connect them to integrals over boundaries. Maxwell's equations of electromagnetism, the equations of fluid flow and the heat equation are all written in this language. You need dot and cross products, partial derivatives and multiple integrals.</p>

<h2>Core ideas</h2>

<h3>1. Vector fields and the operator $\nabla$</h3>
<p>A <b>vector field</b> $\mathbf F(x,y,z)=(P,Q,R)$ attaches an arrow to every point: the velocity of water in a river, the wind, the gravitational or electric force a test particle would feel.</p>
<p>It is convenient to treat the derivative operator</p>
$$\nabla=\left(\frac\partial{\partial x},\frac\partial{\partial y},\frac\partial{\partial z}\right)$$
<p>as if it were a vector. Applied to a scalar function, $\nabla f$ is the gradient. Dotted with a field, $\nabla\cdot\mathbf F$ is the divergence. Crossed with a field, $\nabla\times\mathbf F$ is the curl. A field that is the gradient of some scalar, $\mathbf F=\nabla\phi$, is called <b>conservative</b>, and $\phi$ is its <b>potential</b>. Gravity is an example, with $\phi$ related to potential energy.</p>

<h3>2. Divergence: is stuff appearing or disappearing?</h3>
<p>Take a tiny box with sides $\Delta x,\Delta y,\Delta z$ in a fluid flowing with velocity $\mathbf F=(P,Q,R)$. How much more fluid leaves than enters per second? Through the two faces perpendicular to $x$ (each of area $\Delta y\Delta z$), the outflow on the right is about $P(x+\Delta x)\Delta y\Delta z$ and the inflow on the left $P(x)\Delta y\Delta z$. The net is about $\frac{\partial P}{\partial x}\Delta x\Delta y\Delta z$. Adding the other two pairs of faces and dividing by the box's volume gives the net outflow per unit volume:</p>
$$\nabla\cdot\mathbf F=\frac{\partial P}{\partial x}+\frac{\partial Q}{\partial y}+\frac{\partial R}{\partial z}.$$
<p>Positive divergence means a <b>source</b>: more leaves than arrives, so something is being created (a tap, a positive charge). Negative means a <b>sink</b>. Zero means whatever flows in flows out: water, which is nearly incompressible, has $\nabla\cdot\mathbf v=0$. The field $\mathbf F=(x,y,z)$, pointing straight out from the origin and growing with distance, has divergence $1+1+1=3$ everywhere: it spreads out at every point.</p>

<h3>3. Curl: is it swirling?</h3>
<p>Drop a tiny paddle wheel into the flow. Does it spin? Look at a small square in the $xy$-plane and add up the flow along its edges going round anticlockwise (the <b>circulation</b>). Along the bottom edge the flow contributes $P\,\Delta x$; along the top, going the other way, $-P(y+\Delta y)\Delta x$; together, $-\frac{\partial P}{\partial y}\Delta x\Delta y$. The two vertical edges give $\frac{\partial Q}{\partial x}\Delta x\Delta y$. So the circulation per unit area about the $z$-axis is $\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}$. Doing the same about all three axes gives the <b>curl</b>:</p>
$$\nabla\times\mathbf F=\left(\frac{\partial R}{\partial y}-\frac{\partial Q}{\partial z},\;\frac{\partial P}{\partial z}-\frac{\partial R}{\partial x},\;\frac{\partial Q}{\partial x}-\frac{\partial P}{\partial y}\right).$$
<p>Its direction is the axis the paddle wheel would spin about (right-hand rule) and its size is twice the spin rate. A rigid rotation $\mathbf F=(-y,x,0)$ has curl $(0,0,2)$. Less obviously, a shear flow $\mathbf F=(y,0,0)$, where water moves faster the higher up you are, also has curl $(0,0,-1)$: the top of the paddle wheel is pushed harder than the bottom, so it turns, even though no stream line curves.</p>

<h3>4. Two identities, and the Laplacian</h3>
<p>Two facts hold for every smooth function and field. <b>The curl of a gradient is zero</b>, $\nabla\times\nabla\phi=\mathbf0$: the $z$-component is $\phi_{yx}-\phi_{xy}=0$ because mixed partials are equal, and likewise the others. So conservative fields never swirl. And <b>the divergence of a curl is zero</b>, $\nabla\cdot(\nabla\times\mathbf F)=0$: a purely swirling field has no sources. (That is why magnetic fields, which are curls, have no "magnetic charges".)</p>
<p>The divergence of a gradient is the <b>Laplacian</b>, $\nabla^2\phi=\phi_{xx}+\phi_{yy}+\phi_{zz}$. It compares the value at a point with the average of its neighbours: positive if the point is lower than its surroundings. That is why it drives diffusion: in the heat equation $\frac{\partial T}{\partial t}=\alpha\nabla^2T$, a cold spot surrounded by warmth heats up. It also appears in the wave equation, Schrödinger's equation and electrostatics ($\nabla^2V=-\frac\rho{\varepsilon_0}$).</p>

<h3>5. Line integrals: work along a path</h3>
<p>Push a cart along a curved track through a force field. On each small step $d\mathbf r$, the work done is the force component along the step, $\mathbf F\cdot d\mathbf r$. Adding up along the curve $C$, parametrised by $\mathbf r(t)$ for $a\le t\le b$:</p>
$$\int_C\mathbf F\cdot d\mathbf r=\int_a^b\mathbf F(\mathbf r(t))\cdot\mathbf r'(t)\,dt.$$
<p>For a fluid velocity field the same integral around a closed loop measures <b>circulation</b>: how much the flow tends to go round the loop.</p>

<h3>6. Conservative fields: the path doesn't matter</h3>
<p>If $\mathbf F=\nabla\phi$, then along any path, $\mathbf F\cdot\mathbf r'(t)=\nabla\phi\cdot\mathbf r'(t)=\frac d{dt}\phi(\mathbf r(t))$ by the chain rule. So the line integral is an integral of a derivative, and the fundamental theorem of calculus gives</p>
$$\int_C\nabla\phi\cdot d\mathbf r=\phi(\text{end})-\phi(\text{start}).$$
<p>The work depends only on where you start and finish, not on the route, and around any closed loop it is zero. That is exactly why <b>potential energy</b> exists for gravity and electrostatics: you can label each point with an energy because the work to get there doesn't depend on how you went. Friction is not conservative: a longer route costs more work. To test a field: on a region without holes, $\mathbf F$ is conservative exactly when $\nabla\times\mathbf F=\mathbf0$. To find $\phi$, integrate one component and match the others (Example 3).</p>

<h3>7. Flux through a surface</h3>
<p>How much fluid passes through a net held in a river per second? On each small piece of the net with area $dS$ and unit normal $\mathbf n$, the flow through it is $\mathbf F\cdot\mathbf n\,dS$ (only the component perpendicular to the net goes through). Adding up gives the <b>flux</b>, $\iint_S\mathbf F\cdot\mathbf n\,dS$. For a closed surface we choose $\mathbf n$ pointing outward, so positive flux means net outflow.</p>

<h3>8. The three big theorems</h3>
<p>Each says: <b>adding up a derivative over a region equals adding up the field over the region's boundary</b>. They are the fundamental theorem of calculus in higher dimensions. The reason is the same for all three. Chop the region into tiny cells. For each cell, the local derivative (divergence or curl) times the cell size equals the flow across that cell's boundary, by the definitions in sections 2 and 3. Now add all the cells. Every internal face is shared by two neighbouring cells, and flow out of one is flow into the other, so internal faces cancel. Only the outer boundary survives.</p>
<table><tr><th>Theorem</th><th>Statement</th><th>Meaning</th></tr>
<tr><td>Green (2D)</td><td>$\oint_C(P\,dx+Q\,dy)=\iint_D(Q_x-P_y)\,dA$</td><td>circulation round a loop = total spin inside</td></tr>
<tr><td>Stokes</td><td>$\oint_{\partial S}\mathbf F\cdot d\mathbf r=\iint_S(\nabla\times\mathbf F)\cdot\mathbf n\,dS$</td><td>the same, for a curved surface</td></tr>
<tr><td>Divergence (Gauss)</td><td>$\iint_{\partial V}\mathbf F\cdot\mathbf n\,dS=\iiint_V\nabla\cdot\mathbf F\,dV$</td><td>net outflow through the skin = total sources inside</td></tr></table>
<p>The sealed box: Gauss's law says the electric flux out of any closed surface is $\frac Q{\varepsilon_0}$, the enclosed charge over a constant. By the divergence theorem that is the same as $\nabla\cdot\mathbf E=\frac\rho{\varepsilon_0}$ at every point. For fluids, "the mass in a region changes only by what flows across its boundary", combined with the divergence theorem, gives the <b>continuity equation</b> $\frac{\partial\rho}{\partial t}+\nabla\cdot(\rho\mathbf v)=0$. These local "differential" forms are what simulations actually solve.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: flux out of a sphere, two ways</b><p>Compute the flux of $\mathbf F=(x,y,z)$ out of a sphere of radius $R$.</p>
<p><b>Directly.</b> On the sphere, the outward unit normal is $\mathbf n=\frac{\mathbf r}R$, so $\mathbf F\cdot\mathbf n=\frac{\mathbf r\cdot\mathbf r}R=R$, constant. Flux $=R\times(\text{area }4\pi R^2)=4\pi R^3$.</p>
<p><b>Divergence theorem.</b> $\nabla\cdot\mathbf F=3$, so flux $=3\times\frac43\pi R^3=4\pi R^3$. Same answer, with no surface integral.</p></div>

<div class="ex"><b>Example 2: circulation two ways (Green's theorem)</b><p>Find the work done by $\mathbf F=(-y,x)$ around the unit circle, anticlockwise.</p>
<p><b>Directly.</b> $\mathbf r=(\cos t,\sin t)$, $\mathbf r'=(-\sin t,\cos t)$, $\mathbf F(\mathbf r)=(-\sin t,\cos t)$. So $\mathbf F\cdot\mathbf r'=\sin^2t+\cos^2t=1$ and the work is $\int_0^{2\pi}1\,dt=2\pi$.</p>
<p><b>Green.</b> $Q_x-P_y=1-(-1)=2$, constant, times the disc's area $\pi$: $2\pi$ ✓. The field swirls uniformly, and the loop adds up all the swirl inside it.</p></div>

<div class="ex"><b>Example 3: finding a potential</b><p>Is $\mathbf F=(2xy,\;x^2+3y^2)$ conservative? If so, find $\phi$ and the work from $(0,0)$ to $(1,2)$.</p>
<p>Check the curl's $z$-component: $Q_x=2x$ and $P_y=2x$, equal, so yes (the plane has no holes). We need $\phi_x=2xy$: integrating in $x$, $\phi=x^2y+g(y)$. Then $\phi_y=x^2+g'(y)$ must equal $x^2+3y^2$, so $g'=3y^2$ and $g=y^3$. So $\phi=x^2y+y^3$. Work from $(0,0)$ to $(1,2)$: $\phi(1,2)-\phi(0,0)=2+8=10$, along any path.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Orientation.</b> Reversing a curve's direction or a surface's normal flips the sign of the integral. Green and Stokes need the boundary traversed anticlockwise (relative to the normal, by the right-hand rule).</p>
<p><b>Assuming path independence</b> without checking that the field is conservative.</p>
<p><b>Curl zero but a hole.</b> $\mathbf F=\frac{(-y,x)}{x^2+y^2}$ has zero curl away from the origin, yet circulation $2\pi$ round it. The test requires a region without holes.</p>
<p><b>Mixing up the theorems.</b> The divergence theorem needs a closed surface enclosing a volume; Stokes needs a surface with a boundary curve.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Derive the divergence formula from the flow through the faces of a tiny box.</li>
<li>Why does the shear flow $(y,0,0)$ have nonzero curl even though its stream lines are straight?</li>
<li>Explain why a conservative field's line integral depends only on the endpoints.</li>
<li>Explain the "internal faces cancel" argument behind the divergence theorem.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Find the divergence and curl of $\mathbf F=(x^2y,\;yz,\;xz^2)$.</p><details><summary>Show solution</summary><p>Divergence $=2xy+z+2xz$. Curl $=(0-y,\;0-z^2,\;0-x^2)=(-y,-z^2,-x^2)$.</p></details></div>
<div class="prob"><p>Is $\mathbf F=(2xy,\;x^2+3y^2)$ conservative? If so, find $\phi$.</p><details><summary>Show solution</summary><p>$Q_x=2x=P_y$, so yes. $\phi=x^2y+y^3$.</p></details></div>
<div class="prob"><p>Find the work done by $\mathbf F=(-y,x)$ around the unit circle anticlockwise.</p><details><summary>Show solution</summary><p>$\mathbf F\cdot\mathbf r'=\sin^2t+\cos^2t=1$, so the work is $2\pi$. Green: $Q_x-P_y=2$ times area $\pi$ ✓.</p></details></div>
<div class="prob"><p>Use Green's theorem to show that the area of a region is $\frac12\oint(x\,dy-y\,dx)$.</p><details><summary>Show solution</summary><p>Take $P=-\frac y2$, $Q=\frac x2$. Then $Q_x-P_y=\frac12+\frac12=1$, so the line integral equals $\iint1\,dA$, the area. Planimeters, mechanical devices that measure area by tracing a boundary, work on exactly this.</p></details></div>
<div class="prob"><p>Show that $\nabla\times(\nabla\phi)=\mathbf0$ for any smooth $\phi$.</p><details><summary>Show solution</summary><p>The $x$-component is $\phi_{zy}-\phi_{yz}$, the $y$-component $\phi_{xz}-\phi_{zx}$, the $z$-component $\phi_{yx}-\phi_{xy}$. All vanish by equality of mixed partials.</p></details></div>
<div class="prob"><p>Find the work done by $\mathbf F=(y,x)$ along the parabola $y=x^2$ from $(0,0)$ to $(2,4)$.</p><details><summary>Show solution</summary><p>$\mathbf F=\nabla(xy)$, conservative. Work $=xy\big|_{(0,0)}^{(2,4)}=8$, without parametrising the path.</p></details></div>
<div class="prob"><p>Use the divergence theorem to find the outward flux of $\mathbf F=(x,y,z)$ through the surface of the cube $[0,1]^3$.</p><details><summary>Show solution</summary><p>$\nabla\cdot\mathbf F=3$, volume 1, flux 3. (Directly: only the three faces at $x=1$, $y=1$, $z=1$ contribute, each with flux 1.)</p></details></div>
<div class="prob"><p>Find the Laplacian of $f=x^2+y^2+z^2$ and of $f=x^2-y^2$. What does each say about neighbours?</p><details><summary>Show solution</summary><p>$\nabla^2(x^2+y^2+z^2)=6&gt;0$: every point is below the average of its surroundings (a bowl). $\nabla^2(x^2-y^2)=2-2=0$: every point equals the average of its neighbours, a "harmonic" function, like a steady-state temperature.</p></details></div>
</div>
''', ['d1-15', 'd1-16'])
