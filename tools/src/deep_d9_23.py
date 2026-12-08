L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-23', 'Core', r'''
<p>A robot arm's motors understand only one thing: joint angles. But the jobs we give it are in terms of the world: put the gripper at this point, hold it level, move it in a straight line to that bin. How do you get from "where the joints are" to "where the hand is", and, much harder, back again? Moving a hand in a straight line turns out to require every joint to follow a curved, constantly changing speed profile, and at certain postures the arm suddenly cannot move in some direction at all, however hard the motors try. <b>Robot kinematics</b> is the geometry of all this, ignoring forces: it relates joint angles to the position and orientation of the tool. It is the first step in programming any robot arm, legged robot or surgical manipulator.</p>

<h2>Core ideas</h2>
<p>Kinematics is built from one operation, describing where one coordinate frame sits relative to another, applied repeatedly along the chain of links from the robot's base to its tool. We start with that operation in two dimensions, where it can be derived with a little trigonometry.</p>

<h3>1. Rotations as matrices</h3>
<p>Rotate the point $(x,y)$ by angle $\theta$ about the origin. Write it in polar form, $(r\cos\phi,r\sin\phi)$; after rotation it is $(r\cos(\phi+\theta),r\sin(\phi+\theta))$. Expanding with the angle-addition formulas gives $x'=x\cos\theta-y\sin\theta$ and $y'=x\sin\theta+y\cos\theta$, i.e.</p>
$$R(\theta)=\begin{pmatrix}\cos\theta&amp;-\sin\theta\\ \sin\theta&amp;\cos\theta\end{pmatrix}.$$
<p>Its columns are the rotated $x$ and $y$ axes: unit length and perpendicular, so $R$ is <b>orthonormal</b> ($R^\top R=I$, so its inverse is just its transpose) with determinant 1. In 3D, a rotation is a 3 × 3 matrix with the same properties, its columns being the rotated frame's axes expressed in the original frame. Successive rotations multiply. Unlike 2D, 3D rotations do not commute: turn a book 90° about one axis then another, then try the opposite order, and it ends up differently.</p>

<h3>2. Homogeneous transforms: rotation and translation in one matrix</h3>
<p>A <b>pose</b> (position plus orientation) of one frame relative to another is a rotation $R$ and a translation $\mathbf p$: a point $\mathbf x$ in the moving frame is at $R\mathbf x+\mathbf p$ in the fixed frame. That addition spoils simple matrix chaining. The trick is to append a 1 to every point and use a 4 × 4 matrix:</p>
$$T=\begin{pmatrix}R&amp;\mathbf p\\ \mathbf0^\top&amp;1\end{pmatrix},\qquad T\begin{pmatrix}\mathbf x\\1\end{pmatrix}=\begin{pmatrix}R\mathbf x+\mathbf p\\1\end{pmatrix}.$$
<p>Now poses chain by plain multiplication: if $T_{01}$ is frame 1 in frame 0 and $T_{12}$ frame 2 in frame 1, then $T_{02}=T_{01}T_{12}$. A robot's whole kinematic chain becomes a product of matrices, one per joint.</p>
<p>Orientation alone can be stored in several ways. Rotation matrices are unambiguous but use nine numbers for three degrees of freedom. <b>Euler angles</b> (three successive rotations, like roll, pitch, yaw) are intuitive but suffer <b>gimbal lock</b>: at certain angles two of the rotations line up and one degree of freedom is lost, making small orientation changes require huge angle changes. <b>Axis–angle</b> stores a rotation axis and an angle. <b>Unit quaternions</b> (four numbers) avoid gimbal lock and interpolate smoothly, so they are standard in robotics, graphics and spacecraft.</p>

<h3>3. Forward kinematics</h3>
<p>Given the joint values, find the tool pose. For a planar arm with link lengths $L_1$, $L_2$ and joint angles $\theta_1$ (shoulder, from the $x$-axis) and $\theta_2$ (elbow, relative to the first link): the elbow is at $L_1(\cos\theta_1,\sin\theta_1)$, and the second link points at absolute angle $\theta_1+\theta_2$, so</p>
$$x=L_1\cos\theta_1+L_2\cos(\theta_1+\theta_2),\qquad y=L_1\sin\theta_1+L_2\sin(\theta_1+\theta_2).$$
<p>Forward kinematics always has exactly one answer and is easy to compute. For 3D industrial arms, the same idea is organised by conventions such as the <b>Denavit–Hartenberg parameters</b> (four numbers per link describe its transform) or the product-of-exponentials formula. Move the joints of the two-link arm below ($L_1=1$, $L_2=0.7$) and check the formula against the readout.</p>
<div class="viz" data-viz="arm"></div>

<h3>4. Inverse kinematics</h3>
<p>Given a desired hand position, find the joint angles. For the planar arm, the shoulder, elbow and hand form a triangle with sides $L_1$, $L_2$ and $r=\sqrt{x^2+y^2}$. The law of cosines gives the elbow angle:</p>
$$\cos\theta_2=\frac{x^2+y^2-L_1^2-L_2^2}{2L_1L_2}.$$
<p>Then $\theta_1=\operatorname{atan2}(y,x)-\operatorname{atan2}(L_2\sin\theta_2,\,L_1+L_2\cos\theta_2)$: the direction to the hand minus the angle the bent arm makes with that direction. Three things are visible. If $|\cos\theta_2|&gt;1$ there is no solution: the point is outside the <b>workspace</b>, the ring $|L_1-L_2|\le r\le L_1+L_2$. Otherwise there are usually <b>two</b> solutions, $\pm\theta_2$: elbow up and elbow down. And for general 6-joint arms the equations become much harder; many industrial arms are designed (with three wrist axes meeting at a point) precisely so that a closed-form solution exists. Otherwise IK is solved numerically, iterating with the Jacobian.</p>

<h3>5. The Jacobian: velocities, singularities and forces</h3>
<p>Differentiate forward kinematics with respect to time and you get $\dot{\mathbf x}=J(\mathbf q)\dot{\mathbf q}$: hand velocity equals the <b>Jacobian</b> matrix times joint velocities. Each column of $J$ is the hand's velocity when only one joint moves at unit speed. For the planar arm, writing $s_1=\sin\theta_1$, $c_{12}=\cos(\theta_1+\theta_2)$ and so on,</p>
$$J=\begin{pmatrix}-L_1s_1-L_2s_{12}&amp;-L_2s_{12}\\ L_1c_1+L_2c_{12}&amp;L_2c_{12}\end{pmatrix},\qquad\det J=L_1L_2\sin\theta_2.$$
<p>To move the hand at a desired velocity, solve $\dot{\mathbf q}=J^{-1}\dot{\mathbf x}$. This is how straight-line motion is achieved: recompute $J$ every control cycle and set joint speeds accordingly. When $\det J=0$ the arm is at a <b>singularity</b>: here when $\theta_2=0$ or 180°, arm straight or folded. Physically, both joints then move the hand only sideways (perpendicular to the arm), so no combination of joint speeds can move it along the arm. Near a singularity, $J^{-1}$ has huge entries and even a slow hand motion demands enormous joint speeds. Controllers use the pseudo-inverse or <b>damped least squares</b>, which accept a small path error near singularities instead of commanding impossible speeds.</p>
<p>The Jacobian also maps forces. If the hand pushes with force $\mathbf F$ while moving at $\dot{\mathbf x}$, the power $\mathbf F^\top\dot{\mathbf x}$ must equal the power the joints deliver, $\boldsymbol\tau^\top\dot{\mathbf q}$. Since $\dot{\mathbf x}=J\dot{\mathbf q}$ for any $\dot{\mathbf q}$, it follows that $\boldsymbol\tau=J^\top\mathbf F$: the joint torques needed to hold a force at the hand. Near a singularity this works in the robot's favour: a straight arm can resist a large force along its length with almost no joint torque, which is why you lock your elbow to push a heavy door.</p>

<h3>6. Degrees of freedom and workspace</h3>
<p>Placing a tool at an arbitrary position (3 numbers) and orientation (3 numbers) in space needs at least 6 joints. Arms with 7 are <b>redundant</b>: infinitely many joint configurations reach the same pose, and the spare freedom can avoid obstacles, singularities or joint limits, as your own arm does (you can move your elbow while keeping your hand still). Mobile robots have kinematic constraints of a different kind: a differential-drive robot cannot move sideways, yet it can still reach any position and heading by manoeuvring. Constraints on velocity that do not restrict reachable positions are called <b>nonholonomic</b>; parallel parking a car is the classic example.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: forward kinematics</b>
<p>$L_1=1$, $L_2=0.7$, $\theta_1=30°$, $\theta_2=60°$. Hand position?</p>
<p>$x=\cos30°+0.7\cos90°=0.866$; $y=\sin30°+0.7\sin90°=0.5+0.7=1.2$. Set the demo to these angles to check.</p></div>
<div class="ex"><b>Example 2: inverse kinematics</b>
<p>Same arm; reach $(1.2,\ 0.5)$.</p>
<p>$r^2=1.69$, inside the workspace ($0.3\le r=1.3\le1.7$). $\cos\theta_2=\frac{1.69-1-0.49}{1.4}=0.143$, so $\theta_2=\pm81.8°$. Elbow with $\theta_2=+81.8°$: $\operatorname{atan2}(0.5,1.2)=22.6°$ and $\operatorname{atan2}(0.7\times0.990,\ 1+0.7\times0.143)=\operatorname{atan2}(0.693,1.100)=32.2°$, so $\theta_1=-9.6°$. Check: $x=\cos(-9.6°)+0.7\cos72.2°=0.986+0.214=1.200$, $y=-0.167+0.667=0.500$. The other solution is $\theta_2=-81.8°$, $\theta_1=22.6+32.2=54.8°$.</p></div>
<div class="ex"><b>Example 3: Jacobian, speeds and torques</b>
<p>At $\theta_1=0$, $\theta_2=90°$ the hand is at $(1,\ 0.7)$. Find the joint speeds for a hand velocity of 0.1 m/s in $+x$, and the torques to hold a 10 N downward load.</p>
<p>$J=\begin{pmatrix}-0.7&amp;-0.7\\1&amp;0\end{pmatrix}$, $\det J=0.7$. Second row: $\dot\theta_1=0$; first row: $-0.7\dot\theta_2=0.1$, so $\dot\theta_2=-0.143$ rad/s. Torques $\boldsymbol\tau=J^\top(0,-10)^\top=(-10,\ 0)$ N·m. Check physically: the load is 1 m horizontally from the shoulder (10 N·m) and directly above the elbow, so the elbow needs no torque.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Using <code>atan</code> instead of <code>atan2</code></b>, which loses the quadrant.</li>
<li><b>Multiplying transforms in the wrong order.</b> $T_{01}T_{12}$ is not $T_{12}T_{01}$.</li>
<li><b>Assuming IK has one answer,</b> or forgetting to check reachability.</li>
<li><b>Commanding straight-line paths through singularities</b> without damping or replanning.</li>
<li><b>Mixing degrees and radians</b> in trigonometric code.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the inverse of a rotation matrix its transpose?</li>
<li>Why do homogeneous coordinates add a fourth component of 1?</li>
<li>Derive the elbow angle for the two-link arm from the law of cosines.</li>
<li>What does a zero Jacobian determinant mean physically?</li>
<li>Derive $\boldsymbol\tau=J^\top\mathbf F$ from conservation of power.</li>
<li>Why is a 7-joint arm called redundant?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Apply $R(90°)$ to the point $(1,0)$, then to $(0,1)$.</p><details><summary>Show solution</summary><p>$(0,1)$ and $(-1,0)$: each is turned a quarter-turn anticlockwise.</p></details></div>
<div class="prob"><p>With $L_1=1$, $L_2=0.7$, where is the hand at $\theta_1=\theta_2=0$? What is special there?</p><details><summary>Show solution</summary><p>$(1.7,0)$. The arm is straight: $\det J=0$, a singularity at the edge of the workspace.</p></details></div>
<div class="prob"><p>Can that arm reach $(2,0)$? $(0.2,0)$? $(0,1.5)$?</p><details><summary>Show solution</summary><p>No ($r=2&gt;1.7$); no ($r=0.2&lt;0.3$); yes ($r=1.5$).</p></details></div>
<div class="prob"><p>Joint angles to reach $(0,1.7)$?</p><details><summary>Show solution</summary><p>Straight up: $\theta_1=90°$, $\theta_2=0$ (one solution only, as it is a singular point).</p></details></div>
<div class="prob"><p>Frame 1 is frame 0 rotated by 90° and shifted by $(2,0)$. Where in frame 0 is the point $(1,0)$ of frame 1?</p><details><summary>Show solution</summary><p>$R(90°)(1,0)+(2,0)=(0,1)+(2,0)=(2,1)$.</p></details></div>
<div class="prob"><p>For the two-link arm, $\det J$ at $\theta_2=30°$ and at $\theta_2=90°$? Where is it best conditioned?</p><details><summary>Show solution</summary><p>$0.7\times0.5=0.35$ and $0.7$. Best (largest) at $\theta_2=\pm90°$, elbow at a right angle.</p></details></div>
<div class="prob"><p>A straight arm (singular) pushes along its length. Why can it hold a large force with small joint torques?</p><details><summary>Show solution</summary><p>In $\boldsymbol\tau=J^\top\mathbf F$, a force along the arm is in the direction the hand cannot move, so it produces no work under joint motion and needs no torque; the structure carries it.</p></details></div>
<div class="prob"><p>Why can a two-wheeled differential-drive robot still reach a parking spot beside it, despite being unable to move sideways?</p><details><summary>Show solution</summary><p>Its constraint limits instantaneous velocity, not reachable configurations. By alternating turning and driving it can reach any position and heading: the constraint is nonholonomic.</p></details></div>
</div>
''', ['d1-18', 'd1-15'])
