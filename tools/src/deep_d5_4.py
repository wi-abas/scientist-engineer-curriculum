L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-4', 'Core', r'''
<p>Two people die of heart attacks. One dies within an hour of the first chest pain; the other dies three days later. At autopsy, the second heart shows an obvious soft, yellow, dead area in its wall. The first heart, under the naked eye and even under the microscope, looks almost normal, although the person certainly died of a blocked coronary artery. Why does dead tissue not look dead at first? Because the visible signs of cell death are not the death itself but what happens afterwards: proteins coagulate, enzymes digest the cell, white blood cells arrive and clear it away, and each step takes hours to days. Knowing that timeline lets a pathologist estimate when an injury happened. <b>Pathology</b> is the study of disease: its causes, the mechanisms that produce damage, and the structural and functional changes that result. A handful of general processes (cell injury and death, inflammation, repair, disorders of blood flow, and abnormal growth) explain most of what goes wrong in any organ.</p>

<h2>Core ideas</h2>

<h3>1. The pathology chain</h3>
<p>Pathologists analyse every disease the same way, as a chain from cause to clinical picture, shown below: <b>aetiology</b> (the cause) → <b>pathogenesis</b> (the mechanism by which damage develops) → <b>morphological changes</b> (what can be seen, with eye or microscope) → <b>functional consequences</b> → <b>clinical features</b> (symptoms, signs and test results). For a heart attack: plaque rupture → clot blocks the artery → heart muscle starved of oxygen → muscle cells die → the dead area cannot contract, leaks troponin and becomes electrically unstable → chest pain, ECG changes, risk of dangerous rhythms and heart failure.</p>

<h3>2. Cell adaptation, injury and death</h3>
<p>Cells under stress first <b>adapt</b>. <b>Hypertrophy</b> is enlargement of cells (heart muscle thickening in an athlete or in long-standing high blood pressure). <b>Hyperplasia</b> is an increase in cell number. <b>Atrophy</b> is shrinkage (an unused muscle). <b>Metaplasia</b> is replacement of one mature cell type by another better able to withstand the stress: in smokers, the delicate ciliated lining of the airways is replaced by tougher squamous epithelium, and in chronic acid reflux the lining of the lower oesophagus becomes gut-like (Barrett's oesophagus). Metaplasia protects but loses function, and it can progress toward cancer.</p>
<p>When stress exceeds the ability to adapt, cells are <b>injured</b>. The commonest cause is lack of oxygen (<b>hypoxia</b>), usually from reduced blood flow (<b>ischaemia</b>). Its mechanism shows why injury is first reversible, then not. Without oxygen, mitochondria stop making ATP. The sodium–potassium pump, which uses ATP, slows; sodium leaks in and water follows by osmosis, so the cell and its organelles <b>swell</b>. The cell switches to anaerobic glycolysis, producing lactic acid, which lowers pH. Ribosomes detach and protein synthesis falls. All of this reverses if oxygen returns quickly. If it does not, membranes are damaged, calcium floods in and activates enzymes that digest membranes, proteins and DNA, and mitochondria are wrecked: the cell has passed the point of no return. The time to that point depends on the cell's energy needs: about 3 to 5 minutes for brain neurons, 20 to 30 minutes for heart muscle, hours for skin or connective tissue.</p>
<p>Cells die in two main ways. <b>Necrosis</b> is uncontrolled death after severe injury: membranes burst, contents leak and provoke inflammation. Its appearance depends on the tissue. <b>Coagulative necrosis</b>, typical of infarcts in heart and kidney, preserves the ghost outlines of cells for days because proteins are denatured, like cooking an egg white. <b>Liquefactive necrosis</b>, in the brain and in abscesses, turns tissue to liquid because digestive enzymes dominate. <b>Caseous necrosis</b>, cheese-like, is typical of tuberculosis. <b>Apoptosis</b> is programmed, tidy suicide: the cell shrinks, its DNA is cut into fragments and it is packaged into pieces that neighbours engulf, without inflammation. Other causes include toxins, infections, immune reactions, genetic defects and physical agents.</p>

<h3>3. Inflammation and repair</h3>
<p><b>Acute inflammation</b> is the rapid response to injury or infection, and its signs follow from its mechanism. Mediators such as histamine and prostaglandins widen small blood vessels (redness and heat) and make them leaky, so protein-rich fluid escapes into tissue (swelling); stretched tissue and mediators stimulate nerves (pain). Neutrophils stick to the vessel lining, squeeze through and travel toward the injury, where they engulf and kill microbes. Outcomes are complete <b>resolution</b>, an <b>abscess</b> (a walled-off collection of pus), healing by scarring, or progression to chronic inflammation. Body-wide effects include fever, a raised white cell count and rising <b>CRP</b>, a liver protein made in response to inflammatory signals.</p>
<p><b>Chronic inflammation</b> lasts weeks to years, with lymphocytes and macrophages, ongoing tissue destruction and attempts at repair all happening at once. A special form is the <b>granuloma</b>, a compact cluster of activated macrophages walling off something the body cannot eliminate, seen in tuberculosis and sarcoidosis.</p>
<p><b>Repair</b> takes one of two routes. Where surviving cells can divide (liver, skin surface, gut lining), tissue can <b>regenerate</b>. Where they cannot (heart muscle, neurons) or the scaffold is destroyed, the gap fills with <b>granulation tissue</b> (new capillaries and fibroblasts) that matures into a collagen <b>scar</b>. Scarring restores integrity but not function, and excessive scarring (<b>fibrosis</b>) destroys organs: cirrhosis of the liver, pulmonary fibrosis, scarred kidneys.</p>

<h3>4. Disorders of blood flow</h3>
<p><b>Oedema</b> is excess fluid in tissues. Fluid movement across capillary walls is set by <b>Starling forces</b>: capillary blood pressure pushes fluid out, while the osmotic pull of plasma proteins (mostly albumin) draws it back. Oedema results when either balance shifts: raised venous pressure in heart failure pushes more fluid out; low albumin in liver disease or malnutrition weakens the pull back; inflammation makes walls leaky; blocked lymphatics fail to return the excess.</p>
<p><b>Thrombosis</b> is a clot forming inside a vessel in a living person. Rudolf Virchow identified three contributing factors, <b>Virchow's triad</b>: damage to the vessel lining, abnormal flow (stasis or turbulence) and increased clotting tendency (hypercoagulability). An <b>embolus</b> is something carried in the blood that lodges downstream: most often a fragment of clot from a leg vein that travels through the heart to the lungs (pulmonary embolism). <b>Infarction</b> is death of tissue from a blocked blood supply, as in heart attacks and most strokes. <b>Shock</b> is inadequate blood flow to tissues throughout the body, classified by cause: <b>hypovolaemic</b> (blood or fluid loss), <b>cardiogenic</b> (pump failure), <b>distributive</b> (vessels widen inappropriately, as in sepsis or anaphylaxis) and <b>obstructive</b> (flow blocked, as by a large pulmonary embolism). Atherosclerosis underlies most heart attacks and strokes, the leading causes of death worldwide. Abnormal growth (neoplasia), genetic disease and immune disease are covered in the oncology, medical genetics and immunopathology lessons.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: dating a heart attack</b>
<p>Under the microscope, a region of heart muscle shows dead fibres with lost nuclei and many neutrophils, but no new capillaries or collagen. Roughly how old is the infarct?</p>
<p>Coagulative changes become visible after about 4 to 12 hours, and neutrophils pour in over roughly 1 to 3 days; granulation tissue starts to form after about a week and a collagen scar over weeks. Dead fibres plus neutrophils without repair tissue suggest about 1 to 3 days.</p></div>
<div class="ex"><b>Example 2: Starling forces and oedema</b>
<p>At the venous end of a capillary, blood pressure is 15 mmHg and the osmotic pull of plasma proteins is 25 mmHg (ignore tissue pressures). Which way does fluid move? What if liver disease lowers albumin so the pull falls to 12 mmHg?</p>
<p>Normally the net force is $15-25=-10$ mmHg: fluid moves back into the capillary. With the pull at 12 mmHg the net force is $+3$ mmHg: fluid now leaks out along the whole capillary, and if lymphatics cannot keep up, oedema develops.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Expecting dead tissue to look dead immediately.</b> Visible changes take hours; very early infarcts can look normal.</li>
<li><b>Thinking inflammation is the same as infection.</b> Burns, infarcts, immune reactions and foreign bodies all cause inflammation.</li>
<li><b>Treating metaplasia as harmless.</b> It is an adaptation, but it can progress to dysplasia and cancer.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Trace the steps from loss of oxygen to irreversible cell injury.</li>
<li>Why do neurons die faster without oxygen than fibroblasts?</li>
<li>How do the four classic signs of acute inflammation follow from its mechanism?</li>
<li>Name the three factors of Virchow's triad.</li>
<li>Name the four types of shock with an example of each.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A long-term smoker's bronchial biopsy shows squamous epithelium. Name the change and its significance.</p><details><summary>Show solution</summary><p>Squamous metaplasia: an adaptation that loses mucus-clearing cilia and can progress to dysplasia and carcinoma.</p></details></div>
<div class="prob"><p>Why does a deep vein thrombosis after long immobility fit Virchow's triad?</p><details><summary>Show solution</summary><p>Stasis of flow (immobility), possibly vessel damage (for example after surgery) and hypercoagulability (for example pregnancy, cancer or oestrogen-containing contraceptives).</p></details></div>
<div class="prob"><p>Which type of necrosis is typical of tuberculosis?</p><details><summary>Show solution</summary><p>Caseous necrosis within granulomas.</p></details></div>
<div class="prob"><p>Why does a brain infarct liquefy while a kidney infarct keeps its outline?</p><details><summary>Show solution</summary><p>Brain tissue is rich in lipids and has little supporting connective tissue, and digestive enzymes dominate (liquefactive necrosis). In the kidney, proteins coagulate and preserve cell outlines for days (coagulative necrosis).</p></details></div>
<div class="prob"><p>A patient with severe heart failure develops swollen ankles. Explain using Starling forces.</p><details><summary>Show solution</summary><p>The failing heart raises venous pressure, which raises capillary pressure, so more fluid is pushed out than the plasma proteins draw back; gravity makes it collect in the ankles.</p></details></div>
<div class="prob"><p>A patient in anaphylaxis has low blood pressure and warm, flushed skin. Which type of shock, and why is the skin warm?</p><details><summary>Show solution</summary><p>Distributive shock: mediators widen blood vessels throughout the body, so blood pools in dilated vessels (including in the skin, making it warm) and pressure falls.</p></details></div>
</div>
''', ['d4-21', 'd4-27'])
