L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-19', 'Core', r'''
<p>In a classic experiment, radiologists were shown chest CT scans and asked to look for lung nodules. A picture of a gorilla, 48 times larger than a typical nodule, had been inserted into one of the images. Most of the radiologists never saw it, and eye-tracking showed that many had looked straight at it. They were not careless; they were experts whose attention was tuned to a specific task. This failure, and a related one called satisfaction of search, where a reader stops looking after finding one abnormality, is why radiology relies on systematic checklists rather than on noticing things. <b>Radiology</b> is the medical specialty that chooses, performs and interprets imaging. This lesson covers the practical fundamentals: choosing the right test, reading images systematically, protecting patients from radiation and contrast, and how radiology workflows and AI tools operate. (The previous lesson covers the physics of each method.)</p>

<h2>Core ideas</h2>

<h3>1. Choosing the test: match physics to question</h3>
<p>Every choice balances the clinical question, what each method can show, radiation dose, contrast risks, availability, cost and the patient's situation (pregnancy, kidney function, metal implants, ability to keep still). The reasoning always comes back to what the machine measures, since each tissue has a characteristic appearance, as the CT density scale below shows.</p>
<ul>
<li>Suspected kidney stone: low-dose CT, because stones are dense and show up strongly against soft tissue.</li>
<li>Suspected gallstones: ultrasound, because stones reflect sound strongly and sit in fluid-filled bile, and the gallbladder is close to the skin.</li>
<li>Suspected acute stroke: CT first, to distinguish bleeding from a blockage, then CT angiography to find the blocked vessel.</li>
<li>Suspected spinal cord compression: MRI, the only method that shows the cord and nerve roots clearly.</li>
<li>Suspected pulmonary embolism: CT pulmonary angiography, which fills the lung arteries with iodine so a clot appears as a filling defect.</li>
</ul>
<p>Professional bodies publish <b>appropriateness criteria</b> (such as those of the American College of Radiology, or ESR iGuide in Europe) that codify these choices, because unnecessary imaging exposes patients to radiation and finds irrelevant abnormalities.</p>

<h3>2. Reading systematically</h3>
<p>Because expert attention is narrow, radiologists follow a fixed sequence. First confirm the basics: the right patient, the date, and the projection or sequence, since a chest X-ray taken from front to back magnifies the heart compared with the standard back-to-front film. Then work through a checklist rather than reporting the first finding. For a chest X-ray, one common order is airway, breathing (lungs and the pleural space around them), cardiac (including the <b>cardiothoracic ratio</b>, the heart's width divided by the chest's, where above 0.5 on a standard film suggests enlargement), diaphragm, and then everything else: bones, soft tissues, and any lines and tubes. Specific <b>review areas</b> are checked deliberately because findings hide there: the lung apices, the area behind the heart, and below the diaphragm.</p>
<p>Finally, compare with previous imaging. Change over time is often the whole diagnosis: a nodule unchanged over five years is almost certainly benign, while the same nodule growing over six months is suspicious. Nothing in a single image conveys that.</p>

<h3>3. The vocabulary of appearances</h3>
<p>Each method has its own terms, and they describe the measured property, not the tissue. On radiographs, white areas are <b>opacities</b> (more X-rays absorbed) and dark areas are <b>lucencies</b>. On CT, structures are <b>hyperdense</b> or <b>hypodense</b> relative to surroundings. On MRI the terms are <b>hyperintense</b> and <b>hypointense</b>, and they must be stated per sequence, because the same tissue is bright on one and dark on another: fluid is dark on T1 and bright on T2. On ultrasound, tissues are <b>hyperechoic</b> or <b>hypoechoic</b>, fluid is <b>anechoic</b> (black, since it has no internal boundaries to reflect sound), and a stone casts an <b>acoustic shadow</b> behind it because it reflects and absorbs nearly all the sound.</p>

<h3>4. Protecting patients: radiation and contrast</h3>
<p>The governing principle is <b>ALARA</b>, as low as reasonably achievable, implemented in three steps: <b>justify</b> each examination (will the result change management?), <b>optimise</b> the protocol (dose varies severalfold between scanners and settings for the same diagnostic question), and prefer non-ionising methods where they answer the question equally well. This matters most in children, whose dividing cells are more radiosensitive and who have more years ahead in which a cancer could develop, and in pregnancy. <b>Effective dose</b> in millisieverts (mSv) allows comparison between different examinations, against a natural background of about 2 to 3 mSv a year.</p>
<p>Contrast agents carry their own small risks. Iodinated contrast for CT can cause allergy-like reactions, usually mild, and may affect kidney function in patients who already have significant kidney disease. Gadolinium for MRI is generally safe, but older linear agents caused a rare, serious scarring condition in people with severe kidney failure, so kidney function is checked before use.</p>

<h3>5. Workflow, reporting and AI</h3>
<p>Images are stored in the <b>DICOM</b> format in a <b>PACS</b> (picture archiving and communication system), while requests and reports flow through the radiology information system and the electronic health record. A report has two parts that serve different purposes: the <b>findings</b>, a factual description, and the <b>impression</b>, which answers the clinical question and says what should happen next. Incidental findings, abnormalities unrelated to the question, are common and are managed with published follow-up guidelines so that patients are neither over-investigated nor lost.</p>
<p>AI tools now assist with <b>triage</b> (flagging likely bleeds or collapsed lungs so they are read first), <b>detection</b> (lung nodules, fractures, mammography), segmentation and measurement. Their weakness is the mirror image of the radiologist's: they are validated for a specific task on specific populations and scanners, and performance can drop on data unlike their training, so they are deployed as aids with human review rather than as replacements.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: choosing a first test in pregnancy</b>
<p>A pregnant woman has right lower abdominal pain suggesting appendicitis. Which test first, and why not CT?</p>
<p>Ultrasound first: no ionising radiation, immediate, and often diagnostic. If it is inconclusive, MRI next, also without ionising radiation. CT would deliver fetal radiation exposure and is reserved for when the alternatives have failed and the diagnosis is urgent.</p></div>
<div class="ex"><b>Example 2: interpreting the cardiothoracic ratio</b>
<p>On a standard back-to-front chest X-ray, the heart measures 16 cm across and the chest 30 cm. What do you conclude, and what caveat applies?</p>
<p>$16/30=0.53$, above 0.5, suggesting an enlarged heart. The caveat is projection: on a front-to-back film, as taken for patients who cannot stand, the heart is further from the detector and so is magnified, and the ratio cannot be interpreted the same way.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Stopping at the first abnormality.</b> Satisfaction of search causes missed second findings; follow the checklist to the end.</li>
<li><b>Reading a film without checking the projection and date.</b> Both change interpretation.</li>
<li><b>Describing MRI signal without naming the sequence.</b> "Bright" means nothing on its own.</li>
<li><b>Ordering imaging that cannot change management.</b> Unjustified scans add dose and incidental findings.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why do radiologists use checklists rather than relying on noticing abnormalities?</li>
<li>Why is ultrasound the right first test for gallstones but useless for the spinal cord?</li>
<li>What are the three steps of ALARA in practice?</li>
<li>Why does a report separate findings from impression?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>On a standard chest X-ray, the heart is 16 cm wide and the chest 30 cm. Interpretation?</p><details><summary>Show solution</summary><p>Ratio 0.53, above 0.5: suggests cardiomegaly (on a front-to-back film this cannot be assessed the same way).</p></details></div>
<div class="prob"><p>A pregnant woman has suspected appendicitis. What is the first imaging test?</p><details><summary>Show solution</summary><p>Ultrasound, then MRI if inconclusive, both avoiding ionising radiation.</p></details></div>
<div class="prob"><p>Why compare with prior images?</p><details><summary>Show solution</summary><p>Stability over years suggests a benign finding, while a new or growing one needs action. A single image cannot show change.</p></details></div>
<div class="prob"><p>Why does a kidney stone show well on CT but a torn knee ligament not?</p><details><summary>Show solution</summary><p>CT measures X-ray absorption, which depends on density and atomic number. A calcium-rich stone absorbs far more than surrounding tissue, while a ligament absorbs almost the same as nearby muscle and fat, so there is no contrast. MRI, which distinguishes tissues by their water and fat behaviour, is used instead.</p></details></div>
<div class="prob"><p>An ultrasound shows a round, completely black (anechoic) structure with a bright back wall. What is it likely to be?</p><details><summary>Show solution</summary><p>A simple fluid-filled cyst: fluid has no internal boundaries to reflect sound, so it is black, and because little sound is lost passing through, structures behind it appear brighter.</p></details></div>
<div class="prob"><p>A CT protocol can be run at 8 mSv or, with adjusted settings, at 3 mSv with slightly noisier images that still answer the question. Which should be used and why?</p><details><summary>Show solution</summary><p>The 3 mSv protocol, by the ALARA principle: image quality only needs to be good enough to answer the clinical question, and the lower dose reduces the small cancer risk, which matters most in young patients and repeated scans.</p></details></div>
</div>
''', ['d5-18'])
