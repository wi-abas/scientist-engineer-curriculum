L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d5-2', 'Core', r'''
<p>During an operation to remove a lump from the breast, the surgeon sends a piece of tissue to the laboratory while the patient is still asleep. Within about twenty minutes a pathologist has frozen it, cut a slice a few thousandths of a millimetre thick, stained it and looked at it under a microscope, and phones back: the edges of the removed tissue contain cancer cells, so more must be taken. How can a stained slice thinner than a single cell decide the course of an operation? Because the body is built from a small number of tissue types arranged in regular, recognisable patterns, and disease disrupts those patterns in characteristic ways. <b>Gross anatomy</b> is the structure of the body visible to the naked eye; <b>histology</b> is the structure of tissues under the microscope. Pathologists diagnose most cancers by histology, and imaging, surgery and the design of medical devices all depend on anatomy. (The biology lesson on anatomy gives the overview of body systems; this lesson looks at how clinicians use anatomy and how tissues are examined.)</p>

<h2>Core ideas</h2>

<h3>1. Four tissues build every organ</h3>
<p>Every organ is assembled from just four basic tissue types: epithelium, connective tissue, muscle and nervous tissue. Learning to recognise them, and how their structure suits their job, is the foundation of histology.</p>
<ul>
<li><b>Epithelium</b> covers surfaces and lines tubes and cavities. It is classified by the number of cell layers (<b>simple</b>: one; <b>stratified</b>: several; <b>pseudostratified</b>: one layer that looks like several because nuclei sit at different heights) and by cell shape (<b>squamous</b>: flat; <b>cuboidal</b>; <b>columnar</b>: tall). Structure follows function. The lung's air sacs are lined by simple squamous cells, as thin as possible, because gases must diffuse across them. The skin is stratified squamous and <b>keratinised</b> (its outer layers are dead cells filled with the tough protein keratin), because it must resist abrasion and drying. The gut is lined by simple columnar cells, tall enough to hold the machinery for absorbing and secreting. Every epithelium sits on a thin sheet of matrix called the <b>basement membrane</b>.</li>
<li><b>Connective tissue</b> consists of cells scattered in an <b>extracellular matrix</b> they secrete: collagen fibres (strength), elastin (stretch) and a hydrated gel. Its forms range from loose tissue under skin, to dense tendons, cartilage, bone, fat (adipose tissue) and even blood.</li>
<li><b>Muscle</b>: <b>skeletal</b> muscle cells are long fibres with many nuclei pushed to the edge and visible stripes (striations); <b>cardiac</b> cells are striated and branched, with one central nucleus and special junctions (intercalated discs) that pass electrical signals between cells; <b>smooth</b> muscle cells are spindle-shaped without stripes.</li>
<li><b>Nervous tissue</b>: neurons and their support cells (glia). In the brain, <b>grey matter</b> is rich in cell bodies; <b>white matter</b> is mostly myelinated axons, which look pale because myelin is fatty.</li>
</ul>
<p>These categories matter for disease. About 85 to 90% of cancers arise from epithelium (<b>carcinomas</b>), because epithelia divide constantly and face the outside world's carcinogens; cancers of connective tissue are <b>sarcomas</b>. A carcinoma still confined above the basement membrane is <b>carcinoma in situ</b>; once cells breach the basement membrane they can reach blood and lymph vessels, and the tumour is <b>invasive</b>. That one thin layer separates a lesion that cannot spread from one that can.</p>

<h3>2. Making a slide, and why stains colour what they do</h3>
<p>Tissue is first <b>fixed</b>, usually in formalin, which forms chemical cross-links between proteins, stopping decay and freezing structures in place. It is then dehydrated, <b>embedded</b> in paraffin wax for support, and cut into sections about 4 micrometres (µm) thick, thinner than most cells (typically 10 to 20 µm across), so that light can pass through and cells do not overlap. Because each section is a thin slice through a 3D object, the same structure can look very different depending on the angle: a tube cut across looks like a ring, cut lengthwise like two parallel lines.</p>
<p>Unstained tissue is almost transparent, so sections are stained. The standard is <b>H&amp;E</b>. <b>Haematoxylin</b>, with a metal mordant, behaves as a positively charged (basic) dye and binds negatively charged (acidic) material, above all the phosphate backbone of DNA and RNA, so nuclei stain blue-purple. <b>Eosin</b> is a negatively charged (acidic) dye that binds positively charged proteins, so cytoplasm, collagen and muscle stain pink. The ratio of purple to pink tells a pathologist a lot: cancer cells often have large, dark nuclei and little cytoplasm, because they are busy dividing.</p>
<p>Special stains answer specific questions: trichrome stains collagen to show scarring; PAS stains glycogen and mucus. <b>Immunohistochemistry</b> uses antibodies that bind a particular protein, linked to an enzyme that makes a coloured deposit, so you can see exactly which cells contain it: HER2 in breast cancer (deciding whether HER2-targeted drugs will help) or Ki-67, a marker of dividing cells. <b>Frozen sections</b>, as in the opening example, skip wax embedding to give answers in minutes during surgery, at some cost in detail.</p>

<h3>3. Gross anatomy: learning by region</h3>
<p>Medical students often learn body systems first, but clinicians work by region (thorax, abdomen, pelvis, limbs, head and neck), because injuries, operations and symptoms are local: a stab wound or a surgical incision passes through every structure in its path, whichever system they belong to. For each region the questions are the same: the bones and landmarks; the muscles, with their attachments, actions and nerve supply; the blood vessels, nerves and lymphatic drainage; and the organs and what lies next to them. <b>Surface anatomy</b> connects landmarks you can see or feel to structures beneath: the heartbeat can be felt at the fifth space between the ribs on the left (the apex beat); <b>McBurney's point</b>, a third of the way from the bony front of the pelvis to the navel, lies over the usual position of the appendix and is where appendicitis pain classically settles.</p>

<h3>4. Organs as patterns, and digital pathology</h3>
<p>Each organ has a signature arrangement. The liver is built of repeating <b>lobules</b>, with branches of the portal vein, hepatic artery and bile duct (a <b>portal triad</b>) at the corners. The kidney shows round <b>glomeruli</b> among tubules. The gut wall has four layers (<b>mucosa</b>, <b>submucosa</b>, <b>muscularis</b>, <b>serosa</b>), and how deep a gut cancer has invaded through them is central to its staging. Lymph nodes have <b>follicles</b> of B cells. Recognising normal is the prerequisite for recognising disease.</p>
<p>Slides can now be scanned into <b>whole-slide images</b>. At 0.25 µm per pixel, a 15 mm × 15 mm piece of tissue becomes $60{,}000\times60{,}000=3.6\times10^9$ pixels, a gigapixel image. Deep learning models trained on such images can grade tumours, count dividing cells and even predict some genetic mutations from H&amp;E appearance, and several have regulatory approval for clinical use, usually as aids to a pathologist rather than replacements.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: how many slices through one cell?</b>
<p>A liver cell is about 25 µm across. If sections are cut 4 µm thick, how many sections could contain part of one cell? What does this mean for seeing its nucleus (about 8 µm)?</p>
<p>About $25/4\approx6$ sections. The nucleus spans about 2 sections, so most sections through a given cell miss its nucleus. That is why some cells in a slide appear to have no nucleus: it lies in a neighbouring section.</p></div>
<div class="ex"><b>Example 2: reading a stain</b>
<p>A tumour section shows sheets of cells with large, very dark purple nuclei and only a thin rim of pink. What does this suggest?</p>
<p>A high ratio of nucleus to cytoplasm and dark (hyperchromatic) nuclei, rich in DNA, suggests rapidly dividing, poorly differentiated cells, typical of a high-grade malignant tumour. Immunohistochemistry would then identify the cell type.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Interpreting a 2D section as the 3D shape.</b> A single slice can make a tube look like a ring or a cell look nucleus-less.</li>
<li><b>Thinking stains are chosen arbitrarily.</b> H&amp;E colours reflect chemistry: acidic nucleic acids versus basic proteins.</li>
<li><b>Ignoring the basement membrane.</b> Whether it is breached separates in-situ from invasive cancer.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why is the lining of the alveoli simple squamous while skin is stratified squamous?</li>
<li>Why do nuclei stain purple and cytoplasm pink with H&amp;E?</li>
<li>Why do most cancers arise in epithelium, and why does the basement membrane matter?</li>
<li>Why do clinicians learn anatomy region by region?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>On H&amp;E, why are nuclei purple and cytoplasm pink?</p><details><summary>Show solution</summary><p>Haematoxylin (a basic dye complex) binds acidic nucleic acids in nuclei; eosin (an acidic dye) binds positively charged cytoplasmic proteins.</p></details></div>
<div class="prob"><p>Which epithelium lines the trachea, and why?</p><details><summary>Show solution</summary><p>Pseudostratified ciliated columnar epithelium with mucus-secreting goblet cells: mucus traps particles and cilia sweep it upward out of the airways.</p></details></div>
<div class="prob"><p>What histological feature distinguishes invasive carcinoma from carcinoma in situ?</p><details><summary>Show solution</summary><p>Tumour cells breaching the basement membrane into the underlying tissue.</p></details></div>
<div class="prob"><p>A muscle sample shows long striated fibres with many nuclei at the edges. Which muscle type?</p><details><summary>Show solution</summary><p>Skeletal muscle (cardiac has one central nucleus per cell and branches; smooth has no striations).</p></details></div>
<div class="prob"><p>Why would a pathologist use immunohistochemistry for HER2 rather than H&amp;E alone in breast cancer?</p><details><summary>Show solution</summary><p>H&amp;E shows structure but not which proteins cells make. HER2 staining shows whether the tumour overexpresses HER2, which determines whether HER2-targeted drugs are likely to work.</p></details></div>
<div class="prob"><p>A scanned slide at 0.5 µm per pixel covers 20 mm × 10 mm. How many pixels is that?</p><details><summary>Show solution</summary><p>$40{,}000\times20{,}000=8\times10^8$ pixels, close to a gigapixel.</p></details></div>
</div>
''', ['d4-28'])
