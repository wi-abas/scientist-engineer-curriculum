import html
L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

CODE = html.escape('''from Bio.PDB import PDBParser, Superimposer
s1 = PDBParser(QUIET=True).get_structure("a", "a.pdb")
s2 = PDBParser(QUIET=True).get_structure("b", "b.pdb")
ca1 = [r["CA"] for r in s1[0]["A"] if "CA" in r]
ca2 = [r["CA"] for r in s2[0]["A"] if "CA" in r]
n = min(len(ca1), len(ca2))
sup = Superimposer(); sup.set_atoms(ca1[:n], ca2[:n])   # Kabsch superposition
print("CA RMSD:", round(sup.rms, 2))   # assumes residue i matches residue i: align sequences first''')

add('d8-19', 'Advanced', r'''
<p>Two proteins share only 12% of their amino acids, close to what two random sequences would share, and BLAST finds no link between them. Yet when their 3D structures are laid on top of each other, the chains trace almost the same path through space. They are distant relatives whose sequences have drifted apart over a billion years while the fold, the thing that natural selection actually guards, stayed put. Seeing this requires comparing shapes, not letters, and doing so for hundreds of millions of structures now that AlphaFold has predicted nearly every known protein. <b>Structural bioinformatics</b> is the computational toolkit for this: reading structure files, superposing and scoring structures, classifying folds, finding pockets and interpreting mutations in 3D. This lesson builds the key measures from small coordinate examples.</p>

<h2>Core ideas</h2>

<h3>1. What a structure file holds</h3>
<p>A structure is a list of atoms with 3D coordinates in ångströms (Å, $10^{-10}$ m, about the size of an atom). PDB and the newer mmCIF format record each atom's name, residue, chain and coordinates, plus metadata: the experimental method, the resolution, ligands and missing parts. Two per-atom numbers matter for quality. The <b>B-factor</b> measures how smeared out an atom's position is (from motion or disorder): high values mean less certain coordinates. <b>Occupancy</b> below 1 means the atom was modelled in alternative positions. For crystal structures, resolution (smaller is better; 1.5 Å is excellent, 3.5 Å shows little side-chain detail) and R-free (how well the model predicts data held out from fitting; around 0.20–0.25 is typical) say how far to trust the model. A "ligand" in a crystal can be a buffer molecule or cryoprotectant rather than a real binding partner, so check its identity. Tools: Biopython, Gemmi, MDAnalysis and ProDy for analysis; PyMOL, ChimeraX and Mol* for viewing.</p>

<h3>2. Comparing two structures: superposition and RMSD</h3>
<p>To compare two structures of matched residues, we need a single number for how far apart they are. The natural choice is the <b>root-mean-square deviation</b> over $N$ matched atoms (usually the Cα atom of each residue):</p>
$$\text{RMSD}=\sqrt{\frac1N\sum_{i=1}^N|\mathbf a_i-\mathbf b_i|^2}.$$
<p>But coordinates depend on where each structure sits and which way it faces, which is arbitrary. So first move one structure to lie as well as possible on the other, then measure. Work it through in 2D. Structure A has three atoms at (0,0), (2,0), (4,0). Structure B has them at (1,1), (3,1), (5,1). Each pair is $\sqrt2$ apart, so the raw RMSD is 1.41, though B is just A shifted. Step one: translate both so their <b>centroids</b> (average positions) are at the origin. A becomes (−2,0), (0,0), (2,0); so does B. RMSD 0.</p>
<p>Now let structure C be A rotated by 90°: (0,0), (0,2), (0,4). After centring, C is (0,−2), (0,0), (0,2). Compared with centred A, the end atoms are $\sqrt8$ apart and the middle one 0, so RMSD $=\sqrt{16/3}=2.31$, though C is the same shape. Step two: find the rotation minimising RMSD. Rotating C back by 90° gives RMSD 0. In 3D, the best rotation is found exactly by the <b>Kabsch algorithm</b>: build the 3×3 matrix of summed products of matching coordinates and take its singular value decomposition, from which the optimal rotation follows directly, with no searching.</p>

<h3>3. Why RMSD misleads, and TM-score</h3>
<p>RMSD squares distances, so a few large deviations dominate. Two models of a 100-residue protein: model 1 has 80 residues within 1 Å of the true structure but a floppy 20-residue loop 10 Å off; model 2 is uniformly 3 Å off everywhere. RMSD: model 1 $\sqrt{(80\times1+20\times100)/100}=4.6$ Å, model 2 3.0 Å. RMSD prefers model 2, although model 1 gets most of the protein nearly perfect. RMSD also grows with protein length, even for equally good matches, so values for proteins of different sizes are not comparable.</p>
<p><b>TM-score</b> fixes both problems by scoring each residue on a scale that saturates:</p>
$$\text{TM}=\frac1L\sum_i\frac1{1+(d_i/d_0)^2},\qquad d_0=1.24\sqrt[3]{L-15}-1.8.$$
<p>A residue right on target scores 1; one far away scores nearly 0 rather than a huge penalty. The scale $d_0$ grows with length $L$ so that random pairs of structures score about the same (about 0.17–0.3) at any size; for $L=100$, $d_0=3.65$ Å. Model 1 scores $(80/1.075+20/8.50)/100=0.77$; model 2 scores $1/(1+(3/3.65)^2)=0.60$. TM-score ranks model 1 higher, and a score above 0.5 generally means the same fold. (In practice the superposition is also chosen to maximise TM-score, not to minimise RMSD.)</p>

<h3>4. Structural alignment and fast structure search</h3>
<p>So far we assumed we knew which residue matches which. For distant relatives, that is exactly the unknown. <b>Structural alignment</b> programs (TM-align, Dali) search for the residue correspondence and superposition together: TM-align alternates between aligning residues by their distances after superposition (dynamic programming, as in sequence alignment) and re-superposing on the aligned pairs. This finds relationships invisible to sequence comparison, because structure changes far more slowly than sequence.</p>
<p>Comparing one structure against 200 million predictions this way would take far too long. <b>Foldseek</b> converts each structure into a sequence over a 20-letter "3Di" alphabet, where each letter describes how a residue sits relative to its nearest neighbour in space, and then searches these strings with BLAST-like speed. The structure question becomes a fast string question.</p>

<h3>5. Classifying folds</h3>
<p>CATH and SCOP organise protein <b>domains</b> (compact units that fold independently) into hierarchies. In CATH: class (mainly helices, mainly sheets, or mixed), architecture (overall arrangement), topology or fold (connectivity of the elements), and homologous superfamily (evidence of common ancestry). Only a few thousand folds account for most known domains. Because folds are conserved beyond detectable sequence similarity, matching a new protein to a superfamily by structure often reveals its likely function when sequence searches fail.</p>

<h3>6. Reading a single structure</h3>
<ul><li><b>Secondary structure</b> (DSSP): assign each residue to helix, strand or coil from its hydrogen-bond pattern.</li>
<li><b>Solvent accessibility</b>: roll a probe sphere the size of a water molecule (radius 1.4 Å) over the surface and measure how much of each residue it touches. Buried residues have near-zero accessibility.</li>
<li><b>Electrostatics</b> (APBS): map positive and negative regions of the surface, which guide where DNA or partner proteins bind.</li>
<li><b>Pocket detection</b> (fpocket, P2Rank): find concave cavities and score them for "druggability": size, depth and oiliness.</li>
<li><b>Interfaces</b>: buried surface area between chains, and the residues contributing to it.</li>
<li><b>Motions</b>: <b>elastic network models</b> treat the protein as beads joined by springs between nearby residues; the slowest vibration patterns (normal modes) often match real functional motions, such as hinge bending, at almost no computational cost.</li></ul>

<h3>7. Interpreting variants in 3D</h3>
<p>Mapping a disease mutation onto a structure turns a letter change into a mechanism. A change in the buried core, especially one that introduces a charge (say leucine to aspartate) or a much larger side chain, probably destabilises the fold. A change at an active site or ligand pocket can abolish function without affecting stability. A change at a protein–protein interface can disrupt a complex. A surface change far from anything functional is more likely benign. Tools such as AlphaMissense combine structural context with evolutionary information to score all possible missense changes.</p>

<h3>8. Machine learning on structures</h3>
<p>Structures are naturally graphs: residues or atoms as nodes, spatial neighbours as edges. <b>Geometric deep learning</b> uses networks that are <b>equivariant</b>: if the input structure is rotated, internal vectors rotate the same way and predicted properties do not change, so the network never wastes effort learning that orientation is arbitrary. Applications include predicting binding sites, function (DeepFRI), protein–protein interactions and <b>inverse folding</b> (ProteinMPNN designs amino-acid sequences that should fold into a given backbone).</p>
<pre><code>''' + CODE + r'''</code></pre>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: a hinge motion</b>
<p>An enzyme is solved open and closed. Whole-protein RMSD is 6 Å. Superposing each of its two domains separately gives RMSDs of 0.6 and 0.7 Å. Interpretation: both domains are rigid and the difference is a hinge rotation between them. Always compare domains separately when one large motion is suspected.</p></div>
<div class="ex"><b>Example 2: a remote homolog</b>
<p>Two 300-residue proteins share 12% sequence identity, and TM-align gives TM-score 0.75. With $d_0=6.4$ Å for $L=300$, this is far above the random level: same fold, probably related. If one has a known catalytic site, check whether the other has matching residues at the equivalent positions after structural alignment.</p></div>
<div class="ex"><b>Example 3: placing a variant</b>
<p>A pathogenic variant changes Leu to Asp. The structure shows the leucine with 0% solvent accessibility, packed among other oily side chains. Burying a negative charge in an oily core costs several kcal/mol, likely unfolding a marginally stable protein. Mechanism: destabilisation, not active-site damage.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn"><ul>
<li><b>Computing RMSD without matching residues correctly.</b> Align sequences or structures first.</li>
<li><b>Comparing RMSDs across proteins of different lengths.</b> Use TM-score.</li>
<li><b>Ignoring quality indicators.</b> High B-factors, poor resolution or low pLDDT mean uncertain coordinates.</li>
<li><b>Trusting every ligand in a crystal structure.</b> Some are crystallisation additives.</li>
<li><b>Reporting one global RMSD for a hinged protein.</b> Domain motions hide rigid, unchanged domains.</li>
</ul></div>

<h2>Check your understanding</h2>
<ul>
<li>Why must structures be centred and rotated before computing RMSD?</li>
<li>Why is RMSD dominated by a few badly placed residues?</li>
<li>How does TM-score avoid that, and why does $d_0$ depend on length?</li>
<li>Why can structure reveal relationships that sequence cannot?</li>
<li>What does a buried polar or charged substitution usually do?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Two 300-residue proteins have 12% sequence identity but TM-score 0.75. Interpretation?</p><details><summary>Show solution</summary><p>Same fold, probably distant relatives: structure is conserved beyond detectable sequence similarity.</p></details></div>
<div class="prob"><p>A pathogenic missense variant maps to a buried hydrophobic core residue changed to Asp. Likely mechanism?</p><details><summary>Show solution</summary><p>Destabilisation: burying a charge in the oily core disrupts folding.</p></details></div>
<div class="prob"><p>Why can a high RMSD mislead when comparing a two-domain protein in different conformations?</p><details><summary>Show solution</summary><p>A hinge motion moves one whole domain, giving a large RMSD although each domain is unchanged; compare domains separately.</p></details></div>
<div class="prob"><p>Four matched atoms are 1, 1, 1 and 3 Å apart after superposition. Compute RMSD and the mean distance.</p><details><summary>Show solution</summary><p>RMSD $=\sqrt{(1+1+1+9)/4}=\sqrt3\approx1.73$ Å; mean distance 1.5 Å. Squaring makes the single 3 Å outlier weigh heavily.</p></details></div>
<div class="prob"><p>Atoms of A at (0,0), (2,0) and of B at (5,5), (7,5). What is the RMSD before and after centring?</p><details><summary>Show solution</summary><p>Before: each pair is $\sqrt{50}\approx7.07$ apart, RMSD 7.07. After centring both are (−1,0), (1,0): RMSD 0.</p></details></div>
<div class="prob"><p>For $L=100$ ($d_0=3.65$ Å), what does a residue 3.65 Å from its target contribute to TM-score, compared with one at 0 Å?</p><details><summary>Show solution</summary><p>$1/(1+1)=0.5$ versus 1. At $d=d_0$ a residue gets half credit.</p></details></div>
<div class="prob"><p>Why does Foldseek convert structures into strings?</p><details><summary>Show solution</summary><p>String search with seeds and indexing (as in BLAST and MMseqs2) is extremely fast; encoding local 3D geometry as letters makes structure search over hundreds of millions of entries feasible.</p></details></div>
<div class="prob"><p>Why should a network predicting binding sites be rotation-equivariant or invariant?</p><details><summary>Show solution</summary><p>A protein's properties do not depend on how its coordinates are oriented; building this symmetry into the network means it need not learn it from data and generalises better.</p></details></div>
</div>
''', ['d8-17', 'd1-22'])
