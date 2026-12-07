L = []
def add(id, tier, html, pre=None): L.append(dict(id=id, tier=tier, html=html, pre=pre or []))

add('d3-16', 'Core', r'''
<p>Two bottles hold liquids with the same formula, C₁₀H₁₄O, the same boiling point, the same density and the same spectra on most instruments. One smells of spearmint, the other of caraway seeds. The molecules are mirror images of each other, like a left and a right hand, and the receptors in your nose, built from chiral proteins, can tell them apart. In medicines the difference can be far more serious: one mirror form of a drug may heal and the other do nothing, or harm. <b>Stereochemistry</b> is the study of molecules in three dimensions. It explains why atoms connected in exactly the same order can make different substances, how to name and count such forms, and why biology, built from molecules of a single handedness, cares so much.</p>

<h2>Core ideas</h2>

<h3>1. A map of isomers</h3>
<p>Isomers share a molecular formula but are different compounds. The figure sorts them. <b>Constitutional isomers</b> differ in which atoms are bonded to which (butane and 2-methylpropane). <b>Stereoisomers</b> have exactly the same connections but differ in how the atoms are arranged in space. Stereoisomers split again: <b>enantiomers</b> are non-superimposable mirror images, and <b>diastereomers</b> are all other stereoisomers. Conformations, the shapes a molecule takes by rotating about single bonds, are not isomers at all: they interconvert millions of times a second.</p>

<h3>2. Chirality: why some objects differ from their mirror image</h3>
<p>Look at your hands. A left hand's mirror image is a right hand, and no amount of turning will make a right hand fit a left glove. An object that cannot be superimposed on its mirror image is <b>chiral</b> (from the Greek for hand). A coffee mug or a plain spoon is <b>achiral</b>: its mirror image is identical. The quick test: an object with a mirror plane (a plane that cuts it into two halves that reflect each other) is achiral.</p>
<p>In molecules, chirality usually comes from a carbon with <b>four different groups</b> attached, called a <b>stereocentre</b> (or chiral centre). Why four different? A tetrahedral carbon with two identical groups always has a mirror plane through it, passing between the two identical groups, so the mirror image is the same molecule. With four different groups there is no such plane. Try it with 2-chlorobutane: C2 carries H, Cl, CH₃ and CH₂CH₃, four different groups, so it is chiral. 2-Chloropropane's central carbon carries two CH₃ groups, so it is not.</p>
<p>Swapping any two groups on a stereocentre gives its mirror image. Converting one enantiomer to the other therefore requires breaking bonds; they do not interconvert under ordinary conditions and can be bottled separately.</p>

<h3>3. What differs between enantiomers, and what does not</h3>
<p>Every distance and angle within one enantiomer is the same as in the other, so their energies are identical, and so are melting points, boiling points, solubilities in ordinary solvents and most spectra. They differ in only two ways:</p>
<ul>
<li><b>Interaction with plane-polarised light.</b> One rotates the plane clockwise (+, dextrorotatory), the other by the same angle anticlockwise (−, levorotatory). This is why enantiomers used to be called optical isomers. A 50 : 50 mixture, a <b>racemic mixture</b>, shows no rotation.</li>
<li><b>Interaction with other chiral things.</b> A left hand fits a left glove but not a right one, yet both hands fit a mitten equally. In the same way, enantiomers interact identically with achiral molecules but differently with chiral ones: enzymes, receptors, chiral solvents, the coating of a chiral chromatography column. Two enantiomers binding one chiral partner form pairs that are no longer mirror images of each other, so they have different energies.</li>
</ul>

<h3>4. Naming stereocentres: R and S</h3>
<p>To say which enantiomer you mean, use the <b>Cahn–Ingold–Prelog (CIP)</b> rules:</p>
<ol><li>Rank the four groups by the atomic number of the atom directly attached. Higher atomic number, higher priority: Br &gt; Cl &gt; O &gt; N &gt; C &gt; H.</li>
<li>If two attached atoms tie, move outward one atom at a time and compare the sets of atoms attached to each, at the first point of difference. A double bond counts as two single bonds to that atom.</li>
<li>Orient the molecule so the lowest-priority group (often H) points away from you.</li>
<li>Trace the path 1 → 2 → 3. Clockwise is <b>R</b> (Latin <i>rectus</i>, right); anticlockwise is <b>S</b> (<i>sinister</i>, left).</li></ol>
<p>R and S are labels from a naming convention; they say nothing about which way the molecule rotates light, which must be measured. (R)-glyceraldehyde happens to be (+), but (R)-lactic acid is (−). Biochemistry also uses an older D/L system for sugars and amino acids, based on comparison with glyceraldehyde.</p>

<h3>5. Two or more stereocentres: diastereomers and meso compounds</h3>
<p>Each stereocentre can be R or S independently, so $n$ stereocentres allow up to $2^n$ stereoisomers. With two centres: RR, SS, RS and SR. RR and SS are mirror images (enantiomers), as are RS and SR. But RR and RS are not mirror images (only one centre differs), so they are <b>diastereomers</b>. Unlike enantiomers, diastereomers have different shapes in every sense: different energies, melting points, solubilities and spectra, and they can be separated by ordinary methods such as crystallisation or distillation.</p>
<p>Sometimes the count is less than $2^n$. If a molecule with two stereocentres has an internal mirror plane, one form is identical to its own mirror image. Tartaric acid has two stereocentres, each carrying H, OH, COOH and the other half of the molecule. The RR and SS forms are a chiral pair, but RS has a mirror plane between the two halves and is achiral: a <b>meso compound</b>. So tartaric acid has three stereoisomers, not four. Louis Pasteur discovered molecular chirality in 1848 by sorting crystals of tartrate salts with tweezers under a microscope.</p>

<h3>6. Cis–trans isomerism about double bonds and rings</h3>
<p>A π bond prevents rotation, so groups on the two carbons of a double bond are locked on the same side (<b>cis</b>) or opposite sides (<b>trans</b>). These are diastereomers with different properties: cis-but-2-ene boils at 4 °C, trans at 1 °C. For more crowded alkenes, chemists use <b>Z</b> (<i>zusammen</i>, together: the higher-priority groups on the same side) and <b>E</b> (<i>entgegen</i>, opposite), using the CIP priorities.</p>
<p>The shape matters a lot. Cis double bonds put a kink in fatty-acid chains, which stops them packing tightly, so oils with many cis bonds are liquid; trans fats are straight, pack like saturated fats, and are harmful to arteries. In your eye, the pigment retinal sits in a cis form inside the protein rhodopsin; absorbing one photon flips it to trans, the change in shape triggers a signal, and you see. Rings lock geometry too: in 1,2-dimethylcyclohexane the methyls can be on the same face (cis) or opposite faces (trans).</p>

<h3>7. Conformations: shapes that interconvert</h3>
<p>Rotating about a C–C single bond changes the molecule's shape without breaking anything. In ethane, the hydrogens on the two carbons can line up (eclipsed) or sit between each other (staggered). Staggered is lower in energy by about 12 kJ/mol because the bonding electron pairs are further apart, but at room temperature molecules have enough energy to rotate millions of times a second. Cyclohexane avoids strain by puckering into a <b>chair</b>, with all angles near 109.5° and all bonds staggered. Each carbon has one <b>axial</b> position (pointing up or down) and one <b>equatorial</b> (pointing outward). Bulky groups prefer equatorial, where they bump into less. Protein folding is conformational chemistry on a grand scale: a chain of hundreds of amino acids exploring rotations about its single bonds until it settles into its working shape.</p>

<h3>8. Why biology and medicine care</h3>
<p>Life is built from single-handed molecules: the amino acids in proteins are L, the sugars in DNA and RNA are D. A chiral enzyme active site or receptor pocket has three-dimensional slots, and a molecule must fit at several points at once. A simple picture is the "three-point" contact: if a binding site has three spots that match three groups of a stereocentre, only one enantiomer can line all three up at once; the mirror image can match at most two.</p>
<p>Examples: (S)-ibuprofen relieves pain while (R)-ibuprofen is largely inactive (the body slowly converts some R to S). (S)-carvone smells of caraway and (R)-carvone of spearmint. Thalidomide was sold in the 1950s as a racemic sedative; one enantiomer caused severe birth defects, and since the two interconvert in the body, giving the "safe" one alone would not have helped. Today regulators require each enantiomer of a chiral drug to be studied separately, and many drugs are made as single enantiomers by <b>asymmetric synthesis</b>, using chiral catalysts that favour one product.</p>

<h2>Worked examples</h2>
<div class="ex"><b>Example 1: assigning R or S</b><p>Assign the configuration of a stereocentre bearing –OH, –CH₂CH₃, –CH₃ and –H, drawn with H pointing away and the sequence OH → CH₂CH₃ → CH₃ going clockwise.</p>
<p>Priorities: O (atomic number 8) is first. CH₂CH₃ and CH₃ tie at carbon; move out: the ethyl carbon carries (C, H, H), the methyl (H, H, H), so ethyl wins: second. CH₃ third, H fourth. With H away, 1 → 2 → 3 is clockwise: R. This is (R)-butan-2-ol.</p></div>

<div class="ex"><b>Example 2: counting stereoisomers</b><p>How many stereoisomers does 2,3-dibromopentane have? And 2,3-dibromobutane?</p>
<p>2,3-Dibromopentane: C2 carries H, Br, CH₃ and the rest; C3 carries H, Br, C₂H₅ and the rest. The two halves differ, so no meso form: $2^2=4$ (two pairs of enantiomers). 2,3-Dibromobutane: the two halves are identical (each CHBr–CH₃), so the (2R,3S) form has a mirror plane and is meso: 3 stereoisomers.</p></div>

<div class="ex"><b>Example 3: separating enantiomers</b><p>A racemic amine (a base) must be separated. How?</p>
<p>Add a single enantiomer of a chiral acid, for example (R,R)-tartaric acid. The salts formed, (R-amine)(R,R-acid) and (S-amine)(R,R-acid), are not mirror images: they are diastereomers with different solubilities. Crystallise one, filter, then add base to release the pure amine. This is <b>resolution</b>, and it works because it turns enantiomers into diastereomers.</p></div>

<h2>Common mistakes</h2>
<div class="callout warn">
<p><b>Calling any carbon with four bonds a stereocentre.</b> It needs four <em>different</em> groups; check for two identical ones, including in rings.</p>
<p><b>Linking R/S to (+)/(−).</b> One is a naming convention, the other an experimental measurement.</p>
<p><b>Assigning R/S with the lowest-priority group pointing toward you.</b> If it is, the answer you trace is reversed.</p>
<p><b>Counting conformations as isomers.</b> Rotations about single bonds do not give separable compounds.</p>
<p><b>Assuming every molecule with stereocentres is chiral.</b> Meso compounds have stereocentres and a mirror plane.</p>
</div>

<h2>Check your understanding</h2>
<ul>
<li>Why does a carbon with two identical groups never make a molecule chiral on its own?</li>
<li>Why do enantiomers have identical boiling points but different effects as drugs?</li>
<li>Why can diastereomers be separated by crystallisation while enantiomers cannot?</li>
<li>Explain why tartaric acid has three stereoisomers instead of four.</li>
<li>How does flipping one cis double bond in retinal lead to vision?</li>
</ul>

<h2>Practice</h2>
<div class="probs">
<div class="prob"><p>Is 2-chlorobutane chiral? Is 2-chloropropane?</p><details><summary>Show solution</summary><p>2-Chlorobutane: yes (C2 has H, Cl, CH₃, C₂H₅). 2-Chloropropane: no (two identical methyls).</p></details></div>
<div class="prob"><p>How many stereoisomers can a molecule with 3 stereocentres (no meso forms) have?</p><details><summary>Show solution</summary><p>$2^3=8$ (4 pairs of enantiomers).</p></details></div>
<div class="prob"><p>Rank by CIP priority: –OH, –CH₃, –H, –CH₂OH.</p><details><summary>Show solution</summary><p>–OH &gt; –CH₂OH &gt; –CH₃ &gt; –H. (CH₂OH beats CH₃ because its carbon carries an O.)</p></details></div>
<div class="prob"><p>Why can enantiomers be separated using a chiral column but not by distillation?</p><details><summary>Show solution</summary><p>They have identical boiling points; a chiral stationary phase forms diastereomeric pairs of different strength with each enantiomer, so one passes through faster.</p></details></div>
<div class="prob"><p>A pure enantiomer rotates light by +12°. What rotation does a sample of 75% (+) and 25% (−) show?</p><details><summary>Show solution</summary><p>The 25% (−) cancels 25% (+); the excess is 50%, so $+6°$. (Its "enantiomeric excess" is 50%.)</p></details></div>
<div class="prob"><p>Does but-1-ene (CH₂=CHCH₂CH₃) have cis and trans isomers? Does but-2-ene?</p><details><summary>Show solution</summary><p>But-1-ene: no, carbon 1 carries two identical H's. But-2-ene: yes, each double-bond carbon carries one H and one CH₃.</p></details></div>
<div class="prob"><p>Identify the stereocentres in alanine, H₂N–CH(CH₃)–COOH, and glycine, H₂N–CH₂–COOH.</p><details><summary>Show solution</summary><p>Alanine: the central carbon (H, CH₃, NH₂, COOH) is a stereocentre; proteins use L-alanine. Glycine: two H's, no stereocentre; it is the only achiral standard amino acid.</p></details></div>
<div class="prob"><p>In methylcyclohexane, which chair conformation is more stable, and why?</p><details><summary>Show solution</summary><p>The one with the methyl equatorial. Axial, it bumps into the two axial hydrogens on the same face of the ring (about 7 kJ/mol more strain), so about 95% of molecules are equatorial at room temperature.</p></details></div>
</div>
''', ['d3-13'])
