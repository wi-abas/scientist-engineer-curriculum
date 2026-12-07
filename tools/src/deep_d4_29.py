L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-29', 'Core', r'''
<p>An oxygen molecule diffusing through water takes about a quarter of a millisecond to cross one micrometre, but about seven hours to cross one centimetre. Your thigh muscles are tens of centimetres from your lungs, yet when you start to sprint they receive extra oxygen within seconds. How? The body cannot speed up diffusion, so it is built to avoid needing it over any distance longer than a few cells: air is pumped deep into the lungs, blood is pumped to within a few micrometres of every cell, and diffusion only has to cover the last tiny gap. <b>Physiology</b> is the study of how the body's organs work and cooperate like this, and above all how they keep conditions inside the body steady while conditions outside change. It is the foundation for understanding disease, drug action, exercise and the design of medical devices.</p>

<h2>Core ideas</h2>

<h3>1. Homeostasis: the body as a control system</h3>
<p>Your cells work only within narrow conditions, so the body holds many variables close to set values: core temperature about 37 °C, blood glucose about 4 to 7 millimoles per litre (mM), blood pH 7.35 to 7.45, and blood <b>osmolality</b> (the total concentration of dissolved particles) about 290 milliosmoles per kilogram. Keeping them steady is called <b>homeostasis</b>.</p>
<p>The main tool is <b>negative feedback</b>, the same logic as a thermostat. A <b>sensor</b> measures the variable, a <b>control centre</b> compares it with the set point, and an <b>effector</b> acts to push it back. When blood glucose rises after a meal, cells in the pancreas sense it and release insulin, and muscle, fat and liver take up glucose until the level falls and insulin release stops. The response opposes the change that triggered it, which is what "negative" means.</p>
<p>How well does feedback work? Engineers describe a feedback loop by its <b>gain</b> $G$: how strongly the correction responds to an error. If a disturbance would shift a variable by $D$ with no control, the loop leaves a residual error of about $D/(1+G)$. For body temperature the gain has been estimated at around 30: a cold environment that would cool you by 10 °C without control cools you by about $10/31\approx0.3$ °C. The baroreceptor reflex for blood pressure is estimated at only about 2, which is why other, slower systems, such as the kidneys, finish the job.</p>
<p><b>Positive feedback</b> amplifies a change instead, and the body uses it for events that must run to completion: in childbirth, stretching of the cervix releases the hormone oxytocin, which strengthens contractions, which stretch the cervix more, until the baby is born. Blood clotting and the rising phase of a nerve impulse work the same way.</p>

<h3>2. The heart and circulation: a pump, pipes and Ohm's law</h3>
<p>The heart is two pumps side by side. The right side sends blood through the lungs; the left side sends it to the rest of the body. The volume pumped per minute is the <b>cardiac output</b>:</p>
$$\text{cardiac output}=\text{heart rate}\times\text{stroke volume}.$$
<p>At rest, 70 beats per minute times 70 mL per beat is about 4.9 L/min, so your whole blood volume of about 5 L goes round once a minute. A trained athlete at full effort can exceed 25 L/min, mostly by a larger stroke volume.</p>
<p>Blood flows from high to low pressure, resisted by the vessels, just as current flows through a resistor. The electrical relation $V=IR$ becomes</p>
$$\text{mean arterial pressure}\approx\text{cardiac output}\times\text{total peripheral resistance}.$$
<p>Most resistance lies in the <b>arterioles</b>, small muscular arteries that can narrow or widen. Their effect is huge because of <b>Poiseuille's law</b>: for steady flow through a tube, flow is proportional to the fourth power of the radius, $Q\propto r^4$. Halving the radius cuts flow by $2^4=16$ times at the same pressure. So small changes in arteriole diameter redirect blood: during exercise the arterioles in muscle open and those in the gut narrow.</p>
<p>Two automatic adjustments keep the system balanced. The <b>Frank–Starling law</b>: the more the heart fills, the more its muscle fibres are stretched, and the harder they contract, so the heart automatically pumps out whatever returns to it. The <b>baroreceptor reflex</b>: stretch sensors in the aorta and carotid arteries report pressure to the brainstem, which adjusts heart rate and arteriole tone within seconds. When you stand up, blood pools in your legs, pressure drops, and the reflex speeds your heart before you faint.</p>
<p>The actual exchange happens in <b>capillaries</b>, vessels just wide enough for a red cell, with walls one cell thick. No cell is more than about 0.1 mm from a capillary. Fluid movement across the capillary wall is set by a tug of war, the <b>Starling forces</b>: blood pressure pushes fluid out, while proteins in plasma, which cannot leave, pull water back in by osmosis (the <b>oncotic pressure</b>). If plasma protein falls, as in severe malnutrition or liver disease, less water returns and tissues swell (oedema).</p>

<h3>3. Lungs: bringing air close to blood</h3>
<p>Breathing in is active: the diaphragm, a dome of muscle under the lungs, contracts and flattens, the chest expands, lung pressure falls slightly below atmospheric pressure, and air flows in. Breathing out at rest is passive recoil. Air reaches about 300 to 500 million <b>alveoli</b>, tiny air sacs with a total surface of about 70 m², the area of a badminton court, separated from blood by a barrier less than 1 µm thick.</p>
<p>Why such a thin barrier? Diffusion time grows with the square of distance, $t\approx x^2/(2D)$, where $D$ is the diffusion coefficient. For oxygen in tissue, $D\approx2\times10^{-9}$ m²/s. Across 1 µm, $t\approx(10^{-6})^2/(4\times10^{-9})=2.5\times10^{-4}$ s. A red cell spends about 0.75 s in a lung capillary, so there is ample time. Across 1 cm, $t\approx(10^{-2})^2/(4\times10^{-9})=2.5\times10^4$ s, about 7 hours. Gas moves from where its <b>partial pressure</b> (its share of the total gas pressure) is higher to where it is lower: oxygen into blood, carbon dioxide out.</p>
<p>Oxygen dissolves poorly in plasma, so almost all of it rides on <b>haemoglobin</b>, the protein that fills red cells. Each haemoglobin binds up to four O₂ molecules, and binding one makes the next easier, so the binding curve is S-shaped: nearly full in the lungs, but releasing a large share over the modest drop in partial pressure found in tissues. Carbon dioxide, acid and heat, all produced by active muscle, shift the curve so haemoglobin lets go of more oxygen exactly where it is needed (the <b>Bohr effect</b>). Most CO₂ travels as bicarbonate ions. Breathing is driven mainly by sensors in the brainstem that respond to CO₂ and pH, not to oxygen, which is why holding your breath becomes unbearable because of rising CO₂.</p>

<h3>4. Kidneys: filter everything, take back what you need</h3>
<p>The kidneys filter about 125 mL of plasma per minute, the <b>glomerular filtration rate</b> (GFR). That is $125\times1440\approx180$ L per day, while only about 1.5 L of urine is made, so about 99% of the filtered fluid is reabsorbed. Why filter so much only to take it back? Because filtering is indiscriminate: small waste molecules such as urea, toxins and drugs are cleared without the kidney having to recognise each one, while useful substances (glucose, sodium, amino acids, water) are reclaimed by specific transporters along each <b>nephron</b>, the kidney's working unit (about a million per kidney). Some wastes and drugs are also actively secreted into the tubule.</p>
<p>Transporters can be saturated. Glucose transporters can reclaim all filtered glucose only up to a blood level of about 10 mM; above that, glucose spills into urine and drags water with it by osmosis. That is why untreated diabetes causes sugary urine and heavy urination. The kidneys also adjust water loss with antidiuretic hormone (ADH), which inserts water channels into the collecting ducts; regulate blood pressure through the renin–angiotensin–aldosterone hormone system; balance acid by excreting H⁺; and release erythropoietin, the hormone that drives red blood cell production.</p>

<h3>5. Digestion and the liver</h3>
<p>Digestion breaks food down mechanically (chewing, churning) and chemically, with enzymes: amylase for starch, proteases for proteins, lipases for fats, helped by bile, which breaks fat into tiny droplets so lipases have more surface to work on. Absorption happens mostly in the small intestine, whose folds, finger-like <b>villi</b> and microscopic <b>microvilli</b> raise its internal area to about 30 m². The colon reabsorbs water. Blood from the gut goes first to the <b>liver</b>, which stores glucose as glycogen, makes plasma proteins and bile, and chemically modifies drugs and toxins so they can be excreted.</p>

<h3>6. Muscle: turning chemical energy into force</h3>
<p>Muscle cells contain overlapping filaments of two proteins, actin and myosin. Myosin heads grab actin, pull, let go and grab again, each cycle powered by one ATP: the filaments slide past each other and the cell shortens (the <b>sliding filament</b> model). At rest, a protein complex (troponin and tropomyosin) covers the binding sites on actin. A nerve impulse makes the cell release calcium ions from internal stores; Ca²⁺ binds troponin, uncovers the sites, and contraction starts. This chain from electrical signal to force is <b>excitation–contraction coupling</b>. Skeletal muscle is under voluntary control; cardiac muscle contracts rhythmically, its cells electrically linked so the heart beats as a unit; smooth muscle lines blood vessels and the gut.</p>

<h3>7. Integration: exercise</h3>
<p>Systems are coupled by nerves and hormones. Start running: the sympathetic nervous system raises heart rate and the force of each beat; arterioles in muscle open while those in the gut and kidney narrow; breathing deepens as CO₂ rises; adrenaline and glucagon release glucose and fat for fuel; and when core temperature climbs, skin vessels open and sweat glands cool you by evaporation. Each is a negative-feedback loop, and together they keep the internal environment nearly steady at ten times the resting energy use.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: the Fick principle</b>
<p>A person at rest uses 250 mL of O₂ per minute. Arterial blood carries 200 mL O₂ per litre and venous blood returning to the heart carries 150 mL per litre. What is the cardiac output?</p>
<p>Each litre of blood delivers $200-150=50$ mL of O₂ to the tissues. To deliver 250 mL/min the heart must pump $250/50=5$ L/min. This conservation argument, by Adolf Fick in 1870, was the first way to measure cardiac output.</p></div>
<div class="ex"><b>Example 2: vessel radius and resistance</b>
<p>An artery feeding part of the heart is narrowed by plaque to 60% of its radius. At the same pressure, what fraction of the original flow passes?</p>
<p>Flow scales as $r^4$: $0.6^4=0.13$. Only 13% of the original flow. A narrowing that looks modest on a scan can starve a tissue, which is why a 40% loss of radius can cause chest pain on exertion.</p></div>
<div class="ex"><b>Example 3: glucose in urine</b>
<p>GFR is 125 mL/min and the kidneys can reabsorb at most about 1.9 mmol of glucose per minute. At what blood glucose does glucose start to appear in urine?</p>
<p>Filtered glucose = GFR × concentration. Setting $0.125\ \text{L/min}\times c=1.9$ mmol/min gives $c\approx15$ mM. In practice glucose starts to appear at about 10 mM, a bit earlier, because individual nephrons differ and some saturate first.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Thinking "negative feedback" means something bad.</b> It means the response opposes the change; it is how stability is maintained.</li>
<li><b>Treating vessel resistance as proportional to radius.</b> It scales as $1/r^4$, so small diameter changes matter enormously.</li>
<li><b>Believing low oxygen is the main drive to breathe.</b> In healthy people it is mainly CO₂ and pH.</li>
<li><b>Thinking the kidney filters only waste.</b> It filters almost everything small, then reclaims what is useful.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does diffusion alone fail over a centimetre but work over a micrometre?</li>
<li>Why does a loop with gain 30 keep temperature much steadier than one with gain 2?</li>
<li>How does the S-shaped haemoglobin curve help deliver oxygen where it is needed?</li>
<li>Why does the kidney filter 180 L a day only to reabsorb 99% of it?</li>
<li>What links a nerve impulse to muscle contraction?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Heart rate 70 beats per minute, stroke volume 70 mL. What is the cardiac output?</p><details><summary>Show solution</summary><p>$70\times70=4{,}900$ mL/min, about 4.9 L/min.</p></details></div>
<div class="prob"><p>If arterioles constrict to 80% of their radius, by how much does resistance change?</p><details><summary>Show solution</summary><p>Resistance scales as $1/r^4$: $1/0.8^4\approx2.44$ times higher.</p></details></div>
<div class="prob"><p>Why does a person with uncontrolled diabetes produce large volumes of glucose-rich urine?</p><details><summary>Show solution</summary><p>Blood glucose exceeds the kidney's reabsorption capacity (its transport maximum), so glucose stays in the filtrate and draws water with it by osmosis.</p></details></div>
<div class="prob"><p>During exercise a person uses 2,000 mL O₂/min, arterial blood carries 200 mL/L and venous blood 50 mL/L. Cardiac output?</p><details><summary>Show solution</summary><p>$2{,}000/(200-50)\approx13.3$ L/min.</p></details></div>
<div class="prob"><p>Mean arterial pressure is 90 mmHg and cardiac output is 5 L/min. If drugs reduce peripheral resistance by 20% and cardiac output stays the same, what is the new pressure?</p><details><summary>Show solution</summary><p>Pressure is proportional to resistance at fixed output: $90\times0.8=72$ mmHg. (In reality the baroreceptor reflex would raise heart rate and partly offset this.)</p></details></div>
<div class="prob"><p>If the alveolar barrier thickened from 0.5 µm to 5 µm because of scarring, by what factor would diffusion time rise?</p><details><summary>Show solution</summary><p>Time scales as distance squared: $10^2=100$ times longer, which is why lung scarring causes breathlessness, especially on exertion when blood moves through faster.</p></details></div>
<div class="prob"><p>A cold room would lower body temperature by 6 °C without control. With a loop gain of 29, how much does it actually fall?</p><details><summary>Show solution</summary><p>$6/(1+29)=0.2$ °C.</p></details></div>
<div class="prob"><p>Why is childbirth controlled by positive feedback rather than negative feedback?</p><details><summary>Show solution</summary><p>Birth must run to completion rather than return to a set point. Positive feedback (stretch → oxytocin → stronger contractions → more stretch) escalates until delivery ends the stimulus.</p></details></div>
</div>
''', ['d4-28', 'd2-10'])
