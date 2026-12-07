L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d4-36', 'Advanced', r'''
<p>A potassium channel lets potassium ions through a cell membrane about a thousand times more readily than sodium ions, even though a sodium ion is smaller. How can a pore prefer the bigger ion? No amount of measuring currents answered this. The answer came in 1998, when Roderick MacKinnon's group saw the channel's atomic structure: a narrow filter lined with oxygen atoms spaced exactly to replace the water shell around a potassium ion, but too far apart to hold a smaller sodium ion snugly. The mechanism was visible in the geometry. <b>Structural biology</b> determines such 3D shapes of proteins, nucleic acids and their complexes, and it underpins drug design, protein engineering and our understanding of nearly every molecular machine. The challenge is that the objects are a few nanometres across, far below what any light microscope can see. This lesson works out why, and how each main method gets around it.</p>

<h2>Core ideas</h2>

<h3>1. Why structure, and why it is hard to see</h3>
<p>Function follows form: an enzyme's active site positions chemical groups within a fraction of an ångström (Å, $10^{-10}$ m) of where a reaction needs them; an antibody's loops fit the shape of its target; a drug's potency depends on how snugly it fills a pocket. To understand or redesign these, we need atom positions to about 1–3 Å. Neighbouring atoms in a protein are about 1.5 Å apart.</p>
<p>The obstacle is a basic law of optics: a wave cannot resolve details much smaller than about half its wavelength. Visible light has wavelengths of 400–700 nm, roughly 2,000 times too long. So structural biology uses radiation with much shorter wavelengths, X-rays (about 1 Å) or electrons (a few hundredths of an ångström at typical microscope voltages), or avoids imaging altogether and infers distances from nuclear magnetic properties (NMR). Each route has a different catch.</p>

<h3>2. X-ray crystallography: amplification by order</h3>
<p>X-rays interact very weakly with atoms, and there are no lenses that can focus them into an image. A single molecule scatters far too little to measure. The solution is a <b>crystal</b>: a regular three-dimensional array of identical molecules in identical orientations. A crystal 0.1 mm on a side with a repeating unit (the <b>unit cell</b>) 50 Å wide contains about $(10^{-4}/5\times10^{-9})^3=8\times10^{12}$ unit cells. Waves scattered from all of them add up, but only in particular directions where they arrive in step.</p>
<p>Which directions? Treat the crystal as stacks of parallel planes spaced $d$ apart. Waves reflecting from successive planes travel extra distances of $2d\sin\theta$, where $\theta$ is the angle between beam and planes. They reinforce when that extra path is a whole number of wavelengths: <b>Bragg's law</b>, $n\lambda=2d\sin\theta$. With $\lambda=1.54$ Å and $d=2$ Å, the first reflection appears at $\sin\theta=0.385$, $\theta\approx22.6°$. Everywhere else the waves cancel. The result is a pattern of sharp spots, each corresponding to one set of planes. Spots far from the centre come from closely spaced planes, which carry fine detail; how far out spots can still be measured sets the <b>resolution</b>. If spots are visible out to an angle where $d=1.5$ Å, the structure has 1.5 Å resolution.</p>

<h3>3. The phase problem</h3>
<p>Each spot is a wave with two properties: an amplitude (how strong) and a <b>phase</b> (where its peaks lie relative to the others). The electron density of the molecule, the map we want, is the sum of all these waves (a <b>Fourier synthesis</b>). But detectors measure only intensity, the square of the amplitude. The phases are lost.</p>
<p>How much do they matter? Consider a one-dimensional crystal with one atom per unit cell. Wherever that atom sits in the cell, every reflection has the same intensity; only the phases change when the atom moves. The phases carry the positions. Without them the map cannot be computed. This is the <b>phase problem</b>, and crystallography's solutions are all ways of getting starting phases from somewhere else:</p>
<ul><li><b>Molecular replacement:</b> borrow phases from a similar known structure (now very often an AlphaFold prediction), positioned to fit the data.</li>
<li><b>Heavy atoms:</b> soak in a few very heavy atoms (mercury, platinum) whose strong, locatable scattering provides reference phases.</li>
<li><b>Anomalous scattering:</b> tune the X-ray wavelength near an absorption edge of selenium (incorporated in place of the sulphur of methionine) or other atoms, which subtly changes their scattering and reveals their positions.</li></ul>
<p>With starting phases, compute a map, build an atomic model into it, calculate better phases from the model and iterate (<b>refinement</b>). To guard against fitting noise, about 5% of reflections are set aside and never used in fitting. How well the model predicts them, the <b>R-free</b> (lower is better, typically 0.2–0.25), is the honest measure of model quality. Most of the more than 200,000 entries in the Protein Data Bank (PDB) came from crystallography. The main limitation is the first step: many proteins, especially flexible complexes and membrane proteins, are very hard to crystallise.</p>

<h3>4. Cryo-electron microscopy: averaging very noisy pictures</h3>
<p>Electrons interact strongly with matter and can be focused with magnetic lenses, so an electron microscope can form an actual image. The catch is damage: the electron dose needed to see a single protein clearly would destroy it. So molecules are imaged with a low dose, and each picture is extremely noisy. In <b>single-particle cryo-EM</b>, a thin film of solution is frozen so fast (in liquid ethane, in milliseconds) that water forms glass-like <b>vitreous ice</b> instead of crystals, trapping hundreds of thousands of molecules in random orientations.</p>
<p>Averaging rescues the signal. If each image has a signal-to-noise ratio of 0.05 (the noise twenty times stronger than the signal), averaging $N$ aligned copies leaves the signal unchanged while random noise shrinks as $1/\sqrt N$, so the ratio grows as $\sqrt N$. Reaching a ratio of 10 needs $(10/0.05)^2=40{,}000$ particles in each view. Software classifies particle images by orientation, aligns them, and combines views from all angles into a 3D reconstruction. Two advances around 2013 drove the "resolution revolution": <b>direct electron detectors</b> that count individual electrons quickly enough to record movies, so that beam-induced motion can be corrected frame by frame, and better statistical (maximum-likelihood) software. Cryo-EM now routinely reaches near-atomic resolution for large complexes and membrane proteins that never crystallised. Very small proteins (below roughly 50 kDa) remain hard, because there is too little signal to align each particle. <b>Cryo-electron tomography</b> tilts a thin slice of a frozen cell to image molecules in their natural surroundings.</p>

<h3>5. NMR spectroscopy: structure from magnetic neighbours</h3>
<p><b>Nuclear magnetic resonance</b> (NMR) places the protein in a strong magnetic field, where nuclei such as ¹H, ¹⁵N and ¹³C behave like tiny magnets that absorb radio waves at frequencies sensitive to their chemical environment. Nuclei closer than about 5 Å influence each other (the nuclear Overhauser effect), so the experiment yields a list of distance restraints, and computation finds the structures consistent with them. NMR works in solution and uniquely reports <b>dynamics</b>: how much each part moves, on timescales from picoseconds to seconds. Its limit is size: large molecules tumble slowly in solution, which broadens their signals until they overlap, so NMR is mostly used for proteins below about 40 kDa. It is also valuable for detecting weak binding of small chemical fragments in drug discovery.</p>

<h3>6. Other methods and integrative modelling</h3>
<p><b>Small-angle X-ray scattering</b> (SAXS) gives the overall size and shape of molecules in solution at low resolution. <b>Hydrogen–deuterium exchange mass spectrometry</b> shows which parts are exposed or flexible (exposed backbone hydrogens swap with deuterium from heavy water faster). <b>Crosslinking mass spectrometry</b> reveals which residues are within a crosslinker's length of each other. FRET and other single-molecule methods measure distances that change during function. <b>Integrative modelling</b> combines all such data, plus partial structures, into models of very large assemblies such as the nuclear pore.</p>

<h3>7. Prediction and its relation to experiment</h3>
<p>AlphaFold2 (2020) predicts single protein chains with accuracy often close to experiment; AlphaFold3, RoseTTAFold and others predict complexes with nucleic acids and small molecules, with per-residue confidence (pLDDT) and pairwise error estimates (PAE) indicating reliability. Generative design tools (RFdiffusion, ProteinMPNN) create new proteins. Prediction has not replaced experiment: novel complexes, conformational changes, the exact pose of a drug and the effect of small changes still need measurement. Increasingly the two work together, with predictions providing starting models for molecular replacement and for fitting cryo-EM maps.</p>

<h3>8. Reading a structure critically</h3>
<p>When you open a PDB entry in PyMOL, ChimeraX or Mol*, check: the method and resolution (at 1.5 Å individual atoms and water molecules are visible; at 3 Å side chains are shapes; at 4 Å and worse, mainly the backbone path); for crystal structures, R-free; for cryo-EM, the local resolution map, since flexible edges are often much worse than the core; and <b>B-factors</b>, which measure how smeared each atom's position is. Remember that crystal contacts can distort surface loops, and that a structure is one snapshot of a moving molecule.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: choosing a method</b>
<p>You want the structure of a 600 kDa membrane transporter complex. It is large (plenty of signal for particle alignment), membrane-embedded and likely flexible (hard to crystallise). Single-particle cryo-EM is the natural first choice. For a 15 kDa soluble domain whose flexibility you want to characterise, NMR fits better.</p></div>
<div class="ex"><b>Example 2: Bragg's law and resolution</b>
<p>With $\lambda=1.0$ Å, at what angle is the reflection from planes 2.0 Å apart? $\sin\theta=1.0/(2\times2.0)=0.25$, $\theta\approx14.5°$. If the detector records spots only up to $\theta=30°$, the finest spacing measured is $d=\lambda/(2\sin30°)=1.0$ Å: a 1 Å resolution limit set by geometry (in practice the crystal's order usually limits it first).</p></div>
<div class="ex"><b>Example 3: how many particles?</b>
<p>Particles of a small complex give single-image signal-to-noise around 0.02 instead of 0.05. To reach the same averaged ratio of 10 needs $(10/0.02)^2=250{,}000$ particles per view, more than six times as many. This is why small proteins are harder for cryo-EM, and why they are often bound to larger scaffolds or antibody fragments to add mass.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Treating a structure as exact everywhere.</b> Check resolution, local resolution and B-factors.</li>
<li><b>Assuming one structure shows how a protein works.</b> Function often involves several conformations.</li>
<li><b>Trusting every ligand in a crystal.</b> Some are buffer or cryoprotectant molecules.</li>
<li><b>Thinking prediction makes experiment obsolete.</b> Complexes, ligand poses and conformational changes still need data.</li>
<li><b>Ignoring R-free.</b> A model that fits only the data used to build it can be overfitted.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why can visible light not resolve atoms?</li>
<li>Why does crystallography need a crystal, and what does Bragg's law say?</li>
<li>Why are phases essential, and how are they recovered?</li>
<li>How does averaging many noisy images give a high-resolution cryo-EM map?</li>
<li>Why is NMR limited to smaller proteins?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>You want the structure of a 600 kDa membrane transporter complex. Which method first?</p><details><summary>Show solution</summary><p>Single-particle cryo-EM: suited to large membrane complexes without crystals.</p></details></div>
<div class="prob"><p>An AlphaFold model has pLDDT below 50 over a 60-residue region. Interpretation?</p><details><summary>Show solution</summary><p>Low confidence, often an intrinsically disordered or flexible region; do not over-interpret its coordinates.</p></details></div>
<div class="prob"><p>What is the phase problem?</p><details><summary>Show solution</summary><p>Diffraction measures intensities (amplitudes) but loses the phases needed to compute the electron-density map by Fourier synthesis.</p></details></div>
<div class="prob"><p>With $\lambda=1.54$ Å, at what angle does the first-order reflection from planes 3.08 Å apart appear?</p><details><summary>Show solution</summary><p>$\sin\theta=1.54/6.16=0.25$, $\theta\approx14.5°$.</p></details></div>
<div class="prob"><p>Averaging improves signal-to-noise as $\sqrt N$. How many particles take a ratio of 0.1 to 5?</p><details><summary>Show solution</summary><p>$(5/0.1)^2=2{,}500$.</p></details></div>
<div class="prob"><p>A crystal structure has R-work 0.18 and R-free 0.35. What does the gap suggest?</p><details><summary>Show solution</summary><p>Overfitting: the model fits the data used in refinement much better than held-out data, so parts of it are probably wrong.</p></details></div>
<div class="prob"><p>A cryo-EM map is 2.8 Å in the core but 6 Å at a peripheral domain. How should you interpret side chains in that domain?</p><details><summary>Show solution</summary><p>Not at all in detail: at 6 Å only overall shape and helix positions are reliable. The domain is probably flexible.</p></details></div>
<div class="prob"><p>Why does NMR give information about dynamics that a crystal structure does not?</p><details><summary>Show solution</summary><p>NMR measures molecules in solution and its signals are sensitive to motion on many timescales, whereas a crystal structure is a time- and space-average of molecules held in a lattice.</p></details></div>
</div>
''', ['d4-17', 'd2-18', 'd1-37'])
