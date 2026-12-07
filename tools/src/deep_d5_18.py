L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-18', 'Core', r'''
<p>An X-ray shows a broken wrist bone in a fraction of a second, but it cannot see a torn knee ligament. An MRI scan shows that ligament in beautiful detail, but takes half an hour and cannot be used with some older pacemakers. Ultrasound shows a fetus's heart beating in real time from a handheld probe, but cannot see through the skull or the air-filled lungs. Why does each machine see some things and miss others? Because each one measures a different physical property of tissue. X-rays measure how strongly tissue absorbs high-energy photons; MRI measures how hydrogen nuclei in water and fat behave in a magnetic field; ultrasound measures where sound bounces back; nuclear medicine measures where a radioactive tracer goes. Once you know the physics, you can predict what each image will show, why artefacts appear, what the radiation risks are, and which test to choose for a given clinical question. <b>Medical imaging</b> lets clinicians see inside the body without surgery, and it is also where much of medical AI is being applied.</p>

<h2>Core ideas</h2>

<h3>1. X-ray radiography: shadows of absorption</h3>
<p>X-rays are high-energy photons, typically 20 to 150 kiloelectronvolts (keV). They are produced by firing electrons at a metal target, passed through the patient, and recorded by a detector on the other side. The image is a shadow: bright where few X-rays got through, dark where many did. The main imaging methods differ in what physical property they detect, and in cost, speed and safety.</p>
<p>A narrow beam of X-rays loses a fixed fraction of its photons per centimetre of tissue, so intensity falls exponentially with thickness $x$:</p>
$$I=I_0e^{-\mu x},$$
<p>where $\mu$, the <b>linear attenuation coefficient</b>, depends on the tissue and the photon energy. For soft tissue at typical energies $\mu\approx0.2$ per cm, so through 20 cm of body only $e^{-4}\approx2\%$ of photons emerge. Contrast arises because $\mu$ differs between tissues. Much of it comes from the <b>photoelectric effect</b>, in which an atom absorbs a photon completely; its probability rises roughly as the cube of atomic number $Z$ and falls as the cube of photon energy. Bone contains calcium ($Z=20$), while soft tissue is mainly hydrogen, carbon, nitrogen and oxygen (effective $Z$ about 7), so bone absorbs far more and appears white. Air absorbs almost nothing and appears black; fat, muscle and organs are similar shades of grey. That is why X-rays show bones and lungs well but cannot separate a ligament from the muscle around it. Iodine ($Z=53$) and barium ($Z=56$) absorb strongly, so they are used as <b>contrast agents</b> to outline blood vessels or the gut. <b>Mammography</b> uses low-energy X-rays, where the photoelectric effect dominates, to maximise the small differences in breast soft tissue.</p>
<p>A radiograph is a 2D projection, so structures at different depths overlap; that is why chest X-rays are often taken from two directions. <b>Fluoroscopy</b> is continuous X-ray imaging, used to guide catheters and procedures.</p>

<h3>2. Radiation dose and risk</h3>
<p>X-rays are <b>ionising</b>: they have enough energy to knock electrons out of atoms and damage DNA. The biological dose is measured in <b>sieverts</b> (Sv), usually millisieverts (mSv). Natural background radiation from rocks, radon gas and cosmic rays gives about 2 to 3 mSv a year. A chest X-ray is about 0.02 mSv, a few days of background. A CT of the head is about 2 mSv, and of the abdomen around 8 to 10 mSv.</p>
<p>Risk is estimated from studies of atomic bomb survivors and other exposures, assuming (cautiously) that risk is proportional to dose even at low doses. A commonly used figure is about 5% lifetime fatal cancer risk per sievert. So a 10 mSv scan adds about $0.01\times0.05=0.0005$, or 1 in 2,000, to a baseline lifetime cancer death risk of roughly 1 in 4. That is small for a scan that answers an important question, but it adds up across repeated scans and is larger for children, whose cells divide more and who have longer lives ahead for cancer to develop. Hence the principle of keeping doses "as low as reasonably achievable" and choosing non-ionising methods when they answer the question.</p>

<h3>3. Computed tomography: slices from projections</h3>
<p><b>Computed tomography</b> (CT) rotates an X-ray source and detector around the patient, recording projections from hundreds of angles. Each projection measures the total attenuation along many lines through the body. The mathematical problem is to recover $\mu$ at every point in a slice from all those line totals. The classic solution, <b>filtered back-projection</b>, smears each projection back across the image along the direction it was taken and adds them up, after a sharpening filter that cancels the blur this would otherwise cause; it is an inversion of what mathematicians call the Radon transform. Modern scanners use iterative and deep-learning reconstruction, which allow lower doses.</p>
<p>CT values are expressed in <b>Hounsfield units</b> (HU), which rescale $\mu$ relative to water:</p>
$$\text{HU}=1000\times\frac{\mu-\mu_{\text{water}}}{\mu_{\text{water}}}.$$
<p>By definition water is 0 HU and air (with $\mu\approx0$) is −1000. Fat is about −100, soft tissue +20 to +80, fresh blood about +50 to +80, and bone +400 to over +1,000. A screen can show only about 256 grey levels and the eye distinguishes far fewer, so <b>windowing</b> maps a chosen range of HU onto the grey scale: a "brain window" spreads 0 to 80 HU across the full range to separate grey matter, white matter and fresh blood, while a "lung window" centres around −600 HU. CT is fast (a whole chest in seconds), widely available and excellent for bone, lungs, bleeding and injuries.</p>

<h3>4. MRI: listening to hydrogen nuclei</h3>
<p>The body is about 60% water, and each water molecule contains two hydrogen nuclei, single protons, which behave like tiny spinning magnets. In a strong magnetic field $B$, typically 1.5 or 3 tesla (T), tens of thousands of times Earth's field, the protons <b>precess</b> (wobble around the field direction like a spinning top) at the <b>Larmor frequency</b>:</p>
$$f=\frac{\gamma}{2\pi}B,\qquad \frac{\gamma}{2\pi}=42.58\ \text{MHz/T for }^1\text{H}.$$
<p>At 3 T this is about 128 MHz, a radio frequency. Slightly more protons align with the field than against it, giving a net magnetisation. The excess is tiny: the energy difference between the two states is $hf\approx8.5\times10^{-26}$ J at 3 T, compared with thermal energy $kT\approx4.3\times10^{-21}$ J, so only about 10 protons per million are in excess. MRI works anyway because there are so many protons: about $7\times10^{22}$ in a cubic centimetre of water.</p>
<p>A radio-frequency pulse at the Larmor frequency tips this magnetisation away from the field. As it precesses, it induces a radio signal in a receiver coil, and as it relaxes back the signal changes in two ways. <b>T1</b> is how quickly magnetisation regrows along the field (hundreds of milliseconds to seconds); <b>T2</b> is how quickly the precessing protons fall out of step with each other and the signal dies away (tens to hundreds of milliseconds). Both depend on how freely water molecules move and what they are near. Fat has short T1, so it is bright on T1-weighted images, which show anatomy well. Free water, as in fluid, swelling (oedema) and many tumours, has long T2, so it is bright on T2-weighted images, which are good at showing disease. By choosing pulse timings, radiographers make images sensitive to different properties: this is why MRI distinguishes soft tissues so much better than X-ray methods.</p>
<p>To know where each signal comes from, <b>gradient coils</b> add a field that changes linearly with position, so protons at different positions precess at different frequencies. A gradient of 10 millitesla per metre makes the frequency change by about 426 Hz per millimetre. The recorded signal is a mixture of frequencies; a Fourier transform separates them back into positions. The raw data are called <b>k-space</b>. Each switching of the gradients causes the loud banging noise.</p>
<p>MRI uses no ionising radiation and gives superb soft-tissue contrast, ideal for brain, spinal cord, joints and many tumours. But it is slow and expensive, the strong field can pull in ferromagnetic objects and interfere with some implants, and patients must lie still in a narrow tube. Variants include <b>diffusion-weighted MRI</b>, which detects the restricted water movement in cells swollen by early stroke within minutes; <b>functional MRI</b>, which detects the change in blood oxygenation when brain regions become active; MR angiography of vessels; and gadolinium contrast agents, which shorten T1 where blood vessels are leaky.</p>

<h3>5. Ultrasound: echoes in real time</h3>
<p>An ultrasound probe sends short pulses of high-frequency sound (2 to 15 MHz) into the body and listens for echoes. Sound travels through soft tissue at about $c=1540$ m/s, so an echo returning after time $t$ came from depth $d=ct/2$ (the factor 2 because the sound travels there and back).</p>
<p>Echoes arise at boundaries between tissues with different <b>acoustic impedance</b> $Z=\rho c$ (density times sound speed). The fraction of intensity reflected at a boundary is</p>
$$R=\left(\frac{Z_2-Z_1}{Z_2+Z_1}\right)^2.$$
<p>Between fat and muscle, $R$ is about 1%: most sound continues and deeper structures can be seen. Between soft tissue and air, $Z$ differs by a factor of about 4,000 and over 99.9% is reflected, which is why ultrasound cannot see through lungs or gas-filled bowel and why gel is used to remove air between probe and skin. Bone reflects and absorbs strongly, casting an acoustic shadow. There is a trade-off in frequency: the wavelength $\lambda=c/f$ is 0.3 mm at 5 MHz, and shorter wavelengths give finer detail, but attenuation rises with frequency, so high frequencies are used for shallow structures (tendons, thyroid) and low frequencies for deep ones (abdomen, heart).</p>
<p>Moving blood shifts the echo's frequency by the <b>Doppler effect</b>: $\Delta f=2fv\cos\theta/c$, where $v$ is the blood speed and $\theta$ the angle between beam and flow. At 5 MHz and 0.5 m/s, $\Delta f\approx3.2$ kHz, conveniently in the audible range. Ultrasound is real-time, portable, cheap and free of ionising radiation, which makes it the standard for pregnancy, heart (echocardiography) and bedside assessment, but image quality depends on the operator's skill and the patient's body.</p>

<h3>6. Nuclear medicine: imaging function</h3>
<p>The methods above show structure. <b>Nuclear medicine</b> shows function by injecting a <b>radiotracer</b>, a molecule labelled with a radioactive atom that collects where a process is active. In <b>PET</b> (positron emission tomography), the most common tracer is FDG, a glucose analogue labelled with fluorine-18 (half-life 110 minutes). Cells take it up like glucose but cannot break it down fully, so it accumulates in tissues that use a lot of glucose, including many cancers, the brain and inflamed tissue. Each emitted positron meets an electron within a millimetre or so and the two annihilate, producing two 511 keV photons flying in opposite directions. Detectors around the patient record pairs arriving at the same instant; each pair defines a line on which the decay happened, and many lines are reconstructed into an image, much as in CT. <b>SPECT</b> uses tracers that emit single photons, for bone scans and heart muscle blood flow. PET and SPECT are usually combined with CT or MRI to put function on anatomy.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: attenuation through a body</b>
<p>With $\mu=0.2$ per cm, what fraction of X-rays passes through 10 cm and 30 cm of soft tissue?</p>
<p>$e^{-2}\approx13.5\%$ and $e^{-6}\approx0.25\%$. Thicker patients need much more X-ray output for the same image quality, so they receive higher doses.</p></div>
<div class="ex"><b>Example 2: Hounsfield units</b>
<p>A tissue has $\mu$ 5% higher than water. What is its HU value? What is a tissue with $\mu$ 10% lower than water?</p>
<p>$1000\times0.05=+50$ HU, typical of fresh blood or soft tissue. $1000\times(-0.10)=-100$ HU, typical of fat.</p></div>
<div class="ex"><b>Example 3: why ultrasound needs gel</b>
<p>Take $Z\approx1.63\times10^6$ for soft tissue and $Z\approx400$ (same units) for air. What fraction is reflected at a skin–air boundary?</p>
<p>$R=\left(\frac{1.63\times10^6-400}{1.63\times10^6+400}\right)^2\approx(0.9995)^2\approx0.999$. About 99.9% bounces back, so almost no sound would enter the body through a layer of air. Gel, with an impedance close to tissue, removes the air.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Thinking all scans involve radiation.</b> MRI and ultrasound are non-ionising; X-ray, CT and nuclear medicine are ionising.</li>
<li><b>Expecting one modality to see everything.</b> Each measures one physical property; choose by the clinical question.</li>
<li><b>Treating CT doses as negligible in children.</b> Risk per dose is higher and repeated scans add up.</li>
<li><b>Calling MRI signal "magnetic resonance of the body".</b> It comes from hydrogen nuclei, mostly in water and fat; bone and air give almost no signal.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does bone look white on an X-ray while ligaments are invisible?</li>
<li>What do Hounsfield units measure, and why is windowing needed?</li>
<li>What makes fat bright on T1 images and fluid bright on T2 images?</li>
<li>Why can ultrasound not image through the lungs?</li>
<li>How does PET locate where a radioactive decay happened?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>What is the Larmor frequency of protons at 3 T?</p><details><summary>Show solution</summary><p>$42.58\times3\approx127.7$ MHz.</p></details></div>
<div class="prob"><p>An ultrasound echo returns after 65 µs. How deep is the reflector?</p><details><summary>Show solution</summary><p>$1540\times65\times10^{-6}/2\approx0.050$ m, or 5.0 cm.</p></details></div>
<div class="prob"><p>Which modality for suspected bleeding in the brain in an emergency, and why?</p><details><summary>Show solution</summary><p>Non-contrast CT: fast, widely available, and fresh blood is denser than brain, so it appears bright.</p></details></div>
<div class="prob"><p>A tissue has $\mu$ 30% higher than water. What is its HU value?</p><details><summary>Show solution</summary><p>$+300$ HU, in the range of dense or calcified tissue.</p></details></div>
<div class="prob"><p>A patient has three abdominal CT scans of 10 mSv each. Using 5% per sievert, estimate the added lifetime fatal cancer risk.</p><details><summary>Show solution</summary><p>$0.03\ \text{Sv}\times0.05=0.0015$, about 1 in 670.</p></details></div>
<div class="prob"><p>Blood flows at 0.4 m/s directly toward a 4 MHz probe. What is the Doppler shift?</p><details><summary>Show solution</summary><p>$2\times4\times10^6\times0.4/1540\approx2{,}080$ Hz.</p></details></div>
<div class="prob"><p>Why does MRI detect a stroke earlier than CT?</p><details><summary>Show solution</summary><p>Diffusion-weighted MRI detects the restricted water movement in cells that swell within minutes of losing blood supply. CT changes depend on later shifts in tissue density, which may take hours to appear.</p></details></div>
<div class="prob"><p>What is the ultrasound wavelength in soft tissue at 10 MHz, and why choose this frequency for a tendon but not for a liver?</p><details><summary>Show solution</summary><p>$1540/10^7=0.15$ mm, giving fine detail. Attenuation rises with frequency, so 10 MHz does not penetrate deep enough for the liver; lower frequencies reach deeper with coarser detail.</p></details></div>
</div>
''', ['d2-17', 'd2-23', 'd2-9', 'd1-37'])
