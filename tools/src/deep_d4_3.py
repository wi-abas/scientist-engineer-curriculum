L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-3', 'Foundation', r'''
<p>Why are cells so small? An elephant is not made of bigger cells than a mouse; it is made of more of them. Almost all cells are between 1 and 100 micrometres across, invisible to the naked eye. And why does a human cell need a dozen separate internal compartments, while a bacterium gets by with none? The answers come from simple geometry and from the physics of diffusion. Once you see them, the layout of the cell stops being a list to memorise and becomes a set of solutions to problems every cell faces: getting food in, keeping chemistry organised, and moving things where they are needed.</p>

<h2>Core ideas</h2>

<h3>1. Two basic plans: prokaryotic and eukaryotic</h3>
<p>Every cell has a membrane boundary, DNA instructions, ribosomes to build proteins, and a watery interior called the <b>cytoplasm</b>. Beyond that there are two designs. <b>Prokaryotes</b> (bacteria and archaea) are about 1–5 µm long, with no nucleus; their DNA sits in a region called the nucleoid, often with small extra DNA circles (plasmids). They usually have a rigid cell wall and may swim with flagella. <b>Eukaryotes</b> (plants, animals, fungi, protists) are typically 10–100 µm, with DNA enclosed in a nucleus, many membrane-bound compartments called <b>organelles</b>, and an internal scaffold, the cytoskeleton.</p>
<p>Their ribosomes differ too: prokaryotes have smaller "70S" ribosomes, eukaryotes "80S" (S is a unit of how fast a particle settles in a centrifuge). That small difference is medically important: antibiotics such as streptomycin jam 70S ribosomes and leave ours largely alone.</p>

<h3>2. Why cells stay small</h3>
<p>A cell takes in food and oxygen and gets rid of waste through its surface, but its needs scale with its volume. For a sphere of radius $r$, surface area is $4\pi r^2$ and volume is $\frac43\pi r^3$, so</p>
$$\frac{\text{surface}}{\text{volume}}=\frac3r.$$
<p>Double the radius and each unit of volume has half as much surface serving it. Grow ten times bigger and supply per unit volume falls tenfold. Big cells starve.</p>
<!--fig-->
<p>Distance inside the cell matters too. Molecules spread by diffusion, a random walk, and the typical time to wander a distance $x$ grows with the <em>square</em> of the distance: $t\approx\frac{x^2}{2D}$, where $D$ is the diffusion coefficient, about $10^{-9}$ m²/s for a small molecule in water. Over 10 µm: $\frac{(10^{-5})^2}{2\times10^{-9}}=0.05$ s, fast enough. Over 1 mm: about 500 s, eight minutes. Over 1 cm: about 14 hours. That square law is why cells are microscopic, and why large organisms need lungs, guts and blood vessels: they bring the outside to within a few cell widths of every cell. It also explains the eukaryote's solutions: an internal membrane system adds surface, and the cytoskeleton carries cargo actively rather than waiting for diffusion.</p>
<!--fig-->

<h3>3. Why compartments help</h3>
<p>A eukaryotic cell is like a factory with separate rooms. Compartments let incompatible chemistry run side by side: lysosomes keep powerful digestive enzymes at pH 4.5–5, which would harm the rest of the cell at its pH of 7.2; and those enzymes barely work at pH 7.2, so a leaky lysosome does little damage. Compartments also concentrate the parts of a process in one place, and their membranes give a large surface for membrane-bound enzymes, such as the folded inner membrane of mitochondria.</p>

<h3>4. The organelles and their jobs</h3>
<table><tr><th>Organelle</th><th>Function</th></tr>
<tr><td>Nucleus</td><td>holds DNA; makes RNA copies of genes (transcription); nuclear pores control traffic in and out; the nucleolus makes ribosomes</td></tr>
<tr><td>Ribosomes</td><td>build proteins, either free in the cytoplasm or on the ER</td></tr>
<tr><td>Rough ER</td><td>a membrane network studded with ribosomes; makes and folds proteins for secretion or for membranes</td></tr>
<tr><td>Smooth ER</td><td>makes lipids, breaks down some drugs and toxins, stores Ca²⁺</td></tr>
<tr><td>Golgi apparatus</td><td>modifies proteins (adds sugar chains), sorts them and ships them</td></tr>
<tr><td>Lysosomes</td><td>acidic bags that digest large molecules and worn-out organelles</td></tr>
<tr><td>Peroxisomes</td><td>break down certain fatty acids and destroy hydrogen peroxide</td></tr>
<tr><td>Mitochondria</td><td>make most of the cell's ATP; have their own DNA; help trigger programmed cell death</td></tr>
<tr><td>Chloroplasts (plants)</td><td>photosynthesis</td></tr>
<tr><td>Central vacuole (plants)</td><td>storage; keeps the cell firm by water pressure (turgor)</td></tr>
<tr><td>Cytoskeleton</td><td>actin filaments (shape, movement), microtubules (tracks for transport, the spindle that separates chromosomes), intermediate filaments (mechanical strength)</td></tr>
<tr><td>Plasma membrane</td><td>boundary; controls transport; receives signals</td></tr></table>

<h3>5. The secretory pathway: an address system</h3>
<p>How does a protein made in the cytoplasm end up outside the cell? Take insulin. Its gene is copied into messenger RNA in the nucleus, which travels out to a ribosome. The first few amino acids made form a <b>signal sequence</b>, a short address label. A receptor recognises it and docks the ribosome on the rough ER, so the growing chain is threaded into the ER as it is made. Inside, it folds. Vesicles (small membrane bubbles) carry it to the Golgi, where it is modified and sorted. Finally, a vesicle fuses with the cell membrane and releases it (exocytosis). Different labels send proteins elsewhere: one tag sends enzymes to lysosomes, another sends proteins into mitochondria or the nucleus. If a signal sequence is cut off, the protein simply stays in the cytoplasm.</p>

<h3>6. Seeing cells</h3>
<p>Light cannot resolve details much smaller than about half its wavelength, roughly 200 nm, so an ordinary light microscope shows cells and nuclei but not ribosomes. Fluorescence microscopy attaches glowing tags (such as GFP, a protein from jellyfish) to chosen molecules; confocal and light-sheet microscopes build 3D images; super-resolution techniques reach about 20 nm by clever tricks with how the tags switch on. Electron microscopes, using electrons with far shorter wavelengths, reach about 1 nm, and cryo-electron microscopy can now show protein structures atom by atom.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: surface to volume</b><p>Compare a bacterium (radius 1 µm) with a large eukaryotic cell (radius 20 µm), treating both as spheres.</p>
<p>Surface to volume is $\frac3r$: 3 per µm for the bacterium, 0.15 per µm for the eukaryote, 20 times less. To compete, the bigger cell needs extra internal membrane (ER, mitochondria), active transport along its cytoskeleton, and a body that delivers food to its doorstep.</p></div>

<div class="ex"><b>Example 2: following an antibody</b><p>Trace an antibody from its gene to outside a B cell.</p>
<p>Nucleus (gene transcribed into mRNA) → mRNA exported through nuclear pores → ribosome begins translation; the signal sequence docks it on the rough ER → chains threaded into the ER, folded and assembled → vesicle to the Golgi, which adds sugar chains → secretory vesicle → exocytosis at the membrane. A single plasma cell can secrete thousands of antibody molecules per second this way, which is why it is packed with rough ER.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Thinking prokaryotes have no ribosomes or no DNA.</b> They have both; they lack a nucleus and membrane-bound organelles.</p>
<p><b>Thinking bigger organisms have bigger cells.</b> Cell size is limited by surface area and diffusion; large organisms simply have more cells.</p>
<p><b>Calling the cell wall the boundary.</b> In plants and bacteria the wall is outside the membrane and is freely permeable to small molecules; the membrane controls what enters.</p>
<p><b>Thinking diffusion time grows in proportion to distance.</b> It grows with distance squared: ten times farther takes a hundred times longer.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does doubling a cell's radius halve its surface-to-volume ratio?</li>
<li>Why would a cell with lots of secreted protein (a pancreatic cell) have extensive rough ER and Golgi?</li>
<li>Why is it safer for the cell to keep digestive enzymes in an acidic compartment?</li>
<li>What would happen to a secreted protein whose signal sequence was deleted?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Trace the path of an antibody from gene to outside a B cell.</p><details><summary>Show solution</summary><p>Nucleus (transcription) → mRNA exported → ribosomes on rough ER → folding and assembly in the ER → vesicle → Golgi (sugar chains added) → secretory vesicle → exocytosis.</p></details></div>
<div class="prob"><p>Which organelles have their own DNA, and why?</p><details><summary>Show solution</summary><p>Mitochondria and chloroplasts: they descend from bacteria taken in by an ancestral cell (endosymbiosis).</p></details></div>
<div class="prob"><p>Antibiotics such as streptomycin target 70S ribosomes. Why do they harm human cells much less?</p><details><summary>Show solution</summary><p>Human cytoplasmic ribosomes are 80S and structurally different. Mitochondrial ribosomes are bacteria-like, which explains some side effects.</p></details></div>
<div class="prob"><p>A cell's radius triples. By what factors do its surface area, volume and surface-to-volume ratio change?</p><details><summary>Show solution</summary><p>Area ×9, volume ×27, ratio ÷3.</p></details></div>
<div class="prob"><p>Using $t\approx\frac{x^2}{2D}$ with $D=10^{-9}$ m²/s, how long does a small molecule take to diffuse 100 µm?</p><details><summary>Show solution</summary><p>$\frac{(10^{-4})^2}{2\times10^{-9}}=5$ s.</p></details></div>
<div class="prob"><p>A nerve cell's axon is 1 m long. Why can't it rely on diffusion to supply proteins made in the cell body to the far end?</p><details><summary>Show solution</summary><p>Diffusion over 1 m would take about $\frac{1}{2\times10^{-9}}=5\times10^8$ s, roughly 16 years. Instead, motor proteins carry cargo along microtubules at about a micrometre per second, covering the distance in days.</p></details></div>
<div class="prob"><p>Why can a light microscope not show individual ribosomes (about 25 nm across)?</p><details><summary>Show solution</summary><p>Its resolution is limited to about 200 nm (half the wavelength of light), far larger than a ribosome. Electron microscopy is needed.</p></details></div>
<div class="prob"><p>A lysosome leaks a little of its contents into the cytoplasm. Why is the damage limited?</p><details><summary>Show solution</summary><p>Lysosomal enzymes work best at pH about 5 and are much less active at the cytoplasm's pH of about 7.2.</p></details></div>
</div>
''', ['d4-2'])
