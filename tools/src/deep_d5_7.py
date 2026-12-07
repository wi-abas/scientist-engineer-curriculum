L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-7', 'Advanced', r'''
<p>A child is stung by a bee and gets nothing worse than a painful swollen bump. A year later another sting, from the same kind of bee with the same venom, makes their throat swell and blood pressure crash within minutes. The venom did not change, so the danger must come from the child. The first sting taught the immune system to make a particular kind of antibody against venom proteins, and the second sting set off that antibody's alarm system throughout the body at once. A defence that normally protects us became the threat. <b>Immunopathology</b> studies diseases caused by the immune system itself: when it overreacts to harmless things (allergy and other <b>hypersensitivities</b>), attacks the body's own tissues (<b>autoimmunity</b>), fails (<b>immunodeficiency</b>), or attacks a transplanted organ. These conditions are common, and many of today's best-selling drugs are designed to calm the immune system in precise ways.</p>

<h2>Core ideas</h2>

<h3>1. Four ways the immune system causes harm</h3>
<p>In 1963 Philip Gell and Robin Coombs sorted immune-mediated damage into four types, according to which part of the immune system does the harm. The classification is still used because the mechanism predicts the timing, the tests and the treatment.</p>
<table><tr><th>Type</th><th>What does the damage</th><th>Timing</th><th>Examples</th></tr>
<tr><td>I (immediate)</td><td>IgE on mast cells releases histamine and other mediators</td><td>minutes</td><td>hay fever, asthma, food allergy, anaphylaxis</td></tr>
<tr><td>II (antibody against cells)</td><td>IgG or IgM bound to cells or receptors</td><td>hours to days</td><td>transfusion reactions, autoimmune haemolytic anaemia, Graves' disease, myasthenia gravis</td></tr>
<tr><td>III (immune complexes)</td><td>antigen–antibody clumps lodged in vessels and kidneys</td><td>days to weeks</td><td>lupus kidney disease, post-streptococcal kidney inflammation, serum sickness</td></tr>
<tr><td>IV (delayed, T cell)</td><td>T cells and the macrophages they recruit</td><td>24 to 72 hours</td><td>contact dermatitis, tuberculin skin test, type 1 diabetes, multiple sclerosis</td></tr></table>

<h3>2. Type I: how allergy is primed and triggered</h3>
<p>Allergy needs two encounters. At the first, for reasons involving genes and environment, helper T cells push B cells to make <b>IgE</b> against a harmless protein (an <b>allergen</b>) such as pollen, peanut or venom. IgE binds very tightly to receptors on <b>mast cells</b>, immune cells packed with granules of histamine that sit in skin, airways and gut, and on basophils in blood. The person now has millions of mast cells "armed" with allergen-specific IgE, but no symptoms: this is <b>sensitisation</b>.</p>
<p>At the next encounter, an allergen molecule with several binding sites bridges two neighbouring IgE molecules on a mast cell. That cross-linking pulls their receptors together and triggers the cell to release its granules within seconds. A single antibody binding is not enough; cross-linking is the trigger. <b>Histamine</b> and other released molecules widen and leak small blood vessels (swelling, redness, hives), tighten airway muscle (wheeze), and stimulate nerves (itch, sneezing). Over the next hours, newly made inflammatory molecules sustain the reaction.</p>
<p>In <b>anaphylaxis</b> the allergen reaches the blood and triggers mast cells everywhere. Widespread vessel widening and leakage drop blood pressure, and swelling and airway constriction can block breathing. It is an emergency, and <b>adrenaline</b> (epinephrine), injected into muscle, is the first treatment because its mechanisms oppose each problem: it constricts blood vessels (raising pressure and reducing swelling), relaxes airway muscle, and reduces further release from mast cells. Antihistamines only block one mediator and act too slowly to rely on. <b>Allergen immunotherapy</b>, giving gradually increasing amounts of allergen under specialist supervision, shifts the response toward tolerance and toward IgG antibodies that intercept allergen before it reaches IgE.</p>

<h3>3. Types II and III: antibodies in the wrong place</h3>
<p>In <b>type II</b>, IgG or IgM antibodies bind antigens on the surface of cells. The bound antibodies can activate complement, which punches holes in the cell; flag the cell for phagocytes; or simply act on a receptor. A mismatched blood transfusion is the classic case: the recipient's anti-A or anti-B antibodies coat the transfused red cells, which are destroyed within minutes. In <b>haemolytic disease of the newborn</b>, an RhD-negative mother sensitised by an earlier RhD-positive baby makes IgG anti-D, which crosses the placenta and destroys the next RhD-positive baby's red cells; giving the mother anti-D antibody around delivery removes fetal cells before she can become sensitised, which has made the condition rare. Some type II antibodies do not destroy cells but change their signalling: in <b>Graves' disease</b>, antibodies switch on the thyroid's TSH receptor, causing overactivity; in <b>myasthenia gravis</b>, antibodies block and remove acetylcholine receptors at the junction between nerve and muscle, so muscles weaken with repeated use.</p>
<p>In <b>type III</b>, the antigen is soluble, for example a foreign protein or the body's own DNA. Antibodies bind it in the blood to form <b>immune complexes</b>. Large complexes are cleared efficiently, but small ones formed when antigen is in slight excess circulate and lodge in filters with high flow and pressure: kidney glomeruli, joints, small vessels of the skin. There they activate complement and attract neutrophils, which damage the tissue. In <b>serum sickness</b>, a reaction to a foreign protein such as an antibody drug made in animals, the symptoms (fever, rash, joint pain, kidney inflammation) appear about one to two weeks after exposure, exactly when the new antibodies first meet the remaining antigen. In <b>lupus</b>, complexes of antibodies and the body's own DNA cause kidney inflammation.</p>

<h3>4. Type IV: why delayed reactions are delayed</h3>
<p>Type IV reactions involve no antibody. Memory T cells recognise the antigen, release cytokines, and recruit and activate macrophages. Because the few specific T cells must be found, activated and multiplied, and must then recruit other cells into the tissue, the reaction peaks one to three days later. The <b>tuberculin skin test</b> uses this: proteins from the tuberculosis bacterium are injected into the skin, and a firm swelling 48 to 72 hours later shows that the person has T-cell memory of the bacterium. In <b>contact dermatitis</b>, small chemicals such as nickel ions or a compound in poison ivy bind to skin proteins, creating new shapes that T cells attack. Many autoimmune diseases, including type 1 diabetes and multiple sclerosis, are driven largely by T cells.</p>

<h3>5. Autoimmunity: when tolerance breaks</h3>
<p>The immune system normally removes or restrains self-reactive cells (<b>tolerance</b>). Autoimmune disease needs both susceptibility and a trigger. Susceptibility comes partly from <b>HLA</b> genes, which shape which self-peptides are shown to T cells: HLA-B27 is strongly linked to ankylosing spondylitis, an inflammatory spine disease, and the HLA types DR3 and DR4 to type 1 diabetes. Triggers include infection, especially through <b>molecular mimicry</b>: in rheumatic fever, antibodies against a streptococcal protein cross-react with similar-shaped proteins in the heart, damaging its valves. Tissue damage can expose hidden self-antigens. Sex hormones play a part: most autoimmune diseases are more common in women, lupus about nine times more.</p>
<p>Autoimmune diseases may be <b>organ-specific</b> (type 1 diabetes, Hashimoto's thyroiditis) or <b>systemic</b> (lupus, rheumatoid arthritis). <b>Autoantibodies</b> help with diagnosis: antinuclear antibodies (ANA) in lupus, anti-CCP in rheumatoid arthritis, anti-TPO in thyroid autoimmunity. A genetic link does not make a gene a good test, though, as Example 1 shows.</p>

<h3>6. Immunodeficiency: the pattern of infections points to the gap</h3>
<p>Each arm of the immune system handles certain threats best, so the infections a patient keeps getting reveal which arm is weak.</p>
<ul>
<li><b>Antibody (B cell) defects</b>: repeated bacterial infections of ears, sinuses and lungs, especially with bacteria that have capsules (such as pneumococcus), which need antibody coating to be engulfed.</li>
<li><b>T-cell defects</b>: viruses, fungi and organisms that live inside cells. Combined T- and B-cell failure, <b>severe combined immunodeficiency</b> (SCID), causes life-threatening infections in infancy and is treated by stem-cell transplantation or gene therapy.</li>
<li><b>Neutrophil defects</b>: bacterial and fungal abscesses.</li>
<li><b>Late complement component defects</b>: repeated infection with <i>Neisseria</i> species, including meningococcus, which complement normally kills by punching holes in its membrane.</li>
</ul>
<p>Inherited (<b>primary</b>) immunodeficiencies are rare. <b>Secondary</b> ones are much more common: HIV, cancer chemotherapy, immunosuppressive drugs, malnutrition, old age, and removal of the spleen (which filters encapsulated bacteria from blood).</p>

<h3>7. Transplant rejection and immunosuppression</h3>
<p>A transplanted organ carries the donor's HLA molecules, and a surprisingly large fraction of the recipient's T cells, around 1 to 10%, react to foreign HLA, far more than for any single microbe. Rejection comes in three forms. <b>Hyperacute</b>, within minutes, when the recipient already has antibodies against the donor's antigens (from previous transfusions, pregnancies or transplants); it is prevented by testing recipient serum against donor cells beforehand (a <b>crossmatch</b>). <b>Acute</b>, over weeks to months, driven by T cells or new antibodies. <b>Chronic</b>, over years, a slow scarring and narrowing of the organ's vessels. Rejection is reduced by matching HLA and by drugs: <b>calcineurin inhibitors</b> such as tacrolimus block the signal that tells an activated T cell to make the growth factor IL-2; anti-proliferative drugs stop lymphocytes dividing; corticosteroids broadly suppress inflammation. After bone marrow transplantation the problem can run the other way: donor T cells attack the recipient's tissues, <b>graft-versus-host disease</b>.</p>
<p>The same targeted logic gives modern immune drugs: antibodies against the cytokines TNF, IL-6, IL-17, IL-23 or IL-4/13, depending on which signal drives a particular disease; rituximab, which removes B cells; and small-molecule JAK inhibitors, which block signalling inside cells for many cytokines. Every one of them trades disease control for some increase in infection risk.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a strong association is not a good test</b>
<p>About 90% of people with ankylosing spondylitis carry HLA-B27, compared with about 8% of the general population in Northern Europe. The disease affects about 0.3% of people. What fraction of HLA-B27 carriers have the disease?</p>
<p>By Bayes' rule, $P(\text{AS}\mid\text{B27})=\frac{P(\text{B27}\mid\text{AS})P(\text{AS})}{P(\text{B27})}=\frac{0.9\times0.003}{0.08}\approx0.034$. Only about 3% of carriers develop the disease. HLA-B27 helps when symptoms already suggest the disease; it is useless for screening healthy people.</p></div>
<div class="ex"><b>Example 2: classifying by timing and mechanism</b>
<p>A patient given an animal-derived antitoxin develops fever, a rash, painful joints and protein in the urine ten days later. Which type of hypersensitivity, and why the delay?</p>
<p>Type III, serum sickness. Antibodies against the foreign protein take about a week to appear; when they do, they meet the remaining antigen in the blood and form small complexes that lodge in skin vessels, joints and kidneys.</p></div>
<div class="ex"><b>Example 3: reading the infection pattern</b>
<p>A young adult has had meningococcal meningitis twice. Other infections have been normal. Which defect should be tested for?</p>
<p>Deficiency of the late complement components (C5 to C9), which form the membrane-attack complex that kills <i>Neisseria</i>. Recurrent <i>Neisseria</i> infection is the signature of this gap.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Expecting allergy on first exposure.</b> Type I reactions need prior sensitisation; a first encounter usually causes nothing.</li>
<li><b>Assuming "delayed" means milder.</b> Type IV reactions include severe drug rashes and autoimmune diseases.</li>
<li><b>Using a genetic association as a diagnostic test.</b> Strong associations still give low predictive value when the disease is rare.</li>
<li><b>Treating anaphylaxis with antihistamines alone.</b> Adrenaline counters the dangerous vessel and airway effects; antihistamines do not.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a type I reaction need two exposures, and what physically triggers mast-cell release?</li>
<li>Why do small immune complexes cause more trouble than large ones, and where do they lodge?</li>
<li>Why do type IV reactions take one to three days?</li>
<li>Explain molecular mimicry with an example.</li>
<li>Match each pattern of recurrent infection to the defective arm of immunity.</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>A rash appears 48 hours after starting to wear a new nickel watch strap. Which hypersensitivity type?</p><details><summary>Show solution</summary><p>Type IV (delayed, T-cell mediated contact dermatitis).</p></details></div>
<div class="prob"><p>In myasthenia gravis, antibodies block acetylcholine receptors. Which type is this, and why does weakness worsen with use?</p><details><summary>Show solution</summary><p>Type II (antibody against a cell-surface receptor). With fewer working receptors, the signal at the nerve–muscle junction has little margin; as transmitter release falls slightly with repeated firing, more junctions fail.</p></details></div>
<div class="prob"><p>A child has recurrent pneumococcal infections but handles viruses normally. Which arm is likely deficient?</p><details><summary>Show solution</summary><p>Antibody (B-cell) immunity, needed to coat encapsulated bacteria so phagocytes can engulf them.</p></details></div>
<div class="prob"><p>Why does an allergen need at least two IgE-binding sites to trigger a mast cell?</p><details><summary>Show solution</summary><p>Release is triggered by cross-linking: the allergen must bridge two IgE molecules and pull their receptors together. A molecule that binds only one IgE cannot do that.</p></details></div>
<div class="prob"><p>Why is anti-D given to RhD-negative mothers around the birth of an RhD-positive baby?</p><details><summary>Show solution</summary><p>It removes fetal RhD-positive red cells that entered the mother's blood before her immune system can make its own anti-D. This prevents sensitisation, so a later RhD-positive baby is not attacked by maternal IgG (type II).</p></details></div>
<div class="prob"><p>A patient taking a calcineurin inhibitor after a kidney transplant develops an unusual viral infection. Why?</p><details><summary>Show solution</summary><p>The drug blocks T-cell activation (IL-2 production), which prevents rejection but also weakens T-cell control of viruses.</p></details></div>
<div class="prob"><p>A marker is found in 80% of patients with a disease and 10% of healthy people; disease prevalence is 1%. What fraction of marker-positive people have the disease?</p><details><summary>Show solution</summary><p>$\frac{0.8\times0.01}{0.8\times0.01+0.1\times0.99}=\frac{0.008}{0.107}\approx7.5\%$.</p></details></div>
<div class="prob"><p>Why does rheumatic heart disease follow some streptococcal throat infections?</p><details><summary>Show solution</summary><p>Molecular mimicry: antibodies and T cells made against streptococcal proteins cross-react with similar-shaped proteins in heart tissue, causing inflammation and valve damage.</p></details></div>
</div>
''', ['d4-27', 'd5-4'])
