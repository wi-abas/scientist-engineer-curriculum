L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d9-27', 'Core', r'''
<p>Two desktop 3D printers use the same stepper motors, the same controller chip and the same firmware. One prints crisp corners; the other leaves faint ripples after every sharp turn. The difference is not in the electronics or the code but in the frame: the second one is a little less stiff, so each sudden change of direction sets it vibrating, and the nozzle draws the vibration into the plastic. Turning up the motor speed or tuning the software cannot fix a wobbly frame. That is the central lesson of <b>mechatronics</b>, the integration of mechanical engineering, electronics, control and software into one system design: a machine is only as good as its weakest link, and the links interact. Robots, drones, 3D printers, autonomous lab instruments, prosthetics and cars are all mechatronic systems.</p>

<h2>Core ideas</h2>
<p>Every mechatronic system is a feedback loop that passes through several engineering domains in turn: sensing, computing, driving and moving. The figure shows that loop, and the sections below explain how choices in one domain set limits in the others.</p>

<h3>1. The system loop</h3>
<p>Sense (sensors and signal conditioning) → think (a microcontroller or computer running estimation and control) → act (drivers, actuators, mechanisms) → the physical process → back to sense. Around the loop sit power supply, communication and a user interface. Each stage adds its own delay, noise, resolution limit and nonlinearity, and the loop's overall performance is bounded by the worst of them. A perfect controller cannot fix a flexible mechanism, and a stiff mechanism cannot help a noisy sensor.</p>

<h3>2. Why the domains cannot be designed separately</h3>
<p><b>Mechanical resonance limits control bandwidth.</b> A structure with its first natural frequency at $f_r$ behaves as a rigid body only well below $f_r$. If the controller tries to act near that frequency, it pumps energy into the vibration and can even go unstable. A common rule is to keep the closed-loop bandwidth below about a third to a fifth of the first resonance. So a stiffer frame (higher $f_r$) directly permits a faster, more accurate controller; that was the printers' story.</p>
<p><b>Sensor resolution limits what the controller can see.</b> Velocity is often computed by differencing encoder counts each sample period. If the encoder has $N$ counts per revolution and the loop runs every $T$ seconds, the smallest nonzero velocity it can register is one count per sample, $\frac{1}{NT}$ revolutions per second. At low speeds the velocity estimate jumps between 0 and that value, and a derivative term turns the jumps into noise.</p>
<p><b>Gearing reshapes the load.</b> A gear ratio $N$ multiplies torque and divides load inertia by $N^2$ as seen by the motor, but adds backlash and compliance that sit inside the control loop and limit precision.</p>
<p><b>Sampling adds delay.</b> A digital controller acts on information up to one sample old, and holding its output for a sample adds about half a period of effective delay more; as control theory showed, delay erodes phase margin. Sampling 10–20 times faster than the desired bandwidth keeps this small.</p>
<p>Because of these couplings, good practice is to model the whole system early, with block diagrams and simulation in Python, Simulink or Modelica, and to allocate an <b>error budget</b>: decide how much of the allowed error each subsystem may contribute. Independent random errors combine as the square root of the sum of squares; a conservative worst case simply adds them.</p>

<h3>3. A typical architecture</h3>
<ul><li><b>Low-level real-time control</b> on microcontrollers: motor current loops at 10–20 kHz, position and velocity loops at 1–10 kHz, where timing must be exact.</li>
<li><b>High-level</b> planning, perception and user interface on a computer, often Linux with ROS 2, where timing is less critical but computation is heavy.</li>
<li><b>Communication</b> between them: CAN, EtherCAT, serial, USB, Wi-Fi.</li>
<li><b>Safety</b> independent of the software: emergency stops that cut motor power directly, limit switches, watchdogs, current limits, and fail-safe states such as brakes that engage when power is lost.</li></ul>

<h3>4. Fusing sensors: the camera gimbal</h3>
<p>A handheld camera gimbal must know its angle. A gyroscope measures angular rate; integrating it gives a smooth, fast angle estimate, but any tiny bias integrates into a steadily growing drift. An accelerometer measures the direction of gravity, giving an absolute tilt angle that never drifts, but it is noisy and fooled by every jolt of the user's hand. Their strengths are complementary: the gyro is trustworthy over short times, the accelerometer over long ones. The <b>complementary filter</b> blends them each sample:</p>
$$\hat\theta_k=\alpha\left(\hat\theta_{k-1}+\omega_k\Delta t\right)+(1-\alpha)\,\theta_{acc,k},$$
<p>with $\alpha$ close to 1. It high-passes the gyro and low-passes the accelerometer, with a crossover time constant of about $\frac{\alpha\Delta t}{1-\alpha}$. A Kalman filter does the same blending with weights computed from the noise statistics. The estimate feeds a controller at around 1 kHz, which drives brushless motors with field-oriented control on each axis, and the mechanical design balances the camera so that the motors only fight disturbances, not gravity.</p>

<h3>5. Development practice</h3>
<ul><li>Bring up subsystems one at a time (power, then sensors, then one motor) and integrate step by step.</li>
<li>Log data from every run and plot it; most problems are obvious in a plot and invisible on a serial console.</li>
<li>Use <b>hardware-in-the-loop</b> testing: the real controller drives a simulated plant, so dangerous or expensive cases can be tested safely.</li>
<li>Version-control firmware, schematics, CAD and wiring documentation together.</li>
<li>Expect integration problems: motor noise coupling into sensors, timing jitter, mechanical resonances excited by the control loop, thermal drift.</li></ul>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: how fine is the velocity estimate?</b>
<p>A motor has a 1000-line encoder read in quadrature (4000 counts per revolution) and a 1 kHz control loop. Smallest measurable speed?</p>
<p>$\frac{1}{4000\times0.001}=0.25$ rev/s $=15$ rpm. Below 15 rpm the estimate flickers between 0 and 15 rpm. Remedies: a finer encoder, measuring the time between counts instead of counts per period, or an observer that estimates velocity from a model.</p></div>
<div class="ex"><b>Example 2: frame stiffness and control bandwidth</b>
<p>A printer gantry's first resonance is at 40 Hz. Roughly what position-loop bandwidth is safe? What if the frame is stiffened to double its stiffness?</p>
<p>A fifth to a third of 40 Hz: about 8–13 Hz. Natural frequency scales as $\sqrt{k/m}$, so doubling stiffness raises it to $40\sqrt2=57$ Hz and allows about 11–19 Hz. Making the moving parts lighter helps in the same way.</p></div>
<div class="ex"><b>Example 3: an error budget</b>
<p>A positioning stage has encoder quantisation 0.01 mm, backlash 0.05 mm, thermal drift 0.03 mm and control error 0.02 mm. Combined error?</p>
<p>Root-sum-square: $\sqrt{0.01^2+0.05^2+0.03^2+0.02^2}=\sqrt{0.0039}=0.062$ mm. Worst case: 0.11 mm. Backlash dominates, so that is where to spend money (preloaded screw, direct encoder on the load).</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Trying to fix mechanical problems in software,</b> such as compensating a flexible frame with ever more aggressive tuning.</li>
<li><b>Designing subsystems in isolation</b> and discovering incompatibilities at integration.</li>
<li><b>Relying on software alone for safety;</b> emergency stops must work if the code hangs.</li>
<li><b>Not logging data,</b> then guessing at intermittent faults.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a mechanical resonance limit control bandwidth?</li>
<li>How does encoder resolution limit low-speed velocity control?</li>
<li>Why do a gyroscope and an accelerometer complement each other?</li>
<li>Why combine independent errors by root-sum-square?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>An encoder gives 2048 counts per revolution and the loop runs at 2 kHz. Smallest measurable speed in rpm?</p><details><summary>Show solution</summary><p>$\frac{1}{2048\times0.0005}=0.98$ rev/s, about 59 rpm.</p></details></div>
<div class="prob"><p>A complementary filter runs at 1 kHz with $\alpha=0.98$. Crossover time constant?</p><details><summary>Show solution</summary><p>$\frac{0.98\times0.001}{0.02}=0.049$ s, about 50 ms: shorter-term changes come from the gyro, longer-term from the accelerometer.</p></details></div>
<div class="prob"><p>A robot arm's first resonance is 15 Hz. A designer wants a 10 Hz position bandwidth. Comment.</p><details><summary>Show solution</summary><p>Too close: aim below 3–5 Hz, or stiffen and lighten the arm to raise the resonance above 30–50 Hz first.</p></details></div>
<div class="prob"><p>Errors of 5, 12 and 9 µm are independent. Root-sum-square and worst-case totals?</p><details><summary>Show solution</summary><p>$\sqrt{25+144+81}=15.8$ µm; worst case 26 µm.</p></details></div>
<div class="prob"><p>Why should a lab robot's emergency stop cut motor power in hardware rather than send a stop command to the software?</p><details><summary>Show solution</summary><p>If the software is hung or faulty, a command may never be executed. A hardware cut works regardless of the software state.</p></details></div>
<div class="prob"><p>Motor noise resets the microcontroller whenever the motor starts. List three likely fixes.</p><details><summary>Show solution</summary><p>Bulk and ceramic decoupling capacitors at the driver and the microcontroller; separate power and ground returns joined at one point; twisted, shielded motor wires routed away from logic; a separate regulator for the logic supply.</p></details></div>
</div>
''', ['d9-21', 'd9-17', 'd9-20'])
