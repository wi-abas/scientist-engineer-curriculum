L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-24', 'Advanced', r'''
<p>Kinematics tells a robot arm which joint angles put its hand where you want it. It does not tell the motors how hard to push. Command the same shoulder torque with the arm stretched out and then folded in, and you get accelerations differing by a factor of three or more, because the arm's inertia depends on its posture. Swing the forearm fast and it throws the upper arm sideways. Gravity pulls differently at every angle. Then there is the question of getting from here to there at all: a 7-joint arm reaching into a cluttered shelf has to find a route through a seven-dimensional space of postures that avoids every collision. <b>Robot dynamics</b> relates forces and torques to motion, so controllers can move robots quickly and accurately; <b>motion planning</b> finds collision-free paths and the trajectories along them. Together they turn a kinematic model into a robot that does useful work.</p>

<h2>Core ideas</h2>
<p>The figure shows the planning pipeline used throughout this lesson: find a collision-free path through the space of robot configurations, then turn it into a timed trajectory the motors can follow. Before planning, though, we need to know what the motors must do to follow any trajectory, which is the job of dynamics.</p>

<h3>1. Dynamics of one link</h3>
<p>Start with a single link pivoting at a motor, with a point mass $m$ at distance $l$, angle $\theta$ measured up from horizontal. Rotational Newton's law: torque equals moment of inertia times angular acceleration, plus what gravity demands. The inertia about the pivot is $ml^2$, and gravity's moment is $mgl\cos\theta$, largest when the link is horizontal. So</p>
$$\tau=ml^2\ddot\theta+mgl\cos\theta.$$
<p>Even this simplest case shows the two kinds of term: one depending on acceleration, one on configuration alone. A controller that ignores gravity must rely on an error building up before it pushes back, so the link sags below its target. Adding the term $mgl\cos\theta$ to the command, <b>gravity compensation</b>, removes the sag directly.</p>

<h3>2. Many links: the manipulator equation</h3>
<p>For an arm with joint vector $\mathbf q$, the equations of motion take a universal form:</p>
$$M(\mathbf q)\ddot{\mathbf q}+C(\mathbf q,\dot{\mathbf q})\dot{\mathbf q}+\mathbf g(\mathbf q)=\boldsymbol\tau.$$
<p>$M$ is the <b>mass (inertia) matrix</b>, which now depends on posture. For a two-link arm with point masses $m_1$ at the elbow and $m_2$ at the hand, the inertia felt at the shoulder is $M_{11}=m_1L_1^2+m_2(L_1^2+L_2^2+2L_1L_2\cos\theta_2)$: the term $L_1^2+L_2^2+2L_1L_2\cos\theta_2$ is just the squared distance from shoulder to hand, largest when the elbow is straight. Off-diagonal entries of $M$ mean that accelerating one joint produces torque at another. $C\dot{\mathbf q}$ collects <b>centrifugal</b> and <b>Coriolis</b> terms, velocity-squared effects that appear because $M$ changes as the arm moves: swing the forearm quickly and the upper arm is flung outward. $\mathbf g(\mathbf q)$ is gravity.</p>
<p>These equations are derived most cleanly by <b>Lagrangian mechanics</b>: write the total kinetic energy $T=\frac12\dot{\mathbf q}^\top M(\mathbf q)\dot{\mathbf q}$ and potential energy $V(\mathbf q)$, and apply the Euler–Lagrange equation $\frac{d}{dt}\frac{\partial\mathcal L}{\partial\dot q_i}-\frac{\partial\mathcal L}{\partial q_i}=\tau_i$ with $\mathcal L=T-V$. No internal forces between links need computing. For speed, software uses the <b>recursive Newton–Euler</b> algorithm, which sweeps outward computing velocities and accelerations link by link, then inward computing forces, in time proportional to the number of links. $M$ is always symmetric and positive definite, because kinetic energy is positive for any motion.</p>

<h3>3. Using the model: computed-torque control</h3>
<p>A fixed-gain PID loop tuned with the arm folded will be sluggish when it is stretched out (more inertia) and twitchy in between. <b>Computed-torque control</b> uses the model to cancel the nonlinearity. Choose</p>
$$\boldsymbol\tau=M(\mathbf q)\left(\ddot{\mathbf q}_d+K_d\dot{\mathbf e}+K_p\mathbf e\right)+C\dot{\mathbf q}+\mathbf g,$$
<p>where $\mathbf q_d$ is the desired trajectory and $\mathbf e=\mathbf q_d-\mathbf q$. Substitute into the manipulator equation: the $C$ and $\mathbf g$ terms cancel, $M$ (being invertible) can be removed from both sides, and what remains is $\ddot{\mathbf e}+K_d\dot{\mathbf e}+K_p\mathbf e=0$ for every joint. The tracking error now behaves like a mass–spring–damper with gains you chose, identical in every posture. The catch is that it is only as good as the model. Real robots add friction, gearbox compliance, motor dynamics and unknown payloads, so their parameters are estimated by <b>system identification</b> (moving the robot through exciting trajectories and fitting the equation), and a feedback loop handles what the model misses. Simulators such as MuJoCo, PyBullet, Isaac Sim and Drake integrate these same equations.</p>

<h3>4. Touching the world: impedance control</h3>
<p>Position control is dangerous in contact: if a part is 1 mm out of place, a stiff position loop pushes with whatever force it takes. <b>Impedance control</b> instead makes the robot behave like a programmable spring and damper around the target: $\mathbf F=K(\mathbf x_d-\mathbf x)+B(\dot{\mathbf x}_d-\dot{\mathbf x})$, mapped to joint torques by $\boldsymbol\tau=J^\top\mathbf F$. Low stiffness makes it gentle and compliant; high stiffness makes it precise. This is essential for assembly, surgery, polishing and safe collaboration with people.</p>

<h3>5. Configuration space</h3>
<p>Planning for an arm is hard in the workspace because the arm is a complex shape. The trick is to plan in <b>configuration space</b> (C-space): the space of all joint vectors. Each point is one complete posture of the robot, so the robot becomes a single point. Each obstacle becomes a forbidden region: the set of configurations in which some part of the robot would intersect it. Planning reduces to finding a curve from start to goal that stays in free space. The difficulty is dimension. Dividing each joint's range into 100 cells gives $10^4$ cells for a 2-joint arm but $10^{14}$ for a 7-joint arm, far too many to search exhaustively.</p>

<h3>6. Planning algorithms</h3>
<ul><li><b>Graph search.</b> In low dimensions (a mobile robot on a 2D grid map), <b>Dijkstra's</b> algorithm expands nodes in order of distance from the start and finds the shortest path. <b>A*</b> adds a heuristic estimate of the remaining distance, such as the straight-line distance, and expands the most promising nodes first. As long as the heuristic never overestimates, A* still finds the optimal path, while exploring far fewer nodes.</li>
<li><b>Sampling-based planning</b> sidesteps the curse of dimension by never building the full grid. A <b>probabilistic roadmap</b> (PRM) scatters random collision-free configurations and connects nearby ones with straight segments that are checked for collisions, building a graph to search. A <b>rapidly exploring random tree</b> (RRT) grows a tree from the start: pick a random configuration, find the nearest tree node, step toward the sample, and keep the step if it is collision-free. The tree is pulled into unexplored space very efficiently. These planners are <b>probabilistically complete</b>: if a path exists, the chance of finding it approaches 1 as samples grow. <b>RRT*</b> also rewires the tree so its paths converge toward optimal.</li>
<li><b>Optimisation-based</b> planners (CHOMP, TrajOpt) start from a rough path and minimise a cost combining smoothness, length and collision penalties.</li></ul>

<h3>7. From path to trajectory</h3>
<p>A path is a geometric curve; a <b>trajectory</b> adds timing. Motors have velocity and acceleration limits, and jerky motion excites vibration. The simplest timing is the <b>trapezoidal velocity profile</b>: accelerate at the maximum rate, cruise at maximum speed, decelerate. Accelerating to speed $v$ at rate $a$ takes time $v/a$ and covers $v^2/2a$. If the move is shorter than twice that, the profile is triangular instead, peaking at $\sqrt{ad}$ for a move of length $d$. Smoother <b>S-curve</b> profiles also limit jerk (the rate of change of acceleration), and polynomial splines give smooth multi-point trajectories. Time-optimal methods move as fast as the torque limits allow along a given path, using the dynamic model.</p>

<h3>8. Mobile, legged and learning robots</h3>
<p>Mobile robots must first know where they are. <b>Localisation</b> fuses wheel odometry and inertial sensors (which drift) with observations of landmarks (which do not), using Kalman or particle filters. <b>SLAM</b> (simultaneous localisation and mapping) builds the map while localising within it, from LiDAR or cameras. Plans are made on cost maps with A*, and local controllers dodge moving obstacles. Legged robots also have to balance: keep the zero-moment point within the support area, or coordinate the whole body with optimisation. Increasingly, policies are learned: reinforcement learning in simulation with randomised physics so that it transfers to reality (sim-to-real), imitation learning from human demonstrations, and large vision–language–action models trained on many robots.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: torque for one link</b>
<p>A 2 kg point mass on a 0.5 m link, horizontal, must accelerate upward at 10 rad/s². Torque?</p>
<p>Gravity: $2\times9.81\times0.5=9.81$ N·m. Inertia: $ml^2\ddot\theta=2\times0.25\times10=5$ N·m. Total 14.8 N·m. Two-thirds of it is just holding the link up, which gravity compensation supplies without waiting for error.</p></div>
<div class="ex"><b>Example 2: how posture changes inertia</b>
<p>Two-link arm with $m_1=m_2=1$ kg, $L_1=1$ m, $L_2=0.7$ m. Shoulder inertia $M_{11}$ with the elbow straight, at 90°, and folded back?</p>
<p>$M_{11}=1+(1.49+1.4\cos\theta_2)$. Straight: $1+2.89=3.89$ kg·m². At 90°: $1+1.49=2.49$. Folded: $1+0.09=1.09$. A factor of 3.6. A fixed-gain controller tuned for one of these behaves very differently at the others; computed torque does not.</p></div>
<div class="ex"><b>Example 3: a trapezoidal move</b>
<p>A joint must move 2 rad with $v_{max}=2$ rad/s and $a_{max}=4$ rad/s². Duration?</p>
<p>Accelerating takes 0.5 s and covers $\frac{4}{8}=0.5$ rad; decelerating the same. The remaining 1 rad is cruised at 2 rad/s in 0.5 s. Total 1.5 s.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Treating inertia as constant</b> across a robot's workspace.</li>
<li><b>Trusting computed torque with a poor model,</b> especially unknown payloads and friction.</li>
<li><b>Using stiff position control for contact tasks;</b> use impedance or force control.</li>
<li><b>Planning with grids in high dimensions;</b> use sampling-based or optimisation planners.</li>
<li><b>Sending a geometric path straight to the motors</b> without time-parameterisation that respects velocity, acceleration and jerk limits.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does an arm's inertia matrix depend on its configuration?</li>
<li>Where do Coriolis and centrifugal terms come from?</li>
<li>Show that computed-torque control makes the error obey a linear equation.</li>
<li>Why is a robot a point in configuration space, and what do obstacles become?</li>
<li>Why do sampling-based planners scale to many joints when grids do not?</li>
<li>When is a trapezoidal profile actually triangular?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A 3 kg point mass on a 0.4 m link is held 30° above horizontal. Gravity torque?</p><details><summary>Show solution</summary><p>$3\times9.81\times0.4\times\cos30°=10.2$ N·m.</p></details></div>
<div class="prob"><p>A joint moves 0.6 rad with $v_{max}=2$ rad/s and $a_{max}=4$ rad/s². Peak speed and duration?</p><details><summary>Show solution</summary><p>Reaching 2 rad/s needs 1 rad of accelerating and decelerating, more than 0.6, so the profile is triangular: peak $\sqrt{4\times0.6}=1.55$ rad/s; duration $2\sqrt{0.6/4}=0.77$ s.</p></details></div>
<div class="prob"><p>A 6-joint arm's C-space is gridded at 100 cells per joint. How many cells?</p><details><summary>Show solution</summary><p>$100^6=10^{12}$: impractical to search, so use sampling-based planning.</p></details></div>
<div class="prob"><p>In computed-torque control, choose $K_p$ and $K_d$ for a critically damped error with $\omega_n=20$ rad/s.</p><details><summary>Show solution</summary><p>$K_p=\omega_n^2=400$; $K_d=2\zeta\omega_n=40$.</p></details></div>
<div class="prob"><p>Why is straight-line distance a valid A* heuristic for a robot on a map?</p><details><summary>Show solution</summary><p>No path can be shorter than the straight line, so it never overestimates the remaining cost, which guarantees A* returns an optimal path.</p></details></div>
<div class="prob"><p>An impedance-controlled tool with stiffness 500 N/m is commanded 2 cm into a rigid wall. Steady contact force?</p><details><summary>Show solution</summary><p>$500\times0.02=10$ N, a gentle and predictable push.</p></details></div>
<div class="prob"><p>For Example 2's arm, $M_{11}$ at $\theta_2=60°$?</p><details><summary>Show solution</summary><p>$1+1.49+1.4\times0.5=3.19$ kg·m².</p></details></div>
<div class="prob"><p>Which planner would you pick for a warehouse robot on a 2D floor map, and which for a 7-joint arm picking from a shelf? Why?</p><details><summary>Show solution</summary><p>A* on a grid for the floor robot: low dimension, optimal paths, fast. RRT or RRT* (or an optimisation planner) for the arm: 7 dimensions make grids infeasible.</p></details></div>
</div>
''', ['d9-23', 'd9-21'])
