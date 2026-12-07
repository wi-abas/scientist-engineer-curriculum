L = []
def add(id, tier, h, pre=None): L.append(dict(id=id, tier=tier, html=h, pre=pre or []))

add('d4-28', 'Foundation', r'''
<p>Anatomy is the structure of the body: what's where and how it's built. It's the map for physiology, medicine, medical imaging and biomedical engineering (designing implants, prosthetics or surgical robots requires knowing the terrain).</p>
<h2>Core ideas</h2>
<h3>Language of anatomy</h3>
<p>Anatomical position: standing, facing forward, palms forward. Directions: superior/inferior, anterior (ventral)/posterior (dorsal), medial/lateral, proximal/distal (limbs), superficial/deep. Planes: sagittal (left–right), coronal/frontal (front–back), transverse/axial (top–bottom), the same planes used in CT and MRI.</p>
<h3>Levels and tissues</h3>
<p>Four tissue types: <b>epithelial</b> (linings, glands), <b>connective</b> (bone, cartilage, blood, fat, tendons), <b>muscle</b> (skeletal, cardiac, smooth), <b>nervous</b> (neurons, glia). Organs combine tissues.</p>
<h3>Organ systems (overview)</h3>
<table><tr><th>System</th><th>Key structures</th><th>Main role</th></tr>
<tr><td>Integumentary</td><td>skin, hair, nails</td><td>barrier, temperature</td></tr>
<tr><td>Skeletal</td><td>206 bones, joints, cartilage</td><td>support, protection, blood formation, minerals</td></tr>
<tr><td>Muscular</td><td>~600 skeletal muscles</td><td>movement, posture, heat</td></tr>
<tr><td>Nervous</td><td>brain, spinal cord, nerves</td><td>control, sensation</td></tr>
<tr><td>Endocrine</td><td>pituitary, thyroid, adrenals, pancreas, gonads</td><td>hormonal control</td></tr>
<tr><td>Cardiovascular</td><td>heart, arteries, veins, capillaries</td><td>transport</td></tr>
<tr><td>Lymphatic/immune</td><td>lymph nodes, spleen, thymus</td><td>fluid return, defence</td></tr>
<tr><td>Respiratory</td><td>airways, lungs, diaphragm</td><td>gas exchange</td></tr>
<tr><td>Digestive</td><td>GI tract, liver, pancreas</td><td>digestion, absorption</td></tr>
<tr><td>Urinary</td><td>kidneys, ureters, bladder</td><td>filtration, fluid/electrolyte balance</td></tr>
<tr><td>Reproductive</td><td>gonads, tracts</td><td>reproduction</td></tr></table>
<h3>Key anatomy to know</h3>
<ul><li><b>Heart:</b> four chambers; right side pumps to lungs, left to body; valves (tricuspid, pulmonary, mitral, aortic) keep flow one way; coronary arteries supply the heart muscle.</li>
<li><b>Brain:</b> cerebrum (lobes: frontal, parietal, temporal, occipital), cerebellum (coordination), brainstem (vital functions); protected by skull, meninges and cerebrospinal fluid.</li>
<li><b>Lungs:</b> trachea → bronchi → bronchioles → ~300–500 million alveoli (~70 m² surface).</li>
<li><b>Kidneys:</b> ~1 million nephrons each.</li>
<li><b>Musculoskeletal mechanics:</b> muscles pull on bones across joints as levers; tendons attach muscle to bone, ligaments bone to bone.</li></ul>
<h3>How to learn it</h3>
<p>Learn by systems and regions, use 3D atlases and cross-sectional images (it prepares you to read CT and MRI), relate structure to function, and draw.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Is the wrist proximal or distal to the elbow?</p><details><summary>Show solution</summary><p>Distal.</p></details></div>
<div class="prob"><p>Trace a red blood cell from the right atrium to the aorta.</p><details><summary>Show solution</summary><p>Right atrium → tricuspid valve → right ventricle → pulmonary valve → pulmonary artery → lungs → pulmonary veins → left atrium → mitral valve → left ventricle → aortic valve → aorta.</p></details></div>
<div class="prob"><p>An axial MRI slice shows both eyes and the brainstem. Which plane is it?</p><details><summary>Show solution</summary><p>Transverse (axial), perpendicular to the body's long axis.</p></details></div>
</div>
''', ['d4-3'])

add('d4-30', 'Core', r'''
<p>The endocrine system controls the body through hormones: chemical messengers released into blood that act on distant targets. Hormones regulate metabolism, growth, stress, reproduction and fluid balance; their disorders (diabetes, thyroid disease) are among the most common in medicine.</p>
<h2>Core ideas</h2>
<h3>Hormone types</h3>
<ul><li><b>Peptides/proteins</b> (insulin, glucagon, growth hormone, ADH): water-soluble, act on surface receptors, fast, short half-lives.</li>
<li><b>Steroids</b> (cortisol, aldosterone, oestrogen, testosterone): from cholesterol, lipid-soluble, carried by proteins in blood, act on intracellular receptors that change transcription; slower, longer-lasting.</li>
<li><b>Amines</b> (adrenaline from tyrosine; thyroid hormones T₃/T₄, which act like steroids).</li></ul>
<h3>The hypothalamic–pituitary axes</h3>
<p>The hypothalamus releases hormones that control the anterior pituitary, which controls peripheral glands. Classic three-tier negative feedback:</p>
<table><tr><th>Hypothalamus</th><th>Pituitary</th><th>Gland → hormone</th></tr>
<tr><td>CRH</td><td>ACTH</td><td>adrenal cortex → cortisol</td></tr>
<tr><td>TRH</td><td>TSH</td><td>thyroid → T₄, T₃</td></tr>
<tr><td>GnRH</td><td>LH, FSH</td><td>gonads → sex steroids</td></tr>
<tr><td>GHRH (+, and somatostatin −)</td><td>GH</td><td>liver → IGF-1</td></tr></table>
<p>The posterior pituitary releases ADH (water retention) and oxytocin. End hormones feed back to suppress the hypothalamus and pituitary. Diagnosing where the problem lies uses this logic: high TSH with low T₄ means the thyroid is failing (primary hypothyroidism).</p>
<h3>Glucose regulation</h3>
<p>Pancreatic β cells release <b>insulin</b> when glucose rises: promotes uptake (GLUT4 in muscle and fat), glycogen and fat storage. α cells release <b>glucagon</b> when glucose falls: glycogen breakdown and gluconeogenesis in the liver. Gut hormones (GLP-1, GIP) amplify insulin after meals ("incretin effect"). <b>Type 1 diabetes:</b> autoimmune destruction of β cells, needs insulin. <b>Type 2:</b> insulin resistance plus β-cell failure; treated with lifestyle, metformin, SGLT2 inhibitors, GLP-1 receptor agonists (also powerful for weight loss).</p>
<h3>Stress and other systems</h3>
<p>Cortisol raises glucose, suppresses inflammation (why synthetic glucocorticoids are anti-inflammatory drugs) and follows a daily rhythm. Adrenaline gives the fast fight-or-flight response. Aldosterone retains sodium; parathyroid hormone and vitamin D control calcium; leptin signals fat stores; melatonin tracks darkness.</p>
<h3>Measuring hormones</h3>
<p>Immunoassays and LC-MS/MS; timing matters because of pulses and daily rhythms; dynamic tests (glucose tolerance, dexamethasone suppression) probe feedback.</p>
<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A patient has high cortisol and low ACTH. Where is the problem likely?</p><details><summary>Show solution</summary><p>The adrenal gland itself (e.g. an adrenal tumour) is overproducing cortisol, suppressing ACTH by feedback.</p></details></div>
<div class="prob"><p>Why must insulin be injected rather than swallowed (mostly)?</p><details><summary>Show solution</summary><p>It's a protein, digested by gut proteases and poorly absorbed.</p></details></div>
<div class="prob"><p>Long-term high-dose prednisone is stopped suddenly. Why is that dangerous?</p><details><summary>Show solution</summary><p>Prolonged feedback suppression shrinks the adrenal cortex's ability to make cortisol; abrupt withdrawal can cause adrenal crisis. Taper gradually.</p></details></div>
</div>
''', ['d4-19', 'd4-29'])
