L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-6', 'Core', r'''
<p>A 62-year-old man visits his doctor because he has felt tired for months. A routine blood count shows his haemoglobin is low and, more tellingly, his red cells are unusually small. The doctor's next step is not a tonic but a camera examination of his bowel, which finds a slowly bleeding colon tumour. How can the size of red blood cells point to a tumour in the gut? The chain of reasoning runs like this: the tumour leaks a few millilitres of blood a day; each millilitre carries away iron; the body can absorb only a milligram or two of new iron a day from food; so iron stores slowly empty; and red cells made without enough iron come out small and pale. <b>Haematology</b> is the study of blood and the organs that make it: red cells, white cells, platelets and clotting, and their disorders, from anaemia to leukaemia. The <b>full blood count</b> is the most commonly ordered test in medicine, and reading it well means understanding how blood is made, used and destroyed.</p>

<h2>Core ideas</h2>

<h3>1. A factory that never stops</h3>
<p>All blood cells come from <b>haematopoietic stem cells</b> in the bone marrow, the soft tissue inside bones. These rare cells can both copy themselves and give rise to two families: the <b>myeloid</b> line (red cells, platelets, and the white cells called neutrophils, monocytes, eosinophils and basophils) and the <b>lymphoid</b> line (T cells, B cells and natural killer cells), a process called <b>haematopoiesis</b>.</p>
<p>The scale is enormous. An adult has about 5 litres of blood with about $5\times10^{12}$ red cells per litre, so about $2.5\times10^{13}$ red cells. Each lives about 120 days before being removed by the spleen and liver. To stay level, the marrow must make $2.5\times10^{13}/(120\times86{,}400\ \text{s})\approx2.4\times10^6$ red cells every second. Platelets live 7 to 10 days and neutrophils only hours in the blood, so their production is just as frantic.</p>
<p>Production is controlled by hormones called growth factors, through negative feedback. When oxygen delivery to the kidney falls, kidney cells release <b>erythropoietin</b> (EPO), which tells the marrow to make more red cells. The liver makes <b>thrombopoietin</b> for platelets, and <b>G-CSF</b> drives neutrophil production during infection. Kidney failure lowers EPO, which is why it causes anaemia.</p>
<p>New red cells, called <b>reticulocytes</b>, still contain some RNA and can be counted. They stay identifiable for about a day in the blood. If one cell in 120 is replaced each day, about 1% of red cells should be reticulocytes. A high count means the marrow is responding hard (after bleeding or when cells are being destroyed); a low count in an anaemic patient means the marrow is not keeping up.</p>

<h3>2. The full blood count</h3>
<ul>
<li><b>Haemoglobin</b> (Hb): the oxygen-carrying protein, about 130 to 170 grams per litre (g/L) in men and 120 to 150 g/L in women. Low haemoglobin is <b>anaemia</b>, which reduces oxygen delivery and causes tiredness and breathlessness.</li>
<li><b>Mean cell volume</b> (MCV): the average size of red cells, normally about 80 to 100 femtolitres (fL; one fL is $10^{-15}$ L). This sorts anaemias by cause.</li>
<li><b>White cell count</b> with a <b>differential</b> giving each type: neutrophils (rise in bacterial infection), lymphocytes (often rise in viral infection), eosinophils (allergy, parasites), monocytes and basophils.</li>
<li><b>Platelets</b>, about 150 to 400 × 10⁹ per litre, the cell fragments that plug leaks.</li>
</ul>
<p>The reticulocyte count and a <b>blood film</b>, a smear viewed under a microscope, add information that numbers miss: sickle-shaped cells, fragmented cells sheared in damaged vessels, or immature <b>blasts</b> that suggest leukaemia.</p>

<h3>3. Why cell size reveals the cause of anaemia</h3>
<p>Red cells are made by precursor cells in the marrow that divide several times while filling up with haemoglobin. Roughly, a precursor keeps dividing until its haemoglobin concentration reaches a threshold, then stops and loses its nucleus. Now consider what goes wrong.</p>
<p><b>Too little haemoglobin made</b>, as in iron deficiency (iron is the centre of each haem group) or <b>thalassaemia</b> (an inherited defect in making globin chains): the threshold is reached late, so the precursors go through extra divisions and the cells come out small (<b>microcytic</b>, low MCV) and pale.</p>
<p><b>DNA synthesis impaired</b>, as in deficiency of vitamin B₁₂ or folate (both needed to make DNA building blocks): the cytoplasm keeps growing and filling with haemoglobin while the nucleus lags, so fewer divisions happen and the cells come out large (<b>macrocytic</b>, high MCV). Alcohol, liver disease and some drugs also enlarge cells.</p>
<p><b>Production normal but cells lost</b>, as in acute bleeding or destruction of red cells (<b>haemolysis</b>): the cells are normal-sized (<b>normocytic</b>), and the reticulocyte count is high. Normocytic anaemia with a low reticulocyte count points instead to a marrow that is not being driven (kidney disease, chronic inflammation).</p>
<table><tr><th>Type</th><th>Mechanism</th><th>Common causes</th></tr>
<tr><td>Microcytic</td><td>too little haemoglobin made</td><td>iron deficiency (low ferritin), thalassaemia, chronic disease</td></tr>
<tr><td>Normocytic</td><td>cells lost or production not driven</td><td>acute bleeding, haemolysis, kidney disease, chronic disease</td></tr>
<tr><td>Macrocytic</td><td>DNA synthesis impaired</td><td>B₁₂ or folate deficiency, alcohol, liver disease, some drugs</td></tr></table>
<p><b>Ferritin</b>, the iron-storage protein measured in blood, reflects iron stores: low ferritin confirms iron deficiency. (It also rises in inflammation, which can mask deficiency.)</p>

<h3>4. The iron budget</h3>
<p>The body holds only about 3 to 4 g of iron, two-thirds of it in haemoglobin. It has no active way to excrete iron, so it recycles: macrophages break down old red cells and return about 20 to 25 mg of iron a day to the marrow. Only about 1 to 2 mg a day is absorbed from food, matching small daily losses. Each millilitre of blood contains about 0.5 mg of iron. So a slow bleed of 10 mL a day removes 5 mg of iron daily, several times more than can be absorbed, and stores drain over months without any visible blood loss. That is why unexplained iron-deficiency anaemia in a man or a woman after menopause is investigated for bleeding in the gut, including colon cancer, while in a younger woman menstrual loss is the commonest cause. Worldwide, iron deficiency is the most common nutritional disorder. Inherited haemoglobin disorders, the sickle-cell diseases and thalassaemias, are among the most common inherited diseases in the world.</p>

<h3>5. Stopping bleeding: platelets and the clotting cascade</h3>
<p>Stopping a leak happens in two stages. In <b>primary haemostasis</b>, platelets stick to exposed collagen in a damaged vessel wall, helped by a large bridging protein, <b>von Willebrand factor</b>, then activate and clump together, forming a soft plug within minutes. In <b>secondary haemostasis</b>, a sequence of clotting proteins (the <b>coagulation factors</b>, numbered with Roman numerals) activate each other in a chain. Each activated factor is an enzyme that activates many molecules of the next, so the signal is amplified at each step. The chain ends with <b>thrombin</b>, which cuts the soluble blood protein <b>fibrinogen</b> into <b>fibrin</b> strands that mesh through the platelet plug and harden it. Thrombin also activates more platelets and earlier factors, a positive feedback that makes clotting fast and decisive. Natural anticoagulant proteins and an enzyme that dissolves fibrin (plasmin) keep the clot confined and later remove it.</p>
<p>Lab tests probe parts of the chain. The <b>prothrombin time</b> (PT), reported as the <b>INR</b> (a ratio standardised so results from different labs agree; normal about 1), tests the "extrinsic" branch started by tissue damage; the <b>aPTT</b> tests the "intrinsic" branch. <b>D-dimer</b> is a fragment released when fibrin is broken down. Almost everyone with a significant clot in a vein has a raised D-dimer, but so do many people after surgery or with infection; so a normal D-dimer is good evidence against a clot, while a raised one proves little.</p>
<p>Disorders follow from the chain. <b>Haemophilia A</b> and <b>B</b> are inherited lack of factor VIII or IX, carried on the X chromosome, so they affect mainly males. <b>Von Willebrand disease</b>, the commonest inherited bleeding disorder, weakens platelet sticking. Low platelets (<b>thrombocytopenia</b>) cause easy bruising. In <b>disseminated intravascular coagulation</b> (DIC), severe illness such as sepsis triggers clotting throughout the circulation, using up platelets and factors so that the patient both clots and bleeds. In the other direction, inherited variants such as factor V Leiden make clotting more likely.</p>

<h3>6. How anticoagulants work</h3>
<p>Each drug class blocks a specific point in the process. <b>Warfarin</b> blocks recycling of vitamin K, which the liver needs to finish making factors II, VII, IX and X. Because existing factors have to wear out first, its effect builds over days, and because many foods and drugs change vitamin K intake or warfarin breakdown, it needs regular INR monitoring. <b>Heparins</b> boost the body's natural inhibitor antithrombin. <b>Direct oral anticoagulants</b> block factor Xa (apixaban, rivaroxaban) or thrombin itself (dabigatran). <b>Antiplatelet drugs</b> stop platelets activating: aspirin permanently blocks an enzyme platelets need to make an activating signal, and since platelets have no nucleus and cannot make new enzyme, the effect lasts the platelet's lifetime of about a week. All of these trade a lower risk of clots for a higher risk of bleeding.</p>

<h3>7. Transfusion and blood cancers</h3>
<p>Red cells carry sugar <b>antigens</b> of the ABO system, and people naturally have antibodies against the ABO antigens they lack: group A people have anti-B, group B have anti-A, group O have both, group AB neither. Giving red cells that the recipient's antibodies recognise causes rapid destruction of the transfused cells, which can be fatal. Group O red cells carry neither A nor B, so in an emergency they can be given to anyone, and O RhD-negative is used when the RhD type is unknown. For plasma the logic reverses: AB plasma contains no anti-A or anti-B, so it suits any recipient.</p>
<p>Cancers of blood-forming cells include <b>leukaemias</b> (acute or chronic; myeloid or lymphoid), <b>lymphomas</b> (in lymph nodes) and <b>myeloma</b> (antibody-making plasma cells). They crowd out normal marrow, causing anaemia, infections and bleeding. Diagnosis uses the blood film, a bone marrow sample, flow cytometry (labelling cells with antibodies to identify their type) and genetic tests such as for the BCR-ABL fusion. Treatment includes chemotherapy, targeted drugs, stem-cell transplantation and CAR-T cells.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: reading a blood count</b>
<p>Hb 95 g/L, MCV 112 fL, reticulocytes low. What kind of anaemia, and what would you check?</p>
<p>Macrocytic with a low marrow response: DNA synthesis is probably impaired. Check vitamin B₁₂ and folate levels, and ask about alcohol and medications.</p></div>
<div class="ex"><b>Example 2: an iron budget</b>
<p>A man has a slowly bleeding ulcer losing 8 mL of blood a day. He absorbs 2 mg of iron a day. Starting with 1 g of stored iron, roughly how long until stores are empty?</p>
<p>Loss: $8\times0.5=4$ mg/day; net loss $4-2=2$ mg/day (assuming absorption does not rise much). $1{,}000/2=500$ days, about 16 months. Anaemia then develops as new red cells are made without enough iron. A long silent phase is typical.</p></div>
<div class="ex"><b>Example 3: compatibility</b>
<p>A group A RhD-positive patient needs blood. Which red cell groups are compatible? Which plasma groups?</p>
<p>Red cells: the patient's plasma has anti-B, so they can receive A or O red cells (RhD-positive or negative). Plasma: donor plasma must not contain anti-A, so A or AB plasma.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Treating iron-deficiency anaemia without asking why.</b> In adults outside menstruating years it often means gut blood loss that must be found.</li>
<li><b>Reading a raised D-dimer as proof of a clot.</b> It is sensitive but not specific; its value is in ruling clots out.</li>
<li><b>Forgetting that ferritin rises with inflammation</b>, so a "normal" ferritin can hide iron deficiency in a sick patient.</li>
<li><b>Mixing up red-cell and plasma compatibility.</b> O is the universal red-cell donor; AB is the universal plasma donor.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why are red cells small in iron deficiency and large in B₁₂ deficiency?</li>
<li>Estimate how many red cells the marrow makes per second, and say why.</li>
<li>Why does a slow, invisible bleed eventually cause iron deficiency?</li>
<li>Why is a normal D-dimer more useful than a raised one?</li>
<li>Why does aspirin's effect on platelets last about a week?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Hb 90 g/L, MCV 70 fL, low ferritin in a 60-year-old man. Diagnosis and key next step?</p><details><summary>Show solution</summary><p>Iron-deficiency anaemia. Investigate the gut for blood loss (endoscopy and colonoscopy), because a bleeding tumour or ulcer must be excluded.</p></details></div>
<div class="prob"><p>A patient on warfarin has an INR of 6. What is the risk, and why?</p><details><summary>Show solution</summary><p>Clotting is far slower than intended (INR 6 means a prothrombin time several times normal), so there is a high risk of bleeding. Clinicians would pause the drug and may reverse it with vitamin K, depending on bleeding.</p></details></div>
<div class="prob"><p>Why can group O patients receive only group O red cells?</p><details><summary>Show solution</summary><p>Their plasma contains both anti-A and anti-B antibodies, which would destroy A, B or AB cells.</p></details></div>
<div class="prob"><p>If red cells lived 60 days instead of 120 (mild haemolysis), how would the required production rate and the reticulocyte percentage change?</p><details><summary>Show solution</summary><p>Production must double to keep the count steady, and about 1 in 60 cells is replaced each day, so reticulocytes rise to about 2% (more if the marrow releases them early).</p></details></div>
<div class="prob"><p>Why do haemophilia A and B affect almost only males?</p><details><summary>Show solution</summary><p>The genes for factors VIII and IX are on the X chromosome. Males have one X, so one faulty copy causes disease; females have a second X that usually provides enough working factor.</p></details></div>
<div class="prob"><p>Kidney disease patients often have normocytic anaemia with low reticulocytes. Explain.</p><details><summary>Show solution</summary><p>Damaged kidneys make less erythropoietin, so the marrow is not driven to produce red cells. The cells it makes are normal-sized; there are just too few.</p></details></div>
<div class="prob"><p>Why does warfarin take several days to reach full effect?</p><details><summary>Show solution</summary><p>It blocks the production of new functional vitamin K-dependent factors, but existing factors already in the blood keep working until they are cleared, which takes from hours to days depending on each factor's half-life.</p></details></div>
<div class="prob"><p>A patient with severe sepsis has low platelets, prolonged clotting times and is bleeding from drip sites, while small clots are found in many organs. What is happening?</p><details><summary>Show solution</summary><p>Disseminated intravascular coagulation: widespread activation of clotting consumes platelets and clotting factors, so clots form in small vessels while too few factors remain to stop bleeding elsewhere.</p></details></div>
</div>
''', ['d5-3', 'd4-27'])
